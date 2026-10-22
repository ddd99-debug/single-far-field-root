# C3：真实内壁函数控制、全横模传输与解析宽度障碍

2026-10-22（香港时间）；sub57；execution_backend: PHAROS。
执行任务：`tasks/launch-20261021/helper_c_actual_inner_wall_function_control.md`。

**ADVICE_ONLY。下列新推导未经 worker/verifier 接受。没有获得完整函数右逆、模型整零壁、有限正 h 原题对，亦没有排除这个几何的一切特殊相关修补。**

本次的具体结果是：在 n27 同一六正端口几何中，可以合法加入无限维实内壁函数，并用六个实 affine 参数保持**实际出射** `Re Z` 精确不变。其全部外相位响应必须穿过一段完全不动的真直管。因此得到一个实际全模态分解，以及下面的定量控制代价：

\[
 \|Q_{N,h}\mathcal T_h f\|_{L^2(\Sigma)}
 \le C_h\exp\!\left[-\frac{\pi\ell}{2\sqrt2\,a_{\max}}
                          \sqrt{N+1}\right]\|f\|_{H^5},
 \qquad \ell=\tfrac14,\quad a_{\max}\asymp h.                 \tag{A}
\]

这里 \(Q_{N,h}\) 是**实际接收端**前 \(N\) 个横模所产生的至多 \(12N\) 维实相位空间的正交补；\(C_h<\infty\) 允许依赖整个实际场、全部共振和此有限 \(h\)，不宣称随 \(h\downarrow0\) 一致。式 (A) 在每个固定充分小的正 \(h\) 对**所有 N**成立。它不是三列渐近，也不需要相对 (AP)。

这给出严格强于“同阶 Sobolev 右逆不可能”的筛查：若外壁的指数谱空间宽度为固定 \(\rho\)，则当

\[
 \rho\sqrt{12C_\Sigma}
       <\frac{\pi\ell}{2\sqrt2\,a_{\max}},                  \tag{B}
\]

不存在从该完整空间、甚至其任意有限余维闭子空间，到有界 \(H^5\) 内壁控制的线性右逆。\(C_\Sigma\) 是固定外壁上 \(\lambda_j(-\Delta_\Sigma)\le C_\Sigma(j+1)\) 的几何常数。其证明在第 6 节，不依赖未知的 \(C_h\) 大小。故把 R019 的**固定**宽度机制直接移到越来越细的六通道上不成立；至少要面对 \(h^{-1}\) 量级的宽度代价，或证明实际残差属于更小、具有独立来源的相关类。

还须区分：完整复响应的无限秩在第 4 节得到保留；**实相位投影后的无限秩及下界没有得到**。本卡准确定位了唯一可能承载它的全横模尾算子，未将任意复入口幅度当成真实实壁控制。

## 1. 固定原场和合法的完整内壁控制

用一次坐标变换 \(z=kO^Tx\) 写 n27 几何，\(e=O^Td\) 此后固定。归一化入射为 \(p_e(z)=e^{ie\cdot z}\)，仍是原来预先固定的 \(k,d\) 和系数一；没有随形变更换入射。以下长度、法向导数和谱宽度均在 \(z\) 坐标中；\(\phi_j\) 在该坐标的 L2 空间重新归一化，\(Z\) 与目标 \(A\) 也相应重定义，不保留未缩放的 \(k^2\) 系数。按 \(x=k^{-1}Oz\) 返回原几何即可。

采用 n27 的 \(\widehat D_{h,\beta}\)、\(R_0\)、\(L_0=R_0+1\)、六半径
\(a_p=h e^{h\beta_p}\)，并固定 \(h>0\)、\(\beta\) 与有界实对称 \(A\)。记
\(t_h=h^3e^{-\mu/h}\)，实际基点为

\[
 D_h=T_{B_h^0}\widehat D_{h,\beta},\qquad
 \operatorname{Re} Z(0,B_h^0)=t_h^2A.                       \tag{1}
\]

n27 的这个根及完整补逆目前是其作者来源，非本项目接受事实。本卡不重做其 (AP) 或接收端首系数证明。当前读到的 S/RESULT 已增加 §10A 的 (AP) 作者结论；任务发布时的“尚未证明”对应此前版本。新 §10A 未在此审查或借作前件。

选固定实光滑径向截函数 \(\chi_c\)，在 \(r=R_0\) 的一个小邻域等于一，支集包含在
\(R_0/2<r<R_0+1/4\)。对任意实 \(f\in C^\infty(S^2)\)，置

\[
 V_f(z)=\chi_c(|z|)f(z/|z|)\frac z{|z|},\qquad
 \Phi_{f,B}(z)=z+\chi(|z|)Bz+V_f(z),\quad B=B^T\in\mathbb R^{3\times3}.
                                                                    \tag{2}
\]

