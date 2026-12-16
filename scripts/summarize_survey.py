"""Hitung suara survei nyata dari CSV jawaban dan kunci metode."""
import argparse
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def summarize(answers: Path, key_path: Path, output: Path):
    with key_path.open(encoding="utf-8", newline="") as file:
        key_rows = list(csv.DictReader(file))
    key = {(r["kasus"], r["label"]): r["metode"] for r in key_rows}
    cases = sorted({int(r["kasus"]) for r in key_rows})
    case_ratios = {}
    for case in cases:
        ratios = {int(r["rasio"]) for r in key_rows if int(r["kasus"]) == case}
        if len(ratios) != 1 or any((str(case), label) not in key for label in "ABC"):
            raise ValueError(f"Kunci kasus {case} tidak lengkap atau rasio tidak konsisten")
        case_ratios[case] = ratios.pop()
    with answers.open(encoding="utf-8-sig", newline="") as file:
        answers = list(csv.DictReader(file))
    if len(answers) < 5:
        raise ValueError("Minimal 5 responden nyata harus mengisi semua kasus")
    ids = [r.get("responden_id", "").strip() for r in answers]
    if any(not x for x in ids) or len(set(ids)) != len(ids):
        raise ValueError("ID responden harus terisi dan unik")
    counts = Counter()
    counts_by_case = {case: Counter() for case in cases}
    for row in answers:
        for case in cases:
            label = row.get(f"kasus_{case:02d}", "").strip().upper()
            if (str(case), label) not in key:
                raise ValueError(f"Jawaban tidak valid pada responden {row['responden_id']}, kasus {case}")
            method = key[(str(case), label)]
            counts[method] += 1
            counts_by_case[case][method] += 1
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["metode", "jumlah_suara", "jumlah_responden", "jumlah_kasus"], lineterminator="\n")
        writer.writeheader()
        for method in ("telea", "lama", "mat"):
            writer.writerow({"metode": method, "jumlah_suara": counts[method], "jumlah_responden": len(answers), "jumlah_kasus": len(cases)})
    fields = ["kasus", "rasio_mask_persen", "telea", "lama", "mat"]
    with (output.parent / "suara_per_kasus.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for case in cases:
            writer.writerow({"kasus": case, "rasio_mask_persen": case_ratios[case], **{method: counts_by_case[case][method] for method in ("telea", "lama", "mat")}})
    with (output.parent / "suara_per_rasio.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["rasio_mask_persen", "jumlah_kasus", "telea", "lama", "mat"], lineterminator="\n")
        writer.writeheader()
        for ratio in sorted(set(case_ratios.values())):
            group = [case for case in cases if case_ratios[case] == ratio]
            writer.writerow({"rasio_mask_persen": ratio, "jumlah_kasus": len(group), **{method: sum(counts_by_case[case][method] for case in group) for method in ("telea", "lama", "mat")}})
    print(f"{len(answers)} responden, {len(cases)} kasus, {sum(counts.values())} suara: {output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answers", type=Path, help="CSV jawaban responden, mengikuti template")
    parser.add_argument("--key", type=Path, default=ROOT / "results/survey/kunci_jangan_bagikan.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "results/survey/suara.csv")
    args = parser.parse_args()
    summarize(args.answers, args.key, args.output)


if __name__ == "__main__":
    main()
