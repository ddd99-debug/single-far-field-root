# C2：实际六端口再调谐族的非线性预算

2026-10-21 UTC／2026-10-22 香港；sub56；execution_backend: PHAROS。
任务：[helper_c_actual_nonlinear_shape_budget.md](../../tasks/launch-20261021/helper_c_actual_nonlinear_shape_budget.md)。
**ADVICE_ONLY。以下新推导没有提交 verifier，不是 fact。** C090 是精确原审范围内的历史正面定理；n27 仍是全文独立读后未见承重缺口的 AUTHOR_UNVERIFIED 输入。本文不认证 n28 未完成的任何估计。

**具体结论：完整共振逆确实有 \(t_h^{-2}\) 代价，但这不迫使实际再调谐后的外响应 Hessian 有同样代价。** 对固定六口 profile，可给出两个明确的预算：

- 既有六个实失谐参数 \(A\) 的实际同根响应有一致二阶界；真实几何增量是 \(O(t_h^2)\)。这仅是有限维控制预算。
- 更有用的无限维子类是：**实光滑外壁函数的支撑，与六个外口保持固定正距离，整口和接头不动**。利用 n27 已付的完整列与完整补逆，C090 的临界估计可以局部化；全部再调谐项计入后，得到一个与 \(h\) 无关的 \(C^{6,1/2}\) 安全半径和 \(H^{1/2}\)-平方响应余项。下文给出实际族、局部完整 DtN、实调谐的一／二阶成本及常数来源。此结论不含该受限控制空间的相位满射。

触及／移动口部的完整函数族尚未获得这个一致预算。明确欠账是 §7 的**归一化口部 conormal 乘子与完整补 DtN 的二次配对**，而不是一句“Newton 常数很大”。共同泄漏因子的某些放大还会精确消去，不能由指数本身宣判不可能。当前没有整第二零壁残差、其可解性或原题反例。

## 1. 精确来源与本人阅读

C090 原件固定于本项目镜像
`materials/rethlas-history-20261021/repository.git` 的
`5afeef3da02a27edf671e3b35f90083fd504ec03`；原目录是
`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_090/phase084/`。

| 对象 | 本轮本人阅读／绑定 |
|---|---|
| [C089–C092机制卡](U_X_C089_C092_SOURCE_MECHANISMS.md)及[reader附录](U_X_C089_C092_READER_APPENDIX.md) | 全文读取。sub58 明确未读 C090 P；本轮没有继承其 P 阅读信用。 |
| C090 `SUBMITTED_PROOF_REQ1.md` | **完整221行／27317字节**：1–200、201–221连续读齐；新取得副本见[原P](../../subagents/sub56/review_binding/c090_nonlinear/C090_SUBMITTED_PROOF_REQ1.md)。SHA256 `558c36a711140730d7dfc07f5ffd36b13c487f0497ab969e9abcd9727418d4db`。 |
| C090最终S、实际return、binding、ERRATA | 全21／10／22／12行已读；S `61e903e4884af125597a85ac680e3df560e716b2a5f7891143625d236032447b`；实际return `1f076ffaf683051c8fb4961b74c1c37193949d01f99526d2d3f835c537d11c2b`。 |
| C090两份最终原审 | ANALYSIS `RESULT.md`全91行；PHYSICS `REVIEW_FINAL_REQ1.md`全110行及`RESULT.md`全17行，均亲读。原审绑定同一P/S；不是本轮新审查或原论文阅读。 |
| C090实际req1 | 新取得完整JSON，仅行政绑定；SHA256 `fa23d4c8391c5f0e27354c393d9ca242912d43adb08f7d577ed7735bba889924`。其`.proof`原样解码与原P逐字`cmp`通过。实际service于2026-09-30 10:09:05 UTC返回`correct`，errors／gaps均空；无proof echo，不伪称服务返回包含原P。 |
| n27精确源稿 | [已完成全文审读卡](C_TUNED_ACTUAL_SOURCE_WHOLE_INDEPENDENT_REVIEW.md)继续有效，本次没有重做AP。重新读S全201行及P1–395、819–927，核完整补逆、精确实调谐、原load／Gram和外响应。S `8ce5d5f7e3bbc74a957516b28ed564a81dc92e67d580dea4a5e48f194704cd44`；P `1546312b81e22938627cde4ab8e52e7def2407392a431f4cec9f090e6eb91449`，本轮复算未变。 |
| C1接口 | 当前`workers/stage11n/TASK.md`全文读；只取任务边界，没有把未来暴露壁 family theorem 当前提。C3的transplantation问题未重做。 |
| R019 | 复用先前全文／原审身份；本轮定向回读J的实际收敛1430–1447、ModuleII1627–1653、ModuleIV2012–2028及最终模块结论；不是再次全文／重新认证。宽度、完整实逆、真实照射及联合degree均保留正面范围。 |

