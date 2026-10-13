# R2: tubular jet and physical-region interface

Status: independent helper calculation, not a native accepted fact. First formula saved 2026-10-13T03:13Z. No sibling author draft has yet been read.

Let a smooth curve gamma(s) be parametrized by arclength. Choose an oriented normal frame with
`t'=kappa_1 n_1+kappa_2 n_2`, `n_1'=-kappa_1 t+omega n_2`, `n_2'=-kappa_2 t-omega n_1`.
For `X(s,y)=gamma(s)+y_1 n_1(s)+y_2 n_2(s)`, set

\[
h=1-\kappa\cdot y,\qquad L=y_1\partial_{y_2}-y_2\partial_{y_1},\qquad D=\partial_s-\omega L.
\]

The exact Euclidean Laplacian on a sufficiently small tube is

\[
\boxed{\Delta_X=\Delta_y-\frac{\kappa\cdot\nabla_y}{h}
       +\frac1hD\left(\frac1hD\right).}\tag{R2.1}
\]

Indeed the coordinate metric is `h^2 ds^2+|dy+omega Jy ds|^2`, its volume element is `h ds dy`, and the divergence of `D` with respect to `ds dy` is zero. This gives (R2.1) directly from the divergence formula. This formula requires a smooth curve and frame, not analytic walls or nonzero curvature.

Suppose a single smooth Helmholtz solution actually exists on the whole tube, vanishes to transverse order at least m along an open curve interval, and has homogeneous transverse Taylor terms `u_j(s,y)` with `u_j=0` for `j<m`. Then

\[
\Delta_yu_m=0,\qquad
\Delta_yu_{m+1}=\kappa\cdot\nabla_yu_m,\tag{R2.2}
\]
\[
\Delta_yu_{m+2}=\kappa\cdot\nabla_yu_{m+1}
 +(\kappa\cdot y)\kappa\cdot\nabla_yu_m
 -(D^2+k^2)u_m.\tag{R2.3}
\]

The longitudinal/normal-connection term in (R2.3) is retained. In particular, it cannot be replaced by a scalar curvature condition before the wall Taylor coefficients and both real phases are included.

## Original-physical jet entrance: full-tube solvability is unnecessary for finite jets

The whole-tube hypothesis in the first calculation can be weakened for (R2.2)--(R2.3). At an exposed transverse point of an actual same-far-field pair, use local exterior defining functions `a,b` and an intersection parameter `s`. The common-fluid quadrant `a>0,b>0` is connected and meets the unbounded common exterior E; after shrinking the chart it is contained in E. Consequently `U_1=U_2` there. Each physical solution is smooth up to its own smooth wall. For every multi-index beta, approaching the edge inside the common quadrant gives

\[
\partial^\beta U_1|_\gamma=\partial^\beta U_2|_\gamma.\tag{R2.4}
\]

Choose separate smooth extensions of each field through its own wall solely to represent these common boundary jets. The extensions need not satisfy Helmholtz in material. Differentiating the original PDE on its true side and taking boundary limits proves the complete PDE jet identities for the shared jet. Substitution into each original full zero trace proves both wall-composition identities. Thus (R2.2)--(R2.3) hold for the actual physical common jet on an interval where all lower transverse coefficient functions vanish, WITHOUT a full-tube physical or analytic extension.

This reasoning is independently consistent with the actual finite-jet entrance in C044's embedded exposed-contact proof (Lemma E). In particular, absence of analytic wall regularity is not by itself a gap in a finite-jet calculation.

The unpaid interface begins only if one upgrades these finite smooth jets to a convergent whole-tube germ, or uses a relation involving points outside the actual field domain. Smooth extensions cannot authorize either upgrade.

## Arbitrary rational angle: the complete first nonresonant correction

Use the periodic wall-adapted frame `n_1=e_2`, `n_2=sin(alpha)e_1-cos(alpha)e_2`, where `alpha=p*pi/q` is the common-fluid wedge angle, `0<alpha<pi`, and `gcd(p,q)=1`. This angle is the supplement of the angle between outward normals. Put `v_1=(1,0)`, `v_2=(cos(alpha),sin(alpha))`, and `w_i=Jv_i`. Write the two actual normal-plane wall jets as

\[
y=t v_i+f_i(s,t)w_i,\qquad f_i=b_i(s)t^2+c_i(s)t^3+\cdots.
\]

Let `H_j=Im(y_1+i y_2)^j`, `C_j=Re(y_1+i y_2)^j`, and `r^2=|y|^2`. If m is the globally least nonidentically zero transverse degree on the closed curve, then

\[
q\mid m,\quad m\ge2,\qquad u_m=A(s)H_m.
\]

This does not assert constant pointwise vanishing order or that `A(s)` is nowhere zero. Since `sin((m+1)alpha)=cos(m alpha)sin(alpha)` is nonzero, there is no free amplitude at the next degree. Direct inversion of (R2.2), followed by the two required wall values `u_(m+1)(v_i)=-m cos(m arg(v_i)) b_i A`, gives

\[
\begin{split}
u_{m+1}=A\bigg[&\frac{r^2}{4}(\kappa_1H_{m-1}+\kappa_2C_{m-1})
-\left(mb_1+\frac{\kappa_2}{4}\right)C_{m+1}\\
&+\left(\frac{m(b_1\cos\alpha-b_2)}{\sin\alpha}
 +\frac{\kappa_1}{4}\right)H_{m+1}\bigg].\tag{R2.5}
\end{split}
\]

