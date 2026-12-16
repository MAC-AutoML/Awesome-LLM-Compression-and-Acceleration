<div align="center">

# 大语言模型压缩与推理加速综述

**厦门大学 · 南洋理工大学 · MAC-AutoML**

黄伟中 · 马跃萧 · 郑侠武 · 曹刘娟 · 纪荣嵘

[**English**](README.md)　 ·　 [**220 条参考文献**](guide/library.md)　 ·　 [**中文图集**](guide/figures_zh.md)　 ·　 [**实证数据**](guide/benchmarks.md)　 ·　 [**方法交互矩阵**](guide/interactions.md)

</div>

[![图 1　模型压缩、推理加速与服务系统的演进](assets/zh/fig01.png)](guide/figures_zh.md)

模型装得下，为什么响应仍然慢？在低并发下，系统可能把大量时间花在读取权重上。增大批量或延长上下文后，瓶颈又可能转向 KV 缓存。本仓库按综述中的九大方法家族和服务系统整理参考文献，提供图表数据、证据来源与计算工具。

## 从三个部署问题入手

| 问题 | 分析思路 | 入口 |
|:--|:--|:--|
| **01　先优化哪里？** | 区分视觉编码、预填充、解码与额外开销 | [服务边界](guide/boundaries.md) · [开销模型](tools/model.py) |
| **02　哪些能力容易受损？** | 分别检查长距召回、推理和图像子集，避免平均分掩盖退化 | [原始分数](data/retention.csv) · [能力保持](guide/quality.md) |
| **03　方法如何组合？** | 检查是否重复削减同一阶段的耗时或连续丢弃关键证据 | [20 组交互](guide/interactions.md) · [CSV](data/interactions.csv) |

[![图 10　从性能分析到部署监测的四步流程](assets/zh/fig10.png)](guide/deployment.md)

## 方法导航

| 模型压缩 | 推理加速及系统支撑 |
|:--|:--|
| [III-A　量化](guide/quantization.md) | [IV-A　提示与视觉词元压缩](guide/tokens.md) |
| [III-B　剪枝与稀疏化](guide/pruning.md) | [IV-B　KV 缓存优化](guide/cache.md) |
| [III-C　知识蒸馏](guide/distillation.md) | [IV-C　投机解码](guide/speculation.md) |
| [III-D　低秩分解](guide/low-rank.md) | [IV-D　自适应计算](guide/adaptive.md) |
| [III-E　高效架构](guide/architectures.md) | [IV-E　服务系统](guide/serving.md) |

[完整分类图](assets/zh/fig02.png)　 ·　 [15 篇相关综述](guide/surveys.md)　 ·　 [文献 CSV](data/references.csv)　 ·　 [BibTeX](data/references.bib)

## 如何阅读实证结果

[![图 9　能力保持与跨家族交互矩阵](assets/zh/fig09.png)](guide/interactions.md)

[交互表](data/interactions.csv)中的 **R** 表示原研究实际测试了所列组合，共 9 组。**I** 表示根据方法机制推断，共 11 组。标记只适用于具体示例。以投机解码为例，仅加速目标模型可能使草稿耗时占比上升，同时总时延仍然下降。

[31 组对比数据](data/benchmarks.csv)按图号、模型、负载、指标、单位及文献键整理。文献编号沿用英文稿。同一篇论文可以出现在多个主题中。**Source** 指向文献记录中的来源，**Search** 按完整标题检索。

## 本地复算

在仓库根目录运行以下命令。仅使用 Python 3.9 及以上版本的标准库，无需 GPU 或模型权重。

```bash
python3 tools/analyze.py
python3 tools/model.py --batch 32 --context 1024 --draft 4
python3 -m unittest discover -s tests
```

补充材料式 (S1) 的默认参数对应零上下文临界批量约 **31.2**，临界上下文约 **3,927** 个词元。该解析模型只描述校验阶段，实际加速还取决于接受率、草稿开销、显存容量与调度。脚本复算综述中的部分数值，原研究的训练与推理实验未在此重跑。

使用数据时请同时引用原研究。[MIT 许可](LICENSE)适用于仓库中原创的程序和测试，论文插图及第三方内容保留各自权利。