\(\chi\) 是 n27 的原 affine 截函数，在 \(r\ge R_0+1/2\) 为零。
这里 \(f\) 是完整实函数，无球谐截断。取 \(H^5(S^2;\mathbb R)\) 范数作局部控制范数，实际几何只取其中的光滑函数；线性估计可延到其 Hilbert 完成。\(H^5\) 控制 \(C^2\)。对固定小的 \(\|f\|_{H^5}+|B|\)，\(\|D\Phi-I\|<1/2\)，紧支集扰动的收缩反解给全局微分同胚。

因此 \(D_h(f)=\Phi_{f,B(f)}\widehat D_{h,\beta}\) 是同一完整材料的形变。腔壁、内口、内侧管段和 smoothed junction 按同一环境映射一起移动；不是在开口上另加边界载荷。全部六条通路仍正宽，材料、完整边界和自身流体的连通性及 genus five 均由微分同胚保留。外半管、外口和 \(r\ge L_0\) 完全固定。

若只需远离嘴口的控制，可再取 \(f\in C_c^\infty(P)\)，其中 \(P\) 是内球壁的固定非口开片。这是合法**光滑**控制，不称为非零紧支撑解析函数。也可以选择实解析 \(f\)；本卡不声称含光滑截函数及原平滑口的整内壁因此解析。最终 strict-N 外壁仍必须完整解析，这一要求没有降低。

## 2. 六实调谐的消元：只保持实际 Re Z

在 n27 的固定参考空间 \(V_h\)、完整三矩 \(\ell_j\)、\(W_h=V_h\cap\ker\ell\) 上，用 (2) 拉回后的实际出射双线性形式 \(\mathfrak B_{f,B}\)。它包括完整球面 outgoing DtN。定义

\[
 w_j-\phi_j\in W_h,\quad
 \mathfrak B_{f,B}(w_j,t)=0\ (t\in W_h),\qquad
 Z_{ij}(f,B)=\mathfrak B_{f,B}(w_i,w_j).                   \tag{3}
\]

固定正 \(h\) 时，基点的完整补逆及形变的算子范数连续性给 (3) 一个正的函数邻域。固定矩的 lift 导数属于 \(W_h\)，所以

\[
 D Z[\dot f,\dot B]_{ij}
      =D\mathfrak B[\dot f,\dot B](w_i,w_j).              \tag{4}
\]

这是真实全形式的公式。lift 有原体源，不能未经处理将 (4) 简化为闭腔本征函数的边界 Hadamard 矩阵。

令

\[
 \mathscr L_h=D_B\operatorname{Re}Z(0,B_h^0),\quad
 \mathscr M_h f=D_f\operatorname{Re}Z(0,B_h^0)f.
\]

n27 给 \(\mathscr L_h\) 是六实维同构，主项为
\(-\frac25(2H+\operatorname{tr}H I)\)（归一化 \(k=1\)）。Banach 参数下仍可直接解同一六维收缩方程：先缩小函数球，使 \(D_B\operatorname{Re}Z\) 与 \(\mathscr L_h\) 的差在其逆下小于 \(1/2\)，再用该逆解 \(B-B_h^0\)。从而有实际实函数 \(B_h(f)\)，满足

\[
 \operatorname{Re}Z(f,B_h(f))=t_h^2 A,\qquad
 B_h'(0)f=-\mathscr L_h^{-1}\mathscr M_h f.                \tag{5}
\]

这给一个正的允许半径 \(r_h\)，可再缩小以保嵌入、补逆和外壁间隙。这里只需要每个有限 \(h\) 的半径正；不报数值半径或随 \(h\) 的最佳尺度。**没有同时要求闭腔的 \(k^2\) 特征值保持不动。** 旧 NONAFFINE 闭谱分支不是 (5) 的前件。

整个实际原场在每个参数处依然是

\[
 U_h\circ\Phi=w\alpha+v,
 \quad Z\alpha=b,
 \quad b_j=4\pi f_j^\infty(-e),
 \quad -\operatorname{Im}_H Z=G
 \quad(k=1),                                               \tag{6}
\]

其中 \(v\) 是全矩补空间的原平面负载解，\(G\) 是同一三列的完整远场 Gram。若使用 FF4 列，辐射因子相应为 \(1/(16\pi^2)\)，不混用。实际 lift 的体源仍是原 \(Z\rho\)；原总场才是全自身外域中的齐次解。

例如沿 (5) 求导，

