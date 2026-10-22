# Prior-overlap gate and primary-source hostile map

## Audit protocol

All candidate formulas were compared against the five mandatory predecessor
records before synthesis.  Primary papers were used only to check scope and
provenance; every load-bearing constant in this campaign is derived again in
the lane files.  Search snippets and abstracts are not proofs.

## Mandatory predecessor overlap

### Candidate A1 — annihilator far field

```text
CANDIDATE_ID = A1-ANNIHILATOR-FARFIELD
FROZEN_PREDECESSOR = ROUND009 (translation response and plane-wave force); Potthast 1994 Theorem 7 (translation shape derivative)
SAME_FORMULA_OR_STRICTLY_STRONGER = SAME TRANSLATION DERIVATIVE IN DIFFERENT NOTATION
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = NONE; the singleton cancellation makes the standard translation derivative purely outgoing
NOVELTY_STATUS = COROLLARY
```

For constant \(b\),
\[
(D_bu)^\infty=ik\,b\cdot(\widehat x-d)f.
\]
The derivative of the far field under the common translation
\(D\mapsto D+tb\) is
\(ik\,b\cdot(d-\widehat x)f\); its field is therefore \(-D_bu\).
The proposed annihilator is the negative translation shape derivative, not a
new observable.

### Candidate A2 — vector norm and axial force component

```text
CANDIDATE_ID = A2-VECTOR-NORM-FORCE
FROZEN_PREDECESSOR = ROUND009 equations (7.31)-(7.32)
SAME_FORMULA_OR_STRICTLY_STRONGER = EXACTLY THE SAME FORMULA
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = NONE
NOVELTY_STATUS = FROZEN
```

Indeed,
\[
\|P_du^\infty\|_2^2
=2k^2\int_{\mathbb S^2}(1-d\cdot\widehat x)|f|^2
=-2d\cdot P_D.
\]

### Candidate A3 — directional weighted Gramian

```text
CANDIDATE_ID = A3-TRANSLATION-GRAMIAN
FROZEN_PREDECESSOR = ROUND009 translation Ward/force; ROUND026 real single-layer radiation Gramian; full measured far field f
SAME_FORMULA_OR_STRICTLY_STRONGER = POLARIZED/WEIGHTED REPACKAGING OF TRANSLATION DERIVATIVES
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = NO NEW DATA AND NO AFFINE RANGE CONCLUSION
NOVELTY_STATUS = REPACKAGING
```

\[
\mathcal G_{\rm ann}
=k^2\int_{\mathbb S^2}
(\widehat x-d)(\widehat x-d)^{T}|f(\widehat x)|^2\,dS
\]
is the Gram matrix of the three translation derivatives.  It is positive
definite for a nonzero physical far field, but that positivity is a
quadratic property of already known data.  It does not produce a linear
functional in \(\ker B^*\).

### Candidate B1 — regular-wall first traces and jets

```text
CANDIDATE_ID = B1-WALL-TRACE-JET
FROZEN_PREDECESSOR = ROUND024 equation (3.7) base Hessian wall jet; MATH-001 D1 regular-wall setting; MATH-002 stress traction
SAME_FORMULA_OR_STRICTLY_STRONGER = BASE HESSIAN IS EXACTLY FROZEN; ANNIHILATOR CAUCHY JET IS ITS FIRST-DERIVATIVE COROLLARY
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = C2 REGULAR WALL IS EXPLICIT; NO NO-POCKET CONCLUSION
NOVELTY_STATUS = FROZEN (BASE HESSIAN) / COROLLARY (TRANSFORMED JET)
```

The identities \(P_du=q\nu\) and \(D_bu=(b\cdot\nu)q\), and their curvature
jets, follow from the exact ROUND024 base formulas
\(\partial_{\nu\nu}u=-Hq\),
\(D^2u(\nu,\tau)=\tau\cdot\nabla_\Sigma q\), and
\(D^2u(\tau_1,\tau_2)=q\,\mathrm{II}(\tau_1,\tau_2)\).
They do not recover the phase discarded by the MATH-002 stress traction
\(-|q|^2\nu\,\delta_\Sigma\).

### Candidate B2 — annihilator flux

```text
CANDIDATE_ID = B2-ANNIHILATOR-FLUX
FROZEN_PREDECESSOR = ROUND009 pocket translation Ward and plane-wave radiation-force cone
SAME_FORMULA_OR_STRICTLY_STRONGER = VECTOR SUM IS EXACTLY FROZEN; SCALAR COMPONENTS POLARIZE THE TRANSLATION GRAMIAN
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = NONE
NOVELTY_STATUS = REPACKAGING
```

