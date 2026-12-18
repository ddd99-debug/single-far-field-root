# N₂ 的单壁有序积分与真实远场

**INCOMPLETE — OPEN**　2026 年 12 月 18 日，已暂停。

同远场时 B 同轴碰轴已有证明。本轮未判定严格低于 $k^2$ 的轴对称本征值是否必有至少两个，也没有恰有一个较低值的合法精确匹配。新结果包括单壁远场公式、可由一个真实场检验的排除条件，以及在所有允许的相位跨度下加强旧估计的一项正量。

[原指令](prompt.txt) · [完整命题](problem.md) · [上轮导读](../cb3d-n2ax-20261217/README.md) · [审核范围与时刻](status.json) · [离线包](CB-N2SW-20261218.zip)

## 哪些前件来自冻结基线

沿用 [5edff6c 的 13 份材料](sources.tsv)。固定 $k>0$、单位方向 $d$ 和系数为一的唯一入射 $p=e^{ikz}$，坐标轴平行于 $d$，两壁取同一原点。散射首项采用 $e^{ikr}f/r$。完整声软边界、材料及各自外域的连通条件和三维出射条件见原命题。检验函数不改变入射。

在恰有一个较低值的匹配假设下，沿用 [G4](../cb3d-n2-20261217/review-g4/manuscript.md)、[单涡旋边界定理](../cb3d-n2sv-20261217/review-boundary/manuscript.md)和[整圈证明](../cb3d-n2ax-20261217/review-circle/manuscript.md)的条件性结论。两壁从南到北的物理压力相位方向相反，跨度之和小于 $2\pi$，至少有一壁短于 $\pi$。壳内定向流函数 $s>0$。本轮不重审这些前件。[候选外壁恢复](../cb3d-n2ax-20261217/review-sweep/manuscript.md)使用内体总场的最近外轴零点、两极导数和流函数符号分支。仅凭流函数取零不能建立完整零壁。

## 先读单体公式，再读双壁排除

1. **[单壁公式 (1)–(4)](review-wall/manuscript.md)** 对任意合法同轴碰轴单体成立，无需相位或谱位假设。材料轴内 $A_D(G_t)=-2\Im M_0(t)$。在外轴须给左端加 $2\eta\Im[U_D(0,t)(2e^{-ikt}-\overline{Z(t)})]$，北正南负。保留次主项后，两端给出同一个平面公式

$$
 A_D(p)=-\frac4k\Re f'(1)-2\Im\int_{-1}^1\overline{f(\mu)}f'(\mu)\,d\mu .
$$

纯入射决定无穷远原函数的端点项。加入光滑轴对称 Herglotz 密度后，入向球面项会在正支产生额外原函数 $2B_+$，负支振幅也变。证明给出修正式及平移、小球核对。[独审](review-wall/verification.json)

2. **[逐壁余量及光学下界 (5)–(7)、(13)–(15)](review-grid/manuscript.md)** 对每个短壁在其完整材料轴区间和同一平面检验中固定一个中点相位。带符号的有序积分保留下来。对 B 检验时可使用位于 A 外的 B 材料点。在半波长格点上联合配方，设 $X=k\Im f(1)$，$n_D=\lfloor k|I_D|/\pi\rfloor$，$r_D$ 是 $(0,\pi-\ell_D)$ 内 $\sin(\ell_D+r_D)=r_D$ 的唯一根。则

$$
 X>\tfrac12 n_D[1+\cos(\ell_D+r_D)] .
$$

同一份真实远场的光学总量须满足此式。式 (14) 还保留格点起点和相位。某一必需的严格界失效即可排除候选。[独审](review-grid/verification.json)

3. **[轴长与横向尺度 (19)–(21)](review-size/manuscript.md)** 与上一轮[修订的角区间证明](../cb3d-n2ax-20261217/review-capv2/manuscript.md)结合。若 $\ell_A+\ell_B\le\pi$，令 $R=\sup_M\rho$，则匹配要求

$$
 \lfloor k|I_A|/\pi\rfloor < \frac{256}{\pi(\sqrt2-1)}(1+k^2R^2).
$$

这排除了该相位范围内违反此界的全部候选。两壁均短而总跨度大于 $\pi$ 时可用 (20)。有长壁时 (19) 仍含真实流函数的加权积分。不能删掉这一项。[独审](review-size/verification.json)

