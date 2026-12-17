import argparse
import json
from pathlib import Path


def evaluate(rows: list[dict], k: int) -> tuple[float, float]:
    if not rows:
        raise ValueError("At least one query is required")
    recall_sum = 0.0
    reciprocal_rank_sum = 0.0
    for row in rows:
        relevant = set(row["relevant_ids"])
        if not relevant:
            raise ValueError(f"Query has no relevant IDs: {row.get('query', '<unknown>')}")
        ranked = row["ranked_ids"][:k]
        recall_sum += len(relevant.intersection(ranked)) / len(relevant)
        for rank, document_id in enumerate(ranked, start=1):
            if document_id in relevant:
                reciprocal_rank_sum += 1 / rank
                break
    return recall_sum / len(rows), reciprocal_rank_sum / len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate Recall@k and MRR.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--k", type=int, default=3)
    args = parser.parse_args()
    if args.k < 1:
        parser.error("--k must be positive")

    rows = json.loads(args.input.read_text(encoding="utf-8"))
    recall, mrr = evaluate(rows, args.k)
    print(f"queries={len(rows)}")
    print(f"recall_at_{args.k}={recall:.3f}")
    print(f"mrr={mrr:.3f}")


if __name__ == "__main__":
    main()