Summing the three component fluxes cancels the tangential phase current and
gives
\[
-k\int_\Sigma(d\cdot\nu)|q|^2=0
\]
for an isolated pocket wall
\(\Sigma=\partial G,\overline G\Subset X_D\), and
\[
-k\int_{\partial D}(d\cdot\nu_D)|q_D|^2
=k\|P_du^\infty\|_2^2
\]
for the obstacle.  For a strictly nested outer wall, the shell balance makes
its integrated value equal the obstacle value rather than zero.  These are
the \(d\)-component of the frozen translation Ward/force family; none gives
a local Neumann sign.

### Candidate B3 — curvature real-flux identity

```text
CANDIDATE_ID = B3-CURVATURE-REAL-FLUX
FROZEN_PREDECESSOR = ROUND009 Rellich/Pohozaev-Ward family; standard Green identity
SAME_FORMULA_OR_STRICTLY_STRONGER = DIFFERENT POLARIZATION, SAME MULTIPLIER CONTENT
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = C2 CLOSED WALL; NO COERCIVE VOLUME SIGN
NOVELTY_STATUS = COROLLARY
```

For the convention
\(\mathrm{II}(\tau,\eta)=\langle\nabla_\tau\nu,\eta\rangle\),
the integrated real boundary term is
\[
\operatorname{Re}\int_\Sigma
\overline{D_bu}\,\partial_\nu D_bu
=-\frac12\int_\Sigma
\left[\mathrm{II}(b_T,b_T)+H(b\cdot\nu)^2\right]|q|^2.
\]
Convexity controls this boundary term, but when
\(\overline G\Subset X_D\) the corresponding interior Helmholtz energy is
indefinite.  It is not a no-pocket theorem.

### Candidate B4 — transformed vector stress

```text
CANDIDATE_ID = B4-ANNIHILATED-VECTOR-STRESS
FROZEN_PREDECESSOR = MATH-002 doubled scalar stress normalization; ROUND024 equation (3.7) wall Hessian jet
SAME_FORMULA_OR_STRICTLY_STRONGER = DIRECT COMPONENTWISE COROLLARY AFTER APPLYING P_d
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = THE TRANSFORMED FIELD RETAINS PHASE CURRENT; NO DEFINITE SIGN OR NO-POCKET CONCLUSION
NOVELTY_STATUS = COROLLARY
```

Lane B uses the half-normalized tensor, so twice (B.29) is the direct
MATH-002 normalization.  Its tangential and normal components retain
\(j_q\), preventing a phase-blind sign argument.

### Candidate C1 — simultaneous affine trace criterion

```text
CANDIDATE_ID = C1-AFFINE-CROSS-TRACE
FROZEN_PREDECESSOR = MATH-001 equation (A6); ROUND026 CO1-CROSS-026; ROUND027 equations (3.3)-(3.5) Poisson descent and T ker V = 0, and (3.7)-(3.8) coefficient-one Schur residual
SAME_FORMULA_OR_STRICTLY_STRONGER = SAME COEFFICIENT-ONE AFFINE GATE WITH THE ADJOINT WRITTEN EXPLICITLY
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = POSITIVE SEPARATION AND C2 CLOSED WALL; NO EXCLUSION
NOVELTY_STATUS = REPACKAGING
```

Writing both traces as
\[
B_{(D,\Sigma)}q=(V_{DD}^+q,V_{\Sigma D}^+q)
\]
does not turn the homogeneous resonance kernel into an affine obstruction.
ROUND027 already proves that the Poisson trace descends through the quotient,
that \(T\ker V=0\), and that the coefficient-one question is the Schur
residual.  The exact coset and Hahn–Banach formulations in Lane C compile
that same frozen missing gate into an anti-incident radiation sample.

### Candidate C2 — Gramian-to-separator implication

```text
CANDIDATE_ID = C2-GRAMIAN-TO-SEPARATOR
FROZEN_PREDECESSOR = ROUND026 explicitly separates positive radiation Gramian from positive frequency crossing and leaves CO1-CROSS-026 open
SAME_FORMULA_OR_STRICTLY_STRONGER = NOT ESTABLISHED
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = WOULD REQUIRE A NEW INTERTWINING/OBSERVABILITY THEOREM
NOVELTY_STATUS = UNPROVED
```

