# Onofrei：出射主动控制的补集传播接口

2026-10-22（香港）· sub57 · ADVICE_ONLY。
Daniel Onofrei, *Active manipulation of fields modeled by the Helmholtz equation*, J. Integral Equations Appl. 26(4) (2014), 553–579, DOI 10.1216/JIE-2014-26-4-553。
[作者主页所链正式 PDF](https://www.math.uh.edu/~onofrei/JIEA-paper.pdf)；[作者来源目录](https://www.math.uh.edu/~onofrei/Research.html)。
本地 `../papers/Onofrei_2014_Helmholtz_control.txt`；实际读1–655行，含完整§§2–3及§4开头。后续数值和§5稳定性理论未读、不采用。提取有日本字体警告，但承重公式及文字可读；文件与hash已保全。

**原陈述（转述）：** §2取固定源域D_a及更小D_a'，分离的控制域D_i紧含于W_i。Theorem 2.1列D_a'的Neumann非共振与有界W_i的Dirichlet非共振，给出射控制场的边界L²近似。Corollary 2.2在目标本来解Helmholtz时给内缩D_i上的C²近似；外控制区另有其列出的B谱条件。

**证明机制：** outgoing双层势从∂D_a'产生场。Lemma 3.1用adjoint单层势；(3.12)先在源域内零，(3.13)再靠解析延拓传遍控制区补集，跳跃关系与谱条件消去所有密度。稠密范围经Tikhonov逼近，但不是精确有限源实现或统一源成本。

**本轮迁移审计：** (3.13)需要相关补集分支能从D_a'到达。三维球壳π₁=0而补集不连通，故§2对domain的simply-connected表述不能自动涵盖围源封闭collar。此处不扩大原定理、不重做整篇纠错；仅拒绝这一个无依据的外推。开放扇区与通道控制仍有准确正面作用。

共同材料内的源不能为得到任意整collar逼近而移入壁外分支。该额外源位置问题和复零壁稳定性均未付。主卡(R)/(C)是本轮接口诊断，并非本文已证明的闭复壁存在定理。

作者站确认正式版本；定向勘误检索未见明确项目。禁引检查通过。没有因此建议重复C1源合成、C067或C069支持输运。
