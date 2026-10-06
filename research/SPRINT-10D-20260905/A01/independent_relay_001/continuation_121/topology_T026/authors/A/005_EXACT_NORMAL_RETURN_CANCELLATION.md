# A005 — exact full-source cancellation after first-wall physical correction

AUTHOR_RESEARCH. This is a concrete failure analysis of a correction mechanism for the complete A003 source generator, not a generic IFT and not a new geometric exclusion.

## Statement and actual domains

Fix for this calculation any of the REAL smooth radial A compactly contained in B, with K compactly contained in A as in A003. Let P_A be the full outgoing Dirichlet solution operator on A's OWN connected exterior. Write

    T_AB=gamma_B P_A,
    N_AB=partial_nuB P_A,
    Lambda_A=partial_nuA P_A,

with B lying entirely in actual A-fluid. These are complete function-space operators; the outer containing-sphere condition is the full outgoing DtN. No eigenvalue of the bounded interior is removed and no single-layer inverse is assumed.

For ANY source potential s=V_K sigma of A003, exterior uniqueness gives

    P_A[gamma_A s]=s on the entire exterior of A.       (A005.1)

It follows, exactly and at all orders, that

    gamma_B s=T_AB gamma_A s,
    partial_nuA s=Lambda_A gamma_A s,
    partial_nuB s=N_AB gamma_A s.                       (A005.2)

## The proposed independent second-wall source control disappears

Let g_A=p_A+gamma_A s, g_B=p_B+gamma_B s be the uncorrected full traces. Correct the first whole wall by the complete outgoing field P_A[-g_A]. The resulting total field is

    U_corr=p+s+P_A[-g_A]
          =p-P_A[p_A]=U_A[p].                           (A005.3)

EVERY sigma coefficient, including its entire tail, cancels. Consequently the corrected second-wall trace and normal are

    F_A,B=p_B-T_AB p_A,
    Q_A,B=partial_nuB p-N_AB p_A,                       (A005.4)

independently of h1,h2. This is not a claim that P_A[-g_A] admits the selected inward K representation. If one insists on correcting by a new K-density, existence of that density is an additional unproved source-range condition. If it DOES exist and corrects the first wall exactly, (A005.3)-(A005.4) still force the same second-wall field.

Thus a procedure that solves the inner whole wall with a free complex source and then treats remaining source coefficients as independent outer-wall controls has no such physical freedom. The conclusion is exact, not a rank count on finitely many moments or a small-gap approximation. It remains true as geometry varies: for each actual A the corrected field is its own U_A[p], so only changing actual geometry can change this physical response.

## Both Cauchy components are tied, with the correct sign

Let Lambda_B^out be B's own full outgoing DtN and q_B[p]=partial_nuB p-Lambda_B^out p_B. Since P_A[p_A] is outgoing on B's entire exterior,

    N_AB p_A=Lambda_B^out(T_AB p_A).

Therefore

    Q_A,B-q_B[p]=Lambda_B^out F_A,B.                    (A005.5)

Both quantities here arise from the actual U_A[p]. This does NOT assert that the first single-layer equation identifies an arbitrary shell normal at interior resonance. A005.5 is lawful because the true outgoing field and first complete wall have already been fixed. It matches the sign in C's MATH004 provenance warning.

If and only if F_A,B=0, this actual U_A has the second complete zero wall; then Q_A,B=q_B[p] and the whole shell is the requested actual (a,b,v) object. Neither F_A,B=0 nor a nearzero with a complete nonlinear correction has been attained here.

## Exact counterexample to coefficient-counting as physical controllability

Choose any nonzero smooth compactly supported complex g in K and set delta sigma=(Delta+1)g. With (Delta+1)Phi=-delta, integration by parts gives

    V_K(delta sigma)=-g.

It is identically zero outside K. The corresponding two real changes
delta h1=Im(exp(-iy3)delta sigma), delta h2=-Re(exp(-iy3)delta sigma)
can be nonzero while EVERY value, normal and farfield coefficient in actual fluid remains unchanged. More generally any two source densities with the same whole A-trace have identical fields throughout A-fluid by (A005.1). Source parameter multiplicity is not independent physical control.

## First unpaid condition and scope

For the constructive route, the first unpaid simultaneous condition remains A003.5: find the real geometry and the complete source so BOTH zero walls are attained with positive gaps. The exact physical return isolates the remaining geometry equation F_A,B=0; it does not solve it, and source parameters at fixed A cannot correct it after the first wall is enforced. There is no root box, attained inverse, normal-return bound uniform over geometry, or nonseparable matched state in this record.

This consequence is based on elementary complete exterior uniqueness. No worldwide or corpus novelty is asserted; C082 already identifies the actual selected trace as indispensable. Its value here is to reject a specific tempting free-source correction of the newly written full generator, with all modes and both Cauchy components retained. No terminal bridge or new uniqueness class is claimed.

## Reproduction

Subtract s from P_A[gamma_A s] and apply outgoing homogeneous Dirichlet uniqueness on the complete connected exterior of A. Substitute g_A, then take whole B-traces and material normals. For the compact counterexample, integrate the fundamental solution twice by parts against g. No numerical calculation, finite spectral model, or model consensus is required.
