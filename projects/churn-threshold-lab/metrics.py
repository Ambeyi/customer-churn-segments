"""Evaluate binary scores at an explicit decision threshold."""
import math


def finite_number(value, name, upper=None):
    value = float(value)
    if not math.isfinite(value) or value < 0 or (upper is not None and value > upper):
        raise ValueError(f'{name} is outside its permitted range')
    return value


def evaluate(labels, scores, threshold, fp_cost=1, fn_cost=5):
    labels, scores = list(labels), list(scores)
    if not labels or len(labels) != len(scores):
        raise ValueError('Provide equally sized nonempty labels and scores')
    if any(type(y) is not int or y not in (0, 1) for y in labels):
        raise ValueError('Labels must be integers 0 or 1')
    scores = [finite_number(s, 'score', 1) for s in scores]
    threshold = finite_number(threshold, 'threshold', 1)
    fp_cost = finite_number(fp_cost, 'fp_cost')
    fn_cost = finite_number(fn_cost, 'fn_cost')
    tp = fp = tn = fn = 0
    for y, score in zip(labels, scores):
        predicted = score >= threshold
        tp += int(predicted and y == 1)
        fp += int(predicted and y == 0)
        tn += int(not predicted and y == 0)
        fn += int(not predicted and y == 1)
    def ratio(a, b):
        return a / b if b else None
    return dict(threshold=threshold, n=len(labels), tp=tp, fp=fp, tn=tn, fn=fn,
                precision=ratio(tp, tp + fp), recall=ratio(tp, tp + fn),
                specificity=ratio(tn, tn + fp), f1=ratio(2 * tp, 2 * tp + fp + fn),
                accuracy=(tp + tn) / len(labels), selected=tp + fp,
                fp_cost=fp_cost, fn_cost=fn_cost, error_cost=fp * fp_cost + fn * fn_cost)
