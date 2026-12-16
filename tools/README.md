# Reproduce the calculations

[Home](../README.md)　 /　 [Evidence tables](../guide/benchmarks.md)　 /　 [Interaction map](../guide/interactions.md)

Use Python 3.9 or later from the repository root. All tools run offline with the standard library.

## 1　Trace a comparison

```bash
python3 tools/analyze.py
```

The script checks the CSV source keys against the bibliography. For Fig. 5d it subtracts the Q-VLM W4A4 score from the original score. For Fig. 9a it divides the difference between the protected and comparison scores by the full score, then multiplies by 100. The result is a gain in percentage points of retention. Use the [input triplets](../data/retention.csv) to check individual tasks. Comparisons use the baseline of each study.

## 2　Change the workload

```bash
python3 tools/model.py --context 0 --draft 4
python3 tools/model.py --context 1024 --draft 4 --batch 32
python3 tools/model.py --context 4096 --draft 4 --batch 32
```

Supplementary Eq. (S1) models one dense verification pass over the draft tokens plus one position. It assumes equal lengths, one weight read per pass, peak compute and peak memory bandwidth. At 4,096 tokens the default model has no finite critical batch. Even amortizing the weight read across an arbitrarily large batch leaves the KV traffic per request above the compute budget expressed in bytes.

| Parameter | Default | Unit |
|:--|--:|:--|
| `--weights` | 16.06 | GB, decimal |
| `--kv-kib` | 128 | KiB per token per request |
| `--gflop` | 16.06 | GFLOP per position |
| `--tflops` | 312 | TFLOP/s |
| `--bandwidth` | 2 | TB/s, decimal |

The memory lower bound includes weights and KV only. Check draft weights, temporary buffers, allocator overhead and device capacity separately. Estimating net speedup also requires draft time, acceptance and scheduling costs.

## 3　Estimate end-to-end effects

```python
from tools.model import request_ms, stage_speedup

print(request_ms(vision=0, prefill=40, decode=10, output_tokens=11))  # 140 ms
print(stage_speedup(fraction=0.60, factor=2, overhead=0.05))         # 1.33x
```

Prefill produces the first token. Decode time is milliseconds per pass and `tau` is the mean number of emitted tokens per pass. Request overhead is in milliseconds. For stage speedup, both the stage fraction and added overhead are shares of the original total latency.

## Maintain the tables

```bash
python3 -m unittest discover -s tests
python3 tools/build_guide.py
```

The second command rebuilds the topic lists, reading room and evidence tables from the CSV files. The two galleries use the survey artwork and stay unchanged.

## Refresh the project website

Run `python3 tools/build_site.py` after rebuilding the guides. Keep the full survey abstracts in the 📄 sections of the English and Chinese READMEs. The build exports both abstracts, the reviewed tables, figure titles and Eq. (S1) parameters to `site/data.js`. Open `index.html` locally to test the site. The browser evaluates the equivalent form B(n) = B(0) / (1 − n / n★) below the asymptote. At or above n★ the model gives no finite critical batch.

The [data notes](../data/README.md) distinguish reported values from the Fig. 8a points read off the vector plot. The tests check the tabulated values and selected computations independently of the website.
