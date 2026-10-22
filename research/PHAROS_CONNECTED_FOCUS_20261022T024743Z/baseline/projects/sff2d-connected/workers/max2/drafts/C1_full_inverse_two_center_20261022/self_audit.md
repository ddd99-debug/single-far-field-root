# Self-audit of the complete C1 inverse unit

Status: AUTHOR proof, not a verifier verdict. No fact_submit is authorized
in this assignment and none has been called. The manuscript asserts a
complete result, not a conditional estimate; its truth is not promoted
to the fact graph by this self-audit.

The precise new output is a full supported H^(-1) to local H^1 inverse
with exponent beta=1, uniform over the exact native9b family, followed
by its actual residual consumer in the same unit. The first unaccepted
step is independent review and the separately authorized native gate
for this whole statement/proof. The first mathematical consumer still
outside this unit is the exact h_minus+h_plus response.

## Geometry and domain checks

1. The two-center construction uses the actual rays and the actual
short edge. In the orthonormal leg basis the vertices are (aD,0) and
(0,bD), with a^2+b^2=1. The virtual vertex Q is behind both nodes.
The auxiliary set K is only a description of the two fluid sides;
it is not a replacement physical obstacle or an extra boundary.

2. The two dilation centers differ by exactly D. The vector-field
transition is on a fixed small multiple of R, strictly before the
actual free tips because every M_e>=R/32. Both nodes and the short
panel are in the constant part of the transition for all sufficiently
large R. The proof gives an explicit fixed epsilon=1/512.

3. X jumps only across the actual removed screen. Its two definitions
agree on every transparent continuation beyond the finite tips, since
the cutoff is zero there. Its derivatives are classical on Omega.
There is no global-plane derivative of a discontinuous extension and
no omitted interface commutator. Cutting along artificial extensions
for integration gives equal and opposite fluxes there.

4. All six face signs are calculated. Both panel faces contribute
-abD, both inner leg faces contribute zero, and the outer leg faces
contribute -bD chi and -aD chi. Thus the sign is independent of wave
illumination, direction, phase, or source placement.

5. Both sectors at each node are retained. Their four angles are
5pi/4-phi, 3pi/4+phi, 5pi/4+phi, 3pi/4-phi. The smallest regular
exponent is at least 12/17>1/2. Their small-circle fluxes vanish.

6. A free tip is not treated as another exponent strictly above 1/2.
The exact leading slit mode is A_E sqrt(rho)sin(vartheta/2). Its
punctured-domain flux is -pi|E-Q||A_E|^2/2. The manuscript retains
this generally nonzero, favorable term. The normal derivative need
not be L^2 at the tip; the weighted face coefficient is identically
zero there. This is the main endpoint check.

7. No Baskin–Wunsch cone theorem is invoked. There is consequently no
unverified no-three-cone claim, cone-copy identification, or compact
macro-family claim. The energy identity is on the complete physical
solution, with every local fluid sector and both finite tips included.
It does not expand into or discard repeated ray itineraries. The C3
geometric-chain issue is not transferred to this screen.

## Identity, radiation, and inverse checks

8. The interior multiplier is X.grad+1/2-iS on the entire truncated
domain, with a constant S equal to the enclosing-circle radius about
Q. Its bulk form is at least half the physical H^1 energy because
DX-I=O(D/R)=O(R^(-1/2)). The proof displays the exact tensor and mass
coefficients before estimating them.

9. On the enclosing circle it matches the radial Morawetz-Ludwig flux.
The external identity integrates over all radii S<r<infinity and
equals minus the integral of |partial_r U-iU|^2+|grad_tan U|^2.
This keeps the complete two-dimensional outgoing tail and both
Cauchy components. No high-frequency or finite-time truncation is used.

10. L^2 forcing is handled first for compact smooth loads away from
the screen. Their actual solution is supplied by a free particular
field plus native9b's full finite-screen Dirichlet solution. Local
homogeneity then justifies the exact vertex expansions. The resulting
estimate is uniform in the load; approximations remove this temporary
smoothness restriction.

