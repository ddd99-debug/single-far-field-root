# C2：C067 完整二阶机制及当前原题构造消费者

2026-10-22 UTC／香港；既有 sub56；execution_backend: PHAROS。
任务：[helper_c_second_order_historical_consumer.md](../../tasks/launch-20261021/helper_c_second_order_historical_consumer.md)。
**ADVICE_ONLY。本次恢复有原审的历史机制并审计移植接口；没有新接受、原题反例或新不可能定理。**

**结论：C067 确实支付了真实二阶响应及条件性的实际双侧下降；它没有支付 n28 的完整第二零壁修补。** 这不是因为必须先有某个通用实逆才能下降：在 C067 自己的完整目标、无约束实图控制和非锁定驻点处，一次真实下降已经有证明。当前移植更早的区别是目标和伴随问题发生了变化；保持六实精确调谐还改变了驻点方程和 Hessian。旧证明不能直接成为当前全壁修补的一步。

有一个值得保留的具体用途：C067 的局部 Hessian 计算可作为**实际第二壁值迹目标**的驻点检验模板，使用该值迹生成的完整伴随场，不自由指定伴随相位。下文给出精确消费者、调谐项及一个单独的 worker-ready 问题。没有重复 C1 的高阶 multiplet 合成、C3 的 C104—C124 阅读或既有 n27/n28/C090 整稿审查。

## 1. 精确来源、实际原审与本次阅读

全部 C067 原件来自本项目只读镜像 `materials/rethlas-history-20261021/repository.git`，固定提交
`5afeef3da02a27edf671e3b35f90083fd504ec03`。
记 `R=research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_067/`，
`D=R/phase061/continuation_003/`。

本次实际连续读齐 **最终 S 全61行、最终 P 全282行**，包括 E1—E5 与完整内嵌 A—D 依赖 §§0—10／Final scope；不是仅读新 E 或 RESULT。P 的两段阅读为1—145、146—282。实际 `resp2_structured.json` 的返回声明、完整公开 verification_report、verdict、repair_hints 均全文读。原审为 `correct`，critical_errors／gaps 均空；原绑定时间为 **2026-09-20T09:55:10.381883+00:00**。

| 原件 | Git blob OID | 本次 SHA256 |
|---|---|---|
| `D/SUBMITTED_STATEMENT_REQ2.md` | `541d29a1c07efd6d50903e7d13cfbd6caae6c45e` | `fd021720faf12c0c26214612b63a41f56b5359bd0822c63b0eadd50ffa5facec` |
| `D/SUBMITTED_PROOF_REQ2.md` | `229705d037241a12f6a5f7e0f85fd29e074041ee` | `4a1fd659ece98c32cb5bcb7fe655b7c6baa1f94b0322081b5f6c99f10b9bb820` |
| `D/resp2_structured.json` | `6ac249fa6f4a9159ef65b9a91aa53bd0ef399119` | `052c72a221100bd82404c40a028f8e082a3726d4032a7074b5a8431670bde783` |
| `D/req2.json` | `6d6ca20520b26e1bccde10d344d550f3f15de0c1` | `ee5881023edfd79824582f26f1a7a9e65c22f527e598eb5b7845e8215a475fed` |

原字节副本位于 [c067_second_order](../../subagents/sub56/review_binding/c067_second_order/BINDING.md)。本次用 jq 原样解码实际请求的 statement／proof，分别与最终 S/P 作 `cmp`，并将真实返回的 statement 与 S 作 `cmp`，三项相同。**服务没有返回 proof echo**；不把请求绑定冒称为服务回传证明。没有读取私有审查过程，没有重跑旧请求。

另全文读了：`R/RESULT.md`（入口 blob `9b98c04ba5f9ae07c032fc6595628a2b7b7a477b`）、`D/RESPONSE_BINDING_REQ2.json`、`ERRATA.md`、`ATTACK.md`全78行、`DEGENERATE_TEST.md`全43行、`post_review_scope/CONTRIBUTION_CORRECTION.md`全70行。ATTACK 组合输出中被截的局部 Cauchy 段，已单独读12—32行补齐。这后三份数学补充是作者研究／贡献校正，**不整体继承 A—E 的原审**。没有把 P 内的论文阅读声明计作本次本人读论文，也没有读 C067 另两套接触／半空间定理的原 P。

