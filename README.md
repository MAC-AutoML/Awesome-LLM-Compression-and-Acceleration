<div align="center">
<a href="https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/"><img width="100%" src="site/cover.svg" alt="Model Compression and Inference Acceleration for Large Language Models: A Survey"></a>
<p><strong>Weizhong Huang · Yuexiao Ma · Xiawu Zheng · Liujuan Cao · Rongrong Ji</strong><br><sub>Xiamen University　 /　 Nanyang Technological University</sub></p>
<p><a href="https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/"><strong>🌐 Interactive website ↗</strong></a> &nbsp; · &nbsp; <a href="README_zh.md">💬 中文导读</a> &nbsp; · &nbsp; <a href="data/references.bib">📚 BibTeX</a> &nbsp; · &nbsp; <a href="guide/interactions.md">🧩 Interaction map</a></p>
<a href="guide/library.md"><img width="24%" src="site/nav0.svg" alt="Reading room"></a>
<a href="guide/benchmarks.md"><img width="24%" src="site/nav1.svg" alt="Benchmarks"></a>
<a href="guide/figures.md"><img width="24%" src="site/nav2.svg" alt="Figure atlas"></a>
<a href="tools/README.md"><img width="24%" src="site/nav3.svg" alt="Cost model"></a>
</div>

## 🧭 01　How the field evolved

What should you optimize first when a model fits in memory but responds too slowly? A short request may spend most of its time reading weights. A long prompt or a larger batch can move the bottleneck to the KV cache. This companion connects **nine method families** with the serving systems that turn local savings into end-to-end gains.

[![Figure 1. The evolution of model compression, inference acceleration and serving systems](assets/en/fig01.png)](guide/figures.md)

Select a topic for the papers cited in that section. A paper can appear in multiple lists.

| 📦 Model compression | ⚡ Inference acceleration |
|:--|:--|
| [**III-A**　Quantization](guide/quantization.md) | [**IV-A**　Prompt and visual-token compression](guide/tokens.md) |
| [**III-B**　Pruning and sparsity](guide/pruning.md) | [**IV-B**　KV-cache optimization](guide/cache.md) |
| [**III-C**　Knowledge distillation](guide/distillation.md) | [**IV-C**　Speculative decoding](guide/speculation.md) |
| [**III-D**　Low-rank decomposition](guide/low-rank.md) | [**IV-D**　Adaptive computation](guide/adaptive.md) |
| [**III-E**　Efficient architectures](guide/architectures.md) | [**IV-E**　Serving systems · shared infrastructure](guide/serving.md) |

[Full taxonomy](assets/en/fig02.png)　 ·　 [15 related surveys](guide/surveys.md)　 ·　 [References CSV](data/references.csv)　 ·　 [BibTeX](data/references.bib)

<details>
<summary><b>🛠️ Selected implementations from the original teams</b></summary>

- **Weights**　[SparseGPT](https://github.com/IST-DASLab/sparsegpt) · [QServe](https://github.com/mit-han-lab/omniserve)
- **Context**　[LLMLingua](https://github.com/microsoft/LLMLingua) · [Quest](https://github.com/mit-han-lab/Quest)
- **Decoding**　[LayerSkip](https://github.com/facebookresearch/LayerSkip) · [EAGLE](https://github.com/SafeAILab/EAGLE)
- **Serving**　[vLLM](https://github.com/vllm-project/vllm) · [SGLang](https://github.com/sgl-project/sglang)

Each project has its own license and hardware requirements.
</details>

## 🚀 02　From bottleneck to deployment

Use Fig. 10 to choose where to intervene, then check Fig. 9 for interactions and quality risks.

[![Figure 10. A four-step workflow from profiling to deployment](assets/en/fig10.png)](guide/deployment.md)

## 🧩 03　Quality and composition

[![Figure 9. Capability retention, joint experiments and the six-group interaction map](assets/en/fig09.png)](guide/interactions.md)

**9 reported configurations · 11 inferred interactions.** The evidence labels in [Table S2's companion](guide/interactions.md) apply to individual examples. A potential conflict flags a condition to test. For example, the fraction of time spent drafting can rise even as a faster target reduces total latency.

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

If this resource helps your work, cite *Model Compression and Inference Acceleration for Large Language Models: A Survey* by the authors above and link to the [repository](https://github.com/MAC-AutoML/Awesome-LLM-Compression-and-Acceleration). Please cite the original studies when using their results. For a correction, include the figure, reference key and original source in an [issue](https://github.com/MAC-AutoML/Awesome-LLM-Compression-and-Acceleration/issues).

The [MIT license](LICENSE) covers the original software in `tools/` and `tests/`. Survey figures and third-party material retain their respective rights.
