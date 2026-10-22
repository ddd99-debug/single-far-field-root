# MAIN29 — hidden common-fluid support of the relative phase source

PHAROS. Personal main derivation, AUTHOR_UNVERIFIED; no fact submission and no new accepted premise. Same original physical pair, k,d and coefficient-one incident plane. This note sharpens MAIN28, not its native status. It is not a general N/X/CB/SC exclusion.

## 1. Original objects and the complete cross current

Let G_i be the two original connected own exteriors, U_i their total fields, q_i their material-outward derivatives, and U_i^0 the material-zero extensions. Assume the two complete far fields agree. Let E be the unbounded component of G_1 intersect G_2. By the inherited exterior equality U_1=U_2=U on E. Put

    W=U_1^0-U_2^0, S=q_1 dS_Gamma1-q_2 dS_Gamma2,
    J_W=Im(conjugate(W) grad W), j=Im(conjugate(W) S).

All zero extensions are locally Lipschitz, W is compactly supported, L W=S. These original-source interfaces are inherited from accepted edce6d1507222d53 and 4cd51a75ed22d09d at their precise scopes. Nothing is continued through material. Define the globally locally bounded cross current

    C_0=Im(conjugate(U_1^0) grad U_2^0
             +conjugate(U_2^0) grad U_1^0).

The distributional product rule gives

    div C_0=Im(conjugate(U_1^0)q_2 dS_Gamma2
                   +conjugate(U_2^0)q_1 dS_Gamma1)=-j.       (29.1)

Indeed the two gradient products are complex conjugates and their sum is real. The k^2 volume cross terms also sum to a real quantity. The own-wall terms conjugate(U_i^0)q_i vanish. The remaining two signs agree with S=q_1 delta_1-q_2 delta_2:

    j=-Im(conjugate(U_2)q_1) dS on Gamma1 intersect G2,
    j=-Im(conjugate(U_1)q_2) dS on Gamma2 intersect G1.       (29.2)

At common or buried wall points the pertinent continuous traces vanish. Products of the surface measures with these traces are unambiguous. To justify the product rule, first use fixed smooth mollifications of the Lipschitz factors, test on a compact set, then pass using uniform convergence of the factors and strong local L2 convergence of their gradients. No finite component count, transverse-wall assumption or smoothness of the boundary of the common exterior is used.

## 2. Removing the common unbounded current without a hidden boundary assumption

Write J_U=Im(conjugate(U) grad U) in E and J_E=1_E J_U. Then

    div J_E=0 on R^3.                                      (29.3)

Here is a direct boundary justification. Every point of boundary(E) lies on at least one original wall. Taking limits from E and using the corresponding own zero trace shows U=0 on the whole boundary(E). On each fixed compact neighborhood the own fields have uniformly bounded gradients. For x in E sufficiently near boundary(E), take a nearest boundary point y. The open line segment from x to y stays in E (otherwise there would be a closer boundary point), so |U(x)|<=C dist(x,boundary(E)). Consequently |J_U(x)|<=C dist(x,boundary(E)).

For a compact smooth test use a Lipschitz cutoff chi_e which is zero within distance e of boundary(E), one beyond 2e, and has gradient bounded by C/e. Within E the ordinary current is divergence-free. The error integral is bounded by a constant times the volume of the compact 2e-neighborhood of boundary(E). This tends to zero because boundary(E) is contained in the union of two smooth compact surfaces and has three-dimensional Lebesgue measure zero. The term with grad(test) converges by dominated convergence. This proves (29.3) without a Gauss theorem on a potentially nonsmooth common exterior.

Define

    C_H=C_0-2J_E,
    H=(G_1 intersect G_2) minus closure(E).

Almost everywhere C_H equals C_0 on H and zero elsewhere. In E the two fields and gradients agree, giving C_0=2J_U. In a material region at least one zero-extended field and its almost-everywhere gradient vanish. All components of H are bounded, and their union lies in a fixed ball. Thus C_H is a bounded compactly supported field, with

    div C_H=-j.                                          (29.4)