原审文件在`subagents/sub58/review_binding/c089_c092/`；精确路径／hash见该目录`SOURCE_MANIFEST.tsv`。C090最后三处修改是coercive/physical form、Hausdorff不同性及Weingarten记号，均在dispatch前；不制造一个数学拒绝。本轮未读其引用论文、未重做C089D/C091证书。定向native查重在省略错误的显式project参数后成功，只返回邻近generic-X结果；该结果不作为本文前提，搜索未命中也不证明不存在相关结果。

## 2. C090的常数究竟包含什么

设 \(g\) 是**同一固定全壁图**的当前基点，\(\eta=h\circ X_g^{-1}\)，原图速度分解为

\[
V=a\eta\nu+b\eta,\qquad
c=Ha^2+2b\cdot\nabla_\Gamma a-\mathrm{II}(b,b).
\]

C090 P§§5–6的完整公式是

\[
D^2S(g)[h,h](\theta)
=2\langle\Lambda_g(qa\eta),K_\theta a\eta\rangle_{\rm bil}
 +\int_\Gamma W_\theta\eta^2,
\quad
W_\theta=K_\theta q c-\operatorname{div}_\Gamma(K_\theta qa b).
\tag{2.1}
\]

\(q\) 是原单位平面实际场的conormal；\(K_\theta\) 是完整互易测试场的conormal；\(\Lambda_g\) 是**整个实际自身外域**的Dirichlet-to-Neumann算子。拉回时面积密度在divergence之内。一般非仿射路径另有 \(-q A_{\rm mat}\cdot\nu\) 的第二迹，故再调谐加速度不能省。

该证明实际给出的上界为

\[
C_{090}=\sqrt{4\pi}\,P_{1/2}^2
\sup_{g,\theta}\{2L_\Lambda C_{\rm mult}^2
\|qa\|_{C^1}\|K_\theta a\|_{C^1}+\|W_\theta\|_\infty\}.
\tag{2.2}
\]

这里分别是全壁 \(H^{1/2}\) 拉回常数、完整 \(H^{1/2}\to H^{-1/2}\) DtN范数、固定图的 \(C^1\)-乘子常数，以及实际两组源／曲率／输运界。其安全半径还取决于管状半径、全局非邻近片间距、有限图导数、lift常数，以及

\[
\|\mathcal A_0^{-1}\|\,
\|\mathcal A_g-\mathcal A_0\|<1/2.
\tag{2.3}
\]

因此C090没有承诺薄口极限的全壁图常数一致。原族圆角尺度是 \(h^2/100\)，全壁reach／高图导数退化；“每个正 \(h\) 都光滑”没有代付它们。

更准确地，n27全空间分解给任意dual load的完整逆

\[
u=u_W+wZ^{-1}\ell_{\rm load}(w),\qquad
\|\mathcal A_h^{-1}\|\lesssim R_W+\|w\|^2\|Z^{-1}\|.
\tag{2.4}
\]

选择仅作用于三个矩的load还给反向同阶界。固定有界 \(A\) 时

\[
\|Z^{-1}\|\asymp t_h^{-2},\qquad t_h=h^3e^{-\mu/h}.
\tag{2.5}
\]

这是保留完整共振后的真实全逆损失，不可把 \(R_W=O(1)\) 冒充全逆。原平面和互易平面的加载却都是 \(O(t_h)\)，所以全域场为 \(O(t_h^{-1})\)，外侧列为 \(O(t_h)\)。若只将这些全域估计机械代入(2.2)，会得到含几何因子的至多 \(t_h^{-4}\) 型粗上界；这既不是Hessian的下界，也不是实际修补半径必须如此小的证明。C090的全壁Neumann半径同样只是充分半径。

