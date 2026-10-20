# Actual physical collisions are locally finite in the joint parameters

AUTHOR_RESEARCH. Complete candidate proof for fixed delta, independently
testing coordinator005/006. This is not a pointwise answer at an isolated
surviving resonance and is not an accepted result.

## Statement

For the original quartic K and a fixed delta in S^2 define

    C_delta = {(rho,k):0<rho<1, k>0,
               g_K(k,delta) in T_rho E_{rho,k}}.

For every 0<k_-<=k_+<infinity, the set

    C_delta intersect ((0,1) x [k_-,k_+])

is FINITE. The statement includes every multiplicity and every observation
direction. In particular no continuous collision branch exists; all but
finitely many frequencies in each compact positive band exclude the entire
rho family. No assertion says that the finite exceptional set is nonempty,
explicitly located, or already eliminated.

## Dependencies

1. Full physical gluing equivalence in PHYSICAL_TRACE_MATCH.md.
2. The complete ordered spectral construction, small-hole limit and
   thin-shell bound in RESONANCE_LEDGER.md.
3. The independently derived all-frequency physical exclusion for
   0<rho<=rho_0=sqrt(2)/(5r_*) in PHYSICAL_EXCLUSION_SMALL_RHO.md.
   C143 packet002 is its method provenance; no inherited verdict is used.
4. The fixed-K real-analytic complete far field, reconstructed in
   FIXED_PHYSICAL_FOUNDATION.md.

Every carrying proof body will be supplied inside the frozen review proof.
The spectral branch argument needed beyond those bodies is given next.

## 1. Complete local analytic spectral branches

Fix a in (0,1) and use the radial diffeomorphism F_rho from Omega_a to
Omega_rho displayed in RESONANCE_LEDGER. Its coefficients and all spatial
derivatives are real analytic in rho near a; its Jacobian J_rho is positive
and bounded away from zero there. The unitary identification

    (V_rho u)(x)=J_rho(x)^(1/2) u(F_rho(x))

pulls -Delta^D_Omega_rho to a real self-adjoint operator L(rho) on the
fixed L^2(Omega_a). Its common domain is H^2 intersect H_0^1, because
F_rho and its inverse are smooth boundary diffeomorphisms and the
Dirichlet Laplacian has that domain on a smooth bounded shell.
As a map from this domain with its H^2 norm to L^2, L(rho) is analytic.
It has compact resolvent.

Here the standard smooth-domain H^2 estimate has its exact usual
hypotheses: a strongly elliptic second-order divergence operator with
smooth coefficients, homogeneous Dirichlet boundary, and L^2 right side
on a bounded smooth domain. It gives ||u||H2<=C(||Lu||2+||u||2).
It follows locally by tangential difference quotients in flattened
boundary charts and solving the equation for the second normal
derivative, whose ellipticity coefficient is bounded below; interior
difference quotients handle interior charts. A finite partition of unity
absorbs first derivative terms. This applies uniformly for rho near a.

If z is in the resolvent of L(a), factor L(rho)-z through L(a)-z.
The difference composed with (L(a)-z)^-1 tends to zero in L^2 operator
norm. The Neumann series therefore proves analytic resolvent dependence.
For a contour enclosing any finite isolated cluster of L(a), the Riesz
projection is analytic, finite rank, and maps analytically into H^2.
For real rho it is a real orthogonal projection. Project a real basis
of its range at a and multiply by the inverse square root of its analytic
Gram matrix. This produces a real analytic orthonormal frame of the
ENTIRE cluster. The operator restricted to that frame is a real symmetric
analytic finite matrix.

For clarity the local diagonalization fact for such a matrix does not
need a simplicity premise. It follows by induction on its dimension.
If the matrix at a has distinct eigenvalue groups, analytic Riesz
projections and the preceding Gram construction split it into smaller
analytic symmetric blocks. If it is scalar at a, subtract its analytic
scalar trace/dimension. If the remainder is identically zero, any fixed
frame suffices. Otherwise divide by the first nonzero power of rho-a.
The resulting analytic symmetric matrix has nonscalar value at a, so
it splits into strictly smaller blocks. Induction diagonalizes them.
Multiplying back and restoring the scalar term gives analytic eigenvalues
and a complete analytic orthonormal eigenbasis locally, including all
crossings and all repeated eigenvalues.

Thus every local resonance near any fixed positive (rho,k) is on one
of finitely many curves k=sqrt(lambda_j(rho)). These are analytic
BRANCHES, not a false claim that globally ordered eigenvalues are analytic.

## 2. Positive Hadamard matrix, including multiplicity

Let w(rho) be a normalized analytic eigenfunction branch in the physical
shell, obtained by the preceding pullback. Differentiating in the
Eulerian sense gives

    (-Delta-lambda) dot w=lambda' w,
    dot w=-(V.nu_Omega) partial_nuOmega w on the boundary.

The outer wall is fixed. The velocity of x in the inner wall is V=x/rho,
and its outward SHELL normal is -nu_D. Green's identity between dot w
and w (or their complex conjugates for a complex frame) yields

    lambda'(rho)
      =int_partial(rho K) (x.nu_D/rho) |partial_nuD w|^2 dS.  (J1)

