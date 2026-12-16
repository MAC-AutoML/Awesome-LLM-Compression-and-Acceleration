# Reading the interaction map

[Home](../README.md)　 /　 [Source data](../data/interactions.csv)　 /　 [References](library.md)

![Figure 9. Quality retention and cross-family interactions](../assets/en/fig09.png)

**R** means a cited study evaluated the combination in the example. **I** means the interaction is inferred from the components. A category applies to the particular example, not every possible pairing in the cell.

For example, faster verification may raise the fraction of time spent drafting even when total latency falls. Measure both before ruling out quantization with speculative decoding.

## Synergy

| Pair | Evidence | Example | References |
|---|:---:|---|---|
| Quant./Prune/LR + Distill./Arch. | **R** | REAP prunes experts in MoE models | [8](library.md#ref-8) · [40](library.md#ref-40) · [29](library.md#ref-29) |
| Quant./Prune/LR + Prompt/Vis. | **I** | Weight cuts may speed up decoding and token cuts may speed up prefill | [77](library.md#ref-77) · [55](library.md#ref-55) |
| Quant./Prune/LR + KV Cache | **R** | Quest vs. full KV at 32K, budget 2048 (FP16 1.74×, W4 2.23×) | [161](library.md#ref-161) · [10](library.md#ref-10) |
| Quant./Prune/LR + Serving Sys. | **R** | QServe combines low-bit weights with optimized kernels | [10](library.md#ref-10) · [73](library.md#ref-73) · [205](library.md#ref-205) |
| Distill./Arch. + Distill./Arch. | **R** | Puzzle uses distillation to search for efficient architectures | [137](library.md#ref-137) · [117](library.md#ref-117) · [146](library.md#ref-146) |
| Distill./Arch. + Prompt/Vis. | **I** | Distilled or MoE models may benefit from prefill token pruning | [107](library.md#ref-107) · [55](library.md#ref-55) |
| Distill./Arch. + KV Cache | **I** | Low-bit KV may further reduce GQA or MLA cache costs | [40](library.md#ref-40) · [139](library.md#ref-139) · [170](library.md#ref-170) |
| Distill./Arch. + Spec./Adaptive | **I** | Distilled students may benefit from speculation or CoT limits | [8](library.md#ref-8) · [178](library.md#ref-178) |
| Distill./Arch. + Serving Sys. | **I** | Hybrid or MoE models may benefit from separating prefill and decode | [74](library.md#ref-74) · [204](library.md#ref-204) |
| Prompt/Vis. + Spec./Adaptive | **I** | Pruning may cut TTFT. Speculation or length control can shorten decoding | [151](library.md#ref-151) · [178](library.md#ref-178) |
| KV Cache + Spec./Adaptive | **R** | MagicDec uses a sparse draft KV cache for long contexts | [44](library.md#ref-44) · [208](library.md#ref-208) · [17](library.md#ref-17) |
| KV Cache + Serving Sys. | **I** | Low-bit or sparse KV may reduce traffic across cache tiers | [14](library.md#ref-14) · [73](library.md#ref-73) |
| Spec./Adaptive + Serving Sys. | **R** | ECHO allocates a shared verification budget across the batch | [46](library.md#ref-46) · [205](library.md#ref-205) · [204](library.md#ref-204) |

## Repair

| Pair | Evidence | Example | References |
|---|:---:|---|---|
| Quant./Prune/LR + Quant./Prune/LR | **R** | LQER uses low-rank residuals to reduce quantization error | [124](library.md#ref-124) · [125](library.md#ref-125) · [128](library.md#ref-128) · [28](library.md#ref-28) |
| Spec./Adaptive + Spec./Adaptive | **R** | LayerSkip verification raises ROUGE-2 from 0.012 to 0.078 | [189](library.md#ref-189) · [178](library.md#ref-178) |

## Conflict

| Pair | Evidence | Example | References |
|---|:---:|---|---|
| Quant./Prune/LR + Spec./Adaptive | **I** | Faster target inference may raise draft share even as total time falls | [77](library.md#ref-77) · [178](library.md#ref-178) |
| Prompt/Vis. + Prompt/Vis. | **I** | Repeated pruning may discard useful tokens | [19](library.md#ref-19) · [56](library.md#ref-56) · [57](library.md#ref-57) |
| Prompt/Vis. + KV Cache | **I** | KV eviction can remove evidence left after prompt pruning | [149](library.md#ref-149) · [151](library.md#ref-151) |
| Prompt/Vis. + Serving Sys. | **I** | Prompt edits limit KV reuse beyond the unchanged prefix | [151](library.md#ref-151) · [205](library.md#ref-205) |
| KV Cache + KV Cache | **R** | Joint cuts can compound loss (SnapKV + 2-bit KIVI, ≈35 → 32) | [49](library.md#ref-49) · [170](library.md#ref-170) · [17](library.md#ref-17) |

