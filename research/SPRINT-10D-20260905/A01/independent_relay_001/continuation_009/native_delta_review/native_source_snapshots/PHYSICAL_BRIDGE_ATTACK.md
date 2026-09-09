# Compact nodal sheets versus the prescribed incoming plane wave

Problem: `relay001/continuation_009`. Branch: `physical_bridge_attack`.
RH_MODE = RETHLAS_ONLY. Requested mathematical role: gpt-6-astra / ultra; this is not independent runtime attestation.

History visibility: native `AGENTS.md`, the current problem file, fresh `INITIAL_JUDGMENT.md`, local skill instructions, fresh public sources, and subsequent messages from the current lead. No previous proof or another lane's output was read. This report owns only its named file and its own source/log subdirectories. It changes no canonical state.

The fixed target is coefficient-one incidence `exp(ik x·d)` at the given k>0 and d∈S² for arbitrary bounded smooth sound-soft obstacles with connected exteriors. The results below do not resolve either target alternative. They test a proposed bridge from complex Dirichlet eigenfunctions to physical scattering ambiguity.

## 1. Exact auxiliary example with compact common zero sheets

### Statement and hypotheses

Fix k>0. Write r=|x| and

\[
j_1(t)=\frac{\sin t-t\cos t}{t^2},\qquad
w(x)=j_1(kr)\frac{x_1+i x_2}{r},
\]

with the analytic extension at r=0. There are infinitely many radii R_n>0 such that w vanishes on the complete sphere r=R_n. On each ball B_(R_n), and on each shell between two such radii, its real and imaginary parts are independent real Dirichlet eigenfunctions at eigenvalue k². Its conserved current is nonzero away from its nodal axis and radial zeros.

### Proof

Let j_0(t)=sin(t)/t, extended at zero. Its even power series makes x↦j_0(k|x|) an entire real-analytic function, and direct differentiation gives `(Δ+k²)j_0(kr)=0`. Since j_0'=-j_1,

\[
w=-\frac1k(\partial_{x_1}+i\partial_{x_2})j_0(kr).
\]

Thus w is entire and solves the Helmholtz equation. In particular,

\[
w(x)=\frac{k}{3}(x_1+i x_2)+O(|x|^3)
\]

near zero. The positive roots of sin(t)-t cos(t)=0 are simple. Indeed the derivative of this numerator is t sin(t), and a positive root cannot have sin(t)=0. For each integer n≥1 there is exactly one root t_n in `(nπ,nπ+π/2)`: tan(t)-t starts negative there, tends to +∞ at the right endpoint, and has derivative tan²(t)>0 in the interior. Set R_n=t_n/k. Then w=0 on r=R_n.

Its real and imaginary parts are respectively `f(r)x_1` and `f(r)x_2`, where f(r)=j_1(kr)/r. Neither is zero identically on the indicated balls or shells, and no nonzero real linear combination vanishes there. Smooth zero boundary values put both in H¹₀ of each ball/shell. This proves the eigenfunction claims.

Writing `J=Im(conjugate(w)∇w)` gives exactly

\[
J(x)=f(r)^2(-x_2,x_1,0).
\]

The terms differentiating f contribute only real numbers to `conjugate(w)∇w`. The rotation field `(-x_2,x_1,0)` has zero divergence and is orthogonal to ∇f². Hence div J=0. It is tangent to every concentric sphere and vanishes on each nodal sphere, yet is nonzero where f≠0 and `(x_1,x_2)≠(0,0)`.

Every nonzero real phase projection `Re(e^{-iα}w)=f(r)(x_1 cos α+x_2 sin α)` changes sign on each shell. The nonzero set of each shell is the shell with its axial segment removed. A circle about the axis has phase winding one. Thus the example also survives the lead's fresh necessary winding condition.

### Exact auxiliary scattering interpretation

Direct integration gives

\[
\int_{S^2}e^{ikx\cdot\omega}\,d\omega=4\pi j_0(kr).
\]

