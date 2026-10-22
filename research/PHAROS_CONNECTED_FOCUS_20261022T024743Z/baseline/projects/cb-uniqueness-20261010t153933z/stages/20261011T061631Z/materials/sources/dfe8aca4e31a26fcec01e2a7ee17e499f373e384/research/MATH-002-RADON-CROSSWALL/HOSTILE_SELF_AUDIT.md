# Hostile self-audit

`AUDIT_TARGET = all MATH-002 claims and mandatory outcome`

`PROVISIONAL_DISPOSITION = ACCEPT_WITH_NO_PROMOTION`

`FINAL_OUTCOME_UNDER_AUDIT = RADON_CROSSWALL_ROUTE_REFUTED_BY_EXACT_COUNTERMODEL`

The audit searches for the first false implication, not for a charitable
reading. A claim survives only with all of its displayed hypotheses. The
route countermodel is kept separate from a counterexample to the physical
target.

## 1. Contract and scope gates

| Gate | Evidence | Disposition |
|---|---|---|
| Frozen signs and normal orientation | \(u=p-S_{\partial D}q\), \(Vq=p\), \(\nu_D:D\to X_D\) are used everywhere | PASS |
| Independent first reports | A--D were isolated before synthesis | PASS |
| All five lanes | A--D lane files plus Lane E in `PRIOR_ART_MAP.md` | PASS |
| Source terms retained | obstacle measure \(\mu_q\), pocket source \(T_G\), and stress traction \(\tau_e\) are explicit | PASS |
| Unknown pocket remains unknown | every transformed term retains \(\chi=\mathbf1_G\) | PASS |
| No forbidden continuation | neither \(\partial D\) nor \(\partial G\) is crossed as a source wall | PASS |
| Exact singleton kept | \(\delta_d\) is never replaced by an \(L^2\) density in the physical derivation | PASS |
| Exactly one outcome | only the route-refuted vocabulary is selected | PASS |
| Novelty discipline | no B1 consequence is called a new theorem | PASS |
| Terminal scope | uniqueness false; physical counterexample false | PASS |
| Rethlas/canonical scope | no Rethlas, no canonical write | PASS |

## 2. Attack A — slice evolution

### A.1 Illicit homogeneous zero extension

**Attack.** If \(U\) were treated as globally Helmholtz, the compact-support
argument would force \(U=0\) immediately.

**Finding.** The derivation explicitly has
\[
(\Delta+k^2)U=T_G,\qquad \operatorname{supp}T_G\subset\partial G.
\]
On a smooth wall \(T_G=-(\partial_\nu u)\delta_{\partial G}\). The source is
never set to zero.

**Disposition: PASS.**

### A.2 Source work versus source

**Attack.** The equation
\(\langle T_G,\eta\overline U\rangle=0\) could be misread as \(T_G=0\).

**Finding.** It is only one family of pairings, forced by the zero Dirichlet
trace. The separate stress equation keeps nonzero traction; the radial ball
computes it explicitly. The text states the distinction at the first use.

**Disposition: PASS.**

### A.3 Hidden boundary smoothness or moving-domain derivative

**Attack.** Differentiating integrals over \(G_t\) could assume a smooth
moving boundary.

**Finding.** All derivatives are obtained after zero extension in
\(H^1(\mathbb R;L^2(d^\perp))\), using Fubini/coarea and weak tests.
Surface formulas are labeled optional and require \(C^{1,1}\)/\(H^2\).

**Disposition: PASS.**

### A.4 False closure, convexity, or D1 coupling

**Attack.** Cauchy and transverse Poincare could be combined into a universal
convexity contradiction; D1 might control the remaining wall term.

