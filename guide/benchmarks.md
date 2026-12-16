# Benchmark notes

[Home](../README.md)　 /　 [Source data](../data/benchmarks.csv)　 /　 [References](library.md)

Each row is a within-study comparison or a juxtaposition of reported settings. Read the workload and baseline before comparing magnitudes. The survey did not rerun the original training or inference experiments.

S1 and S2 refer to the supplementary tables. MiniLLM scores 23.2 ROUGE-L on SelfInst in Fig. 5b. ScienceQA NAT means natural science. TXT and IMG refer to text and image contexts and may overlap. Use the S1 note for precise losses. LayerSkip uses ratios of mean time per token. Throughput is a separate measurement. ECHO’s 14.4% gain rounds to 1.14×. For InfLLM-V2 the two scopes use different settings. Figure 8b is a calculation in [model.py](../tools/model.py).

## Figure 5

![Figure 5](../assets/en/fig05.png)

| Panel | Setting | Metric | A | B | Source | Ref |
|---|---|---|---|---|---|---|
| 5a | Llama-2-7B WT2 | perplexity (PPL) | FP16 **5.47** | AWQ INT4-g128 **5.60** | S1 | [77](library.md#ref-77) |
| 5a | Llama-2-70B WT2 | perplexity (PPL) | FP16 **3.32** | AWQ INT4-g128 **3.41** | S1 | [77](library.md#ref-77) |
| 5a | Llama-2-7B WT2 | perplexity (PPL) | SparseGPT 2:4 **8.69** | SliceGPT 20% **6.64** | S1 | [95](library.md#ref-95) · [98](library.md#ref-98) |
| 5a | Llama-2-7B WT2 | perplexity (PPL) | FP16 **5.47** | GPTQ **5.69** | S1 | [77](library.md#ref-77) · [76](library.md#ref-76) |
| 5a | Llama-2-13B WT2 | perplexity (PPL) | FP16 **4.88** | AWQ INT4 **4.97** | Fig. 5a | [77](library.md#ref-77) |
| 5a | Llama-2-13B WT2 | perplexity (PPL) | SparseGPT 2:4 **7.07** | SliceGPT 20% **5.81** | Fig. 5a | [95](library.md#ref-95) · [98](library.md#ref-98) |
| 5a | Llama-2-70B WT2 | perplexity (PPL) | SparseGPT 2:4 **4.98** | SliceGPT 20% **4.25** | Fig. 5a | [95](library.md#ref-95) · [98](library.md#ref-98) |
| 5b | LLaMA 13B → 7B Dolly | ROUGE-L (score) | SFT **26.3** | MiniLLM **29.0** | S1 | [107](library.md#ref-107) |
| 5b | LLaMA 13B → 7B Vicuna | ROUGE-L (score) | SFT **17.5** | MiniLLM **20.7** | S1 | [107](library.md#ref-107) |
| 5b | LLaMA-7B WT2 20% | perplexity (PPL) | ASVD **11.14** | SVD-LLM **7.73** | S1 | [34](library.md#ref-34) |
| 5b | LLaMA-7B GSM8K 20% | accuracy (fraction) | ASVD **0.04** | SVD-LLM **0.08** | S1 | [34](library.md#ref-34) |
| 5b | LLaMA-7B C4 20% | perplexity (PPL) | ASVD **15.9** | SVD-LLM + update **12.2** | Fig. 5b | [34](library.md#ref-34) |
| 5b | LLaMA-7B C4 20% | perplexity (PPL) | Whiten **15.8** | SVD-LLM + update **12.2** | Fig. 5b | [34](library.md#ref-34) |
| 5b | LLaMA-7B WT2 20% | perplexity (PPL) | Whiten **7.9** | SVD-LLM + update **7.7** | Fig. 5b (rounded) | [34](library.md#ref-34) |
| 5c | 256K context | KV memory (GB) | Mixtral **32** | Jamba-1.5-Mini **4** | S1 | [40](library.md#ref-40) |
| 5c | 256K context | KV memory (GB) | Mistral-Large-2 **88** | Jamba-1.5-Large **9** | S1 | [40](library.md#ref-40) |
| 5c | 2.8B Pile | perplexity (PPL) | Pythia **6.73** | Mamba **6.22** | S1 | [132](library.md#ref-132) |
| 5c | 2.8B | average score (%) | Pythia **59.1** | Mamba **63.3** | Fig. 5c | [132](library.md#ref-132) |
| 5d | LLaVA-v1.3-13B ScienceQA TXT | accuracy (%) | FP16 **89.39** | Q-VLM W4A4 **81.03** | S1 note | [91](library.md#ref-91) |
| 5d | LLaVA-v1.3-13B ScienceQA IMG | accuracy (%) | FP16 **87.06** | Q-VLM W4A4 **70.82** | S1 note | [91](library.md#ref-91) |
| 5d | LLaVA-v1.3-13B ScienceQA NAT | accuracy (%) | FP16 **90.19** | Q-VLM W4A4 **82.55** | S1 note | [91](library.md#ref-91) |
| 5d | LLaVA-v1.3-13B ScienceQA Overall | accuracy (%) | FP16 **90.0** | Q-VLM W4A4 **80.8** | Fig. 5d (rounded) | [91](library.md#ref-91) |
| 5d | LLaVA-v1.3-13B ScienceQA TXT | accuracy (%) | FP16 **89.4** | AWQ W4A4 **79.5** | Fig. 5d (rounded) | [91](library.md#ref-91) |
| 5d | LLaVA-v1.3-13B ScienceQA IMG | accuracy (%) | FP16 **87.1** | AWQ W4A4 **70.8** | Fig. 5d (rounded) | [91](library.md#ref-91) |
| 5d | LLaVA-v1.3-13B ScienceQA Overall | accuracy (%) | FP16 **90.0** | AWQ W4A4 **77.9** | Fig. 5d (rounded) | [91](library.md#ref-91) |
| 5d | LLaVA-v1.3-13B | inference memory (GB) | FP16 **24** | Q-VLM W4A4 **9.6** | V-A | [91](library.md#ref-91) |
| 5d | LLaVA-v1.3-13B | inference memory (GB) | FP16 **24** | AWQ W4A4 **11.2** | Fig. 5d | [91](library.md#ref-91) |

## Figure 6

![Figure 6](../assets/en/fig06.png)

| Panel | Setting | Metric | A | B | Source | Ref |
|---|---|---|---|---|---|---|
| 6a | NQ 20 documents gold first | NQ score (score) | Original **75.7** | LongLLMLingua 3.9x cut **75.0** | S1 | [151](library.md#ref-151) |
| 6a | NQ 20 documents gold first | latency (s) | Original **4.1** | LongLLMLingua 3.9x cut **2.1** | S1 | [151](library.md#ref-151) |
| 6a | NQ 20 documents gold first | NQ score (score) | Original **75.7** | LLMLingua 2.1x cut **39.7** | Fig. 6a | [151](library.md#ref-151) |
| 6a | NQ 20 documents gold first | E2E speedup (x) | Original **1.0** | LLMLingua 2.1x cut **1.5** | Fig. 6a | [151](library.md#ref-151) |
| 6a | NQ 20 documents gold first | NQ score (score) | Original **75.7** | LongLLMLingua 2.1x cut **77.2** | Fig. 6a | [151](library.md#ref-151) |
| 6a | NQ 20 documents gold first | E2E speedup (x) | Original **1.0** | LongLLMLingua 2.1x cut **1.4** | Fig. 6a | [151](library.md#ref-151) |
| 6a | NQ 20 documents gold first | E2E speedup (x) | Original **1.0** | LongLLMLingua 3.9x cut **2.0** | Fig. 6a | [151](library.md#ref-151) |
| 6b | Llama-2-7B LongBench | mean score (score) | Full KV (16-bit) **35.19** | KIVI (2-bit, 100%) **34.97** | S1 | [49](library.md#ref-49) · [170](library.md#ref-170) |
| 6b | Llama-2-7B LongBench | mean score (score) | MiniKV (2-bit, 50%) **33.71** | H2O 15% **33.49** | S1 | [49](library.md#ref-49) · [159](library.md#ref-159) |
| 6b | Llama-2-7B LongBench | mean score (score) | Full KV (16-bit) **35.19** | MiniKV-Pyramid **34.65** | S1 | [49](library.md#ref-49) |
| 6b | Llama-2-7B LongBench | mean score (score) | Full KV (16-bit) **35.19** | SnapKV (15%) **33.60** | Fig. 6b | [49](library.md#ref-49) · [160](library.md#ref-160) |
| 6c | Vicuna-13B six tasks greedy | speedup (x) | SpS **1.88** | EAGLE-2 **4.04** | S1 | [178](library.md#ref-178) |
| 6c | Vicuna-13B six tasks greedy | acceptance length (tokens) | SpS **2.18** | EAGLE-2 **4.65** | Fig. 6c | [178](library.md#ref-178) |
| 6c | Vicuna-13B six tasks greedy | speedup (x) | SpS **1.88** | Medusa **2.07** | Fig. 6c | [178](library.md#ref-178) |
| 6c | Vicuna-13B six tasks greedy | acceptance length (tokens) | SpS **2.18** | Medusa **2.44** | Fig. 6c | [178](library.md#ref-178) |
| 6c | Vicuna-13B six tasks greedy | speedup (x) | SpS **1.88** | EAGLE **2.95** | Fig. 6c | [178](library.md#ref-178) |
| 6c | Vicuna-13B six tasks greedy | acceptance length (tokens) | SpS **2.18** | EAGLE **3.82** | Fig. 6c | [178](library.md#ref-178) |
| 6c | Vicuna-7B six tasks greedy | speedup (x) | SpS **1.76** | EAGLE-2 **3.39** | S1 | [178](library.md#ref-178) |
| 6c | Vicuna six tasks greedy | acceptance length (tokens) | EAGLE-2 7B **4.68** | EAGLE-2 13B **4.65** | S1 | [178](library.md#ref-178) |
| 6d | Llama-2-7B CNN/DM H100 greedy | ROUGE-2 (score) | LayerSkip exit 8 **0.012** | LayerSkip verified **0.078** | S1 | [189](library.md#ref-189) |
| 6d | Llama-2-13B CNN/DM H100 greedy | ROUGE-2 (score) | LayerSkip exit 15 **0.016** | LayerSkip verified **0.098** | S1 | [189](library.md#ref-189) |
| 6d | Llama-2-7B CNN/DM H100 greedy | per-token speedup (x) | Same-size AR trained without LayerSkip **1** | LayerSkip verified **1.86** | S1 | [189](library.md#ref-189) |
| 6d | Llama-2-13B CNN/DM H100 greedy | per-token speedup (x) | Same-size AR trained without LayerSkip **1** | LayerSkip verified **1.81** | S1 | [189](library.md#ref-189) |
| 6d | Llama-2-7B CNN/DM H100 greedy | ROUGE-2 (score) | AR **0.079** | LayerSkip verified **0.078** | Fig. 6d | [189](library.md#ref-189) |
| 6d | Llama-2-7B CNN/DM H100 greedy | throughput (tok/s) | Same-size AR **62.7** | LayerSkip verified **127.9** | S1 note | [189](library.md#ref-189) |
| 6d | Llama-2-13B CNN/DM H100 greedy | throughput (tok/s) | Same-size AR **37.2** | LayerSkip verified **70.2** | S1 note | [189](library.md#ref-189) |

## Figure 7

![Figure 7](../assets/en/fig07.png)

| Panel | Setting | Metric | A | B | Source | Ref |
|---|---|---|---|---|---|---|
| 7a | InfLLM-V2 8B A100 different settings | speedup (x) | Kernel peak **7.4** | Decode **2.32** | S1 | [141](library.md#ref-141) |
| 7a | MR-GPTQ 70B B200 | speedup (x) | Layer **3.6** | vLLM **2.2** | S1 | [23](library.md#ref-23) |
| 7a | V2Drop LLaVA-7B | speedup (x) | LLM **1.46** | Total **1.26** | S1 | [56](library.md#ref-56) |
| 7a | EAGLE-3 MT-Bench | throughput vs. SGLang without speculation (x) | Batch 2 **1.81** | Batch 64 **1.38** | S1 | [43](library.md#ref-43) |
| 7a | DFlash Qwen3-8B Math500 | speedup (x) | Concurrency 1 **5.1** | Concurrency 32 **2.8** | S1 | [45](library.md#ref-45) |
| 7b | EarlyTom study of VisionZip | vision encoder share of TTFT (%) | Original **36.3** | Compressed **68.4** | S1 | [57](library.md#ref-57) |
| 7b | Qwen3-235B batch 256 | relative throughput (x) | EAGLE-3 **1** | ECHO **1.14** | S1 (rounded) | [46](library.md#ref-46) |
| 7b | EarlyTom study of VisionZip | other share of TTFT (%) | Original **63.7** | Compressed **31.6** | Fig. 7b | [57](library.md#ref-57) |
| 7b | Qwen3-235B batch 256 | throughput gain vs. EAGLE-3 (%) | EAGLE-3 **0** | ECHO **14.4** | Fig. 7b / V-B | [46](library.md#ref-46) |

## Figure 8

![Figure 8](../assets/en/fig08.png)

| Panel | Setting | Metric | A | B | Source | Ref |
|---|---|---|---|---|---|---|
| 8a | MagicDec Llama-2-7B-32K batch 128 draft 2 on 8 A100s | speedup (x) | 1024 tokens **0.94** | 8000 tokens **1.60** | S1 | [44](library.md#ref-44) |

[12 plotted MagicDec points](../data/magicdec.csv) · [Verification model and assumptions](../tools/README.md)

In Fig. 8a the measured system uses eight A100s and two draft tokens. Fig. 8b models BF16 verification on one A100 with two or four draft tokens. See the [precision note](../data/README.md) for the small difference between the plotted curve and the S1 parameter approximation.

## Figure 9

![Figure 9](../assets/en/fig09.png)

| Panel | Setting | Metric | A | B | Source | Ref |
|---|---|---|---|---|---|---|
| 9b | Quest 32K budget 2048 | speedup over same-precision full KV (x) | FP16 weights **1.74** | W4 weights **2.23** | S2 | [161](library.md#ref-161) |
| 9b | LongBench | approximate mean score (score) | KIVI **35** | SnapKV + 2-bit KIVI **32** | S2 (approx.) | [49](library.md#ref-49) |
| 9b | Llama-2-7B CNN/DM | ROUGE-2 (score) | LayerSkip exit 8 **0.012** | LayerSkip verified **0.078** | S2 | [189](library.md#ref-189) |

### Figure 9a · Retention

Gain in percentage points equals 100 × (protected − comparison) / full. Each row has its own reference scale.

| Task | Comparison | Protected | Full | Gain (pp) | Ref |
|---|---:|---:|---:|---:|---|
| NQ · 20 documents | LLMLingua 3.8× · 25.5 | LongLLMLingua 3.9× · 75.0 | 75.7 | 65.4 | [151](library.md#ref-151) |
| LLaMA-7B · six tasks | ASVD 20% · 0.45 | SVD-LLM 20% · 0.55 | 0.57 | 17.5 | [34](library.md#ref-34) |
| LLaVA-7B · ScienceQA IMG | AWQ W4A4 · 67.13 | Q-VLM W4A4 · 72.48 | 87.65 | 6.1 | [91](library.md#ref-91) |
| Mistral-7B · LongBench | H₂O · 38.40 | MiniKV-Pyramid · 39.97 | 41.20 | 3.8 | [49](library.md#ref-49) |