11. The negative norm is the full dual of the zero-Dirichlet H^1 form
space, with its inhomogeneous physical energy norm. The proof does
not quietly replace it by an easier prescribed-density norm. Incoming
adjoint duality first yields H^(-1) to L^2, and a weak squared-cutoff
test gives H^(-1) to H^1. Test vectors have zero trace on both faces.

12. The dense-force argument is given using the H^1 Riesz map and
compact smooth approximation of its representing vector. A fixed
larger R-scale cutoff preserves support and convergence in the exact
dual norm. The outgoing condition survives by the complete free
commutator identity outside the screen and source, not by a bare
local compactness assertion. The same-order domain chain is explicit.

13. No full resolvent is asserted to gain arbitrarily many domain
orders. Higher central derivatives are obtained only after the force
and screen have been separated from a fixed observation ball and the
field is homogeneous there. The free source's logarithmic singularity
is untouched.

## Actual-source consumer checks

14. A common global H^1 lift is cut off in an annulus containing the
entire screen and avoiding fixed central balls. Its norm remains
controlled uniformly. Its weak Helmholtz defect is in the stated
energy dual with norm at most the lift's H^1 norm. The exact identity
D_T[-g]=R_+[(Delta+1)Lg]-Lg follows from common-trace uniqueness.
This establishes the application to every common trace, not only e_R.

15. The only residual inserted is native9b's e_R=e_far+e_cl^(1).
All original far-leg tails and all four new tails are retained through
the predecessor's common lift. The resulting actual response is
O(R^(-1/2)sqrt(log(2+R))) with no hidden angular cutoff.

16. Rigid translation follows by exact uniqueness covariance of the
whole inverse. The first derivative is (i eta-n.grad) on the translated
field. Both the field and its derivative are controlled on a slightly
larger fixed central ball. No material inverse variation is omitted.

17. The signed Bessel coefficient estimate is proved for every large
order and the remaining finite orders are bounded individually. The
complex extension uses both independent signs and is summed absolutely
on every fixed ball after choosing a larger real observation radius.
There is no finite-dimensional replacement of X_a or Z_K.

18. The final equality is exactly native9b's full source identity,
with W_R=-<A_R^(-1)Phi_x,e_R>. It reads
s_T[p]-g_R=-<A_R^(-1)Phi_x,h_minus+h_plus>+E_R. The tip pair has not
been included in E_R. Native9b's positive opposite-leg L^2 mass remains
an explicit scope boundary, not an assumed cancellation.

19. Physical normalization keeps fixed k,d and coefficient one. Fixed
dilation/rotation only alters constants. The physical translation
derivative has its factor k, and physical mode weights become ka.
There is no uniform assertion as k tends to zero.

## Stress tests and route assessment

The dangerous test was the crack-tip mode: declaring all puncture fluxes
zero would have been false, but its explicitly computed sign is favorable.
A second test was continuation of the side-dependent vector field across
the missing parts of the infinite rays: it is smooth there because its
correction has already vanished. A third test was arbitrary H^(-1)
forcing, which cannot be paired directly with X.grad U; the adjoint
and weak-test route handles the exact energy dual instead.

A scale sanity check also rules out an accidental O(1) claim. In a
central ball of radius delta R disjoint from the remote screen, let
U_R=chi_fixed(x/(delta R))exp(ix1), with chi_fixed nonzero and compact.
This is a compactly supported outgoing zero-trace solution with
F_R=(Delta+1)U_R. In two dimensions ||U_R||_H1 is bounded below by cR,
while ||F_R||_L2<=C and hence ||F_R||_(H_R^*)<=C. Thus a uniform
full inverse exponent smaller than one is impossible for these growing
source/observation balls. This check uses a free central supported
force, not a replacement physical source for the residual application.

No counterexample to the beta=1 theorem was found in these checks.
That is an author audit, not verification. The direct route is worth
continuing: yes. Recommended next step: main's complete independent
review of the statement, the two-sided multiplier, the nonzero crack-tip
term, and the supported-dual extension, followed by the separately
authorized gate for this whole unit. The fallback conic gluing plan is
unneeded for this result; no gluing error or Neumann inverse is claimed.

No mathematical computation, sub-agent, native submission, model/account
change, other-project access, or external message was used. The current
TASK is unchanged. This author delivery ends the assigned round; it
does not start the unpaid tip-response successor.
