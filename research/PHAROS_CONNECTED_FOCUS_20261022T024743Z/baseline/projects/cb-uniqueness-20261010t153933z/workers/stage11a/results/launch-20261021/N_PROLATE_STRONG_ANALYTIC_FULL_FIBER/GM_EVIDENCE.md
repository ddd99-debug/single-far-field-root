# Complete AUTHOR_UNVERIFIED unconditional perturbed-prolate full-fiber proof attempt

Worker stage11a, continuation round24. execution_backend: PHAROS.
No fact_submit; no accepted status is claimed. The two full new modules are internal.

<!-- BEGIN S.md -->
# Strong analytic perturbed-prolate singleton full CB fibers

execution_backend: PHAROS. Worker stage11a, continuation round24.
Status: AUTHOR_UNVERIFIED complete unconditional candidate.
No fact_submit is authorized or made. This is not a verifier verdict.

The full weighted forward argument of stage11a round23 and the full
compact-core consumer of stage11r2b round24 are reproduced as internal
parts of this one proof. Neither is an accepted predecessor. The direct
native input is fact f0504a2b98a31670, parts 2 and 4, at its stated scope.
The exact originally reviewed C043 phase031(B), C137 packet002,
C140 reference-field and C142 criterion inputs retain their source
identities and original ranges. They are provided with the proof.

## Physical definitions

Fix k>0 and a real unit vector d in S^2 before any obstacle.
The only incident field is p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB obstacle A is a nonempty bounded open subset of R^3 with
path-connected material, a complete compact embedded one-sided C-infinity
connected boundary, and connected own exterior G_A=R^3\closure(A).
No genus restriction is imposed.

Let U_A=p+s_A be its actual sound-soft total field on its complete
exterior, solving (Delta+k^2)U_A=0 there and U_A=0 on its entire
boundary, with outgoing s_A. Use the full complex FF4 convention

    s_A(r theta)=exp(ikr) F_A(theta;d,k)/(4 pi r)+O(r^-2),
    theta in S^2.

For any such A define

    FIB_(k,d)(A)={B: B is any legal CB obstacle and
                    F_B(theta;d,k)=F_A(theta;d,k) for every theta in S^2}.

## Reference geometry and strong analytic neighborhood

Fix c in R^3, focal length f>0, and xi_0>1. For omega in S^2 write
eta=d·omega and omega_perp=omega-eta d, and set

    X(xi,omega)=c+f(sqrt(xi^2-1) omega_perp+xi eta d), xi>1,
    Sigma={c+s d: |s|<=f},
    xi(x)=(|x-c-fd|+|x-c+fd|)/(2f).

The square root in the real map is positive. For x outside Sigma, xi(x)>1
and the inverse angular coordinate is

    omega(x)=[x-c-(d·(x-c))d]/[f sqrt(xi(x)^2-1)]
                     +[d·(x-c)/(f xi(x))]d.

The reference ellipsoid is E={x:xi(x)<xi_0}. Its semiaxes are
f xi_0 and f sqrt(xi_0^2-1), with long axis parallel to the original d.

For S>0 define

    Q={omega in C^3: omega·omega=1},
    Q_S={omega in Q: |Im omega|<S},
    ||g||_S=sup_(Q_S)|g|.

The dot in Q is bilinear; complex norms are Hermitian Euclidean norms.
The closure of Q_S is taken in Q and is compact. Holomorphy near that
closure means holomorphy on an open neighborhood in the manifold Q.

Given g real on S^2 with xi_0+g(omega)>1, define the complete material

    D_g=Sigma union
        {x outside Sigma: 1<xi(x)<xi_0+g(omega(x))}.

## Proposed unconditional theorem

For every fixed k>0, d in S^2, c in R^3, f>0 and xi_0>1 there exist
finite S>0 and epsilon>0, chosen before g and before any competitor,
such that every g holomorphic near closure(Q_S), real on S^2, and
satisfying ||g||_S<epsilon defines a legal CB obstacle D_g with complete
boundary

    partial D_g={X(xi_0+g(omega),omega): omega in S^2},

and satisfies

                         FIB_(k,d)(D_g)={D_g}.

Equivalently, every original legal CB obstacle B with the same complete
complex FF4 data for this same coefficient-one p equals D_g.

The hypothesis places no extra analyticity, proximity, topology, size,
location, focal-segment containment, response norm, capacity, spectral
gap or nonresonance requirement on B. The actual whole-tube continuation
of U_(D_g) and its error bound are derived inside the proof, not assumed.
All constants may depend on all fixed reference and frequency data;
no uniformity over these parameters is asserted. The known-body class
is precisely the displayed strong analytic confocal graph neighborhood.
There is no conclusion here for arbitrary known-body topology, all
C^1-small analytic walls, or all CB pairs.

<!-- END S.md -->

<!-- BEGIN P.md -->
# Complete proof of the unconditional perturbed-prolate full-fiber candidate

execution_backend: PHAROS. Worker stage11a, round24. AUTHOR_UNVERIFIED.
The theorem proved here is exactly S.md; no forward continuation is an
external hypothesis of that theorem.

Part I reproduces the whole stage11a round23 forward statement and its
740-line proof byte for byte. Part II reproduces the whole stage11r2b
round24 consumer statement and its 1101-line proof byte for byte.
Their original status/scope sentences remain unchanged and apply
locally to those internal modules. In particular Part I's sentence
that it has no consumer and Part II's sentence that its forward input
is conditional do not replace the final theorem of this document.
Part III supplies that input and proves the integration without
inheriting a verdict from either module.

Authorship: stage11a authored the weighted forward module and this
integration; stage11r2b authored the compact-core consumer. Historical
C043/C137/C140/C142 inputs retain their original credit. The direct
native predecessor is f0504a2b98a31670, parts 2 and 4. The two GM IDs
are provenance, not accepted mathematical building blocks.

Notation is local within the verbatim modules. For the integration
the forward a_f=a equals the consumer f; their k,d,c,xi_0,X,Sigma,E
and g are identified physically in Part III. S is the angular input
width; L is a confocal level; mathsf R<mathsf S<mathsf L are physical
origin-centered radii. The consumer's P_g,Q_g are holomorphic
quotients, not the forward P(xi)=xi^2-1 or the quadric Q.
All section references within a verbatim module remain local to it.

The forward statement's phrase "full real joint basis" means a fixed
real-parameter orthonormal joint basis. As its proof explicitly writes,
the basis functions for m nonzero may be complex and satisfy
Z Psi_(n,m)=i m Psi_(n,m). No real-valued-basis assertion is used.

Unchanged source copies and original review bindings accompany
this proof under sources/forward and sources/consumer.
Supplemental exact C140 dependency originals, C142 actual review,
and the primary complex-analysis sources are also provided.
SOURCE_SCOPE.md records personal reading separately from supplied
bytes, source acceptance separately from new-author status, and
the access routes for the original repository.

## Part I. Complete internal forward argument

<!-- BEGIN VERBATIM FORWARD_STATEMENT -->
# Fixed deep analytic continuation near one prolate reference

execution_backend: PHAROS. Worker stage11a, continuation round 23.
AUTHOR_UNVERIFIED complete candidate. No fact_submit is authorized or made.
This is a forward extension theorem, not a uniqueness theorem.

Fix k>0, d in the real unit sphere S², c in R³, a_f>0, and xi_0>1.
For omega in S² put eta=omega·d, omega_perp=omega-eta d, and

    X(xi,omega)=c+a_f(sqrt(xi²-1) omega_perp+xi eta d), xi>1.

The square root here is positive. Let E be the bounded interior of the
complete ellipsoid X(xi_0,S²), and let

    Sigma={c+s d: |s|<=a_f}.

Fix, before any perturbation, 1<xi_*<xi_0<L, and the entire compact real shell

    K={X(xi,omega): xi_*<=xi<=L, omega in S²}.

For S>0 define the complex quadric neighborhood and its norm by

    Q_S={omega in C³: omega·omega=1, |Im omega|<S},
    ||g||_S=sup_(Q_S)|g|.

The dot in the equation of the quadric is bilinear; the norm of the imaginary
part is Euclidean. Define

    T_tau(K)={z in C³: inf_(x in K)|z-x|<tau}.

For a legal smooth obstacle D, write U_D=p+s_D for its sound-soft total
field in its own complete exterior G_D=R³\closure(D), with
p(x)=exp(ik d·x), coefficient exactly one, and outgoing s_D. The complete
far-field convention, where needed to identify the physical problem, is
s_D(r theta)=exp(ikr)F_D(theta;d,k)/(4 pi r)+O(r^-2).

Let H_0 denote the actual-reference continuation from the originally
reviewed C140: it is the continuation of U_E off Sigma. On the small complex
tube used below it is obtained with the positive real focal-distance
branches. Its identity is fixed by its equality to U_E on the exterior.

**Proposed theorem.** There exist finite S>0, tau>0, epsilon>0, and C<infinity,
depending only on the fixed data above, with the following property. Every
g holomorphic on a neighborhood of closure(Q_S), real on the real S²,
and satisfying ||g||_S<epsilon defines a legal known obstacle D_g whose
whole boundary is

    Gamma_g={X(xi_0+g(omega),omega): omega in S²}.

Here D_g is its bounded interior. Its material, entire boundary, and own
exterior are connected, and the boundary is smooth, embedded, and one-sided.
The actual total field for the same original p has a single-valued
holomorphic continuation H_g on the ENTIRE T_tau(K), satisfying

    (sum_(j=1)^3 partial_(z_j)^2+k²)H_g=0,
    sup_(T_tau(K)) |H_g-H_0| <= C ||g||_S.

Moreover H_g(x)=U_(D_g)(x) for every real x in G_(D_g) intersect T_tau(K).
Thus the conclusion is an actual field extension through the material
portion of a whole fixed shell, with a quantitative modulus.

All input domains and constants precede g and any unknown competitor.
No matching-data assertion, response analyticity norm, continuation premise,
capacity restriction, spectral nonresonance, auxiliary illumination, or
finite angular cutoff is assumed. No parameter-uniform bound over different
k, ellipsoids, or inner levels is asserted. The topology on g is the stated
strong confocal embedding norm, not merely analytic C¹ smallness of a
Euclidean normal graph.

The proof retains the full real joint basis of -Delta_(S²)+(ka_f)² eta²
and axial rotation, including all |m|<=n and every degeneracy. The precise
same-weight inverse and perturbation estimates are proved inside P.md.
They are internal steps of this one candidate, not separately verified facts.

Historical C137 supplies the real outgoing foundation at its exact reviewed
scope; C140 supplies the identity of H_0 and the spectral/propagation proof
methods. The full-m weighted estimates and perturbed extension here are new
author obligations and have no inherited verdict. The fixed-sphere
candidate from round 21 is methodological context only. No compact-core,
common-zero, inner-wall, full-fiber, or general CB conclusion is included.

<!-- END VERBATIM FORWARD_STATEMENT -->

<!-- BEGIN VERBATIM FORWARD_PROOF -->
# Proof of the proposed prolate forward extension theorem

execution_backend: PHAROS. AUTHOR_UNVERIFIED. Round 23, stage11a.
All intermediate assertions below belong to this single proof attempt.
No native acceptance or independently established new lemma is claimed.

We use area d omega of mass 4 pi on S² and inner products linear in the
first argument. Anti-duals consist of continuous conjugate-linear
functionals. Rigid coordinates put d=e_3 without changing the physical
plane; its phase exp(ik d·c) is retained. Set a=a_f, q=ka, Q=q²,
P(xi)=xi²-1, eta=omega_3, Z=(e_3 cross omega)·grad_S=partial_phi.
The three rotation fields are L_j=(e_j cross omega)·grad_S, so Z=L_3.
Their polynomial vector fields also act holomorphically on the quadric.

## 1. The fixed angular spaces and a two-sided factorial matrix bound

Let Y_(ell,m), ell>=|m|, be the area-orthonormal complex spherical harmonics,
with -Delta_S Y_(ell,m)=ell(ell+1)Y_(ell,m) and ZY_(ell,m)=imY_(ell,m).
For each m, the closed span of these harmonics is invariant under

    A_q=-Delta_S+Q eta².

Its diagonal unperturbed operator has compact resolvent. Adding the bounded
self-adjoint multiplication Q eta² preserves self-adjointness and compact
resolvent, for example by the resolvent identity at a sufficiently negative
real point. The min-max principle applied on this fixed m space gives an
orthonormal eigenbasis Psi_(n,m), n>=|m|, with

    n(n+1)<=lambda_(n,m)<=n(n+1)+Q.                    (1.1)

All m spaces together give the full L² sphere basis. There is no global
simple-spectrum assumption, and every cross-m degeneracy is retained.
The parameter q and these eigenvectors remain real-parameter objects
throughout; they are not reselected at complex shape parameters.

Write C^(m)_(ell,n)=<Psi_(n,m),Y_(ell,m)>. These matrices are unitary on
their respective sequence spaces. Multiplication by eta sends degree ell
only to ell-1 and ell+1, preserving m: the product is a degree ell+1
polynomial, and orthogonality against lower harmonics eliminates degrees
below ell-1. Its parity eliminates degree ell. Consequently eta² has
bandwidth two and norm <=1, independently of m.

Here is a uniform estimate which controls ROWS as well as columns. Choose
an integer R>=2 with R²>=2Q. For a unit Psi_(n,m) put

    T_r^+=||Proj_(ell>=n+r) Psi_(n,m)||_2,
    T_r^-=||Proj_(ell<=n-r) Psi_(n,m)||_2.

A projection outside ell>=|m| is empty and has norm zero. The compression
of A_q to ell>=n+r is bounded below by (n+r)(n+r+1). The compression to
ell<=n-r is bounded above by (n-r)(n-r+1)+Q. Projecting the eigen-equation
and using its bandwidth, for r>=R one obtains, whenever the lower
projection is nonempty,

    T_r^+ <= 2Q r^-2 T_(r-2)^+,
    T_r^- <= 2Q r^-2 T_(r-2)^-.                       (1.2)

Indeed both separating spectral distances are at least r(r+1)-Q>=r²/2.
The off-block multiplication has norm at most Q and only reaches the
corresponding larger tail with threshold r-2. The inverse on each
compressed tail therefore exists at the actual lambda_(n,m). These are
compression resolvents, not deletion of a tail of the equation.

For r=R+2j and r=R+1+2j, iterate (1.2) for j steps and use
(R+2h)²>=(2h)². Define an envelope on nonnegative integers by

    f_r=1                         (0<=r<R),
    f_r=(Q/2)^j/(j!)²,
        j=floor((r-R)/2)          (r>=R).

Then, for every n,ell,m in their full index ranges,

    |C^(m)_(ell,n)| <= f_(|ell-n|).                   (1.3)

The bound also covers r=R,R+1 since f_r=1 there. For every finite real t
and real s,

    K_(t,s)=f_0+2 sum_(r>=1) exp(|t|r)(1+r)^|s| f_r
            <infinity.                              (1.4)

Convergence follows by the ratio test on each of the two factorial-square
tails, with the finite head included. Since
(1+ell)/(1+n) and its reciprocal are <=1+|ell-n|, every row sum AND every
column sum of the absolute weighted matrix

    exp(t ell)(1+ell)^s C^(m)_(ell,n)
                    exp(-t n)(1+n)^(-s)

is bounded by K_(t,s). Cauchy-Schwarz with these row/column sums proves
the Schur bound on l². The same argument applies to the adjoint matrix,
with ell and n interchanged. Thus the change of basis and its inverse are
bounded, uniformly in m, for every same exponential weight t and every
same polynomial Sobolev weight s. The orthogonal sum over m has the same
bound. In particular this covers s=-1,-1/2,0,1/2,1 and both signs of t.
It does not use fixed-m asymptotics or unnormalized special functions.

We use the notation H^s_(t,q) for the coefficient norm

    ||v||_(H^s_(t,q))²=
       sum_(n>=0, |m|<=n) exp(2tn)(1+n)^(2s)|v_(n,m)|². (1.5)

The analogous spherical norm replaces n,Psi by ell,Y. Equation (1.4)
identifies these two spaces with bounded maps in both directions.

## 2. Quantitative analytic multipliers and rotations

We give the analytic estimates used later instead of assuming that an
unspecified analytic class is an algebra. Let h be holomorphic near
closure(Q_sigma), with M=sup_(Q_sigma)|h|. If sinh T<sigma and T>0, then
its degree ell spherical projection h_ell satisfies

    ||h_ell||_2 <= sqrt(4 pi(2ell+1)) M exp(-T ell).    (2.1)

For a real rotation A, the map z -> h(A R_3(z)omega), for real omega,
is holomorphic and bounded by M on |Im z|<=T. Here R_3 is rotation about
e_3 and |Im R_3(z)omega|<=sinh T. Projecting onto Y_(ell,-ell), the
real rotation identity extends by the one-variable identity theorem to
the strip. At z=iT it yields

    |<h(A·),Y_(ell,-ell)>|<=sqrt(4 pi) M exp(-T ell).

Average its square in A with normalized Haar measure. The result is
||h_ell||²/(2ell+1). For completeness, the finite-dimensional reason is
that the rotation representation on degree ell harmonics is irreducible:
the self-adjoint generators J_j=-iL_j have weights m=-ell,...,ell of
multiplicity one and raising/lowering squared factors
(ell-m)(ell+m+1), (ell+m)(ell-m+1). These follow by differentiating the
rotation commutators and sum J_j²=ell(ell+1). The nonzero adjacent factors
force any nonzero invariant subspace to contain every weight. The Haar
average of a conjugated rank-one projection therefore is scalar, and its
trace gives scalar 1/(2ell+1). This proves (2.1).

On the real sphere evaluation on degree h harmonics has norm
sqrt((2h+1)/(4 pi)): the sum of squared absolute values of an orthonormal
basis is rotation invariant, and its integral is 2h+1. Therefore

    ||h_h||_infinity <= (2h+1) M exp(-T h).             (2.2)

If a_h is any degree h harmonic, multiplication by it connects only
degrees j,ell with |j-ell|<=h. The upper bound j<=h+ell follows from
harmonic decomposition of a polynomial product. For j<ell-h, pair the
product against a degree j harmonic and move conjugate(a_h) to that
harmonic; its degree is at most h+j<ell, giving zero by orthogonality.
Each block of multiplication has L² norm <=||a_h||_infinity. Block Schur
sums, with at most 2h+1 nonzero degree blocks in each row and column, give

    ||exp(tN)(1+N)^s M_(a_h) exp(-tN)(1+N)^(-s)||
       <=(2h+1) exp(|t|h)(1+h)^|s| ||a_h||_infinity.   (2.3)