Differentiating yields

\[
w(x)=\frac1{4\pi i}\int_{S^2}
 (\omega_1+i\omega_2)e^{ikx\cdot\omega}\,d\omega.
\]

So w is a Herglotz incident field with the smooth density `g(ω)=(ω_1+iω_2)/(4πi)`. With this auxiliary incident field, every ball B_(R_n) has the solution total field w and scattered field zero. Consequently any two such balls have exactly equal zero far fields for this auxiliary illumination. The balls are distinct bounded real-analytic obstacles with connected exteriors.

This is **not** a counterexample to the requested problem: the incident field is not the prescribed plane wave. The example proves that multiplicity, two compact common zero boundaries, sign-changing real projections, phase winding, and current conservation do not by themselves supply the physical bridge.

### Immediate obstruction to the prescribed illumination

The explicit formula gives w=O(1/r) uniformly as r→∞. Any outgoing Helmholtz scattered field of a compact obstacle in three dimensions is O(1/r). If w=p_d+s with outgoing s outside a sufficiently large ball, then `p_d=w-s=O(1/r)`, contradicting |p_d|=1. Adding any further outgoing correction to w does not remove this contradiction.

This last argument uses only the standard outgoing far-field asymptotic. The next section gives a mode-by-mode obstruction that does not require uniform decay of a general Herglotz wave.

## 2. Exact incoming-coefficient obstruction

### Definitions and source boundary

Let `{Y_lm : l≥0, -l≤m≤l}` be any orthonormal complex spherical-harmonic basis of L²(S²), with surface measure dω of total mass 4π. Thus `-Δ_(S²)Y_lm=l(l+1)Y_lm`. Let j_l,y_l be the real spherical Bessel functions, and set

\[
h_l^{(1)}=j_l+i y_l,\qquad h_l^{(2)}=j_l-i y_l.
\]

For fixed l and real t→+∞, h_l^(1) is a nonzero constant times e^(it)/t to leading order, while h_l^(2) is a nonzero constant times e^(-it)/t. The superscripts refer to outgoing and incoming solutions for the Sommerfeld sign `(∂_r-ik)s=o(1/r)` used in the problem.

The complete imported expansion and addition identity are

\[
e^{ikr\theta\cdot d}
=4\pi\sum_{l=0}^\infty\sum_{m=-l}^l
i^l j_l(kr)Y_{lm}(\theta)\overline{Y_{lm}(d)},
\qquad
\sum_{m=-l}^l|Y_{lm}(d)|^2=\frac{2l+1}{4\pi}.
\]

