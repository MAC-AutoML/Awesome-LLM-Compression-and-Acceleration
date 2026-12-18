<div align="center">
<a href="https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/"><img width="100%" src="site/cover-zh.svg" alt="大语言模型压缩与推理加速综述"></a>
<p><strong>黄伟中 · 马跃萧 · 郑侠武 · 曹刘娟 · 纪荣嵘</strong><br><sub>厦门大学　 /　 南洋理工大学</sub></p>
<p><a href="https://arxiv.org/abs/2612.27335"><strong>📄 arXiv:2612.27335</strong></a> &nbsp; · &nbsp; <a href="https://arxiv.org/pdf/2612.27335"><strong>📥 论文 PDF</strong></a> &nbsp; · &nbsp; <a href="CITATION.bib">📝 引用本文 (BibTeX)</a></p>
<p><a href="https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/"><strong>🌐 项目主页 ↗</strong></a> &nbsp; · &nbsp; <a href="README.md">💬 English</a> &nbsp; · &nbsp; <a href="data/references.bib">📚 220 条参考文献</a> &nbsp; · &nbsp; <a href="guide/interactions.md">🧩 方法交互矩阵</a></p>
<a href="guide/library.md"><img width="24%" src="site/nav0-zh.svg" alt="文献检索"></a>
<a href="guide/benchmarks.md"><img width="24%" src="site/nav1-zh.svg" alt="实证数据"></a>
<a href="guide/figures_zh.md"><img width="24%" src="site/nav2-zh.svg" alt="双语图集"></a>
<a href="tools/README.md"><img width="24%" src="site/nav3-zh.svg" alt="开销模型"></a>
</div>

## 🧭 01　高效部署大语言模型的三个问题

静态模型开销主要来自共享权重的存储与读取，单请求开销则主要来自串行解码和不断增长的 KV 缓存。综述以请求级时延与显存分析框架为基础，将**五类模型压缩方法**、**四类推理加速方法**与服务系统联系起来。

