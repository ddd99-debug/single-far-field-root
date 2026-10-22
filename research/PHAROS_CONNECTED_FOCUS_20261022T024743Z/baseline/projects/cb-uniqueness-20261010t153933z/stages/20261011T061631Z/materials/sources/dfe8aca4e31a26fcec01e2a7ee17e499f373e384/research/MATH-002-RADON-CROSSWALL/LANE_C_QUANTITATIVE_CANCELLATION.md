# Lane C — quantitative physical cancellation

`ISOLATED_FIRST_REPORT = TRUE`

`LANE_C_STATUS = SCOPED_QUANTITATIVE_EXCLUSIONS`

`UA_GLOBAL_001 = UNPROVED`

Every result below is classified as an explicit corollary of frozen B1,
frozen pocket geometry, and elementary physical kernel estimates. None is
promoted as a new theorem.

## 1. Statement and normalization

Write
\[
 u=p+s,\qquad p(x)=e^{ikd\cdot x},\qquad s=u_D^s,
\]
and suppose \(0\ne u|_G\in H^1_0(G)\) for bounded connected
\(G\subset X_D\). For
\[
 S_t=G\cap\{d\cdot x=t\},\qquad A(t)=\mathcal H^2(S_t),
\]
B1 gives, for a.e. active parameter,
\[
 \int_{S_t}\operatorname{Im}(\overline u\,\partial_du)\,d\mathcal H^2=0.
\tag{1.1}
\]
No regularity of \(\partial G\) is used. The far-field convention is
\[
 s(r\widehat x)=\frac{e^{ikr}}r f(\widehat x)+O(r^{-2}),
\]
and, with \(q=\partial_{\nu_D}u\),
\[
 s=-S_{\partial D}q,\qquad
 f(\widehat x)=-\frac1{4\pi}
  \int_{\partial D}e^{-ik\widehat x\cdot y}q(y)\,dS_y.
\tag{1.2}
\]

## 2. Corollary C1 — sharp distance to the null-current cone

For a.e. active slice,
\[
\boxed{\int_{S_t}\left(|s|^2+k^{-2}|\partial_ds|^2\right)
\,d\mathcal H^2\ge A(t).}
\tag{2.1}
\]
The constant \(1\) is optimal under exactly (1.1).

### Proof

In \(H=L^2(S_t)\), put \(q_t=k^{-1}\partial_du\) and define
\[
 P_+=\frac{u-iq_t}{\sqrt2},\qquad
 P_-=\frac{u+iq_t}{\sqrt2}.
\]
Equation (1.1) is exactly \(\|P_+\|=\|P_-\|=:r\). The incident jet
\((p,ip)\) becomes \((\sqrt2p,0)\), with \(\|p\|^2=A(t)\). Therefore
\[
\begin{split}
 \|s\|^2+k^{-2}\|\partial_ds\|^2
 &=\|P_+-\sqrt2p\|^2+\|P_-\|^2\\
 &\ge(r-\sqrt{2A})^2+r^2\ge A.
\end{split}
\tag{2.2}
\]
The minimum occurs at \(r=\sqrt{A/2}\). Equality holds precisely when
\[
 u-ik^{-1}\partial_du=p,\qquad
 \|u+ik^{-1}\partial_du\|_{L^2(S_t)}=\sqrt A.
\tag{2.3}
\]

For the current correction
\[
 C_d=\operatorname{Im}(\overline u\,\partial_du)-k,
\]
one has \(\int_{S_t}C_d=-kA(t)\). Hölder therefore gives, for
\(1\le p\le\infty\),
\[
 \boxed{\|C_d\|_{L^p(S_t)}\ge kA(t)^{1/p},}
\tag{2.4}
\]
with the usual \(A^0=1\) convention. In particular,
\[
 \operatorname*{ess\,sup}_{S_t}
 \left(|s|^2+k^{-2}|\partial_ds|^2\right)\ge1.
\tag{2.5}
\]
There is no separate positive bound on either summand. For
\(a=e^{-ikd\cdot x}s\), the analogous gauged calculation gives the sharp
\[
 \int_{S_t}\left(|s|^2+k^{-2}|(\partial_d-ik)s|^2\right)
 \,d\mathcal H^2\ge\frac{A(t)}2.
\tag{2.6}
\]

`C1_CLASSIFICATION = NEW_EXPLICIT_COROLLARY_OF_B1`

## 3. Corollary C2 — local energy, volume, and container exclusion

