# Bounded assessment of MAIN04 and MAIN05

AUTHOR / UNVERIFIED consumer assessment. This file is not part of the
candidate submitted for correctness and supplies no new predecessor.

Both exposed notes were read completely. The local cap/pressure restriction
does not presently provide a specific unused estimate for MAIN04(F4)'s
finite deformation and complete original-wall load, or for W_K,rest.
The source functional retains more information than an unsigned local
energy, but no estimate converting that information to the required signed
remainder has been obtained in this continuation.

Precisely, if the MAIN04 construction uses a smooth multiplier V_tilde
equal to the local V in the collar and to the constant incident direction
d outside a ball, with scalar a_tilde equal to a_sigma locally and zero
outside, the remaining load in that note is

  L_j(s) =
     integral_[(G_j intersect B_R)\closure(Omega_s)] B_(V_tilde,a_tilde)(U_j)
     + integral_Gamma_j(V_tilde.nu_j)|q_j|^2 - P_s.

The complete variable-scalar current used by that construction is
T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
-(1/2)|U_j|^2 grad a_tilde. Its B includes all strain, mass, and
-(Delta a_tilde)|U_j|^2/2 terms. The finite deformation term and the
entire wall remainder in L_j(s) have no sign or absorption estimate from
the frozen local theorem. The forward-loss expression of MAIN04 is not
silently promoted to a new accepted premise here, and the displayed load
is only the exact unclosed quantity to which that note points.

The local theorem bounds P_s and E_s by the same actual cap traces.
It supplies neither a comparison of V.nu_2 with d.nu_2 on the complete
Gamma_2 nor control of the stress in the transition region. The supplied
actual source identity t=Lambda_out u+b_p retains the outgoing response
and the incident-response pairing. It has not provided a bound on L_j(s)
that would turn the negative forward source functional into a
contradiction. The existing local leading jet has C(s)/E_s -> a_sigma,
P_s/E_s=O(s^3), so the local estimate has no small-collar absorption
mechanism erasing its own leading cap energy.

For the rotational consumer the exact missing quantity remains

  W_K,rest =
     integral_(Gamma_2\Gamma_2^s)(K_vec.nu_2)|q_2|^2,

together with the full signed I_K of (K4). The frozen conclusion is the
correlated interval |-I_K-W_K,rest|<=M s P_s. Nothing in the new calculation
bounds the rest of the complete wall torque by a vanishing collar
quantity. Retaining the full b_p does not establish such a bound. Axial
incidence supplies no authorization to discard the radiation quadratic.

The MAIN05 subtraction does not introduce an additional unshared local
coercive term: on the entire collar, both original stresses are those
of the same U because the collar lies in E. The relative tensor vanishes
there. Its possible nonzero contributions remain in the symmetric
difference and in bounded common-fluid components, with the original
fields kept separately. No estimate linking those regions to the
local cap state was derived.

Decision: no concrete unused input for either complete-load estimate was
identified. The inward-dilation sign transfer has the explicit negative
far bulk already included in the frozen theorem. Whether a different
finite-deformation or rotational consumer can work remains uncertain;
this is not a universal negative theorem. No additional long exploration,
new theorem, new N assignment, new incidence or second submission is
recommended on the basis of this assessment alone.