原审唯一指出的非实质笔误是 E3 的 “finite-rank Q”：有限秩的是 `I−Q`；所用估计是 `||QJ1||≤||J1||`。S 已正确定义 Q。ERRATA 保留提交字节，没有数学拒绝或修订重投。

保留而不重计的旧完整阅读：

| 对象 | 继续有效的身份 |
|---|---|
| n27 完整 S201行／P927行 | SHA256 分别 `8ce5d5f7e3bbc74a957516b28ed564a81dc92e67d580dea4a5e48f194704cd44`、`1546312b81e22938627cde4ab8e52e7def2407392a431f4cec9f090e6eb91449`；仍 AUTHOR_UNVERIFIED |
| n28 完整 S178行／P710行 | SHA256 分别 `a87be48af59459c1d4fcf5b007d7734d9f71d298271c3ffcd3c1fa2203245657`、`b3b124eafaf0814632073e160ae5da2849812504568d281be7547dc96d8cbff1`；旧完整独立读未见承重缺口，非接受 |
| C090 原 P221行、最终 S、实际请求／返回及两份原审 | 原 P `558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db`；准确范围见旧绑定，未重读这些 wholes |
| 385行 n28审读卡／444行预算卡 | 本次哈希分别 `dcd7415b7034b21656fe2a6e0e665858f9db7e99e17fab224a6e198706ac0b64`、`278b3c851d5e1822c592665e385523a3f667c23a7e031ebb24f329f7ffaa0d5c`；仅定向查接口，不再全文重读 |

n27 审读卡哈希仍为 `4736d48d13752218907f68c3e6f35063920f4f84c2440c3334e2659c91a333ff`。这些原件和旧卡均未修改。

## 2. C067 实际证明了什么

### 几何、物理数据及目标

这是三维、几何之前给定的原 `k>0,d`、系数严格一的 `p=e^{ikd·x}`。B、C 是非空有界单侧光滑障碍，**闭包分离**；B、C、B∪C 的完整外域均连通。不要求材料或边界连通。所有法向从材料指向流体。

C067 的 `v^∞` 使用 `e^{ikr}v^∞/r` 的普通归一化；原题 FF4 振幅为 `4πv^∞`。下文保留这一常数约定。

对任意非空开片 `Xi⊂Γ_C` 和实 `ρ∈C_c^∞(Xi)`，用完整 ambient 微分同胚实现
`x↦x+tρν_C`，固定 B 与无穷远，保留全部组件和拓扑。实际场是

\[
U_t=p+s_t\quad\hbox{于 }G_{B\cup C_t},\qquad U_t|_{\Gamma_B\cup\Gamma_{C_t}}=0.
\]

观察量是固定 **整张 B 壁的法向迹**，并非 C 壁迹或另一张虚拟墙的值迹：

\[
G(t)=\partial_{\nu_B}U_t|_{\Gamma_B},\quad
J_1\rho=G'(0),\quad J_2\rho=G''(0),\quad
Y=L^2(\Gamma_B;\mathbb C)_{\mathbb R}.
\]

令固定有限维光滑复子空间 N 的正交补投影为 Q。完整残差／目标为

\[
F=QG,\qquad \mathcal J=\tfrac12\|F\|_Y^2.
\tag{2.1}
\]

Q 不能随 C 的形变自由变化。在壳消费者中 N 必须恰好是固定 A、B 之间**完整** Dirichlet `k²` 特征空间的外法向迹空间；不截重数、不自行挑模态。

### 全部一、二阶边界项与对偶

记 `g=∂ν_C U`，`w=U'`、`a=U''`。它们是完整外域上的齐次 outgoing 场，B 上零值；C 上

\[
w=-\rho g,\qquad
a=2\rho\Lambda_{CC}(\rho g)+H_C\rho^2g.
\tag{2.2}
\]

`Λ_CC` 是 **整个 B∪C 完整 outgoing DtN** 的 CC 块，B 上 Dirichlet 数据为零，包含全部 C 组件、旧壁反馈及相互作用；不能换成局部半空间或孤立 C 算子。`H_C` 是法向坐标 Laplacian 中的曲率系数。一般形变曲线的二阶法向加速度 η 另给 `−ηg`，从而给观察量 `J_1η`。