**Finding.** The coefficient \(\lambda_1(G_t)\) and traction \(\tau_d\) are
unknown. Separable cylinders give the same \((M,Q,k)\) with different \(Q'\);
the ball makes \(M''\) change sign. Smooth traction depends on
\(|\partial_\nu u|^2\), erasing D1 phase. Any closure claim is rejected.

**Disposition: PASS for the negative conclusion; REJECT for closure.**

## 3. Attack B — Radon and Fourier-slice equations

### B.1 Expansion signs

With \(u=p-w\), \(\partial_ep=ik(e\cdot d)p\), direct multiplication gives
\[
e\cdot J[u]=k\alpha-\operatorname{Im}(\bar p\,\partial_ew)
-k\alpha\operatorname{Re}(\bar wp)
+\operatorname{Im}(\bar w\,\partial_ew).
\]
On a regular pocket wall \(w=p\), the four terms cancel. This independently
checks the signs.

**Disposition: PASS.**

### B.2 Fourier transform of real and imaginary parts

**Attack.** For complex \(g\),
\(\mathcal F(\operatorname{Im}g)\ne\operatorname{Im}\widehat g\) in
general.

**Finding.** Lane B uses
\[
\mathcal F(\operatorname{Im}g)
=\frac{\widehat g-\overline{\widehat g(-\sigma)}}{2i}
\]
and the analogous real-part formula. The \(\#\)-involution is retained in
every term.

**Disposition: PASS.**

### B.3 Fubini at the obstacle wall

**Attack.** \(G\) need not have positive distance from \(\partial D\), and
\(\nabla\Phi\) is singular.

**Finding.** Surface integration of \(|\nabla\Phi(x-y)|\) is bounded by
\(C(1+|\log\operatorname{dist}(x,\partial D)|)\), which is locally integrable
in the three-dimensional tubular coordinate. Smooth \(q\) and bounded \(G\)
then justify the linear and double forms.

**Disposition: PASS.**

### B.4 The incoming atom

**Attack.** Compare the uncut \(\delta_{kd}\) with an analytic far-field
density and declare it uncancellable.

**Finding.** The equation being transformed is quadratic and localized:
\[
\widehat{\chi p}=\widehat\chi(\xi-kd),\qquad
\widehat{\chi J[p]}=kd\,\widehat\chi.
\]
All terms are transforms of compact \(L^1\) fields. Dropping \(\chi\), or
forming products of shell distributions in Fourier space, changes the
problem.

**Disposition: REJECT the atom-separation proof; PASS the report.**

### B.5 Claimed transform strength

**Attack.** All slice directions may encode more than divergence.

**Finding.** For compact \(L^1\) \(K\), the proof
\[
R_e(e\cdot K)=0\ \forall e
\Longleftrightarrow e\cdot\widehat K(\sigma e)=0\ \forall(e,\sigma)
\Longleftrightarrow\xi\cdot\widehat K(\xi)=0
\]
is exact. The full system is equivalent to \(\operatorname{div}K=0\).

**Disposition: PASS.**

## 4. Attack C — quantitative corollaries

### C.1 Sharp null-cone constant

**Attack.** The constant in the scattered-jet lower bound may be an artifact
of triangle inequalities.

**Finding.** In orthogonal variables \(P_\pm\), zero current is exactly
\(\|P_+\|=\|P_-\|=r\). The squared distance from
\((\sqrt2p,0)\) is bounded below by
\[
(r-\sqrt{2A})^2+r^2,
\]
whose exact minimum is \(A\). The standing-wave jet attains equality.

**Disposition: PASS; constant \(1\) is sharp.**

### C.2 Volume constant and strictness

**Attack.** The value \(8\pi^4/(3k^3)\) or the strict inequality may be
wrong.

**Finding.** Coefficient-one provenance gives two real-linearly independent
Dirichlet eigenfunctions. The frozen second-eigenvalue
Hong--Krahn--Szego bound is the volume of two radius-\(\pi/k\) balls:
\[
2\frac{4\pi}{3}\left(\frac{\pi}{k}\right)^3
=\frac{8\pi^4}{3k^3}.
\]
Connectedness prevents equality in the two-ball minimizer.

**Disposition: PASS, conditional on the already frozen multiplicity result.**

### C.3 Kernel bound, root, and slab

For \(\rho=|x-c|-a\), \(z=k\rho\), and
\(\beta=k\|q\|_1/(4\pi)\), the pointwise jet bound is
\[
\frac{\beta^2}{z^2}\left(2+\frac1{z^2}\right).
\]
It is below \(1\) iff
\[
z^4-2\beta^2z^2-\beta^2>0.
\]
The positive threshold is
\[
z^2=\beta^2+\beta\sqrt{\beta^2+1},
\]
exactly \(\zeta(\beta)^2\). A plane beyond the claimed slab has strict
pointwise jet bound \(<1\), contradicting C1 on every a.e. active slice in an
open interval. The strict frozen lower width then validates the
\(ka+\zeta\le\pi/2\) exclusion.

**Disposition: PASS.**

### C.4 Three-direction constants

For \(e_j\cdot d=1/\sqrt3\), the null-cone lower bound is one third of slice
area. Requiring the kernel upper bound to be \(<1/3\) yields
\[
z^4>6\beta^2z^2+3\beta^2,
\quad
z^2>3\beta^2+\sqrt3\beta\sqrt{3\beta^2+1}.
\]
The intersection of three orthogonal slabs has volume at most
\(8(a+\zeta_3/k)^3\). Comparing with the strict frozen volume constant gives
the displayed \((\pi^4/3)^{1/3}\) threshold.

**Disposition: PASS.**

### C.5 Far-field observability

**Attack.** Ordinary \(\|f\|_{L^2(S^2)}\) might be claimed to control the
annular near field.

**Finding.** The exact weighted identity follows termwise from spherical
harmonic orthogonality. Its weights grow without bound with angular order.
High multipoles therefore reject an unweighted universal estimate. The
bandlimit and container hypotheses are explicit.

**Disposition: PASS for the weighted/bandlimited claims; REJECT an
unconditional unweighted claim.**

### C.6 Novelty

**Attack.** C3 or another sharp formula might be promoted as a new theorem.

**Finding.** All C-results start from B1 and combine it with frozen spectral
facts or elementary kernel/expansion estimates. Issue #10 explicitly says a
corollary of B1 must remain a corollary. `new_theorems` is empty.

**Disposition: PASS.**

## 5. Attack D — route countermodel

### D.1 Exactness

For consecutive zeros of \(j_\ell\), the ball and annulus walls are exact
zeros. The plane-wave expansion proves the stated Herglotz representation.
The obstacle trace is zero, its scattered field is exactly zero and outgoing,
and the single-layer density lies in the interior-eigenvalue kernel in the
exterior. The azimuthal current and phase \(e^{im\varphi}\) are explicit.
This verifies the generalized-incidence homogeneous system, not the frozen
coefficient-one affine right-hand side.

**Disposition: PASS.**

### D.2 Overclaim as a physical counterexample

**Attack.** The Herglotz field might be presented as the required incident
plane wave.

**Finding.** Every synthesis file states that its angular spectrum is an
\(L^2\) spherical harmonic rather than \(\delta_d\). It also states the
resulting equation mismatch:
\[
Vq=0,\ u=h-Sq
\quad\hbox{rather than}\quad
Vq=p_d|_{\partial D},\ u=p_d-Sq.
\]
The physical sign/far-field/slab effects are likewise absent.
`terminal_counterexample_constructed` is false.

**Disposition: PASS for route separation; REJECT as a target
counterexample.**

### D.3 Meaning of “route refuted”

The countermodel does not prove that no future use of coefficient-one
provenance can close the target. It proves the narrower claim: current/Radon
conservation plus homogeneous Fredholm-kernel and phase data do not encode
that provenance. A future proof may still add a singleton-aware affine range
or coercivity input.

**Disposition: PASS with this exact scope.**

## 6. Attack E — primary-source and prior-overlap audit

The cited results were checked at primary full text or official pages for
their load-bearing hypotheses. The vector-Radon source directly overlaps the
vanishing normal hyperplane transform for smooth decaying solenoidal fields;
its inversion theory requires richer weighted/complementary hyperplane data.
The remaining sources concern known positive supersolutions, small or regular sources, homogeneous
nonradiating surface sources, iterative boundary systems, local geometric
sandwiches, polyhedral walls, or almost-sure parameters. None supplies the
unknown-indicator singleton affine implication. The two claimed unrestricted
proofs fail at exact phase/source-wall steps already identified in MATH-001.

No mathematical step in A--D depends solely on a source abstract. The source
map is used for scope and novelty, not to replace a proof.

**Disposition: PASS.**

## 7. Outcome challenge

- `UA_GLOBAL_001_PROVED` is false: equation (9.1) in the master derivation is
  open.
- `UA_GLOBAL_001_REFUTED_BY_EXACT_PHYSICAL_POCKET` is false: no
  coefficient-one pocket was constructed.
- `NEW_SCOPED_THEOREM_WITH_EXACT_BLOCKER` is disallowed by novelty
  classification: C1--C5 are explicit B1 corollaries.
- `CHECKPOINT_NO_NEW_THEOREM` would be a conservative description, but it
  would omit that the transform is proved algebraically equivalent to frozen
  current conservation and that its homogeneous-kernel subroute has an exact
  separation model.
- `RADON_CROSSWALL_ROUTE_REFUTED_BY_EXACT_COUNTERMODEL` is selected under the
  Issue's explicit permission for an algebraically frozen route, with “route”
  narrowly scoped as in D.3. It is not claimed to be forced by a countermodel
  to the full coefficient-one affine system.

## 8. Machine-readable and repository consistency

The outcome, empty theorem list, five explicit corollaries, first missing
implication, terminal flags, canonical authorization, and Rethlas flag agree
between `RESULT.md` and `STATE_DELTA.json`. The JSON contains no theorem
promotion. No code or computation was used, so no reproduction/checksum
artifacts are required. All required artifacts are confined to the authorized
research directory.

## 9. Final verifier disposition

`ADVERSARIAL_VERIFIER = ACCEPT`

Accepted:

- all exact source-aware identities;
- transform/divergence equivalence;
- sharp and conditional corollaries C1--C5;
- the generalized-incidence route countermodel;
- the route-refuted classification with no target overclaim;
- the first missing singleton affine range/coercivity input.

Rejected:

- any claim that \(G=\varnothing\) has been proved;
- any claim that an exact physical pocket has been constructed;
- any new-theorem promotion;
- any Rethlas or canonical promotion.

## 10. Independent second-pass repair ledger

Three independent second passes attacked the synthesized files after the
isolated lane reports. They produced the following concrete repairs:

1. C5 now displays the promised optical-theorem constant
   \(2\pi^3/(3k^2W_{\max})\).
2. C1 sharpness is explicitly limited to B1 slice jets; its equality model is
   non-outgoing and no physical attainer is claimed.
3. The ball-annulus model now displays the frozen affine equations it does not
   satisfy, and every route-refuted statement is scoped to current/Radon plus
   the homogeneous Fredholm-kernel subroute.
4. The a.e. slice statements in C3/C4 now use an open-ball/open-interval
   contradiction rather than a single exceptional plane.
5. The Lane A uncertainty moment is defined, the vector-Radon source is
   correctly identified as direct hyperplane-transform prior overlap, and the
   Stefanov--Uhlmann volume threshold is stated exactly.

After those changes, the current ten-file snapshot was reread and independently
accepted with no remaining false or unsupported line.

`INDEPENDENT_HOSTILE_SECOND_PASS = ACCEPT_AFTER_REPAIRS`
