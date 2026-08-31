# MATH-002-RADON-CROSSWALL result

## Decision

`FINAL_OUTCOME = RADON_CROSSWALL_ROUTE_REFUTED_BY_EXACT_COUNTERMODEL`

`UA_GLOBAL_001 = UNPROVED`

`EXACT_PHYSICAL_POCKET = NOT_CONSTRUCTED`

`NEW_THEOREMS = NONE`

`NEW_EXPLICIT_COROLLARIES = C1, C2, C3, C4, C5`

`TERMINAL_UNIQUENESS_PROVED = FALSE`

`TERMINAL_COUNTEREXAMPLE_CONSTRUCTED = FALSE`

`RETHLAS_REQUIRED_NEXT = FALSE`

`CANONICAL_CONTROL_WRITE = FORBIDDEN`

This outcome refutes the proposed Radon/current mechanism as a closing route.
It does **not** refute UA-GLOBAL-001. The exact countermodel fails precisely
the coefficient-one singleton-incidence gate and therefore is not a physical
counterexample to the frozen target.

## Why the route is refuted

Let
\[
 p=e^{ikd\cdot x},\qquad w=S_{\partial D}q_D,\qquad
 u_D=p-w,\qquad \chi=\mathbf1_G,\qquad K=\chi J[u_D].
\]
All wall and obstacle sources were retained. Lane B proves, for every compact
\(L^1\) vector field \(K\), the equivalence
\[
\operatorname{div}K=0
\Longleftrightarrow
R_e(e\cdot K)=0\ \text{for all }e
\Longleftrightarrow
e\cdot\widehat K(\sigma e)=0\ \text{for all }(e,\sigma).
\tag{R.1}
\]
Thus the complete all-direction Radon/Fourier-slice system is exactly frozen
current conservation in transform coordinates. It is not a stronger
constraint.

The coefficient-one plane wave is retained as the point angular spectrum
\(\delta_d\), but localization by the unknown pocket indicator gives
\[
\widehat{\chi p}(\xi)=\widehat\chi(\xi-kd),\qquad
\widehat{\chi J[p]}(\xi)=kd\,\widehat\chi(\xi).
\tag{R.2}
\]
These are ordinary entire functions, as are the localized cross and
scattered-current terms. Hence no uncancellable spectral atom remains in the
quadratic localized current equation.

Lane D supplies the exact route-separation countermodel. For consecutive
zeros \(\alpha<\beta\) of \(j_\ell\), with
\(\ell\ge1\) and \(1\le|m|\le\ell\),
\[
D=B_{\alpha/k},\quad
G=\{\alpha/k<|x|<\beta/k\},\quad
h=j_\ell(k|x|)Y_\ell^m(\widehat x).
\tag{R.3}
\]
This is an exact sound-soft problem with zero scattered field for the exact
Herglotz incidence
\[
h(x)=\int_{S^2}e^{ikx\cdot\omega}
(4\pi i^\ell)^{-1}Y_\ell^m(\omega)\,dS(\omega).
\tag{R.4}
\]
It has a nonzero \(H^1_0(G)\) pocket, satisfies the corresponding
generalized-incidence homogeneous kernel and pocket-wall equations, every
current/Radon/slice identity, and phase-twisting wall data. It does **not**
satisfy the frozen equations
\[
V_{\partial D}q=p_d|_{\partial D}\ne0,\qquad
u=p_d-S_{\partial D}q.
\tag{R.4a}
\]
Those equation mismatches and the unavailable plane-wave backflow/slab
properties all result from relaxing coefficient-one incidence in (R.4).
Therefore the countermodel refutes only the Radon/current plus homogeneous
Fredholm-kernel subroute. It does not refute a future singleton-aware affine
range argument.

## Explicit corollaries, not new theorems

The campaign derives five exact quantitative consequences. By the Issue's
classification rule, each remains a corollary of B1 plus frozen or elementary
estimates.

1. **C1: sharp slice scattered-jet cancellation.** For a.e. active
   incident slice \(S_t\),
   \[
   \int_{S_t}\left(|u_D^s|^2+
   k^{-2}|\partial_du_D^s|^2\right)d\mathcal H^2
   \ge\mathcal H^2(S_t),
   \tag{R.5}
   \]
   with optimal constant \(1\) among all slice jets satisfying B1 and an exact
   equality classification. The standing-wave equality model is non-outgoing;
   no physical equality attainer is claimed.