\[
 \dot\alpha=Z^{-1}(\dot b-\dot Z\alpha),\qquad
 \dot b_j=4\pi\dot f_j^\infty(-e),\qquad
 -\operatorname{Im}_H\dot Z=\dot G.                         \tag{7}
\]

\(\operatorname{Re}\dot Z=0\) 不使 \(\dot Z\) 或 \(\dot b\) 为零。全部两相、负载和辐射变化都留在后面的实际入口算子中；没有独立复振幅。

## 3. 实际相位算子与不动的完整横模通道

固定一张合法、完整、解析的候选外壁 \(\Sigma\)，严格包围 \(\overline B_{L_0}\)，有正间隙；不假定它是零壁。写

\[
 U=U_{D_h}[p_e],\quad q_h=\partial_{\nu_D}U|_{\partial D_h},
 \quad q_\Sigma=\partial_{\nu_\Sigma}U|_\Sigma,
 \quad J_\Sigma F=\operatorname{Im}(\overline{q_\Sigma}F).
\]

令 \(n_h(f)\) 是 (2)、(5) 在实际整壁产生的实法向速度；完整 Euler 导数 \(u_f\) 满足

\[
 (\Delta+1)u_f=0\text{ 于整个 }G_{D_h},\quad
 u_f|_{\partial D_h}=-q_h n_h(f),\quad u_f\text{ outgoing}.
                                                                    \tag{8}
\]

其入射导数为零。定义 \(\mathcal T_h f=J_\Sigma(u_f|_\Sigma)\)。实外壁速度 \(g\) 的完整迹导数是
\(u_f|_\Sigma+q_\Sigma g\)，而 \(J_\Sigma(q_\Sigma g)=0\)。这不除以任何可能有零点的法向导数。

单写 (8) 不是本卡的新工作。关键是：在六根真管中，取轴向坐标

\[
  R_0+5/8<s<R_0+7/8,\qquad \ell=1/4.                     \tag{9}
\]

这里原 smoothed-min 几何恰是圆柱，半径为 \(a_p\)；离两个圆球 junction 的距离固定正。两种形变在整个 (9) 上均为恒等，所以**调谐后的同一实际体**仍有这六段真圆柱。这不同于把整个已弯曲的管错误地套入直管公式。

设单位圆盘完整 Dirichlet 谱为 \((\nu_n,\psi_n)\)，包括全部方位重数；在半径 \(a_p\) 的圆盘上使用 L2 归一化基 \(a_p^{-1}\psi_n(\cdot/a_p)\)。充分小的 \(h>0\) 满足 \(a_{\max}^2\le\nu_1/2\)，全部模式均为 evanescent。记

\[
 \kappa_{pn}=\sqrt{\nu_n/a_p^2-1},\quad
 d_{pn}=\kappa_{pn}\coth(\ell\kappa_{pn}),\quad
 s_{pn}=\kappa_{pn}\operatorname{csch}(\ell\kappa_{pn}).    \tag{10}
\]

解每一个轴向 ODE 的两个端值问题给精确管 DtN 块

\[
 \begin{pmatrix}\mathsf D_h&-\mathsf S_h\\
                 -\mathsf S_h&\mathsf D_h\end{pmatrix},
 \qquad\mathsf D_h=\operatorname{diag}d_{pn},\quad
       \mathsf S_h=\operatorname{diag}s_{pn}.              \tag{11}
\]

令 \(\mathcal X_h=\bigoplus_{p=1}^6 H^{1/2}_{00}(a_p\mathbb D)\)，取等价能量范数

\[
 \|\xi\|_{\mathcal X_h}^2
       =\sum_{p,n}\omega_{pn}|\xi_{pn}|^2,
 \quad \omega_{pn}=(1+\nu_n/a_p^2)^{1/2}.                \tag{12}
\]

右切面外的 receiver 包含整个真实外口、所有 smoothed junction、所有口间作用和无穷远。用其向管侧的法向定义全 outgoing DtN \(\mathsf N_h\)，用 \(\mathsf E_h\) 表示右切面 Dirichlet 数据到 \(\Sigma\) 的完整场迹。receiver 在所有允许 \(f,B(f)\) 下固定。于是实际导数的两端迹满足

\[
 (\mathsf D_h+\mathsf N_h)\xi^+_f=\mathsf S_h\xi^-_f.    \tag{13}
\]

\(\mathsf D_h+\mathsf N_h:\mathcal X_h\to\mathcal X_h^*\) 在此固定 \(h\) 可逆：等价地将六段圆柱连到 receiver，并在左切面加零 Dirichlet 盖；其完整流体连到无穷远，齐次 outgoing 零壁解由唯一性为零。截断外域的 coercive-plus-compact 形式给 Fredholm 指数零，管 Dirichlet 问题由横向 Poincaré 可逆，消元即为 (13)。所以没有额外假定封闭腔不共振，也没有为 receiver 偷换一个实自伴端条件。不需要 \(h\)-一致的逆界。