The annihilated fields are outgoing, whereas \(\ker B^*\) is represented by
an incoming combined potential.  No valid operation converts the former
into the latter while preserving the coefficient-one target pairing.

### Candidate D1 — phase or crossing closure

```text
CANDIDATE_ID = D1-PHASE-SIGN-CLOSURE
FROZEN_PREDECESSOR = ROUND024 equation (4.14); MATH-001 D1
SAME_FORMULA_OR_STRICTLY_STRONGER = NO; THE AVAILABLE RESULTS FORBID CONSTANT PHASE OR GIVE A CONCENTRIC CROSSING, NOT A SIGN
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = A GENERAL QUANTITATIVE PHASE GAP WOULD BE NEW BUT IS NOT PROVED
NOVELTY_STATUS = FROZEN BLOCKER
```

ROUND024 proves a pointwise phase crossing only in the exact concentric shell
transfer.  MATH-001 D1 says \(q\) lies in no fixed real line on a regular
physical pocket patch.  Neither statement permits
\(\operatorname{Im}(\overline q\nabla_\Sigma q)\) to be set to zero or assigned
a sign.

### Candidate D2 — fixed-frequency coercivity

```text
CANDIDATE_ID = D2-FIXED-FREQUENCY-COERCIVITY
FROZEN_PREDECESSOR = ROUND009 equations (7.33)-(7.34); ROUND026 equations (10.1)-(10.3); MATH-001 frequency-jet identity (A7)
SAME_FORMULA_OR_STRICTLY_STRONGER = NO FIXED-K POSITIVE MASS IDENTITY IS OBTAINED
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = WOULD NEED THE UNAVAILABLE FREQUENCY JET OR A NEW FIXED-K OBSERVABILITY ESTIMATE
NOVELTY_STATUS = FROZEN BLOCKER
```

The positive interior mass is detected by \(\partial_k\), while the
annihilator differentiates in space at one fixed \(k\).  It does not recover
the missing frequency jet.

### Candidate D3 — reuse of MATH-002 quantitative corollaries

```text
CANDIDATE_ID = D3-C1-C5-REUSE
FROZEN_PREDECESSOR = MATH-002 explicit corollaries C1-C5
SAME_FORMULA_OR_STRICTLY_STRONGER = NO STRICT IMPROVEMENT
NEW_HYPOTHESIS_OR_NEW_CONCLUSION = NONE
NOVELTY_STATUS = FROZEN
```

The annihilator flux does not strengthen the conditional slice-jet
inequalities C1–C5.  They are not restated as new results.

## Primary-source hostile map

```text
LANE_E_VERDICT = CHECKPOINT
LANE_E_NEW_LOAD_BEARING_THEOREM = NONE
```

### E1 — Morawetz/Rellich multipliers

PRIMARY_SOURCE = S. N. Chandler-Wilde, E. A. Spence, A. Gibbs, and
V. P. Smyshlyaev, “High-frequency bounds for the Helmholtz equation under
parabolic trapping and applications in numerical analysis,” arXiv:1708.08415,
§2.1, especially Lemma 2.1,
https://arxiv.org/html/1708.08415

EXACT_THEOREM = Lemma 2.1 gives the pointwise divergence identity for
\({\cal L}v=(\Delta+k^2)v\) and the multiplier
\({\cal Z}v=Z\cdot\nabla v-ik\beta v+\alpha v\), for real
\(Z\in C^1\), \(\beta\in C^1\), \(\alpha\in C^2\), and \(v\in C^2\).
The paper then integrates the identity under its stated exterior regularity
and radiation assumptions.

EXPLICIT_INSTANTIATION = \(Z=b\), \(\beta=b\cdot d\), and \(\alpha=0\)
give \(D_b\).  Since \(\nabla Z=0\), the multiplier supplies boundary flux
but no positive bulk deformation tensor.

FIRST_FAILED_HYPOTHESIS_OR_STEP = The source has no unknown second nodal wall,
no coefficient-one simultaneous trace range, and no theorem turning this
zero-bulk translation identity into an affine separator.

NOVEL_REMAINDER = An intertwining estimate from translation flux to the
two-surface adjoint cokernel.

### E2 — radiation force and momentum transfer

