"""Export threshold metrics for a CSV of binary labels and scores."""
import argparse
import csv
from pathlib import Path
from metrics import evaluate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--thresholds', type=float, nargs='+', default=[0.25, 0.5, 0.75])
    parser.add_argument('--fp-cost', type=float, default=1)
    parser.add_argument('--fn-cost', type=float, default=5)
    parser.add_argument('--output', type=Path, default=Path('results/thresholds.csv'))
    args = parser.parse_args()
    with args.input.open(newline='', encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))
    ids = [r['case_id'].strip() for r in rows]
    if any(not x for x in ids) or len(ids) != len(set(ids)):
        raise ValueError('case_id must be unique and nonblank')
    labels = [int(r['label']) for r in rows]
    scores = [float(r['score']) for r in rows]
    results = [evaluate(labels, scores, t, args.fp_cost, args.fn_cost)
               for t in sorted(set(args.thresholds))]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    print(f'Exported {len(results)} thresholds for {len(rows)} cases')


if __name__ == '__main__':
    main()
