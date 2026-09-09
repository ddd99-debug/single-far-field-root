# Complete review of the local spectral realization

Reviewer: azimuthal_audit (Peirce), GPT-6 Astra/ultra, 2026-09-09.
Author proof reviewed: `local_spectral_realization/PROOF.md`, SHA
`4830f81d064f97048cd2a981d5c6e958568c3633c44e76342fb6f19ebbc03ab6`.
Statement SHA:
`cc09b51f46485f72dc7cc950ce3745f7cb989308018dbfd2de425e0ae19df624`.

**Conclusion:** no substantive error or missing premise was found in the
stated exact local annular theorem. In particular the moving-plane step
correctly supplies the prescribed full Eulerian first field, and the five
real controls preserve the first boundary velocities while producing an
exact eigenvalue-one eigenspace of dimension at least two. This review is
not a native verifier verdict and does not certify a global physical
scattering realization.

## 1. Scope and evidence read

The complete statement and all nine proof sections were read against exact
snapshots taken at 2026-09-09T00:26:03.217188+00:00. The author source files
were stable during their reads. I did not participate in this new spectral
construction. I did author its older canonical first-order seed and review
several later carrying results, so this is disclosed history-aware review,
not a blind review of the full dependency history.

The complete canonical first-order proof, its finite certificate program
and full saved JSON, the complete curved-incident proof and complete
finite-order realization proof were read. The last full read was split
into two portions after a batched display truncated that item; both
portions were subsequently read. No numerical or verifier program was
executed. The full M48 aggregate is bound and its exact source containment
checked; I do not claim a new complete audit of every unrelated theorem
inside that 533,337-byte aggregate.

The source manifest, primary-source locator and research/source audit were
also read. The external article is used by the author for context; the new
Riesz construction and Hadamard matrix are derived directly. This review
does not claim a new primary-paper retrieval or import a multi-parameter
analytic eigenvector theorem. The author correctly excludes the unread
analytic-boundary continuation source from the conclusion.

## 2. Whole canonical seed and the exact base cluster

The seed is W1=Wp-U0, not Wp. The first-order interpolation field and its
whole boundary equations agree with the complete first-order and curved
proofs. The exact reconstruction

    Wp(R theta)=2 Psi(theta) Re(Psi(theta) K_R(theta_z)),
    f_R=-2 Re(Psi K_R)/kappa_R

is valid at both poles as a Cartesian expression. No division by Psi is
used in this theorem or in its seed. These real functions are analytic.

The actual inward collar is justified by the coefficient estimates,
rather than by an incorrect inference from generic smooth outgoing data.
The written first-order row inequality and bounded infinite inverse give
|X_l|+|Y_l|<=C A^l/l!: polynomially weighted factorial tails preserve this
bound, after enlarging A. The lower bound

    |h_l(a)| >= (2l-1)!! a^(-l-1)

then gives factorial-square bounds for the outgoing coefficients, up to
fixed polynomial normalization factors. On every positive compact radial
interval, the upper Hankel bound is a double factorial times a geometric
factor, and radial derivatives cost finite shifts and powers of l.
Since (2l-1)!!/l!<=2^l, the full outgoing series and all fixed derivatives
converge even inward from a. This supplies an actual neighborhood of the
closed base annulus. The finite inverse JSON alone is not claimed to
prove these tails: the proof includes all tail rows and the two omitted
finite-to-tail entries in the Neumann estimate.

I recomputed the base isolation argument. The positive polynomial Q_l in
the proof satisfies Q_l>Q_1 for l>=2; the phase derivative is 1/Q_l.
Between consecutive real-part zeros a,b, the l=1 phase increases by pi,
so every l>=2 increment lies in (0,pi). Its two-boundary determinant is
therefore nonzero. For l=0 the increment b-a is strictly between pi and
3pi/2 and its determinant is sin(b-a)/(ab), also nonzero. At l=1 the
inner zero of j1 and nonzero y1(a) force the irregular coefficient to
vanish. The kernel at eigenvalue one is exactly the three real modes
j1(r)theta_i. Angular completeness accounts for all modes, not just a
tail or selected azimuths. The normalization H and the three phi_i are
correct. Compact Dirichlet resolvent gives a genuine spectral gap.