定义**实际**入口算子 \(\mathsf I_h f=\xi^-_f\)。形状微分和固定 \(h\) 的全出射逆给
\(\mathsf I_h:H^5(S^2;\mathbb R)\to\mathcal X_h\) 有界。它包含 (7)、全部补解及口间反馈，绝不是任意指定入口数据。得到本卡使用的精确分解

\[
 \boxed{\quad
 \mathcal T_h
 =J_\Sigma\mathsf E_h(\mathsf D_h+\mathsf N_h)^{-1}
                   \mathsf S_h\mathsf I_h .\quad}         \tag{14}
\]

这里的 Green/DtN/Poisson 均是分析实际直问题的数学算子，没有引入完整 Green 测量。

## 4. 有限共振列之外，真正的函数部分在哪里

把 \(\Pi_N\) 定义为每口前 \(N\) 个完整横向本征向量的投影。令

\[
 Y_{pn}=\mathsf E_h(\mathsf D_h+\mathsf N_h)^{-1}e_{pn},
 \quad
 \mathcal Y_{N,h}=\operatorname{span}_{\mathbb R}
 \{J_\Sigma Y_{pn},J_\Sigma(iY_{pn}):p=1,\ldots,6,\ n\le N\}.
                                                               \tag{15}
\]

\(e_{pn}\) 是相应 dual 坐标向量；其规范化只改变列的非零实倍数。\(\dim_\mathbb R\mathcal Y_{N,h}\le12N\)。在这些坐标下，(14) 是完整收敛级数

\[
 \mathcal T_h f
       =J_\Sigma\sum_{p,n}Y_{pn}s_{pn}(\mathsf I_h f)_{pn}. \tag{16}
\]

每一个固定横模产生的是一个完整空间函数 \(Y_{pn}\)，不是一个自由空间 multipole。仅改变六个基模系数仍只有有限秩，哪怕它们各含全部外球谐。三共振振幅的导数 \(w\dot\alpha\) 也仅有至多六实维；六 affine retuning 作为 raw 控制到响应的差，至多增加六实维。

因此可取有限维空间 \(\mathcal F_h\) 包含 \(\mathcal Y_{1,h}\)、这三列的实/虚相位迹、以及六 raw affine 响应相位迹。设 \(P_{\mathcal F_h}\) 为其 L2 正交投影，则**精确**剩余算子是

\[
 \mathcal K_h=(I-P_{\mathcal F_h})\mathcal T_h
  =(I-P_{\mathcal F_h})J_\Sigma\mathsf E_h
    (\mathsf D_h+\mathsf N_h)^{-1}
    \mathsf S_h(I-\Pi_1)\mathsf I_h .                    \tag{17}
\]

(17) 指定了本几何中唯一可能产生非有限秩的相位部分：**无限列高横模的实际入口激发、完整接收端变换及最后实相位投影的合成**。不存在一个可单独命名为“第一个非有限秩模式”的有限 \(n\)；任何有限组模式仍有限秩。

完整复场响应确实不是有限秩。证明可只用内球非口开片上的光滑实 \(f\)。若其完整外迹为零，outgoing 外唯一性和整个连通自身流体上的唯一延拓使 \(u_f=0\)，于是 \(q_h n_h(f)=0\) 于整壁。\(q_h\) 在任何开壁片不能恒零，否则原 \(U\) 的零 Cauchy 数据使它恒零，与单位平面远部矛盾。因此 \(n_h(f)=0\)；raw 径向速度在该开片上是注入的，只有至多六维可被 retuning 速度抵消。故完整复响应在这个无限维实控制空间上核至多六维，像必无限维。

**这一证明不能穿过 \(J_\Sigma\)。** \(J_\Sigma u_f=0\) 只给相位对齐，不能推出完整迹为零。现有原生 ccec61f8b1a236b2 也明确只给 cross-wall compactness、完整伴随、强制 scalar annihilator 和 generic-fluid 点秩；它不保证候选整外壁满足满相位秩。即使放开成任意复入口数据会得到一个无限秩接收问题，也不能用它替代 \(\mathsf I_h\) 的真实实控制像。因此本卡没有为 (17) 证明无限秩、稠密像、有限余核或正的奇异值下界。

## 5. 全高模代价与可直接检查的残差测试

单位圆盘包含于边长二的正方形，Dirichlet 单调性和正方形显式本征值给

\[
 \nu_n\ge\frac{\pi^2}{4}n.
\]