2. **C2: local energy and container exclusion.**
   \[
   |G|\le E_d(u_D^s;G),\qquad
   E_d(u_D^s;G)>\frac{8\pi^4}{3k^3}.
   \tag{R.6}
   \]
   A known container \(K\) with
   \(E_d(u_D^s;K)\le8\pi^4/(3k^3)\) contains no physical pocket.

3. **C3: explicit boundary-density slab.** If
   \(D\subset\overline{B_a(c)}\), \(Q=\|q_D\|_{L^1(\partial D)}\),
   \(\beta=kQ/(4\pi)\), and
   \[
   \zeta(\beta)=
   \left(\beta^2+\beta\sqrt{\beta^2+1}\right)^{1/2},
   \]
   then
   \[
   G\subset\{|d\cdot(x-c)|\le a+\zeta(\beta)/k\}.
   \tag{R.7}
   \]
   In particular \(ka+\zeta(\beta)\le\pi/2\) excludes a pocket.

4. **C4: all-direction enclosure.** Three all-direction B1 slices give the
   explicit volume enclosure and corresponding no-pocket condition in Lane C,
   with every constant stated there.

5. **C5: weighted far-field annulus exclusion.** In a known exterior annulus,
   a standard spherical-harmonic Parseval identity equates a weighted
   far-field norm with local \(H^1_k\) energy. Combining it with C2 excludes
   pockets when that energy is at most
   \(8\pi^4/(3k^3)\). No such conclusion follows from the unweighted
   \(L^2(S^2)\) far-field norm without a bandlimit or radiation margin.

## Slice evolution disposition

For \(U=E_0(u_D|_G)\) and \(F=(\Delta+k^2)U\),
\[
\partial_t^2U+\Delta_\perp U+k^2U=F.
\tag{R.8}
\]
Testing against the zero-trace field cancels source work and gives
\[
M'=2\operatorname{Re}Q,\qquad
Q'=E_\parallel+E_\perp-k^2M,\qquad
\operatorname{Im}Q=0.
\tag{R.9}
\]
But the stress balance retains
\[
H'=\tau_d,
\tag{R.10}
\]
where \(\tau_d\) is unknown pocket-wall traction and, on a smooth wall,
depends on \(|\partial_\nu u_D|^2\). It erases the phase information in
MATH-001 D1. Exact separable, ball, and toroidal fields satisfy the identities
while defeating convexity, monotonicity, or autonomous closure.

## First unproved implication

\[
\boxed{\begin{gathered}
V_{\partial D}q_D=p|_{\partial D},\qquad
u_D=p-S_{\partial D}q_D,\qquad
0\ne u_D|_G\in H^1_0(G),\\
\text{all localized Radon/current identities, physical backflow, slab
confinement, and D1 phase twisting}\\
\Longrightarrow
\text{a coefficient-one affine range exclusion or radiation-aware
coercive upper bound}\\
\Longrightarrow G=\varnothing .
\end{gathered}}
\tag{R.11}
\]
The first arrow is unproved. It must distinguish the exact singleton
\(\delta_d\) after multiplication by the unknown \(\chi\), or control the
pocket-wall source/traction from the physical obstacle density \(q_D\).
Far-field analyticity, homogeneous Fredholm kernels, unweighted optical data,
and the Radon system do not provide it.

## Lane ledger

- Lane A: exact weak slice evolution, source work, stress traction, equality
  cases, and ball/toroidal/separable tests; no closure.
- Lane B: exact plane/cross/scattered Radon identity and \(q_D\)-resolved
  Fourier-slice system; algebraically equivalent to frozen current
  conservation.
- Lane C: sharp quantitative cancellation and scoped data-dependent
  exclusions C1--C5; all classified as explicit corollaries.
- Lane D: exact complex ball-annulus route countermodel; no coefficient-one
  physical pocket.
- Lane E: primary-source audit; no source closes the deterministic affine
  singleton gate.

## Output contract

All ten required files are under `research/MATH-002-RADON-CROSSWALL/`. No
code, numerical computation, raw data, binary, or archive was used, so
`REPRODUCE.md` and `CHECKSUMS.sha256` are not triggered. This work is
noncanonical and does not modify any forbidden path.
