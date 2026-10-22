# MATH-002 master derivation

## 0. Authority, frozen target, and isolation protocol

`TASK_ID = MATH-002-RADON-CROSSWALL`

`TASK_CLASS = discovery`

`DEVICE = B`

`MODEL = Sol`

`REASONING_LEVEL = ULTRA`

`RETHLAS_REQUIRED = FALSE`

Fix \(k>0\), \(d\in S^2\), a smooth sound-soft obstacle \(D\), connected
exterior \(X_D\), and
\[
\begin{gathered}
p(x)=e^{ikd\cdot x},\qquad
u=p+u^s=p-S_{\partial D}q,\\
q=\partial_{\nu_D}u,\qquad
V_{\partial D}q=p|_{\partial D},
\end{gathered}
\tag{0.1}
\]
where \(\nu_D\) points from \(D\) into \(X_D\) and \(u^s\) is outgoing.
Assume hypothetically that a bounded connected open \(G\subset X_D\)
satisfies
\[
0\ne u|_G\in H^1_0(G).
\tag{0.2}
\]
MATH-001 D1 (wall-phase variation) is the only inherited new theorem.
MATH-001 B1 (zero current flux on a.e. affine slice) is an explicit
corollary of frozen ROUND009 (7.52), not a new theorem.

Lanes A--D were run as isolated first reports. Each received only the frozen
problem, repository governance, Issue #10, and the proof-harness protocol.
None read another lane's conclusions before returning its report. Lane E was
audited separately against primary sources. Only after all reports were fixed
were they compared in this document.

## 1. Statement and source audit

Use
\[
\Phi_k^+(z)=\frac{e^{ik|z|}}{4\pi|z|},\qquad
w=S_{\partial D}q,\qquad u=p-w.
\]
With \(\mu_q=q\,dS_{\partial D}\),
\[
(\Delta+k^2)w=-\mu_q
\quad\hbox{in }\mathcal S'(\mathbb R^3).
\tag{1.1}
\]
This global identity retains the obstacle source; it is not analytic
continuation of the exterior field through \(\partial D\).

Let
\[
\chi=\mathbf1_G,\qquad U=E_0(u|_G)=\chi(p-w)\in H^1_c(\mathbb R^3),
\qquad T_G=(\Delta+k^2)U.
\tag{1.2}
\]
Then \(T_G\in H^{-1}_c\), \(\operatorname{supp}T_G\subset\partial G\), and
\[
(k^2-|\xi|^2)\widehat U(\xi)=\widehat T_G(\xi).
\tag{1.3}
\]
It is invalid to replace (1.3) by a homogeneous global Helmholtz equation.
The \(H^1_0\) zero extension gives the exact a.e. chain rule
\[
\nabla U=\chi\nabla u,\qquad
J[U]=\chi J[u]=:K\in L^1_c(\mathbb R^3;\mathbb R^3).
\tag{1.4}
\]
No product involving a distributional \(\nabla\chi\) is formed.

Weak Helmholtz testing with a real multiplier proves
\[
\operatorname{div}K=0\quad\hbox{in }\mathcal D'(\mathbb R^3).
\tag{1.5}
\]
All subsequent slice and transform identities must be tested for whether they
add information to (1.5).

## 2. Proof-plan ledger

Four genuinely different plans were pursued.

1. **Slice evolution and stress closure.** Derive \(M,Q,E_\parallel,E_\perp\)
   from the zero extension, retain all wall sources, and seek convexity or an
   autonomous ODE. Result: the source work cancels, but an independent
   phase-blind wall traction remains. No closure.

2. **Radon/Fourier-slice support separation.** Substitute (0.1) into B1 and
   compare the singleton incoming atom with outgoing analytic data. Result:
   the complete transform is equivalent to (1.5), and the unknown compact
   cutoff turns the atom into an entire function. No support separation.