对任意粗糙 `z∈Y`，实际伴随 `v_z` 齐次 outgoing，完整边值为
`v_z|B=bar z`、`v_z|C=0`；分离性使其在 C 附近光滑。设 `q=∂ν_C v_z`。完整实对偶为

\[
\langle z,J_1\rho\rangle_{\mathbb R}
=-\int_C\rho\,\Re(gq).
\tag{2.3}
\]

在一阶湮灭条件 `Re(gq)=0` 下，曲率项才消失：

\[
\langle z,J_2\rho\rangle_{\mathbb R}
=2\Re\int_C\rho q\Lambda_{CC}(\rho g).
\tag{2.4}
\]

二阶加速度也只有在相应**无约束一阶驻点**才可如此消掉。零延拓的单层／双层源及 B 法向响应一直保留，原 P§7 有完整分布公式。

### 联合响应稠密的真正承重点

原 P§2 从层势局部 parametrix 得 `σ_1(Λ)=−|ξ|`，没有反演可能共振的单层算子。完整核满足双线性对称、虚部平滑，以及沿表面距离 t

\[
\Re K(x,\exp_x(te))=(2\pi t^3)^{-1}
+O(t^{-2}(1+|\log t|)).
\]

若 z 同时湮灭所有一、二阶响应，极化 (2.4) 得对角外完整核恒等式。在 `g=Re^{iθ}≠0` 的小片写 `q=ib\bar g`，b 实。核的 `t^{-3}` 项与两个一阶差相乘，强迫
`db(e)dθ(e)=0` 对所有切向 e 成立。原单位 plane 排除任一开片上 g 恒相位，因此 `dθ≠0` 的点稠密，推出 b 局部常数。此时齐次 `v−ib\bar U` 的零 Cauchy 数据沿**同一连通完整外域**传播到无穷远；outgoing 衰减与 `\bar p` 的单位模矛盾，故 z=0。

所以联合实闭线性张成和任意小实际形变像的实闭仿射包充满 Y／QY。这一步确实强于找到一个非零响应；但仿射组合不是一副实际障碍，`ρ→−ρ` 也不会给二阶项换号。

### 完整 Hessian 的符号及几何代价

在 `F≠0` 的驻点取 **z=F**，不是任意可设计的对偶。完整式为

\[
\mathcal J''[\rho,\rho]
=\|QJ_1\rho\|^2+2\Re\int\rho q\Lambda_{CC}(\rho g).
\tag{2.5}
\]

设 `g=u+iv=Re^{iθ}`，`Λ_CC=R_op+iI_op`。后一二次型的完整实对称算子为

\[
\begin{aligned}
\mathscr A={}&M_v[M_b,R_{op}]M_u-M_u[M_b,R_{op}]M_v\\
&-M_{bu}I_{op}M_u-M_uI_{op}M_{bu}
-M_{bv}I_{op}M_v-M_vI_{op}M_{bv}.
\end{aligned}
\tag{2.6}
\]

这保留了全部辐射虚部；它们平滑，并非零。双对易子将实部降到 −1 阶，没有残留零阶对角乘子；低阶 DtN 符号从 −2 阶起贡献。三维边界切平面为二维，若 τ 是垂直 ξ 的单位切向，则

\[
\sigma_{-1}(\mathscr A)
=\frac{R^2}{|\xi|}\,db(\tau)d\theta(\tau).
\tag{2.7}
\]

若 `db,dθ` 不平行，或负向平行且 `dθ≠0`，选局部实包络
`ρ_n=χ cos(nψ)`，其二次型为一个严格负的 `c/n+O(n^{-2})`；B/C 分离使正项 `||QJ_1ρ_n||²` 超代数小。**先固定一个足够大的有限 n，再取足够小的正／负 t**，即得到真实 `𝒥(C_t)<𝒥(C)`。

故正残差的 `C^∞` normal-graph 局部极小值必须满足

\[
db=\lambda\,d\theta,\quad \lambda\ge0
\quad(g\ne0,\ d\theta\ne0).
\tag{2.8}
\]

