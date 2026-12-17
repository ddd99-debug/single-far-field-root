# 碰轴严格嵌套 N₂ 研究导读

**INCOMPLETE — OPEN**　2026 年 12 月 17 日，已暂停。没有证明完整复远场相等必使至少两个轴对称本征值严格低于 $k^2$，也没有给出满足原题的反例。

[阶段指令](prompt.txt) · [完整命题](problem.md) · [冻结基线](../cb3d-nested-20261216/README.md) · [离线包](CB-N2-20261217.zip)

## 目前能断言什么

固定 $k>0$ 和唯一入射 $p=e^{ikd\cdot x}$，系数为一。保留三维声软问题的全部光滑、连通和出射条件。若 $\overline A\subset B$，A 的开材料碰旋转轴且轴平行于 $d$，同远场先推出 B 同轴且碰轴。以下只考虑恰有一个较低本征值的假想匹配。谱按重数限于方位角零阶，零点只计正半径开子午域 $M$。

**已排除流函数变号的双涡旋分支。** [完整证明](review-g4/manuscript.md)和[原生 Rethlas 独审](review-g4/verification.json)覆盖以下条件结论。

- $\lambda_1^{\rm ax}<\lambda_2^{\rm ax}=\lambda_3^{\rm ax}=k^2<\lambda_4^{\rm ax}$。最后一个严格不等式由证明得到。
- 壳层总场 $u$ 的每个非零实投影在 $M$ 内的零集都是一条光滑真嵌入曲线，同胚于实直线。不存在内部闭合节点线。
- 流函数 $S$ 严格同号，设符号为 $\varepsilon$。$u$ 在 $M$ 中恰有一个简单涡旋，按 $(\rho,z)$ 次序指标为 $-\varepsilon$。未断言这种物理匹配存在。

## 四次尝试与第一处缺口

1. [D1 二分证明](review-d1/manuscript.md) · [独审](review-d1/verification.json)。三维截断给出每个实投影恰有两个节点域。带 $\rho$ 权的流函数在两壁和两段自由轴取同一个常数。若它变号，在一条零流线上提升相位，两次横截迫使某个投影的节点线闭合。二分本身允许两支。
2. [P2 真实出射导数](P2-radiation.md)，未独审。纯入射恰被横向导数和 $\partial_z-ik$ 消去，因而两条外域方程可同时使用。式 (5) 给出单涡旋的必要不等式。在一般壁迹上，即使辐射功率相等，凹入和外凸圆柱片的局域振荡迹也能使有符号二次型相对功率无界。这些迹不来自同一壳层场。
3. [M3 完整单层与实部检验](M3-aperture.md)，未独审。双涡旋会让某一共同投影在两壁压力严格异号。保留正弦核和另一实分量可得式 (3) 的半平面约束。缺少任意几何下破坏该约束的正检验。半径 $\pi/k,2\pi/k$ 的球面正测度各自已可在频率球上无辐射。
4. [G4 加权谱与格林函数](review-g4/manuscript.md) 的引理 5–8 排除了 D1 的闭合节点线。借鉴 [Chen、Long 与 Zhang 的平面方法](https://arxiv.org/abs/2612.11171)，用三维能量的对数截断保留自由轴条件，在离轴子域处理变换后的势 $-1/(4\rho^2)$。先排除三重共振，再用三个集中势证明边界格林核的三点性质。若有闭线，外侧可选一条投影严格为正的围线，迫使核的某一行在对角线外全正，产生矛盾。单涡旋时，每个投影的节点线从涡旋伸出，必穿过包围它的内围线，故引理 8 所需的正下界不再成立。

## 剩余的物理问题

令 $S_\rho=\rho J_z,\ S_z=-\rho J_\rho$，$J=\Im(\bar u\nabla u)$，$S|_{\partial M}=0$。材料外法向为 $\nu$，$\tau=(-\nu_z,\nu_\rho)$，$q_D=\partial_\nu U_D$，$W_D=\Im(\overline{q_D}\partial_\tau q_D)$。若 $S$ 符号为 $\varepsilon$，两条开母线上必须同时满足

$$
\varepsilon W_A\ge0,\qquad \varepsilon W_B\le0 .
$$

任一 $W_D$ 都不在开弧恒为零。尚未证明实际纯入射下这一对方向不可能。按 P2 式 (2)–(5)，把横向辐射功率 $P_D$ 和有符号二次型 $G_D$ 沿材料法迹拉回完整壳层本征空间，记为带波浪号的形式。这条路线还不能排除同一个真实向量 $u$ 同时满足

$$
\widetilde P_A(u)=\widetilde P_B(u),\qquad
\varepsilon(\widetilde G_B-\widetilde G_A)(u)>
2k(\widetilde P_A+\widetilde P_B)(u).
$$

缺少利用**同一向量的两张完整壁上的法迹和指定入射的外域响应**的约束。横向通量中 $\nu_\rho\nu_z$ 会变号。上述必要条件的逆命题也未证明。

## 反检验和复核

- [R998](../cb3d-nested-20261216/baseline/R998.md) 的单位频率种子宽 $2\pi$。径向算子为 $-\partial_r^2+\ell(\ell+1)/r^2$。零阶第二径向态和三阶第一径向态能量为一。离心势严格递增，所有 $\ell\ge1$ 的第二态都高于一，低于一的恰是 $\ell=0,1,2$ 的第一态。小光滑同轴匹配扰动经拉回和极小极大原理保持孤立双态谱簇。平面波的两个实分量在远处独立，光滑 Herglotz 项及散射项衰减，故匹配时两个态仍锁在一。下方仍有三个本征值，且输入含非零附加项。[R1697](../cb3d-nested-20261216/baseline/R1697.md) 也说明真实涡旋本身不矛盾。
- [状态和审核范围](status.json) · [失败原件](native/n2/failed_paths.jsonl) · [冻结来源](sources.tsv) · [校验程序](verify-package.py)。基线为 [42a0f1a](https://github.com/ddd99-debug/single-far-field-root/tree/42a0f1a7917a4e6e1b194fac9022a7cc6f222595)，轮次摘读 NR31、NR32、NR57。四次尝试后停止探索。旧队列、长期目标和 X 均未启动。原生 Rethlas 独审只覆盖列出的结构命题，未做 Lean 形式化。离线包解压后运行 `python verify-package.py` 可核对内容和独审输入输出。