| 核心问题 | 阅读指引 |
|:--|:--|
| **Q1**　何时选用模型压缩或推理加速？ | [判断不同负载下的瓶颈](guide/boundaries.md) · [图 7–8](guide/figures_zh.md#图-7) |
| **Q2**　如何保持关键能力？ | [分别检验推理、召回与视觉感知能力](guide/quality.md) · [图 9(a)](guide/figures_zh.md#图-9) |
| **Q3**　如何组合不同方法以提高端到端效率？ | [区分实测组合与机制推断](guide/interactions.md) · [表 S2 数据](data/interactions.csv) |

<details>
<summary><b>📄 展开阅读完整摘要</b></summary>

随着大语言模型（LLM）规模扩大，多模态上下文与推理链不断延长。静态模型开销主要来自共享权重的存储与读取，单请求开销则主要来自串行解码和不断增长的键值（KV）缓存。为降低这些开销，模型压缩通过离线优化减少权重存储需求或计算量，推理加速则在运行时减少计算量与访存量。现有综述大多分开讨论这两种范式。即使同时涵盖两者的综述，对以下三个问题的指导也较为有限。何时选用模型压缩或推理加速？如何保持关键能力？如何组合不同方法以提高端到端效率？为回答上述问题，本文从统一的部署视角综述这两种范式。第一，建立请求级时延与显存分析框架，将服务系统与九大方法家族联系起来，涵盖量化、剪枝、蒸馏、低秩分解、高效架构、提示与视觉词元压缩、KV 缓存优化、投机解码及自适应计算。结合文本与多模态基准测试结果，揭示模型架构、批大小、上下文长度与模态如何引发瓶颈转移并影响端到端收益。第二，解释为何稳定的平均指标可能掩盖多步推理、长距召回与视觉感知能力的骤降，归纳敏感单元保护、六级非均匀预算分配、误差修复、精确验证与细粒度测试等能力保持策略。第三，综合已有研究结果与基于机制的推断，构建交互矩阵，说明方法组合何时可能放大加速收益或恢复精度，何时可能导致收益递减、误差叠加或服务系统冲突。最后，提炼面向五种典型服务场景的四步部署流程，并展望四个开放研究方向。

</details>

[![图 1　模型压缩、推理加速与服务系统的演进](assets/zh/fig01.png)](guide/figures_zh.md)

| 📦 模型压缩 | ⚡ 推理加速及系统支撑 |
|:--|:--|
| [III-A　量化](guide/quantization.md) | [IV-A　提示与视觉词元压缩](guide/tokens.md) |
| [III-B　剪枝与稀疏化](guide/pruning.md) | [IV-B　KV 缓存优化](guide/cache.md) |
| [III-C　知识蒸馏](guide/distillation.md) | [IV-C　投机解码](guide/speculation.md) |
| [III-D　低秩分解](guide/low-rank.md) | [IV-D　自适应计算](guide/adaptive.md) |
| [III-E　高效架构](guide/architectures.md) | [IV-E　服务系统](guide/serving.md) |

[完整分类图](assets/zh/fig02.png)　 ·　 [15 篇相关综述](guide/surveys.md)　 ·　 [文献 CSV](data/references.csv)　 ·　 [参考文献 BibTeX](data/references.bib)

## 🚀 02　从瓶颈到部署

面向五种典型服务场景，[四步部署流程](guide/deployment.md)先**分析**显存与时延，再**检验**容易受损的能力，随后**组合**方法并核算额外开销，最后**监测**部署效果，在负载变化时重新分析瓶颈。

| 服务场景 | 优先测量 | 优化后重点检查 |
|:--|:--|:--|
| 小批量交互 | 权重读取耗时 | 多步推理与置信度校准 |
| 大批量、短上下文 | 解码计算量 | 任务准确率与尾部时延 |
| 长上下文与推理 | KV 缓存占用与解码步数 | 长距召回、数学与代码能力 |
| 多模态视觉预填充 | 视觉词元数与编码耗时 | 空间定位、文字识别与视频理解 |
| 显存受限或大型混合专家模型 | 全部权重的存储需求 | 显存峰值与推理能力 |

<details>
<summary><b>🔭 四个开放研究方向 · 第 VII-B 节</b></summary>

1. 面向硬件优化执行方式，建立统一的基准测试。
2. 预测关键能力下降的临界点，并可靠地评估这些边界。
3. 从模型设计阶段提高效率，联合优化模型压缩与推理加速。
4. 根据动态负载与智能体行为的变化，自适应调整服务策略。

</details>

[![图 10　从性能分析到部署监测的四步流程](assets/zh/fig10.png)](guide/deployment.md)

## 🧩 03　能力保持与方法组合

[![图 9　能力保持与跨家族交互矩阵](assets/zh/fig09.png)](guide/interactions.md)

交互矩阵中有 13 组潜在协同、2 组能力修复和 5 组冲突风险。[交互表](data/interactions.csv)中的 **R** 表示原研究实际测试了所列组合，共 9 组。**I** 表示根据方法机制推断，共 11 组。标记只适用于具体示例。以投机解码为例，仅加速目标模型可能使草稿耗时占比上升，同时总时延仍然下降。

[66 组对比数据](data/benchmarks.csv)按图号、模型、负载、指标、单位及文献键整理。文献库同时列出英文正文、中文正文及补充材料编号。同一篇论文可以出现在多个主题中。**Source** 指向文献记录中的来源，**Search** 按完整标题检索。

[📝 数据说明](data/README.md) · [📈 MagicDec 的 12 个读图值](data/magicdec.csv) · [🧮 式 (S1) 在线计算器](https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/#model)

## 🧮 04　本地复算

在仓库根目录运行以下命令。仅使用 Python 3.9 及以上版本的标准库，无需 GPU 或模型权重。

```bash
python3 tools/analyze.py
python3 tools/model.py --batch 32 --context 1024 --draft 4
python3 -m unittest discover -s tests
```

补充材料式 (S1) 的默认参数对应零上下文临界批量约 **31.2**，临界上下文约 **3,927** 个词元。图 8(b) 的曲线截距约为 31.32，网站提供了单独标注的[拟合选项](https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/#model)。该解析模型只描述校验阶段，实际加速还取决于接受率、草稿开销、显存容量与调度。脚本复算综述中的部分数值，原研究的训练与推理实验未在此重跑。

## 📖 05　引用与使用许可

如需引用本综述，可使用下方的 BibTeX 或下载 [CITATION.bib](CITATION.bib)。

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

使用数据时请同时引用原研究。[MIT 许可](LICENSE)适用于仓库中原创的程序和测试，论文插图及第三方内容保留各自权利。