局部为 `b=β(θ), β'≥0`，不是全局单值 θ 定理；g 零点和相位临界点没有被除掉或自动分类。此条件必要、不充分，未证明存在或不存在这样的极小值。

几何预算仅是每个固定背景／固定光滑方向的小图存在性：管状嵌入、与 B 的分离、ambient 图小ness、完整正问题逆连续性。没有量化的一致步长或累计可承受成本。`||ρ_n||_{C^m}=O(n^m)`；归一化到有界 `C^m` 后的负 Hessian 规模为 `O(n^{-2m-1})`，更不是统一下降效率。

## 3. 哪些“新问题”其实历史已回答

原 P§8 的精确接口是

\[
F_{A\cup C}=F_{B\cup C}
\quad\Longleftrightarrow\quad
\partial_{\nu_B}U_{B\cup C}\in N(E_{B\setminus\bar A}).
\tag{3.1}
\]

反向通过完整壳特征场与外场同值、同方向法向 gluing，取消人工 B 界面；A 与 C 的真实源保留。没有仅凭一个壳谱条件替代整壁匹配。S(D) 是假设已经有此匹配对后的局部破坏结论，**其存在破坏方向已由旧一阶单射性及 N 有限维推出**，贡献校正对此给出完整证明；不是二阶新构造。

下列失败均已经在实际历史文本中执行，不能再报成新突破：

| 企图跨越的箭头 | 原记录的准确反检验 |
|---|---|
| 局部 Helmholtz＋零壁足以排除单调锁定 | ATTACK§2 从真实单位 plane 背景的平壁片出发，构造局部解析伴随 `q=iθ\bar g`；只有局部 Cauchy 解，未给全局 outgoing／整壁／残差数据 |
| 辐射通量强迫伴随为零 | ATTACK§3 保留 B 数据，得到 `4πv∞(−d)=||F||²` 及 `k||v∞||²=Im∫_B F∂νv`；B 的未知法向响应不能删掉 |
| 乘积实部的变号矛盾 | `Re(Uv)` 有符号不定的梯度源和正零阶项，没有所需最大值原理 |
| 商的正权能量 | `v/(i\bar U)` 的权 `\bar U²` 为复数且可退化，B 上还保留残差造成的一阶极点／通量 |
| 主符号零方向由负 `k²` 项自动下降 | DEGENERATE_TEST 的完整半空间计算同时出现横向局部化能量：`a²( ||∂yχ||²−k²||χ||² )/(2N³)`；二者同阶，窄片可为正 |
| 不断严格下降就有合法零端点 | 原 ATTACK§5 已明确高频成本、无统一步长、无紧性／零达到；它没有给真实可迭代修补 |

半空间计算和局部 Cauchy 例子只是其明确范围的反检验，不是全局 stationary original geometry 或原题反例。原阶段自己给出的第一未证问题，已经是**完整原残差的全局单调锁定系统**，并明确即使排除它，零达到仍另欠。

## 4. 当前 n27/n28 的真正消费者

以下新接口整理是 ADVICE_ONLY。用 `\mathsf B` 表示 n27 的六实内壁矩阵，避免与 C067 障碍 B 混名。

### 完整第二壁方程及同数据出口

当前每个有限正 h 的 `D_h(f)` 是实际合法 CB，仍用同一原 k,d、单位 p；其六口、腔、接头、内壁及完整补都保留。精确调谐为
`Re Z_h(f,\mathsf B_h(f))=t_h²A`，`t_h=h³e^{−μ/h}`。

取一张位于受控外 collar、包围全部 D_h 的完整光滑嵌入闭壁 Σ，令 `X_s` 为其实 normal graph。实际零壁残差是

\[
\mathcal T_h(f,s)=U_{D_h(f)}\circ X_s|_\Sigma,
\qquad \mathcal K_h(f,s)=\tfrac12\|\mathcal T_h(f,s)\|_{L^2(\Sigma,dS_0)}^2.
\tag{4.1}
\]

这里固定参考面积 `dS_0`，便于与移动墙的面积导数区分。零残差意味着整张第二壁上的复值都为零。若 Σ_s 的有界侧也是合法 CB 且与 D_h 保持正距离，则在其完整外域上用正问题唯一性识别同一 U，即得到两个不同合法体的同一完整复 FF4。这个出口没有有限模态近似，也没有要求额外入射。