Here N denotes spherical degree and the norm is L² to L². Summing (2.3)
with (2.2), for T>|t|, gives the explicit finite majorant

    M sum_(h>=0) (2h+1)²(1+h)^|s| exp(-(T-|t|)h).     (2.4)

The spherical series for h converges uniformly, so the limit is its actual
pointwise multiplier. Thus (2.4) is a bound for the complete infinite
operator. Conjugating by the two changes of basis of section 1 proves
the same-weight multiplier bound in H^s_(t,q). No output radius is lost.

Each L_j preserves spherical degree and has norm <=ell+1 on that degree.
Together with section 1 this proves, for either sign of t,

    ||L_j v||_(H^0_(t,q)) <= C_t ||v||_(H^1_(t,q)).    (2.5)

These bounds apply to tensor coefficients by treating their finitely many
scalar components. If sigma_1<sigma_2, Cauchy's estimate along the complex
flows exp(z L_j) gives

    sup_(Q_sigma1)|L_j g| <= C_(sigma1,sigma2)||g||_sigma2. (2.6)

To justify its domain uniformly, closure(Q_sigma1) is compact, the flows
preserve omega·omega=1, and a sufficiently small complex disk of flow
times sends that compact set into Q_sigma2. Its radius depends only on
the two fixed widths. The same observation bounds any fixed number of
angular derivatives when required for real smoothness.

We also need complex angular growth for each mode. Every omega in Q_sigma
is a real rotation of cosh r e_3+i sinh r e_1 with 0<=r<asinh sigma,
because its real and imaginary parts are orthogonal and their squared
lengths differ by one. This point is obtained from e_3 by an imaginary
rotation of length r. On degree ell the norm of that rotation is <=e^(r ell),
since its self-adjoint infinitesimal generator has spectrum -ell,...,ell.
The polynomial continuation of a spherical harmonic hence obeys

    |Y_(ell,m)(omega)|
       <=sqrt((2ell+1)/(4 pi)) exp(r ell).             (2.7)

Use (1.3) and sum over ell. Factoring out sqrt(n+1)exp(r n) leaves a
convergent sum bounded by a constant times
sum_r f_r (1+r)^(1/2) exp(r asinh sigma). Consequently

    sup_(Q_sigma)|Psi_(n,m)|
       <=C_sigma sqrt(n+1) exp((asinh sigma)n).        (2.8)

The same harmonic expansion converges normally on every compact part of
the complex quadric, so Psi_(n,m) is single-valued there. Cauchy estimates
give derivative convergence in its charts. In particular it is smooth on
the complete real sphere, including the rotation axes. No polar division
or removal of poles occurs anywhere in this construction.

## 3. Real geometry, trace spaces, and the exact outgoing reference

Fix b>L, for example b=L+2, and I=(xi_0,b). The full real shell is
X(I,S²). Differentiating X in (xi,eta,phi) gives squared metric factors

    a²(xi²-eta²)/P(xi),
    a²(xi²-eta²)/(1-eta²),
    a²P(xi)(1-eta²).

Their product square root is a³(xi²-eta²). Combining the last two gradient
coefficients uses the identity

    (xi²-eta²)/(P(xi)(1-eta²))=1/(1-eta²)+1/P(xi).

Thus the physical energy, written globally on the sphere, is

    a integral [P(xi)u_xi conjugate(v_xi)
       +sum_j L_j u conjugate(L_j v)
       +P(xi)^(-1) Zu conjugate(Zv)
       -Q(xi²-eta²)u conjugate(v)] dxi d omega.        (3.1)

The mass measure is a³(xi²-eta²) dxi d omega, and the entire outer flux is

    (partial_nu u)dS=a P(b)u_xi d omega.              (3.2)

These derivations hold off the axes and extend by the smooth sphere-chart
formula to the axes. They agree with NIST DLMF 30.13.1, 30.13.3–6.
The formulas have been derived here; no extra angular denominator is
introduced by selecting a unit-normal operator alone.