按已读机制卡保留两项历史限制：C089D排除幅度平方及 \(H^s\)（\(s<1/2\)）的普适余项控制；本文不作该降阶。C091的实际安全近对角族仍可有残差／梯度效率退化；本文的一致前向二阶界不推出相反效率或实控制右逆，也不与其结论冲突。

## 3. 精确归一化：完整二阶式中的消去

固定 \(h,\beta,e\)，不改变原plane。用普通远场记三列 \(F=(f_j)\)，用 \(W\) 记它们在固定完整外collar \(K\) 的限制。令

\[
\widehat F=F/t_h,\quad \widehat W=W/t_h,
\quad G=\widehat F^*\widehat F,\quad
b=4\pi\widehat F(-e)^T,\quad
M=A-ikG,\quad x=M^{-1}b.
\tag{3.1}
\]

在**同一实际几何**上精确解 \(\Re Z=t_h^2A\)，则

\[
U|_K=v|_K+\widehat W x.\tag{3.2}
\]

FF4是相应普通远场乘 \(4\pi\)。以下所有估计可同时保留 \(C^m(S^2)\) 和 \(H^m(K)\)，不能仅凭远场 \(L^2\) 反推近场。

任意两个实参数方向1、2的**全导数**满足

\[
\begin{aligned}
G_i&=\widehat F_i^*\widehat F+\widehat F^*\widehat F_i,\\
G_{12}&=\widehat F_{12}^*\widehat F+\widehat F_1^*\widehat F_2
+\widehat F_2^*\widehat F_1+\widehat F^*\widehat F_{12},\\
b_i&=4\pi\widehat F_i(-e)^T,\quad b_{12}=4\pi\widehat F_{12}(-e)^T,\\
M_i&=A_i-ikG_i,\quad M_{12}=A_{12}-ikG_{12},\\
x_i&=M^{-1}(b_i-M_ix),\\
x_{12}&=M^{-1}(b_{12}-M_{12}x-M_1x_2-M_2x_1),\\
U_{12}|_K&=v_{12}|_K+\widehat W_{12}x
+\widehat W_1x_2+\widehat W_2x_1+\widehat W x_{12}.
\end{aligned}\tag{3.3}
\]

显式 \(t_h^{-2}\) 已全消；没有把 \(b,G,W,v\) 冻住。点值load要求 \(C^0\) 远场控制，只有 \(L^2\) Gram控制不够。若 \(G\ge gI\)，则

\[
\nu:=\|M^{-1}\|\le (kg)^{-1}.
\tag{3.4}
\]

例如写 \(p_i=\|\widehat W_i\|\)、\(l_i=\|b_i\|\)、\(m_i=\|M_i\|\)，有

\[
X_0=\nu l_0,\quad X_i=\nu(l_i+m_iX_0),\quad
X_{12}=\nu(l_{12}+m_{12}X_0+m_1X_2+m_2X_1),
\]
\[
\|U_{12}\|\le\|v_{12}\|+p_{12}X_0+p_1X_2+p_2X_1+p_0X_{12}.
\tag{3.5}
\]

它的用途是把**具体归一化列导数**代入，而非把未知常数换名。下两节实际支付两个子类。

### 3a. 已有实失谐参数的独立预算

n27 P§10A.5的复 \(B\)-球半径 \(ch^2\)、完整列上界 \(Ct_h\) 还直接给二阶Cauchy界

\[
\|D_B\widehat W\|+\|D_B\widehat F\|\le C/h^2,
\quad
\|D_B^2\widehat W\|+\|D_B^2\widehat F\|\le C/h^4.
\tag{3.6}
\]

此处是已付复球的再次Cauchy应用，没有重证AP。设 \(J=D_B\Re Z\)，原文的

\[
L(H)=-\frac{2k^2}{5}(2H+\operatorname{tr}H I),\qquad
L^{-1}(Y)=-\frac{5}{4k^2}Y+\frac{\operatorname{tr}Y}{4k^2}I
\]

使Frobenius范数下 \(\|J^{-1}\|\le J_*:=5/(2k^2)\) 对充分小 \(h\) 成立。精确同根路径满足