具体地，正方形中本征值不超过 \(\Lambda\) 的正整数对至多 \(4\Lambda/\pi^2\) 个，故上式不需 Weyl 渐近。由 (10)，

\[
 \ell\kappa_{pn}\ge
  \frac{\pi\ell}{2\sqrt2 a_{\max}}\sqrt n=:c_h\sqrt n.
                                                               \tag{18}
\]

在 (12) 及其对偶范数中，\(\mathsf S_h\) 的正规化奇异因子为
\(s_{pn}/\omega_{pn}\)，并且 \(\kappa_{pn}/\omega_{pn}\le1\)。缩小固定 \(h_*\)，使 \(\ell\kappa_{p1}\ge1\)，则

\[
 \|\mathsf S_h(I-\Pi_N)\|_{\mathcal X_h\to\mathcal X_h^*}
     \le3e^{-c_h\sqrt{N+1}}.                              \tag{19}
\]

把 (19) 与 (14) 组合即可得

\[
 \|\mathcal T_h-\mathcal T_{N,h}\|_{H^5\to L^2}
       \le C_h e^{-c_h\sqrt{N+1}},\quad
 \mathcal T_{N,h}=J_\Sigma\mathsf E_h(\mathsf D_h+\mathsf N_h)^{-1}
                        \mathsf S_h\Pi_N\mathsf I_h,
 \quad\operatorname{rank}_{\mathbb R}\mathcal T_{N,h}\le12N. \tag{20}
\]

例如可取
\(C_h=3\|J_\Sigma\mathsf E_h(\mathsf D_h+\mathsf N_h)^{-1}\|
             \|\mathsf I_h\|\)。这是实际有界算子的常数，不是新的可调小量。辐射共振使它随 \(h\) 增长并不影响 (20) 关于全 \(N\) 的结论。这里**没有**推出每个固定 \(h\)-代数阶都只有有限秩：那种断言还要控制这些常数随 \(h\) 的增长和形状导数，不能由现有绝对估计代付。

令 \(Q_{N,h}\) 为 (15) 的正交补投影。若要用 \(\|f\|_{H^5}\le r_h\) 解相位校正 \(\mathcal T_h f=g\)，则必须对所有 \(N\) 满足

\[
 \boxed{\quad
  \|Q_{N,h}g\|_2\le C_h r_h e^{-c_h\sqrt{N+1}},\qquad
  \|f\|_{H^5}\ge C_h^{-1}e^{c_h\sqrt{N+1}}\|Q_{N,h}g\|_2.
 \quad}                                                   \tag{21}
\]

也可对任意与 (15) 正交的实 \(\psi\) 测试
\(|\langle\psi,g\rangle|\le C_h r_h e^{-c_h\sqrt{N+1}}\|\psi\|_2\)。这些是仅由固定 receiver 和原 \(q_\Sigma\) 定义的实际余相位测试，不是把原根方程另命名。

入口能量给一个更精确但涉及完整复场的必要权重。令
\(b=(\mathsf D_h+\mathsf N_h)\xi^+\) 是某个实际可达校正的接收端全载荷，则

\[
 \sum_{p,n}\omega_{pn}
  \frac{\sinh^2(\ell\kappa_{pn})}{\kappa_{pn}^2}|b_{pn}|^2
   =\|\xi^-\|_{\mathcal X_h}^2
   \le \|\mathsf I_h\|^2\|f\|_{H^5}^2.                  \tag{22}
\]

它保留全部指数代价、全部 mode multiplicity 和实源约束。即使 (22) 有限，也只通过了传输能量必要条件；还没有证明所得入口属于 \(\mathsf I_h\) 的实像，或通过相位行与临界点的光滑除法。

## 6. 固定宏观解析宽度上的右逆障碍

这是本轮新增的 scaled range screen，不仅是光滑核的紧性复述。

在固定完整解析外壁 \(\Sigma\) 上，取实正交 Laplace–Beltrami 本征基 \(e_j\)，本征值 \(0=\lambda_0\le\lambda_1\le\cdots\)。定义精确的指数谱空间

\[
 \mathcal A_\rho^s(\Sigma;\mathbb R)
 =\left\{g:\sum_{j\ge0}e^{2\rho\sqrt{\lambda_j}}
                 (1+\lambda_j)^s |g_j|^2<\infty\right\},
 \qquad \rho>0,\quad s\ge0.                              \tag{23}
\]

本文只用这个明确谱范数，不把它与任意指定坐标 holomorphic tube 的 sup 范数无常数地等同。若换成复管范数，须另证明带几何常数的嵌入。完整解析墙上这是常用的指数谱解析尺度。

