# N-PS. A wall-turn comparison at each synchronized family of faces

Research lemma. Orientation here is that of the shell section $D$ in the half-plane $\rho>0$, always using the normal out of the **shell**. All exposed axis segments are treated as artificial cuts, not as Dirichlet walls.

Keep $f,g,P,X,s$ of NPS-1 for the selected $\beta,t$, and use $\tau=(-\nu_z,\nu_\rho)$ and the corresponding arclength $\ell$ on every true wall arc. Write $P'=\partial_\tau P$. Use regular choices of $t$ for which the sine faces are transverse to the true walls, avoiding all axis endpoints. There is no requirement on regularity of internal zeros of $Y=u_\rho$ or any phase quotient. For each smooth nonnegative function $a$,
\[
 -\frac12\int_{\mathrm{walls}}\operatorname{sgn}(X)a(P) P'\,d\ell
 \ \le\ \sum_j\int_{\{z=t+j\pi/k\}\cap D} a(g)|g_\rho|\,d\rho.       \tag{7}
\]
Here $X=\rho\nu_\rho q_f/s$ on the physical arcs and the sign at zero is zero. In particular (7) still makes sense for arbitrarily degenerate pressure zeros and height turns.

For the proof take nondecreasing odd smooth $H_\epsilon$ with limits $\pm1/2$, uniformly bounded and tending to $\tfrac12\operatorname{sgn}$ as $\epsilon\downarrow0$, with $H_\epsilon(0)=0$. Insert them in (1) of NPS-1 with weight $a(P)$ and keep only nonnegativity of the bulk. If the domain meets the axis, first cut at $\rho=\delta>0$. For fixed $\epsilon$, the true radial regularity $f_\rho=O(\rho)$ implies $X\to0$ there except at the finitely many faces. The tangential derivative of $P$ is bounded on this cut by the actual smoothness of the total up to the walls including the axis. Dominated convergence removes the artificial cut before taking the limit in $\epsilon$. This argument never asserts that the nonnegative bulk lacks an axis concentration. The physical arc integrals converge by dominated convergence, using transversality of the faces for the undefined wall values at $s=0$. This proves (7).

## Signed count where the turns are isolated

Suppose for this interpretation that there are finitely many height turns $\nu_\rho=0$ and all are nondegenerate, including the possible pole endpoints. Define curvature by $\partial_\tau\nu=\kappa\tau$. At each such point $i$ put $\sigma_i=\operatorname{sgn}\kappa_i$, $m_i=1$ at positive radius and $m_i=1/2$ at an axis endpoint. Let $A(v)=\int_0^v a(r)\,dr$. Then
\[
 \sum_i m_i\sigma_i\,|A(P_i)|
 \ \le\ \sum_j\int_{\{z=t+j\pi/k\}\cap D} a(g)|g_\rho|\,d\rho.        \tag{8}
\]
For an interior turn where $P_i\ne0$, the jump of $\tfrac12\operatorname{sgn} X$ along the wall is $\operatorname{sgn}(\kappa_i P_i)$ because $\partial_\tau\nu_\rho=-\kappa\nu_z$ and $P=-s\nu_z q_f/k$. The negative wall integral in (7) thus contributes $\sigma_i |A(P_i)|$ by integration by parts. Other sign transitions due to $q_f=0$ or $s=0$ occur where $P=0$, so they contribute zero. No finiteness of those transitions is necessary: integrate on the components where $X$ has constant nonzero sign, with absolute convergence of the integrals of $|a(P)P'|$. On a set where $q_f=0$ the tangential derivative of $P$ vanishes almost everywhere. At a pole with $\nu_z=1$, the positive-radius arc ends there and the limiting sign is $-\operatorname{sgn}(\kappa_i P_i)$ if $P_i\ne0$. At a pole with $\nu_z=-1$, the arc starts there and the limiting sign is $\operatorname{sgn}(\kappa_i P_i)$. Either endpoint gives the half contribution in (8). Terms with $P_i=0$ vanish, by continuity.

