# 复现与数据来源

## 离线内容核验

在解压目录 CB-CR-20261221 内，或仓库本阶段目录中运行

```text
python -I -B -X utf8 verify-package.py
```

只用 Python 标准库。逐项检查 SHA256SUMS.txt、包内目录、题令散列、已知状态、输入文件与实际送审内容、运行标识、服务回执、工作文件、主子账本、附算表和计算复放表。若目录中有发布的 ZIP，还会把其中每个条目与旁边的文件比对。清单不可能包含自身和内嵌它的 ZIP，ZIP 的散列另见仓库 map-index.tsv 及发布回读记录。仅核对本地清单不能证明外部来源，应从固定的 Git 提交取得副本。程序不作数学判定。

## 符号及有理数计算

实跑环境为 CPython 3.12.14、SymPy 1.14.0、mpmath 1.3.0。在可运行受信任 Python 文件的干净环境中执行

```text
python -I -B -X utf8 replay-algebra.py
```

只对 [records.tsv](replay/records.tsv) 明列的 13 个输入复放，以 LF 归一的标准输出对比散列。复放程序不运行历史版本、服务请求或恢复脚本。若库版本不同，表达式排序发生变化也可能导致散列改变。单项的输入、退出码和实测输出均在该表。另保留 [67 份独审附算](check-files.tsv)，按实际运行号绑定，未把它们算作新的独审回执。

- [edge-poles](replay/edge-poles.txt) 用有理级数夹住首根、极点差和 HT 量；[edge-ten](replay/edge-ten.txt) 和 [edge-check](replay/edge-check.txt) 复算 T4 和 P5。这里没有对 (4) 的远场做数值近似认证。
- [outer-rim-fourteen](replay/outer-rim-fourteen.txt)、[outer-rim-lattice](replay/outer-rim-lattice.txt) 和 [outer-plane-log](replay/outer-plane-log.txt) 对应角阶系数及退化检验。[cap_ray](replay/cap_ray.txt) 对应半径 12 的有限区间证书，输入与余项在[证明](author/cr-20261221/cap-ray.md)和[源代码](author/cr-20261221/cap_ray.py)中。
- [contact_series](replay/contact_series.txt)、[parabola-check](replay/parabola-check.txt)、[edge-star](replay/edge-star.txt)、[edge-star-v2](replay/edge-star-v2.txt)、[turn-eight](replay/turn-eight.txt)、[six-return](replay/six-return.txt) 分属各自局部推导。输出的系数不能替代全空间算子估计。特别是后期回返计算尚无完整独审。

## 版本和读数

[base 文件和行号](baseline.tsv) 使用冻结提交 27d5735e82224fea3a5ded11f7f2afac92c53b02。共 101 个别名，对应 97 个 Git 路径。提取整文件时保留原字节，提取 8 条单行 JSONL 时按一行末尾一个 LF 保存。 [源校验](source-checks.tsv) 列出 Git 全文件及所用字节各自的 SHA-256。历史整库未重复打入本包。组合稿中实际用到的原始历史材料可按固定链接取回。

[作者文件表](author-files.tsv) 保留工作目录相对来源，含旧稿和失败尝试。[原生输入表](native-inputs.tsv) 将题面及组合证明对应到生成端原输入。[原生账本](native-files.tsv) 将每一份数据文件对应到记录数和散列。检索失败也原样保留。审核输入中原来的相对链接未改动，[查找表](original-links.tsv) 给出原始目录语境以外的同名查找路径，只为导航，不能据此把最新同名文件视为当时已审的版本。

[发布工具](toolchain) 保留本轮的收集、校验、索引与独立回读程序，使用原工作区布局。带有提交、服务与网络操作的脚本属于过程记录。复现数学计算与验证离线内容仅需上面两条命令。Git 远端的最终回读记录在提交后生成，不会反向嵌入正在校验的提交。