只需粗上界 \(\lambda_j\le C_\Sigma(j+1)\)。它有直接 min–max 证明：在一个固定坐标方块上放置 \(m^2\) 个不交小方块中的光滑 bump；各 Rayleigh 商至多 \(C m^2\)，任意线性组合因支集不交仍有同界。取 \(m=\lceil\sqrt{j+1}\rceil\) 并吸收度量常数。没有借用未读的精确 Weyl 常数。

自然包含 \(\mathcal J_\rho:\mathcal A_\rho^s\hookrightarrow L^2\) 的奇异值恰为

\[
 e^{-\rho\sqrt{\lambda_j}}(1+\lambda_j)^{-s/2}
 \ge c(j+1)^{-s/2}e^{-\rho\sqrt{C_\Sigma(j+1)}}.            \tag{24}
\]

设 \(Y\subset\mathcal A_\rho^s\) 是任意固定有限余维闭子空间，余维 \(m\)，例如扣除真实 flux 或有限相容性坐标之后的目标。若有有界实线性

\[
 R_h:Y\longrightarrow H^5(S^2;\mathbb R),\qquad
             \mathcal T_hR_h g=g,                         \tag{25}
\]

则用 \(\mathcal T_{N,h}R_h\) 逼近 \(\mathcal J_\rho|_Y\)，由 (20) 得 rank \(12N\) 逼近误差至多
\(C_h\|R_h\|e^{-c_h\sqrt{N+1}}\)。另一方面，任意 rank \(12N\) 逼近在前 \(12N+m+1\) 个谱向量与 \(Y\) 的交中必漏掉一个方向，因此 (24) 给其误差下界

\[
 c(12N+m+1)^{-s/2}
       e^{-\rho\sqrt{C_\Sigma(12N+m+1)}}.                 \tag{26}
\]

若 \(c_h>\rho\sqrt{12C_\Sigma}\)，令 \(N\to\infty\)，(26) 与上述上界矛盾。于是 (B) 成立时 **(25) 不存在**。允许任意有限个额外实参数只把 rank 或余维平移有限数，不能改变这个指数比较。甚至让 \(\|R_h\|\) 对 \(h\) 爆炸也不能解救每个固定 \(h\) 下的 \(N\to\infty\) 矛盾。

这个结论针对**完整指数谱目标空间**。即使另有最有利的 \(|q_\Sigma|\ge q_*>0\)，并扣除了有限 flux 坐标，它也成立，故不只是法向零点造成的平凡范围限制。它既不证明实际物理残差取遍该空间，也不排除无限余维的相关残差类。\(\rho\) 大于阈值只是避开此必要障碍，**不是**右逆存在定理。尤其尚未给任何物理 \(q_h,q_\Sigma\) 的 phase lower bound。

乘除 \(t_h\)、辐射 Gram 尺度或任何仅依赖固定 \(h\) 的标量，只改变 \(C_h\)，不改变这个全部高模障碍。C1 的三列归一化传输即使被完整接受，也不会自行支付它。

## 7. 有限正 h 的几何半径和非线性残差

固定正 \(h\) 后先选第 2 节的安全 \(r_h>0\)。因为所有形变都不动 receiver，实际有限差

\[
 \Delta U_f=U_{D_h(f)}[p_e]-U_{D_h(0)}[p_e]
\]

在整个固定 receiver 与 (9) 中是同一个齐次 outgoing 问题；入射恰好抵消。它仍**精确**满足 (13)，只将入口换成真实有限差迹。局部直问题的连续可微性给入口差能量 \(\le C_h\|f\|_{H^5}\)。因此 (20)–(21) 的固定相位测试也适用于这个实际非线性有限差，使用相应局部 Lipschitz 常数；不是把有限形变代换为线性源。

还有一个不依赖线性选取的消费者：在 (B) 下，这些有限差的固定 \(J_\Sigma\) 相位像不能包含 \(\mathcal A_\rho^s\) 中任何正半径球，即使先限制到有限余维子空间。对每个 \(N\)，在前 \(12N+m+1\) 个目标谱向量中选一个同时满足该有限相容性、并正交于 \(\mathcal Y_{N,h}\) 的非零向量；将其 \(\mathcal A_\rho^s\) 范数归一后，它的 L2 范数有 (26) 下界。乘任意固定正目标半径后，最终均超过安全控制球的 \(C_h r_h e^{-c_h\sqrt{N+1}}\) 上界。这只是**固定观察壁、固定相位投影、规定内壁族**的全邻域控制障碍；下面允许移动外壁后的二阶余项仍必须保留。

若再允许解析外图 \(\Sigma_g\)，以原 \(\Sigma\) 参数拉回，设 \(F_0=U_{D_h(0)}|_\Sigma\)。固定 collar 的实际 Helmholtz 内部估计和 Taylor 公式给

