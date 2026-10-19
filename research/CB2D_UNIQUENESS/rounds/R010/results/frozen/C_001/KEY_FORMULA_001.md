# C 第一阶段关键式（一页）

**CHECKPOINT / D；RH_MODE=RETHLAS_ONLY。** 同一 problem、activation、T0/HARD_END；作者推导，未独立验收。T/S/I 均未取得，新实际排除类数 **0**。

反证设定中的实际对象是严格嵌套的 \(A=D_+\setminus\overline{D_-}\)、原 \(U=U_-\)、同一固定单位平面 \(p=e^{ikd\cdot x}\)。保留整个 Dirichlet 核。\(n_A=-\nu_-\) 于内壁，\(n_A=\nu_+\) 于外壁；两个实际法向数据分别为 \(-q_-\)、\(q_+\)。

**攻击一：共轭源能否产生更多独立本征场？** 令 \(\mathcal H g=\int_{S^1}e^{ik\theta\cdot x}g(\theta)d\theta\)、\(\beta=1/(4\pi)\)。完整 Hankel 核给
\[
F^\dagger(\theta)=\overline{F(-\theta)},\qquad
p^\dagger=\bar p-i\beta\mathcal H F^\dagger,\qquad
\bar U_j=p^\dagger-S_j\bar q_j.
\]
实际再作用一次：\((p^{\dagger\dagger},F^{\dagger\dagger},U^{\dagger\dagger})=(p,F,U)\)。因此恰闭合在原两相；不能从非零平滑修正拆出第三个零壁场。原外圆全部源模态保留，详见推导 (8a)-(8b)。此为精确失败诊断，不是“有限维排除 Dirac 列”。

**攻击二：原平面消去算子的两壁通量。** \(v_e=(e\cdot\nabla-ik e\cdot d)U\) 因消去原 \(p\) 而出射，\(F_{v_e}=ik e\cdot(\theta-d)F\)。令 \(\tau_j=J\nu_j\)、\(\gamma=1/(8\pi)\)，实算得
\[
T_j:=\int_{\Gamma_j}\Im(\bar q_j\partial_{\tau_j}q_j)
       \operatorname{sym}(\nu_j\otimes\tau_j)\,ds
=\gamma k^2\int_{S^1}(\theta\otimes\theta-d\otimes d)|F|^2d\theta.
\]
在 \((d,Jd)\) 基中 \(T_j=\left(\begin{smallmatrix}-a&b\\b&a\end{smallmatrix}\right)\)、\(a>0\)，但 \(T_+=T_-\)。环域的内壁反号使两个正辐射量**相减**。保留实部后仍有
\[
\int_A(|\nabla v_e|^2-k^2|v_e|^2)
=-\frac{|e|^2}{2}\left[\int_{\Gamma_+}\kappa_+|q_+|^2-
\int_{\Gamma_-}\kappa_-|q_-|^2\right],
\]
而非零项或正定能量。无物理解释的显式周期复函数还证明：上述严格张量/力符号不推出非零相位 degree。未假定单调，未删 q 的零点。

**较旧稿的增量与边界：** 已实际算出对合闭合、全模态修正、相位导数张量及正确双壁实/虚通量；未重跑圆散射、支撑增长或正 resolvent。R005/R006 精确旧稿未供应，已列 SOURCE_REQUEST，不宣称全历史新颖性。上述公式不排除完整 N2/X2。

**尚未用作几何排除的原输入：** 完整实核 \(K_j=\Re S_j\) 在整个原材料内的点态双式 \(K_j\Re q_j-\Im S_j\Im q_j=\cos(kd\cdot x)\)、\(K_j\Im q_j+\Im S_j\Re q_j=\sin(kd\cdot x)\)。它们需与实际双壁场共同使用；本稿未证明不相容。唯一首个开放箭头：完整原单平面源实现排除承载上述特定两相和正确通量的非零实际环域场。M、N2、X2、原题均仍 OPEN。