但 n28 未供给某个 `W_f|Σ_s=0` 的 seed，也未供给一个有已付修补余量的小 `\mathcal T_h`。`U_h→W_f` 的误差小，**不等于 `W_f` 本身在某张完整壁上小或为零**。参数多、有限迹投影、AP 相对误差均不能代付这一步。

在 n28 已付的低解析宽度里，完整极限为

\[
W_f=V_f+H_fc_f,\quad c_f=(A-ikG_f)^{-1}b_f,
\quad b_f=4\pi F_f(-e),\quad G_f=F_f^*F_f.
\]

这里 `F_f=H_f^∞` 同样是普通归一化；坐标方向 e 由既定旋转 `Oe=d` 决定，没有更换原入射或增加测量。

在基点和给定候选 Σ，记 `r=∂νΣW`，则一阶消费者为

\[
D\mathcal T_0[f,\eta]
=\{-\mathcal P(fq_0)+H\,dc[f]\}|_\Sigma+r\eta,
\tag{4.2}
\]
\[
dc=(A-ikG)^{-1}(db+ik\,dG\,c),\quad
dH=-\mathcal P(f\Lambda_L\operatorname{Tr}H),
\quad db=4\pi(dH)^\infty(-e),\quad
dG=(dF)^*F+F^*dF.
\tag{4.3}
\]

`q0` 含原填充背景和六个实际原子列的完整 DtN；`(dH)c` 在无限维第一项内。欲作 Newton 修补，真实方程是 `(4.2)=−\mathcal T_0`，其必要实相位方程为

\[
\Im\!\left(\bar r[-\mathcal P(fq_0)+Hdc[f]]|_\Sigma\right)
=-\Im(\bar r\mathcal T_0).
\tag{4.4}
\]

实 η 被消去，但在 r 零点仍须完整复方程及真实速度的延拓。C067 没有为此算子给 range、实右逆或残差专属修正。

### 不能把 C067 的 B/C 直接改名为这里的两个体

1. C067 的 C 与非空 B 闭包分离；作为紧分离材料，B∪C 不是材料路径连通的当前 CB。加管连接会改变完整响应，原同数据不随连接自动保留。
2. n28 的填充图 `Γ_f` 是比较问题的完整墙；六口处不是实际 D_h 的 Dirichlet 墙。它不能充当 C067 的固定全 B 壁。
3. 当前 Σ 是实际源体外的**观察／待零表面**，尚不是 U 的 Dirichlet 壁。把它加入散射障碍，得到的是另一个实际场。
4. 若用 (3.1) 路径重新制备固定壳与分离共同材料，则还须真实完整 E、匹配残差，以及使最后两体满足 CB 的合法消费者；当前源稿没有提供这些输入。取 `N={0}` 或自由挑 N 不能改变这一事实。

这说明直接移植在目标／几何识别处已欠输入，并非 C067 的正面定理失效。

### 精确调谐使驻点和二阶式不同

记 `\mathcal R_h(f,\mathsf B)=Re Z_h(f,\mathsf B)−t_h²A`，将未约束的目标写为 `K(f,\mathsf B,s)`。在已付的实 IFT 范围内

\[
\mathsf B'[u]=-\mathcal R_B^{-1}\mathcal R_f[u],
\quad
\mathsf B''[u,u]=-\mathcal R_B^{-1}
(\mathcal R_{ff}+2\mathcal R_{fB}\mathsf B'
+\mathcal R_{BB}[\mathsf B',\mathsf B']).
\tag{4.5}
\]

对固定 s、同一个 f 方向的约束 Hessian 不是单独 `K_ff`，而是

\[
K_{ff}+2K_{fB}\mathsf B'+K_{BB}[\mathsf B',\mathsf B']
+K_B\mathsf B''.
\tag{4.6}
\]

因此只知道沿 f 的驻点，不能声称 C067 的 `Re(gq)=0`，也不能删最后加速度项。等价地，驻点有六实乘子 λ，以
`K_B=λ\mathcal R_B` 确定；正确二次型是 Lagrangian `K−λ\mathcal R` 在切空间上的 Hessian。即使先限 `\mathcal R_f[u]=0`，一般仍有 `\mathsf B''=−\mathcal R_B^{-1}\mathcal R_{ff}`。

