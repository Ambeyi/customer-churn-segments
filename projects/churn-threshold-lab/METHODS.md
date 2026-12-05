# Methods and fields

A case is predicted positive when its score is greater than or equal to the threshold. Label 1 denotes churn and label 0 denotes no churn. Scores must be finite values from 0 to 1; this range does not imply that scores are calibrated probabilities.

## Input

The CSV requires `case_id` (unique nonblank identifier), `label` (integer 0 or 1) and `score` (finite 0–1 value). Additional columns are ignored. Missing or invalid required values stop execution; no imputation is performed. The supplied 12 cases and scores are entirely synthetic and are not predictions from a trained model.

## Output

| Field | Definition |
| --- | --- |
| threshold | Inclusive positive classification boundary |
| n | Number of evaluated cases |
| tp, fp | True and false positives |
| tn, fn | True and false negatives |
| precision | TP / (TP + FP) |
| recall | TP / (TP + FN) |
| specificity | TN / (TN + FP) |
| f1 | 2TP / (2TP + FP + FN) |
| accuracy | (TP + TN) / n |
| selected | TP + FP |
| fp_cost, fn_cost | User-specified nonnegative finite error penalties |
| error_cost | FP × fp_cost + FN × fn_cost |

Undefined ratios have empty CSV cells. Metrics are fractions from 0 to 1. Error cost uses arbitrary penalty units, not currency or estimated business profit. Correct classifications have zero penalty. Duplicate thresholds are collapsed and output is sorted in ascending threshold order.

## Interpretation

Threshold comparisons expose trade-offs between missed positives and false alarms. Costs are assumptions, so evaluate a range suited to the intended use. The tool does not train a classifier or claim that retention interventions prevent churn. In a real modelling workflow, choose thresholds using validation data and assess the chosen rule on untouched test data. The small synthetic example is a demonstration, not an estimate of real-world performance.

Seven unit tests cover confusion counts, threshold ties, zero denominators, single-class data, asymmetric costs, invalid inputs and boundary thresholds. The example confusion matrices are also checked independently with scikit-learn.
