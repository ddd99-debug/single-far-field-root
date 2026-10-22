# C158 全外壁统一传递估计：独立推导

日期：2026-10-21 UTC。作者角色：c157_proof_audit。

**证据等级：AUTHOR_RESEARCH。** 本文是下一轮可冻结送审的解析方法引理及精确有理常数检查；没有新增原生接受，没有构造新的数值见证，也没有证明 C158 物理排除。先前的 C157 审读报告和 C158 归约脚本均保持原样。

## 1. 引理与准确适用范围

设

\[
K=\left\{y\in\mathbb R^3:\sum_{j=1}^3(y_j^4+y_j^2)<1\right\},\qquad
\Sigma=\partial K,
\]

\[
r_*^2=\frac{\sqrt5-1}{2},\qquad
R^2=\frac{\sqrt{21}-3}{2}.
\]

法向 \(\nu\) 指向 \(K\) 的外部。令 \(w\) 是 \(\mathbb R^3\setminus\overline K\) 上满足 Sommerfeld 出射条件的光滑齐次 Helmholtz 解，实频率满足 \(0<\kappa\le50/3\)。设

\[
g=w|_\Sigma,\quad q=\partial_\nu w|_\Sigma,\quad
G=\|g\|_{L^2(\Sigma)},\quad T=\|\nabla_\Sigma g\|_{L^2(\Sigma)},\quad
X=\|q\|_{L^2(\Sigma)}.
\]

则对每个 \(x\in\Sigma\) 和每个 \(\rho\in[3/4,5/6]\)，都有

\[
\boxed{\left|w(x/\rho)\right|\le29G+\frac85T.}
\tag{1}
\]

这个引理对观测方向没有限制。证明只使用 \(x\) 的模长下界；不要求 \(x=r_*e_2\)，也不依赖特定入射方向或任何共振空间的维数。所有最终表述使用非严格不等式，以包括 \(G=T=0\)。若 \(G+T>0\)，同一证明实际给出 (1) 的严格版本。

## 2. 全方向的真实曲面几何

记 \(t=|y|^2\)。由

\[
t^2/3\le\sum_j y_j^4\le t^2
\]

得到 \(B_{r_*}\subset K\subset B_R\)。该四次体严格凸且边界光滑；内球包含关系与支撑平面给

\[
h(y):=y\cdot\nu(y)\ge r_*.
\]

写径向参数化 \(y=r(\theta)\theta\)，\(\theta\in S^2\)。其真实面积元为

\[
dS_y=J(\theta)\,d\omega(\theta),\qquad
J(\theta)=\frac{r(\theta)^3}{y\cdot\nu(y)}.
\]

附带脚本通过有理数平方比较验证

\[
r_*>\frac{393}{500}=0.786,\qquad
R<\frac{89}{100}=0.89,\qquad
J<\frac{(89/100)^3}{393/500}<\frac9{10}.
\tag{2}
\]

对任意允许的观测点，记

\[
z=x/\rho,\qquad Z=|z|,\qquad e=z/Z,\qquad\mu=\theta\cdot e.
\]

由于 \(|x|\ge r_*\) 且 \(\rho\le5/6\)，

\[
Z\ge\frac65r_*>\frac65\frac{393}{500}
>\frac{943}{1000}>R.
\]

从而 \(Z-r(\theta)>53/1000\)，且

\[
2Zr(\theta)>2\frac{943}{1000}\frac{393}{500}>\frac{37}{25}.
\]

置

\[
a=\left(\frac{53}{1000}\right)^2=\frac{2809}{10^6},\qquad
b=\frac{37}{25}.
\]

因为 \(1-\mu\ge0\)，得

\[
|z-y|^2=(Z-r)^2+2Zr(1-\mu)>a+b(1-\mu).
\tag{3}
\]

即使 \(\mu=1\)，第一项仍有严格余量。这处理了所有方向，且 \(z\) 始终严格位于整个包围球之外。