4. **[多源实权核修订稿](review-kernelv2/manuscript.md)** 在两壁跨度均不超过 $\pi$ 时，给出扁椭球邻域的三源排除和具有三次径向包络的大尺度排除。包络子类要求公共原点属于 A 开材料。它允许光滑回折，且每个单独的材料内轴源和平面核都变号。有长壁时，包络结论须保留近点对的符号和质量条件。多源核突破了单源振荡阈值，未断言这些几何满足谱前件或逃过全部历史检验。[独审](review-kernelv2/verification.json)

5. **[长壁检验和整圈平均 (22)](review-long/manuscript.md)** 单壁向量锥检验使用真实远场、几何和南极相位，单源振荡不超过 $\pi/2$ 时只需检查两个距离极值。另一条无壁跨度限制的排除要求核在两壁并集的整个平方上非负，含跨壁点对，并在一块开集严格为正。这条比较只用壳层恒等式。两个单壁平方上的非负性并不足够。[独审](review-long/verification.json)

6. **[偶极子 (8)–(10) 与双壁加强式](review-extrav2/manuscript.md)** 第二部分从同一物理场重算平均应力，得材料内 $A_D(\partial_tG_t)+K_D(t)=-2\Im M_h(t)$。保留含自由平面的应力项和外半圆的完整偶极子因子。(10) 在单个短壁上严格成立。第三部分逐壁取舒尔补，直接处理长壁和半圆。与[上一轮 (16)](../cb3d-n2ax-20261217/review-jet/manuscript.md)相比，右端增加

$$
 \mathcal E(t)=\frac{d_A(t)d_B(t)}{4H(t)}\left|\frac{d}{dt}\log\frac{d_A(t)}{d_B(t)}\right|^2 .
$$

这里 $d_j$ 是各自的真实单壁余量分子。端点平面原子和非零光学密度排除了两者恒成比例，故新增项除孤立点外严格为正。它在任何非退化紧子区间上都有正积分。[修订稿独审](review-extrav2/verification.json)

## 停在何处

[物理比较与失败记录](physical-gap.md) 式 (G) 写明尚缺的上界。以 $\mathcal R=4I-\mathcal T$ 表示上一轮估计的余量，匹配须使 $\mathcal R>\mathcal E$。要沿此路得到矛盾，还须从其余物理条件迫使某点 $\mathcal R\le\mathcal E$。先对轴区间积分，再用两张壁的真实压力与共同横向通量，均未取得该方向的上界。按连续两次返回同一缺口的规则停止探索。该记录还说明为何在任意有限正半径网格上能同时指定核值和真实远场组合的任意符号，故不能用网格代替连续验证。此文件及[压力诊断](dipole-notes.md)、[核诊断](kernel-notes.md)未另行独审。

[球面脚本](sphere-check.py)用 Python 标准库做嵌套 Gauss–Legendre 积分。[输出](sphere-output.txt)可复现提示词中的数值，仅用于查错。

## 版本和审核

仅采用原生 Rethlas。9 次回执中有 6 份可按各自范围引用。没有提交 N₂ 完整候选，未做全链审核或 Lean 形式化。

- [核初稿](review-kernel/manuscript.md)遗漏三次包络子类的原点位置，已[驳回](review-kernel/verification.json)。只引用 kernelv2。
- [偶极子早稿](review-dipole/manuscript.md)的[初审](review-dipole/verification.json)漏检一处符号。[合并初稿](review-extra/manuscript.md)在[复审](review-extra/verification.json)中被驳回。两次分部积分所得体项应含 $-\operatorname{div}(\nabla H/x)$。两稿均被替代，只引用 extrav2。原始分段草稿保留在 drafts 目录。
- [环境](scope.json)记录生成端 e7e48a6d 和独审端 887cc464 的版本差异，两处原有修改均保留。各稿附原始请求、实际审核提示、响应、回执和哈希绑定。运行日志留在本地，归档含日志哈希。可解压后运行 [verify-package.py](verify-package.py) 检查字节及对应关系。脚本不审核数学。
- 香港时间 11:40:45 起计，11:46:23 已开始逐壁物理检验，12:11:15 停止探索，约 30 分 30 秒。此后仅核验和归档。[原始失败条目](native/sw/failed_paths.jsonl) · [研究事件](native/sw/events.jsonl)。旧目标、旧队列和 X 均未启动。
