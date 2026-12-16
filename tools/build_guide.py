"""Regenerate the reading lists and evidence tables from the public CSVs."""
from analyze import ROOT, rows, check

OUT = ROOT / "guide"
TOPICS = [
    ("quantization", "Quantization"), ("pruning", "Pruning and sparsity"),
    ("distillation", "Knowledge distillation"), ("low-rank", "Low-rank decomposition"),
    ("architectures", "Efficient architectures"), ("tokens", "Prompt and visual tokens"),
    ("cache", "KV cache"), ("speculation", "Speculative decoding"),
    ("adaptive", "Adaptive computation"), ("serving", "Serving systems"),
    ("surveys", "Prior surveys"), ("boundaries", "Serving boundaries"),
    ("quality", "Quality and composition"), ("deployment", "Deployment"),
    ("background", "Background")
]
refs = rows("references")
by_key = {r['key']: r for r in refs}


def link(r):
    name = 'Search' if 'scholar.google.com' in r['link'] else 'Source'
    return f"[{name}]({r['link']})"


def cite(keys):
    items = [by_key[k] for k in keys.split()]
    return ' · '.join(f"[{r['id']}](library.md#ref-{r['id']})" for r in items)


def save(slug, lines):
    (OUT / (slug + '.md')).write_text('\n'.join(lines) + '\n', encoding='utf-8')


def library():
    intro = ["[Home](../README.md)　 /　 [BibTeX](../data/references.bib)　 /　 [CSV](../data/references.csv)", "",
             "Numbers follow the English survey. **Source** opens a DOI, report or preprint. **Search** looks up the exact title in Google Scholar. Section tags record where the survey cites each work.", ""]
    index = ['# Reading room', ''] + intro
    index += [' · '.join(f'[{label}]({slug}.md)' for slug, label in TOPICS), '', '---', '']
    for r in refs:
        index.extend([f"### Ref {r['id']}", "", f"**{r['title']}**  ",
                      f"{r['first_author']} · {r['venue']} · {r['year']}  ",
                      f"{link(r)}　 ·　 " + chr(96) + r['key'] + chr(96) + "　 ·　 " + r['sections'], ""])
    save("library", index)
    for slug, label in TOPICS:
        items = [r for r in refs if label in r['sections'].split(' · ')]
        lines = ['# ' + label, '', '[All references](library.md)　 /　 [Home](../README.md)', '',
                 f'{len(items)} references in English citation order. Select a number for its BibTeX key or use the last column for a source or exact-title search.', '',
                 '| Ref | Year | Work | Find |','|---:|---:|---|---|']
        for r in items:
            lines.append(f"| {cite(r['key'])} | {r['year']} | {r['title']} | {link(r)} |")
        save(slug, lines)


def evidence():
    lines = ['# Reading the interaction map', '', '[Home](../README.md)　 /　 [Source data](../data/interactions.csv)　 /　 [References](library.md)', '',
             '![Figure 9. Quality retention and cross-family interactions](../assets/en/fig09.png)', '',
             '**R** means a cited study evaluated the combination in the example. **I** means the interaction is inferred from the components. A category applies to the particular example, not every possible pairing in the cell.', '',
             'For example, faster verification may raise the fraction of time spent drafting even when total latency falls. Measure both before ruling out quantization with speculative decoding.', '']
    for label in ['Synergy', 'Repair', 'Conflict']:
        lines += ['## ' + label, '', '| Pair | Evidence | Example | References |', '|---|:---:|---|---|']
        for r in rows('interactions'):
            if r['interaction']==label:
                lines.append(f"| {r['group_a']} + {r['group_b']} | **{r['evidence']}** | {r['example']} | {cite(r['sources'])} |")
        lines.append('')
    save('interactions', lines)
    lines = ['# Benchmark notes', '', '[Home](../README.md)　 /　 [Source data](../data/benchmarks.csv)　 /　 [References](library.md)', '',
             'Each row is a within-study comparison or a juxtaposition of reported settings. Read the workload and baseline before comparing magnitudes. The survey did not rerun the original training or inference experiments.', '',
             'For ScienceQA, TXT and IMG may overlap. For LayerSkip the speedup uses mean time per token. For InfLLM-V2 the two scopes use different settings. Figure 8b is a calculation in [model.py](../tools/model.py).', '']
    for panel in '56789':
        lines += ['## Figure '+panel, '', f'![Figure {panel}](../assets/en/fig0{panel}.png)', '',
                  '| Panel | Setting | Metric | A | B | Ref |','|---|---|---|---|---|---|']
        for r in rows('benchmarks'):
            if r['panel'].startswith(panel):
                lines.append(f"| {r['panel']} | {r['model_or_workload']} | {r['metric']} ({r['unit']}) | {r['variant_a']} **{r['value_a']}** | {r['variant_b']} **{r['value_b']}** | {cite(r['sources'])} |")
        lines += ['']
    lines += ['### Figure 9a · Retention', '', 'Gain in percentage points equals 100 × (protected − comparison) / full. Each row has its own reference scale.', '',
              '| Task | Comparison | Protected | Full | Gain (pp) | Ref |', '|---|---:|---:|---:|---:|---|']
    for r in rows('retention'):
        gain=100*(float(r['protected'])-float(r['comparison']))/float(r['full'])
        lines.append(f"| {r['task']} | {r['comparison']} | {r['protected']} | {r['full']} | {gain:.1f} | {cite(r['sources'])} |")
    save("benchmarks",lines)


if __name__ == "__main__":
    check()
    OUT.mkdir(exist_ok=True)
    library()
    evidence()
