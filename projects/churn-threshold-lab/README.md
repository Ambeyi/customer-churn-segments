# Churn Threshold Lab

A standalone Python tool for exploring how a decision threshold changes binary classification results. Compare precision, recall, selected case counts and configurable error costs using a CSV of labels and scores.

## Features

- Evaluate multiple thresholds in one command.
- Export confusion counts, precision, recall, specificity, F1 and accuracy.
- Assign different penalties to false positives and false negatives.
- Validate score ranges and unique case identifiers.
- Represent undefined metrics as blank cells.
- Run with Python 3.10+ and no third-party runtime dependencies.

## Quick start

From this directory:

```bash
python run.py examples/synthetic_scores.csv
python -m unittest -v
```

Choose thresholds and error penalties:

```bash
python run.py examples/synthetic_scores.csv --thresholds 0.25 0.5 0.75 --fp-cost 2 --fn-cost 8 --output results/custom.csv
```

The command creates the output directory if needed and replaces the named CSV. Threshold equality counts as a positive prediction.

## Demonstration results

The bundled data contains **12 fictional cases**, six positives and six negatives. Scores are manually specified synthetic values, not trained-model predictions. Default penalties are 1 per false positive and 5 per false negative.

| Threshold | Selected | Precision | Recall | Error cost |
| --- | ---: | ---: | ---: | ---: |
| 0.25 | 9 | 55.56% | 83.33% | 9 |
| 0.50 | 7 | 57.14% | 66.67% | 13 |
| 0.75 | 3 | 66.67% | 33.33% | 21 |

All three thresholds yield 58.33% accuracy in this example, while recall and assumed error costs differ. This illustrates why accuracy alone can hide decision trade-offs. Threshold 0.25 has the lowest cost among these three candidates under the specified penalties; it is not a recommendation for real customer decisions.

## Files

- `metrics.py`: threshold evaluation functions.
- `run.py`: CSV command-line interface.
- `examples/synthetic_scores.csv`: runnable fictional input.
- `results/thresholds.csv`: reproducible example metrics.
- `test_metrics.py`: seven unit tests.
- [Methods and data dictionary](METHODS.md): formulas, fields and interpretation.

The project is independent of the segment analysis at the repository root. It accepts any appropriately labelled binary-score CSV. All seven tests pass; example confusion counts also agree with scikit-learn.
