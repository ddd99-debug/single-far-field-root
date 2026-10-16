# A4：角向生成本征函数策略的精确边界

RH_MODE=RETHLAS_ONLY。本文为 A 路线局部方法审计，依赖 PROOF_DRAFT_001.md 的记号；不是 CB2D 完整证明。

## statement

设 \(f:\{|w|>1\}\to G\) 为保向单叶共形图，光滑至 \(|w|=1\)，
\[
f(w)=aw+b+O(w^{-1}),\qquad a>0,
\]
且 \(n=|f'|^2\)。在 \(A_\rho=\{1<|w|<\rho\}\) 上，设非零 \(v\in C^\infty(\overline{A_\rho})\) 满足
\[
(\Delta+k^2n)v=0,\qquad v|_{\partial A_\rho}=0.
\]
令 \(D=\partial_\theta\)。则：

1. \(Dv\) 仍有零 Dirichlet 迹，但
   \[
   (-\Delta-k^2n)Dv=k^2 n_\theta v.
   \tag{A4.1}
   \]
2. 若 \(z\) 为同一 Dirichlet 核内的任意函数，则
   \[
   \int_{A_\rho} n_\theta\,v\bar z\,dw=0.
   \tag{A4.2}
   \]
3. 若对这一个非零 \(v\)，\(Dv\) 也满足无强迫的同一本征方程，则 \(f(w)=aw+b\)；反之仿射 \(f\) 时角向求导确实保持核。

## hypotheses and dependencies

只用求导、Green 恒等式、\(\log|f'|^2\) 调和、调和唯一延拓及全纯函数开映射定理。所有边界为参数圆，因此 \(Dv\) 的零迹合法；一般相交比较域不满足这一前提。

## proof

\(D\) 与平面 \(\Delta\) 交换。对 \((-\Delta-k^2n)v=0\) 求 \(D\)，即得 (A4.1)。因参数圆上 \(v=0\)，其切向导数 \(Dv=0\)。对同核 \(z\) 使用两次分部积分：
\[
k^2\int n_\theta v\bar z
=\langle(-\Delta-k^2n)Dv,z\rangle
=\langle Dv,(-\Delta-k^2n)z\rangle=0.
\]
这证明 (A4.2)，但不提供符号。

若 \(Dv\) 在核内，则 \(n_\theta v=0\)。\(v\) 在内域为实解析，因为此处 \(n\) 实解析且来自解析坐标；等价地 \(U=v\circ f^{-1}\) 满足常系数 Helmholtz 方程。非零解的零集没有内点。因此 \(n_\theta=0\) 于稠密开集，并由连续性在整个 \(A_\rho\) 为零。

故 \(h=\log n\) 在环域上径向且调和：
\[
h=A\log|w|+B.
\]
函数 \(h-A\log|w|-B\) 在完整外域调和，且在开环域为零，唯一延拓给其在完整外域为零。由 \(n(w)\to a^2\) 当 \(w\to\infty\)，必须 \(A=0,B=\log a^2\)。于是 \(|f'|\equiv a\)；全纯开映射定理迫使 \(f'\) 常数。无穷远正规化给 \(f'=a\)，所以 \(f=aw+b\)。反向直接成立。

## scope limitations

(A4.2) 对任何平滑正权重都成立，不是特殊保形几何的新唯一性条件。对每个固定半径，\(n_\theta\) 的角平均为零；若不恒零，便变号。因此不能由 (A4.2) 和 \(n>0\) 得出 \(v=0\)。

此结果精确阻止如下推广：把圆环双壁场反复角向求导，制造无限维本征空间，再与指定平面波的无限角模态冲突。除仿射图外，第一阶求导已经离开同一本征核，强迫项不得删除。

第一未证箭头仍为：用固定原源的完整相关性，在保留这些强迫/耦合项时排除任意第二条实际零壁。

## reproduction

对任意非仿射显式外图 \(f(w)=L(w+\varepsilon w^{-(M-1)})\) 直接求 \(n_\theta\)，即可看到非零强迫项。A1 的 character 本征场自动满足 (A4.2)，故这一正交性与双壁非零场相容。无需数值计算。