3. **Quantitative null-current geometry plus physical estimates.** Compute
   the exact distance of the incident Cauchy jet from the zero-flux cone, then
   add single-layer, spectral, container, or far-field estimates. Result:
   sharp conditional exclusions C1--C5, all explicit corollaries; no
   unconditional global closure.

4. **Exact countermodel and route separation.** Search for exact
   obstacle/pocket configurations satisfying all structural identities while
   relaxing only singleton incidence. Result: a complex spherical-harmonic
   ball-annulus construction, proving that the current/Radon/homogeneous
   cross-wall mechanism does not itself encode coefficient-one provenance.

The adversarial phase then attacked the first false line in each failed plan,
checked equality models, compared cited primary theorems, and enforced the
Issue's novelty vocabulary.

## 3. Lane A — exact slice evolution

Put \(t=d\cdot x\), \(x=td+y\), and define
\[
\begin{aligned}
M(t)&=\int_{d^\perp}|U|^2\,dy,&
Q(t)&=\int_{d^\perp}\overline U\,\partial_tU\,dy,\\
E_\parallel(t)&=\int_{d^\perp}|\partial_tU|^2\,dy,&
E_\perp(t)&=\int_{d^\perp}|\nabla_\perp U|^2\,dy .
\end{aligned}
\tag{3.1}
\]
Fubini/coarea and \(H^1_0\) approximation justify these for a.e. \(t\), with
\(U(t,\cdot)\in H^1_0(G_t)\). The Hilbert-space chain rule and the admissible
test \(\eta(t)u\) give
\[
\boxed{
M'=2\operatorname{Re}Q,\qquad
Q'=E_\parallel+E_\perp-k^2M,\qquad
\operatorname{Im}Q=0.}
\tag{3.2}
\]
Thus
\[
M''=2(E_\parallel+E_\perp-k^2M).
\tag{3.3}
\]

The full linear equation is
\[
\partial_t^2U+\Delta_\perp U+k^2U=T_G.
\tag{3.4}
\]
Its source work
\[
\langle b_U,\eta\rangle=\langle T_G,\eta\overline U\rangle
\]
vanishes because \(\eta u\in H^1_0(G)\). This does not mean \(T_G=0\).
The separate Helmholtz stress tensor \(T\) instead gives
\[
H'= \tau_d,\qquad H=E_\parallel-E_\perp+k^2M.
\tag{3.5}
\]
On a smooth wall,
\[
\langle\tau_d,\eta\rangle
=-\int_{\partial G}|\partial_{\nu_G}u|^2(d\cdot\nu_G)
\eta(d\cdot x)\,dS.
\tag{3.6}
\]
This unknown source discards the Neumann phase controlled by D1.

