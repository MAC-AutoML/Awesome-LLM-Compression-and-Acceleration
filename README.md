<div align="center">
<a href="https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/"><img width="100%" src="site/cover.svg" alt="Model Compression and Inference Acceleration for Large Language Models: A Survey"></a>
<p><strong>Weizhong Huang · Yuexiao Ma · Xiawu Zheng · Liujuan Cao · Rongrong Ji</strong><br><sub>Xiamen University　 /　 Nanyang Technological University</sub></p>
<p><a href="https://arxiv.org/abs/2612.27335"><strong>📄 arXiv:2612.27335</strong></a> &nbsp; · &nbsp; <a href="https://arxiv.org/pdf/2612.27335"><strong>📥 Paper PDF</strong></a> &nbsp; · &nbsp; <a href="CITATION.bib">📝 Cite this survey (BibTeX)</a></p>
<p><a href="https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/"><strong>🌐 Interactive website ↗</strong></a> &nbsp; · &nbsp; <a href="README_zh.md">💬 中文导读</a> &nbsp; · &nbsp; <a href="data/references.bib">📚 220 references</a> &nbsp; · &nbsp; <a href="guide/interactions.md">🧩 Interaction map</a></p>
<a href="guide/library.md"><img width="24%" src="site/nav0.svg" alt="Reading room"></a>
<a href="guide/benchmarks.md"><img width="24%" src="site/nav1.svg" alt="Benchmarks"></a>
<a href="guide/figures.md"><img width="24%" src="site/nav2.svg" alt="Figure atlas"></a>
<a href="tools/README.md"><img width="24%" src="site/nav3.svg" alt="Cost model"></a>
</div>

## 🧭 01　Three questions for efficient LLM deployment

Shared weights account for most static costs. Sequential decoding and a growing KV cache drive the cost of each request. The survey connects **five model compression families** and **four inference acceleration families** through a common model of request latency and memory use.

