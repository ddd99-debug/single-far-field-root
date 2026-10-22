# Lane E — primary-source map

## Search and verification protocol

Primary-source access was available for arXiv full text, author-hosted papers,
and official publisher pages.  Every source below is comparison evidence only:
the mathematical derivations used in this campaign are proved directly in the
lane files.  No search-result snippet or abstract is used as a proof.

The audit asked a narrow question: does an existing theorem combine an unknown
pocket indicator, the normal Radon transform of its current, and the exact
coefficient-one affine boundary equation strongly enough to decide the pocket?
No located source does.

## E1 — vector-field Radon transforms

PRIMARY_SOURCE = L. Kunyansky, E. McDugald, and B. Shearer, “Weighted Radon
transforms of vector fields, with applications to magnetoacoustoelectric
tomography,” Inverse Problems 39 (2023) 065014,
https://arxiv.org/abs/2305.06192

EXACT_RESULT_AUDITED = The paper takes smooth, sufficiently decreasing vector
fields on the whole space, applies the Helmholtz potential/solenoidal
decomposition, and studies unweighted and linearly weighted hyperplane Radon
transforms.  Its “transversal” transform is the integral of the normal
component over a hyperplane.  Proposition 4 proves that this transform
vanishes for a sufficiently decaying solenoidal field.  Theorems 2 and 3 use
additional weighted and complementary transforms to reconstruct divergence
or the full field.

FIRST_FAILED_HYPOTHESIS_OR_MISMATCH = There is no conceptual mismatch for the
unweighted normal transform: it is exactly the present
\(R_e(e\cdot K)\), and its vanishing is direct prior overlap.  The paper states
Proposition 4 for differentiable decaying fields, while the present compact
\(K\) is only \(L^1\); Lane B independently proves the distributional
extension.  The additional weighted/complementary data required for full
reconstruction are not supplied, and \(\chi\) remains unknown.

EXPLICIT_INSTANTIATION = Substituting \(K=1_GJ[u_D]\) gives the paper's
unweighted transversal/normal hyperplane transform, identically zero by
solenoidality.  No coefficient-one provenance can be recovered from that zero
data, and the weighted transforms needed for reconstruction are unavailable.

NOVEL_REMAINDER = Not the vanishing transform itself; only a hypothetical
coupling that extracts coefficient-one obstacle provenance after
multiplication by an unknown compact indicator.

## E2 — slice/slab identities through positive supersolutions

PRIMARY_SOURCE = Masaru Ikehata, “On uniqueness in the inverse obstacle
problem via the positive supersolutions of the Helmholtz equation,”
https://arxiv.org/html/1912.05139v1

EXACT_RESULT_AUDITED = Theorem 1.2 assumes both candidate sound-soft obstacles
lie in a known connected open set \(\Omega\) carrying a positive
\(C^2\) supersolution \(v\) of
\(\Delta v+k_0^2v\leq0\).  For \(k\leq k_0\), equality of one fixed-incident
full far field implies equality of the obstacles.  Its corollaries instantiate
the hypothesis by eigenvalue, cylindrical, and slab conditions.

FIRST_FAILED_HYPOTHESIS = An arbitrary \(H_0^1\) pocket is not supplied with a
positive supersolution on a known enclosure.  MATH-001's field-dependent slab
has no universal half-wavelength width.

EXPLICIT_INSTANTIATION = Taking the enclosure to contain \(G\) closes the
argument only after constructing the required positive supersolution from the
physical data; the Radon identities do not construct one.

NOVEL_REMAINDER = Derive a positive multiplier or equally coercive slice
estimate from physical provenance rather than impose it geometrically.

## E3 — quantitative radiationless-source exclusions

PRIMARY_SOURCE = Emilia Blåsten and Hongyu Liu, “Scattering by curvatures,
radiationless sources, transmission eigenfunctions and inverse scattering
problems,” SIAM J. Math. Anal. 53 (2021), 3801--3837,
https://arxiv.org/abs/1808.01425

EXACT_RESULT_AUDITED = Theorem 2.1 gives a quantitative small-support
nonradiation exclusion for an active source under the paper's bounded-domain,
Hölder-intensity, and size-versus-source-strength assumptions.  Theorem 2.12
localizes this at an admissible high-curvature boundary point with the explicit
geometric parameters of Definition 2.8.  Section 3 transfers related ideas to
non-scattering waves and transmission eigenfunctions under its stated
well-posedness and curvature hypotheses.

