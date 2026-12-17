# Embedding retrieval metrics

Computes Recall@k and mean reciprocal rank from a small, human-labelled retrieval result file. It does not call an embedding model; it helps compare two retriever runs using the same queries and relevance judgments.

## Run it

Use Python 3.11+ and run:

```sh
python evaluate.py examples.json
```

The sample data is illustrative only. For a useful comparison, use representative queries, define relevance labels before tuning, and report the dataset size alongside each metric.