Integration of (2.1) yields
\[
 \boxed{|G|\le E_d(s;G):=
 \int_G\left(|s|^2+k^{-2}|\partial_ds|^2\right)dx.}
\tag{3.1}
\]
Physical coefficient-one provenance makes \(\operatorname{Re}u|_G\) and
\(\operatorname{Im}u|_G\) linearly independent. The frozen
Hong--Krahn--Szego argument therefore gives
\[
 |G|>\frac{8\pi^4}{3k^3}=:V_*(k),\qquad W_d(G)>\frac{\pi}{k}.
\tag{3.2}
\]
Consequently every physical pocket forces
\[
 \boxed{E_d(s;G)>V_*(k).}
\tag{3.3}
\]
If a known measurable container \(K\subset X_D\) contains every candidate
pocket, then
\[
 E_d(s;K)\le V_*(k)\quad\Longrightarrow\quad
 K\text{ contains no physical pocket}.
\tag{3.4}
\]
Similarly,
\[
 \|C_d\|_{L^p(G)}
 >kV_*(k)^{1/p}\quad(1\le p<\infty),\qquad
 \|C_d\|_{L^\infty(G)}\ge k.
\tag{3.5}
\]

Define the incident-direction localization functional
\[
 m_d(t)=\sup_{\substack{x\in X_D\\d\cdot x=t}}
  \left(|s(x)|^2+k^{-2}|\partial_ds(x)|^2\right).
\tag{3.6}
\]
Every interval on which \(m_d<1\) is disjoint from \(d\cdot G\). Hence the
connected interval \(d\cdot G\) lies in one component of
\(\overline{\{t:m_d(t)\ge1\}}\). If every such component has length at most
\(\pi/k\), no physical pocket exists. Incident-direction data alone cannot
bound transverse diameter or volume; the product model in Section 8 shows
this sharply.

`C2_CLASSIFICATION = NEW_EXPLICIT_COROLLARY_OF_B1_PLUS_FROZEN_SPECTRAL_BOUNDS`

## 4. Corollary C3 — explicit Neumann-density confinement

Assume
\[
 D\subset\overline{B_a(c)},\qquad
 Q=\|q\|_{L^1(\partial D)},\qquad
 \beta=\frac{kQ}{4\pi},
\]
and define
\[
 \zeta(\beta)=
 \left(\beta^2+\beta\sqrt{\beta^2+1}\right)^{1/2}.
\tag{4.1}
\]
Then every physical pocket satisfies
\[
\boxed{
 G\subset\left\{x:|d\cdot(x-c)|
 \le a+\frac{\zeta(\beta)}k\right\},
\qquad
 W_d(G)\le2a+\frac{2\zeta(\beta)}k.}
\tag{4.2}
\]

### Proof

For \(r=|x-c|>a\), put \(\rho=r-a\). The single-layer kernel and its
directional derivative give
\[
 |s(x)|\le\frac{Q}{4\pi\rho},\qquad
 k^{-1}|\partial_ds(x)|
 \le\frac{Q}{4\pi\rho}
     \sqrt{1+\frac1{k^2\rho^2}}.
\tag{4.3}
\]
For \(z=k\rho\),
\[
 |s|^2+k^{-2}|\partial_ds|^2
 \le\frac{\beta^2}{z^2}\left(2+\frac1{z^2}\right).
\tag{4.4}
\]
The right side is strictly below \(1\) exactly when
\[
 z^4>\beta^2(2z^2+1),
\]
whose positive threshold is \(z=\zeta(\beta)\). Suppose instead that some
\(x_0\in G\) satisfied
\(|d\cdot(x_0-c)|>a+\zeta/k\). Openness of \(G\) and strictness of the
inequality give a ball \(B_\varepsilon(x_0)\subset G\) whose projection is a
nonempty interval of parameters, all beyond the same threshold. Every slice
of that ball has positive area, while (4.4) is strictly below \(1\) on the
entire corresponding plane. This contradicts (2.1) for a.e. parameter in
that interval. Hence no such \(x_0\) exists, proving (4.2).

Combining (4.2) with the strict frozen width bound gives the exact no-pocket
condition
\[
\boxed{ka+\zeta(\beta)\le\frac{\pi}{2}
\quad\Longrightarrow\quad\text{no physical pocket}.}
\tag{4.5}
\]
Equivalently, if \(ka<\pi/2\), a pocket forces
\[
\boxed{\|q\|_{L^1(\partial D)}
>\frac{4\pi}{k}\,
\frac{(\frac\pi2-ka)^2}
{\sqrt{2(\frac\pi2-ka)^2+1}}.}
\tag{4.6}
\]
If additionally \(\operatorname{dist}(G,\partial D)\ge\delta>0\), then
\[
\boxed{\|q\|_{L^1(\partial D)}
\ge\frac{4\pi\delta}{\sqrt{2+(k\delta)^{-2}}},\qquad
\|q\|_{L^2(\partial D)}
\ge\frac{4\pi\delta}
{\sqrt{|\partial D|}\sqrt{2+(k\delta)^{-2}}}.}
\tag{4.7}
\]
This is nonvacuous: for a sound-soft ball of radius \(a\),
\(\|q\|_1=4\pi a(1+O(ka))\) as \(ka\downarrow0\), so sufficiently small
balls satisfy (4.5).