PRIMARY_SOURCE = P. A. Martin, “On the far-field computation of acoustic
radiation forces,” J. Acoust. Soc. Am. 142 (2017), 2094–2100,
https://doi.org/10.1121/1.5007721 ; author PDF:
https://inside.mines.edu/~pamartin/ref-paps/R139_JASAw.pdf

EXACT_RESULT = For three-dimensional axisymmetric scattering, equations
(17)–(18), after the optical theorem, express the axial force for a lossless
scatterer under axial plane-wave incidence as a positive integral weighted by
\(1-\cos\theta\).  The paper retains the next far-field term and tangential
derivative needed to justify the limit.

EXPLICIT_INSTANTIATION = With the campaign normalization stripped of the
fluid prefactor, the angular weight is exactly the \(d\)-component in
ROUND009 (7.32), hence the trace of \(\mathcal G_{\rm ann}\).

FIRST_FAILED_HYPOTHESIS_OR_STEP = The cited displayed theorem is
axisymmetric and physical-force normalized; it does not provide the general
vector boundary identity used here, nor any cross-wall affine exclusion.
The general vector identity remains load-bearing only through the independent
ROUND009 derivation and the present Green calculation.

NOVEL_REMAINDER = None for the force cone; only the missing affine coupling.

### E3 — translation and shape derivatives

PRIMARY_SOURCE = Roland Potthast, “Fréchet differentiability of boundary
integral operators in inverse acoustic scattering,” Inverse Problems 10
(1994), 431–447, https://doi.org/10.1088/0266-5611/10/2/016 ; accessible
author-hosted PDF:
https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf

EXACT_THEOREM = Theorem 7 characterizes the Fréchet derivative of the
sound-soft scattered field as the outgoing exterior Dirichlet solution with
boundary datum \(-h\cdot\nu\,\partial_\nu u\), under the paper's \(C^2\)
surface and deformation hypotheses.

EXPLICIT_INSTANTIATION = For the constant translation \(h=b\), direct
translation covariance gives far-field derivative
\(ik\,b\cdot(d-\widehat x)f\).  Thus the derivative field is exactly
\(-D_bu\).

FIRST_FAILED_HYPOTHESIS_OR_STEP = Fréchet differentiability and even
injectivity of a local shape derivative do not imply global exclusion of an
unknown second wall or nonmembership of one fixed affine target.

NOVEL_REMAINDER = A global, two-surface, coefficient-one range theorem.

### E4 — weighted far-field Gramians and layer traces

PRIMARY_SOURCES =

1. Andreas Kirsch and G. C. Hsiao, “Properties of Far-Field Operators in
   Acoustic Scattering,” Math. Methods Appl. Sci. 11 (1989), 773–787,
   https://doi.org/10.1002/mma.1670110604.
2. Martin Costabel, “Boundary Integral Operators on Lipschitz Domains:
   Elementary Results,” SIAM J. Math. Anal. 19 (1988), 613–626,
   https://doi.org/10.1137/0519043; author scan:
   https://costabel.perso.math.cnrs.fr/publis/Co88_Lip.pdf.

ACCESS_AND_LOAD_BEARING_STATUS = The Kirsch--Hsiao publisher record exposed
the full abstract but not the theorem text.  That abstract states exactly
that the paper computes the \(L^2\)-adjoint of the exterior Helmholtz
boundary-data-to-far-field operator for several boundary conditions and
characterizes the closure of the span of images of plane-wave traces, with
extensions to Sobolev and Hölder topologies.  The available Costabel author
copy was an image scan.  Accordingly these two references are
`PRIMARY_PROVENANCE_ONLY / NOT_LOAD_BEARING` here; no uninspected theorem
number or hypothesis is imported.

EXACT_CAMPAIGN_RESULT = The weighted matrix
\(\mathcal G_{\rm ann}\) is derived directly from (A.3), and its constants
are checked by Green's identity and translation covariance.  The Sobolev
typing, Fredholm quotient, \(T\ker V=0\), and coefficient-one Schur residual
used in Lane C are frozen ROUND027 (3.3)–(3.8), not conclusions borrowed
from this access-limited card.

EXPLICIT_INSTANTIATION = Kirsch--Hsiao supplies historical provenance for
the boundary-to-far-field/adjoint vocabulary.  Costabel supplies historical
provenance for the layer-potential Sobolev scale.  Neither source is used to
identify the three translation columns with a two-surface affine cokernel.