\[
B_A[H]=t_h^2J^{-1}H,\qquad
B_{AA}[H_1,H_2]=-J^{-1}D_B^2\Re Z[B_AH_1,B_AH_2].
\tag{3.7}
\]

所以 \(B_A=O(t_h^2)\)、\(B_{AA}=O(t_h^4)\)。设 \(\epsilon_h=t_h^2/h^2\)，则归一化列的一、二阶A导数分别 \(O(\epsilon_h),O(\epsilon_h^2)\)，完整背景导数分别 \(O(t_h^2),O(t_h^4)\)。代入(3.3)得有界A集合上一致Hessian；极限为

\[
H M^{-1}\bigl[H_1M^{-1}H_2+H_2M^{-1}H_1\bigr]M^{-1}B_{\rm load},
\tag{3.8}
\]

式首 \(H\) 是n27的完整外列算子；\(H_1,H_2\) 是两个实对称参数方向，含义不同。其范数至多 \(2\|H\|\nu^3\|B_{\rm load}\|\|H_1\|\|H_2\|\)。这给真实有限维二阶成本，不能用它声称已有全函数相位控制。

## 4. 一个确切的无限维实际子族：口部固定、控制远离口部

在 \(S_L\) 上固定开集 \(P_0\Subset P_1\)，其闭包与六点 \(y_{j,\sigma}\) 的距离至少 \(s_0>0\)。选实 \(f\in C^\infty(S_L)\)，\(\operatorname{supp}f\subset P_0\)。固定径向cutoff支撑于 \(L-a<r<L+a\)，其中 \(a<1/(4k)\)，并与内部 \(T_B\) 支撑及观测collar \(K\) 保持正距。用

\[
\Psi_f(r\omega)=r\omega+\chi_{\rm out}(r)f(L\omega)\omega
\tag{4.1}
\]

推动**整个材料和所有流体**，再与真实内侧 \(T_B\) 合成。足够小的固定 \(C^1\) 球使它成为全局微分同胚。所有外口、十二接头及细管附近恒等；外材料墙的 \(P_0\) 部分是真的墙，没有把缺失口盘当材料。对于充分小 \(h\)，\(P_1\) 全部远离孔，局部几何是固定球面的小 \(C^{6,1/2}\) 扰动。图常数、局部reach及cutoff常数都独立于 \(h\)。CB拓扑、全部正通道、连通自身外域由完整ambient map保存。

固定参考空间／三个腔矩保持不变，因为 \(\Psi_f\) 在腔体恒等。设 \(R_W\) 是 n27 的完整补逆界；系数扰动常数为 \(C_{\rm form}\)。只要

\[
R_W C_{\rm form}\|f\|_{C^1}<1/4,
\tag{4.2}
\]

完整补逆仍至多 \(2R_W\)，没有使用整个共振逆。

**为何这里的列及局部法向迹是 \(O(t_h)\)，不是 \(O(h^{3/2})\)。** n27给整个 \(S_L\) 的实际口迹 \(L^1\) 范数 \(Ct_h\)。固定球的完整Poisson核及其墙上normal kernel在 \(P_1\) 与六个口帽的乘积上光滑，所有有限阶导数有界；这是同一完整固定球外逆的离对角边界正则性。故原列在固定 \(P_1\) collar的 \(H^1\) 及 \(C^2\) 范数为 \(Ct_h\)。所有六口、全部模态都仍在该积分中。

把 \(f\) 拉回，列差的完整补方程为

\[
w(f,B)-w(0,B)
=-\mathcal A_{W}(f,B)^{-1}
 [(\mathcal A(f,B)-\mathcal A(0,B))w(0,B)]|_W.
\tag{4.3}
\]

右端只在上述固定外patch支撑，所以其dual norm是 \(Ct_h\|f\|_{C^1}\)。于是全域差为同阶，局部零壁正则性进一步给

\[
\|\partial_\nu w_j\|_{C^1(P_1(f))}\le t_h Q_W,
\quad
\|\partial_\nu v_{e}\|_{C^1(P_1(f))}
+\sup_\theta\|\partial_\nu v_{-\theta}\|_{C^1(P_1(f))}\le Q_V.
\tag{4.4}
\]