To check the particular inverse, `Delta_y(r^2 Q_(m-1))=4m Q_(m-1)` for every harmonic homogeneous `Q_(m-1)`. At `v_i`, the particular term equals `cos(m arg(v_i))(kappa.w_i)A/4`. These two evaluations give the printed harmonic correction, so the formula keeps both quadratic wall jets and both curvature components.

The first longitudinal forcing, which must survive any degree-m equation, is

\[
D^2(AH_m)=(A''-m^2\omega^2 A)H_m
-m(2\omega A'+\omega' A)C_m.\tag{R2.6}
\]

This verifies the normal-connection signs independently of an assumed Frenet frame. There is no `A'/A` division, so zeros and arbitrary vanishing order remain lawful.

## Two real phases: what leading phase information can actually imply

Let `V` be the real span of `Re U_1, Im U_1` restricted to a true-fluid neighborhood. It has dimension two: a nonzero real combination would analytically propagate from a zero open set throughout connected `G_1`, contradicting its nonzero incident sinusoid plus an `O(1/r)` outgoing remainder. The finite-boundary-order argument carried in C044 applies to every such nonzero combination.

Define the decreasing filtration `V_m` by vanishing of all transverse coefficients below m along the entire curve. Taking the coefficient at degree m gives an injection

\[
V_m/V_{m+1}\hookrightarrow E_m,\tag{R2.7}
\]

where `E_m` is the real space of permitted leading profiles at that degree. Since `V` is finite dimensional and no nonzero combination is flat along the curve, the filtration eventually vanishes. Therefore

\[
2=\dim_{\mathbb R}V\le\sum_{m\ge2}\dim_{\mathbb R}E_m.\tag{R2.8}
\]

This is a conditional consumer, not a new bound on the right side. It pinpoints the needed scope: excluding every leading degree, or allowing only one degree with a one-dimensional real leading space, excludes the physical pair. A one-dimensional leading space at EACH of several degrees is insufficient. Likewise a real leading profile after a constant phase rotation is insufficient: cancellation between the two real components may reveal a higher leading degree. The C075 nonnegative-defect circle proof uses precisely the stronger one-degree bound; the general rational-angle recurrence does not supply it.

The corresponding current calculation makes the same issue explicit. For `J=Im(conj(U) grad U)`, along an interior normal ray,

\[
J\cdot T=r^{2m}\sin^2(m\phi)\operatorname{Im}(\overline A A')
+O(r^{2m+1}).\tag{R2.9}
\]

The `omega L` term contributes only a real multiple of `|A|^2`. Thus even vanishing of this leading current coefficient says nothing yet about all higher phase-bearing coefficients. At the next resonant degree `m+q` a new amplitude `B(s)H_(m+q)` occurs. In the wall-1 normal density, its first contribution is `(m+q) B t^(m+q-1)`, while the leading term is `m A t^(m-1)`. Their contribution to the wall-tangential current in the t direction is

\[
m q(m+q)\operatorname{Im}(\overline A B)\,t^{2m+q-3}.\tag{R2.10}
\]

Formula (R2.10) is the exact portion involving this new B, not a claim that all other terms vanish or that B is globally free. Later resonances constrain B. Real geometric corrections do not change this first B-dependent coefficient. In particular leading phase locking cannot be substituted for zero source current on a two-dimensional open wall patch.

## Reconstruction of B1's even-denominator principal-order cancellation

Exposure: B1's FRONTIER.md was read at 03:22Z before this reconstruction. It proposes that the first resonant scalar operator at degree `m+q` has order at most `q-1`, sharpening the old bound only for even q. The following direct principal-coefficient argument supports that claim.

Take `q=2r`, with `alpha=p*pi/q`, and the full smooth wall graphs and tube operator above. A pair of s derivatives costs at least two transverse degrees. A single s derivative also costs at least two degrees; normal curvature differentiation and wall shifts cost positive transverse degree but cannot increase the tangential order. Consequently an `A^(2j)` contribution at degree `m+2j`, for `j<=r`, can only follow the repeated principal `-partial_s^2` forcing. All intervening coefficient differentiations lower the derivative order on A.

For `j<r`, the degree `m+2j` is nonresonant. Its top tangential derivative portion is exactly

\[
\left.u_{m+2j}\right|_{A^{(2j)}}
=\frac{(-1)^j |y|^{2j}H_m(y)}
 {4^j j!\,(m+1)(m+2)\cdots(m+j)}\,A^{(2j)}.\tag{R2.11}
\]

This follows inductively from `Delta_y(|y|^(2j)H_m)=4j(m+j)|y|^(2j-2)H_m`. Both ray values are zero, so no harmonic correction is needed at this derivative order. Wall displacements at degree `m+2j` use strictly earlier coefficients and cannot produce `A^(2j)`.

At `j=r`, (R2.11) is still a valid particular inverse for the sole possible `A^(q)` forcing. It is zero on both rays. The two wall loads at degree `m+q` contain no `A^(q)`. Therefore its resonant boundary defect is zero. The conclusion is

\[
\boxed{\operatorname{ord}_s L_m\le q-1}\tag{R2.12}
\]

for the first subsequent resonant compatibility operator, for all q (for odd q this is already the elementary degree bound). No nonzero leading coefficient is asserted; `L_m` may have lower order or vanish on an arc. For `q=2`, this recovers the fact that the first compatibility condition is first order, not a second-order Sturm equation. This does not reduce arbitrary rational-angle geometry to a uniform second-order ODE, nor supply a rank bound on the complete physical coefficient tower.