## 3. 两个完整 Green 核的曲面范数

对 \(p=2,4\)，记

\[
I_p(z)=\int_\Sigma |z-y|^{-p}\,dS_y.
\]

用 (2)–(3) 后被积上界只依赖 \(\mu\)。绕任意轴 \(e\) 积分都有 \(d\omega=2\pi\,d\mu\)，所以

\[
I_2<\frac{2\pi(9/10)}{b}\log\frac{a+2b}{a},
\tag{4}
\]

\[
I_4<\frac{4\pi(9/10)}{a(a+2b)}.
\tag{5}
\]

这里没有把曲面替换为球面；真实曲面的径向面积密度已经由 \(J<9/10\) 支付。

精确有理比较给

\[
\frac{a+2b}{a}<\sum_{n=0}^{20}\frac{7^n}{n!}<e^7,
\]

故对数项小于 \(7\)。配合 \(\pi<22/7\)，脚本验证

\[
I_2<28,\qquad I_4<1400.
\tag{6}
\]

出射基本解为 \(\Phi_\kappa(v)=e^{i\kappa|v|}/(4\pi|v|)\)。因为实频率下指数模长为一，

\[
\|\Phi_\kappa(z-\cdot)\|_{L^2(\Sigma)}
=\frac{\sqrt{I_2}}{4\pi}
<\frac{53/10}{12}=\frac{53}{120}<\frac9{20}.
\tag{7}
\]

完整源法向导数满足

\[
|\partial_{\nu_y}\Phi_\kappa(z-y)|
\le\frac1{4\pi}\left(\frac\kappa{|z-y|}+\frac1{|z-y|^2}\right).
\]

由 Minkowski 不等式、\(\sqrt{28}<53/10\)、\(\sqrt{1400}<75/2\) 和 \(\pi>3\)，

\[
\|\partial_{\nu_y}\Phi_\kappa(z-\cdot)\|_2
\le\frac{\kappa\sqrt{I_2}+\sqrt{I_4}}{4\pi}
<\frac{(50/3)(53/10)+75/2}{12}
=\frac{755}{72}<11.
\tag{8}
\]

两项 \(\kappa/|z-y|\) 与 \(1/|z-y|^2\) 均保留，法向投影仅使用模长不超过一。

## 4. 真实法向误差的统一乘子界

使用 C157 已明确写出的外域乘子恒等式；为固定其符号与依赖，重列承重部分。对截断外域中的齐次解，令

\[
Mw=w_r-i\kappa w+w/r.
\]

直接乘子计算给

\[
\int_V\bigl(|w_r-i\kappa w|^2+|\nabla w|^2-|w_r|^2\bigr)
=\int_{\partial V}\left(2\operatorname{Re}(\overline{rMw}\,\partial_n w)
+(\kappa^2|w|^2-|\nabla w|^2)y\cdot n\right).
\]

左边非负。出射渐近使外球边界通量趋零；内边界作为外域边界的法向是 \(-\nu\)。记 \(t=\nabla_\Sigma g\)、\(y_T=y-h\nu\)，则

\[
\int_\Sigma Q\,dS\le0,
\]

\[
Q=h|q|^2+2\operatorname{Re}\left[(y_T\cdot t+(1-i\kappa|y|)g)\overline q\right]
+h(\kappa^2|g|^2-|t|^2).
\]

丢弃非负的 \(h\kappa^2|g|^2\) 项，使用 \(r_*\le h\le R\)、\(|y_T|\le R\) 与 Cauchy–Schwarz，得到

\[
r_*X^2\le2BX+RT^2,\qquad
B=RT+\sqrt{1+(\kappa R)^2}\,G.
\tag{9}
\]

因为 \(X\ge0\)，二次不等式及 \(\sqrt{u+v}\le\sqrt u+\sqrt v\) 给

