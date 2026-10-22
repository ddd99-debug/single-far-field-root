**任意参考壁的单波局部唯一性，与完整共振源预算的界限**

2026-10-21；原生 sub56；ADVICE_ONLY、UNIQUENESS_ONLY。正文为文献接口判断，非新 fact；未重新证明 C137 或 R019→C135。

答案是**有一般参考壁附近的非线性局部唯一性，也有条件定量稳定性；本次没有取得保留非零完整共振核的新源分离接口**。前者已在 SURVEY/GM 中，不能登记成新发现。新增阅读澄清了定量机制的承重谱条件，以及一个后续论文正式版本的收窄。

Stefanov–Uhlmann 的 Theorem 1 固定任意 \(k>0,d\)，对 \(C^2\) 障碍及连通自身外域，若共同包络 \(O_-\subset O_j\subset O_+\) 满足 \(|O_+\setminus O_-|<4\pi/(3k^3)\)，则同一单位平面的完整远场相等必有 \(O_1=O_2\)。其后明确允许任意固定参考障碍的充分小法向图扰动。因此它覆盖有柄光滑参考壁，不需球、共焦、解析或有限参数假设，也不要求整个障碍很小或参考障碍内部非共振。[作者原稿，pp.1–3](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)

这里的“小”作用于**两候选之间的全部差层**。Proposition 1 先取共同无界外域的填充补集，再处理其减去各障碍的分量；被并集困住的流体没有遗漏。同数据迫使实际总场在某个非空差域成为非零 Dirichlet 本征函数，小体积谱界排除此事。对固定光滑壁可选足够薄的内外包络，故得到无限维局部单射；它不只是导数结论。对一般嵌套双壁，只有实际全壳满足此体积界才能消费；分别接近两堵相距有限的参考壁，并不等于两候选都接近同一堵壁。

内外包络是先验几何限制，不是附加散射材料；选择参考壁两侧的薄管不改变原入射。不能把条件误写成“参考障碍非共振”：被小量压住的是差域谱，参考材料内部谱可以任意。另一方面，若目标原对已给出共振壳，该局部条件不能自动满足；这只是子类覆盖，不能反向成为一般 CB 的前提。

