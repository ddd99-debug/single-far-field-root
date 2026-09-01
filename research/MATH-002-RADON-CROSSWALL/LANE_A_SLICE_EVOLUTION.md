# Lane A — rigorous slice evolution

`ISOLATED_FIRST_REPORT = TRUE`

`LANE_A_VERDICT = CHECKPOINT`

`LANE_A_CLASSIFICATION = DERIVED_IDENTITIES_AND_ROUTE_SEPARATION; NO_NEW_THEOREM`

This report was derived before synthesis and without using Lanes B--D. It
keeps the complete zero-extension source. The one-dimensional system is
rigorous under the frozen \(H^1_0\) hypothesis, but it is not closed: B1 is
its imaginary part and the stress equation retains unknown wall traction.

## 1. Statement audit and slicing

Fix \(e=d\in S^2\), \(k>0\), a bounded connected open
\(G\subset\mathbb R^3\), and
\[
  0\ne u\in H^1_0(G),\qquad (\Delta+k^2)u=0
  \quad\hbox{in }\mathcal D'(G).
\]
For the physical application \(u=u_D|_G\), but the obstacle representation is
not initially used. Write
\[
 x=te+y,\quad t=e\cdot x,\quad y\in e^\perp,\quad
 G_t=\{y:te+y\in G\}.
\]
The geometrically active set \(I_G=e\cdot G\) is a bounded open interval. It
differs from the field-active set \(A_u=\{t:M(t)>0\}\), because complete
planar nodal slices may occur. No surface regularity of \(\partial G\) is
assumed in the base derivation.

## 2. Complete zero-extension source