`C3_CLASSIFICATION = NEW_EXPLICIT_COROLLARY; NOT_A_NEW_THEOREM`

The primary-source audit found no theorem with this exact data-dependent
\(\|q_D\|_1\) confinement, but the Issue's classification rule controls:
the result is derived from B1 plus elementary kernel and frozen width bounds,
so it remains an explicit corollary.

## 5. Corollary C4 — all-direction enclosure

For any \(e\in S^2\), \(\alpha=e\cdot d\), the same null-cone calculation
using all-direction B1 gives
\[
\int_{G\cap\{e\cdot x=t\}}
\left(|s|^2+k^{-2}|\partial_es|^2\right)d\mathcal H^2
\ge\alpha^2\mathcal H^2(G\cap\{e\cdot x=t\}).
\tag{5.1}
\]
Choose an orthonormal basis with \(e_j\cdot d=1/\sqrt3\) and define
\[
 \zeta_3(\beta)=
 \left(3\beta^2+\sqrt3\,\beta\sqrt{3\beta^2+1}\right)^{1/2}.
\tag{5.2}
\]
Repeating (4.3)--(4.4) gives
\[
\boxed{|G|\le
8\left(a+\frac{\zeta_3(\beta)}k\right)^3.}
\tag{5.3}
\]
Indeed, a point outside any one of the three slabs has a small ball in \(G\)
whose \(e_j\)-projection contains a nonempty interval of active slices beyond
the strict threshold, contradicting (5.1) for a.e. parameter in that
interval. Thus the a.e. slice statement is sufficient for the set inclusion.
Thus
\[
\boxed{ka+\zeta_3(\beta)
\le\left(\frac{\pi^4}{3}\right)^{1/3}
\quad\Longrightarrow\quad\text{no physical pocket}.}
\tag{5.4}
\]
This is an all-direction consequence, not an incident-slice-only claim.

`C4_CLASSIFICATION = NEW_EXPLICIT_COROLLARY_OF_ALL_DIRECTION_B1`

## 6. Corollary C5 — exact weighted far-field exclusion

Assume \(D\subset B_a(c)\) and a candidate pocket is known to lie in
\[
 K_{b,R}=\{x:b<|x-c|<R\},\qquad a<b<R.
\]
Expand the translated far field as
\[
 f_c(\widehat x)=e^{ik\widehat x\cdot c}f(\widehat x)
 =\sum_{\ell,m}f_{\ell m}Y_{\ell m}(\widehat x).
\]
The exact outgoing expansion is
\[
 s(c+r\widehat x)=k\sum_{\ell,m}
 i^{\ell+1}f_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}(\widehat x).