## 3. Fixed-domain analytic projection and regularity

The radial map preserves each angular ray. Positivity of its radial value
and radial derivative is sufficient for the claimed global diffeomorphism
of closed annuli; angular derivatives do not destroy injectivity along
different rays. Both properties hold on a single small finite-parameter
neighborhood by compactness. Its Jacobian is positive. The unitary
identification is Q_t u=J_t^(1/2)u composed with T_t, so the gradient of
J_t^(-1/2)v in the stated form is necessary and is included.

The shifted form is analytic V->V*, V=H10, with a uniform coercive inverse
for real small parameters and a holomorphic inverse after complexifying
the finite parameters near zero. Coefficient inverse and square-root
branches stay fixed there. Its restriction to L2 gives the compact
analytic C_t=(A_t+1)^(-1). The contour around 1/2 remains in its resolvent
set by a uniform norm Neumann argument. The Riesz integral is a genuine
projection, of constant rank three; real parameters give a real
orthogonal projection. There is no analytic selection of individual
eigenvalues being assumed at their intersections.

The frame E_t=P_t Phi(Phi*P_t Phi)^(-1/2) is orthonormal and analytic
for real parameters. Expressions with adjoints here are real analytic;
their complexification uses the corresponding analytic coefficient
expressions, rather than claiming that a conjugate transpose of an
arbitrary complex-parameter family is holomorphic.

The higher-regularity step is sound. For each integer s>=0, the fixed
Dirichlet domain H^(s+2) intersect H10 is mapped to H^s by A_t+1. The
H1 inverse and elliptic regularity give surjectivity and uniqueness;
the local inverse identity in these Banach spaces gives analyticity.
Regularity upgrades the same weak inverse. The author need not intersect
an infinite collection of shrinking real parameter intervals merely to
obtain smoothness of each constructed field. Analyticity into each fixed
norm is local at every parameter of the original small interval.

More explicitly, define

    R_(m,t)=(2pi i)^(-1) integral_circle
                         z^(-m)(z-C_t)^(-1) dz.

The contour excludes zero, and holomorphic functional calculus gives
C_t^m R_(m,t)=P_t. Iterating the two-derivative elliptic gain proves
P_t:L2->H^(2m) analytic for every m. Sobolev embedding gives the claimed
parameter analyticity in every fixed C^q norm of the pulled-back field,
including up to both boundaries. This proof requires only fixed-order
regularity and does not assert one bound uniform in all derivative orders.

On this invariant frame let D=E* C E. Then A on the frame is D^(-1)-I,
so the compressed A-I is precisely B=D^(-1)-2I. The factor 2 and sign
in the manuscript are correct. The exact invariant relation
(A-I)E=E B, not just the equality of Rayleigh quotients, is what will
turn the five matrix constraints into true eigenfunctions.

## 4. Full Hadamard matrix and the rank-five control

Differentiate the actual physical frame along any real parameter
direction. Its Eulerian derivative w_i has boundary value
-(V dot nu)partial_nu phi_i and satisfies
(-Delta-1)w_i=sum_j phi_j B'_ji. The derivative of the right-hand frame
does not contribute because B(0)=0. Green's identity therefore gives

    B'_ki=integral_boundary w_i partial_nu phi_k
          =-integral_boundary (V dot nu)
                                partial_nu phi_i partial_nu phi_k.

This computes every off-diagonal entry as well as the diagonal ones.
For the inner radial displacement h_a, V dot nu=-h_a and
partial_nu phi_i=-kappa_a theta_i/sqrt(H). Its contribution is positive
a^2 kappa_a^2/H times integral h_a theta_i theta_j. The outer component
has the opposite overall sign. The inward shell orientation is thus
handled correctly.

