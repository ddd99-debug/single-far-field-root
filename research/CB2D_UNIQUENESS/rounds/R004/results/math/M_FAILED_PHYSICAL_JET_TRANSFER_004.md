# R004/M004 — Failed transfer of the physical boundary finite-order estimate

Status: AUTHOR_RESEARCH; exact abstract lemma diagnostic, not a physical counterexample.

## Proposed bridge and its missing hypothesis

R001 B/BOUNDARY_JET_PROOF_001 was read in full. It proves finite vanishing
order for a nontrivial real physical Helmholtz solution with ZERO
Dirichlet data on a whole smooth physical wall arc. Conformal flattening,
odd reflection, and the displayed bounded-potential Carleman estimate
are essential to that proof. It also makes the actual normal zero set
finite. R002 M_DIAGONAL_CORNER_BARRIER_008 was read in full: it uses the
actual zero wall and q != 0 at the PHYSICAL diagonal, as well as H != 0
to select the physical logarithmic sheet.

The new attempted bridge was to use that finite order to continue the
residual W=u0 g-v0 h at an off-diagonal corner of an actual common divisor
H=chi h, H#=chi g. The original source gives smooth one-sided traces, but
it does not give zero Dirichlet data for W on a physical wall arc, nor a
bounded-potential second-order elliptic equation for W in the four-real-
dimensional product. These missing hypotheses cannot be inferred from
smoothness and the individual complex Helmholtz equations.

## Exact test of the overbroad continuation assertion

Here is a nonzero holomorphic solution of the SAME complex Helmholtz
operator, smooth to a characteristic product face and flat there at one
boundary coordinate. This tests only an abstract implication.

Let c=k^2/4>0, 0<alpha<1, and
 D_r={z: Re z>0, |z|<r}.
Use the principal branch on this right half disk and put
 f(z)=exp(-z^(-alpha)).
For |arg z|<=pi/2,
 Re z^(-alpha)>=cos(alpha pi/2)|z|^(-alpha)=c_alpha |z|^(-alpha).
Every derivative of f is bounded by a finite sum of powers of |z|^(-1)
times exp(-c_alpha |z|^(-alpha)); thus f extends smoothly and flatly to
z=0 within the closed right half disk. It is nonzero inside.

Let F_0=f, and for j>=1 define the iterated holomorphic primitives
 F_j(z)=1/(j-1)! integral_0^z (z-zeta)^(j-1) f(zeta) d zeta,
where the integral follows the radial segment. Uniform convergence of
the improper endpoint integral and holomorphic primitive uniqueness
give F_j'=F_(j-1). Direct substitution zeta=t z gives
 |F_j(z)| <= |z|^j exp(-c_alpha |z|^(-alpha))/j!.

Define, with w in any fixed disk,
 V(z,w)=sum_(j>=0) (-c w)^j F_j(z)/j!.                 (1)
The majorant exp(-c_alpha |z|^(-alpha))
times sum_(j>=0)(c|wz|)^j/(j!)^2 proves normal convergence on the open
product and uniform convergence to zero as z->0. For each finite number
of z derivatives, split the series at that derivative order: the finite
initial terms are derivatives of f, all flat; the tail uses lower F_j
with the same factorial bounds. Each finite number of w derivatives
only changes these factorials and a fixed index. Consequently (1) is
C-infinity up to z=0 uniformly on compact w disks, with every joint
derivative zero there.

Termwise differentiation, justified by these bounds, gives
 V_zw=sum_(j>=1) (-c)^j w^(j-1)F_(j-1)/(j-1)!=-c V.
Thus (4 partial_z partial_w+k^2)V=0. Yet V(z,0)=f(z) is not zero.

There is no holomorphic continuation across z=0: restricting a proposed
continuation to w=0 would extend f analytically with all derivatives zero,
and the analytic identity theorem would force f=0. This is impossible.

## Exact applicability limit

This V is NOT the original scattering field, is not asserted to have
a compact Jordan source, and has no required zero physical Dirichlet arc.
It therefore neither refutes the original uniqueness target nor the
R001 finite-order theorem. It refutes only the attempted replacement of
that theorem's physical-wall hypotheses by product holomorphy, complex
Helmholtz and smooth one-sided traces.

The source face Re z=0 is characteristic for the complex principal
symbol 4 xi_z xi_w: its conormal has xi_w=0. At a corner both source
faces retain this issue. No noncharacteristic analytic continuation
theorem can simply remove it. The native search M_SEARCH_003 returned a
noncharacteristic continuation statement and a theorem requiring
analytic boundary/Dirichlet data, neither applicable here; their proofs
were not imported. The displayed construction and symbol calculation
are direct and self-contained.

The actual residual W also contains full source remainders, and it is
not itself supplied with a closed scalar Helmholtz equation. Even a
legitimate physical finite-order assertion for q does not pay either
missing interface. The first unproved step of this attempted bridge is:
the original-source correlations force enough nonflatness and a true
extension domain for W at an off-diagonal corner to apply analytic
curve continuation. No such assertion has been established.

## Reproduction and consequence

Recompute the primitive bound, the twice differentiated series, and the
restriction to w=0. Compare the exact zero-Dirichlet premise in the R001
boundary estimate before trying to transfer it. This failure is separate
from M003's nonlocal curved-reflection correction and from B's full
mixed-action cancellation. None excludes the actual corner tail or
positive mixed mass. General N2, X2 and CB2D remain unresolved.
