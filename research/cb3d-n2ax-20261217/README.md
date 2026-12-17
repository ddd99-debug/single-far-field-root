# N₂ 的两壁相位与轴上连续点源

**INCOMPLETE — OPEN**　2026 年 12 月 17 日，已暂停。

没有判定真实同远场是否必使壳层有至少两个较低轴对称本征值。没有恰好一个较低值的合法反例。最强进展是一个覆盖所有壁相位跨度的严格混合估计，以及它在两类点源空间上不同的最优余量。

[阶段指令](prompt.txt) · [原命题](problem.md) · [冻结基线](../cb3d-n2sv-20261217/README.md) · [审核范围与时刻](status.json) · [离线包](CB-N2AX-20261217.zip)

固定任意 $k>0$ 与单位方向 $d$。唯一入射是系数一的 $p=e^{ikd\cdot x}$，采用散射首项 $e^{ikr}f/r$。A 的开材料碰轴，$\overline A\subset B$。保留三维声软问题的全部光滑、连通、出射和完整远场条件。下文假设恰有一个较低值且发生匹配。由 [G4](../cb3d-n2-20261217/review-g4/manuscript.md) 与[上轮边界定理](../cb3d-n2sv-20261217/review-boundary/manuscript.md)，B 同轴碰轴，完整轴对称本征空间在 $k^2$ 处恰为二维，壳场有一个简单涡旋，定向流函数 $s>0$。本轮各篇把相应结构列为前件。点源、导数、角平均都只作检验。

## 先读哪些证明

1. [整圈恒等式](review-circle/manuscript.md) 从 [N145](../cb3d-nested-20261216/N-stream-shell.md) 的内壁零迹限制出发，重算任意两壁迹。顺时针相位推前的测度在自由轴的单位源处加 $2|u(0,t)|\delta_{\theta(t)}$。保留同点和异点的混合项。涡旋环没有额外集中项。两个自由轴相位跨度分别严格小于 $\pi$，两壁南北保序配对恰一次同向。[独审](review-circle/verification.json)
2. [真实单层和光学定理](review-physical/manuscript.md) 给出 $P_D-\bar V_D=Z$ 与 $\|Z\|_2^2=4\pi\Im f(1)$。若两壁跨度和不超过 $\pi$，后向散射不可能为零。[独审](review-physical/verification.json)　[单体检验](review-sweep/manuscript.md) 用内体总场确定候选外壁两极和积分区域。总跨度小于 $\pi$ 时，Z 在整个外体材料轴区间去掉壁极点后必须同时满足移动圆盘约束。若一壁长于 $\pi$，不同内源的相应矩阵必须恰有一个正特征值，其余严格负，无需给绝对压力矩赋值。[独审](review-sweep/verification.json)
3. **[统一不等式 (15) 和 (16)](review-jet/manuscript.md)** 处理两短壁、一长壁及临界半圆。对 $h_t=e^{-ikt}G_t$，在内体轴内 $P[h_t]=1$，$V[h_t]=b(t)=e^{-2ikt}-e^{-ikt}\bar Z(t)$。只对源位置微分消去第一个矩。第二个矩的导数与同一正流函数的两个带权积分必须满足 (16)。[独审](review-jet/verification.json)
4. [两端角区间](review-capv2/manuscript.md) 用横向频率平均得到严格正的贝塞尔平方积分。记 $R_*=\sup_M\rho$。若两壁相位总跨度不超过 $\pi$，对 $j=\pm1$、$0\le m<1$ 且 $X=k^2R_*^2(1-m^2)<8/5$，必须有

$$
\frac{|f(jm)|}{|f(j)|}>\frac{1+m}{2(5+m)}\left(6-\frac{15}4 X\right).
$$

两端下界的平方积分合计须严格低于原光学预算。[修订稿独审](review-capv2/verification.json)　[初稿](review-cap/manuscript.md) 末步漏除 2，端点极限错误，已[驳回](review-cap/verification.json)。仅使用修订稿。

## 哪些余量可以取到

[两组源](review-trace/manuscript.md) 分别在内体材料轴内与外体上方轴线，各取任意开子区间。对每个辅助源施加 $\partial_t-ik$ 后，迹仍稠密于两个一阶矩相容的两壁空间。即使精确固定 $P=0,V=1$，(15) 的差值也可趋零，有限和不能取到零。[独审](review-trace/verification.json)

[内源出射迹](review-graph/manuscript.md) 要求两壁迹来自内体外域同一个无外部源的出射解。此时对固定几何，(15) 的差值至少为 $\kappa\|\mu_{g-P[g]h_t}\|_{H^{-1}}^2$，$\kappa>0$ 对 $t\in I_A$ 统一。证明先从流函数比较得到极点处壁面积坐标的相位正则性，再用从内壁到外壁的平滑传递。匹配时 p 的两壁迹也在这个空间。没有跨几何的统一常数。[独审](review-graph/verification.json)

## 首个未证公式与停止原因

见[物理代入与失败记录](physical-gap.md) 式 (A)–(C)，该诊断稿未单独独审。要沿此路排除匹配，还要对每个候选构造检验 g 和轴点 t，使 $\mu_{g-P[g]h_t}\ne0$ 却有 $\mathscr D_t(g)\le0$，或证明该出射空间中归一化余量的下确界必须为零。指定平面波和含完整正弦核的共轭密度组合都未强制这个符号。角平均只控制对角项。第二次返回同一缺口后按规则停止探索。两区间的逼近不提供物理反例。

香港时间 19:28:15 起计，19:30:42 前已开始物理点源检验，20:13:00 停止探索，约 44 分 45 秒。此后仅核验、有限返修和归档。[运行环境](scope.json) · [13 份原始依赖](sources.tsv) · [原始失败条目](native/ax/failed_paths.jsonl) · [离线校验程序](verify-package.py)

仅使用原生 Rethlas。生成端为 e7e48a6d，独立核验服务使用本机 887cc464，两处已有修改均保留。各稿的完整输入、审核原件、返回值和哈希绑定分别归档。服务运行日志留本地，公开其哈希。解压后运行 `python verify-package.py` 可复核包内字节和审核绑定。未做 Lean 形式化。未恢复旧目标或队列，未启动 X。
