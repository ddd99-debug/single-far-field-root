# Compatibility audit: M47, M50 and M51

All comparisons below concern complete mathematical source texts. No native
verdict is used as a premise. No new native request is made for this corollary.

| Item | M47 construction | M50 exclusion / M51 representation | Check |
|---|---|---|---|
| Wavenumber and direction | k=1, d=e_z | Same in M50; specialize M51 k>0 to 1 | Exact |
| Base radii | First two positive j1 zeros a<b | Same first consecutive roots | Exact; not arbitrary roots |
| Base incidence | U0=j1(r)(theta_x+i theta_y) | Same complex dipole | Exact |
| Plane direction | p=exp(i x_z) | Same coefficient-one additive tangent p | Exact |
| Actual first incident coefficient | p-U0 | M50 assumes the same interpolation | Exact |
| First field | W=W_p-U0, additive W_p=p+V_p | W^+=p+V; canonical member is W_p | Same full canonical source bytes |
| First velocities | Real analytic canonical f_R | M50 permits all real smooth first velocities | Includes c=0; no genericity hypothesis |
| Second incident convention | epsilon^2 coefficient v2_star | M50 uses the coefficient v2; M51 I''(0)=2v | Same; no factor-two mismatch |
| Outgoing convention | h_l=j_l+i y_l, Zs=-i beta h_l | Same radiation condition | Z=v2_star+Zs, not purely outgoing |
| Real graph correction | g=h+f+f^2/R | M50 h=g-f-f^2/R | Exact inverse identities |
| Central basis | Full orthonormal harmonics in Cramer's formula | Positive Psi P_l' for the necessary defect | A_l=c_l1/sqrt(N_l); projection of same field |
| Actual quadratic load | Q=f W_p' | Canonical Q_p=f_p W_p' | Exact; not a prescribed noncanonical load |
| Smooth boundary | Complete polynomials/series at both poles | Whole real Dirichlet equations | No division by Psi is needed |
| Far-field strength | Actual O(epsilon^3) in each fixed Cm | M50 excludes o(epsilon^2) in C if v2 is distribution-HG | O(epsilon^3) implies the excluded estimate |
| Parameter scope | Sufficiently small real epsilon | Local C2 curves in each fixed spatial norm | Same common interval type |
| Distribution topology | No such assumption on v2 in M47 | M50 requires it of the second coefficient; M51 tests it | Hypothesis made only for contradiction |
| Original target | Auxiliary varying incidence | Same scope boundary | No fixed-plane pair or full uniqueness |

The complete M50 physical-ray proof uses a two-root additive estimate on
the ray and an explicit subsequence. It does not use the old strict-sector
formula as a boundary value or infer noncancellation from a coefficient
bound. Its incident-to-defect proof uses the exact Re(tau_l) multiplier and
does not replace it by the standing ratio. These distinctions are retained
in the direct contradiction in PROOF.md.

The common M33 canonical construction, M34 range/sign proofs, M39 physical
argument and the M47 global convergence proof have identical source hashes
in the relevant dependency maps. The source-binding script verifies actual
file hashes and the complete embedded source text in the corresponding
public packets.

Read for this synthesis: all three new M50 main proofs and the complete
combined statement; complete M47 construction/statement and its physical
supplements; complete M51 mathematical proof/statement. The relevant older
complete mathematical carrying proofs were independently reviewed earlier
in this same relay, including the complete M46 angular/symbol/transfer
assembly. Their byte bindings are rechecked here; their previous native
labels do not substitute for their proofs.

No first missing implication was found in the composition. The only
conclusion promoted here is the logical consequence for the exact M47
curvature. The corollary itself has not been separately submitted to a
native verifier. The local M51 escape consequence now applies to the actual
curvature without a remaining nonmembership hypothesis. M53 remains outside
this derivation, irrespective of its independent status.