\[
X\le\frac{B+\sqrt{B^2+r_*RT^2}}{r_*}
\le\frac{2B}{r_*}+\sqrt{R/r_*}\,T.
\tag{10}
\]

附带脚本验证

\[
\sqrt{1+((50/3)(89/100))^2}<15,\qquad
\sqrt{(89/100)/(393/500)}<\frac{11}{10}.
\]

因此，对所有 \(G,T\ge0\)，可写成没有零误差例外的形式

\[
B\le\frac{89}{100}T+15G,
\]

\[
X\le\frac{30}{393/500}G+
\left(\frac{2(89/100)}{393/500}+\frac{11}{10}\right)T
\le39G+\frac{17}{5}T.
\tag{11}
\]

这两项系数比较实际上均为严格比较，故 \(G+T>0\) 时最后一步严格；\(G=T=0\) 时 (9) 直接给 \(X=0\)。不能在该零误差情形写 \(B<0\) 或 \(X<0\)。

## 5. 完整 Green 组装与可冻结预算

按上述法向，外域完整 Green 公式为

\[
w(z)=D_\kappa g(z)-S_\kappa q(z).
\]

用 (7)、(8)、(11) 控制两项而不截断任何实际角模，

\[
|w(z)|\le11G+\frac9{20}X
\le\frac{571}{20}G+\frac{153}{100}T
\le29G+\frac85T.
\]

这证明 (1)。\(G=T=0\) 时也直接得到 \(w(z)=0\)；其余情形因系数余量为正得到严格版本。全部推导不排除任何频率共振。

一个充分、但尚需下一轮实际实现和认证的误差预算为

\[
G\le\frac1{400},\qquad T\le\frac1{40}
\quad\Longrightarrow\quad
\sup_{x\in\Sigma}|w(x/\rho)|\le
\frac{29}{400}+\frac85\frac1{40}=\frac9{80}.
\tag{12}
\]

用于实际 C158 时，令 \(u_h\) 为保留原单位平面波、源点严格在 \(K\) 内、在每个真实 \(\kappa\) 精确满足外部 PDE 的有限源场，令 \(w=u_h-U_K\)。共同平面波相消，使 \(w\) 满足上述出射假设。缩放关系为

\[
U_{\rho K}(x;k,d)=U_K(x/\rho;\rho k,d).
\]

在建议矩形 \([3/4,5/6]_\rho\times[29/2,20]_k\) 上，\(\kappa=\rho k\le50/3\)，所以引理适用。**本文没有证出 (12) 的实际 \(G,T\) 前提，也没有证出任何相应 \(u_h\) 非零见证。** 这两部分仍需原始数据、连续解析余量、算术误差及实际复算绑定。只有将见证的严格下界与完整误差上界接合，才可获得新的物理排除。

## 6. 依赖、检查与保留范围

本引理使用的既有解析依赖是 C157 `math/PROOF.md` 中“Exact quartic geometry”“Exact outgoing-field stability replacing PV quadrature”和“Uniform observation-kernel norms”。其中作者证明 SHA-256 为 `dac993d007b837aea6a7050703dbc6cdb6fed3a8120fb14d2720986b2fbc4028`，冻结仓库提交为 `e0bd9654d055a21c58b54768c1bfc83de3caf5e1` 下的 `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z/publication/archives/full_box_candidate_001/files/math/PROOF.md`。C157 原有核常数只适用于旧观测盒；本文用全方向推导重新支付新范围，没有直接沿用旧常数。

脚本 `check_c158_transfer.py` 使用 Python `Fraction` 与整数，验证22项精确比较，并输出 `C158_TRANSFER_CHECK.json`。\(\pi\) 的粗界由 Machin 恒等式和反正切交错级数的有理包围独立检查；对数上界由指数正项部分和支付。脚本不使用浮点数，不执行场求解，也不证明外域 PDE 恒等式。它是解析引理的常数检查，证据等级仍为 **AUTHOR_RESEARCH**；不能继承 C157 已接受范围。