On the field-active set,
\[
E_\parallel\ge\frac{(M')^2}{4M},\qquad
E_\perp\ge\lambda_1(G_t)M,
\tag{3.7}
\]
with simultaneous equality only for a separable slice profile. For
\(\rho=\sqrt M\),
\[
\rho''\ge(\lambda_1(G_t)-k^2)\rho.
\tag{3.8}
\]
This recovers standard Poincare/slab restrictions but introduces unknown
slice geometry. Exact separable cylinders show the cap atoms in (3.5) and
disprove autonomous closure. A radial ball makes \(M''\) change sign.
Complex spherical and toroidal modes satisfy B1 and D1-type phase twisting
simultaneously. Lane A therefore yields neither monotonicity nor a
contradiction.

## 4. Lane B — exact affine Radon system

For \(e\in S^2\), \(\alpha=e\cdot d\), direct expansion gives
\[
\boxed{
e\cdot J[u]
=k\alpha-\operatorname{Im}(\overline p\,\partial_e w)
-k\alpha\operatorname{Re}(\overline w p)
+\operatorname{Im}(\overline w\,\partial_e w).}
\tag{4.1}
\]
Every sign checks pointwise on a regular pocket wall where \(w=p\).
Let \(R_e\) denote the hyperplane Radon transform and set
\[
\begin{aligned}
A_e&=R_e\chi,&
B_e&=R_e(\chi\overline p\,\partial_e w),\\
C_e&=R_e(\chi\overline w p),&
H_e&=R_e(\chi\overline w\,\partial_e w).
\end{aligned}
\]
Coarea applied to (1.5) yields the exact a.e. identity
\[
\boxed{
k\alpha A_e-\operatorname{Im}B_e
-k\alpha\operatorname{Re}C_e+\operatorname{Im}H_e=0.}
\tag{4.2}
\]
This separates the plane, two cross, scattered-current, \(q\), and unknown
\(\chi\) terms without crossing either source wall.

For \(\mathcal F_tg(\sigma)=\int e^{-i\sigma t}g(t)\,dt\),
\[
\mathcal F_t(R_ef)(\sigma)=\widehat f(\sigma e).
\tag{4.3}
\]
Because transformed real/imaginary parts require
\(Z^\#(\sigma)=\overline{Z(-\sigma)}\), the exact transformed equation is
\[
\boxed{\begin{aligned}
0={}&k\alpha\widehat\chi(\sigma e)
-\frac{\mathsf B_e-\mathsf B_e^\#}{2i}
-\frac{k\alpha}{2}(\mathsf C_e+\mathsf C_e^\#)
+\frac{\mathsf H_e-\mathsf H_e^\#}{2i}.
\end{aligned}}
\tag{4.4}
\]
The three forms \(\mathsf B,\mathsf C,\mathsf H\) are written explicitly as
single and double integrals in \(q,\overline q\) in the Lane B report.
Their changes of order are justified even when \(G\) approaches \(\partial D\):
the single-layer gradient has only a locally integrable logarithmic bound
after surface integration.

### Exact strength test

For every \(K\in L^1_c(\mathbb R^3;\mathbb R^3)\),
\[
\boxed{
\operatorname{div}K=0
\Longleftrightarrow
R_e(e\cdot K)=0\ \forall e
\Longleftrightarrow
e\cdot\widehat K(\sigma e)=0\ \forall(e,\sigma).}
\tag{4.5}
\]
The forward directions are coarea and (4.3). Conversely, for
\(\xi\ne0\), take \(e=\xi/|\xi|\), \(\sigma=|\xi|\), obtaining
\(\xi\cdot\widehat K(\xi)=0\); the zero frequency is automatic. Hence (4.2)
and (4.4), taken in all directions, are exactly (1.5).

### Singleton atom audit

The incidence is never replaced:
\[
p(x)=\int_{S^2}e^{ik\theta\cdot x}\,d\delta_d(\theta),\qquad
\widehat p=(2\pi)^3\delta_{kd}.
\tag{4.6}
\]
But localization gives
\[
\widehat{\chi p}(\xi)=\widehat\chi(\xi-kd),\qquad
\widehat{\chi J[p]}(\xi)=kd\,\widehat\chi(\xi).
\tag{4.7}
\]
Since \(\chi\) is compactly supported, these and all localized cross/current
terms in (4.4) are entire functions. Comparing the uncut point atom with the
analytic far-field density after dropping \(\chi\) would change the equation.
There is no uncancellable atom in the localized quadratic identity.

## 5. Lane C — strongest quantitative consequences

On an active incident slice \(S_t\), let
\[
q_t=k^{-1}\partial_du,\qquad
P_\pm=(u\mp iq_t)/\sqrt2.
\]
B1 is exactly \(\|P_+\|=\|P_-\|\). The incident jet becomes
\((\sqrt2p,0)\). Minimizing its squared Hilbert-space distance to this cone
gives the sharp corollary
\[
\boxed{\int_{S_t}(|u^s|^2+k^{-2}|\partial_du^s|^2)
\ge\mathcal H^2(S_t).}
\tag{5.1}
\]
The equality set is completely described in Lane C, and a standing wave
shows the constant is optimal.

Integration and the frozen physical multiplicity bound give
\[
|G|\le E_d(u^s;G),\qquad
E_d(u^s;G)>\frac{8\pi^4}{3k^3}.
\tag{5.2}
\]
For \(D\subset\overline{B_a(c)}\), \(Q=\|q\|_1\),
\(\beta=kQ/(4\pi)\), the elementary single-layer estimates
\[
|u^s(x)|\le\frac{Q}{4\pi\rho},\qquad
k^{-1}|\partial_du^s(x)|\le
\frac{Q}{4\pi\rho}\sqrt{1+(k\rho)^{-2}},
\quad \rho=|x-c|-a,
\tag{5.3}
\]
combine with (5.1). Solving the resulting quadratic in \((k\rho)^2\) gives
\[
\boxed{
G\subset\{|d\cdot(x-c)|\le a+\zeta(\beta)/k\},\quad
\zeta(\beta)=
(\beta^2+\beta\sqrt{\beta^2+1})^{1/2}.}
\tag{5.4}
\]
Thus \(ka+\zeta(\beta)\le\pi/2\) excludes a pocket. All-direction versions
give an explicit volume enclosure. In a known exterior annulus, the exact
spherical-harmonic expansion gives a weighted far-field norm equal to local
\(H^1_k\) energy, hence another exact exclusion.

These are useful explicit corollaries C1--C5. They do not prove the target:
high outgoing multipoles disprove any unrestricted local-energy estimate from
the ordinary \(L^2\) far-field norm, and the radiation map has compact and
nonradiating directions. By the explicit Issue rule, no corollary of B1 is
promoted to a new theorem.

## 6. Lane D — exact route countermodel

Choose \(\ell\ge1\), \(1\le|m|\le\ell\), consecutive positive zeros
\(\alpha<\beta\) of \(j_\ell\), and define
\[
D=B_{\alpha/k},\qquad
G=\{\alpha/k<|x|<\beta/k\},\qquad
h=j_\ell(k|x|)Y_\ell^m(\widehat x).
\tag{6.1}
\]
The plane-wave expansion gives the exact Herglotz incidence
\[
h(x)=\int_{S^2}e^{ikx\cdot\omega}
(4\pi i^\ell)^{-1}Y_\ell^m(\omega)\,dS(\omega).
\tag{6.2}
\]
Take total field \(h\) and scattered field zero. This is an exact smooth
sound-soft direct problem, \(X_D\) is connected, and
\[
0\ne h|_G\in H^1_0(G).
\tag{6.3}
\]
With \(q=k j_\ell'(\alpha)Y_\ell^m\),
\[
S_{\partial D}q=0\quad\hbox{in }X_D,\qquad V_{\partial D}q=0,
\tag{6.4}
\]
so the generalized affine cross-wall system holds exactly. Its azimuthal
current has all affine slice fluxes zero, while its wall Neumann phase varies
as \(e^{im\varphi}\). It satisfies every source-aware current, Radon, slice,
and D1-type structural test.

The construction relaxes target hypothesis (4.6): (6.2) is an \(L^2\)
angular density, not coefficient-one \(\delta_d\). Consequently it also does
not satisfy the frozen affine equations
\[
V_{\partial D}q=p_d|_{\partial D}\ne0,\qquad
u=p_d-S_{\partial D}q.
\tag{6.4a}
\]
It instead satisfies their generalized-incidence homogeneous analogue
(6.4). Therefore this is not a physical pocket for the target. It is an exact
countermodel only to the claim that the Radon/current plus homogeneous
Fredholm-kernel subroute forces a pocket to vanish; a singleton-aware affine
range argument remains open.

The pocket zero extension also gives the standard exact nonradiating source
\[
\widehat\mu=(k^2-|\xi|^2)\widehat U,\qquad
\Phi_k^+*\mu=-U,
\tag{6.5}
\]
confirming that on-shell or slice annihilation alone cannot imply \(U=0\).
Attempts with the exact plane wave on a ball, a source on \(\partial G\), or
analytic continuation across that source wall all fail the audited physical
gates. No coefficient-one physical pocket was constructed.

## 7. Lane E — primary-source audit

The source map checks primary full text for vector-field Radon inversion,
positive supersolution/slab identities, quantitative nonradiating-source
exclusions, surface-source characterizations, Huygens boundary systems, local
fixed-angle uniqueness, polyhedral uniqueness, and almost-sure one-column
uniqueness. The vector-Radon source directly contains vanishing of the
unweighted normal hyperplane transform for smooth decaying solenoidal fields;
its richer reconstruction requires weighted or complementary hyperplane data.
The other located results require known
geometric enclosures, volume/curvature regularity, local/polyhedral structure,
randomized parameters, or homogeneous source characterizations. None proves
the deterministic affine singleton implication here.

The two claimed unrestricted global proofs remain unusable at their exact
audited false lines: an unjustified real-phase choice for a complex
eigenfunction and continuation of a layer potential through its source wall.
No campaign claim relies on a search snippet or an inaccessible abstract.

## 8. Hostile synthesis and classification

The synthesis asks three independent questions.

1. **Did a stronger transform constraint appear?** No. Equation (4.5) is an
   equivalence theorem and (4.7) removes the proposed atomic separation.

2. **Did the evolution equations close?** No. Equation (3.5) contains an
   unknown phase-blind wall distribution; exact models realize both signs and
   every equality regime.

3. **Did physical estimates close a nontrivial class?** Yes, conditionally:
   C1--C5 give sharp data-dependent exclusions. But each is an explicit
   corollary of B1 plus frozen or elementary estimates and therefore cannot
   justify `NEW_SCOPED_THEOREM_WITH_EXACT_BLOCKER`.

Issue #10 permits a route-refuted outcome when the proposed transform reduces
to frozen current conservation. Equations (4.5)--(4.7) prove that reduction,
and countermodel (6.1) tests the accompanying homogeneous Fredholm-kernel
subroute exactly. We therefore select the route-refuted vocabulary in that
narrow sense. The selection does not refute a singleton-aware affine
range/coercivity argument. Accordingly,
\[
\boxed{\text{FINAL_OUTCOME =
RADON_CROSSWALL_ROUTE_REFUTED_BY_EXACT_COUNTERMODEL}.}
\tag{8.1}
\]
This is a route classification, not a counterexample to UA-GLOBAL-001.

## 9. First unsupported implication

The exact first open arrow is
\[
\boxed{\begin{gathered}
V_{\partial D}q=p|_{\partial D},\quad
u=p-S_{\partial D}q,\quad
0\ne u|_G\in H^1_0(G),\\
\text{Radon cancellation + physical backflow/slab + D1 phase twisting}\\
\Longrightarrow
\text{a coefficient-one affine range exclusion or a radiation-aware
coercive upper bound}\\
\Longrightarrow G=\varnothing .
\end{gathered}}
\tag{9.1}
\]
The missing input must survive multiplication by unknown \(\chi\), control
the artificial pocket-wall source or traction from \(q\), and exclude the
simultaneous affine traces
\[
V_{\partial D}q=p|_{\partial D},\qquad
\gamma_{\partial G}S_{\partial D}q=p|_{\partial G}
\tag{9.2}
\]
without using a homogeneous Fredholm kernel to decide an affine range.

`NEW_THEOREMS = NONE`

`FIRST_UNPROVED_IMPLICATION = equation (9.1)`

`RETHLAS_REQUIRED_NEXT = FALSE`

`TERMINAL_UNIQUENESS_PROVED = FALSE`

`TERMINAL_COUNTEREXAMPLE_CONSTRUCTED = FALSE`
