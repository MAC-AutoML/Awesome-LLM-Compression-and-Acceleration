<div align="center">
<a href="https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/"><img width="100%" src="site/cover-zh.svg" alt="大语言模型压缩与推理加速综述"></a>
<p><strong>黄伟中 · 马跃萧 · 郑侠武 · 曹刘娟 · 纪荣嵘</strong><br><sub>厦门大学　 /　 南洋理工大学</sub></p>
<p><a href="https://mac-automl.github.io/Awesome-LLM-Compression-and-Acceleration/"><strong>🌐 项目主页 ↗</strong></a> &nbsp; · &nbsp; <a href="README.md">💬 English</a> &nbsp; · &nbsp; <a href="data/references.bib">📚 BibTeX</a> &nbsp; · &nbsp; <a href="guide/interactions.md">🧩 方法交互矩阵</a></p>
<a href="guide/library.md"><img width="24%" src="site/nav0-zh.svg" alt="文献检索"></a>
<a href="guide/benchmarks.md"><img width="24%" src="site/nav1-zh.svg" alt="实证数据"></a>
<a href="guide/figures_zh.md"><img width="24%" src="site/nav2-zh.svg" alt="双语图集"></a>
<a href="tools/README.md"><img width="24%" src="site/nav3-zh.svg" alt="开销模型"></a>
</div>

## 🧭 01　技术演进

模型装得下，为什么响应仍然慢？在低并发下，系统可能把大量时间花在读取权重上。增大批量或延长上下文后，瓶颈又可能转向 KV 缓存。本仓库按综述中的九大方法家族和服务系统整理参考文献，提供图表数据、证据来源与计算工具。

[![图 1　模型压缩、推理加速与服务系统的演进](assets/zh/fig01.png)](guide/figures_zh.md)

| 📦 模型压缩 | ⚡ 推理加速及系统支撑 |
|:--|:--|
| [III-A　量化](guide/quantization.md) | [IV-A　提示与视觉词元压缩](guide/tokens.md) |
| [III-B　剪枝与稀疏化](guide/pruning.md) | [IV-B　KV 缓存优化](guide/cache.md) |
| [III-C　知识蒸馏](guide/distillation.md) | [IV-C　投机解码](guide/speculation.md) |
| [III-D　低秩分解](guide/low-rank.md) | [IV-D　自适应计算](guide/adaptive.md) |
| [III-E　高效架构](guide/architectures.md) | [IV-E　服务系统](guide/serving.md) |

[完整分类图](assets/zh/fig02.png)　 ·　 [15 篇相关综述](guide/surveys.md)　 ·　 [文献 CSV](data/references.csv)　 ·　 [BibTeX](data/references.bib)

## 🚀 02　从瓶颈到部署

用图 10 选择优化阶段，再结合图 9 判断组合风险。

[![图 10　从性能分析到部署监测的四步流程](assets/zh/fig10.png)](guide/deployment.md)

## 🧩 03　能力保持与方法组合

[![图 9　能力保持与跨家族交互矩阵](assets/zh/fig09.png)](guide/interactions.md)

[交互表](data/interactions.csv)中的 **R** 表示原研究实际测试了所列组合，共 9 组。**I** 表示根据方法机制推断，共 11 组。标记只适用于具体示例。以投机解码为例，仅加速目标模型可能使草稿耗时占比上升，同时总时延仍然下降。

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

使用数据时请同时引用原研究。[MIT 许可](LICENSE)适用于仓库中原创的程序和测试，论文插图及第三方内容保留各自权利。