For almost every $p_0>0$ the one-dimensional area formula, or regular level approximation with $a$ concentrated near $p_0$, gives
\[
 \sum_{i:P_i>p_0}m_i\sigma_i
       \le \sum_j \#\{\rho:(\rho,t+j\pi/k)\in D,\ g(\rho,t+j\pi/k)=p_0\}.
                                                                    \tag{9}
\]
Use $P_i<p_0$ instead for negative $p_0$. Endpoints on the axis can affect only finitely many exceptional levels. No wall image is counted as a face zero at these nonzero levels.

## Consequences retaining the common physical phase

For fixed $t$, define
\[
 C_i(t)=-\frac{\sin(k(z_i-t))}{k} e^{-ikt}\nu_{z,i} q_i,
       \qquad P_i=\Im(e^{-i\beta}C_i(t)).
\]
For **each** positive-curvature turn $i$,
\[
 C_i(t)\ \in\operatorname{conv}\left(
   \{0\}\cup\{C_l(t):\sigma_l<0\}
      \cup\{w(x):x\in\bar D,\ z=t+j\pi/k,\ j\in\mathbb Z\}\right).       \tag{10}
\]
Indeed if separation held for some real functional $\Im(e^{-i\beta}\cdot)$, choose a positive regular threshold strictly between the separated point and the compact comparison set. The left side of (9) is strictly positive while the right side is zero. This holds for the regular face choices stated above. It uses the same true $w$ on every cut, with no arbitrary incident selected.

One may also hold an arbitrary real constant quadrature $f=\Im(e^{-i\gamma}u)$ fixed throughout the $t$ integration by putting $\beta=\gamma-kt$. Its face values in (8) are $(-1)^j f$. With $a(v)=n|v|^{n-1}$ for integers $n\ge1$ (by continuous approximation when necessary), averaging over $t$ gives
\[
 \frac{c_n}{k^n}\sum_i m_i\sigma_i|q_{f,i}|^n
       \le \frac{kn}{\pi}\int_D |f|^{n-1}|f_\rho|\,d\rho\,dz,\qquad
 c_n=\pi^{-1}\int_0^\pi\sin^n v\,dv .
\]
For instance no positive turn can have $|q_{f,i}|$ larger than both $k\sup_{\bar D}|f|$ and every negative turn value, by taking $n$th roots and using $c_n^{1/n}\to1$. The signed wall integral (7) is the general form, not requiring an assumption of finite nondegenerate turns.

All these wall relations are compatible with a smooth correction to the incident atom. They do not prove that the sampled face values or negative-curvature turn values are too small. In particular a second true wall by itself gives no sign choice in (9) independent of the values on the slices.

## Two one-sided comparisons and a count without genericity of wall turns

In (7), replace $\tfrac12\operatorname{sgn} X$ separately by $H_+(X)=\mathbf1_{\{X>0\}}$ and $H_-(X)=-\mathbf1_{\{X<0\}}$. Use nondecreasing smooth approximants with limits differing by one and value zero at the origin. Their derivatives can be supported in $(0,\epsilon)$ and $(-\epsilon,0)$ respectively. The proof of (7) is unchanged, including the artificial axis cut.