Let V consist of u on I x S² with zero inner trace and norm

    ||u||_V²=sum_(n,m) integral_I
                   (|u'_(n,m)|²+(n+1)²|u_(n,m)|²) dxi. (3.3)

It is equivalent to the physical H¹ norm. On the compact xi interval the
metric and volume factors in (3.1) are bounded above and below by positive
fixed constants in sphere charts; |Zu|<=|grad_S u|. Also
sum lambda_(n,m)|u_(n,m)|²=||grad_Su||²+Q||eta u||²,
so (1.1) gives the needed equivalence with the degree norm. All constants
belong to this fixed geometry.

For h at either endpoint put ||h||_(H^s_q)²=sum(n+1)^(2s)|h_(n,m)|².
The one-dimensional endpoint estimate with frequency N=n+1 yields

    N |u_(n,m)(b)|² <= C_I integral_I
                       (|u'_(n,m)|²+N²|u_(n,m)|²).   (3.4)

One proof integrates the fundamental theorem of calculus on the last
interval of length min(|I|/2,1/N), and then uses 2N|u u'|<=N²|u|²+|u'|².
This has a constant independent of N. Summing proves the trace map to
H^(1/2)_q. A right inverse with zero trace at the other end is

    (Eh)(xi,omega)=rho(xi) sum h_(n,m)
                         exp(-(n+1)(b-xi))Psi_(n,m)(omega), (3.5)

where rho is a fixed cutoff equal to one near b and zero near xi_0.
Integration of exp(-2N(b-xi)) gives ||Eh||_V²<=C sum N|h_(n,m)|².
There is the analogous outward lift at b in a collar b<xi<b+h. These
lifts and section 1 identify the norms with ordinary physical surface
H^(1/2); duality gives H^(-1/2). The same formulas work after any angular
weight is inserted, and no trace constant depends on n or m.

We spell out the real exterior input supplied by the originally reviewed
C137 packet002, Lemma 2 (P70–155) and the first part of Lemma 6 (P306–341).
For any of the fixed ellipsoids here, truncate its smooth connected
exterior at a containing sphere. On the zero-inner-trace H¹ space the
form integral(grad u·grad conjugate(v)-k²u conjugate(v)) minus the FULL
spherical outgoing DtN pairing is a bounded isomorphism onto the
anti-dual. Its constants are finite for every real k>0. Nonzero inner
Dirichlet data are supplied by an H¹ lift. The solution, attached to the
full outgoing sphere extension, is the physical outgoing solution.

For clarity, the mechanism remains valid for these particular domains:
the spherical multipliers mu_ell=k h_ell'(kR)/h_ell(kR) have
Re mu_ell<=-1/R, 0<Im mu_ell<=k, and |mu_ell|<=(ell+1)/R+k.
These follow from the finite Hankel expression and positive square
identity proved in the cited C137 passage. Its series is the complete
H¹ outgoing extension, not only modewise radiation. Adding (k²+1) times
the volume mass makes the real form coercive. The H¹-to-L² inclusion is
compact on the fixed smooth bounded shell (finite boundary charts and
reflection give bounded extensions to boxes; Fourier tail truncation
and interior exhaustion prove compactness). Subtracting the mass is a
compact perturbation, of index zero. A kernel vector has zero spherical
trace by the strictly positive imaginary flux. Its conormal also vanishes;
zero extension across the sphere is a weak homogeneous Helmholtz field.
Interior analyticity and connectedness make it zero everywhere. This
proves invertibility with a finite constant for the newly chosen domain,
not with an unchanged numerical constant from the old packet. The same
argument proves exterior uniqueness for every real D_g below.

Apply this real construction to the fixed ellipsoid xi=b and let
P_b:H^(1/2)_q -> H¹_loc({xi>b}) be its full outgoing Poisson operator.
On each fixed truncated exterior its norm is finite. Define D_b h by
the xi derivative of P_b h at b. This is initially a weak conormal:
Green's identity, (3.2), and the outward lift from (3.5) give

    ||D_b h||_(H^(-1/2)_q)<=C_b||h||_(H^(1/2)_q).     (3.6)

Indeed pair the conormal against a collar lift of any test trace; the
volume form is bounded by the H¹ norms of the Poisson field and that
lift. This defines the conormal without presupposing its smoothness.

This D_b is diagonal in the FULL Psi basis. To see this directly, start
with h=Psi_(n,m). Project its actual outgoing solution in xi slices onto
Psi_(n,m); call the scalar projection r. Multiplication of the PDE by
the volume factor and integration in omega gives

    (P r')'+(Q xi²-lambda_(n,m)-m²/P)r=0,  r(b)=1.    (3.7)

The full outgoing field has a smooth spherical far-field expansion, by
the spherical construction just given. In prolate coordinates,
|x-c|=a xi+O(xi^-1) and its real angular direction is omega+O(xi^-2),
with differentiated uniform expansions. Thus for this fixed projection
r=O(xi^-1), (partial_xi-iq)r=O(xi^-2). The separated field r Psi_(n,m)
solves the physical PDE and is outgoing in the original Euclidean
sense, with boundary Psi_(n,m). Uniqueness identifies it with P_b h.
This argument keeps the entire field; projections are used to construct
mathematical basis solutions and are not additional incident data.

Write r_(n,m)(xi;b) for this normalized outgoing solution and
mu_(n,m)=r'_(n,m)(b;b). Therefore

    D_b Psi_(n,m)=mu_(n,m)Psi_(n,m),
    |mu_(n,m)|<=C_b(n+1).                            (3.8)

The last bound follows from (3.6), since the input and output norms of a
single mode are (n+1)^(1/2) and (n+1)^(-1/2). Equivalently, the lift (3.5)
has squared H¹ norm O(n+1); applying the fixed inverse and testing Green's
identity against that same lift bounds a P(b)|r'(b)| by C(n+1).
This is an independently obtained uniform initial derivative bound.
It does not assume inward continuation, and retains m of order n.
It also constructs r without dividing by any purported complex zero-free
radial function. Normalization at b is legitimate by the actual boundary
value one. Any nonzero outgoing radial solution is proportional to r
and consequently cannot vanish at this real boundary.

For every h in H^(1/2)_q, continuity of P_b and convergence of the complete
orthogonal expansion of h give

    P_b h = sum_(n,m) h_(n,m) r_(n,m)(xi;b)Psi_(n,m)(omega) (3.9)

in H¹ on each finite real exterior shell. In particular its conormal is
the full diagonal D_b. No far-field conclusion is inferred by exchanging
an uncontrolled infinite sum with asymptotics.

## 4. Full confocal reference inverse and its weight convention

On V define B_0 by (3.1) minus the boundary term
a P(b)<D_b u_b,v_b>. Its modal expression divided by a is

    sum_(n,m) { integral_I [P u' conjugate(v')
       +(lambda_(n,m)+m²/P-Q xi²)u conjugate(v)] dxi
                    -P(b)mu_(n,m)u(b)conjugate(v(b)) }. (4.1)

Equations (3.4), (3.6) show boundedness V->V'. The WHOLE operator,
including the outer condition, is diagonal in (n,m). The physical
unit-normal DtN by itself is not being called diagonal.

Here is an explicit reduction proving invertibility in this realization.
Take a containing sphere outside xi=b, with real spherical-truncation
inverse for the obstacle E supplied in section 3. For F in V', extend it
to the larger zero-inner-trace H¹ space by applying F to the restriction
to I x S². Restriction is bounded. Solve the larger problem. Outside
xi=b its solution is homogeneous and outgoing after the spherical
attachment, hence equals P_b of its trace there. Restricting to I gives
B_0 u=F: extend any v in V beyond b by the trace lift, use it as a larger
test, and cancel the outer volume term with the exterior conormal from
(3.2). This also gives ||u||_V<=M_0||F||_(V') for a finite fixed M_0.
Conversely a kernel vector of B_0 glued to P_b of its trace solves the
zero-forcing larger problem and vanishes. Thus

    B_0:V -> V' is an isomorphism,
    ||B_0^-1||<=M_0<infinity.                         (4.2)

This argument avoids any assumption about the sign of the real part of
the prolate DtN. No interior eigenfrequency has been excluded.

For real t, let W_t multiply every (n,m) coefficient by exp(tn), in
both functions and anti-dual coefficients. Put

    V_t={u: W_t u in V},
    Y_t={F: W_t F in V'},
    ||u||_(V_t)=||W_t u||_V,
    ||F||_(Y_t)=||W_t F||_(V').                       (4.3)

For t>=0 these are actual subspaces of V,V'. Y_t is NOT the ordinary
anti-dual of V_t; that dual would carry the opposite exponential weight.
On finite angular arrays (4.1) commutes with W_t. Each modal subspace
and its orthogonal complement are invariant under B_0 and B_0^-1, by
uniqueness. Their inverse norms are bounded by the full M_0 in (4.2).
Orthogonally summing the modal estimates therefore gives

    B_0^-1:Y_t -> V_t,
    ||B_0^-1||_(Y_t -> V_t)<=M_0                    (4.4)

for every finite t>=0. Finite arrays are dense in these weighted norms,
so the equality and bound extend by completion. This is weight
commutation of a fixed full real inverse, not an assertion that large
complex geometric deformations have inverses.

## 5. The complete pullback and the same-weight operator estimate

Choose a fixed smooth chi on (1,infinity), equal to one near xi_0,
zero near 1, and zero on a whole collar of b and above. Put

    t_g(s,omega)=s+chi(s)g(omega),
    J_g=1+chi'(s)g(omega),
    h_j=L_j t_g=chi L_j g,   h_Z=Zt_g=chi Zg.          (5.1)

For a real g small in C¹, this defines a global real diffeomorphism
Phi_g(X(s,omega))=X(t_g(s,omega),omega) off Sigma, extended by the
identity near Sigma. Its derivative in s is positive, it is identity
at both ends, and each fixed omega ray maps increasingly onto itself.
Its inverse is smooth in sphere charts by J_g>0. Thus the global map is
a smooth diffeomorphism, equal to the identity outside a compact set.
It sends E onto D_g and proves all the legality assertions in S.md.
The required C¹ bound follows from (2.6) and the real sup norm.

Pull back the physical weak form on the real domain. The chain rule is

    u_xi=w_s/J_g,
    L_j u=L_j w-h_j w_s/J_g,
    Zu=Zw-h_Z w_s/J_g,
    dxi=J_g ds.

Substitution in (3.1) gives exactly

 a integral [ P(t_g)/J_g w_s conjugate(v_s)
   +J_g sum_j (L_j w-h_j w_s/J_g)
                     (conjugate(L_j v)-h_j conjugate(v_s)/J_g)
   +J_g/P(t_g)(Zw-h_Z w_s/J_g)
                     (conjugate(Zv)-h_Z conjugate(v_s)/J_g)
   -Q(t_g²-eta²)J_g w conjugate(v)] ds d omega.        (5.2)

The outer term is still -a P(b)<D_b w_b,v_b>, since the map is identity
on a whole outer collar. For complex g, (5.2) means the holomorphic
coefficient extension of this real formula. In particular h_j, h_Z, J_g,
and P(t_g) in the second factors are NOT conjugated. This agrees with
the inverse-transpose, not inverse-Hermitian-transpose, change of
variables for complexified coefficients.

To display every cross term, the volume coefficients after expansion are

    w_s conjugate(v_s):
       A=P(t_g)/J_g+sum_j h_j²/J_g+h_Z²/(J_g P(t_g));
    L_j w conjugate(L_j v): J_g;
    Zw conjugate(Zv): J_g/P(t_g);
    L_j w conjugate(v_s), w_s conjugate(L_j v): -h_j;
    Zw conjugate(v_s), w_s conjugate(Zv): -h_Z/P(t_g);
    w conjugate(v): -Q(t_g²-eta²)J_g.                 (5.3)

The physical volume was a³(t_g²-eta²)J_g. It has canceled the
(t_g²-eta²)^(-1) of the pointwise Laplacian in the weak form. The ONLY
geometric denominators in (5.3) are J_g and P(t_g). This cancellation
is why arbitrary preselected finite angular widths are possible here.

Fix any finite t>=0 for now. Choose

    sigma_1=sinh(t+2),   S=sigma_1+1.                 (5.4)

On closure(Q_sigma1), (2.6) bounds all h_j by C||g||_S, uniformly in s.
Choose a preliminary positive epsilon_0, depending only on these fixed
data, such that ||g||_S<epsilon_0 implies

    |J_g-1|<1/2,
    |t_g-s|<min((xi_0-1)/2,1) on I x Q_sigma1.        (5.5)

Then J_g^-1 and P(t_g)^(-1) are uniformly bounded and holomorphic in
omega. Every coefficient in (5.3) minus its value at g=0 is bounded
on Q_sigma1 by C_(t,S)||g||_S, uniformly in s. This follows term by
term from (5.1), (5.5), the identities for differences of reciprocals,
and |eta|²<=1+sigma_1² on this quadric. The term eta²(J_g-1) is included.
Quadratic h_j terms cost O(||g||_S²), which is <=C||g||_S after making
epsilon_0<=1. Thus no coefficient is left as an unexplained analytic
remainder.

Use section 2 with T=t+1, whose sinh is smaller than sigma_1. For each
of those scalar coefficient differences c(s,omega), it gives

    sup_s ||W_t M_c W_t^-1||_(L² -> L²)
                         <=C_(t,S)||g||_S.           (5.6)

The L² here is angular; integrate in s to get the same statement on the
product shell. This estimate holds with -t as well. By (2.5), by the
definition of V, and because partial_s commutes with the angular weight,
for D equal to any of partial_s,L_1,L_2,L_3,Z, or the identity,

    ||W_(+/-t) D W_(+/-t)^-1||_(V -> L²(I x S²))<=C_t. (5.7)

Let D* denote the anti-dual adjoint with the unweighted product measure.
On finite arrays, pairing against test functions gives the exact identity

    W_t D* W_t^-1=(W_-t D W_-t^-1)*.

It follows from (5.7), with the NEGATIVE weight on the right, that its
norm L²->V' is bounded. Each weak term in B_g-B_0 is of the form
D* M_c E, with D,E in the preceding finite list and c in (5.3).
Combining the three bounded conjugations proves

    ||W_t(B_g-B_0)W_t^-1||_(V -> V')
                         <=A_(t,S)||g||_S,           (5.8)

where A_(t,S)<infinity is a sum of the explicit coefficient, basis,
rotation and multiplier constants just obtained. All infinite angular
sums converge in the stated operator norms by (1.4) and (2.4).
Equation (5.8) is the required SAME-weight estimate. In particular no
iteration spends any angular radius, and no norm of the solution occurs
in its right-hand side.

## 6. The original load, Neumann inverse, and physical solution

On the fixed outer leaf set

    p_b(omega)=exp(ik d·c)exp(iq b eta),
    p'_b(omega)=iq eta p_b(omega),
    F_p(v)=a P(b)<p'_b-D_b p_b,v_b>.                  (6.1)

This is the TOTAL-field transparent load. The outgoing field is U-p;
applying D_b to U as if U were outgoing would omit (6.1). Because the
pullback is identity near b, (6.1) is independent of g.

Both p_b and p'_b are holomorphic and bounded on every fixed finite
Q_sigma. Applying (2.1) at T>t with a further positive margin, summing
the exponential tail with any polynomial weight, and applying (1.4),
gives finite H^(1/2)_(t,q) and H^(-1/2)_(t,q) norms as needed. By (3.8)
D_b maps the first to the second with bound C_b. The weighted trace
estimate (3.4) then gives

    ||F_p||_(Y_t)<=L_t<infinity,                     (6.2)

where L_t depends only on the fixed original plane and reference data.
There is no unknown trace analyticity assumption in this step.

If in addition

    M_0 A_(t,S)||g||_S<1/2,                          (6.3)

the ordinary Neumann series on the SINGLE space V_t yields

    w_g=B_g^-1 F_p,
    ||B_g^-1||_(Y_t -> V_t)<=2M_0,
    ||w_g-w_0||_(V_t)
       <=2 M_0² A_(t,S)L_t ||g||_S.                 (6.4)

For real g, w_g belongs to V. Push it through Phi_g into the real
truncated fluid, and attach outside xi=b the field

    p+P_b(w_g(b,·)-p_b).

The traces match. Equations (5.2), (6.1) make the conormals match as well,
so Green's formula shows that the joined field is weakly homogeneous
Helmholtz, has zero complete trace on Gamma_g, and differs from p by
an outgoing field. Interior and smooth-boundary elliptic regularity
give the usual fluid solution. Exterior uniqueness from section 3
identifies it with the ACTUAL U_(D_g) for the same coefficient-one p.
In particular the outer trace difference

    h_g=w_g(b,·)-w_0(b,·)

is the trace of the actual outgoing difference U_(D_g)-U_E, and

    sum_(n,m)(n+1)exp(2tn)|(h_g)_(n,m)|²
                              <=C_t ||g||_S².       (6.5)

Physical identification has therefore been obtained on the whole real
exterior before any inward series is defined.

## 7. Fixed radial growth with all m retained

We now choose the finite t that will be used in sections 5–6; those
sections hold for every finite t. Set alpha=(1+xi_*)/2>1. Choose a fixed
open convex rectangle Omega in the xi-plane containing [alpha,b+1]
compactly, whose closure lies in Re xi>1 and is bounded. Let

    delta=min_(closure Omega)|P(xi)|>0,
    R_xi=max_(closure Omega)|xi|,
    ell_Omega=sup_(xi in closure Omega)|xi-b|.

The actual r_(n,m) from (3.7) has a unique single-valued holomorphic
continuation on Omega by the nonsingular linear ODE and its initial
data at b. This local rectangle requires no global cut-domain monodromy.
For N=n+1, use the scaled state

    y=(r, P r'/N).

Its equation has matrix

    [ 0                         N/P ]
    [ (lambda_(n,m)+m²/P-Q xi²)/N    0 ].             (7.1)

Because |m|<=n and (1.1) holds, its induced l¹ norm is bounded by

    B_Omega N,
    B_Omega=2+2/delta+Q(1+R_xi²),                   (7.2)

with this deliberately enlarged positive constant. The initial l¹ norm
is bounded by 1+P(b)C_b, using (3.8). Gronwall on the straight segment
from b to xi gives, uniformly in ALL n and m,

    sup_(Omega)|r_(n,m)(xi;b)|
       <=C_rad exp(L_rad n),
    L_rad=B_Omega ell_Omega.                        (7.3)

The factor exp(L_rad) has been absorbed in C_rad. The m²/P term is
explicit in (7.1) and is paid using m²<=n²; it is never discarded.

Fix the output angular neighborhood Q_1. Combining (2.8) and (7.3), with
L_out=L_rad+asinh(1), gives

    sup_(Omega x Q_1)|r_(n,m)Psi_(n,m)|
                  <=C sqrt(n+1)exp(L_out n).         (7.4)

Choose once and for all t=L_out+2, then choose S by (5.4), then the
smallness constants (5.5), (6.3) and those used below. This is the
required order: the desired inward depth fixes the output loss before
the input analytic width and perturbation size are selected.

For any h in H^(1/2)_(t,q), Cauchy-Schwarz and (7.4) show normal absolute
convergence of its complete outgoing series on Omega x Q_1, with bound

    sup |sum_(n,m) h_(n,m)r_(n,m)Psi_(n,m)|
       <=C ||h||_(H^(1/2)_(t,q))
                [sum_(n>=0)(2n+1)e^(-2(t-L_out)n)]^(1/2). (7.5)

The scalar sum is finite. The factor 2n+1 is the entire azimuthal
multiplicity. Normal convergence on compact subsets gives holomorphy
and termwise derivatives; local Cauchy estimates in Omega and quadric
charts justify the latter without adding a weighted input premise.

## 8. One whole complex tube, axes, and identification throughout the fluid

Let K_hat={X(xi,omega): alpha<=xi<=b+1, omega in S²}. This is a fixed
compact real shell containing K and an open real neighborhood of xi=b.
It stays a positive distance from Sigma. For z in a sufficiently small
Euclidean complex tube about K_hat define

    r_+(z)=sqrt((z-c-a d)·(z-c-a d)),
    r_-(z)=sqrt((z-c+a d)·(z-c+a d)),
    xi(z)=(r_+(z)+r_-(z))/(2a),
    eta(z)=d·(z-c)/(a xi(z)),
    omega_perp(z)=(z-c-(d·(z-c))d)/(a sqrt(P(xi(z)))),
    omega(z)=omega_perp(z)+eta(z)d.                  (8.1)

Each radicand is strictly positive on K_hat. Compactness allows a tube
on which its real part is positive, so the principal square roots in
(8.1) are single-valued and holomorphic. Shrink its width tau_hat so
xi(z) is in Omega and omega(z) is in Q_1. The last square root takes
its positive real branch. Squaring the two focal-distance identities
gives omega·omega=1 and X(xi(z),omega(z))=z. These identities first
hold on the real shell and also extend holomorphically. No azimuthal
angle is chosen and no coordinate axis is removed.

Use this fixed tube to pull back the series in (7.5). For h=h_g from
(6.5), put

    V_g(z)=sum_(n,m)(h_g)_(n,m)
                    r_(n,m)(xi(z);b)Psi_(n,m)(omega(z)). (8.2)

It is single-valued and holomorphic throughout T_(tau_hat)(K_hat), and

    sup_(T_(tau_hat)(K_hat))|V_g|<=C||g||_S.           (8.3)

Every summand solves the physical Helmholtz equation on the real shell:
this is (3.7) and the angular eigen-equation with the metric identity
of section 3. That equation extends holomorphically through the small
tube, including the axes. Normal convergence and Cauchy estimates
pass the equation to (8.2).

The reviewed C140 continuation H_0 is holomorphic on this tube after
shrinking tau_hat if necessary. Its exact source formula is the normally
convergent m=0 series of C140 section 4 on (C\[-1,1]) x C; the focal
branches (8.1) put the present fixed tube in that domain. Its real
restriction is U_E outside E, for precisely the same p. Define

    H_g=H_0+V_g.                                    (8.4)

For real b<xi<b+1, (3.9) and (6.5) identify V_g with the actual outgoing
difference U_(D_g)-U_E. One may identify their H¹ limits there; the
normally convergent series is continuous, so the equality is pointwise.
Thus H_g=U_(D_g) on that entire open outer shell.

Reduce epsilon, independently of g, so

    alpha<xi_0+g(omega)<b

for every real omega. The set

    O_g={X(xi,omega): xi_0+g(omega)<xi<b+1, omega in S²}

is connected: each point can move outward at fixed omega to a common
level between sup(xi_0+g) and b+1, and that full level is connected.
It lies in the real part of the tube of K_hat, since all of its real
points belong to K_hat. Both fields in (8.4) and U_(D_g) solve
Helmholtz there. Analytic unique continuation from b<xi<b+1 therefore
identifies them on ALL O_g, without presupposing the inward field.

Finally choose 0<tau<=tau_hat so that every real point of T_tau(K) has
alpha<xi<b+1. Such a choice is possible by compactness and continuity
of (8.1), since [xi_*,L] is strictly inside (alpha,b+1). Also
T_tau(K) is a subset of T_(tau_hat)(K_hat). Every real fluid point in
T_tau(K) belongs to O_g, by the exact graph description of D_g. Hence
(8.4) agrees with the actual field on every required real exterior
point, not merely on an outer leaf. Equation (8.3) gives the claimed
uniform linear estimate on the whole T_tau(K).

## 9. Quantifiers, source status, and conclusion of the candidate proof

The complete order is

    fixed k,d,c,a,xi_0,xi_*,L
      -> b, chi, reference real inverse/trace constants, M_0,C_b
      -> alpha,Omega,K_hat,L_rad,L_out
      -> t=L_out+2
      -> sigma_1,S and the coefficient/multiplier constants
      -> tau_hat,tau and positive epsilon
      -> every allowed g and its actual field.

The tube choices may equivalently be made before t, since they use the
fixed output Omega,Q_1 only. Take epsilon to be the minimum of the
finitely many positive bounds in (5.5), (6.3), the C¹ diffeomorphism
bound, the last graph inequalities, (xi_0-xi_*)/2, and (L-xi_0)/2.
The complete perturbed boundary then lies in the interior of K as well.
The constants in (8.3), made
larger if necessary, give C in S.md. Every constant is fixed before g;
none is a renamed norm of an unknown solution or continuation.

The proof imports only the exact real outgoing foundation of originally
reviewed C137 and the identity/domain of originally reviewed C140 H_0.
Their precise source packets, original responses and hashes accompany
this draft. The new full-m comparison, same-weight perturbation,
full original load, radial propagation and whole-fluid identification
are proved internally above and are not attributed to an earlier m=0
theorem. DLMF conventions are checked against the derived equations:
our lambda_(n,m) equals its lambda_n^|m|(q²)+q². We do not use its
fixed-m large-degree asymptotics for any uniform estimate.

This completes the AUTHOR proof attempt for the stated forward theorem.
It remains unverified. It proves no consumer about an unknown inner body
or common zeros, and no new full-fiber or general CB/SC uniqueness claim.

<!-- END VERBATIM FORWARD_PROOF -->

## Part II. Complete internal compact-core consumer

<!-- BEGIN VERBATIM CONSUMER_STATEMENT -->
# A finite-domain prolate consumer with a prechosen small-capacity core

Worker stage11r2b, continuation round24. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED. This is one complete conditional proof attempt.
No fact_submit is authorized or made. The actual forward extension below
is an independent premise, not a conclusion of this packet.

## Physical definitions

Fix arbitrary \(k>0\), \(d\in S^2\), and the coefficient-one incident wave
\(p(x)=\exp(ikd\cdot x)\). A legal CB obstacle is a nonempty bounded open
material \(A\subset\mathbb R^3\), path connected, with complete compact
embedded one-sided \(C^\infty\) connected boundary and connected own exterior
\(G_A=\mathbb R^3\setminus\overline A\). There is no genus restriction.
Its actual total field \(U_A=p+s_A\) solves
\[
 (\Delta+k^2)U_A=0\text{ in }G_A,\qquad U_A|_{\partial A}=0,
\]
and \(s_A\) is outgoing. The full complex far field uses FF4:
\[
 s_A(r\theta)=\frac{e^{ikr}}{4\pi r}F_A(\theta;d,k)+O(r^{-2}).
\]
Set
\[
 \mathcal F_{k,d}(A)=\{B:\ B\text{ is legal CB and }F_B=F_A
                         \text{ on the whole }S^2\}.
\]
For a compact real set \(C\), use the energy normalization
\[
 \operatorname{cap}_N(C)=
 \inf_{\substack{\varphi\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \varphi\geq1\ {\rm near}\ C}}
                  \int_{\mathbb R^3}|\nabla\varphi|^2 .
 \tag{1}
\]
Let \(\varepsilon_{043}(k,R)>0\) denote any threshold from the exact
reviewed C043 phase031(B): every smooth admissible reference with
connected own exterior, closure in \(B_R(c)\), and capacity below this
threshold is uniquely determined among all admissible competitors by
the same coefficient-one plane and full complex far field. That
competitor has no size, location, topology, or response-norm bound.
The threshold is uniform in \(c,d\). Only this historical clause is used.

## Fixed prolate geometry and supplied domains

Fix any \(c\in\mathbb R^3\), focal length \(f>0\), and level \(\xi_0>1\).
For \(\omega\in S^2\) put \(\eta=d\cdot\omega\),
\(\omega_\perp=\omega-\eta d\), and
\[
 X(\xi,\omega)=c+f\bigl(\sqrt{\xi^2-1}\,\omega_\perp+\xi\eta d\bigr),
 \qquad \xi>1.
 \tag{2}
\]
Define
\[
 \Sigma=\{c+sd:|s|\leq f\},\quad
 \xi(x)=\frac{|x-c-fd|+|x-c+fd|}{2f},\quad
 N_b=\{x:\xi(x)<b\},\quad K_b=\overline{N_b},\quad E=N_{\xi_0}.
 \tag{3}
\]
The inverse angular coordinate off \(\Sigma\) is denoted \(\omega(x)\).
Thus \(E\) has semiaxes \(f\xi_0,f\sqrt{\xi_0^2-1},
f\sqrt{\xi_0^2-1}\), with its long axis parallel to the original \(d\).

Choose a fixed \(R_c>f\). Choose \(b_c\), before any perturbation or
competitor, with
\[
 1<b_c<\min(\xi_0,R_c/f),\qquad
 \frac{8\pi f}{\log((b_c+1)/(b_c-1))}
                         <\varepsilon_{043}(k,R_c).
 \tag{4}
\]
Such a choice always exists, with \(f\) held fixed. The proof establishes
the exact formula
\[
 \operatorname{cap}_N(K_b)=
                  \frac{8\pi f}{\log((b+1)/(b-1))}.
 \tag{5}
\]
In particular \(K_{b_c}\Subset E\cap B_{R_c}(c)\).

Fix any \(1<\xi_*<b_c<\xi_0<L<\infty\), and the whole real shell
\[
 K=X([\xi_*,L]\times S^2).
\]
For \(\tau>0\) let
\[
 T_\tau(K)=\{z\in\mathbb C^3:\operatorname{dist}_{\mathbb C^3}(z,K)<\tau\}.
 \tag{6}
\]
The norm and distance here are Hermitian Euclidean ones. The dot product
in complex algebraic formulas is bilinear. For any finite \(S>0\), write
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_S=\{\omega\in Q:|\operatorname{Im}\omega|<S\},\qquad
 \|g\|_S=\sup_{Q_S}|g|.
 \tag{7}
\]
Holomorphy near \(\overline{Q_S}\) means holomorphy on a neighborhood
of that compact set in the complex manifold \(Q\).

Let \(\widetilde U_E\) be the exact original-plane C140 continuation
on \(\mathbb R^3\setminus\Sigma\). Its full, jointly holomorphic
representation is
\[
 \widetilde U_E(X(\xi,\omega))
      =e^{ikd\cdot c}W_0(\xi,d\cdot\omega),
 \qquad (\xi,\eta)\in(\mathbb C\setminus[-1,1])\times\mathbb C.
 \tag{8}
\]
This is the actual all-mode field of C140, not a formal separated
solution or a freely chosen illumination. There is a fixed
\(\tau_{\rm geom}>0\), depending only on the reference and \(K\),
such that it has a single-valued holomorphic Helmholtz realization
\(H_0\) on \(T_{2\tau_{\rm geom}}(K)\), described by focal-distance
branches in the proof.

## Conditional full-fiber theorem

For every fixed finite \(S>0\), and every fixed
\(0<\tau_+\leq\tau_{\rm geom}\), there are
\[
 \epsilon>0,\qquad \delta>0
 \tag{9}
\]
depending only on the data already fixed, such that the following holds.
Let \(g\) be holomorphic near \(\overline{Q_S}\), real on the real
sphere, with \(\|g\|_S<\epsilon\). Define
\[
 D_g=\Sigma\ \cup\
 \{x\notin\Sigma:\ 1<\xi(x)<\xi_0+g(\omega(x))\}.
 \tag{10}
\]
It is a legal CB obstacle with its entire boundary
\(\{X(\xi_0+g(\omega),\omega):\omega\in S^2\}\).

Suppose, independently of every hypothetical matching competitor, a
single-valued function \(H_g\) is supplied such that
\[
 \begin{split}
 &H_g\text{ is holomorphic on the entire }T_{\tau_+}(K),\\
 &(\partial_{z_1}^2+\partial_{z_2}^2+\partial_{z_3}^2+k^2)H_g=0,\\
 &H_g(x)=U_{D_g}(x)\quad
       \text{for every real }x\in G_{D_g}\cap T_{\tau_+}(K),\\
 &\sup_{T_{\tau_+}(K)}|H_g-H_0|<\delta.
 \end{split}
 \tag{11}
\]
Then
\[
                         \mathcal F_{k,d}(D_g)=\{D_g\}.
 \tag{12}
\]
The proof first excludes every strict-inner matching legal \(B\),
\(\overline B\Subset D_g\), by the finite-domain/core argument.
It then certifies the exact C142 C0–C4 conditions for this reference,
uses accepted fact \(f0504a2b98a31670\), part 4, to obtain the reference
condition (W), and constructs a global ambient \(C^1\)-small smooth
diffeomorphism to apply that fact's part 2. Thus strict containment
is derived for every distinct member of the full fiber; it is not
an extra hypothesis of (12).

No assumption on \(B\)'s proximity, analyticity, size, position, genus,
focal-segment containment, source norm, spectral gap, or resonance is
made. All its material, its complete wall, and the full hidden-fluid
scope of the native reduction remain included. No uniformity over
\(k,f,\xi_0\) or as \(\xi_*\downarrow1\) is asserted.

The tube width has no lower bound depending on \(B\), the core depth,
or a working chart. Smaller fixed real shells and smaller complex
products are chosen inside the supplied tube after \(S,\tau_+\) are
fixed. A forward theorem supplying a larger tube can simply restrict
to \(\min(\tau_+,\tau_{\rm geom})\). If an independent forward theorem
proves (11) with error at most \(C\|g\|_S\), the two error thresholds
are met by further reducing \(\epsilon\) below \(\delta/(1+C)\).
This implication does not supply that forward theorem.

The direct native predecessor is \(f0504a2b98a31670\) at the displayed
scopes. Exact historical C043, C140, and C142 inputs, actual reviews,
and source identities are retained in SOURCE_SCOPE.md and sources/.
The completed spherical consumer and its acceptance inside
\(c9b870abbc056ca4\) are method history, not newly proved claims here.
The result is conditional on (11); it is not an unconditional
perturbed-prolate theorem or the general CB/SC uniqueness theorem.

<!-- END VERBATIM CONSUMER_STATEMENT -->

<!-- BEGIN VERBATIM CONSUMER_PROOF -->
# Complete author proof of the conditional prolate consumer

AUTHOR_UNVERIFIED. All new arguments below are internal steps of the one
theorem in STATEMENT.md. They are not separately accepted facts.
The exact reviewed historical inputs retain their original scope;
the native input is fact \(f0504a2b98a31670\), parts 2 and 4.
There is no invocation of an unproved perturbed-field forward theorem.

## 1. Exact energy capacity with focal length fixed

Use the notation of the statement. For \(\xi>1\) put
\[
 a(\xi)=\sqrt{\xi^2-1},\qquad
 \ell(\xi)=\log\frac{\xi+1}{\xi-1}.
 \tag{13}
\]
The coordinate map \(X\) is a real analytic diffeomorphism
\((1,\infty)\times S^2\to\mathbb R^3\setminus\Sigma\).
Here are explicit inverse formulas and the required metric facts.
With \(y=x-c\), \(r_\pm=|y\mp fd|\), one has
\[
 \xi=(r_++r_-)/(2f),\qquad
 \eta=\frac{y\cdot d}{f\xi}=\frac{r_--r_+}{2f},\qquad
 \omega=\frac{y-(y\cdot d)d}{f\sqrt{\xi^2-1}}+\eta d.
 \tag{14}
\]
For \(x\notin\Sigma\), strictness in the triangle inequality gives
\(\xi>1\). Squaring the focal distances gives
\(|y_\perp|^2=f^2(\xi^2-1)(1-\eta^2)\); hence \(|\omega|=1\).
Conversely, for real \(X(\xi,\omega)\),
\(r_\pm=f(\xi\mp\eta)>0\), which proves both inverse identities.
All denominators are nonzero off \(\Sigma\). These formulas prove
analyticity and nonsingular differential at every real point,
including both portions of the axis outside \(\Sigma\).

For a tangent angular variation \(d\omega\), differentiation of (2)
gives \(\partial_\xi X\cdot d_\omega X=0\), since
\(a'a=\xi\) and \(\omega\cdot d\omega=0\). Also
\[
 |\partial_\xi X|^2
       =f^2\frac{\xi^2-\eta^2}{\xi^2-1},\qquad
 dx=f^3(\xi^2-\eta^2)\,d\xi\,d\omega .
 \tag{15}
\]
For example the latter follows by using \((\eta,\phi)\) away from
the two poles and computing the three mutually orthogonal scale
factors; \(d\omega=d\eta\,d\phi\). The resulting smooth volume
identity extends through real pole charts, and the poles have
zero angular area. Thus for a smooth real test \(\varphi\), its
gradient energy on \(\xi>b\) is at least its radial contribution
\[
 f\int_{S^2}\int_b^\infty
        (\xi^2-1)|\partial_\xi(\varphi\circ X)|^2\,d\xi\,d\omega .
 \tag{16}
\]
Equality holds for functions depending only on \(\xi\), because
all angular derivatives vanish. The omitted angular quadratic
form is nonnegative; no sign estimate has been discarded.

If \(\varphi\in C_c^\infty\) is admissible for \(K_b\), then
\(\varphi(X(b,\omega))\geq1\) for every real \(\omega\), and its
restriction to every increasing \(\xi\)-ray vanishes for large
\(\xi\). Weighted Cauchy–Schwarz gives
\[
 1\leq
 \left|\int_b^\infty\partial_\xi(\varphi\circ X)\,d\xi\right|^2
 \leq
 \left(\int_b^\infty(\xi^2-1)|\partial_\xi(\varphi\circ X)|^2\,d\xi\right)
 \left(\int_b^\infty\frac{d\xi}{\xi^2-1}\right).
 \tag{17}
\]
The last integral is \(\ell(b)/2\). Integrating (17) over the sphere
and using (16) proves the lower bound \(8\pi f/\ell(b)\) in (5).

For the reverse inequality, fix \(b'>b\) and \(T>b'\), and define
a compactly supported real Lipschitz function on physical space by
\[
 v_{b',T}(x)=
 \begin{cases}
 1,&\xi(x)\leq b',\\
 [\ell(\xi(x))-\ell(T)]/[\ell(b')-\ell(T)],
                                      &b'<\xi(x)<T,\\
 0,&\xi(x)\geq T.
 \end{cases}
 \tag{18}
\]
It is constant near \(\Sigma\), so the nonsmoothness of \(\xi\) on
that segment causes no regularity problem. It is Lipschitz across
the two smooth level surfaces and belongs to \(H^1(\mathbb R^3)\).
Since \(\ell'(\xi)=-2/(\xi^2-1)\), (15) gives exactly
\[
 \int|\nabla v_{b',T}|^2
 =\frac{16\pi f}{[\ell(b')-\ell(T)]^2}
              \int_{b'}^T\frac{d\xi}{\xi^2-1}
 =\frac{8\pi f}{\ell(b')-\ell(T)}.
 \tag{19}
\]
Convolve \(v_{b',T}\) with a nonnegative smooth compactly supported
mollifier of integral one and support radius smaller than the
distance from \(K_b\) to \(\partial N_{b'}\). The result is smooth,
compactly supported, and exactly one near \(K_b\); it is admissible
in (1). Jensen's inequality followed by Fubini bounds its gradient
energy by (19). Let \(T\to\infty\) and then \(b'\downarrow b\).
This proves (5), with precisely the normalization (1).

In particular \(\operatorname{cap}_N(K_b)\to0\) as \(b\downarrow1\)
while \(f\) remains fixed. The diameter tends to \(2f\), not to zero.
Furthermore
\[
 |X(\xi,\omega)-c|^2=f^2(\xi^2-1+\eta^2)\leq f^2\xi^2.
 \tag{20}
\]
Consequently a choice (4) puts the entire closed \(K_{b_c}\) in
\(B_{R_c}(c)\) and strictly inside \(E\).
This is an elementary admissible-cutoff proof, so no capacity
formula from an external source is assumed.

## 2. Fixed bounded confocal products inside any supplied small tube

Choose once and for all
\[
 \xi_*<b_-<b_c<\xi_0<b_+<L,\qquad
 I=[b_-,b_+],\qquad K_{\rm w}=X(I\times S^2).
 \tag{21}
\]
These choices precede \(g,H_g,B\). The input shell \(K\) is larger
than \(K_{\rm w}\). All subsequent products lie in the same supplied
\(T_{\tau_+}(K)\); none asks the forward task for a different depth.

First construct the reference physical branches. The two foci have
positive distance from \(K\). For \(z=x+u+iv\) near a point \(x\in K\),
\[
 \operatorname{Re}((z-c\mp fd)\cdot(z-c\mp fd))
       =|x+u-c\mp fd|^2-|v|^2>0
 \tag{22}
\]
when the tube is sufficiently small, uniformly over compact \(K\).
Indeed if \(m\) is its minimum distance to either focus, a distance
less than \(m/4\) makes the right side at least \(m^2-2m(m/4)>0\).
The positive real square-root branch therefore defines holomorphic
\(r_\pm(z)\). Set \(\xi(z)=(r_+(z)+r_-(z))/(2f)\). By further
shrinking the fixed width, \(\operatorname{Re}\xi(z)>1\).
Then the branch of \(a(\xi(z))\) positive on real \(\xi>1\) and the
angular formula (14) are holomorphic. The same squared-distance
identities give \(\omega(z)\cdot\omega(z)=1\). All these branches
commute with conjugation.

Choose \(\tau_{\rm geom}>0\) with these properties on a neighborhood
of \(\overline{T_{2\tau_{\rm geom}}(K)}\). Composing the exact C140
\(W_0\) with \((\xi(z),d\cdot\omega(z))\) defines \(H_0\) there.
It solves the holomorphic Helmholtz equation: on the real open shell
it is the actual C140 continuation and solves that equation; a
holomorphic function vanishing on a real open subset of \(\mathbb R^3\)
vanishes on its complex neighborhood by successive one-variable
identity theorems, then on the connected tube by continuation.
The tube is connected because it is a union of balls along connected
\(K\). This establishes the asserted reference realization.

Now fix any finite \(S>0\) and \(0<\tau_+\leq\tau_{\rm geom}\).
For \(u>0\) put
\[
 \mathcal R_u=\{\xi\in\mathbb C:\operatorname{dist}(\xi,I)<u\}.
 \tag{23}
\]
These are convex radial stadiums. Choose an auxiliary \(s_0>0\)
with \(\overline{\mathcal R_{s_0}}\subset\{\operatorname{Re}\xi>1\}\),
and let \(M_a\) bound \(|a'|\) on that compact set.
There exist \(s,t>0\), as small as needed, such that
\[
 \begin{split}
 &4s<s_0,\qquad 4t<S,\qquad
 b_--4s>\sqrt{1+16t^2},\\
 &f\bigl[(M_a+1)4s\sqrt{1+32t^2}
                    +b_+(4t+8t^2)\bigr]<\tau_+/2.
 \end{split}
 \tag{24}
\]
All left-hand perturbation terms tend to zero with \(s,t\), and
\(b_->1\), so this is possible for every allowed \(\tau_+>0\).
Define, for \(j=2,3,4\),
\[
 \mathcal U_j=\mathcal R_{js}\times Q_{jt},\qquad
 \Omega_j=X(\mathcal U_j),
 \tag{25}
\]
where \(X\) now uses the holomorphic branch \(a(\xi)\).

To verify containment, write \(\omega=u+iv\in Q_{4t}\).
Then \(u\cdot v=0\), \(|u|^2=1+|v|^2\), and
\(|\omega|^2=1+2|v|^2\). For \(e=u/|u|\in S^2\),
\[
 |\omega|\leq\sqrt{1+32t^2},\qquad
 |\omega-e|\leq4t+8t^2.
 \tag{26}
\]
For \(\xi\in\mathcal R_{4s}\), take \(\xi_r\in I\) with
\(|\xi-\xi_r|<4s\). The derivative bound for \(a\) along the
segment gives
\[
 |X(\xi,\omega)-X(\xi_r,e)|
 \leq f\bigl[(M_a+1)4s\sqrt{1+32t^2}
                   +b_+(4t+8t^2)\bigr]<\tau_+/2.
 \tag{27}
\]
The non-strict version holds on the compact closures. Hence
\(\overline{\Omega_4}\Subset T_{\tau_+}(K)\).

These images really are physical coordinate domains. Put
\(\eta=d\cdot\omega\). On \(\mathcal U_4\),
\(\operatorname{Re}(\xi\pm\eta)>0\) by (24), because
\(|\operatorname{Re}\eta|\leq\sqrt{1+16t^2}\). Algebra gives
\[
 (X(\xi,\omega)-c\mp fd)^2=f^2(\xi\mp\eta)^2.
 \tag{28}
\]
Since the physical roots from (22) have the branch with positive
real part, they equal \(f(\xi\mp\eta)\). The inverse (14) therefore
recovers exactly \((\xi,\omega)\) on \(\mathcal U_4\).
It is a holomorphic inverse, and differentiating this identity
gives full rank. Thus \(X\) is biholomorphic on these products, their
images are open, and
\[
 K_{\rm w}\subset\Omega_2,\qquad
 \overline{\Omega_2}\Subset\Omega_3,\qquad
 \overline{\Omega_3}\Subset\Omega_4.
 \tag{29}
\]
The products are bounded and conjugation invariant. Each \(Q_t\)
is connected: the path
\(\lambda\mapsto\sqrt{1+\lambda^2|v|^2}\,e+i\lambda v\)
joins \(\omega=u+iv\) to \(e\) within \(Q_t\), and \(S^2\) is
connected. The complex Jacobian obstruction \(\xi^2-\eta^2=0\)
is excluded by (24), without deleting either real axis.
No global physical chart on \((\mathbb C\setminus[-1,1])\times Q\)
is claimed.

## 3. The exact reference quotient, multiplicities, and all axis fibers

We state exactly the historical C140 input being consumed. Its original
candidate is fixed at commit c7189317c2cfe897a3077d80c41489dd2d02114f,
PROOF.md SHA-256
9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.
The actual correct review is run 20261015T114133Z_bedc304362fe,
archived at fd8d23eb97c6070b1a60b23fe233238d9f388389.
These originals and their bindings are included unchanged in sources/C140/.

Write \(q=kf\), \(\theta_0=kd\cdot c\), and
\(\Omega=\mathbb C\setminus[-1,1]\).
C140 Lemma 4.1, original lines 359–421, provides the full sum
\[
 S_{\rm out}(\xi,\eta)=\sum_{n\geq0}I_n(\xi_0)r_n(\xi)S_n(\eta),
 \qquad W_0(\xi,\eta)=e^{iq\xi\eta}-S_{\rm out}(\xi,\eta).
 \tag{30}
\]
Here \(S_n\) are that source's complete real normalized angular
spheroidal modes for the original axial plane, \(I_n\) its actual
plane coefficients, and \(r_n\) its outgoing radial modes normalized
at the reference wall. The inherited assertion includes normal
convergence with every fixed mixed derivative on every compact subset
of \(\Omega\times\mathbb C\), the real homogeneous Helmholtz equation
on all \(\mathbb R^3\setminus\Sigma\), whole-wall identity
\(W_0(\xi_0,\eta)=0\) for all complex \(\eta\), and actual exterior
identification (8), including full outgoing radiation. No truncated
series is used.

The carrying part of C140 Lemma 5.3, original lines 592–618, says more
than its last equality: every nonconstant common holomorphic curve
germ of \(W_0,W_0^\sharp\) through a point with real \(\xi=b>1\)
is carried by a closed connected pure analytic curve on which
\(\xi\equiv b\). Its nonconstant angular projection then forces the
whole layer to vanish, and the separate C048(A) whole-confocal-layer
exclusion yields \(b=\xi_0\). The proof uses Lemmas 5.1–5.2 with all
slit ends, ramification and local branches retained, not proper global
projection or simple zeros. Its hypothesis puts no reality condition
on the initial \(\eta\).

Define on \(\Omega\times\mathbb C\)
\[
 R_0(\xi,\eta)=\frac{W_0(\xi,\eta)}{\xi-\xi_0},\qquad
 R_0^\sharp(\xi,\eta)=
                   \frac{W_0^\sharp(\xi,\eta)}{\xi-\xi_0}.
 \tag{31}
\]
The whole-wall identity makes the apparent poles removable, jointly
holomorphically. A local radial integral gives the extension across
\(\xi=\xi_0\), agreeing with division away from it.

We will use the following elementary Cauchy argument twice. If the
actual sound-soft field on the connected smooth own exterior of a
bounded obstacle has zero normal trace on an open wall patch, extend
that field by zero across a smaller patch. Its zero Dirichlet trace
makes the extension \(H^1\). Green's formula against a compactly
supported smooth test shows that its distributional Helmholtz equation
has no interface term, since both Cauchy traces are zero. Multiplying
the extension by \(e^{kv}\), with an auxiliary real variable \(v\),
produces a distributionally harmonic function in four real variables.
Weyl's lemma and harmonic analyticity make the extension real analytic.
It vanishes on the open material side, hence in a whole neighborhood.
Unique continuation in the connected own exterior would give zero
everywhere, contradicting \(U=p+O(|x|^{-1})\), \(|p|=1\).
This is also the explicit actual-field argument in C140 lines 659–666.
It requires no wall analyticity or uniform competitor estimates.

The entire function \(R_0(\xi_0,\eta)=\partial_\xi W_0(\xi_0,\eta)\)
is not identically zero. Otherwise the complete reference wall would
have zero value, zero angular derivatives, and zero radial derivative.
The coordinate inverse (14) shows that the physical gradient would
vanish there: the radial vector is transverse to a level surface and
the angular derivatives span its tangent plane. The reference field
is the actual exterior field, so the preceding Cauchy argument gives
a contradiction. This proves generic multiplicity one along the
known divisor, while allowing higher multiplicity at individual points.

At each \((b,\eta_*)\) with real \(b>1\), the common-zero germ of
\(R_0,R_0^\sharp\) is empty or zero dimensional. Indeed, a nonisolated
common zero in a complex surface supplies a nonconstant parametrized
common curve germ. The exact local analytic-set assertion is C140
Lemma 5.1's stated input (C139 §2.2): a proper analytic subset of a
complex surface has finitely many local parametrized curve branches,
including ramified ones. On each branch of one nonzero defining
function the second either vanishes identically or has an isolated
zero; if all restrictions were isolated there could not be a
nonisolated common zero. The defining pair here is proper because
the reference field is not identically zero.

Such a common curve for (31) is also one for \(W_0,W_0^\sharp\).
The carrying C140 result forces its entire carrier to
\(\xi\equiv\xi_0\). A nonconstant parametrized curve with that radial
coordinate has nonconstant \(\eta\), with an open image. It would
force \(R_0(\xi_0,\eta)\equiv0\) by the one-variable identity
theorem, contradicting the preceding paragraph. This proves the
claimed zero dimensionality, at arbitrary critical or multiple zeros
as well as regular ones.

On \(\Omega_4\), using its actual inverse coordinates, let
\[
 s_0(z)=\xi(z)-\xi_0,\quad
 P_0=H_0/s_0=e^{i\theta_0}R_0(\xi,d\cdot\omega),\quad
 Q_0=H_0^\sharp/s_0=e^{-i\theta_0}R_0^\sharp(\xi,d\cdot\omega).
 \tag{32}
\]
These are holomorphic quotients. At a real \(x\in K_{\rm w}\), a
nonzero meridional pair gives an empty zero germ. At a common zero,
the meridional common zero is isolated by the preceding argument.
After shrinking a neighborhood, the physical common-zero set is
therefore contained in a single fiber of
\((\xi,\omega)\mapsto(\xi,d\cdot\omega)\).

In a real orthogonal frame with \(d=e_3\), that fiber is
\[
 \xi=b,\qquad \omega_3=\eta_*,\qquad
 \omega_1^2+\omega_2^2=1-\eta_*^2.
 \tag{33}
\]
It is complex one dimensional. At \(\eta_*=\pm1\), it is the union
of the two complex lines \(\omega_1+i\omega_2=0\) and
\(\omega_1-i\omega_2=0\), with their intersection retained.
It is not reduced to a single real pole, and the projection need
not be a submersion at that intersection. Biholomorphy of (25)
preserves dimension. We have proved
\[
 \dim_{\mathbb C}(\{P_0=Q_0=0\},x)\leq1
                         \quad(x\in K_{\rm w}).
 \tag{34}
\]
This is absence of a complex hypersurface in three variables near
the entire real compact shell; it does not assert absence of curves.

## 4. Fixed proper projections and side-boundary margins

Here is the full stability argument needed for (34).
The primary source of the method is Jean-Pierre Demailly,
Complex Analytic and Differential Geometry, version 2012-06-21,
Chapter II, Theorem 5.9, Lemma 8.1(a), and the proof of Proposition
8.2, printed pp.104 and 116–117. The exact statements used are:
(i) a compact analytic subset of a complex space whose global
holomorphic functions separate points is finite;
(ii) a finite holomorphic map, meaning proper with finite fibers,
has source dimension at most target dimension.
The slicing/side-boundary proof is supplied here for varying pairs
of functions; we do not apply the fixed-map Proposition 8.2 as an
unstated infinite-dimensional parameter theorem.

At a real \(x\in K_{\rm w}\) where \(P_0,Q_0\) are not jointly zero,
choose a small ball with closure in \(\Omega_2\) where
\((|P_0|^2+|Q_0|^2)^{1/2}\) has positive minimum.
Uniformly smaller perturbations have no common zero on that ball.

At a joint zero, (34) and local finiteness give only finitely many
positive-dimensional irreducible germ components, each a curve.
Choose a complex linear coordinate \(w\), centered at \(x\), whose
restriction is not identically zero on any of them. Such coordinates
exist because the forbidden forms for each nontrivial germ are a
proper linear subspace and there are finitely many. The intersection
of the reference zero set with \(w=0\) is isolated at \(x\).
Complete \(w\) to complex linear coordinates \((w,\zeta)\) with
\(\zeta\in\mathbb C^2\). Choose a sufficiently small closed fiber
ball \(\overline{B_\beta}\) on \(w=0\) whose reference zero set
consists just of the origin. Compactness of its boundary and
continuity allow \(\alpha>0\) such that
\[
 \overline{\Delta_\alpha}\times\overline{B_\beta}
                  \Subset\Omega_2,\qquad
 m_x=\min_{\overline{\Delta_\alpha}\times\partial B_\beta}
                (|P_0|^2+|Q_0|^2)^{1/2}>0.
 \tag{35}
\]
The same construction works for a zero dimensional germ. Coordinate
changes are understood in (35); they are fixed reference choices.
Neither a nonzero differential of the pair nor simple zeros are needed.

Let \(P,Q\) be holomorphic on \(\Omega_2\), and suppose
\(\sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<m_x/2\).
Their common-zero set \(Z\) misses the whole fixed side boundary
in (35). Its projection
\[
 Z\cap(\Delta_\alpha\times B_\beta)\longrightarrow\Delta_\alpha
 \tag{36}
\]
is proper: for every compact subset \(C\) of the base disk the
inverse image is closed in \(C\times\overline{B_\beta}\), hence
compact, and cannot meet the fiber boundary. Each fiber is a
compact analytic subset of \(B_\beta\); the two coordinate
functions separate its points. Source assertion (i) makes it finite.
Assertion (ii) gives dimension at most one for the common-zero set
throughout the product. One can also see the last step at a regular
point of a hypothetical component of dimension at least two:
the maximum rank of its map to a disk is at most one, so the
constant-rank theorem gives a positive-dimensional fiber, a
contradiction. This retains singular points and all multiplicities.

Take smaller open neighborhoods with closures in the respective
products or zero-free balls. Finitely many cover compact \(K_{\rm w}\).
Their union \(V\) satisfies \(K_{\rm w}\subset V\Subset\Omega_2\).
The minimum of the finitely many positive tolerances gives
\(\eta_*>0\) such that
\[
 \sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<\eta_*
 \ \Longrightarrow\
 \dim_{\mathbb C}(\{P=Q=0\},z)\leq1\quad(z\in V).
 \tag{37}
\]
In particular, a fixed \(\tau_->0\) can be chosen with
\(\overline{T_{\tau_-}(K_{\rm w})}\subset V\).
All charts, projections, side boundaries and tolerances have now
been selected from the reference, the already supplied tube width,
and the fixed shell. They precede the perturbation and the competitor.

## 5. Division by the actual moving wall and its quantitative control

Write \(e=\|g\|_S\) and
\(h_g(\xi,\omega)=H_g(X(\xi,\omega))\) on \(\mathcal U_4\);
write \(h_0=H_0\circ X\).
Initially require
\[
 e<\min\{s/2,(\xi_0-b_c)/2,(b_+-\xi_0)/2\}.
 \tag{38}
\]
The real graph \(\xi=\xi_0+g(\omega)\) is smooth, embedded and
one-sided because \(X\) is a diffeomorphism of the real product.
Its subgraph contains \(K_{b_c}\) and is contained in \(N_{b_+}\).
It is open also at \(\Sigma\), because it contains the open
confocal core \(N_{b_c}\). Points can be connected through that
core by decreasing \(\xi\) at fixed angle; the material is path
connected. Its complete boundary is the graph of \(S^2\), hence
connected. The exterior is connected by increasing-\(\xi\) paths
to one outer confocal layer. This proves legality of \(D_g\) and
\[
                 K_{b_c}\Subset D_g\Subset N_{b_+}.
 \tag{39}
\]
The compact containment on the right means
\(\overline{D_g}\subset N_{b_+}\).

We spell out the identity principle used for wall complexification.
Near a real point of \(S^2\), after a real orthogonal change,
use the angular holomorphic chart
\((u_1,u_2)\mapsto(u_1,u_2,\sqrt{1-u_1^2-u_2^2})\) with the
branch specified by that point. A holomorphic function zero for
real \((u_1,u_2)\) in a rectangle is zero on a complex polydisk:
apply the one-variable identity theorem first in one coordinate
and then in the other. Connectedness of \(Q_S\) then propagates
any such identity to all of \(Q_S\).
In particular real-on-\(S^2\) implies
\[
              g(\overline\omega)=\overline{g(\omega)}
                      \quad(\omega\in Q_S).
 \tag{40}
\]

For \(\omega\in Q_{4t}\), (38) puts \(\xi_0+g(\omega)\) in
\(\mathcal R_s\), so
\(\omega\mapsto h_g(\xi_0+g(\omega),\omega)\) is holomorphic.
For real \(\omega\), approach the actual known wall from its
increasing-\(\xi\) exterior. The supplied equality (11), its
complete Dirichlet trace, and continuity of \(H_g\) give zero.
The preceding identity principle and connectedness of \(Q_{4t}\)
give the full complex identity
\[
                  h_g(\xi_0+g(\omega),\omega)=0.
 \tag{41}
\]
The same holds for \(h_g^\sharp\). Here sharp means coefficient
reflection on the same conjugation-invariant domain, not a new
illumination or an antiholomorphic function.

On \(\Omega_4\) define the actual known-wall factor
\[
                     s_g(z)=\xi(z)-\xi_0-g(\omega(z)).
 \tag{42}
\]
It is fixed by sharp and has radial derivative one in product
coordinates. On \(\mathcal U_2\), define
\[
 \begin{split}
 P_g(X(\xi,\omega))
   &=\int_0^1
      \partial_\xi h_g\bigl(\xi_0+g(\omega)
                       +u(\xi-\xi_0-g(\omega)),\omega\bigr)\,du,\\
 Q_g(X(\xi,\omega))
   &=\int_0^1
      \partial_\xi h_g^\sharp\bigl(\xi_0+g(\omega)
                       +u(\xi-\xi_0-g(\omega)),\omega\bigr)\,du .
 \end{split}
 \tag{43}
\]
Every radial segment lies in the convex \(\mathcal R_{2s}\).
Differentiation under the integral on compact subdomains proves
holomorphy. The fundamental theorem of calculus and (41) give
\[
                    H_g=s_gP_g,\qquad H_g^\sharp=s_gQ_g
                                      \quad\hbox{on }\Omega_2 .
 \tag{44}
\]
This includes the moving wall itself. It is the elementary Hadamard
division argument; a method source is Maciej P. Denkowski,
A c-holomorphic effective Nullstellensatz with parameter,
arXiv:1406.5310v1, Lemma 2.1, p.5. That lemma assumes a locally
compact first-countable parameter space, a convex variable domain,
holomorphic sections and vanishing at the variable origin, and
obtains division by coordinate functions using this integral.
We use the displayed integral directly, not its parameter theorem
on a Banach ball of shapes.

Let \(d_H=\sup_{T_{\tau_+}(K)}|H_g-H_0|\). On \(\mathcal U_4\)
the corresponding difference of compositions is at most \(d_H\).
A radial disk of radius \(s\) about any point of
\(\mathcal R_{2s}\) lies in \(\mathcal R_{3s}\); Cauchy's estimate
gives \(|\partial_\xi(h_g-h_0)|\leq d_H/s\) on
\(\mathcal R_{2s}\times Q_{2t}\).
Set the finite reference constant
\[
 M_2=\sup_{\overline{\mathcal R_{3s}}\times\overline{Q_{2t}}}
                          |\partial_\xi^2h_0|.
 \tag{45}
\]
For the baseline formula (43), replace \(g\) by zero and \(h_g\)
by \(h_0\). The reference integration arguments differ by
\((1-u)g(\omega)\). Their joining segment remains in the same
convex radial stadium. Subtraction of the two integral formulas
therefore gives
\[
 \sup_{\Omega_2}|P_g-P_0|
        \leq d_H/s+(M_2/2)e,\qquad
 \sup_{\Omega_2}|Q_g-Q_0|
        \leq d_H/s+(M_2/2)e .
 \tag{46}
\]
The reflected estimate has the same constants by conjugation
invariance. No lower bound for \(|s_g|\) or for a conormal trace
is used anywhere in this estimate.

Choose fixed positive thresholds
\[
 \begin{split}
 \epsilon_N&=\min\{s/2,(\xi_0-b_c)/2,(b_+-\xi_0)/2,
                           \eta_*/[4(1+M_2)]\},\\
 \delta_N&=s\eta_*/8 .
 \end{split}
 \tag{47}
\]
If \(e<\epsilon_N\) and \(d_H<\delta_N\), the sum of the two
bounds in (46) is less than \(\eta_*\). By (37),
\[
               \dim_{\mathbb C}(\{P_g=Q_g=0\},z)\leq1
                                            \quad(z\in V).
 \tag{48}
\]
This is the complete finite-domain perturbed ideal estimate.

## 6. Strict-inner exclusion for every original legal competitor

Suppose a legal CB obstacle \(B\) has the same complete FF4 data
as \(D_g\) and \(\overline B\Subset D_g\).
On connected \(G_{D_g}\subset G_B\), the actual fields agree.
To recall the physical argument, outside a common enclosing ball
their outgoing difference has zero far field. In its complete
spherical-harmonic outgoing expansion every coefficient is a
nonzero fixed multiple of the corresponding far-field coefficient,
so the difference vanishes there. Analytic unique continuation
gives equality on connected \(G_{D_g}\).
This is the original Rellich/exterior foundation retained in C043
and C140. It does not assert equality on unexamined hidden fluid.

The supplied \(H_g\) agrees with \(U_{D_g}\) on the whole real
exterior portion of its tube. Thus these fields also define a
single real analytic Helmholtz continuation on the union of that
real tube and \(G_{D_g}\). This is not the physical material-zero
extension, which need not be homogeneous across a wall.

The function \(\xi(x)\) is continuous even on \(\Sigma\). Put
\[
                         b_B=\max_{\overline B}\xi(x).
 \tag{49}
\]
By (39), \(b_B< b_+\). If \(b_B>b_c\), a maximizing point \(x_*\)
lies off \(\Sigma\) and on the actual complete wall of \(B\).
Indeed \(\xi\) has no critical point off \(\Sigma\), as follows
from (14); increasing its coordinate slightly inside an open
material neighborhood would contradict maximality.

The entire shell
\[
                    \mathcal S_B=\{x:b_B<\xi(x)<b_+\}
 \tag{50}
\]
lies in \(G_B\), lies in the supplied real tube, and is connected,
by (14). On its nonempty outer sub-shell
\(\max(b_B,\xi_0+e)<\xi<b_+\), both actual equality and (11)
give \(U_B=H_g\). Unique continuation on (50) yields equality
throughout (50).

Write \(x_*=X(b_B,\omega_*)\). The whole increasing leaf ray
\(X(b_B+u,\omega_*)\), \(u>0\), avoids every part of \(\overline B\)
by (49). Its initial part lies in (50); farther out it meets the
actual known exterior, and beyond the supplied shell remains in
that exterior. Thus the path supplies actual exterior accessibility
without a focal-containment or complement-connectivity assumption
for \(B\) with the core removed.

Choose a sufficiently small smooth one-sided wall box \(C\) at
\(x_*\), with closure in
\[
                 D_g\cap\{b_-<\xi<b_+\}\cap V\cap\mathbb R^3 .
 \tag{51}
\]
It has a connected actual fluid half-box \(C_+\). The initial ray
meets \(C_+\cap\mathcal S_B\), an open nonempty intersection.
Unique continuation from (50) gives \(H_g=U_B\) on \(C_+\).
Taking the smooth exterior traces gives on the relatively open
actual wall patch \(M=\partial B\cap C\)
\[
 H_g=0,\qquad \nabla H_g=q_B\nu_B,\qquad
                     q_B=\partial_{\nu_B}U_B ,
 \tag{52}
\]
where \(\nu_B\) points out of material. These are the actual
unnormalized traces. Tangential derivatives vanish because the
entire Dirichlet trace on the patch vanishes.

By the Cauchy argument in §3, \(q_B\) cannot vanish on all of \(M\).
Choose \(y\in M\) with \(q_B(y)\ne0\) and a unit complex number
\(\alpha\) with \(\operatorname{Re}(\alpha q_B(y))\ne0\).
The real analytic function
\(h(x)=\operatorname{Re}(\alpha H_g(x))\) has nonzero gradient
\(\operatorname{Re}(\alpha q_B(y))\nu_B(y)\) at \(y\).
Its zero set is a real analytic graph near \(y\).
The actual smooth wall contained in that graph has the same
tangent plane; projection to that plane is a local diffeomorphism.
Uniqueness of the implicit graph makes the two graphs coincide
after shrinking. This derives a real analytic patch of the
actual wall; no global or initially local analyticity of \(B\)
has been assumed.

The holomorphic function
\[
                 A_h(z)=
                 [\alpha H_g(z)+\overline\alpha H_g^\sharp(z)]/2
 \tag{53}
\]
has nonzero differential at \(y\) and is real under sharp.
The holomorphic implicit function theorem gives a smooth complex
hypersurface \(\mathcal H=\{A_h=0\}\), as a graph of one coordinate
over two. Its graph is real on the real base, by conjugation and
uniqueness, and that real graph is the wall patch just obtained.
Restricting \(H_g,H_g^\sharp\) to the complex graph and applying
the identity theorem successively in its two base variables shows
that both vanish on all of \(\mathcal H\) near \(y\).

Since \(y\in D_g\setminus\Sigma\), the actual known-wall factor
satisfies
\[
                       s_g(y)=\xi(y)-\xi_0-g(\omega(y))<0.
 \tag{54}
\]
It is a holomorphic unit in a sufficiently small neighborhood of
this point. Equation (44) puts \(\mathcal H\) in
\(\{P_g=Q_g=0\}\), contradicting (48), because \(y\in V\).
This excludes every strict-inner \(B\) with \(b_B>b_c\).
The point \(y\), its phase and its boxes may depend on \(B\)
and may be arbitrarily small. They enter none of the fixed
constants, complex domains, or tolerances.

If instead \(b_B\leq b_c\), (49) gives the containment of the
WHOLE compact obstacle \(\overline B\subset K_{b_c}\), so
\[
 \overline B\subset B_{R_c}(c),\qquad
 \operatorname{cap}_N(\overline B)
       \leq\operatorname{cap}_N(K_{b_c})
       <\varepsilon_{043}(k,R_c).
 \tag{55}
\]
Apply exactly historical C043 phase031(B), with \(B\) as its
small-capacity reference and \(D_g\) as its arbitrary competitor.
They have the same original \(k,d,p\) and full complex data.
The theorem gives \(B=D_g\), contradicting strict containment.
No capacity estimate for a truncated portion of \(B\), and no
unknown response estimate, has replaced (55).

Both possibilities in (49) are excluded. This proves the complete
strict-inner consumer under the thresholds (47), without yet using
the full-fiber reduction. All hidden material of \(B\) was retained.

## 7. Exact C142 certification for every fixed axial prolate reference

We now pay the independent reference condition needed by native
fact \(f0504a2b98a31670\). Its part 4 consumes the exact C142
C0–C4 block and the declared reviewed compact-cut analytic input.
The original TRANSFERABLE_CRITERION.md is included unchanged in
sources/C142/: commit f4788f132341cad3e94de5e98ab789add29b72bb,
SHA-256 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
We check each of its conditions, with its local radial variable
denoted here by \(\xi\).

**C0.** Take \(\sigma=1\), reference \(E=N_{\xi_0}\), and exactly
the segment \(\Sigma\) in (3). It lies in an affine plane and is
compactly contained in \(E\). The entire boundary has positive
distance from it. The real analytic diffeomorphism required in C0
is (2), on all \((1,\infty)\times S^2\); (14) proves its inverse
and nonsingular differential, including the real axes.
The reference is a smooth convex ellipsoid, with connected
material, complete boundary and own exterior, hence legal CB.

**C1.** On the WHOLE product \(\Omega\times Q\), define
\[
             \widehat W(\xi,\omega)=W_0(\xi,d\cdot\omega).
 \tag{56}
\]
This is single-valued and holomorphic by the exact C140 Lemma 4.1.
Equation (30) is its complete sum, with the normal convergence
and all mixed derivative tails of that lemma. The physical
function \(e^{i\theta_0}\widehat W(\xi(x),\omega(x))\)
is the real analytic homogeneous Helmholtz continuation on ALL
\(\mathbb R^3\setminus\Sigma\), with actual exterior identification
for the original \(p\). Its whole \(\xi_0\)-layer trace is zero.
Thus the equation and the physical identification, not merely
holomorphy of a formal series, are exactly those required in C1.
This reference product does not claim that \(X\) is one physical
complex chart on that whole product.

**C2.** Set
\[
 \Phi(\xi,\omega)=q\xi(d\cdot\omega),\qquad q=kf>0,\qquad v=d.
 \tag{57}
\]
For real coordinates,
\(kd\cdot X(\xi,\omega)-\theta_0=q\xi(d\cdot\omega)\);
the leading angular direction is the original incident direction.
The full phase is real under sharp and its C2b remainder is
identically zero, so \(C_\Phi=0\).

Define on the whole product
\[
 \widehat S=e^{i\Phi}-\widehat W
           =S_{\rm out}(\xi,d\cdot\omega),\quad
 \widehat A=e^{-iq\xi}\widehat S,\quad
 \widehat A^\sharp=e^{iq\xi}\widehat S^\sharp .
 \tag{58}
\]
The exact C140 Lemma 4.2, original lines 422–465, supplies fixed
certified constants \(C_A\geq1,b_A\geq0,r\geq4\), from its
all-mode estimates and physical reference data, for which
\[
 \max\{|e^{-iq\xi}S_{\rm out}(\xi,\eta)|,
        |e^{iq\xi}S_{\rm out}^\sharp(\xi,\eta)|\}
 \leq \frac{C_A e^{b_A(1+2|\eta|)}}{|\xi|}
       \quad (|\xi|\geq r,\ \eta\in\mathbb C).
 \tag{59}
\]
Its explicit definitions are \(C_A=\max(1,C_I C_R C_S)\) and
\(b_A=a+4BH\), with the independently bounded plane, radial and
angular constants of its preceding lemmas. The original summation
uses the factorial tails and \((n+1)^2\leq4^n\). We import that
reviewed complete estimate, not a definition by an unknown norm
of a desired continuation.

Since \(d\) is real unit and the complex norm is Hermitian,
\(|d\cdot\omega|\leq\|\omega\|\). Therefore (59) gives the exact
C2a bound
\[
       \max(|\widehat A|,|\widehat A^\sharp|)
       \leq \frac{C_A\exp(2b_A(1+\|\omega\|))}{|\xi|}
                \quad(|\xi|\geq r,\ \omega\in Q).
 \tag{60}
\]
Take \(C=C_A,B=2b_A,Z=r\) in C142. In particular \(Z\geq2\).
The sharp is formed before restriction to any line; the outgoing
and incoming phases in (59)–(60) are both retained. This is an
all-\(Q\) estimate, not a bounded-angular Green estimate.

**C3.** Fix a real \(\omega_0\ne\pm d\) and a real orthonormal
tangent pair \(u_1,u_2\). Set
\[
 e_\pm=u_1\pm i u_2,\qquad
 \omega_\pm(\mu)=\omega_0+
             e_\pm\frac{\mu-d\cdot\omega_0}{d\cdot e_\pm}.
 \tag{61}
\]
Here \(\omega_0\cdot e_\pm=e_\pm\cdot e_\pm=0\), so both complete
lines lie in the actual quadric \(Q\). If \(d\cdot e_\pm=0\),
reality gives \(d\cdot u_1=d\cdot u_2=0\), forcing
\(\omega_0=\pm d\), contrary to its choice. Both denominators
are therefore nonzero. Also \(d\cdot\omega_\pm(\mu)=\mu\), and
\[
 \|\omega_\pm(\mu)\|
 \leq1+\frac{\sqrt2}{|d\cdot e_\pm|}
                        (|\mu|+|d\cdot\omega_0|).
 \tag{62}
\]
These are exactly the two legal rulings of C142. The physical
Jacobian requirement near every real point was proved in (14);
there is no deletion of real axes where the displayed ruling
denominators are excluded by the criterion itself. The native
part 4 treats these coordinate curves and critical strata in its
conclusion. The full reflected function is restricted to the
same line as \(\widehat W\); it is not replaced by a conjugate
line. Thus C3 is satisfied in its exact scope.

**C4.** For each real \(b>1\), \(b\ne\xi_0\), we prove
\[
                   \int_{S^2}|\widehat W(b,\omega)|^2\,d\omega>0.
 \tag{63}
\]
If the integral were zero, continuity would give zero at every
real \(\omega\); all \(\eta\in[-1,1]\) occur, and the entire
angular identity theorem gives \(W_0(b,\eta)\equiv0\).
The same complete continuation then vanishes on the two entire
confocal layers \(b\) and \(\xi_0\).
Let \(a=\min(b,\xi_0)\), \(b'=\max(b,\xi_0)\).
On the whole exterior of \(N_a\), the inherited C140 field is
smooth, solves Helmholtz, has zero complete inner-wall trace,
and is exactly the coefficient-one incident plane plus a full
outgoing field. Exterior Dirichlet uniqueness identifies it as
the actual \(U_{N_a}[p]\). It also vanishes on all of
\(\partial N_{b'}\).

This is precisely the situation excluded by the original C048(A)
whole-layer result used in C140 lines 607–617: for real
\(1<a<b'\), the actual axial coefficient-one-plane field of
the inner prolate confocal spheroid cannot vanish on the entire
outer confocal spheroid. The common outside obstacle is empty.
The translation phase \(e^{ikd\cdot c}\) is restored in the
physical field and changes neither original incidence nor this
zero-trace conclusion. No finite-mode elimination or unknown
wall classification is invoked before the entire second layer
has been obtained. This proves (63) at every \(b\ne\xi_0\),
on either side of the reference. C048 retains ownership of
this whole-layer exclusion.

The remaining declared analytic input of native part 4 is also
the exact one available here: a closed connected pure analytic
curve in \(\mathbb C_\mu\times(\mathbb C_\xi\setminus[-1,1])\),
radially bounded over every bounded \(\mu\)-disk and satisfying
\[
 |\operatorname{Im}(q_*(\mu-1)\xi)|\leq L_*(1+|\mu|),
 \quad q_*>0,\quad r_*\geq4,\quad L_*\geq q_*r_*,
 \tag{64}
\]
has constant radial coordinate if it contains a point with real
\(\xi>1\). The accompanying local analytic-set statement includes
the closed pure curve part, finite local parametrized branches
and closed connected curve components. These are exactly the
reviewed C140 Lemmas 5.1–5.2 and their C139 §2.2 input, supplied
unchanged and personally read in the ranges stated in SOURCE_SCOPE.
There is no global finite sheet, removable endpoint, or physical
whole-\(Q\) chart assumption in this input.

All hypotheses of accepted \(f0504a2b98a31670\), part 4, now hold
for this fixed \(E\). That accepted conclusion gives a countable
cover of the actual exterior zero set
\[
 Z_E=\{x\in G_E:U_E(x)=0\}
\]
by \(C^1\) images of compact real intervals, and says that
\(G_E\setminus Z_E\) is polygonally path connected and contains
a complete far exterior. In particular every complete connected
component of \(G_E\setminus Z_E\) is unbounded. This is precisely
the independent condition (W) required by part 2 of that fact.
We have obtained it from C0–C4, not from the bare uniqueness of
the exact prolate reference.

## 8. A global smooth ambient realization with a fixed C1 bound

We construct the actual map needed by native part 2. Choose
fixed levels
\[
                 b_c<a_0<\xi_0<a_3<b_+
 \tag{65}
\]
and a smooth real cutoff \(\chi\in C_c^\infty((a_0,a_3))\),
\(0\leq\chi\leq1\), equal to one on a neighborhood of \(\xi_0\).
There is a fixed constant \(C_S\) such that every \(g\) in the
statement satisfies
\[
             \sup_{S^2}|g|+\sup_{S^2}|d_\omega g|
                              \leq C_S\|g\|_S .
 \tag{66}
\]
Indeed cover \(S^2\) by finitely many real orthogonal angular
charts with complex polydisks of fixed positive radii and
closures in \(Q_S\). This is possible for every \(S>0\).
Cauchy's estimates on these polydisks bound their first
derivatives by the supremum divided by their fixed radii.
The chart metric constants on smaller real patches are bounded;
taking a finite maximum gives (66). The same reasoning supplies
one bound \(C'_S\) for Euclidean coordinate derivatives in the
finite charts used below. These constants can grow as \(S\)
shrinks, but remain fixed before \(g\).

For real \(\xi>1,\omega\in S^2\) put
\[
 t_g(\xi,\omega)=\xi+\chi(\xi)g(\omega),\qquad
 \Psi_g(X(\xi,\omega))=X(t_g(\xi,\omega),\omega).
 \tag{67}
\]
Set \(\Psi_g(x)=x\) near \(\Sigma\). These definitions agree
because \(\chi=0\) for \(\xi\leq a_0\).
If \(e=\|g\|_S\) is sufficiently small, uniformly,
\[
       \partial_\xi t_g=1+\chi'(\xi)g(\omega)>1/2 .
 \tag{68}
\]
For example \(e<[2(1+\|\chi'\|_\infty)]^{-1}\) suffices.
For each fixed real \(\omega\), \(t_g\) is then an increasing
smooth diffeomorphism of \((1,\infty)\) onto itself, equal to the
identity near both ends. Its inverse depends smoothly on
\(\omega\) by (68). Thus (67), (14), and the identity near
\(\Sigma\) give a global smooth diffeomorphism of \(\mathbb R^3\).
It is the identity outside the fixed compact shell
\(\{a_0\leq\xi\leq a_3\}\), and in particular outside \(N_{a_3}\).
No coordinate singularity at the focal segment is differentiated.

For each angular ray, monotonicity and \(\chi(\xi_0)=1\) show
that \((1,\xi_0)\) maps exactly to
\((1,\xi_0+g(\omega))\). The segment is fixed. Therefore
\[
                           \Psi_g(E)=D_g.
 \tag{69}
\]
This proves the entire material image, not only boundary equality.

Here is a global \(C^1\) estimate. Restrict attention to the
fixed support shell, and enlarge its radial interval slightly
within \((1,\infty)\). Require \(e<e_0\) so all shifted radial
arguments stay in this fixed interval. Use a finite angular
atlas as in (66). In each chart let \(Y=X^{-1}\), with the
angular coordinate chart included, and let
\(F_g(\xi,u)=(\xi+\chi(\xi)g(u),u)\).
Uniform reference constants \(M_X,M_Y\geq1\) bound \(DX,D^2X\)
on the enlarged chart domains and \(DY\) on the support.
They exist by compactness and (14). The exact derivative identity is
\[
 D\Psi_g-I=
       [DX(F_g)-DX]\,DY
        +DX(F_g)(DF_g-I)\,DY .
 \tag{70}
\]
Here \(DX\,DY=I\), and
\[
 |F_g-\mathrm{id}|\leq e,\qquad
 \|DF_g-I\|\leq
            (\|\chi'\|_\infty+\|\chi\|_\infty C'_S)e .
 \tag{71}
\]
The first difference in (70) is bounded by \(M_Xe\) by
integration of \(D^2X\) along the radial segment; the displacement
is bounded by \(M_Xe\). Taking the finite maxima over charts,
and using identity outside the support, proves
\[
 \sup_{\mathbb R^3}|\Psi_g-\mathrm{id}|
       +\sup_{\mathbb R^3}\|D\Psi_g-I\|
       \leq C_{\rm map}\|g\|_S,
 \tag{72}
\]
where one may take
\[
 C_{\rm map}
 =M_X\bigl[1+M_Y(1+\|\chi'\|_\infty
                              +\|\chi\|_\infty C'_S)\bigr].
 \tag{73}
\]
All chart factors are included in the chosen finite maxima.
No uniform bound on higher derivatives of \(g\) is needed.

To avoid confusing radii with the angular width \(S\) or confocal
level \(L\), denote the origin-centered radii for the native
theorem by \(\mathsf R,\mathsf S,\mathsf L\). Choose, for example,
\[
 \mathsf R=|c|+fL+1,\qquad
 \mathsf S=\mathsf R+1,\qquad
 \mathsf L=\mathsf S+1.
 \tag{74}
\]
Then \(\mathsf R<\mathsf S<\mathsf L\), and by (20), (39) and (65),
\(\overline E,\overline{D_g}\subset B_{\mathsf R}(0)\).
The support of \(\Psi_g-\mathrm{id}\) is strictly inside that
ball, hence \(\Psi_g\) is the identity outside \(B_{\mathsf S}(0)\).
These are fixed physical balls, unrelated to a competitor's
location or to the size of its eventual accessible wall patch.

## 9. The full fiber and the final order of choices

The exact native input now used is fact \(f0504a2b98a31670\),
part 2: for a fixed legal CB reference satisfying (W), and fixed
origin-centered \(\mathsf R<\mathsf S<\mathsf L\) enclosing it,
there is \(\delta_{\rm amb}>0\) such that every smooth ambient
diffeomorphism \(\Psi=\mathrm{id}\) outside \(B_{\mathsf S}\)
with
\[
 \sup|\Psi-\mathrm{id}|+\sup\|D\Psi-I\|<\delta_{\rm amb}
 \tag{75}
\]
has a legal image \(D=\Psi(E)\), contained in \(B_{\mathsf R}\),
for which every matching legal CB \(B\) satisfies
\[
 O_D=\varnothing,\qquad
                 B\ne D\ \Longrightarrow\ \overline B\Subset D .
 \tag{76}
\]
Here \(E(D,B)\) is the unbounded component of \(G_D\cap G_B\),
and \(O_D=G_D\setminus\overline{E(D,B)}\) is the complete
known-side filled open region, including all hidden common fluid.
The accepted theorem assumes no initial competitor ball, norm,
topology, proximity, or containment condition.
Its part 0 supplies the actual material-zero \(H^1\) response and
volume continuity used by part 2. No capacity of a thin shape
difference is substituted for that \(C^1\) entry.

Section 7 certifies (W) for the exact present \(E\), and §8
constructs a map meeting all the geometric hypotheses of (75).
Choose
\[
 \epsilon=\min\{\epsilon_N,e_0,
        [2(1+\|\chi'\|_\infty)]^{-1},
        \delta_{\rm amb}/[2(1+C_{\rm map})]\},\qquad
 \delta=\delta_N .
 \tag{77}
\]
If needed, reduce \(e_0>0\) once to keep every enlarged support
interval inside \((1,\infty)\). All choices in (77) are fixed
before \(g,H_g,B\). Equations (69), (72), and (77) let us apply
(76) to \(D=D_g\).

Take any \(B\in\mathcal F_{k,d}(D_g)\). If \(B=D_g\), there
is nothing to exclude. Otherwise (76) gives precisely the
strict-inner hypothesis of §6, with no lost hidden-fluid branch.
The thresholds (77) imply (47), so §6 excludes this \(B\).
This proves (12) for every original legal competitor.

For clarity, the quantifier order is: fix \(k,d,c,f,\xi_0\);
choose \(R_c,b_c\) by the independent exact capacity bound;
fix \(\xi_*,L,S,\tau_+\) from the forward interface; choose
the smaller real shell, bounded complex products, finite reference
cover, quotient tolerances, and cutoff; certify the fixed
reference (W), choose the three ambient radii and its native
threshold; then choose (77). Only afterward choose \(g\),
its independent actual \(H_g\), and finally arbitrary matching \(B\).
The order in which the written proof demonstrates these fixed
properties does not make any choice depend on a later object.

A supplied tube can be arbitrarily thin: (24) shrinks \(s,t\)
to fit it, and (47) then sets correspondingly smaller positive
errors. The inner depth is the already fixed \(\xi_*>1\);
no inequality requires the supplied width to reach from the
known wall to the core. The input is already a tube around the
whole shell. The smaller \(K_{\rm w}\) and its products use
that same tube by (27). If a forward theorem gives
\(d_H\leq C\|g\|_S\), reducing the shape threshold below
\(\delta/(1+C)\) pays both errors, with no change to the domains.
This is only an interface implication; no such forward estimate
has been assumed proved in this packet.

The resulting theorem covers every fixed axial prolate parameter
choice \(k>0,f>0,\xi_0>1,c,d\), at its own thresholds. It makes
no uniform-parameter, nonaxial-reference, positive-capacity-disk,
arbitrary-known-topology, or general CB/SC claim. The C093–C095
full-source benchmark remains untouched: the known continuation
here is the entire actual original-plane field of the complete
known obstacle, and C043 is applied to the entire compact
competitor. An effective central illumination or a truncated
material piece satisfies neither substitution.

<!-- END VERBATIM CONSUMER_PROOF -->

## Part III. Unconditional integration and conclusion

# Integration of the two complete internal proofs

This text is Part III of P.md. All references to forward/consumer sections
mean the complete verbatim internal proofs in Parts I and II of that same
document. GM4073a37711d6f732 and GM0fb75f26c94b6b34 identify their authorship
and frozen evidence only; neither is a mathematical predecessor.
No acceptance is inferred from their self-audits or from advisory reading.

## III.1. Fixed geometry, source order and the one physical material

Fix the data in S.md. In Part I set a_f=a=f, and use the same original
k,d,c,xi_0 as in Part II. A real orthogonal coordinate change used to
write d=e_3 in Part I does not change the physical direction or remove
the factor exp(ik d·c). Both parts keep p(x)=exp(ik d·x).

Choose R_c=2f>f. Let epsilon_043(k,R_c)>0 be any threshold supplied by
exact C043 phase031(B). Part II §1 proves, in the energy convention
cap_N(C)=inf integral |grad phi|^2 over compact smooth real phi>=1 near C,

    cap_N(K_b)=8 pi f/log((b+1)/(b-1)),
    K_b=closure({x:xi(x)<b}).

The right side tends to zero as b decreases to 1 with f fixed.
Choose, once, 1<b_c<min(xi_0,R_c/f) so that this capacity is strictly
less than epsilon_043(k,R_c). Then choose

    xi_*=(1+b_c)/2,    L=xi_0+1,
    K=X([xi_*,L] x S^2).

Thus 1<xi_*<b_c<xi_0<L, the entire core K_bc is contained in
B_Rc(c) and compactly inside E, and K is the WHOLE fixed confocal
shell. These choices depend only on the fixed data, before g and B.

To identify the physical domain precisely, use the inverse in S.md,
proved in Part II §1. Off Sigma, X is a diffeomorphism of the whole
real product (1,infinity) x S^2. If
||g||_S<(xi_0-b_c)/2, the material specified in S.md contains the
open confocal core N_bc, is open at every point of Sigma, and has
the exact graph as its complete boundary. Every material point
outside the core can be joined to it by decreasing xi at fixed omega;
the material is path connected. Every point exterior to its closure
can be joined by increasing xi to a common complete outer leaf;
the exterior is connected and unbounded. The wall is a smooth
embedded one-sided image of S^2. Its complementary sets are exactly
this material and its connected exterior, because every off-segment
point has precisely one xi,omega pair, and Sigma lies inside the
material. Consequently the bounded interior in Part I is exactly
the Sigma-union-subgraph definition in Part II and S.md.

This equality is also realized by the two global maps used internally.
For either cutoff used in Parts I or II, t_g(s,omega)=s+chi(s)g(omega)
is strictly increasing, equals s near 1 and near infinity, and sends
xi_0 to xi_0+g(omega). Each ray interval (1,xi_0) therefore maps
onto (1,xi_0+g(omega)); both maps fix a whole neighborhood of Sigma.
Their entire image of E is the same D_g. Equality of the two maps
away from the wall is unnecessary: both construct or estimate the
unique physical sound-soft field of that very same material.

## III.2. Independent forward supply on the whole shell

Apply the complete Part I argument to the fixed K just selected.
It gives a finite S_F>0, positive tau_F and epsilon_F, and a finite
nonnegative C_F, all chosen before g or any matching assertion.
Enlarge C_F to at least 1 if necessary and set S=S_F.

For every allowed real-on-S^2 g with ||g||_S<epsilon_F, its actual
same-p field has a single-valued holomorphic Helmholtz continuation
H_g^F on all T_tauF(K), and

    sup_(T_tauF(K)) |H_g^F-H_0^F| <= C_F ||g||_S,
    H_g^F(x)=U_(D_g)(x) for every real x in G_(D_g) intersect T_tauF(K).

These assertions are the conclusion of the internal construction,
not a new premise. In particular Part I §§3–6 first solve the full
physical weak problem with the unchanged load
a_f P(b)(partial_xi-D_b)p_b. The outgoing reconstruction uses the
difference of the two total traces, w_g(b)-w_0(b).
Part I §§7–8 then continue that full difference to the fixed whole
shell and identify it on all real exterior points. This order
precludes inferring an unknown trace norm from a proposed continuation.

For clarity the five earlier counterpressure issues are paid inside
Part I, not by the CP1–CP5 card. Section 3's trace lifts and weak
conormal bound prove |mu_nm|<=C_b(n+1). Sections 6 and 8 retain
the original load and the outgoing DIFFERENCE. Section 1 gives a
distance-only factorial-square envelope for every normalized row,
column and inverse basis change, including |m|=n and both low tails.
Sections 4–5 use the same-sign weighted forcing space Y_t and the
negative-weight adjoint identity on finite arrays before completion.
Section 2 and (5.4) explicitly convert geometric width with sinh
and asinh, paying coefficients once while preserving the same solution
weight through the Neumann series. The full radial m^2/P term, all
2n+1 azimuthal multiplicities, and the real axes remain included.

## III.3. A common tube and identity of the actual reference fields

Part II §2 constructs a fixed tau_geom>0 on which its reference
H_0^C is holomorphic on a neighborhood of closure(T_(2tau_geom)(K)).
This uses only the same reference geometry and K, not the perturbation.
Choose

    tau_plus=(1/2) min(tau_F,tau_geom)>0.

The two reference functions H_0^F and H_0^C are single-valued
holomorphic on the connected common domain T_tauplus(K).
Its connectedness follows since K is connected and the domain is
the union of the open Euclidean complex balls of radius tau_plus
centered on K. Overlapping balls along any path in K connect the union.

They are the SAME function there for the following concrete reason.
The nonempty real open shell
{X(xi,omega):xi_0<xi<L, omega in S^2} is contained in K and in the
actual exterior of E. On that shell both reference functions equal
the actual U_E for the same coefficient-one p, by Part I §8 and
original C140 Lemma 4.1 as used in Part II §2. In a complex
polydisk about a real point in this shell their difference is
holomorphic and zero on a real three-dimensional open box.
The one-variable identity theorem in each of its three variables
makes it zero on the polydisk. The holomorphic identity theorem
on connected T_tauplus(K) makes it zero throughout that tube.

This argument does not identify them by notation or by a choice of
a separated basis. It also checks the branches: on the tube both
use the square roots of (z-c∓fd)·(z-c∓fd) with positive real part,
and the branch of sqrt(xi^2-1) positive on the real shell.
They agree there and are single-valued on the chosen common domain.
No loop around an individual focus or slit endpoint is introduced.
The C140 translation phase exp(ik d·c) is retained in both.

Write their common restriction as H_0, and define
H_g=H_g^F restricted to T_tauplus(K). Restriction preserves
holomorphy, the homogeneous complex Helmholtz equation, the
pointwise physical identity at EVERY real exterior point of the
smaller tube, and the error bound C_F||g||_S. The reference
reflections also agree, since this tube is invariant under
coordinate conjugation.

## III.4. Consumer domains, fixed ambient balls, and the final epsilon

Apply the construction of Part II to precisely this fixed
S=S_F and 0<tau_plus<=tau_geom. It accepts every such finite
S and positive width. It chooses b_-,b_+, the radial stadiums
and bounded quadric products, the finite reference common-zero
cover, and constants epsilon_C>0, delta_C>0 as in its (77).
These choices are functions of only the fixed data, S and
tau_plus. They are made before g,H_g or B. In particular (24)
shrinks the product widths to fit inside the already supplied
tube around K; it does not ask tau_plus to reach the core from
a neighborhood of the known wall.

The reference (W) used by that construction is certified for
this exact E in Part II §7. It verifies every C142 C0–C4 premise
with the original C140 full field, both correlated phases on
the whole quadric, both legal rulings, and the separate C048(A)
whole-layer exclusion, before applying accepted fact
f0504a2b98a31670 part 4. This yields the precise exterior
nonzero-component condition (W) for E. It is not a claim of
(W) for arbitrary reference geometries or for every D_g.

For completeness, the ambient-map entry is the map Psi_g of
Part II §8, whose support is a fixed shell a_0<=xi<=a_3,
where b_c<a_0<xi_0<a_3<b_+<L. It is identity on a full
neighborhood of Sigma and outside this compact shell and has

    Psi_g(E)=D_g,
    sup_R3|Psi_g-id|+sup_R3||D Psi_g-I|| <= C_map ||g||_S.

Here C_map is fixed from finite real charts, derivatives of X
on an enlarged support shell, and the Cauchy bound supplied by
the already fixed S. It contains no norm of an unknown field.
Use the distinct origin-centered radii

    mathsf R=|c|+fL+1,
    mathsf S=mathsf R+1,
    mathsf L=mathsf S+1.

Equation (20) of Part II bounds every material point by
|x-c|<=f xi, so closure(E), closure(D_g), and the map support
are inside B_mathsfR(0). The map is identity outside
B_mathsfS(0). Its epsilon_C includes the positive margin for
the native part 2 threshold delta_amb; this is an ordinary
global C^1 map condition, not a capacity-of-thin-difference
assumption. These are exactly the original centered-ball
and full-material hypotheses of f0504a2b98a31670 part 2.

Choose now, once,

    epsilon=(1/2) min{
        1, epsilon_F, epsilon_C, delta_C/(1+C_F),
        (xi_0-b_c)/2, (xi_0-xi_*)/2, (L-xi_0)/2 } >0.

All entries are finite positive constants previously chosen
from the fixed data. Any additional source-domain, coefficient
or legality margin in Part I is already in epsilon_F, and
every such margin in Part II is already in epsilon_C.
Thus this final choice preserves all strict hypotheses.

Given any g in S.md with ||g||_S<epsilon, the forward construction
applies and the consumer's shape condition is satisfied.
Moreover

    sup_(T_tauplus(K))|H_g-H_0|
          <= C_F||g||_S
          < C_F delta_C/[2(1+C_F)]
          < delta_C.

This supplies every line of Part II (11) with its strict
inequality and correct physical field. Neither a new choice
of tube nor an unknown continuation norm is needed.

## III.5. The complete competitor argument and conclusion

Only at this stage fix an arbitrary B in FIB_(k,d)(D_g).
All constants and the actual H_g are already fixed independently
of B. The native reduction in Part II §§7–9, namely fact
f0504a2b98a31670 parts 4 and 2 with the certified E and actual
Psi_g, gives O_Dg empty and, if B differs from D_g,

    closure(B) compactly contained in D_g.

The filled region O_Dg here is the entire
G_Dg minus closure(E(D_g,B)), where E(D_g,B) is the unbounded
component of G_Dg intersect G_B. Its definition includes every
hidden common-fluid component. The reduction imposes no
initial size, chart, genus, topology or response bound on B.

Now the complete Part II §6 applies. Put
b_B=max_(closure B)xi, using the whole compact obstacle.
If b_B>b_c, its actual farthest confocal wall point and the
increasing-xi ray supply a connected physical fluid patch on
which U_B=H_g. Zero Cauchy data cannot hold on its whole wall
patch; a nonzero actual conormal point supplies a complex
hypersurface where H_g and its full reflection vanish.
The moving known-wall factor is a unit there because
closure(B) is strictly inside D_g. This contradicts the
fixed dimension-at-most-one bound for the two quotients
proved in Part II §§3–5, including both axis fibers and
all critical/multiple zeros. The wall box and nonzero
point may depend on B, but none sets a threshold.

If b_B<=b_c, the WHOLE closure(B) is inside K_bc, and hence
its capacity is less than epsilon_043(k,R_c), with closure(B)
inside B_Rc(c). Exact C043 phase031(B) applies with B as its
small-capacity reference and D_g as its arbitrary competitor.
The same k,d,unit p and all complex far-field data are retained.
It forces B=D_g, again contradicting the assumed strict
containment. No focal-segment containment of B was assumed.

Both cases exclude every distinct B, proving the unconditional
singleton fiber in S.md. All unknown material and original
source quantifiers have survived the argument.

This is one author proof, with the two substantial new modules
proved internally and the displayed native/historical inputs
at their exact scopes. Its new validation obligation is the
whole integrated theorem. No unverified module is offered as
an accepted predecessor, and no independent verdict is claimed.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# Author result

execution_backend: PHAROS. AUTHOR_UNVERIFIED complete unconditional candidate.
Route worth continuing: **yes**.

The integrated argument supplies one finite strong analytic neighborhood of
each fixed axial prolate reference whose every member has singleton full
FF4 fiber among all original legal CB competitors. The actual whole-shell
continuation is derived internally from the complete weighted forward
proof. It is no longer an assumption of the final theorem.

The complete 740-line forward proof by stage11a and 1101-line consumer proof
by stage11r2b are reproduced byte for byte, with their complete statements
and attribution. The new integration pays the fixed-core-first order,
same physical material, same coefficient-one plane, common-tube reference
identity, restriction of the actual continuation, all strict thresholds,
and the global ambient-map/centered-ball input to native f0504a2b98a31670.

No carrying mathematical gap was identified in the author's whole read.
This assessment is not independent verification. Neither internal module
nor this integration has a native fact_id, and no fact_submit was called.
The precise next validation step is a whole independent reading of this
exact combined statement and proof, including the historical input scopes.
Main may allocate a later single whole gate.

The completed sub55 whole-forward independent card was read during this
round and reports no carrying gap in that module. It remains advice only;
it does not certify the consumer or this new integration.

The result's scope is the stated strong analytic confocal neighborhood of
each fixed reference. It does not establish general CB/SC uniqueness, all
C^1-small analytic walls, arbitrary known-body topology, nonaxial reference
illumination, or frequency-uniform neighborhoods. Unknown competitors retain
all original material, wall and hidden-fluid quantifiers.

C140 already owns exact axial-prolate all-parameter uniqueness; C142 owns
its exact conditional reference criterion. C029's particular C3 near-ball
class, C139's exact-sphere result, and native c9b870abbc056ca4's strong
analytic near-sphere theorem retain their existing credit. No worldwide
novelty claim is made. The integrated author increment is the perturbed
axial-prolate strong analytic full-fiber class.

The round ends naturally after the full native GM proof_attempt publication,
its exact readback, document identity checks, and the mandatory timestamped
worker report. There is no automatic new task, verifier gate, or actor launch.

<!-- END RESULT.md -->

<!-- BEGIN SOURCE_SCOPE.md -->
# Source scope, actual reading, and access provision

execution_backend: PHAROS. New theorem: AUTHOR_UNVERIFIED.
No fact_submit, native acceptance, or mathematical computation was made.

## 1. Current assignment and mathematical status

TASK.md was read first and read again before publication; its snapshot
is sources/TASK_AT_ROUND.md. The current PROBLEM top and complete current
expert_guidance/GUIDANCE.md were read, including the 3C+3U override.
The old uniqueness-only construction prohibition is not treated as
current policy. This worker stays on the assigned U integration.

Own round23 notes and events were recalled. Indexed gm_search and
fact_search preceded proof work; targeted GM retrieval recovered the
two full module entries and the CP1–CP5 advice. No global-memory or
fact-graph directory was scanned. The specified public sibling result
packet was read under TASK's explicit source assignment; no sibling
private memory was accessed.

Skills applied: query-memory, direct-proving, search-math-results.
The assigned two-module plan was checked directly, including the
noncircular order of all choices. No new literature mechanism was
needed; exact saved primary sources were read and the relevant
arXiv version page was checked.

## 2. The two complete internal author modules

Forward: stage11a round23, native GM4073a37711d6f732, unverified,
58,790 evidence characters. Source packet:
workers/stage11a/results/launch-20261021/N_PROLATE_WEIGHTED_ANALYTIC_EXTENSION/.

Consumer: stage11r2b round24, native GM0fb75f26c94b6b34, unverified,
75,902 evidence characters. Source packet:
workers/stage11r2b/results/launch-20261021/N_PROLATE_COMPACT_CORE_CONSUMER/.

Both entire packets are preserved under sources/forward and
sources/consumer. Personal reading this round covered both complete
statements, the whole 740-line forward P and whole 1101-line consumer
P, both RESULT/SOURCE_SCOPE/SELF_AUDIT documents, and the specified
carrying originals below. Truncated combined displays were recovered
by targeted separate ranges; no truncated output is claimed as a full read.
Native GM entries were fetched in full and compared to their supplied
evidence files; full-file equality checks do not replace proof reading.

| Frozen internal object | SHA256 |
| --- | --- |
| Forward S | 96cae66a9d251fdf8a19d4a8617c01df144f76fff429a3e7a6bfba5d31b31932 |
| Forward P | ffe0e1d08b8be179712ae49f8cdd62c3e89a95e4badf07d5cd5b43f5d1716396 |
| Consumer S | 19855f4e29276eb417f27477a16a1747ffb04cf7998a1cf49b8e7d15ae3c3887 |
| Consumer P | 4df21d56b80139f7c369d741eb3c872e831f04fe28c2290ab8e2342edab64d3f |

They are internal new proofs, not accepted predecessors. P.md contains
all four objects between exact BEGIN/END markers. BLOCK_BINDINGS.json
checks their byte identity and hashes. Their earlier status and scope
wording remains unchanged and is localized by the new preface.
No mathematical repair of either module was required by this integration.

The complete CP1–CP5 counterpressure card was read and supplied as
sources/CP1_CP5.md. The actual proof, rather than the card, pays each
obligation; see Part III.2 and SELF_AUDIT.

During the final targeted recall, native GMe3dc9f88250f4735 reported the
completed sub55 whole-forward independent reading. Its entire card was
then personally read and saved as sources/FORWARD_INDEPENDENT_REVIEW.md.
It found no carrying gap in the complete forward module and required
no mathematical repair. It is ADVICE_ONLY, does not review the consumer
or this integration, and supplies no accepted mathematical premise.
The optional wording clarification about a real-parameter joint basis
is made in the new preface without editing the frozen module.

## 3. Direct native input, freshly read at its complete statement scope

fact_get(f0504a2b98a31670, with_proof=false) supplied the current entire
statement. It was personally read in full, including all C0–C4,
the declared analytic input, pure forward part 0, response part 1,
ambient realization part 2, and reference part 4. The fresh result
is saved as sources/native_statement_readback.json. The consumer's
complete earlier native readback and fact Markdown are also retained:

    sources/consumer/sources/native/f0504_READBACK.json
    sources/consumer/sources/native/f0504a2b98a31670.md

The latter's supplied hash is
0dfcd8c58f4904440cad09e30d38d41000f429a4bda74733370e5212b0344ce4.
Its body retains historical pre-gate author wording; native retrieval
by fact_id establishes the accepted status. No current full reading
of its 94,919-character proof is claimed or required to cite its
exact accepted statement. The present theorem invokes only parts
4 and 2, after independently supplying their exact premises.
Native c9b870abbc056ca4 is context and attribution, not a predecessor.

## 4. Originally reviewed C137, exact forward foundation

Read-only original repository is the shared project file
materials/rethlas-history-20261021/repository.git.
Commit 99e34bc1c748dda09f0130ed9220dc87be4813da; prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_137/activations/20261015T031630Z/publication/
    archives/final_001/files/math/

The unchanged full S/P, actual response and REQUEST/NATIVE_RETURN/
FINAL_PACKET bindings are in sources/forward/sources/C137/.
Personal reading here: complete S, P70–155 and P306–341, complete
actual response and those three bindings. No full 647-line P or
complete old request reading is claimed.

Exact use: the full outgoing spherical DtN, its H^(1/2) to H^(-1/2)
bound and positive imaginary quadratic form; the fixed smooth
connected-exterior real inverse at every k>0; actual outgoing
existence, uniqueness, regularity and Rellich; the original total-field
transparent load and physical gluing. The new confocal inverse,
full-m exponential-weight estimates and continuation are internal.
No C137 shell annihilator, double-body budget or triple-resonant
family is assumed.

Original run 20261015T040241Z_62bfffa4d9dc returned correct, with empty
critical_errors/gaps. That verdict covers the original packet only.
S/P/actual response hashes respectively are
62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4,
143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38,
f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121.

## 5. Originally reviewed C140 and its exact carrying dependencies

Candidate commit c7189317c2cfe897a3077d80c41489dd2d02114f.
Review archive commit fd8d23eb97c6070b1a60b23fe233238d9f388389.
Common prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_140/activations/20261015T110126Z/publication/archives/

The original candidate is candidate_001/files/math/; actual review
is final_001/files/math/review_001/. All sixteen original manifest
objects are preserved in each module's sources/C140 directory.
Personal reading here: whole original S, P1–718 continuously, whole
DEPENDENCIES and DOMAIN_AND_ENDS, whole actual response, original
dependency-provision record and REQUEST/NATIVE_RETURN/FINAL_PACKET
bindings. This includes all carrying spectral/propagation estimates,
Lemma 4.1 actual full response, Lemma 4.2 both global phases, Lemmas
5.1–5.3 compact-cut/carrier proof, and the physical Cauchy mechanism.
The remaining historical final/input text P719–862 was supplied
unchanged; no new personal reading of it is claimed.

Exact use: the same-unit-p, all-mode, single-valued holomorphic
reference W_0 on (C\[-1,1]) x C, with normally convergent derivatives,
homogeneous real Helmholtz continuation off Sigma, actual exterior
identity, and the correlated global angular bounds. The carrying
proof of Lemma 5.3 first makes the whole analytic carrier's radial
coordinate constant; this is the precise conclusion used to remove
the known reference divisor. Its final exact-reference uniqueness
theorem is historical baseline, not newly proved here.

Original run 20261015T114133Z_bedc304362fe returned correct, with empty
critical_errors/gaps. S/P/actual response hashes respectively:
bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7,
9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0,
99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06.
Its original request statement is compared to the full S, and the
request proof prefix to the full P; appended material is not silently
discarded in this identity check.

For complete source access, nine selected original dependencies were
retrieved anew by their exact commit:path entries in C140's original
DEPENDENCY_PROVISION.json. They are in sources/C140_dependencies,
with original byte counts and SHA256 checked in SOURCE_PROVISION_CHECKS.
These are C048 S/P/req1/resp1/resp1_body/ACCEPT and C139
P/DEPENDENCIES/actual response. The script uses Git object reads only;
it does not alter the repository or invoke a historical computation.

C048 used specialization: at fixed k,f,d and coefficient-one axial
plane, for every 1<a<b the actual field of the entire smaller confocal
spheroid cannot vanish on the entire larger layer. The common outside
obstacle is empty. Personal reading: complete S and actual resp1_body,
P1–132 (whole Appendix F and §§1–4, the entire carrying proof of A).
Sections on the excited cavity and apertured designs were not replayed.
P/S hashes are 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd
and c30c32f81f82dc850809c96a80db51555ad438abad0a74b610b1a39f154a3519.
The actual bound response is correct without critical errors/gaps.

C139 used ranges: local finite parametrized analytic branches,
closed pure curve components, subharmonic comparison/Liouville,
and the actual zero-Cauchy patch argument. Personal reading here:
P60–249, including §§2.2–2.5 and physical §§3–6, and the complete
actual response. Its P hash is
638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
The extra sphere formula paragraphs inside the read range are not
new premises or new results. The exact supplied commits and paths
remain in the original C140 dependency record.

## 6. C043 phase031(B), full proof and exact arbitrary-competitor scope

Commit 5afeef3da02a27edf671e3b35f90083fd504ec03; prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_043/phase031/

Original S/P/BIND/req1/resp1 are under native_phase_031/.
Actual review originals are under
verification/req1/results/20260917T140050Z_e71f20396b47/.
They are all retained in sources/consumer/sources/C043/.
Personal reading: complete S and P1–180, complete machine
verification.json and BIND, and the supplied textual review's
ordered proof discussion. The actual machine response is correct
with no critical errors/gaps, at exactly parts A–C.

Only clause B is used: every sufficiently small absolute-capacity
smooth reference in a fixed B_R(c), with connected own exterior,
is unique against every admissible competitor at the same unit
plane and full complex far field; the threshold depends only on
k,R, uniformly in c,d. The full original proof supplies actual
outgoing foundations, capacity recovery, uniform inverses,
unnormalized plane gap and confinement of arbitrary competitors.
Here that reference is the entire B only AFTER its derived
containment in K_bc. No threshold contains an unknown response.

S/P/request hashes are respectively
e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893,
cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5,
d106247a027413a81ed9f209f9f43ee8ead71b87bf7e31de0b89c36b64339491.
The whole request fields are compared byte-exactly to S/P.

## 7. C142 criterion, actual original review and native bridge

The whole 151-line TRANSFERABLE_CRITERION.md was personally read
in this round, not just its C0–C4 list. The exact source is commit
f4788f132341cad3e94de5e98ab789add29b72bb, path

    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_142/activations/20261015T170717Z/publication/
    archives/extension_candidate_001/files/math/extension/
    TRANSFERABLE_CRITERION.md

Its hash is
80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.
The consumer copy and the copy under sources/C142_review are identical.

The actual original review and return/final bindings, copied from
this worker's exact round20 source provision, were personally read
in full. They identify run 20261015T183053Z_461eca6eceb8, correct,
empty errors/gaps, covering T_quartic_product and the conditional
T_reference_criterion. The native part 4 used here is distinct:
f0504 supplies the weak nonzero-component conclusion only after the
new consumer has certified every exact C0–C4 premise for E.
No quartic result, universal W, or new global physical product
coordinate chart is assumed. The C142 original main ellipsoid proof
and full extension request were not newly read in this round.

## 8. Exact primary complex-analysis sources

Jean-Pierre Demailly, Complex Analytic and Differential Geometry,
version 2012-06-21, Chapter II. Exact saved PDF and text are in
sources/primary. Personally read II-5.7–5.9 with their proofs
(printed p.104, text5555–5618), and II-8.1–8.2 with their proofs
(pp.116–117, text6222–6292). A complex space here is locally an
analytic subset with its holomorphic-function structure; finite
means proper with finite fibers. A compact analytic subset of
an open ball has finite fibers because its coordinate functions
separate points. The new consumer constructs its own side-boundary
margin for varying pairs; it does not apply fixed-map semicontinuity
as an unspecified Banach-parameter theorem.
[Author source](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf).

Maciej P. Denkowski, A c-holomorphic effective Nullstellensatz with
parameter, arXiv:1406.5310v1, Lemma2.1, p.5. The complete lemma and
proof were personally read at saved text228–279, including its
locally compact first-countable parameter and convex variable
domain assumptions. The current consumer uses its own explicit
radial integral, not an unjustified infinite-dimensional parameter
version. The inherited exact theorem-search record is provided
under sources/consumer/sources/HADAMARD_PRIOR_SEARCH_RECORD.json.
The official [arXiv record](https://arxiv.org/abs/1406.5310) was
checked this round and lists only v1, with journal reference
Univ. Iagel. Acta Math.54 (2017). No later-version content or full
book/paper reading is claimed.

Both exact primary PDF/text pairs are copied unchanged and hashed.
No new formula from DH2305.19853v2 or DLMF is an integration
premise: their forward source copies and scope-only records are
preserved. The internal forward proof derives the used metric,
normalization, coefficient and all-mode estimates.

## 9. Scope of the evidence and completion

Document hashes, exact source reads, whole-module copying, original
request bindings and full GM readback are identity/provenance
evidence. They are not verifier acceptance of this new theorem.
The new proof has no unresolved carrying gap identified by its
author; the entire integrated result still awaits independent
whole scrutiny and any later gate allocated by main.

All work is within the assigned local packet, own local memory,
specified shared sources, indexed retrieval, and the mandatory
worker report. No fact graph or root-control file was edited.
No other worker/helper, Goal operation, model/account change,
mathematical computation or outward communication was initiated.

<!-- END SOURCE_SCOPE.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Whole author self-audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
This is an author's audit, not a correctness verdict.

The completed sub55 independent reading of the forward module found no
carrying gap. Its entire card is supplied as advice; its scope excludes
the consumer and this new integration. The frozen module wording remains
unchanged, with the real-parameter/complex-basis distinction clarified
only in the new preface.

| Obligation | Payment in the whole proof |
| --- | --- |
| Unconditional final statement | S.md quantifies only fixed k,d,c,f,xi_0, then S,epsilon, then g and arbitrary B. H_g is internally constructed in Part I and supplied in III.2–4. |
| Whole-module status | Both complete S/P blocks are byte-exact internal proofs. The two unverified GM IDs are provenance only. f0504a2b98a31670 is the direct native predecessor. |
| Core chosen first | III.1 chooses R_c, the C043 threshold, b_c from the exact capacity formula, then xi_*,L and the entire K. No forward input depends on g/B. |
| Fixed nonzero focal length | Part II §1 proves cap_N(K_b)=8pi f/log((b+1)/(b-1)); f does not tend to zero. |
| Same material | III.1 proves the graph has exactly the consumer's Sigma-union-subgraph as bounded interior and both ambient maps send the complete E onto it. |
| Same original plane | Part I §§6,8 and III.1–3 retain exp(ik d·c), the unchanged transparent load, and the outgoing difference of total fields. |
| Complete outgoing inverse | Part I §§3–4 transfer the full real inverse to the confocal weak realization, with the full flux factor and fresh finite constants. |
| CP1 | Weak trace lifts and full conormal continuity yield the genuine order-one |mu_nm| bound, before radial propagation. |
| CP2 | H_g-H_0 is reconstructed from w_g(b)-w_0(b). The total field alone is never treated as outgoing. |
| CP3 | Distance-only factorial-square envelope bounds every normalized row, column and adjoint basis transform, uniformly for all m, with the finite head and both infinite tails retained. |
| CP4 | The same-sign forcing space Y_t is distinct from the usual anti-dual of V_t; finite-array conjugation uses the negative-weight adjoint before completion. |
| CP5 | sinh/asinh width conversion, full degree triangles and explicit summable multiplier bounds pay one fixed same-weight perturbation estimate. |
| Full modes and axes | All |m|<=n and 2n+1 modes appear; the radial m^2/P term and global sphere-chart continuations are retained. |
| H_0 identity | III.3 uses actual exterior agreement on a real open shell, successive holomorphic identity, and connectedness of the common tube, with the same positive focal branches. |
| Tube restriction | tau_plus is one half the minimum of forward and reference widths. Restriction keeps the PDE, sup bound and identity on ALL real exterior points. |
| No circular domain demand | The consumer accepts every fixed finite S and sufficiently small positive tau_plus; its bounded products are selected afterward inside the same tube around the whole K. |
| Moving quotient | Part II §5 divides by the actual known-wall factor using the radial integral, controls the difference by fixed Cauchy margins and reference derivatives, and never divides by an unknown conormal. |
| Complex dimensions | Part II §§3–4 keep both complex lines at each axis fiber, critical/multiple zeros, proper local projections, and full side-boundary margins. |
| Exact reference W | Part II §7 checks C142 C0–C4 for the C140 field before using native part 4. No universal W or inference from bare exact-reference uniqueness appears. |
| Global C1 bridge | Part II §8 and III.4 give an actual smooth global diffeomorphism, identity near Sigma and outside a fixed compact shell, whole material image, and a fixed global C1 bound. |
| Centered balls | mathsf R=|c|+fL+1, mathsf S=mathsf R+1, mathsf L=mathsf S+1 are original origin-centered balls for native part 2, distinct from the analytic width and confocal levels. |
| Strict inequalities | III.4 takes one half of a finite minimum including both shape thresholds, delta_C/(1+C_F), and positive legality/shell margins. |
| Full arbitrary B | Native part 2 first retains the complete filled region, including hidden fluid, and gives strict containment for every distinct legal fiber member without added B assumptions. |
| Actual wall access | Part II §6 uses max over the whole closure(B), its full outer shell, and a connected true wall half-box. A B-dependent box does not choose a constant. |
| Whole-B core exit | Only after derived closure(B) subset K_bc does C043 apply with B as its small-capacity reference and D_g as arbitrary competitor. |
| Attribution and scope | No replay of C140 as new theorem, no world novelty, no all-CB claim, no all-C1-analytic wall class, no arbitrary known topology or parameter uniformity. |

The two original module proofs require no mathematical repair in this
integration. Their scoped negative statements and unverified headers are
preserved verbatim and explicitly localized in the new preface.
The additional C048/C139 source provision supplements access; it does not
change either module or broaden an inherited source claim.

The main stress tests were these. A tube centered only near the wall would
not suffice, but the forward center set is the entire fixed K. An
intersection of arbitrary continuation domains might be disconnected, but
both fields here restrict to the explicitly connected T_tauplus(K).
Boundary equality alone would not identify a general material, but the
global ray coordinates give both complementary components and the exact
ambient image. A conditional continuation norm would not close the final
theorem, but Part I supplies a linear fixed-data modulus before B exists.
Using exact-reference uniqueness as W would skip a premise, so Part II's
full C0–C4 certificate and native part 4 remain in the proof.

The document comparisons, original source hashes and GM readbacks are
identity checks, not mathematical tests or verifier acceptance.
No numerical/symbolic mathematical computation, subagent, fact_submit,
Goal operation, root-control edit, model/account change or outward
publication was performed.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN CHANGE_REUSE_MAP.md -->
# Exact change and reuse map

execution_backend: PHAROS. New integrated theorem: AUTHOR_UNVERIFIED.

| Component | Origin and status | Treatment here |
| --- | --- | --- |
| Forward statement | stage11a23, GM4073a37711d6f732, unverified | Entire S.md preserved byte-exact in P Part I and sources/forward. |
| Forward proof | Same author/GM; 740 lines | Entire P.md preserved byte-exact. No mathematical edits. |
| Consumer statement | stage11r2b24, GM0fb75f26c94b6b34, unverified | Entire STATEMENT.md preserved byte-exact in P Part II and sources/consumer. |
| Consumer proof | Same author/GM; 1101 lines | Entire PROOF.md preserved byte-exact. No mathematical edits. |
| Final statement | stage11a24 | New unconditional singleton full-fiber theorem for the precise strong analytic perturbed-prolate class. |
| Core-first parameter order | New III.1 | R_c, C043 threshold, b_c, xi_*,L,K precede all forward choices and g/B. |
| Physical domain identity | New III.1 | Proves bounded interior equals Sigma union confocal subgraph, and both global maps have this whole image. |
| Forward instantiation | New III.2 | Uses the entire fixed K, sets S=S_F and retains full actual-p supply. |
| Reference identity | New III.3 | Agreement with actual U_E on a real exterior open set plus connected holomorphic identity and branch check. |
| Common tube | New III.3 | tau_plus=(1/2)min(tau_F,tau_geom); all physical identities and the error bound survive restriction. |
| All fixed tolerances | New III.4 | Consumer selected after S,tau_plus, then one positive epsilon pays every strict error/legality requirement. |
| Global reduction | Internal II §§7–9; III.4–5 checks integration | Exact C142 certificate, native f0504 parts 4/2, global C1 map and origin-centered balls retained. |
| Full competitor exit | Internal II §6; final III.5 | Whole actual accessible wall or whole-B capacity exit, retaining hidden-fluid scope and same original p. |
| Historical inputs | Original reviewed C043/C137/C140/C142 and C140's C048/C139 dependencies | Exact originals, source bindings and original responses supplied; no original mathematical text edited. |
| Primary complex analysis | Demailly II-5.9/8.1 and Denkowski L2.1 | Exact saved primary text read at carrying ranges and provided. Integral division and perturbative side-boundary proof remain internal. |
| New source-access supplement | C048 S/P/req1/resp1/body/accept and C139 proof/dependencies/actual review | Retrieved from exact Git objects named by the original C140 dependency provision, with original hash and byte checks. No broad historical replay. |
| Advice | CP1–CP5; original module source notes | Advice only. Used to stress-test the actual internal proof; never an accepted premise. |

Part I local a_f=a is Part II/final f. The original fixed k,d,c,xi_0
are the same throughout. No coefficient renormalization or new illumination
is introduced by rigid-coordinate notation.

The frozen module texts contain their original standalone status and scope
sentences. Those sentences remain unchanged and are explained in the new
preface. Their statement/proof references point to their own corresponding
frozen files; the final claim is S.md and the final integration is Part III.

Historical C029's specified C3 near-ball class, C139 sphere, C140 exact
prolate and C142 criterion results keep their credit; native c9's sphere
neighborhood is context only. This packet does not use that sphere fact
as a replacement for any prolate estimate.

<!-- END CHANGE_REUSE_MAP.md -->

## Exact document hashes

- 4d6a4a01a5eb4bb7dbda4c45e6a43525d04362d37ecaf81baba60362cf5dee86  S.md
- ecca4ffac475ea85d3289a9a9eae0977c30a4731456351f95eb24b7375991f4a  P.md
- 463462100ebb628a7e7a476f1a7197727dcae1bf3b2190792e85a990976ecc07  RESULT.md
- cf82e7ae89c45d8b145c189a2ad79024009781fe2cbe7a1dde8809520dba047a  SOURCE_SCOPE.md
- 4f79a27c3cea6b1a501caac8439090433b6be1bad6da2fb229ab8cb015600206  SELF_AUDIT.md
- f130c82298d5b4030583596412d63484dd96fb79eec414f5897629700d78fdf4  CHANGE_REUSE_MAP.md
