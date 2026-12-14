"""Reproduce the simplified academic risk calculation.

New portfolio utility, not part of the original March 2026 memo.
Scores are subjective 1–10 inputs, not measured breach probabilities.
"""
import csv
from pathlib import Path


def score(cost: int, likelihood: int) -> int:
    if not 1 <= cost <= 10 or not 1 <= likelihood <= 10:
        raise ValueError("Both inputs must be integers from 1 to 10")
    return cost * likelihood


def main() -> None:
    source = Path(__file__).resolve().parents[1] / "evidence" / "risk-register.csv"
    with source.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    ranked = sorted(records, key=lambda r: score(int(r["breach_cost"]), int(r["likelihood"])), reverse=True)
    for rank, record in enumerate(ranked, start=1):
        risk = score(int(record["breach_cost"]), int(record["likelihood"]))
        if risk != int(record["risk_score"]) or rank != int(record["priority"]):
            raise ValueError(f"Stored score or priority mismatch: {record['system']}")
        print(f"{rank}. {record['system']}: {risk}/100")


if __name__ == "__main__":
    main()