\tag{6.1}
\]
Define
\[
\begin{split}
 \mathcal N_{b,R}(f)&=\sum_{\ell,m}W_\ell|f_{\ell m}|^2,\\
 W_\ell&=\int_b^R\left[
 k^2r^2\big(|h_\ell^{(1)}(kr)|^2+
 |{h_\ell^{(1)}}'(kr)|^2\big)
 +\ell(\ell+1)|h_\ell^{(1)}(kr)|^2\right]dr.
\end{split}
\tag{6.2}
\]
Orthogonality gives
\[
 \mathcal N_{b,R}(f)=
 \int_{K_{b,R}}\left(|s|^2+k^{-2}|\nabla s|^2\right)dx.
\tag{6.3}
\]
Consequently every \(G\subset K_{b,R}\) obeys
\[
\boxed{|G|\le\mathcal N_{b,R}(f),\qquad
\mathcal N_{b,R}(f)>V_*(k).}
\tag{6.4}
\]
So \(\mathcal N_{b,R}(f)\le V_*(k)\) excludes pockets in the annulus. If the
far field is exactly bandlimited to \(\ell\le L\), with
\(W_{\max}=\max_{\ell\le L}W_\ell\), a pocket forces
\[
 \|f\|_{L^2(S^2)}^2>\frac{V_*(k)}{W_{\max}}.
\tag{6.5}
\]
The optical theorem gives the explicit consequence
\[
\boxed{\operatorname{Im}f(d)
=\frac{k}{4\pi}\|f\|_{L^2(S^2)}^2
>\frac{kV_*(k)}{4\pi W_{\max}}
=\frac{2\pi^3}{3k^2W_{\max}}.}
\tag{6.6}
\]

The weighted identity (6.3) is a standard spherical-harmonic Parseval
calculation.  The pocket exclusions (6.4)--(6.6), obtained by combining it
with C2, are the explicit corollaries recorded here.

`C5_CLASSIFICATION = NEW_EXPLICIT_POCKET_COROLLARY_WITH_CONTAINER_OR_BANDLIMIT_HYPOTHESIS`

## 7. Why ordinary far-field smallness does not close the route

There is no finite \(C=C(k,a,b,R)\) for all outgoing exterior fields such
that
\[
 \int_{K_{b,R}}(|s|^2+k^{-2}|\nabla s|^2)
 \le C\|f\|_{L^2(S^2)}^2.
\tag{7.1}
\]
Indeed, \(s_\ell=h_\ell^{(1)}(kr)Y_{\ell0}\) has fixed far-field norm while
\[
 |h_\ell^{(1)}(kr)|\sim
 \frac{(2\ell-1)!!}{(kr)^{\ell+1}}
\]
at fixed \(kr\); its near/far ratio diverges. Thus the optical theorem alone
cannot turn (3.3) into a universal far-field lower bound.

For the radiation map
\[
 \mathcal A_Dq(\widehat x)
 =\int_{\partial D}e^{-ik\widehat x\cdot y}q(y)\,dS_y,
\]
an additional margin
\[
 \|\mathcal A_Dq\|_2\ge\gamma\|q\|_{L^2(\partial D)}
\tag{7.2}
\]
would combine with (4.7) to give explicit far-field and optical lower bounds.
No uniform \(\gamma>0\) exists on the unrestricted density space:
\(\mathcal A_D\) is compact and has nonradiating kernels at interior
Dirichlet frequencies. Whether the affine physical \(q_D\), also satisfying
the pocket cross-wall equation, avoids those directions is open.

## 8. Exact sharpness and route-separation models

1. **Standing-wave equality.** For \(t=d\cdot x\),
\[
 u=e^{ikt_0}\cos(k(t-t_0)),\qquad
 s=-ie^{ikt_0}\sin(k(t-t_0)),
\]
has zero \(d\)-current and
\[
 |s|^2+k^{-2}|\partial_ds|^2=1.
\]
It realizes equality in C1 and alternately makes either summand zero. Its
backward plane-wave component is not outgoing.

2. **Weak-current rank-two ball.** If
\(R=j_{3/2,1}/k\),
\[
 u_\varepsilon(x)=
\varepsilon\frac{j_1(k|x|)}{|x|}(x_1+ix_2)
\quad\hbox{on }B_R,
\]
then its real and imaginary parts are independent and its current is
\[
 J[u_\varepsilon]=\varepsilon^2
\left(\frac{j_1(kr)}r\right)^2(-x_2,x_1,0).
\]
Taking \(d=e_1\), all slice fluxes vanish and the current changes sign, yet
its magnitude tends to zero. This lacks physical outgoing provenance.

3. **No incident-only volume bound.** Let \(\Omega_R\) be a disk with
\(\lambda_1(\Omega_R)<k^2\), set
\[
 L_R=\frac{\pi}{\sqrt{k^2-\lambda_1(\Omega_R)}},\qquad
 u_R(y,t)=\phi_{1,R}(y)\sin(\pi t/L_R)
\]
on \(\Omega_R\times(0,L_R)\). Then the incident slice current is zero,
\(L_R\downarrow\pi/k\), but the volume tends to infinity.

4. **High multipoles.** The fields used against (7.1) show why an
unweighted \(L^2\) far-field estimate fails. They are source models, not
coefficient-one sound-soft realizations.

## 9. Prior overlap and first blocker

Ikehata's positive-supersolution/slab theorem assumes a known containing
supersolution; Stefanov--Uhlmann assume a common sandwich
\(O_-\subset O_j\subset O_+\) with
\(\operatorname{Vol}(O_+\setminus O_-)<\omega_n k^{-n}\);
the frozen MATH-001 results give qualitative, field-dependent slab
confinement and wall-phase twisting. C1--C5 instead provide exact
data-dependent consequences once local scattered data, \(\|q_D\|_1\), a
container, or weighted far-field coefficients are supplied. They do not
remove those data hypotheses.

The first missing quantitative implication is
\[
\boxed{\begin{gathered}
 V_{\partial D}q_D=p|_{\partial D},\quad
 u=p-S_{\partial D}q_D,\quad u|_G\in H^1_0(G)\\
 \Longrightarrow\text{ a uniform physical upper bound on }
 E_d(S_{\partial D}q_D;G)
 \text{ or a positive radiation margin}\\
 \Longrightarrow E_d\le V_*(k)\text{ and contradiction.}
\end{gathered}}
\tag{9.1}
\]
This is false for unrestricted outgoing densities because of compactness,
nonradiating kernels, and high multipoles. It remains open under the exact
coefficient-one affine cross-wall constraint.

`ADVERSARIAL_VERIFIER = ACCEPT` for C1--C5 with every displayed hypothesis.

`ADVERSARIAL_VERIFIER = REJECT` for an unconditional \(L^2\)-far-field
lower bound, a D1 quantitative phase gap, or a proof of UA-GLOBAL-001.