| Question | Where to look |
|:--|:--|
| **Q1**　When should practitioners choose model compression or inference acceleration? | [Profile the bottleneck across workloads](guide/boundaries.md) · [Figs. 7–8](guide/benchmarks.md#figure-7) |
| **Q2**　How can they preserve key capabilities? | [Check reasoning, recall and vision separately](guide/quality.md) · [Fig. 9a](guide/benchmarks.md#figure-9) |
| **Q3**　How can they combine methods to improve end-to-end efficiency? | [Compare reported and inferred interactions](guide/interactions.md) · [Table S2 data](data/interactions.csv) |

<details>
<summary><b>📄 Read the full abstract</b></summary>

As large language models (LLMs) scale, multimodal contexts and reasoning chains grow longer. Shared weights dominate static costs, while sequential decoding and growing key-value (KV) caches drive per-request costs. To lower these costs, model compression reduces weight storage or computation offline, while inference acceleration cuts computation and memory traffic at runtime. Most surveys treat the two paradigms separately. Even those covering both offer limited guidance on three questions. When should practitioners choose model compression or inference acceleration? How can they preserve key capabilities? How can they combine methods to improve end-to-end efficiency? To answer these questions, we survey both paradigms from a unified deployment perspective. First, we develop a request-level latency and memory framework linking serving systems to nine method families: quantization, pruning, distillation, low-rank decomposition, efficient architectures, prompt and visual-token compression, KV-cache optimization, speculative decoding, and adaptive computation. Drawing on text and multimodal benchmarks, we show how architecture, batch size, context length, and modality shift bottlenecks and affect end-to-end gains. Second, we explain why stable averages can mask sharp declines in multi-step reasoning, long-range recall, and visual perception. We review safeguards including sensitive-unit protection, nonuniform budget allocation at six levels, error repair, exact verification, and fine-grained testing. Third, we synthesize reported results and mechanism-based assessments in an interaction matrix showing when combinations may amplify speedups, restore accuracy, yield diminishing returns, compound errors, or cause system conflicts. Finally, we derive a four-step deployment workflow for five serving scenarios and outline four open research directions.

</details>

[![Figure 1. The evolution of model compression, inference acceleration and serving systems](assets/en/fig01.png)](guide/figures.md)

Select a topic for the papers cited in that section. A paper can appear in multiple lists.

| 📦 Model compression | ⚡ Inference acceleration |
|:--|:--|
| [**III-A**　Quantization](guide/quantization.md) | [**IV-A**　Prompt and visual-token compression](guide/tokens.md) |
| [**III-B**　Pruning and sparsity](guide/pruning.md) | [**IV-B**　KV-cache optimization](guide/cache.md) |
| [**III-C**　Knowledge distillation](guide/distillation.md) | [**IV-C**　Speculative decoding](guide/speculation.md) |
| [**III-D**　Low-rank decomposition](guide/low-rank.md) | [**IV-D**　Adaptive computation](guide/adaptive.md) |
| [**III-E**　Efficient architectures](guide/architectures.md) | [**IV-E**　Serving systems · shared infrastructure](guide/serving.md) |

[Full taxonomy](assets/en/fig02.png)　 ·　 [15 related surveys](guide/surveys.md)　 ·　 [References CSV](data/references.csv)　 ·　 [Reference list (BibTeX)](data/references.bib)

<details>
<summary><b>🛠️ Selected implementations from the original teams</b></summary>

- **Weights**　[SparseGPT](https://github.com/IST-DASLab/sparsegpt) · [QServe](https://github.com/mit-han-lab/omniserve)
- **Context**　[LLMLingua](https://github.com/microsoft/LLMLingua) · [Quest](https://github.com/mit-han-lab/Quest)
- **Decoding**　[LayerSkip](https://github.com/facebookresearch/LayerSkip) · [EAGLE](https://github.com/SafeAILab/EAGLE)
- **Serving**　[vLLM](https://github.com/vllm-project/vllm) · [SGLang](https://github.com/sgl-project/sglang)
- **[ReMynd](https://remyndai.com)** - Desktop app that gives your computer local photographic memory for you and your AI agents. Stored on your computer by default, with local transcription and zero-retention cloud AI endpoints.

Each project has its own license and hardware requirements.
</details>

## 🚀 02　From bottleneck to deployment

Start with the [deployment workflow](guide/deployment.md) for your workload. **Profile** memory and latency, **test** the skills most at risk, **combine** methods and measure their overhead, then **monitor** the deployment and repeat when the workload shifts.

| Serving scenario | What to measure first | What to check after optimization |
|:--|:--|:--|
| Small interactive batches | Time spent reading weights | Multi-step reasoning and calibration |
| Large batches with short contexts | Decode compute | Accuracy and tail latency |
| Long contexts and reasoning | KV memory and decoding steps | Long-range recall, math and code |
| Multimodal prefill | Visual token count and encoder time | Spatial grounding, OCR and video understanding |
| Memory-constrained or large MoE models | Total stored weights | Peak GPU memory and reasoning quality |

<details>
<summary><b>🔭 Four open research directions · Section VII-B</b></summary>

1. Align kernels with hardware and compare systems on shared benchmarks.
2. Predict when capabilities will degrade and test those limits reliably.
3. Design efficient models and optimize compression and acceleration together.
4. Adapt serving policies as workloads and agent behavior change.

</details>

[![Figure 10. A four-step workflow from profiling to deployment](assets/en/fig10.png)](guide/deployment.md)

## 🧩 03　Quality and composition

[![Figure 9. Capability retention, joint experiments and the six-group interaction map](assets/en/fig09.png)](guide/interactions.md)

The matrix groups 20 examples into **13 potential synergies, 2 quality repairs and 5 conflict risks**. Published studies evaluated 9 combinations. The other 11 assessments follow from how the methods work.

The evidence labels in [Table S2's companion](guide/interactions.md) apply to individual examples. A potential conflict flags a condition to test. For example, the fraction of time spent drafting can rise even as a faster target reduces total latency.

[Figure 5 · Compression](guide/benchmarks.md#figure-5)　 /　 [6 · Acceleration](guide/benchmarks.md#figure-6)　 /　 [7 · System effects](guide/benchmarks.md#figure-7)　 /　 [8 · Crossover](guide/benchmarks.md#figure-8)　 /　 [9 · Quality](guide/benchmarks.md#figure-9)

[📝 Data notes](data/README.md)　 ·　 [📈 12 MagicDec points](data/magicdec.csv)　 ·　 [🧮 Try Eq. (S1) online](https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/#model)

## 🧮 04　Reproduce the calculations

From the repository root, use Python 3.9+ with the standard library. No GPU, model weights or network connection are required.

```bash
python3 tools/analyze.py
python3 tools/model.py --batch 32 --context 1024 --draft 4
python3 -m unittest discover -s tests
```

The first command checks citation keys and table structure and recomputes selected comparisons. The second estimates an idealized verification boundary for a dense model. With the defaults in supplementary Eq. (S1), the critical batch at zero context is **31.2** and the asymptote is **3,927 tokens**. A [precision note](data/README.md) explains the small difference from the Fig. 8b curve. Draft cost, acceptance, capacity and scheduling also matter for observed speedups.

| Resource | What it contains |
|:--|:--|
| 📊 [Numerical comparisons](data/benchmarks.csv) | 66 comparisons from Figs. 5–9, with workload, metric, units and source keys |
| 🎯 [Retention inputs](data/retention.csv) | Four triplets for Fig. 9a, normalized within each task |
| 🧮 [Analytical tools](tools/README.md) | Request latency, memory, stage speedup and verification crossover |
| 📚 [Reading room](guide/library.md) | 220 references with English, Chinese and supplementary numbering |

Values come from the studies cited in the survey. The scripts reproduce selected calculations and do not rerun the original experiments. Source links use the bibliographic records where available. Other links are labeled **Search**.

## 📖 05　Citation and reuse

To cite the [survey](https://arxiv.org/abs/2612.27335), use the entry below or download [CITATION.bib](CITATION.bib).

```bibtex
@misc{huang2026modelcompression,
  title         = {{Model Compression and Inference Acceleration for Large Language Models: A Survey}},
  author        = {Huang, Weizhong and Ma, Yuexiao and Zheng, Xiawu and Cao, Liujuan and Ji, Rongrong},
  year          = {2026},
  eprint        = {2612.27335},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG},
  doi           = {10.48550/arXiv.2612.27335},
  url           = {https://arxiv.org/abs/2612.27335}
}
```

Please cite the original studies when using their results. For a correction, include the figure, reference key and original source in an [issue](https://github.com/MAC-AutoML/Awesome-LLM-Compression-and-Acceleration/issues).

The [MIT license](LICENSE) covers the original software in `tools/` and `tests/`. Survey figures and third-party material retain their respective rights.