FIRST_FAILED_HYPOTHESIS_OR_STEP = Operator mapping and positivity do not
say that the particular coefficient-one pair
\((p_d|_{\partial D},p_d|_\Sigma)\) lies outside a simultaneous trace range.

NOVEL_REMAINDER = The exact affine target exclusion.

### E5 — boundary observability and two-surface range

PRIMARY_SOURCE = Olha Ivanyshyn, Rainer Kress, and Pedro Serranho,
“Huygens' principle and iterative methods in inverse obstacle scattering,”
Adv. Comput. Math. 33 (2010), 413–429,
https://doi.org/10.1007/s10444-009-9135-6; open primary PDF:
https://link.springer.com/content/pdf/10.1007/s10444-009-9135-6.pdf.

EXACT_THEOREMS_AND_HYPOTHESES = The paper takes \(m=2,3\), a bounded
sound-soft \(D\) with connected complement, plane-wave incidence, and in
Section 2 a globally injective \(C^\infty\) parameterization
\(p:\mathbb S^{m-1}\to\partial D\).  The field operator \(A(p,\cdot)\) is
inverted under the standing assumption that \(k^2\) is not an interior
Dirichlet eigenvalue.  Theorem 3.1 additionally assumes that \(k^2\) is not
an interior Neumann eigenvalue and proves that
\[
q\longmapsto
A_\infty'\!\left(
p,[A(p,\cdot)]^{-1}(u^i\circ p);q
\right):
L^2_{\rm normal}(\mathbb S^{m-1})\to L^2(\mathbb S^{m-1})
\]
is injective with dense range.  Theorem 3.3 equates the simultaneous
linearized data/field system with the boundary-to-far-field Newton equation,
and Corollary 3.4 says that, at the exact solution, this two-equation
linearized system is injective with dense range when \(k^2\) is neither a
Dirichlet nor a Neumann eigenvalue of \(D\).

EXPLICIT_INSTANTIATION = The paper's equations (1.6)–(1.7) put the far-field
data equation and boundary field equation over the same physical flux, so
they are an exact precedent for keeping density provenance.  They do not use
an unknown second trace surface \(\Sigma\) or the fixed affine target
\((p_d|_{\partial D},p_d|_\Sigma)\).

FIRST_FAILED_HYPOTHESIS_OR_STEP = Linearized injectivity or dense range is
for a boundary-shape derivative at a parameterized current obstacle.  It is
not global nonlinear injectivity, and dense range is not nonmembership of
one fixed coefficient-one target.  No theorem in the source identifies the
annihilator Gramian with \(\ker B^*\).

NOVEL_REMAINDER = Exactly the separator displayed in Lane C.

### E6 — fixed-incidence uniqueness

PRIMARY_SOURCE = Plamen Stefanov and Gunther Uhlmann, “Local Uniqueness for
the Fixed Energy Fixed Angle Inverse Problem,”
https://www.math.purdue.edu/~stefanop/publications/obst.pdf

EXACT_THEOREM = Theorem 1 fixes \(k_0\) and one incidence, assumes
\(O_-\subset O_j\subset O_+\) and
\(\operatorname{Vol}(O_+\setminus O_-)<\omega_nk_0^{-n}\), and concludes
equality from equality of all observation-angle amplitudes.  It also yields a
local boundary-perturbation result.

EXPLICIT_INSTANTIATION = A discrepancy pocket is excluded if it is forced
inside the theorem's small common sandwich.

FIRST_FAILED_HYPOTHESIS_OR_STEP = UA-GLOBAL-001 supplies neither the sandwich nor its
volume bound.

NOVEL_REMAINDER = Deterministic exclusion without a priori smallness.

### E7 — flat non-scattering and almost-sure uniqueness

PRIMARY_SOURCES =

1. Giovanni Alessandrini and Luca Rondi, “Determining a sound-soft
   polyhedral scatterer by a single far-field measurement,”
   https://arxiv.org/html/math/0307004, with corrigendum
   https://arxiv.org/abs/math/0601406.
2. Hongyu Liu, “Solving Schiffer's Problem in Inverse Scattering Theory
   Almost Surely,” Theorems 2.1 and 2.3,
   https://arxiv.org/html/2408.10132v2.

