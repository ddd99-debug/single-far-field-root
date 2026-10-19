# C149 设计反检：双壁完整 Green 周期的有限输运

**状态：`TASK_DESIGN / AUTHOR_RESEARCH`。** 新公式与设计未获本轮原生核验接受，不是 Horizon／Lean 证明。C148 接受不覆盖本文件。主线是实际构造有限、有根、保留完整补偿的源 cycle；形式工具不能替代构造。

## 1. 与既有排除定理的量词关系

| 已有结果 | 仍须继承的边界 | C149 改变的对象 |
|---|---|---|
| C146 指定紧支撑管内修补盖 | 保持指定带根边界、避核且全在该管内时，完整周期为 p，不能恢复原非零场胚 | 允许使用完整实际 A0 等已付源图中的非局部片，但须实际走出该受限支撑类 |
| C147 原 G 源族及指定 T/G、有界 A1／叶片修补 | 支撑类别的精确边界不等于物理场最大延拓域；外球 p 周期与原 G 小球 U 周期有区别；完整 A0 未被该有限支撑结论一并排除 | 源 cycle 可分片并带完整三链、侧面和补偿，数据仍只来自原带标记全场图册 |
| C148 指定共同 Q 壁 | 原坐标方向下真实切向／法向退化，以及小 Z 扰动的限定障碍，均保留；有限大绕行和任意场继续未被排除 | 场点积分不再求解该共同 Q 壁上的密度；源片不必在 Q，也不必组成一张共同变形壁 |

这些区别**不证明所需 cycle 存在**。修补仍在旧受限支撑中时，旧定理立即适用。新增 cap／side 若在已付源图册之外，其 U 与梯度必须独立先建立。

## 2. 完整 current 与单位法向：消根不等于继续

取同一原相位的核，约定 `(Delta+kappa^2)Phi_sigma=-delta`，令

$$
\eta_\sigma(Y,v)=\Phi_\sigma(Y-v)\,\iota_{\nabla U_\sigma(v)}\mathrm{vol}
-U_\sigma(v)\,\iota_{\nabla_v\Phi_\sigma(Y-v)}\mathrm{vol},
\quad \mathrm{vol}=dv_1\wedge dv_2\wedge dv_3.
$$

在**源场与核均已定义且根相容**的无源域内，

$$
d_v\eta_\sigma=(\Phi_\sigma\Delta U_\sigma-U_\sigma\Delta\Phi_\sigma)\mathrm{vol}=0.
$$

离开 Q 的源片须保留第二 Green 项；minus 保持原 sharp 联系。

若已存在环境全纯零场胚 U=Pg，取 `dP wedge Omega_Q=vol`，则

$$
\eta_\sigma|_Q=\Phi_\sigma\,\chi g\,\Omega_Q,
\qquad\chi=\nabla P\cdot\nabla P.
$$

P1!=0 时取 `Omega_Q=dv2 wedge dv3/P1`；chi=0 不妨碍该坐标。对 P 保持流 F，

$$
N_F=\operatorname{cof}(DF)n_0
=\frac{\det DF}{|\nabla P(X)|}\nabla P(FX),
\quad
F^*(q_FdS_F)=\frac{\det DF}{|\nabla P(X)|}\chi(FX)g(FX)dS_0.
$$

面积 J 与单位法向中的 1/J 确实相消，但 **g(FX) 的全纯性正是需要证据的内容**。W 的 det DF=1 不能套到一般复合流。C148 的源—源对角退化不必机械移植到本轮场点积分，却也没有被“消根”修好；若重新调用原边界算子，仍须重建它的核、跳跃和函数空间条件。本轮必需的是完整目标邻域与全部源支撑之间的严格核余量。

## 3. 同一 kappa 的自包含有限 jet 反检模型

以下只是局部解析模型，**不是原 quartic、实际物理密度或 CB 障碍物对**。它否定未经补充的一般推理，不排除原双壁约束可能推出全阶特殊兼容。

令

$$
s=x+iy,\quad t=x-iy,\quad w=z,\quad P_*=t-s^2.
$$

有 `Delta=4 partial_s partial_t+partial_w^2`，Q_* 光滑，且

$$
\chi_*=(1-2s)^2+[-i(1+2s)]^2=-8s.
$$

对任意整数 N>=0，在 `t=s^2!=0` 附近固定满足 `t^(1/2)=s` 的原分支，定义