\(Q_W,Q_V\) 依赖 \(s_0,a,k,\beta\)、固定patch的 \(C^{6,1/2}\) 上界、完整补逆和已付归一化列界，**不依赖 \(h\)**。这些论证也适用于n27同一个辅助复B球，因为外侧map与B支撑分离；只用于列的Cauchy估计，不称复几何物理。

归一化列在完整远场／固定collar的变化为 \(O(\|f\|_{C^1})\)。把该半径取小，原 \(G_0>0\) 的最小本征值保留，例如统一 \(G\ge gI\)，\(g=\lambda_{\min}(G_0)/8\)。完整原plane与测试plane因而在 \(P_1(f)\) 上满足

\[
Q_{\rm act}\le Q_V+Q_W\nu l_0,
\qquad l_0=4\pi\sup_e\|\widehat F(-e)\|,
\tag{4.5}
\]

相应有限角导数同样受控。它们全域可以 \(t_h^{-1}\) 增长；这里只断言实际控制patch的界。

### 4a. 被局部化的仍是完整物理DtN

令 \(\Lambda_W^P\) 表示：给 \(P_1\) 上边界datum，取三个腔矩为零、在完整补空间解弱方程，并读取 \(P_1\) 的conormal。它的腔体体源由方程决定，**不是完整齐次外域DtN**。固定patch lift和完整补逆给

\[
\|\Lambda_W^P\|_{H^{1/2}\to H^{-1/2}}\le L_W,
\tag{4.6}
\]

其中 \(L_W\) 仅依赖固定patch的lift／trace常数、系数界与 \(R_W\)。局部弱Green定义不需要薄唇全壁椭圆常数。矩为零的体源与在该patch支撑的测试lift配对为零。

把三个矩加回，**完整实际**局部DtN的共振项是两个局部列conormal乘 \(Z^{-1}\)，符号不影响下列范数界：

\[
\|\chi\Lambda\chi\|\le L_W+C_{\rm pair}Q_W^2t_h^2\|Z^{-1}\|
\le L_W+C_{\rm pair}Q_W^2\nu=:L_P.
\tag{4.7}
\]

这里 \(\chi=1\) 于控制支撑，\(C_{\rm pair}\) 仅是固定patch的配对／cutoff常数。共振系数来自完整Green恒等式：边界datum对第j矩的load是其与 \(\partial_\nu w_j\) 的整边界配对，不能换成自由模态振幅。因两端都是 \(O(t_h)\)，\(t_h^{-2}\) 在(4.7)中抵消；全壁DtN范数并没有被宣称有界。

将(4.4)–(4.7)代入C090的(2.1)，所有方向都在 \(P_0\) 支撑，所以无人工边界项；面积密度和非零基点切向输运照旧保留。得到对固定B的完整FF4响应

\[
\|S_{ff}[u,u]\|_{L^2(S^2)}\le C_{ff}\|u\|_{H^{1/2}(S_L)}^2,
\tag{4.8}
\]

其中(2.2)中 \(L_\Lambda\) 换为 \(L_P\)，\(q,K\) 换为(4.5)的实际局部界，其余是固定patch图常数。**这保留临界范数，未降回仅 \(C^m\) 的普通余项。** 所有基点 \(f\) 仍须在固定安全 \(C^{6,1/2}\) 球中；小 \(H^{1/2}\) 本身不定义合法图。

同样可得到固定整外collar \(Y=H^m(K)\) 的版本。此时用完整出射Green观察核的 \(C^1(P_1;Y)\) 范数替代 \(K_\theta\)。其补部分由固定分离的观察源、patch lift与 \(R_W\) 控制；共振部分两端分别是 \(t_hQ_W\) 和完整collar列 \(t_h\widehat W\)，仍由 \(Q_W\nu\|\widehat W\|_Y\) 控制。用与 \(K\) 分离的cutoff先移去观察Green函数的局部奇性，剩余forcing是固定光滑源；局部椭圆估计给任意固定m的界。这是直接近场核估计，**没有使用不连续的远场逆**。固定外墙的trace再用通常 \(H^m(K)\to H^{m-1/2}(\Sigma)\) 界。

## 5. 再调谐的一阶、二阶和加速度：没有略去的源

