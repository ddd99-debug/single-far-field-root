# N₂ 单涡旋分支与指定纯入射

**INCOMPLETE — OPEN**　2026 年 12 月 17 日，已暂停。本轮没有排除所有碰轴严格嵌套匹配，也没有构造合法反例。已排除一类实际几何，并证明了边界相位定理和出射判据。

[原指令](prompt.txt) · [完整命题](problem.md) · [冻结基线](../cb3d-n2-20261217/README.md) · [独审范围](status.json) · [离线包](CB-N2SV-20261217.zip)

固定任意 $k>0$、单位方向 $d$ 和系数一的唯一入射 $p=e^{ikd\cdot x}$。沿用原题全部声软、光滑、连通和三维出射条件。若严格嵌套的两体同远场，碰轴旋转体 A 迫使 B 同轴且碰轴。以下仅讨论壳层按重数恰有一个较低轴对称本征值的情形。由 [G4](../cb3d-n2-20261217/review-g4/manuscript.md)，$k^2$ 处完整实轴对称本征空间 $E$ 恰为二维。

## 本轮已核验的范围

**实际排除。** 对每个固定的 $k,R>0$，存在 $\delta(k,R)>0$。若外体 B 包含半径 $R-\delta$ 的球，又包含于同心的 $R+\delta$ 球，球心在共同轴上，则该谱位不可能匹配。无需控制母线回折、曲率或内体形状。没有给出统一的 $\delta$。相较 [NIC32](../cb3d-nested-20261216/NIC32-alternation.md)，本轮在同一壁上检测四个交替符号，去掉互补边界的符号前件。$kR\ge4$ 时，参考球面上四组实边界测试在同一方向 $-d$ 的远场矩经同一实投影严格交替。精确多项式计算在 $kR=4$ 也成立。$kR<4$ 时用外包球谱比较。通过外域符号路径把检测顺序传到任意回折的近邻壁。[证明](review-moments/manuscript.md) · [独审](review-moments/verification.json) · [整数证书](D-certificate.py)

**边界相位。** 以壳层正基态 $\phi$ 归一化，每个 $0\ne v\in E$ 的 $v/\phi$ 在子午域整圈边界上恰有两个变号零点，开段上均为单零点。实际壳场 $u$ 的归一化边界方向为同胚。两壁压力 $q_D$ 在极点也非零。用材料外法向和 $\tau=(-\nu_z,\nu_\rho)$，令 $W_D=\Im(\bar q_D\partial_\tau q_D)$，则开母线上 $\varepsilon W_A>0$、$\varepsilon W_B<0$，其中 $\varepsilon$ 是流函数的符号。两壁相位跨度之和小于 $2\pi$，至少一壁能经共同旋转写成 $h+ig$，$h>0$ 且 $g/h$ 严格单调。无法据此指定是哪张壁。证明只在辅助谱问题中改变势。[含 G4 全文的证明](review-boundary/manuscript.md) · [独审](review-boundary/verification.json)

**指定平面波的逆向恢复。** 设 $\Lambda_D=X_D+iR_D$ 为实数据上分解的出射映射，$(a,b)=(\nu_\rho,\nu_z)$。取 $K_D=kI+R_Db$、$L_D=X_Db+Hb-a\partial_\tau$、$C_D=K_D^{-1}L_D$，其中 $H$ 为法向的表面散度。$K_D$ 在实轴对称 $L^2$ 上可逆。匹配等价于 $C_B\gamma_B=\gamma_B J$ 在整个 E 上逐函数成立且 $J^2=-I$，$\gamma_B$ 为材料外法向导数。单层势的纵向方程和轴正则性恢复 $cp$，同除非零常数 c 即恢复指定单位平面波。内壁和横向方程随之成立。[证明](review-outgoing/manuscript.md) · [独审](review-outgoing/verification.json)

**两壁实残差的秩。** 对 $(v,w)\in E\oplus E$ 同时保留两张完整壁上的实函数

$$
\mathcal D(v,w)=\big(L_D\gamma_D v-K_D\gamma_D w\big)_{D=A,B}.
$$

这个实映射的秩至少为二，秩恰为二与指定纯入射下完整复远场相等互为充要条件。两组实线性无关的核向量足以迫使虚部残差也为零。证明用实载荷的正弦核恢复壳层函数，再排除整个二维复像空间对轴向微分不变的可能。判据使用两壁上的全部函数值。[证明](review-rank/manuscript.md) · [独审](review-rank/verification.json)

## 首个未证步骤和停止原因

未能证明一般目标壳上 $\operatorname{rank}_{\mathbb R}\mathcal D\ge3$，也没有找到秩二实例。写 $\mathcal H\xi=S_B^+(\gamma_B\xi)|_B$，需要排除

$$
0\ne\xi\in E_{\mathbb C},\qquad
\partial_z\mathcal H\xi=ik\mathcal H\xi .
$$

[交换子检验](C-pairings.md)乘 $b$ 积分仅重得 P2 通量，正算子的反对称关系还允许加上压力的秩二项。[跨壁远场检验](F-cross-wall.md)保留了两壁混合项，但只能得到非严格的柯西不等式。自由选取的两列迹在真实球面算子上就能取等，这些迹并非同一壳层本征函数的法迹。要继续推进，需要用同一壳层对两列真实迹的限制，排除指定方向上的精确等号。最后两条路线都回到这一条复直线，未找到新的独立输入，按停止规则收束。[两条缺口的对应](EF-gap.md)及上述两份检验为作者推导，未单独独审。

[R998](../cb3d-nested-20261216/baseline/R998.md) 含非零附加入射，且近同心匹配有三个较低轴对称值。[N225](../cb3d-nested-20261216/N-projection-trap.md) 的体内逼近未给出完整壁迹。原生 Rethlas 只审核各自列出的定理，未做 Lean 形式化。[运行环境与时限](scope.json) · [来源哈希](sources.tsv) · [失败原件](native/sv/failed_paths.jsonl) · [复核程序](verify-package.py)。解压后运行 `python verify-package.py` 可核对归档、审核输入输出和整数证书。未恢复旧目标、旧队列或 X。