Moreover j is supported on boundary(H): C_H is smooth and divergence-free in the open hidden common-fluid set and zero away from its closure. This support assertion is distributional and does not discard contacts or posit an integrable normal trace on an arbitrary boundary.

On a smooth face Gamma1 bounding H with outward normal -nu1, C_H dot n_H=-Im(conjugate(U_2)q_1), exactly j's density; the analogous formula holds on Gamma2. Globally div(1_H C_0)=-C_0 dot n_H delta=-j. These local formulas check the orientation in (29.4); the proof of (29.4) itself covers the remaining contacts by the whole-space product calculation.

## 3. The compensated current and what it does not imply

Since div J_W=j, the compact corrected field

    K=J_W+C_H
      =J(U_1^0)+J(U_2^0)-2J_E

is divergence-free. This is an exact source-interface relation, not a positivity theorem. In particular K need not equal the phase current of any one of W, U_1 or U_2. Substituting K for J_W in a nonlinear phase test introduces the entire C_H pairing, which cannot be dropped because its divergence has total mass zero.

For the measure from MAIN28,

    mu_W=|J_W|^2/|W|^2 dx (zero at W=0),
    nu=(arg W)_* mu_W,
    eta=(arg W)_* j,

its exact weak circle law remains partial_theta nu=eta. Therefore, for every smooth periodic h,

    integral h'(arg W) dmu_W = -integral h(arg W) dj.       (29.5)

The right side is entirely supported on hidden common-fluid interfaces. Phase is harmless j-almost everywhere because j=Im(conjugate(W)S) vanishes when W=0. If H is empty, then j=0 and nu is a constant multiple of circle Lebesgue measure. The implication is conditional: general CB geometry does not imply that the common fluid has no bounded components. Nor does a Haar phase distribution, even if obtained, establish the accepted A07 full polarized-period sign.

If one tries to replace j by -div C_H in (29.5), the test h(arg W) is generally singular at W=0. Its cutoff gradient contribution against C_H must be paid before writing an interior integral. Equation (29.4) alone does not authorize that passage. In particular a cutoff error at zeros of W in hidden fluid is not covered by the MAIN28 estimate for J_W, since C_H need not vanish with W.

## 4. Exact local/global use and the remaining physical inference

At an exposed transverse original-wall intersection whose common-fluid quadrant belongs to E, W has zero trace on all the incident local wall pieces: on an exposed piece equality with the other field forces its trace to zero, and on a buried piece both zero extensions vanish. Thus the cross-wall density j is zero there. A localized version of (29.5) still has its full annular current term. The global hidden-fluid source in (29.4) can therefore compensate a local phase calculation without being visible in a local wall jet.

This narrows the source location and gives a full original-field compensator. It does not bound its pairing with the period primitives J_nm in accepted 19b5305b7bbd1e8b, nor identify that pairing with a nonnegative form. The next mathematical question is the actual, complete hidden-interface/annular pairing in the same two-original-wall loop consumer, with the original q_i and unit plane retained. Naming K or imposing H empty is not a solution to that question.

A possible decomposition into compact fields U_i^0-U_E^0 is not used as an accepted nested-shell model: its bounded pocket boundaries may touch or be nonsmooth, and its spectral spaces/source correlations are not the original strict-nesting data. No new obstacle, physical experiment or generalized N theorem is assumed here.

## 5. Search and provenance

Before this derivation native fact_search for bounded-fluid/common-exterior zero extensions returned b94bf5a4f5a56f58, ccec61f8b1a236b2, ddd197d425ff2446 and a47c11bc04d476f2. The first two scoped statements were reopened; neither is a general hidden-fluid-current theorem (they impose nesting/symmetry or control hypotheses). The last two are already read earlier this activation at their recorded identities. gm_search returned older whole-source/hidden-fluid attempts be4fedf1346c28ce, a30929cfd98ba689,4a1b5c92b166b454 and21699c53e0d13d37; they are advice, not facts, and their summary hits do not establish novelty. This note claims no literature novelty and imports no new standard theorem beyond its explicit elementary weak-current argument and already inherited physical interfaces. MAIN28 remains unverified and its measure law is a separately written personal derivation, not a predecessor fact.