$$
U_N=(t^{N+1/2}-s^{2N+1})e^{i\kappa w}.
$$

两项各自只依赖 s 或 t，所以混合导数为零；w 导数给 `-kappa^2 U_N`，故精确满足原同一 `Delta+kappa^2`。在指定 Q_* 片上 U_N=0，但半整数幂使它不能全纯穿过 t=0。

以 r=P_* 展开 U_N=r g，二项式展开直接给

$$
g=\sum_{j\ge0}g_jr^j,\qquad
g_j=\binom{N+1/2}{j+1}s^{2N-2j-1}e^{i\kappa w}.
$$

于是

$$
\chi_*g_0=-4(2N+1)s^{2N}e^{i\kappa w}
$$

对所有 N 都全纯穿过 s=0。N=0 时 g0 已有极点，说明全纯 flux 不够；N>=1 时 g0,...,g_(N-1) 全纯，g_N 才出现 `1/s`。任意预定有限 jet 上限均可取较大 N 通过，完整场仍分支。模型只作防错测试。

在 r=P 的平滑图中，写

$$
L=a\partial_r^2+2b\cdot\partial_r\partial_z
+c:\partial_z^2+d\partial_r+e\cdot\partial_z+\kappa^2,
\quad a=\chi.
$$

U=r g 给 `L(rg)=rLg+2a g_r+2b·g_z+d g`。若 g=Σg_n r^n，首项要求

$$
2a_0g_1+(2b_0\cdot\partial_z+d_0)g_0=0.
$$

简单特征曲线上需分子全纯整除；以后各阶仍有相应条件，还须收敛与正环境半径。实际完整源积分建立后，可核对 PDE 及这些兼容；不能先假设 g 已继续来证明积分可用。

## 4. 双实壁输入合法，但内壁 forcing 不能暗中继续

保留原假想严格嵌套对，令

$$
m=\min_{\overline D}(-P)>0,\qquad
0<\lambda<m,\qquad\Gamma_\lambda=\{P=-\lambda\}\cap\mathbb R^3.
$$

Gamma_lambda 包围原 D，整真实壳层在物理流体内，其实际 U、梯度和足够小的正复 collar 合法。无需新增 D 的凸性、星形性或含原点假设。但这些实流体点及该小 collar 本来就在原 A0；“新增内壁”只增加积分组织，不新增实际场域。

Gamma_lambda 上 U 通常非零。不能把它当成新的 sound-soft 障碍物，更不能照搬外壁 GammaK 的零 Dirichlet／原 entire plane-wave RHS。实参数的 `h_lambda o F_t` 只是重参数化；复参数中的该式需要 h_lambda 的未知空间继续。如果 RHS 再通过原 D 层势评价，必须支付整个复源片与 D 的核根及周期；仅证明它仍在 A0，不产生新中部。

不以未付的 inner-wall CFIE 为桥。源数据绑定原已付全场图，主攻新 cycle 的侧面和补偿。

m 可任意小，不能选择 lambda>=m 的深内壁删除难例。[候选文件](TWO_WALL_TRANSMISSION.md)“内壁阈值与实际 cut”部分给出 lambda_crit 的精确校准：容易直通的子类已在 A0，困难子类仍有实际核接触。这不排除任意源 surgery。

## 5. 三种周期不能混淆，原 p 必须显式保留

记 `I_sigma(C;Y)=integral_C eta_sigma(Y,v)`。在各自真实初始开域及正确根上：

| 实际源 cycle | 已校准周期 |
|---|---|
| 包围 D 的 Gamma_lambda，目标在其物理外部 | p_sigma-U_sigma |
| 包住所选紧目标集的足够大实外球 S_L | p_sigma |
| 原 G 内正向 Cauchy 小球，目标在其合法内部邻域 | U_sigma |

外球 p 周期由原 plane wave 和 radiation/sharp 身份校准；相同全空间 degree 不允许将它换成 G 小球。外球大小及整个紧目标集的根余量须固定，不能用无穷远口头极限隐藏终端增长。

对外壁 Gamma0 与内壁 Gamma_lambda，普通实壳层 Green 公式给：外部目标的两壁周期相同；目标进入两壁间流体时

$$
I_\sigma(\Gamma_0)-I_\sigma(\Gamma_\lambda)=U_\sigma.
$$