固定远口 patch 上，旧预算卡实际保留

\[
(Z_{ff})_{ij}=-\langle uq_j,\Lambda_W^P(uq_i)\rangle
-\langle uq_i,\Lambda_W^P(uq_j)\rangle
-\int H u^2q_iq_j
\tag{4.7}
\]

及一般图的面积／切向项。这里 `q_i` 为完整 lift 的法向迹，`Λ_W^P` 保留其矩约束和实际体源；不是 C067 的齐次外域 `Λ_CC`。此项会进入 (4.6)，不能因矩阵只有六维便当作零或忽略其高频作用。

若同时移动 Σ，残差二阶导数还包括 `2∇U'·V_Σ+D²U[V_Σ,V_Σ]+∇U·A_Σ`，目标 Hessian 再含完整 `||T'||²+Re∫bar T T''`。(4.6) 只列固定观察墙时的调谐链式项，没有将这些待零壁交叉项判为零。

## 5. 真正可沿用的局部机制，及尚缺的预算

对于 (4.1)，即使暂时不固定 A，伴随也须由真实残差生成。固定有限 h、固定 Σ，用 `L=Δ+k²`，与 (2.3) 一致的符号选择是

\[
Lv=-\overline{\mathcal T_h}\,\delta_\Sigma\quad\hbox{于 }G_{D_h},
\qquad v|_{\Gamma_{D_h}}=0,\qquad v\hbox{ outgoing}.
\tag{5.1}
\]

它在 Σ 连续，外减内的同方向法向跳跃为 `−bar T_h`。这是数学伴随测试场，不是给 U 添加物理源。对单纯实 normal 速度 ρ，Green 配对给
`D\mathcal K[ρ]=−∫ρ Re(gq)`，`g=∂νU,q=∂νv`。观察面与控制片分离，v 在控制片附近光滑，观察响应仍平滑。

**正面可复用处：**若在这种无约束真实 patch 控制下有驻点，C067 E 的局部双对易子计算有同样的物理入口；曲率由该驻点抵消，完整 DtN 与正的一阶响应平方必须保留。它为检查非单调锁定的实际下降提供明确模板，无需先假定全实相位逆。这里是拟移植机制，不是已经给此新目标发出的接受。

**不能复用处：**C067 B 的“b 常数即 z=0”用了 v 在整个外域齐次。现在 v 在 Σ 有 (5.1) 的残差层源；`v=ib\bar U` 从控制墙片只能沿不穿该源面的流体传播，不能直达无穷远后照搬矛盾。故联合湮灭子／稠密结论也不由这个局部模板自动继承。不能自由选一个 `q=iβ(θ)\bar g` 后称其是 (5.1) 的真实解。

预算方面保留三个不同层次：

| 对象 | 已有内容 | 当前未付 |
|---|---|---|
| C067 单个背景的光滑 patch | 固定有限高频后真实双侧小步下降 | 改变背景时统一增益、允许步长、累计几何和零达到 |
| C090／444行卡的固定远口光滑子类 | 全部列／load／Gram／背景与再调谐加速度的一致前向 `H^(1/2)` 平方余项，固定 `C^(6,1/2)` 安全半径 | 真实残差的可解性及修正成本；第二壁相关预算 |
| n28 有限 jets 消失的解析 `X_sigma` | 固定复控制球、同根完整响应、低输出宽度 `0<tau<log(b/(L+2rho))`；可作该强输入范数的普通 Cauchy 二阶控制 | 全相位逆；不可将其输入范数换成临界 `H^(1/2)`；不继承远口 patch 的全口部预算 |

`χ cos(nψ)` 一般不是 n28 的全局解析有限-jet 空间元素；解析函数也不能在六个开帽恒零。即使另用解析逼近保住某个有限方向的负号，控制范数和允许步长还需另算，不能把该定性逼近说成固定解析余量的修补。

旧预算卡若将来有真实修正 u，才可使用其明确门槛

\[
K_6\|\mathcal T\|<r_*,\qquad C_*K_{1/2}^{\,2}\|\mathcal T\|<1.
\tag{5.2}
\]

