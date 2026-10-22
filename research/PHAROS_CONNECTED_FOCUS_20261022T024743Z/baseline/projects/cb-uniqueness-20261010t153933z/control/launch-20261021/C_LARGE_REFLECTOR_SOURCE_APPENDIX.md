**C2 有限反射体来源附录｜sub56｜2026-10-22 香港时间**

execution_backend: PHAROS；ADVICE_ONLY。配套 [整壁筛查卡](C_LARGE_REFLECTOR_FULL_WALL_SCREEN.md)。本文件记录实际读到的来源和用于筛查的推导责任，不是 worker 证明或新 fact。

**1．本轮问题和文献筛选。**

任务指定一个有限平滑闭合反射体，要判断第二张完整闭壁的残差；因此优先选择已有严格三维定常出射参数子的正曲率凸体。没有用无限平面、开屏、二维柱体、非凸多次反射或数值 Kirchhoff 近似代替它。固定剖面 K 的整体缩放使频率变为 κ=kR；厚度固定的膨胀薄屏并不属于本次统一源估计。

先读历史 SURVEY 和 GM，再作两次完整陈述式 `search_arxiv_theorems` 查询。服务成功返回，但多为凸体 Fourier 变换或无关形变定理，未提供所需散射定理；这不记为文献不存在。web fallback 用 sound-soft / strictly convex / illuminated boundary / geometrical optics / Kirchhoff / Melrose–Taylor 定向寻找 primary source。未使用二手数值论文中的首项作为证明。

**2．Taylor 作者托管的已修订文本。**

Michael Taylor, *Diffraction Effects in the Scattering of Waves*。
[作者 PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf)。
这是作者所述 1981 文章的重新 TeX 版本，更新参考文献并修正 (5.14)、(5.19)；文件内未给本版单独日期，不将 URL 日期当修订日。2026-10-21 本次取得当前作者网页版本。

本地文件：`literature/papers/Taylor_Diffraction_Effects_corrected.pdf`、同名 `.txt`。实际读：前言与版本说明；§1 的正曲率外域假设、(1.1)–(1.12) 及参数子解释；§2 (2.1)–(2.5)；§4 的三维凸性与 shadow-wavefront 段；**§5 全部**，包括 Theorem 5.3 的完整陈述、引理及推导；参考文献定位。没有把其余章节记为全文已读。

其 §5 中 \(u^T\) 的边值是 \(+e^{-i\lambda x\cdot\omega}\)，并满足正号出射条件；它不是本项目带负边值的散射场。取 \(\lambda=\kappa,\omega=-e_3\)，则本项目散射场为 \(s_\kappa=-u^T\)。原文 illuminated 条件 \(\nu\cdot\omega>0\) 正好变为 \(\mu=-\nu\cdot e_3>0\)。因此其完整壁导数输入换成

\[
 \partial_\nu v_\kappa
 =i\kappa(e_3\cdot\nu-|e_3\cdot\nu|)e^{i\kappa z}
      +O(\kappa^{2/3}),
\]

即受光区 \(2i\kappa(e_3\cdot\nu)e^{i\kappa z}\)，背影区首项零。换回物理坐标，导数除 R，整壁误差为 \(O(k\kappa^{-1/3})\)。这是导数估计；不能直接积分一个未知切向项来制造主卡的第二壁场估计。

Theorem 5.3 的实际用途是保留影边附近 Airy 符号及非掠射区的完整符号展开。它给出的固定光滑正曲率三维几何覆盖主卡 K；它没有给任意剖面退化的参数一致性、复域解析范数、任意未知外帽的零迹或反向形状逆。

**3．Melrose–Taylor 的非掠射构造与真实解识别。**

Richard Melrose and Michael Taylor, *Boundary Problems for Wave Equations with Grazing and Gliding Rays*。
[作者 PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf)。
本地：`literature/papers/Melrose_Taylor_Grazing_Gliding_author.pdf`、同名 `.txt`。
这是作者托管 manuscript；本次未把它伪装成已经正式出版或有单独印刷版日期的书。

实际读：目录；§1.3 (1.3.1)–(1.3.25) 及其后的 hyperbolic／elliptic 分支说明；Chapter 7 开头 (7.0.1)–(7.0.5)；§7.3 完整，包括 Propositions 7.3.2、7.3.6 和证明；§7.4 开头真实 outgoing wavefront 段。另读 Appendix B.3 开头定位到它的**球面**非掠射分解，这一附录不作为一般 K 的定理使用。未读全部 manuscript，也未核各章的全套 Airy calculus 证明。

本轮提取的机制是横截边界的两个正常实根、指定出射根后的单个相位、边值为 1 的主振幅，以及递推输运。§7.3 解释参数子与真实因果解的平滑误差；主卡还同时依赖上项定常散射出处，**没有仅以“时间域误差光滑”就宣布所有高频及长时间余项均受控**。

**4．主卡 (3) 的准确推导身份和独立审查接口。**

它是本次从这些原输入提取的 ADVICE 推论，而非逐字转载某个编号定理。可复核的最小链是：