记 \(R(f,B)=\Re Z(f,B)\)，基点 \(B_0=B_h(t_h^2A)\)。外patch与腔矩支撑分离，完整Schur的一阶Hadamard式为

\[
D_fZ[u]_{ij}=+\int_{P_1(f)}a\eta_u\,q_iq_j\,dS,
\quad q_i=\partial_\nu w_i.
\tag{5.1}
\]

这里法向从材料指向流体，所以Schur式的符号是正；原n27内球上的相同公式取 \(V\cdot\nu_{\rm mat}=-R\omega^TH\omega\)，恰给其负的 \(L(H)\)。这是含实际体源的lift的形状公式；源在未移动的腔内，矩规范使两个lift导数项消去，绝非把lift改称齐次物理解。由(4.4)，

\[
\|R_f[u]\|\le t_h^2 Z_1\|u\|_{H^{1/2}},\qquad Z_1\le C_{P}Q_W^2.
\tag{5.2}
\]

为明确二阶的新负担，在当前normal仿射方向，完整式是

\[
D_f^2Z[u,u]_{ij}
=-\langle uq_j,\Lambda_W^P(uq_i)\rangle_{\rm bil}
-\langle uq_i,\Lambda_W^P(uq_j)\rangle_{\rm bil}
-\int H u^2q_iq_j.
\tag{5.3}
\]

理由是 \(w_i'\) 的三个矩为零，边界值 \(-uq_i\)，实际体源为 \(\sum_j Z'_{ij}\rho_j\)；因此其normal trace用 \(\Lambda_W^P\)，不能删源后用另一算子。由 \(\dot q_i=-\Lambda_W^P(uq_i)-Hu q_i\) 和完整面积导数直接微分(5.1)得到(5.3)。一般固定图基点加入C090相同的a、b、c／面积输运，仍不出现更高方向范数。于是

\[
\|R_{ff}[u,u]\|\le t_h^2 Z_2\|u\|_{H^{1/2}}^2,
\quad
Z_2\le C_PQ_W^2(1+L_WC_{\rm mult}^2).
\tag{5.4}
\]

(4.3)及同一复B球还给

\[
\|R_{fB}[u,H]\|\le C t_h^2h^{-2}\|u\|_{H^{1/2}}\|H\|,
\qquad \|R_{BB}\|\le C_B.
\tag{5.5}
\]

这里 \(C_B\) 由n27完整补逆／系数二阶界及 \(O(t_h^2h^{-4})\) 外patch扰动控制，故一致有限。\(J=R_B\) 的原可逆界也保持。由(5.2)、\(J^{-1}\) 与真实实implicit equation，可在同一固定f球内解

\[
R(f,B(f))=t_h^2A,\qquad B(f)-B_0=O(t_h^2\|f\|_{C^1}).
\tag{5.6}
\]

此处可直接用原六维收缩：以 \(B_0\) 为中心，右端大小 \(Ct_h^2\|f\|\)，Jacobian仍接近 \(L\)，不需要先假定n28的family。全新B仍为 \(O(h^3)\)，落在原复球的实内半球。

精确微分给

\[
\begin{aligned}
B_f[u]&=-J^{-1}R_f[u],\\
B_{ff}[u,u]&=-J^{-1}\{R_{ff}[u,u]
+2R_{fB}[u,B_fu]+R_{BB}[B_fu,B_fu]\}.
\end{aligned}\tag{5.7}
\]

所以 **\(B_f=O(t_h^2\|u\|_{H^{1/2}})\)，\(B_{ff}=O(t_h^2\|u\|_{H^{1/2}}^2)\)**。第二项通常不是 \(O(t_h^4)\)：外函数的 \(R_{ff}\) 本身是 \(O(t_h^2)\)，必须保留。

以 \(z=(B-B_0)/t_h^2\) 为六个真实缩放坐标，置

\[
Z_{fz}=O(\epsilon_h),\quad Z_{zz}=O(t_h^2),\quad
R_1=J_*Z_1,
\quad R_2=J_*\{Z_2+2Z_{fz}R_1+Z_{zz}R_1^2\}.
\tag{5.8}
\]