Writing gamma=a^2 kappa_a^2/H, I independently obtain the derivative
of (B11,B22,B12,B13,B23) with respect to the five alpha controls:

    gamma * diag_block([[4pi/3, 8pi/15],
                        [4pi/3,-8pi/15]],
                       8pi/15,8pi/15,8pi/15).

The first block has determinant -64pi^2/45, so the full determinant
is -gamma^5 (64pi^2/45)(8pi/15)^3, nonzero. The calculation uses exact
second and fourth sphere moments; no numerical matrix rank or finite
harmonic truncation enters. Five conditions suffice because a real
symmetric three-by-three matrix that annihilates a prescribed real
two-plane has only the unrestricted third diagonal coordinate left.

For the actual epsilon direction, Green's identity with the *given*
Helmholtz field W1 gives B'_epsilon c0=0, where c0=sqrt(H)(1,i,0).
The matrix is real; hence its first two real columns vanish separately,
and symmetry gives all five first constraints. This is a whole-boundary
first-field compatibility, stronger than one scalar flux condition.

## 5. Material and Eulerian derivatives; moving kernel plane

Let U_frame=Q_(epsilon,0)^(-1)E_(epsilon,0)c0. The chain rule yields

    w_frame=E'_epsilon(0)c0
             -V dot grad U0-(div V)U0/2.

Both the material advection and the half-Jacobian term are present.
Since B'_epsilon c0=0, this frame derivative solves Helmholtz and has
the same entire boundary trace as W1. Thus W1-w_frame is an exact
zero-trace eigenfunction and equals Phi c1 for a unique complex c1.
The coefficient c1 is determined before the nonlinear correction.

The frozen proof diagnoses the actual defect of an earlier exploratory
fixed-plane argument: an arbitrary c1 may have a nonzero third
coordinate. Keeping B's kernel in the fixed first-two-coordinate plane
would not keep c0+epsilon c1 in that kernel. This was an author-side
exploratory correction, not a failed mathematical native verdict.

The supplied solution is valid. The real and imaginary parts of
c(epsilon)=c0+epsilon c1 remain independent. Real analytic Gram-Schmidt
and the cross product define O(epsilon) in SO(3), O(0)=I, whose first
two columns span exactly these two vectors. No complex orthogonality or
unjustified normalizing scalar is substituted for this real plane.

Set F to the five entries of O^T B O. Since B(0)=0, all O' terms vanish
in its first derivative. Its alpha derivative is the invertible matrix
above and its epsilon derivative is zero. The finite-dimensional
analytic IFT gives alpha(0)=alpha'(0)=0. Hence B along the corrected
path annihilates c(epsilon) exactly. This is a genuine finite-dimensional
IFT, not an assumed Frechet-space right inverse.

The constructed U=Q^(-1)E c is an exact eigenfunction of eigenvalue one.
Its first derivative is w_frame+Phi c1=W1 because alpha'(0)=0. Thus
the material/Eulerian conversion and moving spectral plane simultaneously
preserve the specified first shape and first field. No condition on the
third perturbed eigenvalue, beyond belonging to the isolated cluster,
is needed. It may remain one; the theorem correctly claims multiplicity
at least two rather than exactly two.

## 6. Entire boundaries, geometry and exact limits

The frame lies in the Dirichlet operator domain. Its trace vanishes on
both whole boundary components; elliptic regularity promotes this from
the Sobolev trace statement to pointwise smooth zero trace everywhere.
The construction is not a finite-mode or away-from-poles boundary match.
The real and imaginary parts of c remain independent, and the real
isometric frame and invertible pullback preserve their independence.

