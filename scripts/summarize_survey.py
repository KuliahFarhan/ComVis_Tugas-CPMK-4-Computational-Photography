"""Hitung suara survei nyata dari CSV jawaban dan kunci metode."""
import argparse
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answers", type=Path, help="CSV jawaban responden, mengikuti template")
    parser.add_argument("--key", type=Path, default=ROOT / "results/survey/kunci_jangan_bagikan.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "results/survey/suara.csv")
    args = parser.parse_args()
    with args.key.open(encoding="utf-8", newline="") as file:
        key_rows = list(csv.DictReader(file))
    key = {(r["kasus"], r["label"]): r["metode"] for r in key_rows}
    cases = sorted({int(r["kasus"]) for r in key_rows})
    with args.answers.open(encoding="utf-8-sig", newline="") as file:
        answers = list(csv.DictReader(file))
    if len(answers) < 5:
        raise ValueError("Minimal 5 responden nyata harus mengisi semua kasus")
    ids = [r.get("responden_id", "").strip() for r in answers]
    if any(not x for x in ids) or len(set(ids)) != len(ids):
        raise ValueError("ID responden harus terisi dan unik")
    counts = Counter()
    for row in answers:
        for case in cases:
            label = row.get(f"kasus_{case:02d}", "").strip().upper()
            if (str(case), label) not in key:
                raise ValueError(f"Jawaban tidak valid pada responden {row['responden_id']}, kasus {case}")
            counts[key[(str(case), label)]] += 1
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["metode", "jumlah_suara", "jumlah_responden", "jumlah_kasus"], lineterminator="\n")
        writer.writeheader()
        for method in ("telea", "lama", "mat"):
            writer.writerow({"metode": method, "jumlah_suara": counts[method], "jumlah_responden": len(answers), "jumlah_kasus": len(cases)})
    print(f"{len(answers)} responden, {len(cases)} kasus, {sum(counts.values())} suara: {args.output}")


if __name__ == "__main__":
    main()
