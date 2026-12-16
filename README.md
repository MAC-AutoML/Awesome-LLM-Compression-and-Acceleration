<div align="center">

# Model Compression and Inference Acceleration<br>for Large Language Models

**A Survey**　·　[MAC-AutoML](https://github.com/MAC-AutoML)　·　Xiamen University & Nanyang Technological University

Weizhong Huang · Yuexiao Ma · Xiawu Zheng · Liujuan Cao · Rongrong Ji

[**中文导读**](README_zh.md)　 ·　 [**220 references**](guide/library.md)　 ·　 [**Figure gallery**](guide/figures.md)　 ·　 [**Benchmarks**](guide/benchmarks.md)　 ·　 [**Interaction map**](guide/interactions.md)

</div>

[![Figure 1. The evolution of model compression, inference acceleration and serving systems](assets/en/fig01.png)](guide/figures.md)

What should you optimize first when a model fits in memory but responds too slowly? A short request may spend most of its time reading weights. A long prompt or a larger batch can move the bottleneck to the KV cache. This companion connects **nine method families** with the serving systems that turn local savings into end-to-end gains.

## Three questions for deployment

| Question | Where to start | Try it |
|:--|:--|:--|
| **01　What limits speed?** | Separate visual encoding, prefill, decoding and overhead. | [Serving boundaries](guide/boundaries.md) · [Cost model](tools/model.py) |
| **02　Which skills are at risk?** | Check recall, reasoning and visual subsets before relying on a mean score. | [Quality evidence](guide/benchmarks.md#figure-9) · [Raw scores](data/retention.csv) |
| **03　Which methods work together?** | Check whether both methods remove the same work or discard the same evidence. | [20 interactions](guide/interactions.md) · [CSV](data/interactions.csv) |

[![Figure 10. A four-step workflow from profiling to deployment](assets/en/fig10.png)](guide/deployment.md)

## Browse by method

Select a topic for the papers cited in that section. A paper can appear in multiple lists.

| Model compression | Inference acceleration |
|:--|:--|
| [**III-A**　Quantization](guide/quantization.md) | [**IV-A**　Prompt and visual-token compression](guide/tokens.md) |
| [**III-B**　Pruning and sparsity](guide/pruning.md) | [**IV-B**　KV-cache optimization](guide/cache.md) |
| [**III-C**　Knowledge distillation](guide/distillation.md) | [**IV-C**　Speculative decoding](guide/speculation.md) |
| [**III-D**　Low-rank decomposition](guide/low-rank.md) | [**IV-D**　Adaptive computation](guide/adaptive.md) |
| [**III-E**　Efficient architectures](guide/architectures.md) | [**IV-E**　Serving systems · shared infrastructure](guide/serving.md) |

[Full taxonomy](assets/en/fig02.png)　 ·　 [15 related surveys](guide/surveys.md)　 ·　 [References CSV](data/references.csv)　 ·　 [BibTeX](data/references.bib)

<details>
<summary><b>Selected implementations from the original teams</b></summary>

- **Weights**　[SparseGPT](https://github.com/IST-DASLab/sparsegpt) · [QServe](https://github.com/mit-han-lab/omniserve)
- **Context**　[LLMLingua](https://github.com/microsoft/LLMLingua) · [Quest](https://github.com/mit-han-lab/Quest)
- **Decoding**　[LayerSkip](https://github.com/facebookresearch/LayerSkip) · [EAGLE](https://github.com/SafeAILab/EAGLE)
- **Serving**　[vLLM](https://github.com/vllm-project/vllm) · [SGLang](https://github.com/sgl-project/sglang)

Each project has its own license and hardware requirements.
</details>

## Read the evidence

[![Figure 9. Capability retention, joint experiments and the six-group interaction map](assets/en/fig09.png)](guide/interactions.md)

**9 reported configurations · 11 inferred interactions.** The evidence labels in [Table S2's companion](guide/interactions.md) apply to individual examples. A potential conflict flags a condition to test. For example, the fraction of time spent drafting can rise even as a faster target reduces total latency.

[Figure 5 · Compression](guide/benchmarks.md#figure-5)　 /　 [6 · Acceleration](guide/benchmarks.md#figure-6)　 /　 [7 · System effects](guide/benchmarks.md#figure-7)　 /　 [8 · Crossover](guide/benchmarks.md#figure-8)　 /　 [9 · Quality](guide/benchmarks.md#figure-9)

## Run the analysis

From the repository root, use Python 3.9+ with the standard library. No GPU, model weights or network connection are required.

```bash
python3 tools/analyze.py
python3 tools/model.py --batch 32 --context 1024 --draft 4
python3 -m unittest discover -s tests
```

The first command checks the evidence sources and recomputes selected comparisons. The second estimates an idealized verification boundary for a dense model. With the defaults in supplementary Eq. (S1), the critical batch at zero context is **31.2** and the asymptote is **3,927 tokens**. Draft cost, acceptance, capacity and scheduling also matter for observed speedups.

| Resource | What it contains |
|:--|:--|
| [Numerical comparisons](data/benchmarks.csv) | 31 selected pairs from Figs. 5–9, with workload, metric, units and source keys |
| [Retention inputs](data/retention.csv) | Four triplets for Fig. 9a, normalized within each task |
| [Analytical tools](tools/README.md) | Request latency, memory, stage speedup and verification crossover |
| [Reading room](guide/library.md) | All 220 references in English citation order, including reports and prior surveys |

Values come from the studies cited in the survey. The scripts reproduce selected calculations and do not rerun the original experiments. Source links use the bibliographic records where available. Other links are labeled **Search**.

## Citation and reuse

If this resource helps your work, cite the survey by title and authors above and link to the [repository](https://github.com/MAC-AutoML/Awesome-LLM-Compression-and-Acceleration). Please cite the original studies when using their results. For a correction, include the figure, reference key and original source in an [issue](https://github.com/MAC-AutoML/Awesome-LLM-Compression-and-Acceleration/issues).

The [MIT license](LICENSE) covers the original software in `tools/` and `tests/`. Survey figures and third-party material retain their respective rights.