1. 在固定 K 上选取紧受光帽 \(\mu\ge\mu_0>0\)，及更大的同类帽；真实边界相位的切向协向量满足 \(|\xi_T|^2=1-\mu^2\)，正常根统一隔离。
2. 对**完整有限体的真实出射解**，非掠射局部 Poisson 参数子在一个固定外 collar 给反射相位和经典振幅展开。严格凸性及传播关系排除该 collar 中其他返回的几何反射；全体源的剩余传播必须由实际参数子余项控制，不能把背帽手动删除。
3. 主相位满足 \(\phi|_\Gamma=z\)、\(\partial_\nu\phi=+\mu\)，主振幅的边值是 1。取 \(\delta=kt/\kappa\)、\(kt\le T\) 后，二阶相位误差乘 κ 为 \(O(T^2/\kappa)\)，振幅变化为 \(O(T/\kappa)\)。这就是主卡 (3)，并可在同一紧帽取固定阶的物理空间导数估计。
4. 审核时必须检查第 2 步的**定常、靠壁、统一上确界余项**，不能拿 Taylor (5.6) 的原壁导数粗界代替。另须检查 normal direction、负散射边值及 \(\delta=t/R\) 的尺度。本卡的边界下界不依赖任何误差常数的数值或计算。

若认为第 2 步尚需展开，正确交付是把它与整壁射线消费者一起写成一个完整的有限族排除命题；不能在没有这一步时把正弦首项升级为 native fact。即使该有限命题通过，也没有给原反例构造新 seed。

**5．本次历史去重的实际范围。**

- `literature/SURVEY.md` 的现有调查与原题范围；当前 task、PROBLEM 原数学正文、OPERATOR 当前偏好和授权；GUIDANCE／ROUTES 的当前策略入口。旧长记录有合并输出截断，不计全文、不执行旧任务或截止时间。
- 查 `materials/rethlas-history-20261021/preparation/HISTORY_INDEX.md`、`preparation/sources/EXISTING_3D_MATERIAL_INDEX.md` 和 `materials/task_packet/SOURCE_MAP.json` 中相关词；只按其索引身份使用。
- 固定镜像 `materials/rethlas-history-20261021/repository.git`、提交 `5afeef3da02a27edf671e3b35f90083fd504ec03`：在 C001—C151 的 RESULT 路径查 reflector/screen/Kirchhoff/standing-wave 等词；在同一范围 Markdown 查 large/finite reflector、large/finite screen、smooth plate、Kirchhoff、反射体／反射屏／大平板。只返回 C002/C003 的改变入射驻波摘要，未找到同一有限闭壁方案。没有读取 C158 或二维项目内容；笼统文件名定位中显示的这些其它快照路径不作阅读证据。
- GM 只读查询 finite reflector、large plate、Kirchhoff、large screen shadow caps、standing wave closed wall、C103 source gap。Kirchhoff 查询为空，若干其他查询主要返无关有限谱／cap 记录；不以 BM25 未命中证明从未研究。实际取得 n24 `63bd1d93f6bdf536` 的 entry，并定位其公共文件；没有把完整返回未展开的部分计为已读。
- `C_ORIGINAL_SOURCE_HOMOTOPY_SCREEN.md` 和 `C_ORIGINAL_SOURCE_HOMOTOPY_READER_APPENDIX.md` 已读。R019 的旧个人完整 2044 行阅读身份保留于 `C093_C095_POSITIVE_REUSE.md`；本次没有再记一次 R019 全读或新验收。
- `HISTORY_CB_C098_C103_SCREEN.md` 的限定范围、C103 完整 S 摘要和来源表已读。另直接读固定原 `continuation_103/topology_T008/submission02/PROOF.md` L204–236，以及 `topology_T008/reviews/R1/REPORT.md` L95–155；前者后来单独补齐，非仅依合并截断输出。没有重读全部 P、两份原 review 或证书附录。
- `worker_report/stage11n/20261021T212452Z.md` 完整；公开 `workers/stage11n/results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/PROOF.md` L320–411 的实际全源距离、完整 Gram 投影和连续性论证。其谱构造和全部 P 本次未全读，不把 AUTHOR_UNVERIFIED 变成接受。没有读 worker-local memory。
- `C020_C029_POSITIVE_SCOPE_INTERFACE.md` L1–120；`HISTORY_X_C045_C050_SCREEN.md` 中 C049/C050 的完整范围段；C140/C142 已完成卡的准确来源／条件段。它们本轮原 P／原 review 的阅读不另增加；没有因本次未读而否定原高可信结果。

**6．版本字节和权限边界。**

| 文件 | SHA256 |
|---|---|
| Taylor corrected PDF | `728faecf3f1c70a2592b38ea9b7ce4852096f10b13df44d43771ed676c2abfa2` |
| Taylor corrected TXT | `0d5579197662dd73a07f043c15afc8dda1df59cb427b54d4dedbc6b6593f7ebe` |
| Melrose–Taylor manuscript PDF | `2da4879e83093b1c9e3620862696e5b6f0f33643898948e88c7cb7f56d055ba8` |
| Melrose–Taylor manuscript TXT | `15534825c322195d35c57d22b470c3e50b7af30d360065b4fe7bc616f4036b60` |

Melrose–Taylor (1985), *Near peak scattering and the corrected Kirchhoff approximation for a convex obstacle*, DOI [10.1016/0001-8708(85)90093-3](https://doi.org/10.1016/0001-8708(85)90093-3)，本轮只核出版社身份与摘要；不冒称取得／读完原 74 页。Taylor 的上述作者文本是本次实际逐节读取来源。Morawetz–Ludwig (1968) 的出版社摘要只作检索线索，未取得全文、不承担本卡估计。其它二维数值论文、百科和聚合页均没有作为承重输入。

本次不改 SURVEY、GM、ROUTES、专家指导、root 状态或事实图；来源新增和本任务两张卡是唯一研究写入。没有计算或脚本重放。原问题保持开放；报告供 main 决策，不替 main 关闭路线或派工。
