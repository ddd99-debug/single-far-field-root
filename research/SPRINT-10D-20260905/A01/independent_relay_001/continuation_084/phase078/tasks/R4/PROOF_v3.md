# Complete author proof of STATEMENT_v2(A)-(C)

## 0. Hypotheses, dependencies, and novelty boundary

The original actual response U=p+s, its fixed smooth boundary regularity, outgoing Green representation, Rellich implication and interior analytic continuation are the standard fixed-obstacle foundations proved in full in `phase_059/P.md`, final appendix F; that exact full proof was read. The same file sections1-3 proves the full-chamber finite annihilator and incident-axis necessity. Those are reused dependencies, not new discoveries. The new implication is finite exact azimuthal response => actual original obstacle symmetry. A complete argument is given below, including the reused steps needed to identify its scope.

Analytic continuation means continuation of a function already defined on the ACTUAL connected exterior G_D. A Helmholtz solution is real analytic there: exp(kt)w(x) is harmonic in one more real variable, and harmonic mean-value derivative estimates imply local analyticity. Thus an interior identity propagates along overlapping balls. We never evaluate U in D and never zero-extend a differentiated field as a homogeneous solution.

Every fixed angular derivative of an outgoing smooth field has the full expansion

    L^j s(o+r theta)=exp(ikr)/r A_j(theta)+O(r^-2),

uniformly with any fixed number of angular derivatives. This follows by differentiating the exterior Green representation on a fixed enclosing sphere; BOTH its value and normal density occur. L differentiates angle at fixed r, so its growing Cartesian coefficients do not lose decay. The amplitudes are real analytic in theta, as follows from the compact-boundary exponential kernel representation. A zero full far field implies an outgoing field is zero outside the sphere by its full spherical expansion, then zero on its actual connected domain. These are precisely the foundation uses below.

## 1. Global identity and unchanged incidence

Euclidean rotations commute with the Laplacian. Equivalently, the first derivatives of b(x)=a cross(x-o) form a constant skew matrix, giving [Delta,L]=0. Hence P_J(L)U is a Helmholtz solution on G_D, even when rotating a point would leave G_D. It is a local differential expression, not evaluation at that rotated point. Its assumed open zero implies

    P_J(L)U=0 throughout G_D.                                      (1)

If d is not parallel to a, beta(x)=[a cross(x-o)] dot d is a nonzero linear form. Induction gives

    P_J(L)p = p times a polynomial whose top homogeneous term
              is (ik beta(x))^(2J+1).

Indeed L acting on a polynomial preserves degree whereas the derivative of p multiplies by ik beta and raises degree. On a ray where beta is nonzero the magnitude grows as r^(2J+1). By the outgoing expansion P_J(L)s=O(r^-1), contradicting (1). Therefore d=+a or -a, and Lp=0. The original plane was never replaced or renormalized.

## 2. Exact spectral projectors in the actual exterior

For m in {-J,...,J}, define the Lagrange polynomial

    Pi_m(z)=product_(n=-J,...,J; n!=m) (z-in)/(im-in),
    v_m=Pi_m(L)U.

Elementary polynomial division and (1) give

    U=sum_m v_m,       Lv_m=im v_m.                                (2)

Every v_m solves Helmholtz on G_D. For m!=0, v_m=Pi_m(L)s is outgoing because Pi_m(0)=0. For m=0, v_0=p+Pi_0(L)s. All are smooth to every physical boundary component. This is the exact decomposition of the actual field under (1), not a finite approximation to a general response.

The projectors v_m are globally defined Cartesian differential expressions on the ACTUAL exterior, including the rotation axis. No choice of azimuth, evaluation through a solid, or global orbit completion is used. For any interior point, a sufficiently short rotation segment remains in G_D, and (2) gives v_m(R_t x)=exp(imt)v_m(x) along that segment. This local identity is all the flow algebra requires.

We discard indices for which v_m is identically zero on G_D. The index0 is not discarded because v_0=p+O(r^-1). Let M>=0 be the largest retained positive index, or0 if none, and N>=0 the largest absolute value of a retained negative index, or0 if none. Coefficients between -N and M may be zero. These ACTUAL extreme degrees are used in every resultant below; padding by an identically zero outer coefficient would create a false resultant and is not allowed.