Even without the finite-turn assumptions, coarea on the true wall arcs now gives, for almost every nonzero level $v$,
\[
 -\sum_{\partial D\ {\rm true}:\ P=v}
       H_\pm(X)\operatorname{sgn}(P')
    \ \le\ \sum_j\#\{\rho:(\rho,t+j\pi/k)\in D,\ g(\rho,t+j\pi/k)=v\}.
\]
The left side is an ordinary finite sum for almost every $v$ by smoothness on compact arcs, and values where $X=0$ receive weight zero. On this level $XP=-\rho\nu_\rho\nu_z q_f^2/k$ is useful for fixing the sign. In particular this form requires no simplicity of the pressure zeros or the stationary radial traces.

Under the finite nondegenerate height-turn hypotheses the two variants have the same full positive-radius contributions as (8). At a pole with $P_i\ne0$, however, the limiting sign of $X$ is $-\operatorname{sgn}(\kappa_i\nu_{z,i}P_i)$. The $H_+$ formula retains only poles with $\kappa_i\nu_{z,i}P_i<0$ and gives them full weight; the $H_-$ formula retains the other poles, also with full weight. This follows by using the endpoint signs in the proof of (8). Thus at a positive threshold in (9) the two groups of poles can be counted separately according to the sign of $\kappa_i\nu_{z,i}$. Formula (10) for a positive-curvature pole can consequently omit negative-curvature poles with the opposite sign of $\kappa_l\nu_{z,l}$, keeping every negative-curvature turn of positive radius. Indeed the separating functional for (10) gives a positive threshold because zero is in the comparison set.

## Exact defect in the wall inequality by N40

Here the N40 real Kato measure gives the exact difference in (7), including for a nonconstant weight $a(P)$. Write $y=f_\rho$, $M=|y|$, $J=(M_\rho+M/\rho,M_z)$, and let $\mu=\operatorname{div} J+k^2 M$ on the open shell section, with divergence in the two real coordinates. As in N40 this is a nonnegative finite measure. Define
\[
 W=\operatorname{sgn}(s)cM\,d\rho+\frac{|s|}{k}*J,
 \qquad *J=-J_z\,d\rho+J_\rho\,dz ,
\]
where the subscripts on $J$ denote components. Then $W=\operatorname{sgn}(X)dP$ almost everywhere. Distributionally
\[
 d(a(P)W)=
 \frac{|s|}{k}\,a(P)\,d\mu
 -2\sum_j a(g)|g_\rho|\,d\rho\,\delta_{t+j\pi/k}(dz).
\]
Indeed $dP\wedge W=0$ almost everywhere. Differentiating the first term of $W$ uses $(\operatorname{sgn}(s)c)'=-k|s|+2\sum_j\delta_{t+j\pi/k}$. The term containing $M_z$ cancels the derivative of $|s|/k$ multiplying $J_z$. The continuous factor $|s|$ may be approximated smoothly with bounded derivatives to justify the product with the measure in this calculation.

The right side of (7) minus the left side equals
\[
 \frac1{2k}\left[
 \int_D |s|a(P)\,d\mu
 +\int_{\rm free\ axis}|s|a(P)|L|\,dz
 +\int_{\rm true\ walls:\ y=0}|s|a(P)|\partial_n y|\,d\ell
 \right],\qquad L=(f_{zz}+k^2f)(0,z).
\]
Here $n$ points out of the shell. In fact on a free axis cut $J\cdot n\to-2|f_{\rho\rho}|=-|L|$. At wall points $y=0$ the inward trace of $J\cdot n$ is $-|\partial_n y|$ by the Taylor expansion along the inward normal. Elsewhere on the true arcs $W$ has the ordinary sign trace. These integrations can be taken by inward distance cutoffs and dominated convergence as in N40. The bounded first derivatives of $f_\rho$ and the axial estimate $f_\rho=O(\rho)$ give bounded $J$ through the piecewise smooth boundary, including the endpoint charts. No assumption on nodal arc selection is used.

For the two one-sided inequalities take $(W\pm dP)/2$. The same exact difference formula holds if the axis factor $|s||L|$ is replaced by $|s||L|\mp sL$, and the wall-zero factor $|s||\partial_n y|$ by $|s||\partial_n y|\mp s\partial_n y$, retaining $a(P)$ and the same interior measure. The reason is $dP(\tau)=s L/k$ on the oppositely traversed axis and $dP(\tau)=s\partial_n y/k$ on the wall-zero set. Both factors remain nonnegative. For $a=1$ the symmetric equality is precisely N40 with the half-period sine absolute value as test, interpreted by smoothing. The arbitrary threshold weights and the two one-sided versions keep more of the synchronized trace information.
