# Venue 格式核对：标题大小写、图表名、参考文献

先读 [venue 指南索引](venue-guides/index.md) 中对应条目，再用官方模板与 Author Guidelines 核实。下表是常见出版体系的**默认惯例**，仅作初判；与官方模板或指南冲突时以官方为准。

## 按出版体系的常见惯例

| 体系 | 典型 venue | 论文标题 | 章节标题 | 图表名 | 参考文献 |
| --- | --- | --- | --- | --- | --- |
| IEEE (IEEEtran) | INFOCOM、ICDE、ICASSP、IEEE 期刊、DATE | Title Case | 一级标题模板自动大写（全大写/小型大写），二级以下 Title Case | 图注在图下 `Fig. 1.`；表名在表上，模板默认 `TABLE I` 罗马数字、标题大写 | `IEEEtran.bst` 数字编号，按引用顺序；作者名缩写，期刊名缩写 |
| ACM (acmart) | KDD、WWW、SIGIR、CCS、CHI、MM、ICSE/FSE | Title Case | Title Case | `Figure 1:` 图注在图下；`Table 1:` 表名在表上 | `ACM-Reference-Format.bst`；camera-ready 需 DOI；需 CCS Concepts 与 keywords |
| CVF (cvpr.sty) | CVPR、ICCV | Title Case | Title Case | `Figure 1.` 图下；`Table 1.` 表上 | `ieeenat_fullname` 或模板指定 bst，数字编号 |
| Springer LNCS | ECCV、部分理论与安全会议 | Title Case | Title Case | `Fig. 1.` 图下；`Table 1.` 表上 | `splncs04.bst` 数字编号 |
| ACL 系列 (acl.sty) | ACL、EMNLP、NAACL、COLING | Title Case | Title Case | `Figure 1:` 图下；`Table 1:` 表上 | `acl_natbib.bst` 作者-年份，`\citet`/`\citep`；强制 Limitations 章节 |
| ML 会议 | NeurIPS、ICML、ICLR | 按模板（NeurIPS/ICML 多为 Title Case；ICLR 模板标题全大写由样式处理） | 按模板，NeurIPS 常用 Sentence case | 图注在图下；表名在表上 | natbib 作者-年份（ICML/ICLR 指定 bst）；NeurIPS 允许任意一致格式 |
| AAAI / IJCAI | AAAI、IJCAI | Title Case | Title Case | 图下表上 | AAAI 用 `aaai*.bst` 作者-年份；IJCAI 用 `named.bst` |

## 核对方法

1. **标题大小写。** 对照官方模板示例判断用 Title Case 还是 Sentence case。Title Case 下冠词、短介词（a, an, the, of, in, on, for, to, and, but, or）除首词外小写；连字符复合词两部分通常都大写（Self-Supervised）。检查全部章节标题风格统一。
2. **图表名。** 核对：标签字样（Fig./Figure、TABLE/Table）、编号形式（阿拉伯/罗马）、分隔符（`.` 或 `:`）、位置（图下表上）、图注句末标点。不要手工改写 caption 前缀——应由模板生成；若发现用 `\captionsetup` 或 `caption` 包改了格式，检查是否违反模板。
3. **参考文献格式。** 确认使用的 `.bst` 是模板指定的；正文引用风格（数字 / 作者-年份）一致；条目字段完整度统一（会议名全称或统一缩写、页码、DOI）；专有名词在 bib 中用 `{}` 保护大小写。
4. **记录依据。** 报告中写明依据的是哪份官方模板或指南页面，以及查阅日期。
