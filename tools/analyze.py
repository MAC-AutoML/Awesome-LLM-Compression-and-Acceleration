"""Check the data joins and reproduce selected numerical results from the survey."""
from pathlib import Path
import csv
import math
import re
from collections import Counter

from model import crossover

ROOT = Path(__file__).resolve().parents[1]


def rows(table):
    with (ROOT / 'data' / (table + '.csv')).open(encoding='utf-8') as stream:
        return list(csv.DictReader(stream))


def check():
    refs = rows('references')
    keys = {r['key'] for r in refs}
    bib = (ROOT / 'data/references.bib').read_text(encoding='utf-8')
    assert len(keys) == len(refs) == 220
    assert keys == set(re.findall(r'^@\w+\{([^,]+),', bib, re.M))
    assert [int(r['id']) for r in refs] == list(range(1, 221))
    pairs = rows('interactions')
    assert Counter(r['evidence'] for r in pairs) == {'R': 9, 'I': 11}
    assert Counter(r['interaction'] for r in pairs) == {'Synergy': 13, 'Repair': 2, 'Conflict': 5}
    assert len({tuple(sorted([r['group_a'], r['group_b']])) for r in pairs}) == 20
    for row in pairs + rows('benchmarks') + rows('retention'):
        assert set(row['sources'].split()) <= keys and row['sources'].strip(), row
    for row in rows('benchmarks'):
        assert all(math.isfinite(float(row[k])) for k in ('value_a', 'value_b'))


def gains():
    for row in rows('retention'):
        baseline = float(row['full'])
        yield row['task'], 100 * (float(row['protected']) - float(row['comparison'])) / baseline


if __name__ == '__main__':
    check()
    print('All source keys resolved. Each result uses its own study baseline.')
    for r in rows('benchmarks'):
        if r['panel'] == '5d':
            loss = float(r['value_a']) - float(r['value_b'])
            print(f"5d  {r['model_or_workload']}   {loss:.2f} pp loss")
        elif r['panel'] in ('6d', '7a', '8a'):
            print(f"{r['panel']}  {r['model_or_workload']} | {r['metric']} ({r['unit']})"
                  f" | {r['variant_a']} {r['value_a']} / {r['variant_b']} {r['value_b']}")
    batch, context = crossover(0)
    print(f'8b  Critical batch at zero context {batch:.2f} / context asymptote {context:.1f}')
    for task, gain in gains():
        print(f'9a  {task}   +{gain:.1f} pp retention')
