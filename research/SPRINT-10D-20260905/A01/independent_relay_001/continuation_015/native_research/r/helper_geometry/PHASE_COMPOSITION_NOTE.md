# Geometry compatibility with the root's phase test

This note checks only the support and regularity facts requested by the root. It is not an independent verifier report and does not prove unrestricted uniqueness.

The discrepancy construction gives a bounded open Omega, U in H^1(Omega) intersect C(closure(Omega)), U smooth in Omega, and U = 0 on the entire topological boundary. Let V be a connected component of {x in Omega: U(x) != 0}, and put rho = |U|.

For every delta > 0, K_delta = {x in V: rho(x) >= delta} is compactly contained in V. To see this, take any sequence in K_delta converging in the compact closure of Omega. Continuity gives rho >= delta at the limit, so the zero boundary condition places the limit inside Omega. A small ball around that limit lies in {U != 0}; since it meets V, connectedness puts the ball in V. Thus the limit lies in K_delta. The set is compact and contained in the open set V, so it has positive distance from its complement.

Consequently, if U = rho exp(i phi) admits a smooth real single-valued phase on V, and chi is smooth with chi(s)=0 for s <= 1 and chi(s)=1 for s >= 2, then

    chi(rho/delta) arctan(phi)

is a valid compactly supported smooth test function on V (with the available C^2 regularity being already enough). The phase is bounded with bounded derivatives on this compact support. Arbitrary tangencies of the original obstacle boundaries do not affect this fact.

On the transition layer delta < rho < 2 delta one has |J| <= rho |grad U|, |grad rho| <= |grad U|, and |arctan phi| <= pi/2. Hence the cutoff-derivative integral in the root's div(J)=0 identity is bounded by a constant independent of delta times

    integral_(V intersect {0<rho<2 delta}) |grad U|^2.

This tends to zero by dominated convergence and U in H^1(Omega). No boundary normal or divergence theorem on the rough boundary of Omega or V is required: all tests are compactly supported in V.