此处 \(Z_{fz},Z_{zz}\) 是 **\(R/t_h^2\)** 的相应导数范数，不是原复Schur矩阵，且 \(\epsilon_h=t_h^2/h^2\to0\)。则 \(\|z_f\|\le R_1\)、\(\|z_{ff}\|\le R_2\)；两常数独立于h。

完整响应的 \(S_{zz}\) 由(3.3)、\(D_z\widehat F,D_z\widehat W=O(\epsilon_h)\)、背景 \(D_zv=O(t_h^2)\) 及 \(D_z(R/t_h^2)=J\) 得一致界 \(C_{zz}\)，不是把M冻结。混合项可从真实第一形状公式

\[
S_f[u](\theta)=-\int a\eta_u\,qK_\theta
\]

微分z取得：局部实际 \(q_z,K_{\theta,z}\) 由同一全分解和(3.6)一致有界，故 \(\|S_{fz}[u,z]\|\le C_{fz}\|u\|_{H^{1/2}}|z|\)。同时 \(\|S_z\|\le C_z\)。这些界也适用于上述直接近场观察核。

于是精确再调谐响应 \(\widetilde S(f)=S(f,B(f))\) 有

\[
\boxed{\ \|D^2\widetilde S(f)[u,u]\|_Y
\le C_*\|u\|_{H^{1/2}}^2,\quad
C_*=C_{ff}+2C_{fz}R_1+C_{zz}R_1^2+C_zR_2.\ }
\tag{5.9}
\]

最后 \(C_zR_2\) 就是再调谐加速度项。全部列／load／Gram／背景、完整共振inverse、真实口及体源都在上述常数中。它们依赖固定patch距离、k、beta、A界、观察距离、\(g,J_*,R_W,Q_W,Q_V\) 和固定安全图常数，而不依赖h或方向的高频。

## 6. 真正剩下的半径／残差预算

可先选一个 \(r_*>0\)，独立于充分小h，使它同时满足：ambient map的C1小ness；(4.2)；归一化Gram的正余量；固定patch的 \(C^{6,1/2}\) 安全界；与拟选外墙的正距离。再调谐增量 \(Ct_h^2r_*\ll h^2\) 落入**已有分析复球**，而物理T_B自身的全局diffeomorphism半径本来更大。这里没有要求原全壁在h退化时具有统一reach。

任意同一支撑子类中的安全线段给实际Taylor余项

\[
\|\widetilde S(f+u)-\widetilde S(f)-D\widetilde S(f)u\|_Y
\le\tfrac12 C_*\|u\|_{H^{1/2}}^2.
\tag{6.1}
\]

若将来C1取得某个**真实可解残差**的实修正，且其两个成本分别为

\[
\|u\|_{H^{1/2}}\le K_{1/2}\|r\|_Y,\qquad
\|u\|_{C^{6,1/2}}\le K_6\|r\|_Y,
\]

那么本卡支付的具体门槛是

\[
K_6\|r\|_Y<r_*,\qquad
C_*K_{1/2}^2\|r\|_Y<1.
\tag{6.2}
\]