\[
 U_{D_h(f)}|_{\Sigma_g}
   =F_0+\Delta U_f|_\Sigma+q_\Sigma g+\mathcal R(f,g),
\]
\[
 \|\mathcal R(f,g)\|_2
    \le C_h\big(\|g\|_{C^2}^2+
                     \|f\|_{H^5}\|g\|_{C^2}\big).         \tag{27}
\]

这里 \(\Delta U_f\) 保留全部非线性内壁变化，故没有删掉它的二阶项。若真能在 \(\|f\|_{H^5},\|g\|_{C^2}\le r\le r_h\) 内修成完整零壁，则必要地

\[
 \|Q_{N,h}J_\Sigma F_0\|_2
      \le C_h r e^{-c_h\sqrt{N+1}}+C_h r^2
       \quad\text{对所有 }N.                             \tag{28}
\]

(28) 是一个可在实际残差上验证的更具体门槛，且保留正允许半径。它不提供充分性，不把 \(r^2\) 当零，也不靠增大 \(r\) 越过安全邻域。当前没有模型根，所以本卡没有对一个已存在的有限 \(h\) 残差验证这些不等式，更没有由它们构造根。

## 8. R019 的正面机制、当前不可直接转移的步骤

本次直接重读 R019 原 R、J、K、II、IV 指定完整段。其历史完整最小修订及后来审查信用保留；文内旧 AUTHOR/pending 标头不被误读为当前历史总状态。这里不做重证或撤销。

- R 的全实函数算子不是有限三列。它把真实内法向 \(c_a h_a\) 经实际传播 \(E\)，再作 \(J_b\) 实相位投影；全部高行归一化分母满足 \(|D_n|\asymp Q^{n+1}\)。完整 finite core 加全 tail 给实 Hilbert 同构。内壁宽度 \(\sigma\)，外残差宽度 \(T=\sigma+\log(1/Q)\)。不除以各自可能有复零点的法向；只用已证非零的实相位组合。
- 两个实 incidence 控制补低行，真实 shell flux 在其他行解决后处理剩余一个实标量。J 在每一个实际新几何上重新求逆，控制完整切向项和真实残差，证明 \(e_{n+1}\le C\delta_n^{-40}e_n^2\) 并保正终端宽度；不是一次 \(C^m\) Newton 形式计算。
- K 在同一连续实际 family 的完整两条边界环上保绕数，精确消掉两有限控制；II 扩充的是一个指定局部解析 Helmholtz 输入空间。IV 再用同一个实际远环面体系的紧反馈、有限投影全尾和联合度数，同时解 self-consistency 与 \(c=0\)，最终退回原单位平面。这些均是实质正面历史机制，不能因其最终材料分离而说成“没有物理源”。

当前 transfer (19) 的代价是 \(\ell\sqrt{\nu_n}/a_p\)，并且输出需要从六个局部二维横谱转成完整外壁函数。它既不等于 R019 的固定 \(\log(1/Q)\) 损失，也没有其带相位的 shifted-row 下界。n27 的六个 \(B\) 已被 (5) 消耗以保实际 Schur 目标；不能把它们同时当成 R019 原低行控制而不检查新的有限矩阵。

因此没有把旧 section 换名套用。本卡揭示的准确区别是一个**随通道细度增长的全函数传输损失**，加上尚未解决的真实实相位范围，而不是再质疑 R019 的全内函数、完整局部输入或联合度数。

## 9. 窄文献筛查与剩余箭头