复杂历史中必须记录这项 Cauchy charge 怎样进入 root cycle。C145 非零接触补偿、C147 的完整 -U 周期不能被“换内壁”“加外球”吞掉。若采用 `p-I(Gamma_*)` 重构，须先证明该初始 Gamma_* 的周期确实为 p-U；任意局部球不自动满足。

## 6. 有限 surgery 的真实债务

在已付目标重叠窗内，若约定

$$
\partial H=\Gamma_{\rm new}-\Gamma_{\rm old}-\Delta,
$$

则 Stokes 在完整已付源／根覆盖上给

$$
I(\Gamma_{\rm new})=I(\Gamma_{\rm old})+I(\Delta),
\quad U^{\rm arr}=p-I(\Gamma_{\rm new})+I(\Delta).
$$

这里重构式以 Gamma_old 已是周期 p−U 的有效源类为前提。多步原始 cycle 的旧补偿不能删除，累计规则按候选文件第6节；所以有效 cycle 是 `Gamma_*=Gamma_new-Delta`。Delta 必须逐片给出参数化、方向、真实源数据和根提升；不能定义为“恰好补回未知目标 U 的量”。若只在基空间相同、root sheet 不同，片边不相消。普通 meridian 绕一次可改变平方根 sheet；不得直接当作闭合 cycle。

H 若扫过核零，不能直接使用上式：须删去相遇区，明确新增 tube／residue cycle，并证明 ramified Helmholtz 核上的具体系数和方向。若 H 避核，给出真实紧链及余量。形式写下一个 H、引用未适配的 residue 名称或仅比较两个数值周期，都没有建立同调关系。

目标—源余量须覆盖**整个环境目标球**及 Gamma_new、Delta；连接三链须覆盖对应开放重叠。中心点非零不够。源值先属于带历史的 Omega_old，未证同胚的两个图不能按坐标合并。源链的有限性、可积性和紧性也要落实。

完整目标积分直接给环境场时，仍须在真实开放重叠上与原场相同，并用有限同 Q 图链传递零标签。单个 Q 点的零值、同一个代数根、终点看似相同或 off-Q 返回均不足。相邻环境胚一致且同 Q 相对开连通，才允许应用解析恒等定理。

## 7. 原输入与结果分级

任意原 t 不得偷偷化为坐标方向：固定 quartic 没有一般旋转不变性。C148 的坐标方向对角点可以作限定校准，不能替换原有用目标。原 017 中 `C=alpha*t2^3+beta*t3^3!=0` 的结论不得继承到居中 C=0 情形。原 r、b、Rg、完整 A0/A1、015 和叶片范围不缩小；额外源尺度不等于改原数据。

1. **辅助工具**：current 闭合、消根、实双壁恒等式、条件链定理、模型或阈值。均不算阳性桥。
2. **阳性机制**：实际有限有根 cycle 跨过此前共同壁机制的障碍，给完整两侧开胚、正尺度和全部补偿；若目标已在完整旧图册，必须注明仍无新中部。
3. **新中部**：在前项基础上，以原完整双相场和同 Q 标签到达预定有用片，并严格证明它超出完整旧零图册。此时才关闭对应到达箭头；修正 R 与终端预算另证。
4. **原对排除／T_QN**：需要新的实际矛盾及其原量词。某处分支不可去、一个 cycle 失败或指定机制 no-go 都不自动排除原障碍对；一般 CB 更不自动继承。

## 8. 文献与独立核验入口

Assier–Shanin, [arXiv:2008.10673v1](https://arxiv.org/pdf/2008.10673v1), Appendix B 的复 Green 微分计算与 Stokes 用法可作参照，并明确给出三维二形式。但该文特殊二维 Sommerfeld surface 的 finite-basis／double-eight 结论没有建立三维推广；不能导入其全局奇性集、有限基或路径存在性。本轮三维 finite cycle 必须实际构造。

核验须问：初始周期和原签名是否准确？每块 source／side／Delta 的数据是否先付？片边是否在 root cover 中相消？整个目标窗余量与完整胚匹配是否成立？是否越出完整旧零图册？量词是否保留原 t、C 条件和障碍物类？

冻结提交须包含完整陈述、完整证明和实际使用的全部内联／不可变依赖，绑定真实请求与返回及 SHA-256。不能用旧 `correct` 代替缺失定义、原对象身份或目标区间证明。若返回 `wrong`，保留拒绝原件；修复后另冻 statement/proof/dependencies，重新取得该修复稿的实际返回。作者后续不继承接受。**本文件只是设计反检，不是 C149 的独立数学核验。**
