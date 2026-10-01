# Separate nonauthor audit of C091 author follow-through

Terminal verdict: CHECKPOINT. Original full problem remains UNRESOLVED.

These notes are outside the frozen selected theorem and outside any service acceptance of that theorem. This review adds no new theorem or repair authorship. It independently checks the supplied calculations and their declared failures.

The complete A1 ATTEMPT_FULL.md inspected here has SHA256 20ccf6c988bd18a18331d5732e18dffd45edf873b423d4e77feb7d14aeabd8fe. The complete A2 HALVING_FOLLOWTHROUGH.md has SHA256 7b99b4e1d6ea838e248b4425c0a707065fb7be7ae87a3feb3d3309975f615838.

## A1: actual incoming field and failed stationarity contradiction

No mathematical gap was identified in the displayed diagnostic calculations.

The latitude integral has sphere measure dphi dt. Two integrations by parts give the incoming coefficient (2pi i/k) conjugate(R(omega))/r and its opposite outgoing coefficient. Thus alpha=8pi^2 i/k is correct for the 1/(4pi r) normalization. The differentiated remainder is needed and included. Subtracting alpha conjugate(W) cancels the incoming part only on the actual common exterior where W exists; the note explicitly does not propagate this conclusion into bounded common-fluid components or through material.

For Z_j=(e^{ikr}C_j+e^{-ikr}B)/(4pi r)+O(r^-2), the imaginary outer flux is k(||C_j||^2-||B||^2)/(16pi^2). The incoming/outgoing cross term is real, since it is ik times a complex number minus its conjugate. Zero whole-wall trace gives zero inner flux. Equation (3.3) therefore retains both norms and does not incorrectly conclude that the outgoing field vanishes.

When R is nonzero, a nonzero open set contains a direction with 0<|omega dot d|<1. At that direction the two absolute frequencies k(1+t) and k(1-t) are nonzero and distinct. Their real trigonometric sum has zero mean and positive mean square because B is nonzero. The boundedness/mean-square argument forces positive and negative excursions bounded away from zero arbitrarily far out. The O(1/r) error after multiplying the physical product by 4pi r does not affect those signs. This is a test using the actual full Herglotz incidence and actual outgoing responses. It is not a realized stationary obstacle pair.

The bilinear reciprocal relation has the correct signs and no additional 4pi. At -d, the shared incoming coefficient cancels between the two adjoints, so multiplying their difference by the original plane gives ||R||^2/(4pi r)+O(r^-2). This backward positive difference is consistent with the separate oblique sign changes.

The local quotient calculation is also consistent. For outward distance t, the third normal coefficient follows by differentiating the normal-coordinate Helmholtz equation; the derivative of the tangential Laplacian applied to the zero wall trace contributes zero. With zeta=i b conjugate(q), division on a patch where q is bounded away from zero gives the displayed quotient Taylor expansion, real wall value b and zero first normal derivative. Direct differentiation gives div(conjugate(U)^2 grad V)=0. Its real and imaginary parts remain coupled with the stated signs.

At a stationary wall, Re(q zeta)=0 eliminates the second- and third-order product coefficients. Applying the surface Laplacian to that same identity gives the fourth-order coefficient (1/3)Re(grad q dot grad zeta); on the phase patch this is -(1/3)|q|^2 grad b dot grad theta. No pointwise sign is supplied by stationarity. At q=0 the note does not divide.

The actual plane-dominated exterior is zero-free for sufficiently large radius, but conjugate(U)^2 has phase e^{-2iks}+O(1/s) along x=sd. For every fixed unit complex c it has both positive and negative rotated real parts on arbitrarily distant open balls. A real smooth test supported in either ball yields the corresponding sign of the weighted Dirichlet form. Thus constant-phase accretivity is genuinely false for this actual coefficient, even in that zero-free region. This only defeats the proposed constant-phase coercive energy argument; it does not defeat every possible estimate for the coupled system.

The first unsupported P implication is exactly the passage from simultaneous whole-wall Re(q_j zeta_j)=0 to a global restriction forcing the actual incoming coefficient B=alpha conjugate(R) to vanish. In particular, replacing the p-weight in the exact residual identity by q times an unproved real function is unsupported. The lack of that global implication is distinct from the explicitly false constant-phase accretivity claim. No nonzero stationary pair, P refutation, or P proof is obtained.

## A2: actual finite contraction and diagonal endpoint

No mathematical gap was identified in the halving calculation. For a fixed n, the estimates used in frozen proof equations (6), (17) and (20) hold for every smaller positive amplitude. Since chi(t/2)=chi(t)/2, the exact norm ratio is at most (1/2)(1+chi/4)/(1-chi/2), increasing on the indicated nonnegative interval. At chi=1/64 it equals 257/508, strictly less than 51/100. The same pairing bound makes E(t) strictly increasing with t>0, so each decreasing-amplitude segment gives actual descent.

The geometric-series sum of C^m increment norms equals t_n||h_n||C^m for each fixed m. These are actual safe analytic shapes, and the limiting graph is exactly zero. The positive and negative lobes make each positive-amplitude pair mutually noncontained. At a positive global maximum of h_n the outer radial point has distance t||h_n||infinity from the original ball, proving the asserted Hausdorff equality; the radial upper bound holds throughout. Distinctness therefore disappears at the limit even though regularity and finite total cost do not.

The relative L^2 cost is at least 64/(129 alpha_n). The all-mode sphere multiplier bound gives alpha_n<=C_0/((2n-1)!!) on the azimuthal sector; this bound uses the physical a^2 measure just as in the selected proof. Thus the across-n cost obstruction is consistent with a finite cost for every one fixed n. The direction is a known geometric return, not a uniform inverse for arbitrary residuals or a heat-gradient step.

The note correctly prevents the false inference from actual contraction plus summable C-infinity cost to a distinct zero endpoint. Its exact endpoint is (D0,D0). The remaining construction-route arrow is preservation of positive distinctness during sufficient correction, not an omitted contraction estimate for this family. These claims are reviewed author follow-through and are not added to the selected service statement.

## Reproduction and scope

Read the two pinned notes in full and the pinned selected proof. The checks above require only symbolic expansions, exact rational inequalities, the complete C090 direct-scattering foundation, and the already supplied all-mode sphere estimate. No floating computation, new scattering solve, external theorem repair, model helper, verifier, formalization or author-file edit was performed in this addendum.