C067 不给这些 K，也不给 `\mathcal T`。上界 `C_*` 不能变成下降增益下界；Hessian 负号加每方向 `o(t²)` 也不是背景／频率一致的 Taylor 步长。当前完整二阶成本没有被判为必定爆炸。

n28 已反驳的强全响应解析宽度估计仍然失效；实际投影 `(4.4)` 可能抵消部分奇异性这一可能性仍开放。C067 的光滑局部符号既没证明该抵消，也没排除它。R019 的一般双壁 section、同原 plane 有限远照射和联合自洽 degree，均保留原审范围；本文不把该历史成功机制降为形式框架。

## 6. 一个不重复的下一问题

**建议只检验：同一有限正 h 的实际六口 CB 源体，对完整第二壁残差生成的伴随 (5.1)，能否出现非零 stationary residual 的全局单调相位锁定？** 不再重证一般密度，不另造 detached 局部反例，不需先补全实相位逆。

为使问题直接检验 C067 的准确锁定式而不把调谐乘子藏掉，可在同一已制备源体上固定实际内矩阵 `\mathsf B_0`，只动与六口保持固定正距离的光滑外壁片 P；原有矩阵 A 随真实几何取

\[
A_h(f)=t_h^{-2}\Re Z_h(f,\mathsf B_0).
\tag{6.1}
\]

这不是自由加载或新增 multiplet；只是允许旧六实设计参数跟随实际形状。旧固定 patch 预算 `\mathcal R_f=O(t_h²)` 给小控制下 `A_h(f)−A_h(0)=O(\|f\|)`，仍在一个固定有界参数邻域。每个有限 h 的全正问题是原问题；**不声称 n28 的固定 A 导数公式原样适用于该路径**。若坚持固定 A，则应改做 (4.5)—(4.7) 的约束 Hessian 问题，不能沿用下面未加乘子的锁定式。

工人输入应是既有 n27 的同一有限正几何与原 k,d,p，一张包围该体且与之分离的完整合法候选 Σ，以及 P。原 seed 不另造、腔／六口／全部真实流体不删。把目标设为 (4.1)，允许 P 上真实控制与 Σ 的实 normal 图；固定参考面积。待检验系统是

\[
\begin{gathered}
LU=0,\quad U|_{\Gamma_D}=0,\quad U=p+\hbox{outgoing},\qquad
T=U|_\Sigma\ne0,\\
Lv=-\bar T\delta_\Sigma,\quad v|_{\Gamma_D}=0,\quad v\hbox{ outgoing},\\
\Re(gq)=0\ \hbox{于 }P,\qquad
\Re(\bar T\,\partial_{\nu_\Sigma}U)=0\ \hbox{于整张 }\Sigma,\\
q=ib\bar g,\qquad db=\lambda d\theta,\ \lambda\ge0
\quad\hbox{于 }P\cap\{g\ne0,d\theta\ne0\}.
\end{gathered}
\tag{6.2}
\]

第二个实驻点条件来自移动待零壁，不能用独立的残差相位替代。所有条件必须在**同一个真实 U、同一个由 T 唯一确定的 v** 上同时成立。无全局 θ 假设，Σ 的 jump 与 g／相位临界集合完整保留。

可交付的推进是：用这些完整源／全壁条件给出实际不相容性；或给出一个真实有限 h 配置实现该系统；或确定一个确切、未被旧反检验支付的全局边界量作为首障碍。局部 CK 配一个 b、丢 Σ 跳跃后走到无穷远、只算主符号零方向的负 `k²` 项，都已知不能回答它。即使得到不相容性，仍只推进驻点阶段，不能省略受控下降、近根／seed、完整几何紧性与达到零。

该 probe 复用同一实际源和旧固定 patch 预算，不要求 C1 再做高阶源合成，也不占 C3 的历史批量恢复。是否派工由 main 决定；本次没有创建角色或提交。

本有界任务自然完成。仅新增本报告及本人目录内的 C067 原件／行政绑定副本；无数学计算、gate、私有工人记忆读取、根账本／GM／事实图／Goal／模型／账户改动或外部发布。当前原题完整反例与一般唯一性均未由本报告解决。
