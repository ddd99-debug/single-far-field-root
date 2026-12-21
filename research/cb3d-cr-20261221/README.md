# CR · 真实外包络压力与镜像差室

**INCOMPLETE — OPEN**　｜　仅此轮，已暂停　｜　NOT_LEAN_FORMALIZED

一个固定的真实外包络可以允许任意预定有限次的四项同步精确减半，且四项下确界同时为零，却没有任何合法单室埋壁能让两相精确匹配。另一份构造把真实单体场和完整二重本征空间的两相射流同时校准到整条缝的每一阶。在尚未排除的外包络上，仍缺一条从同一个安全起点贯穿每一步的投影下界 (HF.21)。若它按 (HF.18) 的代价限制成立，(HF.20)–(HF.22) 就给出各阶可和的真实位移，经双侧拼合将得到完整三维 CB 的一个反例。这个条件只是一条充分路线。

[题面](problem.md) · [本轮指令原件](prompt.txt) · [物理链、公式和第一处断点](physical-gap.md) · [按依赖读证明](reading-guide.md) · [版本及审核界限](audit.md) · [实际墙钟](work-log.md)

## 哪些问题已经回答

|问题|已到达的结论|原始证明|
|---|---|---|
|共振时怎样测全壁失配|在单室正交横截模型，真实外包络的两相压力分别入室。固定耗散 Robin 误差为零等价于同一单位平面波下全复远场相等。|[R1–R2](review-robin/manuscript.md) · [双侧估计](review-glue/manuscript.md)|
|正失配会不会停在驻点|四个非整数幂在真实三维曲边成立。每个正值都有一次实法速严格下降，更新后可重算再降。|[R3–R13 和步长](review-robin/manuscript.md)|
|真外场是否选择了正确分支|五阶预处理后，首次可能的对数在十阶。另造的完整有限材料有实际非零障碍。试验起图 (4) 自身的十阶值未定。|[E、T、L](review-edge/manuscript.md) · [O6–O9](review-outer/manuscript.md)|
|任意多个精确减半是否足够|不够。FA、FBX 在取精度和步数前固定同一外包络，允许改变起始室。无论重数、谱位如何改变，都没有该包络的合法单室补全。|[FA、WC、FBX](review-unattained/manuscript.md) · [回执](review-unattained/verification.json)|
|能否连真实场的两相也逐阶调好|JA、KA 在同一实体上同时达到真实场双相全阶、完整模态对全阶和指定有限点的模态压力读数。四项每级均精确减半。路径和正起值可随要求变化。|[JA、KA](review-actual-string/manuscript.md) · [回执](review-actual-string/verification.json)|
|怎样接回无限尾|控制响应的下界已证，实际残差在可负担像空间上的投影比例仍缺下界。另有真实例子让两个压力投影相对总误差趋零。|[HF1–HF8](review-motion-02/manuscript.md) · [修订后的 RX、RZ](review-price-02/manuscript.md)|

这里的材料是有界连通开集，完整光滑单侧嵌入壁连通，自身外域连通。全程只用系数为一的指定入射。辅助外包络可有棱边。交缝几何、没有隐藏流体等是本轮构造的范围，不能加回一般唯一性题面。完整 CB、一般严格嵌套 N、一般暴露横截 X、镜像、半转 T、轴向 N₂ **均为 OPEN**。

## 最晚的作者稿

[DB1–8](author/cr-20261221/distortion.md) 在 FBX 的同一外包络上对每个有限双 Lipschitz 畸变预算给出四个正下界，并考察移动外包络、有限观测及与 KA 的选参衔接。[AB1–6](author/cr-20261221/annular-bending.md) 在附加局部条件下允许曲率按距离倒数增长，并给出累计代价下界，远场单独计价多损失一重对数。两份都是**作者证明，未获独审**。正文中的 FBX 和 KA 以各自获审的量词分别引用。

## 证据和复现

- [121 份送审输入和逐件回执](review-index.md) · [驳回、停用和未完成复审](findings.md) · [状态数据](status.json)
- [作者稿索引](author-index.md) · [冻结来源](baseline.tsv) · [原件链接查找表](original-links.tsv) · [原生账本清单](native-files.tsv)
- [计算与复现说明](reproducibility.md) · [13 项符号或有理数复算](replay/records.tsv) · [独审附算](check-files.tsv)
- [离线包](CB-CR-20261221.zip) · [SHA-256 清单](SHA256SUMS.txt) · [离线校验程序](verify-package.py)

解压后在包内执行 `python -I -B -X utf8 verify-package.py`。程序仅核对内容完整性和审核绑定，不判定证明正确性。原始组合稿很长，在 GitHub 预览被截断时请打开 Raw 或使用离线包。