They hold for real k≥0, r≥0, and θ,d∈S², with convergence on compact sets and the indicated orthonormal normalization. Source: `paper_id=Mehrem2011_plane_wave`, R. Mehrem, *The Plane Wave Expansion, Infinite Integrals and Identities involving Spherical Bessel Functions*, `arXiv id=0909.0494v4`, `theorem_id=equations (2.1)-(2.6)`, [primary paper](https://arxiv.org/abs/0909.0494). Section 2 gives the normalization and derives the integral representation using orthogonality; it treats the Rayleigh expansion itself as a standard identity. The complete relevant integral representation is

\[
j_l(t)=\frac{(-i)^l}{2}\int_{-1}^1e^{its}P_l(s)\,ds.
\]

The expansion is also stated as [DLMF 10.60.7](https://dlmf.nist.gov/10.60#E7). The special-function definitions, explicit formulas and limiting forms are checked against DLMF 10.49, 10.50 and 10.52. These are identities for the scalar Helmholtz equation; no nuclear-scattering, elastic, vector-field or different-incidence theorem is imported.

### Lemma: fixed incoming sequence

Suppose W solves `(Δ+k²)W=0` for |x|>R and W=p_d+s there, where s satisfies the outgoing Sommerfeld condition. For each l,m define

\[
W_{lm}(r)=\int_{S^2}W(r\theta)\overline{Y_{lm}(\theta)}\,d\theta.
\]

Its unique radial decomposition is

\[
W_{lm}(r)=\alpha_{lm}h_l^{(1)}(kr)
+\beta_{lm}h_l^{(2)}(kr),
\qquad
\beta_{lm}=2\pi i^l\overline{Y_{lm}(d)}.
\]

Consequently

\[
\sum_{m=-l}^l|\beta_{lm}|^2=\pi(2l+1),
\qquad \sum_{l,m}|\beta_{lm}|^2=\infty.
\]

### Proof

Integrating the Helmholtz equation against a spherical harmonic and using angular integration by parts gives

\[
W_{lm}''+\frac2rW_{lm}'
+\left(k^2-\frac{l(l+1)}{r^2}\right)W_{lm}=0.
\]

The two Hankel functions form a fundamental solution pair (equivalently their Wronskian is nonzero). Projecting the uniform Sommerfeld condition onto a fixed spherical harmonic shows that the scattered coefficient cannot contain h_l^(2): its contribution to `r(∂_r-ik)` has nonvanishing oscillatory modulus, whereas the h_l^(1) contribution tends to zero. The plane-wave expansion and `j_l=(h_l^(1)+h_l^(2))/2` now give β. The addition identity gives its norm at each l. Every assertion is about fixed angular projections; no termwise infinite far-zone asymptotic is used.

### Corollary: outgoing additions cannot repair L² incoming data

For g∈L²(S²), let

\[
H_g(x)=\int_{S^2}e^{ikx\cdot\omega}g(\omega)\,d\omega,
\qquad g_{lm}=\int_{S^2}g(\omega)\overline{Y_{lm}(\omega)}\,d\omega.
\]

If q and s are outgoing Helmholtz solutions outside a sufficiently large ball, there is no identity

\[
H_g+q=p_d+s
\]

throughout that exterior. Indeed the incoming coefficients on the left are `2π i^l g_lm`; Parseval makes them square summable. Those on the right have the divergent squared norm just calculated. This rules out every L²-Herglotz input, including every finite sum of regular spherical waves, as an exact replacement that can be repaired by outgoing corrections.

More quantitatively, matching the incoming coefficients through degree L requires `g_lm=conjugate(Y_lm(d))` for l≤L, hence

\[
\|g\|_{L^2(S^2)}^2\ge
\sum_{l=0}^L\frac{2l+1}{4\pi}
=\frac{(L+1)^2}{4\pi}.
\]

Thus exact finite-degree matching carries an amplitude cost that diverges with L. This is an exact norm bound, not a numerical observation or a claim that finite matching proves scattering equality.

### Scope limitation

An unknown physically admissible nodal-sheet continuation already has the non-square-summable plane-wave incoming sequence. The target does not assert that such a continuation must be an L²-Herglotz wave plus outgoing field. Proving that assertion from arbitrary compact nodal geometry would be a new and currently unsupported implication. The lemma therefore rejects a class of constructions; it does not prove uniqueness for arbitrary smooth obstacles.

## 3. Complete scoped theorem: two concentric zero spheres are impossible

### Statement

Let k>0, d∈S² and 0<a<b. There is no function

\[
U\in C^2(\{|x|>a\})\cap C(\{|x|\ge a\})
\]

solving `(Δ+k²)U=0`, with `U=exp(ik x·d)+s` for outgoing s in |x|>a, and with U=0 on both complete spheres |x|=a and |x|=b. The same conclusion holds for concentric spheres of arbitrary common center, without changing the coefficient-one incident field.

### Dependencies

Only angular integration by parts, elementary one-dimensional ODE uniqueness, the outgoing condition, and the four explicit formulas below are required. In particular, neither uniqueness of the full obstacle inverse problem nor a finite-mode approximation is a dependency.

### Proof

Define the exact axial moments

\[
M_0(r)=\frac1{4\pi}\int_{S^2}U(r\theta)\,d\theta,
\qquad
M_1(r)=\frac3{4\pi}\int_{S^2}U(r\theta)(\theta\cdot d)\,d\theta.
\]

Their incident parts are j_0(kr) and 3i j_1(kr), respectively. This follows directly from integrating `e^(ikr t)` on -1≤t≤1 and differentiating that integral, so no full series expansion is necessary here. Their scattered parts solve the l=0 and l=1 radial equations and are outgoing. Therefore

\[
M_0(r)=j_0(kr)+c_0h_0^{(1)}(kr),\qquad
M_1(r)=3i j_1(kr)+c_1h_1^{(1)}(kr).
\]

Both moments vanish at a and b. Eliminating c_l from these two homogeneous conditions (and using the nonzero incident prefactors 1 and 3i) forces

\[
F_l(x,y):=j_l(x)y_l(y)-y_l(x)j_l(y)=0,
\quad l=0,1,\qquad x=kb,\ y=ka.
\]

For t>0 the complete formulas are

\[
j_0(t)=\frac{\sin t}{t},\quad
y_0(t)=-\frac{\cos t}{t},\quad
j_1(t)=\frac{\sin t-t\cos t}{t^2},\quad
y_1(t)=-\frac{\cos t+t\sin t}{t^2}.
\]

Direct multiplication gives

\[
F_0(x,y)=-\frac{\sin(x-y)}{xy},
\]

\[
F_1(x,y)=
\frac{(x-y)\cos(x-y)-(1+xy)\sin(x-y)}{x^2y^2}.
\]

The first condition implies x-y=nπ for a positive integer n. The second then becomes

\[
F_1(x,y)=\frac{n\pi(-1)^n}{x^2y^2}\ne0,
\]

a contradiction.

For a common center c, set x=c+z. The incident field in z is `exp(ik c·d)exp(ik z·d)`. Both moment prefactors acquire the same nonzero constant `exp(ik c·d)`, which cancels in the determinant argument. The actual incident field in x remains exactly coefficient one. No scaling, altered direction, or changed far-field normalization is involved. ∎

### Implication and limitation

In particular, distinct concentric balls cannot be a target counterexample at the given k,d. This excludes the explicit spectral construction after imposing the real physical incoming data. The proof relies on complete spherical sections of a source-free region extending to infinity. It does not apply to two general surfaces, to intersecting obstacles, or to a shell where other obstacle pieces obstruct the full exterior radial sections.

## 4. Stress test of the current lead's phase-lift route

The lead communicated a new proposed lemma: if Ω is bounded, U∈H¹₀(Ω)∩C(closure Ω) solves Helmholtz, and the phase on a component V of `{U≠0}` has a real smooth lift θ, then that phase is constant. This branch independently checked the announced cutoff mechanism; no contrary example was found. Put ρ=|U|, so div(ρ²∇θ)=0 and `ρ²|∇θ|²≤|∇U|²`. For `η_ε=χ(ρ/ε)` supported in V, the support is compact in V: positive lower amplitude keeps it off both the zero set and ∂Ω. Moreover

\[
\int_V\rho^2|\nabla\eta_\varepsilon|^2
\le C\int_{0<\rho<2\varepsilon}|\nabla\rho|^2\longrightarrow0.
\]

Testing with `η_ε² T_M(θ)`, where T_M is bounded truncation, makes the cross term tend to zero by weighted Cauchy-Schwarz and finite phase energy. The remaining term is nonnegative and tends to the phase energy on `|θ|<M`. Letting M increase forces ∇θ=0. The explicit w in Section 1 avoids the lift hypothesis precisely by its axial winding.

The stronger implication “outgoing plane-wave structure forbids winding” is false without an obstacle boundary condition. In coordinates with d=e_3, fix R>0 and consider

\[
Z(x)=e^{ikz}-\frac{R}{r}e^{ik(r-R)},\qquad r=|x|>0.
\]

This is exactly coefficient-one plane-wave incidence plus an outgoing monopole. Its zero equations are

\[
r=R,\qquad kz=2\pi n,\quad n\in\mathbb Z.
\]

In particular r=R,z=0 is a zero ring. In transverse coordinates `(δr,δz)` there,

\[
\Re Z=\frac{\delta r}{R}+O(|\delta|^2),\qquad
\Im Z=k(\delta z-\delta r)+O(|\delta|^2).
\]

The transverse real Jacobian has determinant k/R≠0, so a sufficiently small linking loop has phase winding ±1. Rotation to the prescribed d is exact because Z is written as `exp(ikx·d)-R exp(ik(r-R))/r` before choosing coordinates. No incident amplitude is altered.

This countertest is still auxiliary: its zero set consists of the stated latitude circles and possible poles, not a smooth closed surface bounding a three-dimensional obstacle. It establishes that radiation by itself cannot provide the missing topological exclusion. It does not contradict the lead's bounded Dirichlet phase-lift lemma.

## 5. Search and reproducibility record

Skills used: local `obtain-immediate-conclusions`, `search-math-results`, and `construct-counterexamples`. Native memory was initialized under the exact problem id before reasoning; example, exact deductions, failed bridge and route state were appended under this branch id.

Native theorem search was called for (i) the two-sphere radial obstruction, (ii) Herglotz versus plane-wave incoming content, and (iii) the phase-lift lemma. The returned items were mostly related uniqueness or unrelated PDE statements. None was adopted as a black-box solution. Missing exact retrieval was not treated as falsity. The useful elementary spherical expansion was located in primary web literature and checked locally.

Fresh source files are in `data/relay001/continuation_009.refs/physical_bridge_attack/`:

- `0909.0494.pdf` and `0909.0494.txt`: R. Mehrem, arXiv:0909.0494v4; Section 2, equations (2.1)-(2.6), read with normalization and orthogonality derivation.
- `dlmf_10_49.html/.txt`, `dlmf_10_50.html/.txt`, `dlmf_10_52.html/.txt`, `dlmf_10_60.html/.txt`: direct NIST source pages.

No theorem of obstacle uniqueness is imported from these sources. The two-sphere theorem is proved directly above. Its identities can be reproduced by substitution and expansion; no numerical computation, root approximation, residual, or exact computational certificate is used.

For source extraction, the first script `logs/relay001/continuation_009/physical_bridge_attack/extract_sources.py` failed because the permitted installed Python lacks pypdf. That rejected script and failure log are preserved. Existing `pdftotext` then extracted the paper successfully; no installation was performed. Reproduce PDF extraction from the workspace root with:

```powershell
pdftotext -layout 'data/relay001/continuation_009.refs/physical_bridge_attack/0909.0494.pdf' 'data/relay001/continuation_009.refs/physical_bridge_attack/0909.0494.txt'
```

Reproduce HTML extraction using the installed permitted interpreter and `logs/relay001/continuation_009/physical_bridge_attack/extract_html.py`. Source extraction logs and checksums are in that same log directory.

No whole-problem verifier was called because this is a partial route investigation. The self-contained scoped theorem in Section 3 is available for the controller's separate fresh verification. This report is not an independent final audit or a verified original blueprint.

## 6. First failure and first unresolved implication

The first **false** line in the rejected construction is: “An outgoing correction can replace the incoming angular content of the compact-nodal eigenfunction by that of the coefficient-one plane wave.” Outgoing corrections preserve every incoming coefficient; Sections 1–2 give explicit counterevidence.

The one first **unresolved** arrow for the unrestricted target is:

> Given a shared physical total field with the exact plane-wave incoming coefficients and two distinct admissible smooth zero boundaries, derive a contradiction from the resulting bounded Dirichlet region and its compulsory phase winding, without assuming spherical geometry or L² incoming data.

The present work rejects concrete bridges and proves a restricted physical obstruction. It neither rules out every such shared field nor constructs one satisfying both original obstacle conditions.

Terminal verdict: CHECKPOINT