Let \(U=E_0u\). Then
\[
 U\in H^1_c(\mathbb R^3),\qquad
 \nabla U=\mathbf1_G\nabla u\quad\hbox{a.e.}
\]
In the bilinear distribution convention define
\[
\begin{split}
 F&=(\Delta+k^2)U\in H^{-1}(\mathbb R^3),\\
 \langle F,\phi\rangle
   &=-\int\nabla U\cdot\nabla\phi+k^2\int U\phi .
\end{split}
\tag{2.1}
\]
Then \(\operatorname{supp}F\subset\partial G\), and
\[
 \boxed{\partial_t^2U+\Delta_\perp U+k^2U=F}
 \quad\hbox{in }\mathcal D'(\mathbb R_t\times e^\perp).
\tag{2.2}
\]
For \(\psi\in C_c^\infty(e^\perp)\), with
\[
 a_\psi(t)=\int U(t,y)\psi(y)\,dy,\qquad
 \langle f_\psi,\eta\rangle=\langle F,\eta(t)\psi(y)\rangle ,
\]
the exact projected equation is
\[
 a_\psi''+a_{\Delta_\perp\psi}+k^2a_\psi=f_\psi.
\tag{2.3}
\]
It is not homogeneous. Only if \(G\in C^{1,1}\) and \(u\in H^2(G)\) may one
additionally write
\[
 F=-(\partial_{\nu_G}u)\,
       \mathcal H^2\!\lfloor_{\partial G}.
\tag{2.4}
\]
There is no \(\delta'\) term because the Dirichlet trace is zero. Formula
(2.4) is not asserted for arbitrary \(G\).

## 3. Coarea, slices, and exact \(M,Q\) evolution

Fubini/coarea gives
\[
 \int_G f=\int_{\mathbb R}\int_{G_t}f(te+y)\,d\mathcal H^2(y)\,dt.
\tag{3.1}
\]
Approximation in \(H^1_0(G)\) gives
\(U(t,\cdot)\in H^1_0(G_t)\) for a.e. \(t\). Define
\[
\begin{aligned}
 M(t)&=\int_{e^\perp}|U|^2,&
 Q(t)&=\int_{e^\perp}\overline U\,\partial_tU,\\
 E_\parallel(t)&=\int_{e^\perp}|\partial_tU|^2,&
 E_\perp(t)&=\int_{e^\perp}|\nabla_\perp U|^2.
\end{aligned}
\tag{3.2}
\]
All four are \(L^1\), \(M\in W^{1,1}\), and the Hilbert-space chain rule gives
\[
 \boxed{M'=2\operatorname{Re}Q.}
\tag{3.3}
\]
Testing weak Helmholtz with \(\eta(e\cdot x)u\in H^1_0(G)\) gives
\[
 \boxed{Q'=E_\parallel+E_\perp-k^2M}
 \quad\hbox{in }\mathcal D'(\mathbb R).
\tag{3.4}
\]
The right side is real. Since \(Q\in L^1\),
\[
 \boxed{\operatorname{Im}Q=0,\quad Q=\tfrac12M',\quad
 M''=2(E_\parallel+E_\perp-k^2M).}
\tag{3.5}
\]
In particular \(M\in W^{2,1}\) and \(Q\in W^{1,1}\).

The source has not been discarded. Its work distribution is
\[
 \langle b_U,\eta\rangle
  =\langle F,\eta(t)\overline U\rangle_{H^{-1},H^1}.
\tag{3.6}
\]
Expansion of (2.2) adds \(b_U\) to (3.4), while the admissible Dirichlet test
proves \(b_U=0\). Thus \(F\ne0\) in general although its work against the
zero-trace field vanishes. Confusing these statements is the first false
closure step. B1 is exactly the imaginary part of (3.4), not an independent
equation.

## 4. The source that survives: stress traction

Set
\[
 T_{ij}=2\operatorname{Re}(\partial_iU\,\overline{\partial_jU})
  -\delta_{ij}(|\nabla U|^2-k^2|U|^2).
\tag{4.1}
\]
Then \(T\in L^1_c\), \(\operatorname{div}T\) is supported on \(\partial G\),
and, with
\[
 H=E_\parallel-E_\perp+k^2M,\qquad
 \langle\tau_e,\eta\rangle
 =\langle e\cdot\operatorname{div}T,\eta(e\cdot x)\rangle,
\]
one has
\[
 \boxed{H'=\tau_e.}
\tag{4.2}
\]
Under the optional smoothness of (2.4), \(g=\partial_{\nu_G}u\) gives
\[
\begin{split}
 \operatorname{div}T
  &=-|g|^2\nu_G\,\mathcal H^2\!\lfloor_{\partial G},\\
 \langle\tau_e,\eta\rangle
  &=-\int_{\partial G}|g|^2(e\cdot\nu_G)
        \eta(e\cdot x)\,d\mathcal H^2 .
\end{split}
\tag{4.3}
\]
Flat caps can create atoms and curved walls densities. The linear source
\(F\) retains the phase of \(g\), its work vanishes in (3.4), while the
surviving traction depends only on \(|g|^2\). The scalar system therefore
erases the MATH-001 D1 phase information.

## 5. Active parameters, gauge, and backflow

The \(H^1(\mathbb R;L^2(e^\perp))\) representative makes \(M\) continuous.
Interior analyticity and unique continuation show that
\[
 Z=\{t\in I_G:M(t)=0\}
\]
has no accumulation point in \(I_G\); otherwise accumulating complete zero
slices in an interior cylinder force \(u=0\). Hence
\(A_u=I_G\setminus Z\), \(Z\) is locally finite, and
\(M'(t_0)=Q(t_0)=0\) on \(Z\).

For \(V=e^{-ikt}U\), set
\[
 P=\int\overline V\,\partial_tV,\qquad
 E_\parallel^V=\int|\partial_tV|^2.
\]
Then
\[
\begin{aligned}
 P&=Q-ikM=\tfrac12M'-ikM,\\
 E_\parallel^V&=E_\parallel+k^2M,\\
 P'+2ikP&=E_\parallel^V+E_\perp,\\
 \tfrac12M''+2k^2M&=E_\parallel^V+E_\perp,\\
 \operatorname{Im}P&=-kM.
\end{aligned}
\tag{5.1}
\]
The last line is gauged slice backflow and remains equivalent to B1.

For \(u=p+s\), \(p=e^{ikt}\), and \(A_G(t)=|G_t|\), zero
incident-direction current expands to
\[
 \boxed{\int_{G_t}\operatorname{Im}\!
  \left(\overline p\,\partial_es+ik\overline s\,p
       +\overline s\,\partial_es\right)d\mathcal H^2=-kA_G(t)}
\tag{5.2}
\]
for a.e. active slice. This uses only \(s=u-p\); it does not inject outgoing
radiation or the physical equation for \(q_D\).

## 6. Sharp inequalities and equality cases

On \(A_u\), Cauchy--Schwarz and transverse Poincare give
\[
 E_\parallel\ge\frac{(M')^2}{4M},\qquad
 E_\perp\ge\lambda_1(G_t)M.
\tag{6.1}
\]
The first equality holds exactly when
\(\partial_tU=a(t)U\), \(a(t)\in\mathbb R\); the second holds in the lowest
slice eigenspace. For \(\rho=\sqrt M\),
\[
\begin{split}
 \rho\rho''&=(E_\parallel-|\rho'|^2)+E_\perp-k^2\rho^2,\\
 \rho''&\ge(\lambda_1(G_t)-k^2)\rho.
\end{split}
\tag{6.2}
\]
Equality on an interval forces a separable profile \(U(t,y)=c(t)\phi(y)\),
up to null/capacity qualifications. If an active component \(J\) has length
\(L\), then
\[
 \int_J|\rho'|^2+\int_J\lambda_1(G_t)\rho^2
 \le k^2\int_J\rho^2,
\quad
 \frac{\pi^2}{L^2}+\operatorname*{ess\,inf}_J\lambda_1(G_t)\le k^2.
\tag{6.3}
\]
Thus \(L\ge\pi/k\). For any \(y_0\in e^\perp\), define the transverse second
moment
\[
 I_{y_0}(t)=\int_{e^\perp}|y-y_0|^2|U(t,y)|^2\,dy.
\]
Faber--Krahn and the two-dimensional Heisenberg inequality supply the further
standard necessary conditions
\[
 \lambda_1(G_t)\ge\frac{\pi j_{0,1}^2}{|G_t|},
\qquad E_\perp I_{y_0}\ge M^2.
\tag{6.4}
\]
but their unknown slice geometry/variance prevents closure.

The maximal scalar system is
\[
\boxed{\begin{aligned}
 M'&=2Q,\\
 Q'&=E_\parallel+E_\perp-k^2M,\\
 H&=E_\parallel-E_\perp+k^2M,\\
 H'&=\tau_e.
\end{aligned}}
\tag{6.5}
\]
Neither traction nor the two energy defects is determined by \((M,Q)\).
Also \(\int Q'=0\), so a nonzero compact pocket makes \(Q'\) take both signs:
there is no universal convexity or concavity.

## 7. Exact model tests

### Separable cylinder

If \(-\Delta_\perp\phi=\lambda\phi\), \(\|\phi\|_2=1\),
\(\mu=n\pi/L\), and \(\lambda+\mu^2=k^2\), then
\[
 u=A\sin(\mu t)\phi(y)
\]
on \((0,L)\times\Omega\) has
\[
\begin{aligned}
 M&=|A|^2\sin^2(\mu t),&
 Q&=|A|^2\mu\sin(\mu t)\cos(\mu t),\\
 Q'&=|A|^2\mu^2\cos(2\mu t),&
 H&=|A|^2\mu^2\mathbf1_{(0,L)}.
\end{aligned}
\tag{7.1}
\]
Thus \(H'=|A|^2\mu^2(\delta_0-\delta_L)\), exactly the cap traction.
Different \(\mu\) give the same midpoint \((M,Q,k)\) but different \(Q'\);
for \(n\ge2\), internal complete nodal slices occur.

### Radial ball

For \(G=B_{\pi/k}\), \(u(x)=j_0(k|x|)\),
\[
 M(t)=2\pi\int_{|t|}^{\pi/k}|j_0(kr)|^2r\,dr,\qquad
 Q(t)=-\pi t|j_0(k|t|)|^2.
\tag{7.2}
\]
Here \(M''(0)<0\) while \(M''>0\) near both caps. With
\(g=u_r(\pi/k)\),
\[
 \tau_e(t)=-2\pi|g|^2t\,\mathbf1_{(-\pi/k,\pi/k)},\quad
 H(t)=\pi|g|^2((\pi/k)^2-t^2)\mathbf1_{(-\pi/k,\pi/k)}.
\tag{7.3}
\]
Dropping traction falsely predicts constant \(H\).

### Phase-twisting ball and torus

For \(l\ge|m|\ge1\), a zero \(\alpha_{l,n}\) of \(j_l\), and
\[
 u_0=j_l(k|x|)Y_l^m(\widehat x),\qquad
 G=B_{\alpha_{l,n}/k},
\tag{7.4}
\]
oriented along \(d\), the current is azimuthal and
\(J[u_0]\cdot d=0\), while
\[
 \partial_\nu u_0=k j_l'(\alpha_{l,n})Y_l^m
\]
has phase \(e^{im\varphi}\) on regular wall patches. A scaled smooth solid
torus with angular eigenmode \(e^{im\varphi}\psi_m(\rho,z)\) has the same
properties. Both pass B1, D1, the slab test, and every Lane A equation.

Neither has coefficient-one physical provenance. If a physical \(u_D\)
equalled the entire ball field on an open exterior set, unique continuation
would make \(u_0-p_d\) an entire outgoing field, hence zero, contradicting the
nodal wall. These are route-separation models, not physical pockets and not
counterexamples to UA-GLOBAL-001.

## 8. Disposition

The Lane-A-only implication
\[
 \text{B1 + slice evolution + slab/backflow + D1}
 \Longrightarrow G=\varnothing
\]
is refuted. The first surviving arrow is
\[
\boxed{\begin{gathered}
 u_D=p_d-S_{\partial D}q_D,\quad
 V_{\partial D}q_D=p_d|_{\partial D}\\
 \Longrightarrow\text{ a non-tautological sign, coercivity, or analytic
 restriction on }F\text{ or }\tau_e
 \Longrightarrow\text{ closure for }M .
\end{gathered}}
\tag{8.1}
\]
Lane A supplies no map from \(q_D\) on the obstacle wall to \(F\) or
\(\tau_e\) on the artificial pocket wall.

`ADVERSARIAL_VERIFIER = ACCEPT` for the scoped derivation.

`ADVERSARIAL_VERIFIER = REJECT` for a claim that it proves \(G=\varnothing\)
or constructs a physical pocket.
