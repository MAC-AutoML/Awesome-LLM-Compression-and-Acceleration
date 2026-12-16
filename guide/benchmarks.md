# Benchmark notes

[Home](../README.md)　 /　 [Source data](../data/benchmarks.csv)　 /　 [References](library.md)

Each row is a within-study comparison or a juxtaposition of reported settings. Read the workload and baseline before comparing magnitudes. The survey did not rerun the original training or inference experiments.

For ScienceQA, TXT and IMG may overlap. For LayerSkip the speedup uses mean time per token. For InfLLM-V2 the two scopes use different settings. Figure 8b is a calculation in [model.py](../tools/model.py).

## Figure 5

![Figure 5](../assets/en/fig05.png)

| Panel | Setting | Metric | A | B | Ref |
|---|---|---|---|---|---|
| 5a | Llama-2-7B WT2 | perplexity (PPL) | FP16 **5.47** | AWQ INT4-g128 **5.60** | [77](library.md#ref-77) |
| 5a | Llama-2-70B WT2 | perplexity (PPL) | FP16 **3.32** | AWQ INT4-g128 **3.41** | [77](library.md#ref-77) |
| 5a | Llama-2-7B WT2 | perplexity (PPL) | SparseGPT 2:4 **8.69** | SliceGPT 20% **6.64** | [95](library.md#ref-95) · [98](library.md#ref-98) |
| 5b | LLaMA-7B Dolly | ROUGE-L (score) | SFT **26.3** | MiniLLM **29.0** | [107](library.md#ref-107) |
| 5b | LLaMA-7B Vicuna | ROUGE-L (score) | SFT **17.5** | MiniLLM **20.7** | [107](library.md#ref-107) |
| 5b | LLaMA-7B WT2 20% | perplexity (PPL) | ASVD **11.14** | SVD-LLM **7.73** | [34](library.md#ref-34) |
| 5b | LLaMA-7B GSM8K 20% | accuracy (fraction) | ASVD **0.04** | SVD-LLM **0.08** | [34](library.md#ref-34) |
| 5c | 256K context | KV memory (GB) | Mixtral **32** | Jamba-1.5-Mini **4** | [40](library.md#ref-40) |
| 5c | 256K context | KV memory (GB) | Mistral-Large-2 **88** | Jamba-1.5-Large **9** | [40](library.md#ref-40) |
| 5d | LLaVA-13B ScienceQA TXT | accuracy (%) | FP16 **89.39** | Q-VLM W4A4 **81.03** | [91](library.md#ref-91) |
| 5d | LLaVA-13B ScienceQA IMG | accuracy (%) | FP16 **87.06** | Q-VLM W4A4 **70.82** | [91](library.md#ref-91) |

## Figure 6

![Figure 6](../assets/en/fig06.png)

| Panel | Setting | Metric | A | B | Ref |
|---|---|---|---|---|---|
| 6a | NQ 20 documents gold first | NQ score (score) | Original **75.7** | LongLLMLingua 3.9x cut **75.0** | [151](library.md#ref-151) |
| 6a | NQ 20 documents gold first | latency (s) | Original **4.1** | LongLLMLingua 3.9x cut **2.1** | [151](library.md#ref-151) |
| 6b | Llama-2-7B LongBench | mean score (score) | Full KV **35.19** | KIVI **34.97** | [49](library.md#ref-49) · [170](library.md#ref-170) |
| 6b | Llama-2-7B LongBench | mean score (score) | MiniKV **33.71** | H2O 15% **33.49** | [49](library.md#ref-49) · [159](library.md#ref-159) |
| 6c | Vicuna-13B six tasks greedy | speedup (x) | SpS **1.88** | EAGLE-2 **4.04** | [178](library.md#ref-178) |
| 6c | Vicuna-13B six tasks greedy | acceptance length (tokens) | SpS **2.18** | EAGLE-2 **4.65** | [178](library.md#ref-178) |
| 6d | Llama-2-7B CNN/DM H100 greedy | ROUGE-2 (score) | LayerSkip exit 8 **0.012** | LayerSkip verified **0.078** | [189](library.md#ref-189) |
| 6d | Llama-2-13B CNN/DM H100 greedy | ROUGE-2 (score) | LayerSkip exit 15 **0.016** | LayerSkip verified **0.098** | [189](library.md#ref-189) |
| 6d | Llama-2-7B CNN/DM H100 greedy | per-token speedup (x) | Same-size AR **1** | LayerSkip verified **1.86** | [189](library.md#ref-189) |
| 6d | Llama-2-13B CNN/DM H100 greedy | per-token speedup (x) | Same-size AR **1** | LayerSkip verified **1.81** | [189](library.md#ref-189) |

## Figure 7

![Figure 7](../assets/en/fig07.png)

| Panel | Setting | Metric | A | B | Ref |
|---|---|---|---|---|---|
| 7a | InfLLM-V2 8B A100 different settings | speedup (x) | Kernel peak **7.4** | Decode **2.32** | [141](library.md#ref-141) |
| 7a | MR-GPTQ 70B B200 | speedup (x) | Layer **3.6** | vLLM **2.2** | [23](library.md#ref-23) |
| 7a | V2Drop LLaVA-7B | speedup (x) | LLM **1.46** | Total **1.26** | [56](library.md#ref-56) |
| 7a | EAGLE-3 MT-Bench | speedup (x) | Batch 2 **1.81** | Batch 64 **1.38** | [43](library.md#ref-43) |
| 7a | DFlash Math500 | speedup (x) | Concurrency 1 **5.1** | Concurrency 32 **2.8** | [45](library.md#ref-45) |
| 7b | VisionZip | vision encoder share of TTFT (%) | Original **36.3** | Compressed **68.4** | [57](library.md#ref-57) |
| 7b | Qwen3-235B batch 256 | relative throughput (x) | EAGLE-3 **1** | ECHO **1.14** | [46](library.md#ref-46) |

## Figure 8

![Figure 8](../assets/en/fig08.png)

| Panel | Setting | Metric | A | B | Ref |
|---|---|---|---|---|---|
| 8a | MagicDec Llama-2-7B-32K batch 128 draft 2 on 8 A100s | speedup (x) | 1024 tokens **0.94** | 8000 tokens **1.60** | [44](library.md#ref-44) |

## Figure 9

![Figure 9](../assets/en/fig09.png)

| Panel | Setting | Metric | A | B | Ref |
|---|---|---|---|---|---|
| 9b | Quest 32K budget 2048 | speedup over same-precision full KV (x) | FP16 weights **1.74** | W4 weights **2.23** | [161](library.md#ref-161) |
| 9b | Llama-2-7B LongBench | approximate mean score (score) | KIVI **35** | SnapKV + KIVI **32** | [49](library.md#ref-49) |

### Figure 9a · Retention

Gain in percentage points equals 100 × (protected − comparison) / full. Each row has its own reference scale.

| Task | Comparison | Protected | Full | Gain (pp) | Ref |
|---|---:|---:|---:|---:|---|
| NQ · 20 documents | 25.5 | 75.0 | 75.7 | 65.4 | [151](library.md#ref-151) |
| LLaMA-7B · six tasks | 0.45 | 0.55 | 0.57 | 17.5 | [34](library.md#ref-34) |
| LLaVA-7B · ScienceQA IMG | 67.13 | 72.48 | 87.65 | 6.1 | [91](library.md#ref-91) |
| Mistral-7B · LongBench | 38.40 | 39.97 | 41.20 | 3.8 | [49](library.md#ref-49) |
