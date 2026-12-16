# How to interpret the data

[Reading room](../guide/library.md) · [Benchmark notes](../guide/benchmarks.md) · [Interaction map](../guide/interactions.md)

| File | Coverage | Reading convention |
|---|---|---|
| [references.csv](references.csv) | 220 main references, including all 43 supplementary references | `id` is the English main number, `zh_id` is the Chinese main number and `supp_id` is blank if absent from the supplement. The English and Chinese main texts share the same numbering, including Xia [69] and Zhou [70]. |
| [references.bib](references.bib) | Cited entries in English order | Use citation keys to join files. The IEEE bibliography style control is excluded. |
| [benchmarks.csv](benchmarks.csv) | 66 selected comparisons | `location` identifies the figure, section or supplementary table. A and B can be different scopes or workloads. Count comparisons, not independent experiments. |
| [magicdec.csv](magicdec.csv) | Fig. 8a, MagicDec, Llama-2-7B-32K, eight A100s, two draft tokens | The 12 plotted points were read from the vector paths to two decimals. Table S1 directly supplies two of these values at batch 128. |
| [retention.csv](retention.csv) | Four Fig. 9a triplets from the Table S1 note | Compute 100 × (protected − comparator) / full in percentage points. |
| [interactions.csv](interactions.csv) | All 20 active cells in Table S2 | R marks a reported combination, I marks an inference for the stated example. The serving-system diagonal is empty. |

## Precision and baselines

- **Fig. 5d.** ScienceQA NAT is natural science. TXT and IMG describe contexts that can overlap. Use 89.39 − 81.03 and 87.06 − 70.82 from the S1 note to obtain 8.36 and 16.24 percentage points. Subtracting the rounded image bars would instead give 16.3. The overall loss is 9.2 points. Fig. 9a uses the **7B** model for IMG, whereas Fig. 5d uses **13B**.
- **Fig. 6.** The 2.1× blind cut in Fig. 6a scores 39.7. The 3.8× blind cut in Fig. 9a scores 25.5. MiniKV and MiniKV-Pyramid are separate variants. LayerSkip speedups of 1.86× and 1.81× use mean time per token against same-size AR models trained without LayerSkip. The separate throughput comparison cannot recover those ratios.
- **Figs. 7–8.** InfLLM-V2 reports kernel and decode gains under different settings. ECHO's 14.4% throughput gain gives 1.144×, displayed as 1.14×. The analytical verification boundary in Fig. 8b uses a different model and hardware setup from Fig. 8a.
- **Fig. 9b.** Quest is measured against full KV at each precision. The KIVI conflict example uses approximate scores of 35 and 32. It is distinct from the precise 34.97 in Fig. 6b.

The tables document the survey's evidence. They do not reproduce model training or inference runs. Some figure elements are illustrative or unlabeled. See the original [figures](../guide/figures.md) for the complete visual record.

## Fig. 8b precision note

The default calculation uses Supplementary Eq. (S1) with 16.06 GB of weights and approximately 16.06 GFLOP per position. For four draft tokens this gives a critical batch of 31.20 at zero context and an asymptote of 3,927.2 tokens.

The original vector curves have zero-context intercepts of about 31.32 and 52.20 for four and two draft tokens. Holding the other parameters fixed, **16.00 GFLOP per position** fits these curves to within 0.04 batch units at the visible vector vertices. This value is inferred from the artwork. It gives 31.317 and 3,912.5 tokens for four draft tokens. Both calculations agree with the survey's rounded values of about 31 and 3.9K.

To compare both, run `python3 tools/model.py --context 0 --draft 4` with and without `--gflop 16.00`. The website labels the fitted option separately.

Fig. 5b also labels MiniLLM's SelfInst score of 23.2. The paired CSV omits this single score because the corresponding SFT bar has no printed value.