按 prior-work 做了这一个具体障碍的窄查，未改主路线或 GM。原生 theorem search 的三个命中与目标不贴合，随后读了 Rüland–Salo，[*Quantitative Runge Approximation and Inverse Problems*, arXiv:1708.06307v1](https://arxiv.org/abs/1708.06307v1)，当前 arXiv 页面仅列 v1。本次读 §§1–2 及完整 §4；未借全文其余证明的信用。PDF/txt 保存于 `literature/papers/1708.06307v1.*`；窄读记录为 `literature/notes/1708.06307v1_C3_range_scope.md`。

该文 Theorems 2–3 以定量唯一延拓、对偶和奇异值截断给近似控制；在目标可向稍大域延拓时改善费用。其 bounded-domain 设置要求 Dirichlet 非共振，边界值可自由选取。它没有给本题 \(-q_h\) 乘实壁速度、六实 Schur 约束和 outgoing 全反馈下的精确相位右逆。可借其“先识别奇异值尾，再证明实际目标的尾相容”方法，不能由 Runge 稠密性跳到有界精确修补。

**精确未付箭头：** 对某个 C2 产生的真正非球完整根及 C1 所给同一有限 \(h\) 实际残差，独立证明它的相位余量在 (15)/(21) 的接收子空间外有足够快的尾，随后证明相应入口确实可由 \(\mathsf I_h\) 的实函数控制取得，并保 (5)、正几何半径、全壁临界点和正终端解析域。目前这三项均未支付。

本卡得到的是独立必要估计及一个具体 full-space 右逆障碍，**没有正的控制估计**。不建议仅把“残差属于 \(\operatorname{Ran}\mathcal T_h\)”改写成新 worker 任务。下一次值得启动证明的输入必须来自实际物理残差的额外全尾结构，或新的可核验实相位下界；当前还没有这样的完整命题。C1 的归一化传输和 C2 的非球整零壁入口继续各自独立，未重复它们的工作。

## 10. 个人阅读与边界账本

| 来源 | 本次实际读取范围／使用 |
|---|---|
| 当前任务、PROBLEM | 全文；任务允许同一 C3 的 bounded ADVICE_ONLY，禁止新 actor、gate、计算和根状态修改。|
| OPERATOR/GUIDANCE/ROUTES/checkpoint | OPERATOR 当前授权和语言段；GUIDANCE 当前方向与近期分工段；ROUTES 顶部当前表；最新 2249 checkpoint 的首部和尾部控制／缺桥段。长历史输出截断处不记全文。|
| C2 `C_TUNED_PORT_WHOLE_ZERO_WALL_SCREEN.md` | 全 300 行，末段另补读；保紧模型、完整相位余核与剩余非球入口。未读或干预 C2 当前新 seed 工作。|
| n27 `C_TUNED_UNEQUAL_PORT_ORIGINAL_FIELD/` | S 全 201 行、RESULT 全 67 行；P 的 53–85、144–317、446–502 行，本次承重为实际补逆、全 Schur/负载、完整 transfer 定义和 identity cutoff。P §10A 仅经 S/RESULT 知作者新增结论，未审其完整证明。|
| R019 | 原 1239–1469（R/J 全证明及陈述主要段，分段补齐）、1474–1593（K 完整）、1594–1659（II 完整）、1908–2027（IV 完整）；未执行任一原程序，未重读原 C 数值证书或 III 全文。|
| C050 `native_phase_040__P2.md` | 本次 70–155 行完整：实际辐射/负载、两相 affine 调谐、全场/源和 closed-target 区别。初次整文件输出截断，不记新全文信用。|
| 旧 C3 NONAFFINE 卡 | 1–82 行，确认闭谱分支与实际 outgoing 调谐不同；不是当前函数估计前件。|
| 旧正宽连接卡 | 本次定向标题、C100–102 范围／来源账本，沿用其原范围信用；未冒称本次重新通读 C100–102 原件。|
| native graph | `fact_search` 先带 project 参数报错，随后默认项目调用成功；`fact_get(ccec61f8b1a236b2, with_proof=false)` 实际读 statement 前 8200 字符（第 1–4 项及相邻范围）。没有读其新 proof，也没有把本次推导记 accepted。|
| 窄检索 | 一次 GM 查询未找到贴合 Runge 条目，不据此称文献不存在；theorem search 三个无直接用途命中；公共 primary arXiv 检索、v1 页面、PDF §§1–2/4 实读。|

实际绑定 SHA-256（读取时）：

```
R019.md                     cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff
C2 whole-zero-wall card     c0980bc17db9831ca170e3adf2eece1b4ee68056200d18a57c527d4c82e8e07e
n27 S.md                    8ce5d5f7e3bbc74a957516b28ed564a81dc92e67d580dea4a5e48f194704cd44
n27 P.md                    1546312b81e22938627cde4ab8e52e7def2407392a431f4cec9f090e6eb91449
n27 RESULT.md               531108acaebc421b5f610ea92d98cdeacbd19d73c8596af98e5180b74b5459b2
C050 P2 local bound copy    4c4d304375834803e432d9c0e8a40a09fa17a2242dc1246c6492c5be016944b3
1708.06307v1.pdf            86168bda9309d38a88813083a08fdcb64ef5a9bc6c696e8a4a885b6d690470f4
```

写成后已再次回读上面 R019、C2、n27 S/P/RESULT 的 SHA-256，均与读取时相同；本文没有借活跃稿后续版本的阅读信用。

本次新交付为本卡及窄读的公共论文 PDF/txt、来源笔记；未新增 actor、worker assignment、审核、数学计算或私有记忆读写。未改 GM、事实图、ROUTES、Goal、模型或账号，未访问其它项目/C158，未外发或发布。有界 C3 调查自然完成。