Sincich–Sini 的 RICAM 2007-23 原稿 Theorem 2.3 给出更直接的定量版本。固定 \(C^{1,\alpha}\) 图册常数 \(r_0,M\)、直径界 \(d_0\) 及余量 \(h>0\)，在共同包络满足
\[
|D_+\setminus D_-|<\frac{4\pi^4}{3k^3}-h
\]
的类中，完整远场误差 \(\varepsilon\) 足够小时有 \(d_H(\partial D_1,\partial D_2)\le C|\log\varepsilon|^{-\vartheta}\)。本文的 \(\varepsilon\) 是标准 \(u_\infty\) 的 \(L^2(\mathbb S^2)\) 误差；本项目 FF4 对应 \(\varepsilon=\|F_1-F_2\|_2/(4\pi)\)。常数依赖上述先验量及固定 \(k,d\)，不是从待证距离反选。[原稿，pp.5–7](https://www.ricam.oeaw.ac.at/files/reports/07/rep07-23.pdf)

它确实保留实际单位 \(p\) 和完整散射响应：外场先验上界给远处 \(|U|>1/2\)，三球不等式与边界倍增传播非零下界；远场误差经近场延拓传播到壁。承重处在 pp.12–13：扩大包络壳后取正的第一本征函数，体积余量保证其本征值高于 \(k^2\)，再对总场除以该函数恢复最大值原理；pp.15–17 才把场估计闭合成几何距离。这不是任意源逆，但也**没有保留一个非零壳共振核再分离原 \(p\)**。若实际壳已在 \(k^2\) 共振，正谱间隙这一步不成立，倍增估计不能单独补上。

稳定性控制几何差异相对于真实远场误差。即使将它改写为给定几何分辨尺度的远场下界，所得仍是该先验类中的候选区分，不是对 \(G_0E_0\) 全部元素的固定源测试。文中由远场推出的近场量只是证明中间量，没有新增测量，也未赠予任意源到场的有界逆。

导数路线同样不能跨越该缺口。已读 Kirsch 接口给法向标量形变 \(a\) 的真实边值 \(u'=-a\,\partial_\nu U\)；讨论单射须先去掉切向重参数化。在通常固定阶 Sobolev 或 \(C^m\) 形变范数与 \(L^2\) 远场范数下，导数是紧算子；即使单射，仍没有有界逆，也没有足以吸收非线性余项的统一下界。有限维截断或额外解析先验所得稳定性不能搬回全部 \(C^\infty\) 形变。Stefanov–Uhlmann 开篇已明确指出导数单射不足以直接使用隐函数定理；本次没有重读形状可微证明。

另读 Elschner–Hu–Yamamoto 的正式排印版，Theorem 1.2 明确要求同一原点的星形 \(C^4\) 壁、统一范数界，以及小尺寸或差层条件。其远场模量是 \(C|\log\varepsilon/(1+\log(e+\log(1/\varepsilon)))|^{-\theta}\)，并非旧 2016 稿所写的直接单对数形式。证明 p.14 仍用差域非共振；p.15 去掉尺寸条件的出口增加照明方向或频率。故此 Carleman 替代证明不能作为任意 CB 的新输入。[正式版，pp.4、14–15](https://my.nankai.edu.cn/_upload/article/files/b7/86/e529188948769fd00179fc2a96be/25a84742-ce78-48e3-8d2f-9681adb66590.pdf)

与 C137 的区别因此明确：上述谱方法给任意**单壁**附近的已知排除；C137 在既定共振参考**双壁**上还要靠独立固定测试、两项完整源误差与原 \(p\) 的完整载荷响应预算。局部唯一性本身不构造这样的测试，也不给非零参考核的源误差小量。保留全部核时，不能把该谱前件删掉，或用待证源距离定义预算。R019 辅助输入的载荷也不能换成纯 \(p\) 的预算；此前已核结论不在本次重算。

这些局部结果仍不闭合全局：相同远场的远隔端点不附带一条合法同数据形变路径，不能逐邻域串接。**交付判断：无成熟的新一般源接口，不提出重复的薄壳任务。** 可直接复用已知局部排除；一般共振壳仍需独立、保留实际源的定量输入。本次有限检索不支持“此类文献不存在”的断言。

**准确来源、版本与读覆盖**

- **先查已有记录。** 读固定 `PROBLEM.md`、`OPERATOR.md`、当前 `expert_guidance/GUIDANCE.md`；`SURVEY.md` 开篇至第65行及 local/stability/derivative 相关定位结果；GM 搜索后全文取回 `82896a66ac8dbab5`，确认 Stefanov–Uhlmann 已知。首个带 project 参数的 GM 调用报错；随后使用本项目既定连接成功，未把报错当作无命中。全文读 `N_affine_remainder_architecture_20261021.md`、`Kirsch_1993_shape_interface_20261021.md`、`stefanov-uhlmann-2004.md`；末尾读 `kress-sapporo1.md`。没有新读历史 C137/R019 原件；精确 commit、packet002 哈希与旧读覆盖沿用前一笔记，不冒称本次新增覆盖。当前 R019→C135 的门禁状态仅采用本任务说明，未检查兄弟结果。
- **Stefanov–Uhlmann。** *Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering*，Proc. AMS 132 (2004), 1351–1354，[DOI](https://doi.org/10.1090/S0002-9939-03-07363-5)。本次全文读既存作者稿 `papers/stefanov-uhlmann-2004-obst.pdf/.txt`，正文3页：p.1 数据与线性化警告，p.2 Theorem 1、Proposition 1、Lemma 1，p.3 两个证明及隐藏流体处理。2026-10-21 在线作者稿与既存 PDF SHA256 相同：`8d027c83aada9bc51b6819af120183555514df6285ddc206be6aaf6fa1c55f89`。无 arXiv 版本号；未另读期刊排印件。
- **Sincich–Sini。** *Local stability for soft obstacles by a single measurement*，正式书目 Inverse Problems and Imaging 2 (2008), 301–315，[DOI/出版记录](https://www.aimsciences.org/article/doi/10.3934/ipi.2008.2.301)。实际下载并读的是 `papers/Sincich_Sini_2007_RICAM23.pdf/.txt`，报告2007-23，含封面共20页，SHA256 `f7b0bd2eb7de46a0877009a9602bb287ce85b07d0ee0672c21162c8d9a50021b`。读印刷 pp.1–9 的设置、完整先验、Theorem 2.3、Lemma 3.1、Theorem 3.2、Corollary 3.3、Lemmas 4.1–4.2、Theorems 4.3–4.4 陈述；pp.12–13 的 (4.24)–(4.33)；pp.14–17 的 Theorem 4.3 后半、Lemma 4.5、Theorem 4.6、Propositions 4.7–4.8 和主定理闭合。p.6 另看页图 `Sincich_Sini_2007_p6.png`。没有完整核读 pp.9–11 的链球常数推导，也未核其外部倍增引文。出版页记录2008年3月修订；其 PDF 下载端点返回空文件/404，机构库403，故**未声称读过2008排印版或核实它与2007稿逐字相同**，本文公式与编号均绑定该作者原稿。保存出版页 HTML，失败空 PDF 已删除。
- **Elschner–Hu–Yamamoto。** *Single logarithmic conditional stability in determining unknown boundaries*，Applicable Analysis 99 (2020), 725–746，[DOI](https://doi.org/10.1080/00036811.2018.1508654)。先下载 `papers/Elschner_Hu_Yamamoto_2016_WIAS2351.pdf/.txt`，2016-12-12 版，读 pp.1、3–4 设置/Conditions C–D/Theorem 1.2；后下载作者主页保存的正式在线排印版 `papers/Elschner_Hu_Yamamoto_2020_published.pdf/.txt`，实际文件出版日期2018-08-28，正文仍编号1–22，非最终期刊页码。读 pp.1–4 设置和完整主定理、p.14 Theorem 1.2 全证明、p.15 多照明替代条件的开头，p.4 页图另核星形假设与远场模量。未读完整 Carleman 技术及附录，未独立核验其 Bessel 阈值，不将该阈值作承重前提。两 PDF 哈希分别为 `feba26a9ee48a6218c3f7df65978f89d82c26f29d21ee0200d1c6af64bab740a`、`729160ca9bbf79f97fa891b5bf527b50e20461b326e41b0dad25679bfbb151c0`。
- **导数的有限补读。** 既存 `papers/kress-sapporo1.txt` 第338–420行，§3 开头、Theorem 3.1、(3.5) 后的单射/正则化说明。它的径向参数写法采用星形体，未据此扩张其参数化范围；一般法向形变接口仍沿用已读 Kirsch1993 和2011.10344记录。没有重做二者的导数证明。
- **检索边界。** 两轮 arXiv theorem 查询分别针对任意光滑障碍的单波局部唯一性、单波远场导数单射；结果多为周期曲面近场/多照明，无可直接消费的新命中。公开网页窄查 single-wave local uniqueness、local identifiability、domain derivative injectivity、conditional stability，继而查上述三文的原文、出版记录和 corrigendum。未在本次命中的作者/出版记录看到更正通知，不据此保证无勘误。有限参数、星形、解析、小尺寸、高频、多频/多照明、阻抗未知等命中未作一般 CB 定理；未打开物理反例构造调查。无 actor 启动、fact_submit、数学计算、工人私有记忆读取、GM/事实图/共享控制改写。新增写入仅本笔记与 `literature/papers/` 的公开阅读材料。