FIRST_FAILED_HYPOTHESIS = The pocket source
\((\Delta+k^2)E_Gu\) is generally an \(H^{-1}\) boundary distribution, not the
Hölder volume intensity required by those estimates.  The arbitrary pocket has
neither a small-support bound nor an admissible high-curvature point.

EXPLICIT_INSTANTIATION = The natural source is
\(T_G=(\Delta+k^2)E_Gu_D\), supported on \(\partial G\).  It lies in
\(H^{-1}\), so it cannot be inserted as the paper's Hölder volume intensity.

NOVEL_REMAINDER = A quantitative estimate for a singular pocket source with
no a priori size, curvature, or intensity lower bound.

## E4 — nonradiating surface sources

PRIMARY_SOURCE = Anthony J. Devaney, “Nonradiating surface sources,”
J. Opt. Soc. Am. A 21 (2004), 2216--2222,
https://opg.optica.org/josaa/abstract.cfm?uri=JOSAA-21-11-2216

EXACT_RESULT_AUDITED = The paper characterizes three-dimensional surface
sources on a closed or infinite surface that radiate no field into one of the
two complementary regions, identifying them with secondary surface sources
generated from boundary values of a radiated field.

FIRST_FAILED_HYPOTHESIS_OR_MISMATCH = This characterizes a large homogeneous
nonradiating-source class.  It does not impose
\(V_{\partial D}q_D=p_d|_{\partial D}\) and does not decide whether the
coefficient-one affine right-hand side lies in a cross-wall range.

EXPLICIT_INSTANTIATION = The pocket zero extension generates a nonradiating
surface distribution on \(\partial G\), but the homogeneous classification
gives no relation to the physical density \(q_D\) on \(\partial D\).

NOVEL_REMAINDER = An affine, singleton-incidence range obstruction rather than
a homogeneous nonradiating-source characterization.

## E5 — Huygens boundary integral systems

PRIMARY_SOURCE = Olha Ivanyshyn, Rainer Kress, and Pedro Serranho, “Huygens'
principle and iterative methods in inverse obstacle scattering,” Advances in
Computational Mathematics 33 (2010), 413--429,
https://doi.org/10.1007/s10444-009-9135-6

EXACT_RESULT_AUDITED = For sound-soft scattering the paper formulates coupled
data and field integral equations for the unknown boundary and induced surface
flux, and proves properties such as injectivity or dense range for specified
linearized operators used by iterative reconstruction schemes.

FIRST_FAILED_HYPOTHESIS_OR_MISMATCH = Linearized injectivity or dense range
does not prove global injectivity of the nonlinear one-column affine
cross-wall map, nor does it place a fixed right-hand side outside a nonlinear
range.

EXPLICIT_INSTANTIATION = Here the two surfaces would be \(\partial D\) and an
unknown regular part of \(\partial G\), with fixed right-hand side \(p_d\).
The cited linearized results do not decide those simultaneous affine traces.

NOVEL_REMAINDER = A global affine range exclusion for the fixed singleton
column and an unknown second wall.

## E6 — local fixed-angle uniqueness

PRIMARY_SOURCE = Plamen Stefanov and Gunther Uhlmann, “Local Uniqueness for
the Fixed Energy Fixed Angle Inverse Problem,”
https://www.math.purdue.edu/~stefanop/publications/obst.pdf

EXACT_RESULT_AUDITED = Theorem 1 fixes \(k_0>0\) and one incidence
\(\theta_0\), assumes obstacles
\(O_-\subset O_j\subset O_+\), and requires
\[
\operatorname{Vol}(O_+\setminus O_-)<\omega_n k_0^{-n},
\]
where \(\omega_n\) is the unit-ball volume. Equality of the two full
observation-angle amplitudes then gives \(O_1=O_2\). The proof uses the
paper's Poincare/eigenvalue volume lemma, and the theorem also yields local
boundary-perturbation uniqueness.

FIRST_FAILED_HYPOTHESIS = The present pocket has no common sandwich, volume
upper bound, or perturbative relation to a reference obstacle.