## 3. A transverse physical zero wall gives a global resultant identity

Suppose there is a point x0 in boundary(D) with b(x0) dot nu_D(x0)!=0. Necessarily x0 is off ell. On a small smooth wall patch S the same transversality holds. The total field is zero on this entire patch.

First handle M=N=0. Then LU=0, and the one-sided flow of b takes S into an open fluid set. U is constant along each such orbit and has zero wall limit; hence U vanishes on an open part of G_D. Analytic continuation contradicts U=p+O(r^-1). Thus a transverse patch is impossible in this case.

Now M+N>0. For x in G_D define ordinary complex polynomials in an independent variable z:

    F_x(z)=sum_(m=-N)^M v_m(x) z^(m+N),
    H_x(z)=sum_(m=-N)^M conjugate(v_m(x)) z^(M-m).     (4)

Both have degree at most K=M+N. Define R(x) to be their Sylvester resultant using degree K for both. It is a polynomial in their coefficients, so it is real analytic on G_D and smooth from the fluid side at S. It satisfies LR=0. Here is the full algebra, avoiding any global azimuth section. On every short fluid rotation segment, (2) gives

    F_(R_t x)(z)=exp(-iNt) F_x(exp(it)z),
    H_(R_t x)(z)=exp(-iMt) H_x(exp(it)z).