The analytic radial graphs stay positive and strictly separated on one
small parameter interval. They are embedded spheres; each enclosed
radial ball is a bounded one-sided smooth obstacle with connected
exterior. This geometric admissibility does not supply exterior Cauchy
data or an incident/outgoing split for the annular eigenfunction.
The theorem correctly asserts spatial analyticity inside the annulus
and smoothness on its closure, not an unproved uniform external collar.

For a compact K in the base open annulus, K stays in the moving annulus
for small parameters. Smooth inverse maps and the proved pulled-back
regularity justify the Eulerian first derivative in every C^m(K).
Higher coefficients are free to differ from the frozen M47/M48 choices.
Only the canonical first tangent is fixed by this theorem.

There is no exact equal far field or globally entire illumination
conclusion, no prescribed coefficient-one plane at nonzero parameter,
and no graph continuation to one. The original fixed-plane obstacle
uniqueness problem is not resolved. These are essential statement
boundaries, not gaps silently filled by spectral theory.

## 7. Delta from the running native third-pass manuscript

The complete observed native `SPECTRAL_REPAIR_ATTACK.md` was read at
the same snapshot time, SHA
`4e1ace7c661e28ba8d7e62910297a4670cdf02f0ef9028f0ee171aa2f035e98f`.
It was a running output observation, not a terminal result. Any later
version requires its own comparison.

Both constructions use a rank-three isolated real cluster, the full
Hadamard form and five independent real inner-boundary controls. Both
need cluster invariance to turn compressed zero columns into exact
eigenfunctions. Neither uses a simple-eigenbranch theorem to maintain a
double eigenvalue. The native high-resolvent projection formula has the
correct scalar residue: the (N-1)st derivative of (z-c0)^(N-1), divided
by (N-1)!, is one.

Their inputs and resulting guarantees differ:

| Feature | Frozen local spectral theorem | Observed native flat spectral theorem |
| --- | --- | --- |
| Given input | Exact analytic first velocities and one common first Helmholtz field | A common smooth actual Helmholtz family with both traces flat, on a fixed neighborhood |
| Parameter regularity | Analytic | Smooth; controls flat |
| Preserved data | Prescribed first graph and full Eulerian field tangent | Every given graph and field jet |
| Field-matching device | Precomputed c1 and an explicitly moving coefficient two-plane | Boundary lifting, projected quasimodes, an adapted two-vector frame and its coefficient matrix |
| Exact realization | Zero Dirichlet eigenfield on the corrected bounded annulus | Same, conditional on the stronger full-family input |
| Global incident/outgoing realization | Not asserted | Not asserted after spectral repair |

The native adapted frame contains the changing projected quasimode
two-plane from the start. It therefore does not suffer the discarded
fixed-plane/c1 error; its construction differs from appending arbitrary
coefficients to an unrelated fixed kernel. Its flatness proof uses the
spectral complement inverse, a smooth boundary lifting and an ordinary
finite-dimensional IFT. Those mechanisms explain the true added
all-jet conclusion and its stronger hypotheses. The current analytic
first-seed theorem does not prove the native Borel-family input, and the
native smooth conditional theorem does not by itself give the analytic
one-seed statement.

The native document additionally states incidence-kernel and deliberate
flat-dilation nonresonance countertests, with physical scattering-transfer
dependencies. They were read for comparison but are not assertions of
the frozen local spectral candidate. This audit does not stand in for
the prospective complete combined M55 review or verify its unprovided
full Borel/scattering dependency chain.

## 8. Audit status and execution boundary

No mathematical correction to the frozen statement or proof is requested.
The bounded account interruption reported by the root is an execution
matter and does not supply any mathematical verdict; this review did not
read, resume or count a M56 verifier response. No account action was
taken. Likewise this written independent audit is not itself a fresh
native result, formalization or publication gate.

The companion binding record checks all six author source entries,
the complete normalized containment of the five specified source files
within M48, and the exact observed/frozen bytes. No numerical script was
rerun. Only this new review directory was written. Git, publication,
Goal/B actions and live process control were not used.