EXPLICIT_INSTANTIATION = Treating a putative pocket as discrepancy geometry
would require a common sandwich whose difference contains it, and therefore
exactly the missing a priori volume upper bound.

NOVEL_REMAINDER = Replace a priori geometric smallness by a consequence of
the coefficient-one current/cross-wall system.

## E7 — flat and polyhedral fixed-incidence uniqueness

PRIMARY_SOURCE = Giovanni Alessandrini and Luca Rondi, “Determining a
sound-soft polyhedral scatterer by a single far-field measurement,”
https://arxiv.org/html/math/0307004 ; corrigendum
https://arxiv.org/abs/math/0601406

EXACT_RESULT_AUDITED = Theorems 2.2 and 2.4 give one-frequency,
one-incidence uniqueness for scatterers whose boundaries are finite unions of
flat cells and show that the corresponding physical nodal set has no flat
point.  The corrigendum repairs the ordering argument for nodal domains.

FIRST_FAILED_HYPOTHESIS = A smooth curved or singular capacitary pocket has no
flat patch to which the reflection construction applies.

EXPLICIT_INSTANTIATION = A flat regular patch of \(\partial G\) would enter
the polyhedral reflection mechanism, but the frozen pocket may have only
curved regular pieces or no classical boundary patch.

NOVEL_REMAINDER = A curved or boundary-free analogue using the singleton
source equation.

## E8 — almost-sure fixed-column uniqueness

PRIMARY_SOURCE = Hongyu Liu, “Solving Schiffer's Problem in Inverse
Scattering Theory Almost Surely,”
https://arxiv.org/html/2408.10132v2

EXACT_RESULT_AUDITED = Theorem 2.1 states that for each fixed distinct pair of
sound-soft obstacles, the far fields differ almost surely when frequency is
random in a finite interval or incidence is random on the sphere.  Analytic
dependence makes the exceptional sets small in the stated measure sense.

FIRST_FAILED_HYPOTHESIS = The charter fixes one deterministic preassigned
\((k,d)\) and quantifies over all smooth obstacles.

EXPLICIT_INSTANTIATION = The random-parameter result applies after fixing a
particular competing pair, but it gives no exclusion at the preassigned
exceptional column and does not automatically turn a pocket into an obstacle.

NOVEL_REMAINDER = Exclude the exceptional deterministic singleton itself.

## E9 — claimed global one-column proofs

PRIMARY_SOURCES =

1. Genqian Liu, “Uniqueness of scatterer in inverse acoustic obstacle
   scattering with a single incident plane wave,”
   https://arxiv.org/html/1610.03237v7
2. Alexander G. Ramm, “Inverse Obstacle Scattering With Non-overdetermined
   Data,” https://www.math.ksu.edu/~ramm/papers/697.pdf

EXACT_AUDIT = As recorded and independently checked in MATH-001, the first
proof declares a particular complex multiple-eigenspace element real; a real
eigenbasis does not justify that phase choice.  The second continues a layer
potential equality through the very surface supporting one of its sources.

FIRST_FAILED_LINES = The reality assertion following the discrepancy-domain
eigenfunction in the first paper, and the continuation of the
\(S_2\)-supported potential from outside \(D_2\) through \(S_2\) in the
second.

EXPLICIT_INSTANTIATION = Those arguments target the same coefficient-one
setting, but their phase and source-wall steps are exactly the steps the
present affine pocket system may not reuse.

NOVEL_REMAINDER = The same complex-phase and affine source-wall gates remain;
Radon transformation does not repair either invalid implication.

## Literature synthesis

The primary literature supplies:

- inversion theory for richer vector-field transforms;
- positive-multiplier, smallness, high-curvature, flat, local, and
  almost-sure exclusions;
- exact homogeneous nonradiating-source characterizations;
- nonlinear boundary-integral reconstruction formulations.

None supplies the missing deterministic implication

\[
\delta_d\text{ singleton provenance}
+\text{ unknown-indicator Radon balance}
+\text{ affine cross-wall equation}
\Longrightarrow G=\varnothing.
\]

The sources therefore support the scope audit but do not close the route.  No
novelty claim in this campaign depends on an inaccessible or abstract-only
source.