第一项是实际几何预算，第二项是完整非线性残差减半的充分预算。这里 **\(C_*,r_*\)** 已在上述子族中支付，未付的是可解性及 \(K_{1/2},K_6,r\)；没有拿(6.2)代替证明。若同时移动外候选墙，固定collar的空间一／二阶导数给普通评估项 \(2\nabla U'\cdot V_++D^2U[V_+,V_+]+\nabla U\cdot A_+\)，须和外图安全成本一起计入，不自动得到该控制的相位逆。

受限子类本身是无限维，但全局实解析函数若在六个开帽恒零则恒零。因此这不是一个可以原样塞入R019解析逆的非平凡解析子类。C1若选择全局解析、只在中心有限阶消失的控制，必须另外支付下一节口部常数，不能引用(5.9)跨越支撑距离 \(s_0>0\) 的前提。

## 7. 移动／接近嘴部的首个确切欠账与缩放例外

若支撑触及嘴部，(4.4)和(4.6)中的固定patch条件消失。需要控制的不是抽象 \(C_h\)，而是

\[
\mathfrak M_h: u\longmapsto (a q_{w_i}/t_h)u
\quad(H^{1/2}\to H^{1/2}),
\tag{7.1}
\]
\[
\mathfrak Q_h(u)
=t_h^{-2}\left[
-\langle auq_i,\Lambda_W(auq_j)\rangle
-\langle auq_j,\Lambda_W(auq_i)\rangle
+\text{完整曲率／面积／切向输运项}\right].
\tag{7.2}
\]

(7.2)直接进入 \(B_{ff}/t_h^2\)。另外还需完整归一化列的二阶导数及实际背景导数进入(3.3)，尤其 \(\widehat F_1^*\widehat F_2+\widehat F_2^*\widehat F_1\) 和 \(4\pi\widehat F_{12}(-e)\)。仅估 \(M\) 或仅知道AP的 \(C^0\) 收敛不能支付这些项。移动嘴部时参考moment/source的输运、全部mouth和joint的ambient map也必须固定后微分。

把scalar guide因子写成 \(a^3e^{-\mu\ell/a}\)，其**自身的代数导数**含

\[
D\log=3Da/a+\mu\ell\,Da/a^2-\mu D\ell/a.
\tag{7.3}
\]

这是指出可能的 \(h^{-1},h^{-2}\) 成本，**不是**对完整moving-mouth族的新AP定理。原beta参数的 \(Da=haD\beta=O(h^2)\) 正好与此尺度相容；原嘴长的 \(O(1)\) 变化则不在固定 \(t_h\) 比较内。 coherent ambient map仍可能有固定C1几何半径：不能因为原reach是 \(O(h^2)\) 就断言每一种共同mouth运动都必须 \(O(h^2)\)。分析相对尺度与物理嵌入半径是两个不同预算。

还有一个必须保留的**精确消去**。若某个变化恰使完整列

\[
W\mapsto WC,\quad F\mapsto FC,\quad b\mapsto C^Tb,
\quad G\mapsto C^TGC
\]

其中 \(C\) 为实可逆矩阵，并且 \(A\mapsto C^TAC\)，则 \(WM^{-1}b\) 完全不变。特别 \(A=0\) 时，任意共同实列缩放（包括共同正泄漏因子）自动抵消，一阶、二阶均如此；这只是基变换恒等式。固定非零A而不作相应实调谐则一般不抵消。实际移动嘴部还会改变列空间、Poisson核位置、相对正负口权和背景，未被证明等于这种基变换。故应估计其**非基变换部分的完整二阶列变化**，不能以(7.3)的最大指数直接宣判没有修补余量。

当前没有证明(7.1)–(7.2)在C1计划的完整函数类上一致，也没有证明它们必定爆炸。固定patch预算明确展示：全共振逆大并不单独破坏所有实际外壁修补半径；它同时给C1一个可与其真实相位range比较的具体子类。

## 8. R019比较与自然交付边界

R019已经有**实际全函数实逆、正终端解析宽度、真实单位plane照射及联合紧尾／degree闭合**。其成功不能被泛称“Newton损失”否定。本轮只比较具体预算：R019在自己已证的解析空间中有 \(\delta_n^{-40}e_n^2\) 及 \(\delta_n^{-15}e_n\) 成本，二次残差克服可求和宽度损失并留正终端宽度；其ModuleII还提供完整一般局部输入section，ModuleIII/IV真实处理共同远材料及全部反馈。

本六口CB的固定patch子类现在有另一项较简单的**临界实范数前向预算**，但没有R019那样的完整实phase inverse、解析width接口、近根输入或degree边界余量。两个结果不能互相代付。原共同远材料反例的材料／边界不连通范围仍照原审保留；没有据本文宣布普适源不可能。

可供n28直接使用的是(3.3)、(5.7)及(5.9)，并明确选择：(i)在固定patch光滑子类中研究实际phase range，或(ii)继续其更大的口部函数类，但补齐(7.1)–(7.2)及归一化完整二阶列／背景界。本卡不替C1选择、不派新工人、不改它的任务。

本有界任务自然完成。没有数学计算、AP重证、root scan、fact_submit／gate、worker／helper创建、私有记忆读取、GM／事实图／根策略／Goal／模型／账户修改、其它项目或C158访问、外部发布。只新增本卡及C090来源绑定副本。所有新增数学仍为ADVICE_ONLY；原题完整第二零墙及相位修补依然OPEN。