For two degree-K polynomials, multiplying them by scalars alpha,beta multiplies their resultant by alpha^K beta^K, while replacing z by lambda z in both multiplies it by lambda^(K^2). These identities follow directly from the determinant or from the products of root differences, and extend polynomially to coefficient specializations with degree drops. In the displayed flow, the scalar factor exp(-i(N+M)Kt)=exp(-iK^2 t) exactly cancels the variable factor exp(iK^2 t). Thus R(R_t x)=R(x) locally, proving LR=0 throughout G_D. The elementary resultant property needed is: two degree-K polynomials with nonzero leading coefficients have resultant zero iff they have a common complex root; if their coefficients specialize to polynomials having a common finite root, their Sylvester resultant is zero even if a leading coefficient drops. This follows from the Sylvester map (A,B) -> A F+B H and ordinary polynomial division (or Bezout's Euclidean algorithm).

At x in S the number z=1 is a common root of F_x and H_x: their values there are U(x) and conjugate(U(x)), respectively. Thus R=0 on S.

The map (y,t) -> R_t y from S times a sufficiently small one-sided t interval into the fluid is a local diffeomorphism, since b is transverse to S. LR=0 and the continuous wall trace show R(R_t y)=R(y)=0. Its image contains a nonempty open subset of G_D. The real-analytic identity theorem on the ACTUAL connected exterior therefore gives

    R=0 throughout G_D.                                           (5)

This step uses the true physical zero wall, not a guessed auxiliary wall. It does not assume the wall analytic, does not divide by its normal derivative, and includes singular Cauchy zeros automatically.

## 4. Exterior angular amplitudes and a controllable radial phase

The physical outgoing expansion, after each fixed polynomial projector, gives for every unit vector theta,

    v_0(o+r theta)=p(o+r theta)+exp(ikr)/r a_0(theta)+O(r^-2),
    v_m(o+r theta)=exp(ikr)/r a_m(theta)+O(r^-2), m!=0.             (6)

Every a_m is real analytic on S^2. If a retained nonzero m had a_m identically zero, Rellich would make v_m identically zero on G_D, contrary to retention. A nonzero real-analytic function on the connected sphere cannot vanish on an open set. Select one direction theta different from d for which a_M(theta)!=0 whenever M>0 and a_-N(theta)!=0 whenever N>0. The complements of their zero sets are open and dense, so this simultaneous choice is possible. The actual plane along this ray is exactly

    p(o+r theta)=exp(ik o dot d) exp(ik r theta dot d).

The direction theta is fixed below. No transformation of the incident amplitude has occurred.

Divide all v_m(o+r theta) by p(o+r theta) at this fixed theta, and put

    eta(r)=exp(ikr)/p(r,theta),  |eta(r)|=1,
    c_0(r)=1+O(r^-1),
    c_m(r)=eta(r) a_m/r+O(r^-2), m!=0.                            (7)

The angular value theta is fixed for the rest of the proof. Since 1-theta dot d>0, eta(r)=exp(ik r(1-theta dot d)-ik o dot d) runs periodically through every unit complex phase as r grows. Thus any desired eta_* on the unit circle is attained along an unbounded sequence r_j. Multiplying F by p^-1 and H by conjugate(p)^-1 leaves their common roots unchanged. Their two Laurent equations at any nonzero common root are

    sum c_m(r) z^m=0,
    sum conjugate(c_m(r)) z^-m=0.                               (8)

For all sufficiently large r the leading coefficients of the ordinary polynomials in (4) are nonzero: an actual nonzero extreme has the nonzero leading amplitude in (6), and a zero extreme means v0~p. Their constant coefficients are likewise nonzero. Thus (5) supplies a genuine finite nonzero common root for EVERY sufficiently large r. Roots at zero due to arbitrary degree padding or roots at infinity due to a vanished leading coefficient are absent here.

## 5. Complete hostile analysis of the common roots

Fix a unit eta_* and choose r_j -> infinity with eta(r_j)=eta_*. For each j choose a common nonzero root z_j supplied by (5). On any compact annulus 0<epsilon<=|z|<=epsilon^-1 the first Laurent polynomial in (8) converges uniformly to1 by (7). Consequently, after passing to a subsequence, either |z_j|->infinity or |z_j|->0. These include the off-unit-circle roots; they are not discarded.

### 5a. Roots tending to infinity

If M=0, every nonconstant term of the first equation (8) tends to zero when |z_j|->infinity, contradicting c0->1. Hence M>0. Uniformly for |z|->infinity, the finitely many nonzero-index terms in that equation obey

    sum_(m!=0) c_m z^m = c_M z^M(1+o(1)),

because c_M=(eta_* a_M/r_j)(1+O(r_j^-1)), every ratio c_m/c_M with m!=0 is bounded, and z^{m-M}->0 for m<M with m!=0. It follows from the first equation that

    z_j^M/r_j -> -eta_*^-1/a_M.                                 (9)

The second equation has largest positive exponent N. If N=0 it cannot vanish at infinity. Otherwise the same finite-degree argument gives

    z_j^N/r_j -> -eta_*/conjugate(a_-N).                         (10)

Taking absolute values of (9)-(10) shows M=N: if they differed, |z_j|^{M-N} would tend to a finite nonzero number while |z_j|->infinity. Write their common value q>0. Comparing the complex limits gives the necessary exceptional-phase relation

    eta_*^2=conjugate(a_-q)/a_q.                                (11)

### 5b. Roots tending to zero

Apply the preceding argument to w_j=1/z_j and interchange the positive/negative extremes. Such roots require N>0, M>0 and M=N=q. Their necessary relation is

    eta_*^2=conjugate(a_q)/a_-q.                                (12)

Equivalently the two limits are z_j^-N/r_j -> -eta_*^-1/a_-N and z_j^-M/r_j -> -eta_*/conjugate(a_M). All finite coefficients and all inverse powers have been retained.

If M!=N, no common-root subsequence is possible for any phase. If M=N=q, choose eta_* on the unit circle so that its square differs from BOTH fixed numbers in (11)-(12). There are at most four prohibited eta_* values, and often none when the right-hand sides do not have modulus1. For that permitted phase neither root escape is possible. In all cases this contradicts the common root required for each r_j.

Thus a transverse physical boundary patch is impossible whenever (1) holds. Notice why a bare resultant would have been insufficient: common reciprocal roots may lie off the unit circle, but (9)-(12) show that the actual outgoing radial phase prevents their persistence at all large radii.

## 6. From tangency of the entire wall to actual obstacle symmetry

We have shown b dot nu_D=0 on all of boundary(D). At points on ell, b=0 so this statement is automatic. The smooth vector field b is tangent to the compact smooth boundary manifold. Its global flow R_t therefore preserves that manifold: solve the restricted smooth ODE on the compact manifold and use uniqueness of the ambient ODE. An orbit beginning inside D cannot leave D, since a first boundary hit followed backward by the same boundary-preserving flow would put its initial point on the boundary. Reversing time gives R_t D=D for every t. This works with every original component and topology and needs no finite intersection decomposition.

The already established alignment Lp=0 means U(R_t x) solves the same actual exterior Dirichlet problem with the same coefficient-one plane and outgoing remainder. Exterior uniqueness gives U(R_t x)=U(x), hence LU=0 throughout G_D. This proves A, including J=0. No prior assertion that a rotational differential operator preserves the physical boundary was made; that preservation is a conclusion.

## 7. Exact whole-chamber dependency and direct original-pair use

The full phase059 statement A and proof sections1-3 were read. The exact part used is: for a nonempty bounded connected smooth rotational Omega in G_D with U smooth and zero on its entire boundary, put R_perp=sup_Omega|a cross(x-o)| and J=floor(k R_perp). Then P_J(L)U=0 throughout G_D. It assumes neither simple spectrum nor a single chosen eigenmode. Its proof is as follows. The full Dirichlet k^2 eigenspace is finite dimensional by compact H_0^1(Omega)->L2(Omega). Rotations act unitarily on it, so its generator has eigenvalues im with integer m. For a corresponding eigenfield v,

    m^2||v||_2^2=||Lv||_2^2 <= R_perp^2||grad v||_2^2
                            = k^2 R_perp^2||v||_2^2.

Hence |m|<=J and P_J annihilates the ENTIRE space. U restricted to Omega belongs to this space by its whole Dirichlet trace and Green's identity. P_J(L)U is then zero on Omega and continues in the actual connected G_D as in section1. This recalls the carrying argument, not a new proof of a substitute finite-mode problem. Applying new A gives B with no eigenspace multiplicity qualification.

For C, suppose first that the actual U_D1 were zero on the whole boundary(B). The full shell Omega=B minus closure(A) lies in G_D1 and is disjoint from C. U_D1 is zero on both boundary(A) and boundary(B), with the requisite smoothness. Thus B forces d parallel to a and D1 invariant under every R_t. Since A itself is invariant and closure(C) is disjoint from closure(B),

    C=D1 minus closure(A).

Applying R_t gives R_t C=C. This contradicts either of the two alternatives assumed in C. The continuous nonzero trace on the compact smooth boundary(B) therefore has a strictly positive L2 norm.

If the two full complex far fields were equal, their outgoing difference would vanish outside a large sphere by Rellich. Because D1 is contained in D2 and the actual exterior G_D2 is connected, continuation gives U_D1=U_D2 on all G_D2. The exterior trace on boundary(B) would then be zero, a contradiction. C has nowhere been filled, removed, made source free, or replaced by a ball. No field was evaluated in C or in the inaccessible interior of either obstacle. The entire original pair remains the subject of the argument.

## 8. Sources, caps, scope, and reproducibility

For any smooth exterior homogeneous Helmholtz solution w, satisfying (Delta+k^2)w=0 in the exterior and having boundary trace g, zero extension through a physical obstacle has, for compactly supported test psi, the complete signed source

    <(Delta+k^2)w_ext,psi>
       =integral_boundary(D) [partial_nuD w psi - g partial_nuD psi].

The actual U has g=0 and retains its normal layer on EVERY component, including C. The differentiated v_m generally have nonzero boundary values, so their double-layer terms would remain if extended. No extension is used in the proof. Both Cauchy densities also remain in the exterior Green representation used for (6). The chamber step uses all boundary(A) and boundary(B), with no artificial cap omitted. The argument has no hidden common-fluid comparison and asserts no equality outside the actual domains where Rellich plus connectedness justify it. On an exterior truncation sphere the physical relation remains (partial_r-Lambda_out)U=(partial_r-Lambda_out)p; the oscillating factor eta in (7) is exactly this unchanged nonhomogeneous incidence.

This is a new scoped restriction on an actual original response and on the specified original-pair class. It neither realizes a non-diagonal same-data pair nor proves uniqueness for arbitrary geometry. The first open original arrow is exclusion or realization of a second complete zero wall when no exact rotational-chamber annihilator is available (including the still-unresolved aligned fully rotational case).

Reproduce analytically by checking the projectors (2), the invariant boundary-to-resultant propagation (4)-(5), and both extreme-root asymptotics (9)-(12). `exact_polynomial_tests.py` supplies exact rational-arithmetic hostile tests, including a case where the resultant vanishes solely because of off-unit-circle roots. The tests illustrate the algebra and do not replace the all-degree proof. No verifier has been called by R4, and no independent acceptance is asserted.
