"""Check the survey tables and recompute selected results with the standard library."""
from pathlib import Path
import csv
import math
import re
from collections import Counter
from model import crossover

ROOT = Path(__file__).resolve().parents[1]


def rows(table):
    with (ROOT / 'data' / (table + '.csv')).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check():
    refs = rows('references')
    keys = [r['key'] for r in refs]
    bib = (ROOT / 'data/references.bib').read_text(encoding='utf-8')
    entries = re.findall(r'^@\w+\{([^,]+),', bib, re.M)
    require(len(set(keys)) == len(keys) == 220 and keys == entries, 'BibTeX keys or order')
    require([int(r['id']) for r in refs] == list(range(1, 221)), 'English order')
    for col, count in [('zh_id', 220), ('supp_id', 43)]:
        require(sorted(int(r[col]) for r in refs if r[col]) == list(range(1, count+1)), col)
    pairs, bench, ret, magic = map(rows, ['interactions', 'benchmarks', 'retention', 'magicdec'])
    require(Counter(r['evidence'] for r in pairs) == {'R': 9, 'I': 11}, 'evidence labels')
    require(Counter(r['interaction'] for r in pairs) == {'Synergy': 13, 'Repair': 2, 'Conflict': 5}, 'regimes')
    require(len({tuple(sorted([r['group_a'], r['group_b']])) for r in pairs}) == 20, 'pairs')
    require(sum(r['group_a'] == r['group_b'] for r in pairs) == 5, 'diagonal')
    require((len(bench), len(ret), len(magic)) == (66, 4, 12), 'table lengths')
    for row in pairs + bench + ret + magic:
        require(all(row.values()) and set(row['sources'].split()) <= set(keys), row)
    for row in bench:
        require(all(math.isfinite(float(row[k])) for k in ('value_a', 'value_b')), row)
    for row in ret:
        require(0 <= float(row['comparison']) < float(row['protected']) <= float(row['full']), row)
    points = {(int(r['batch']), int(r['context'])): float(r['speedup']) for r in magic}
    require(set(points) == {(b, n) for b in (32, 48, 64, 128) for n in (1024, 4000, 8000)}, '8a grid')
    anchor, = [r for r in bench if r['panel'] == '8a']
    require([points[128, n] for n in (1024, 8000)] ==
            [float(anchor[c]) for c in ('value_a', 'value_b')], 'MagicDec vs. S1')


def gains():
    for row in rows('retention'):
        yield row['task'], 100 * (float(row['protected']) - float(row['comparison'])) / float(row['full'])


def losses():
    for r in rows('benchmarks'):
        if r['panel'] == '5d' and r['metric'] == 'accuracy' and r['variant_b'] == 'Q-VLM W4A4':
            yield r['model_or_workload'].split()[-1], float(r['value_a']) - float(r['value_b'])


def main():
    check()
    print('Verified reference joins and table structure. Each comparison has its own baseline.')
    for task, loss in losses():
        print(f'5d  Q-VLM W4A4 vs. FP16 · {task}   {loss:.2f} pp loss')
    for r in rows('benchmarks'):
        panel, a, b = r['panel'], float(r['value_a']), float(r['value_b'])
        name = r['model_or_workload']
        if panel == '6a' and r['unit'] == 's':
            print(f'6a  E2E from rounded times   {a/b:.1f}×')
        elif panel == '6d':
            print(f"6d  {name} · {r['metric']} ({r['unit']}) · {r['variant_a']} {a:g} / {r['variant_b']} {b:g}")
        elif panel == '7a' and 'different settings' not in name:
            print(f'7a  {name}   {100*(b/a-1):+.0f}% change in speedup')
        elif panel == '7b' and r['variant_b'] == 'ECHO' and r['unit'] == '%':
            print(f'7b  ECHO   +{b:g}% → {1+b/100:.2f}×')
    for n in (1024, 4000, 8000):
        values = [r['speedup'] for r in rows('magicdec') if int(r['context']) == n]
        print(f"8a  n={n} · batch 32/48/64/128   {' / '.join(values)}×")
    for draft in (2, 4):
        batch, context = crossover(0, draft)
        print(f'8b  γ={draft} · critical batch at zero context {batch:.2f} / asymptote {context:.1f} tokens')
        intercept, asymptote = crossover(0, draft, gflop=16.0)
        print(f'    Fig. 8b curve fit (inferred, 16.00 GFLOP)   {intercept:.3f} / {asymptote:.1f} tokens')
    for task, gain in gains():
        print(f'9a  {task}   +{gain:.1f} pp retention')


if __name__ == '__main__':
    main()