The sign is positive. K is strictly star-shaped and x.nu_D/rho>0
everywhere on this compact wall. If the integral vanished, w and its
normal derivative would vanish there. Weak zero extension and UCP
would imply w=0, contradicting normalization. Hence lambda'>0.

At a multiple eigenvalue the full Hermitian form

    Q(w,v)=int_partial(rho K) (x.nu_D/rho)
                      partial_nuD w conjugate(partial_nuD v) dS

is positive definite on the COMPLETE eigenspace by the same argument.
The derivatives of analytic branches are the diagonal values in a frame
diagonalizing this first variation, so none is lost or made zero by a
crossing. Equation (J1) was derived for each analytic branch directly;
no generic multiplicity assumption enters.

## 3. Continuing a branch to a fixed smaller positive rho

Take any local branch through (b,lambda_b), with b>rho_0, and fix
a_0=rho_0/2. Continue it left wherever possible using section1.
By (J1) its eigenvalue remains at most a fixed finite M and at least
lambda_1(K)>0. Only finitely many ordered indices can occur below M:
lambda_n(Omega_rho)>lambda_n(K) and the latter tend to infinity.

Suppose maximal continuation stopped at some c in [a_0,b). Monotonicity
gives a finite limiting eigenvalue lambda_c as rho decreases to c.
Continuity of the finitely many relevant ordered eigenvalues implies
that lambda_c belongs to the spectrum at c. A neighborhood of that
finite cluster has a complete list of analytic branches across c by
section1. Distinct analytic functions in this finite list either agree
identically near c or have no intersections on a sufficiently small
punctured one-sided interval next to c: zeros of their nonzero analytic
differences cannot accumulate at c. On that interval the continued branch
must therefore agree with one of those local analytic branches, throughout
the interval. It extends across c, a contradiction.

The same argument at a_0 extends to a neighborhood of that endpoint.
Hence each branch can be continued real analytically along an interval
containing [a_0,b]. Choices among identical branches do not alter lambda
or the residual used next. There is no assumption of a global ordered
analytic labelling and no uncontrolled passage through infinitely many
crossings accumulating at an interior endpoint.

## 4. Actual full physical residual and nonidentity

Along such a branch put k(rho)=sqrt(lambda(rho)) and define, in L^2(S^2),

    R(rho)=rho A_K(.;rho k(rho),delta)-A_K(.;k(rho),delta).   (J2)

This is exactly A_(rho K)-A_K by physical scale covariance. It uses the
ONE fixed obstacle K and the SAME prescribed direction and unit incident
coefficient at each point. The fixed-K frequency analyticity makes R
real analytic into L^2 locally along the entire continued branch.
Both frequency arguments stay positive. No analytic inverse for an
uncontrolled class of moving obstacles is assumed.

If R vanished on a nonempty open subinterval, the Banach-valued analytic
identity theorem would propagate zero along the continued branch to a_0.
That theorem follows simply by applying continuous linear functionals,
using the scalar identity theorem, and separating points of L^2.
At a_0 the independent small-radius physical theorem forbids exact far
field equality at EVERY positive frequency, including k(a_0).
This contradiction proves that R is not identically zero on any local
resonance branch.

The argument continues a HYPOTHETICAL INTERVAL of equalities by an analytic
identity theorem. It does not continue or iterate one isolated-frequency
equality, differentiate a zero equality away from its actual parameter,
or replace the physical residual by arbitrary spectral coefficients.

## 5. Isolated zeros and compactness

A nonidentically zero real analytic map from an interval to L^2 has
isolated zeros. At any zero, unless all Taylor coefficients vanish,
there is a first nonzero vector coefficient v_m, and
R(t)=(t-t0)^m(v_m+O(t-t0)) in norm. The factor in parentheses stays
nonzero nearby. If all coefficients vanished, identity would give the
already excluded identically-zero case.

Every collision is a shell resonance by gluing. In a neighborhood of
each positive pair, only finitely many complete local spectral branches
can meet a bounded frequency interval, by section1 and the finite
ordered-index bound. Each branch has isolated physical zeros by sections
3--4, even at a repeated eigenvalue. Thus C_delta is locally finite in
(0,1)x(0,infinity).

Finally the small-radius theorem and the thin-shell bound place every
collision in the band [k_-,k_+] inside the compact rectangle

    [rho_0, 1-pi/(k_+ R_max)] x [k_-,k_+].               (J3)

If the right rho endpoint is <=rho_0 the set is empty. Otherwise this
rectangle lies strictly inside the open parameter domain. A locally
finite set has finite intersection with a compact set: finitely many
neighborhoods each meeting it in finitely many points cover the rectangle.
This proves the statement.

## Scope, novelty and first unpaid proposition

This is an actual complete-physical residual result: it rules out a
continuous family of collisions and excludes the entire rho family for
all but finitely many frequencies in each fixed compact positive band.
It does not compute the exceptional frequencies, rule out one isolated
pair, or solve arbitrary fixed-k C152.

The analytic isolation principle is classical. Coordinator006's discussion
of Liu arXiv:2408.10132 concerns a fixed pair of obstacles before an
almost-sure assertion and is only a quantifier diagnostic, not a theorem
used here. No worldwide novelty claim is made.

The first unpaid main-target proposition remains strict nonzero pairing
of the actual annihilator with g_K at the first complete surviving
isolated block, or exact matching with full physical gluing if it vanishes.
No high-frequency theorem is used in this proof.