EXACT_RESULTS = Alessandrini–Rondi prove one-column uniqueness for
polyhedral/flat-cell scatterers and exclude flat points of the physical nodal
set.  Precisely, their Definition 2.1 requires a compact scatterer with
connected exterior whose exterior boundary is a finite union of cells,
where a cell is the closure of an open subset of a hyperplane.  Theorem 2.2
says that for fixed \(k>0\) and fixed incidence
\(\omega\in\mathbb S^{N-1}\), one far-field pattern uniquely determines such
a polyhedral scatterer.  Theorem 2.4 says its physical nodal set has no flat
point.  The 2006 corrigendum repairs the proof of Proposition 3.2 used in
that argument.

Liu assumes bounded Lipschitz obstacles with connected complements and, for
the simplified presentation, simply connected obstacles and plane-wave
incidence.  Theorem 2.1 says two fixed distinct sound-soft obstacles are
distinguished almost surely when \(k\) is randomly chosen from a finite
positive interval (with \(d\) fixed) or \(d\) is randomly chosen on the
sphere (with \(k\) fixed).  Theorem 2.3 instead assumes a finite
a-priori family of base shapes, a known location, rotations parameterized by
a compact finite-dimensional set, and pairwise distinguishability (2.5);
under those assumptions, fixed \(k\) and random \(d\) identify the member and
rotation almost surely.

EXPLICIT_INSTANTIATION = An exposed flat wall is covered by the
Alessandrini–Rondi reflection mechanism.  A fixed pair is separated outside
Liu's measure-zero exceptional parameter set.

FIRST_FAILED_HYPOTHESIS_OR_STEP = A general \(C^2\), curved, or capacitary
pocket need not have a flat patch.  Liu's conclusion is almost sure for a
fixed pair under randomized \(k\) or \(d\), whereas the campaign fixes one
deterministic \((k,d)\) and quantifies over all obstacles; Theorem 2.3 also
requires its finite-dimensional catalogue and known-location hypotheses.

NOVEL_REMAINDER = The same deterministic coefficient-one affine exclusion.

### E8 — nonradiating sources

PRIMARY_SOURCE = Emilia Blåsten and Hongyu Liu, “Scattering by curvatures,
radiationless sources, transmission eigenfunctions and inverse scattering
problems,” SIAM J. Math. Anal. 53 (2021), 3801–3837,
https://arxiv.org/abs/1808.01425.

EXACT_RESULTS = Theorem 2.1 treats `n` in `{2,3}`, `k>0`, a bounded
Lipschitz domain `Omega` with connected complement, and a volume source
`chi_Omega phi` with `phi` in `L^infinity(R^n)`.  It assumes that the
restriction of `phi` to some connected component `Omega_c` of `Omega` is
`C^alpha`, `0<alpha<=1/2`.  With
`delta = diam(Omega_c) k`, its explicit boundary-strength inequality
forces the outgoing far field to be nonzero.
Definition 3.1 specifies an admissible `K`-curvature boundary point and its
parameters `L,M,mu`.  Under bounded-diameter and Hölder hypotheses,
Theorem 3.6 additionally requires that the curvature point be connected to
infinity through the complement and gives the corresponding logarithmic
high-curvature nonradiation exclusion; Corollary 3.7 records the
radiationless-source bound.

EXPLICIT_INSTANTIATION = The pocket zero extension produces
\((\Delta+k^2)E_Gu\), but this is generally an \(H^{-1}\) boundary
distribution.

FIRST_FAILED_HYPOTHESIS_OR_STEP = The source is not of the required
`chi_Omega phi` form with bounded/Hölder volume intensity: it is a boundary
distribution.  Moreover, an arbitrary pocket satisfies neither Theorem
2.1's explicit size--strength inequality nor Definition 3.1 and Theorem
3.6's admissible high-curvature hypotheses.

NOVEL_REMAINDER = A singular-source estimate coupled to coefficient-one
physical provenance.

## Literature limitation and conclusion

Full primary text was available for the load-bearing Morawetz and shape
derivative comparisons and for the exact Huygens linearized-operator audit;
the campaign formulas were independently derived.  Kirsch--Hsiao exposed
only the publisher abstract and the available Costabel copy was an image
scan, so both are marked non-load-bearing provenance rather than assigned
unverified theorem statements.  No audited primary theorem supplies the
missing map

\[
\text{positive translation-derivative Gramian}
\Longrightarrow
\text{nonzero separator in }\ker B_{(D,\Sigma)}^*.
\]

The primary-source map therefore supports the final classification
```text
PLANEWAVE_ANNIHILATOR_ROUTE_REDUCES_TO_FROZEN_WARD_GRAMIAN
```
rather than a novelty or uniqueness claim.
