"""Reproduce the prompt comparison from anonymized trial-level measurements."""
import csv
from pathlib import Path
from statistics import mean


def summarize(rows):
    scores = {}
    for name in ('P0', 'P1', 'P2'):
        runs = [r for r in rows if r['prompt'] == name]
        valid = [r for r in runs if r['outcome'] == 'valid']
        values = [int(r['saved']) / int(r['total']) for r in valid]
        scores[name] = sum(values) / len(runs)
        conditional = f'{mean(values):.2%}' if values else 'n/a'
        print(f'{name}: {len(valid)}/{len(runs)} valid, mean {scores[name]:.2%}, '
              f'valid-only {conditional}')
    print(f"P2 minus P0: {100 * (scores['P2'] - scores['P0']):+.2f} percentage points")
    return scores


if __name__ == '__main__':
    with Path(__file__).with_name('trials.csv').open(newline='') as f:
        summarize(list(csv.DictReader(f)))
