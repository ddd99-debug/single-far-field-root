# R_004 first participating nonauthor report on frozen P_002

Verdict: CHECKPOINT. This is one targeted participating nonauthor review. I authored the predecessor R_001 spectral/Cauchy interface used by P's optional section 10; I did not author P_002's new paired incoming calculation, interior-layer criterion, corner lemma or finite witness. This review is not either fresh terminal review and does not independently certify my predecessor work.

The complete PERSONAL_DERIVATION_002.md, its dependency graph, read ledger, scope clarification, result, state delta, first freeze, manifest and algebra source/output have been read before this report. No later main/author feedback or current C_003 chain is used. No reviewer repair or extension is supplied before this freeze. The original activation and 2026-10-21T01:14:23Z hard end are unchanged.

## First findings

The incoming formula passes direct reconstruction, including the finite optical remainder:

    Gamma_N = diag(e_N,o_N)/4 + Q(F_N(-d))/16 + eta_N Jc,
    eta_N = (||F_N||_2^2/(8 pi)-Im F_N(d))/16,
    Q(z)=[-Im z, Re z; Re z, Im z],  Jc=[1,i;-i,1].

The matrix Jc has norm 2. The optical theorem is used only in the limit; its finite-cutoff replacement would be wrong. For example, at N=0 with F_0=x+iy, the exact upper cross entry is [4x+i(x^2+y^2-4y)]/64. Its imaginary term is precisely eta_0 and cannot be suppressed in the algebra. This is a symbolic cutoff check, not a proposed physical far field.

With the original radiation normalization, a_n=(i/4)i^|n| F_n and c_n=i^|n|exp(-in alpha). The real-phase incoming coefficients are

    b_n^u=1_even c_n/2+conj(a_-n)/2,
    b_n^v=-i 1_odd c_n/2+i conj(a_-n)/2.

Both columns contain nonsquare-summable atomic parts. Their common correction is fixed by the same complete F. Smoothness of the compact actual source gives convergence of the pointwise Fourier tails. The renormalized limit is Q(F(-d))/16, with eigenvalues +/-|F(-d)|/16. It is an identity for every actual obstacle and supplies no positive sign or double-wall contradiction.

## Physical criterion and exact geometry

For every strictly nested smooth pair, and for an actual nonnested pair satisfying the complete filled-cell geometry stated in P sections 4--6, the criterion

    H w=p on a core disk,  w in the full complexified comparison kernel
       <=> the two original actual far fields agree

passes reconstruction at that stated geometric scope. It is not a criterion for independently invented cells or arbitrary tuples with missing original walls.

The reverse implication has the correct distributional sign. For an interior zero-trace kernel field,

    (Delta+k^2)(zero extension of w)=-partial_nu w delta_boundary.

For q=Tw and W_*=p-S_Sigma q, vanishing on the core disk propagates inside the connected hull and gives

    W_*=0 inside the hull,  (Delta+k^2)W_*=q delta_Sigma.

On each hull arc belonging to Gamma_1 but lying inside G_2, the normal from the Q_2 component is the hull outward normal, so the corresponding Q_2 extension cancels the hull source. The opposite color works in the same way. For each j, sum W_* with all complete Q_j extensions; the remaining source support is on the original Gamma_j, outside the open G_j. The sum has zero trace on every original wall and is the original plane plus an outgoing field. Exterior uniqueness identifies it with the actual U_j. Hidden fluid carries w_1 and w_2 independently, and the other hidden wall is not cut into a new zero boundary.

The corner-normal argument is valid for its stated finite smooth-sided domains with interior angles in (0,pi). A multiplier with positive normal component survives inside rounding, and the retained body term in the coercive approximation is w_epsilon-f. Its uniform normal L2 bound kills possible rounded-arc point contributions by square-root arc length. No kernel direction is discarded. These facts justify the complete zero extensions, not analytic continuation of a field through its original material.

T injectivity requires every complete Q_j component to reach an open opposite-color hull arc. This is a property of the stated actual comparison geometry, not arbitrary cell tuples. Given it, zero Cauchy data and unique continuation make T injective. If H w=0 on a core disk, the layer is zero throughout the hull and then outside by outgoing zero-Dirichlet uniqueness; its distributional jump gives Tw=0, hence w=0. Exterior-nonradiating modes do not violate this: they can have a nonzero interior layer, as P's regular Bessel diagnostic correctly illustrates.

## Dependency limitation to preserve

R001_GEOMETRY.md, R001_FULL_SOURCE.md and R001_ERRATA.md are present in this workspace and have been read completely. The exact two files named by P as R001_BOUNDARY_ORDER.md and R001_ACTIVE_CELLS.md are absent from the available data and were not found under the allowed local packet paths. Their hashes and P's reading claims are records, not substitute proofs. The existing geometry text expressly invokes the separate boundary-order proof and points to the active-cell proof.

Accordingly this review supports the criterion on its explicit exact comparison geometry, but does not claim a newly complete reconstruction here of the assertion that every hypothetical original pair reaches that geometry. This is a review-input limitation, not a finding that the historical geometry result is false. No forbidden retry or outside-workspace retrieval is attempted to conceal it.

## Matrix, witness and full tail

With h_j=A_j+iB_j from a real complete kernel basis, the full real operator is [A,-B;B,A]. Its normal matrix is [H0,-K0;K0,H0], where H0=A^T A+B^T B and K0=A^T B-B^T A. The cross block is not deleted. Interior injectivity gives G=H0+iK0>0. The exact defect is

    delta=pi rho^2-b^*G^(-1)b=dist_L2(B)(p,H K_C)^2.

It is nonnegative; its positivity does not follow from G>0. The right side is the fixed unit plane, not an optimized illumination.

The weighted all-mode expansion retains every kernel column. Its weights gamma_n=2pi integral_0^rho J_|n|(kr)^2 r dr make the plane coefficient sequence belong to this volume norm, while it remains outside unweighted l2. Finite-row least squares gives delta_N increasing to delta, including a Moore--Penrose inverse before full column rank is attained. A positive finite delta_N is a valid fixed-geometry witness; its existence for every distinct original pair is not established.

For the stated adjoint volume potential the exact identities are

    integral_Sigma n_j v_N=0 for every kernel column,
    integral_Sigma conj(q_*)v_N=delta_N,
    (Delta+k^2)v_N=-1_B r_N.

The last body forcing is essential. The test is incoming and inhomogeneous, not another physical incidence or a globally homogeneous multiplier. The Bessel tail comparison gives the stated upper remainder in the same interior L2 norm; it does not imply small original far-field error.

## First open arrow and allocation decision

No decisive sign or phase failure has been found in the new formulas at their explicit geometric scope. There are two distinct limitations: the absent geometry proofs prevent a fresh all-original coverage audit in this packet, and even if that historical coverage is supplied, the mathematical arrow delta>=0 -> delta>0 for all distinct legal pairs is unproved.

NO-GO for allocating another general proof stage merely to constructing these same residual witnesses and asking for a universally positive prescribed-plane pairing. In the proposed construction that pairing is exactly delta_N; the missing positivity has been renamed, not supplied by new physical input. Conditional GO for using the criterion as a diagnostic after a genuinely new actual source inequality or a concrete complete nonlinear geometry is supplied. This does not redirect P into a D seed audit or authorize stopping the round.

A later reviewer-authored countertest, if useful, will be isolated from this accepted scope and not self-certified. No exact original pair, near-root, general N2/X2/X0/M completion, U or B follows. The first remaining terminal obligation is original-source incompatibility forcing positive defect for all distinct legal comparison geometries, or an exact physically closed zero for one admissible pair.
