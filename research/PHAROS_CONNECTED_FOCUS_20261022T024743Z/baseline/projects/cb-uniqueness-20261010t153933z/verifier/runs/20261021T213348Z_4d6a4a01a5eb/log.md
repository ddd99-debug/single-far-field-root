started_at_utc: 2026-10-21T21:33:48.107897+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a16062-7a8b-7df1-8b3b-eea58e22df6b
--------
user
Run_id: 20261021T213348Z_4d6a4a01a5eb. Statement: # Strong analytic perturbed-prolate singleton full CB fibers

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
. Proof:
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

# Source-only appendix for this single whole-object gate

The preceding 2427-line author proof is unchanged, byte for byte. This appendix supplies exact complete historical source documents and original review records at the scopes already cited in that proof. It changes no mathematical assertion, introduces no additional theorem and supplies no new native predecessor. Historical status sentences and unused historical conclusions remain local to their source. The statement under review is the unchanged AUTHOR_STATEMENT.md. The sole direct native predecessor is f0504a2b98a31670, parts 2 and 4.

Original commit:path identities, source access, used scopes and historical personal-reading ranges are preserved in the following author source-scope document; the gate's current reading is separately recorded in GATE_SELF_AUDIT.md. All source files, original requests and bindings are accessible in the accompanying sources tree. Exact primary PDFs and extracted texts for Demailly and Denkowski remain there; the carrying statements and their applications are specified in the unchanged proof.

<!-- BEGIN EXACT AUTHOR SOURCE_SCOPE.md -->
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

<!-- END EXACT AUTHOR SOURCE_SCOPE.md -->

## Exact historical source: sources/consumer/sources/C043/S.md

UTF-8 bytes: 2866; SHA256: e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C043/S.md -->
# Actual whole-wall H1 gap and small-capacity reference uniqueness

Fix k>0 and d in S2, and p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 whose exterior G_D=R3 minus closure(D) is connected. Arbitrary allowed components and the empty obstacle are permitted. U_D=q+s_D is its actual total field for a specified entire Helmholtz incidence q, with outgoing s_D and zero trace on the WHOLE boundary. Its data are the full complex far field of s_D. Write u_D for U_D extended by zero into D. Capacity means the Newtonian energy capacity cap(K)=inf integral_R3 |grad eta|^2 over real eta in C_c^infinity(R3) with eta>=1 near K.

(A) Let A,B be two such obstacles with closures contained in B_L(0), with the same full far field for the same nonzero entire Helmholtz incidence q. Suppose B is not a subset of A. Then there is a bounded open M contained in B_L minus closure(A), a union of actual nonzero components of U_A, such that w=1_M u_A is nonzero, belongs to H_0^1(B_L), has grad w=1_M grad u_A almost everywhere, and

 integral |grad w|^2=k^2 integral |w|^2,
 |M| >= v_k:=3 pi^2/(16 k^3).

In particular, writing E_k(u_A-p)=||grad(u_A-p)||_L2(B_L)+k||u_A-p||_L2(B_L), one has the ACTUAL unnormalized gap

 E_k(u_A-p) >= sqrt(v_k)/(2L/pi+1/k).

No equality of fields in disconnected bounded common-exterior components, regularity of nodal boundaries, or nonvanishing normal derivative is assumed.

(B) For every k>0 and R>0 there is epsilon(k,R)>0 such that, for every c in R3 and every d in S2, an admissible reference D with closure(D) contained in B_R(c) and cap(closure(D))<epsilon(k,R) is uniquely determined among ALL admissible competitors by its full complex far field for the SAME coefficient-one plane exp(ik x dot d). No size bound on the competitor, curvature bound, component-count bound, connected-boundary condition or nesting assumption is imposed. The assertion includes the empty reference. The threshold is existential, not an explicitly evaluated numerical constant.

(C) There cannot be a sequence of distinct admissible pairs (A_n,B_n), having equal full far fields for the same entire Helmholtz incidence q_n at each n, such that both closures are contained in one fixed ball, cap(closure(A_n))->0, and q_n->p in C1 on every real compact set. The same exclusion holds with only A_n in a fixed ball if additionally sup_R3 |q_n-p|->0. Compact convergence alone is NOT asserted to control an unbounded competitor. In particular these clauses apply to their stated ACTUAL plane-approaching pair sequences, not to separately constructed one-wall fields.

This is a scoped theorem. It does not prove full-class original uniqueness, construct a counterpair, exclude positive-capacity degenerations, give an endpoint sequence, or supply the collar/chord bounds of a conditional continuation theorem.

<!-- END EXACT SOURCE sources/consumer/sources/C043/S.md -->

## Exact historical source: sources/consumer/sources/C043/P.md

UTF-8 bytes: 28089; SHA256: cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C043/P.md -->
# Complete carrying proof

The proof uses actual outgoing fields and the unbounded common exterior only. All Sobolev spaces are complex unless otherwise specified. Surface harmonic coefficients below use an L2-orthonormal basis on the actual sphere. Forms are linear in the first argument. No fixed small-frequency, smooth-family or analytic-wall assumption enters the new estimates.

## Dependency and source boundary

Section F below is the complete exact radial/variational foundation extracted from phase030/P section2. Its alternative Wronskian proof of nonvanishing is supplied there, so its optional forward reference to the old section5 is not used. We use only its fixed real-frequency outgoing operator, Fredholm argument, ordinary fixed-obstacle regularity and Rellich implication. No frequency-pairing theorem or old certificate is a premise. The capacity argument and actual-pair restriction are proved fully below, including the cutoff construction originally used in phase008. No phase009 finiteness conclusion is used.

The primary source Chandler-Wilde, Hewett, Moiola and Besson, 'Boundary element methods for acoustic scattering by fractal screens', Numerische Mathematik147(2021),785-837, DOI10.1007/s00211-021-01182-y, Lemma2.5, was downloaded as L.pdf, extracted as L.txt and its full proof read. Its Hilbert-space setting has closed subspaces W_j Mosco-converging to W: strong recovery for every element of W and membership in W of weak limits from W_j. For a bounded sesquilinear form equal to a coercive form plus a compact operator and invertible on W, its restrictions are eventually uniformly invertible, and fixed-load solutions converge strongly. This is the relevant antecedent, not a new general theorem here. We prove the needed W=H specialization directly, and separately establish that the ACTUAL Dirichlet spaces satisfy recovery. The paper's screen geometries and fractional boundary-source spaces are not substituted for our volume spaces. paper_id=DOI:10.1007/s00211-021-01182-y; theorem_id=Lemma2.5; arXiv_id=not used.

## F. Full outgoing foundations (exact carrying extraction)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.


## 1. Capacity cutoffs on a fixed ball

For compact K contained in B_R choose an energy competitor eta with integral|grad eta|^2<=2 cap(K) when cap(K)>0. Truncating eta to [0,1] gives a compact H1 function equal to1 near K with no larger gradient energy. Let rho be a fixed smooth cutoff equal to1 on a neighborhood of closure(B_R), supported in B_L, L>R. Replacing eta by rho eta gives 0<=eta<=1, eta=1 near K, compact support in B_L, and

 ||eta||_H1(R3) <= C(R,L) sqrt(cap(K)).                         (1)

Here no boundary constant of K is hidden. Indeed in R3 Hardy's inequality integral |f|^2/|x|^2 <=4 integral|grad f|^2 follows by integrating div(x/|x|^2)=1/|x|^2 against |f|^2, integrating by parts, and applying Cauchy--Schwarz. The sphere boundary term at radius delta tends to zero for smooth f; density proves the H1 version. It implies ||f||_L2(B_L)<=2L||grad f||_L2(R3). The product rule with rho proves(1). Capacity is monotone by inclusion directly from its test definition. A nonempty open K-interior has positive capacity, since applying the same Hardy bound on a containing ball to a test >=1 on a fixed interior ball gives a positive energy lower bound. Thus cap(closure(D))=0 for an admissible D is possible only for D empty. For the empty set take eta=0.

Set H=H1(B_L), and V_D={v in H:v=0 almost everywhere on D}. This is a closed subspace. For smooth one-sided D with closure inside B_R, it is exactly the space of zero-extended exterior H1 functions whose trace on the whole inner boundary is zero. The identification follows in a flattened boundary chart by the one-dimensional H1 trace theorem: a jump across the boundary is incompatible with an H1 weak derivative; a zero-trace function extended by zero has no jump. Reflection, local mollification and a finite partition of unity give both implications. No uniform moving chart bound is required for this identification.

If cap(closure(D_n))->0, every smooth f on closure(B_L) has f_n=(1-eta_n)f in V_Dn with f_n->f in H by(1). Smooth density in H (reflection across the fixed spherical boundary and mollification) and a diagonal choice give strong recovery for every f in H. The weak-limit condition is automatic since the limiting space is all H. Notice that the eta_n may cover widely dispersed components. No Hausdorff convergence of the obstacles or diameter collapse is asserted.

## 2. Uniform ACTUAL resolvent and field convergence

On H use the fixed real-k form

 a(v,w)=integral_BL(grad v dot grad conjugate(w)-k^2 v conjugate(w))
          -<T_k gamma v,gamma w>.

The full outgoing T_k and the form a_0 of F are now on the FIXED outer sphere S_L. Thus a=a_0+K_0, with a_0 coercive on H and K_0 compact H->H*. Compactness is a property of this fixed ambient ball: the volume H1->L2 embedding and the all-mode compact difference T_k-T_0 prove it. This is not a claim that any moving-boundary resolvent is uniformly controlled by its chart norms. The restriction of a to V_D is the actual exterior form after zero extension, because both functions and their gradients vanish almost everywhere in D. F proves that this restriction is invertible for each admissible D, including the empty one.

There exist delta>0 and C<infinity, depending only on k,R,L, such that the inverse on V_D has norm<=C for every cap(closure(D))<delta. Otherwise choose D_n with capacity->0 and v_n in V_Dn of H norm1 with restricted residual norm tending0. Passing to a weak subsequence gives v_n weakly convergent to v in H. For each w in H take strong recovery w_n in V_Dn from section1. Boundedness of a and the vanishing residual give a(v,w)=lim a(v_n,w_n)=0. The free-space case of F gives v=0. Compactness of K_0 gives K_0(v_n,v_n)->0; testing the residual with v_n gives a(v_n,v_n)->0. Therefore a_0(v_n,v_n)->0, contradicting coercivity and ||v_n||_H=1. This proves the claimed uniform bound.

For any entire Helmholtz q the actual zero-extended total field is the solution in V_D of

 a(u_D,w)=f_q(w):=<partial_r q-T_k q,gamma w>.                 (2)

No zero extension has been declared globally source-free: (2) is tested only in V_D. The surface distribution on the actual obstacle remains present for unrestricted tests. The free entire plane p solves a(p,w)=f_p(w) for all w in H, by integration by parts on the ball. Using p_D=(1-eta)p as a comparison in V_D, boundedness of a, the uniform inverse and (1) yield

 ||u_D-p||_H1(B_L) <= C(k,R,L) sqrt(cap(closure(D)))           (3)

for the ORIGINAL coefficient-one plane, with constants uniform in d because |p|=1 and |grad p|=k. More generally if q_n->p in C1 near S_L and cap(closure(D_n))->0, then f_qn->f_p in H* and the same comparison proves

 ||u_Dn-p||_H1(B_L)->0.                                      (4)

This holds on every fixed ball larger than the fixed obstacle ball; its constants may depend on that radius, and no exchange of radius/parameter quantifiers is used. For arbitrary nonempty D the H1 difference inside D is part of the norm: u_D=0 there. It is not removed by a normalization.

We also need a uniform actual scattered-field bound away from the obstacle ball. Choose fixed R<r_1<r_2<L. On a collar of S_r2 contained outside B_R, s_D=u_D-p solves Helmholtz, and (3) plus fixed interior elliptic estimates bounds its Cauchy data on S_r2 by C sqrt(cap). The estimates can be obtained by cutoff difference quotients, the equation, iteration, and Sobolev embedding on this FIXED collar, as described in F. For q_n as in(4), the same Cauchy data of s_n=U_Dn-q_n tend to zero since q_n->p there in C1 (interior elliptic estimates also give all fixed higher orders on smaller collars). The outgoing Green representation on S_r2, with kernel exp(ik|x-y|)/(4pi|x-y|), implies for every fixed M>r_2

 sup_{|x|>=M} |s_D(x)| <= C(k,R,L,M) sqrt(cap),               (5)

and the analogous supremum tends0 in the sequence case. To check uniformity to infinity, |G_k(x,y)|<=C/(1+|x|) and |partial_ny G_k(x,y)|<=C/(1+|x|) for y on S_r2 and |x|>=M; compact intermediate radii have the positive separation M-r_2. The Green integral is controlled by the Cauchy norms. All harmonics, including the low modes, are retained. For p, (5) makes U_D nonzero on |x|>=M once capacity is small. For q_n, this conclusion follows from (5) only if q_n is uniformly nonvanishing there; the extra global convergence in(C) guarantees it. Compact convergence of q_n alone does not.

## 3. Actual unbounded common exterior and compact restrictions

Take any pair in(A). Let E be the unbounded component of G_A intersect G_B. F's Rellich implication and interior analyticity give U_A=U_B on E only. The complement of closure(B_L) lies in E. If x belongs to boundary(E) intersect G_A, it belongs to boundary(B): it cannot be in B, and if it were in G_B a small connected ball in G_A intersect G_B meeting E would be contained in E. Approaching through E and using the whole zero trace of U_B gives U_A(x)=0. Points of boundary(E) on closure(A) also have zero value of u_A. Hence every connected component of the open nonzero set {U_A!=0} in G_A is either wholly inside or wholly outside E. Crossing boundary(E) within such a component is impossible. All components outside E are bounded inside B_L; outside that ball every point is in E.

Let M be the union of these outside nonzero components. It is open, contained in B_L minus closure(A). The closures of the obstacles actually lie in a strictly smaller ball, so all these components are in that smaller ball: the exterior of any such containing ball is already in E. Thus M has positive distance from S_L. If B is not a subset of A, there is a nonempty open ball in B minus closure(A). To justify this for arbitrary allowed components, a one-sided smooth open set A is regular open, A=int(closure(A)); if the open B were contained in closure(A), it would be contained in A. The ball lies outside E. Analyticity and connectedness of G_A imply U_A cannot vanish identically on this ball. Otherwise U_A=0 on G_A; then q=-s_A outside a ball is an outgoing entire field and hence zero by the empty-obstacle uniqueness in F, contrary to q nonzero. Thus M is nonempty and its actual field restriction is nonzero.

Here is the full H1 cutoff argument, including critical zeros and arbitrarily many components. Extend U_A by zero into A and multiply by a smooth cutoff which equals1 on a containing ball and has support inside B_L. Call the resulting continuous compact H1 function v. Individual-obstacle regularity in F and the zero trace imply v is Lipschitz on this compact set; no uniform Lipschitz bound over obstacles is used. On M it equals U_A, and the whole boundary of M lies in {v=0}. For epsilon>0 put

 w_epsilon=1_M (1-epsilon/|v|)_+ v,

interpreting it as0 when v=0. Its support is a compact subset of M. Indeed any limit point from M with |v|>=epsilon has a connected small ball on which v!=0; this ball remains in the same selected component. The radial truncation of a complex number is Lipschitz, and its restriction creates no jump, since it is identically zero near boundary(M). Hence w_epsilon is H1 and can be mollified with support inside M. Its values and gradients converge by dominated convergence to w=1_M u_A and 1_M grad u_A: the truncation derivatives are bounded by a fixed multiple of |grad v| and converge pointwise on {v!=0}. Applying this first to differences of truncations proves the limit has that weak derivative, without assuming it in advance. Thus w in H_0^1(M), hence H_0^1(B_L), and grad w=1_M grad u_A almost everywhere. This argument works for the entire union, not just a finite selection of components.

The Helmholtz equation holds on M. Test it first with compact smooth tests and then with w using its H_0^1(M) approximation. This gives

 ||grad w||_2^2=k^2||w||_2^2.                                (6)

This does NOT assert (Delta+k^2)w=0 on R3. The zero extension still has the actual signed normal sources at its interfaces. No equality was granted in a bounded common-exterior component outside E; any nonzero portions there are simply retained in M.

## 4. Support bound and unnormalized plane gap

Normalize w only temporarily to v=w/||w||_2, so ||v||_2=1 and ||grad v||_2=k. Use the unitary Fourier transform (2pi)^(-3/2) integral exp(-ix dot xi)v(x) dx. Plancherel and the gradient identity give that the high-frequency piece v_hi on |xi|>2k has squared L2 norm<=1/4. The complementary piece has

 ||v_lo||_infinity^2 <= (2pi)^(-3) |B_(2k)| ||v||_2^2
                        =4k^3/(3pi^2).

Since v vanishes off M, integrate |v|^2<=2|v_lo|^2+2|v_hi|^2 on M to get 1<=8k^3 |M|/(3pi^2)+1/2. Therefore |M|>=v_k=3pi^2/(16k^3). This elementary bound needs neither a regular boundary nor an imported eigenvalue inequality.

Now return to the ACTUAL unnormalized w. Put e=u_A-p and f=p^(-1)w in H_0^1(B_L). Multiplication by the smooth unit-modulus p^(-1) preserves H_0^1 and ||f||_2=||w||_2. The restriction gradient identity gives exactly

 grad f=1_M grad(p^(-1)u_A)=1_M grad(p^(-1)e),

since p^(-1)p=1. Consequently ||grad f||_2<=E_k(e), whereas

 ||f||_2=||w||_2 >= sqrt(|M|)-||e||_2 >= sqrt(v_k)-E_k(e)/k.

Extend f by zero to the cube(-L,L)^3. Expanding in the one-dimensional Dirichlet sine basis in its first coordinate, or integrating the corresponding one-dimensional inequality for almost every other coordinate, proves ||f||_2<=(2L/pi)||grad f||_2. Density extends it from compact smooth functions to H_0^1. Combining proves

 E_k(e) >= sqrt(v_k)/(2L/pi+1/k).                             (7)

This bound uses the coefficient-one nonvanishing plane on the WHOLE M, including regions inside B. No lower bound on the amplitude of U_A or its original normalization was assumed. Parts(A) follow.

## 5. Confinement of arbitrary original competitors

For original-plane reference A contained in B_R, (5) implies |U_A|>=1/2 on |x|>=M for a FIXED M>R once cap(A) is sufficiently small. Suppose an admissible same-data B reaches radius M. At a point x_0 of maximum radius r_max on closure(B), r_max>=M, the ray {(1+s)x_0:s>0} is outside both closures and reaches infinity. It lies in E, so U_A=U_B along it. The reference is smooth near x_0 because x_0 is outside closure(A), and continuity of the actual B trace yields U_A(x_0)=U_B(x_0)=0. Contradiction. Therefore closure(B) is contained in B_M. Neither bounded buried components nor a chosen topology were used. The same argument applies to the second version of(C) using sup_R3|q_n-p|->0 and the uniform scattered-field decay from section2. It is unnecessary in the first version of(C), where both obstacles are bounded by hypothesis.

## 6. Proof of the capacity exclusions

First fix k,R and d and set c=0. If the conclusion of(B) failed for every capacity threshold, there would be distinct original pairs (A_n,B_n) with closure(A_n) in B_R and cap(A_n)->0. Sections2 and5 put both obstacles in one fixed ball B_M for all sufficiently large n. Select C_n as follows. If B_n is not a subset of A_n, use C_n=A_n with other obstacle B_n. Otherwise B_n is a proper subset of A_n; use C_n=B_n with other obstacle A_n. Monotonicity gives cap(C_n)<=cap(A_n)->0 in both cases, and C_n lies in B_M. For any fixed L>M, section2 gives ||u_Cn-p||_H1(B_L)->0. The nonzero compact restriction and (7), applied in this ordering, give instead a fixed strictly positive lower bound on E_k(u_Cn-p). Contradiction.

Empty members cause no exception. For p, an empty member has field exactly p and far field0. Equality would force the other actual total field to be p in its connected exterior, contradicting its whole zero trace if it is nonempty. The cutoff argument also applies with empty anchor. All nonempty capacity-zero cases were excluded directly in section1.

The constants can be chosen uniformly in d, either from the explicit uniform norms in(3), or by orthogonal rotation of the entire argument. Translating a pair by -c and multiplying its total and scattered fields by exp(-ik c dot d) converts the SAME original plane to exp(ik y dot d). Its far field is multiplied by exp(ik c dot(hat x-d)), a unit-modulus factor, so equality is preserved. Capacity is translation invariant by a change of variables in its defining tests. Thus the threshold depends on k,R only. This proves(B).

For(C), perform the same ordering after either the assumed common radius bound or the confinement of section5. The selected C_n has capacity->0 and remains in a fixed ball. Apply(4), not a changed incident field, to its ACTUAL q_n solution. Since q_n->p locally, q_n is nonzero for all large n. Apply(A) with this same q_n; the comparison in(7) is still to the fixed p. It contradicts(4) exactly as above. This proves both correctly quantified sequence versions.

## 7. Executed quantifier countertest and scope

The first exploratory NEXT_ACTION claimed the one-bounded-member auxiliary-sequence version from compact convergence of incidence alone. The first unsupported inference was uniform nonvanishing at all large distances. It is false: with d=e_z, q_n=exp(ikz)-exp(-n^2)exp(ik sqrt(1+n^2)x-kn y) solves Helmholtz because (sqrt(1+n^2),in,0) has complex squared length1. On every complex compact the second term and each fixed derivative tend0, while at (0,-n/k,0) the whole q_n equals0. This is an exact incident-field countertest of that inference, NOT a physical pair. No counterexample to the unqualified physical assertion is claimed. Parts(B),(C) use only the repaired quantifiers.

The theorem removes capacity-null degeneration for the stated ACTUAL pairs. The sources and the complete second zero wall were essential in deriving(6), not discarded in passing to H1. It does not control any positive-capacity limiting set's smoothness, prove a uniform meridian collar or inner chord, construct a global coefficient-free sequence, or exclude all original pairs. No final original-goal audit or original success is claimed. All arguments are analytic; no finite residual, numerical tail or certificate replay is used. Reproduction: run build.py with the installed interpreter to materialize the exact proof/request, then independently check sections1--6 and the complete foundation F.

## Main scoped theorem

The statement submitted as S.md is proved by F and sections1--6. It is repeated exactly below to fix all quantifiers.

# Actual whole-wall H1 gap and small-capacity reference uniqueness

Fix k>0 and d in S2, and p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 whose exterior G_D=R3 minus closure(D) is connected. Arbitrary allowed components and the empty obstacle are permitted. U_D=q+s_D is its actual total field for a specified entire Helmholtz incidence q, with outgoing s_D and zero trace on the WHOLE boundary. Its data are the full complex far field of s_D. Write u_D for U_D extended by zero into D. Capacity means the Newtonian energy capacity cap(K)=inf integral_R3 |grad eta|^2 over real eta in C_c^infinity(R3) with eta>=1 near K.

(A) Let A,B be two such obstacles with closures contained in B_L(0), with the same full far field for the same nonzero entire Helmholtz incidence q. Suppose B is not a subset of A. Then there is a bounded open M contained in B_L minus closure(A), a union of actual nonzero components of U_A, such that w=1_M u_A is nonzero, belongs to H_0^1(B_L), has grad w=1_M grad u_A almost everywhere, and

 integral |grad w|^2=k^2 integral |w|^2,
 |M| >= v_k:=3 pi^2/(16 k^3).

In particular, writing E_k(u_A-p)=||grad(u_A-p)||_L2(B_L)+k||u_A-p||_L2(B_L), one has the ACTUAL unnormalized gap

 E_k(u_A-p) >= sqrt(v_k)/(2L/pi+1/k).

No equality of fields in disconnected bounded common-exterior components, regularity of nodal boundaries, or nonvanishing normal derivative is assumed.

(B) For every k>0 and R>0 there is epsilon(k,R)>0 such that, for every c in R3 and every d in S2, an admissible reference D with closure(D) contained in B_R(c) and cap(closure(D))<epsilon(k,R) is uniquely determined among ALL admissible competitors by its full complex far field for the SAME coefficient-one plane exp(ik x dot d). No size bound on the competitor, curvature bound, component-count bound, connected-boundary condition or nesting assumption is imposed. The assertion includes the empty reference. The threshold is existential, not an explicitly evaluated numerical constant.

(C) There cannot be a sequence of distinct admissible pairs (A_n,B_n), having equal full far fields for the same entire Helmholtz incidence q_n at each n, such that both closures are contained in one fixed ball, cap(closure(A_n))->0, and q_n->p in C1 on every real compact set. The same exclusion holds with only A_n in a fixed ball if additionally sup_R3 |q_n-p|->0. Compact convergence alone is NOT asserted to control an unbounded competitor. In particular these clauses apply to their stated ACTUAL plane-approaching pair sequences, not to separately constructed one-wall fields.

This is a scoped theorem. It does not prove full-class original uniqueness, construct a counterpair, exclude positive-capacity degenerations, give an endpoint sequence, or supply the collar/chord bounds of a conditional continuation theorem.

<!-- END EXACT SOURCE sources/consumer/sources/C043/P.md -->

## Exact historical source: sources/consumer/sources/C043/verification.json

UTF-8 bytes: 1339; SHA256: cd1137551066e70a4fe98cd06ebb503fa77fcb00704592cc7240233caa9972af.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C043/verification.json -->
{
  "verification_report": {
    "summary": "The complete proof passes sequential verification. Section F supplies the fixed-frequency outgoing DtN, Fredholm solvability, regularity and Rellich implications. Sections 1–2 correctly turn vanishing Newtonian capacity into strong recovery of the actual Dirichlet spaces, uniform restricted inverses and convergence of the actual zero-extended fields. Sections 3–4 justify the complex-field component restriction in H_0^1 without nodal-boundary regularity, its energy identity, the constant 3*pi^2/(16*k^3), and the stated unnormalized plane gap. Sections 5–6 correctly confine arbitrary competitors, handle nesting and empty obstacles, preserve translation/direction uniformity, and prove both separately quantified sequence exclusions. Section 7's exact countertest supports the stated limitation on compact incidence convergence. The cited [Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y) and its contextual definitions were verified in the primary paper after the required theorem search returned no match. No critical error, gap or unsupported implication was identified. Acceptance applies only to parts (A)–(C), not unrestricted original uniqueness.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
<!-- END EXACT SOURCE sources/consumer/sources/C043/verification.json -->

## Exact historical source: sources/consumer/sources/C043/BIND.json

UTF-8 bytes: 948; SHA256: 8d80e68505027b7d311ccc0caa7b4c69c1fb16b8078cc997917850bf980a6e77.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C043/BIND.json -->
{
  "time_utc": "2026-09-17T14:13:15.609715+00:00",
  "request_statement_matches_file_and_response": true,
  "request_proof_matches_file": true,
  "response_representations_equal": true,
  "carrying_C_exact_extraction": true,
  "native_dispatch": "functions q31 loaded from exact req1.json and passed as statement/proof to actual verify_proof_service; full raw result preserved",
  "request_sha256": "d106247a027413a81ed9f209f9f43ee8ead71b87bf7e31de0b89c36b64339491",
  "statement_sha256": "e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893",
  "proof_sha256": "cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5",
  "response_sha256": "2c10700eb6f15ac28016554226a7c7477caeb8d340fae13dff8df557b1964712",
  "verdict": "correct",
  "errors": 0,
  "gaps": 0,
  "model": "gpt-6-astra",
  "reasoning_effort": "ultra",
  "backend": "UNVERIFIED",
  "timeout_seconds": 3600,
  "scope": "S parts A-C only; original unresolved"
}
<!-- END EXACT SOURCE sources/consumer/sources/C043/BIND.json -->

## Exact historical source: sources/forward/sources/C137/STATEMENT_PACKET_002.md

UTF-8 bytes: 10617; SHA256: 62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4.

<!-- BEGIN EXACT SOURCE sources/forward/sources/C137/STATEMENT_PACKET_002.md -->
# C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong; no subtheorem acceptance is inherited from that return. RH_MODE=RETHLAS_ONLY. No numerical evaluation or Lean formalization is claimed.

## Fixed physical and reference data

Fix k>0, d in S2, and exactly p(x)=exp(ik d dot x), with coefficient one. Let c be a center and use any orthonormal frame for y=x-c. Fix real alpha_1,alpha_2,alpha_3 and s_-<s_+ with s_-+alpha_i>0. Define the complete reference solids and shell by

    D_s^0={sum_i y_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0, D_+^0=D_(s_+)^0,
    Omega_0=D_+^0 minus closure(D_-^0), Gamma_+^0=boundary D_+^0.

Choose a nonempty ball B with closure B contained in D_-^0, x0 in B, and R with closure D_+^0 contained in B_R(c). Put O_0=B_R(c) minus closure D_-^0. All normal derivatives on material walls point from the corresponding material into its fluid; the shell's inner outward normal is the negative of the inner material normal.

Let A_0=-Delta on L2(Omega_0;C), with domain H2 intersect H1_0, and retain its ENTIRE eigenspace E_0=ker(A_0-k^2), including all multiplicities. Set m=dim_C E_0, Pi_0 its ordinary L2 orthogonal projection, and

    K_0=sum_(i<j)(y_i partial_j-y_j partial_i)^2+sum_i alpha_i partial_i^2,
    P_0(z)=det(zI-K_0|E_0),
    Q_0=partial_v^(2m)P_0(K_0), gamma=(2m)!(-k^2)^m,
    ell_0(f)=(Q_0 f)(x0)/(gamma p(x0)),

where v is any fixed real unit vector perpendicular to d. If m=0, P_0=Q_0=1 and gamma=1. The complete reference intertwining and the exact identities ell_0(p)=1 and ell_0(G_0E_0)=0 are included in the proof; separation itself is not assumed.

## Fixed constants with specified norms

For functions on Omega_0 use ||u||H2^2=||u||L2^2+||grad u||L2^2+||D2u||L2,Frobenius^2. For a vector field use ||W||C4=max_(0<=j<=4) sup_R3 ||D^j W||, with Euclidean multilinear operator norms. Surface Sobolev norms on S_R are defined using S_R-orthonormal spherical harmonics by weights [1+l(l+1)/R^2]^s in the squared H^s norm.

Choose any fixed smooth vector field N on closure Omega_0 equal to its outward unit normal on BOTH boundary components. Put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h=||H_boundaryOmega0||infty,
    Cg=2h d_N+4h^2 n^2,
    C_ell=sqrt((5+Cg)/2), C_tr=sqrt(d_N+2n),
    g0=dist(k^2,spectrum(A_0) minus {k^2})>0,
    C_R=C_ell[1+(1+k^2)/g0], C_reg=2C_ell(1+k^2).

Here H is the trace of the shape operator D_tangent nu. Such N exists by disjoint smooth normal collars. The proof establishes the stated elliptic and trace estimates, compact resolvent, g0>0 and ||R_0||L2->H2<=C_R for R_0=(A_0-k^2)^(-1)(I-Pi_0). The only shell spectral gap in these constants is the FIXED reference gap g0.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta_0. Set

    delta_geom=min(1/2,dist(x0,Gamma_+^0)/2),
    Psi(z)=ell_0[Phi_k(.-z)],
    T_test={z:dist(z,Gamma_+^0)<=delta_geom},
    M0=max_T_test |Psi|, M1=max_T_test |grad Psi|,
    S0=area(Gamma_+^0),
    C_src=C_reg C_tr sqrt(S0)[14M1+26M0+128M0 C_R].

These are finite maxima of the explicitly defined fixed kernel. Q_0 has order at most 4m, so at most 4m+1 derivatives of the separated fundamental solution occur. No boundary trace of order 4m is required.

Let V={w in H1(O_0):Tr_Gamma-0 w=0}, with its full H1 norm, and V' its anti-dual. On S_R use the COMPLETE outgoing DtN

    Lambda_out Y_lm=mu_l Y_lm,
    mu_l=k h_l^(1)'(kR)/h_l^(1)(kR), l=0,1,2,...,

without truncating any l or m. Define mathcal B_0:V->V' by

    <mathcal B_0 w,v>=integral_O0 (grad w dot grad conjugate(v)-k^2 w conjugate(v))
                                -<Lambda_out Tr_Rw,Tr_Rv>.

The proof establishes that it is invertible for every k>0 and that

    M_ext=||mathcal B_0^(-1)||V'->V<infinity.

Define the fixed finite trace norm C_S=||Tr_R||V->H1/2(S_R), and put

    C_Lambda=1+1/R+k,
    L_p=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)],
    C_ext=26+5k^2,
    C_hat=max(1,C_src), L_hat=max(1,L_p),
    delta_* = min(delta_geom, 1/(256C_ell),
                  1/(2M_ext C_ext), 1/(4C_hat M_ext L_hat)) >0.

All these quantities are fixed reference data with definitions and finiteness proofs. None contains the desired plane-source distance, any unknown actual-field norm, or any moving internal spectral gap. They are symbolic constants, not evaluated numerical certificates.

## The full source and actual-plane estimates

Let F be an orientation-preserving C-infinity global diffeomorphism, identity on neighborhoods of closure B and S_R, and suppose delta=||F-id||C4<=delta_*. Define D_±^F=F(D_±^0), Omega_F=F(Omega_0), and the ENTIRE complex Dirichlet eigenspace

    E_F={e in H1_0(Omega_F;C):(Delta+k^2)e=0 weakly}.

For e in E_F let u=e composed with F, q_e=partial_nu_-F e and r_e=partial_nu_+F e. These are the two correlated normals of the same complete shell field. Define g_e^F=S_+^F r_e on D_+^F using the full physical single layer with kernel Phi_k.

Write D=DF, J=det D, B_F=D^-1D^-T, T_F=J B_F, and

    A_F=-J^-1 div(T_F grad),
    b_j=J^-1 sum_i partial_i(J(B_F)_ij),
    d_A(F)=||B_F-I||Linf,Frobenius+||b||Linf,Euclidean,
    a_F=nu_+^0 dot T_F nu_+^0 on Gamma_+^0,
    G_Fw(x)=integral_Gamma+0 Phi_k(x-Fy)a_F(y)partial_nu+0 w(y)dS_y,
    epsilon_src(F)=C_reg C_tr [||Psi(F.)a_F-Psi||L2(Gamma+0)
                              +||Psi||L2(Gamma+0)C_R d_A(F)].

Then, for EVERY e in E_F, without any constancy of dim E_F,

    u=Pi_0u+R_0(A_0-A_F)u,
    ell_0(g_e^F)=ell_0((G_F-G_0)u)+ell_0(G_0 R_0(A_0-A_F)u),
    |ell_0(g_e^F)|<=epsilon_src(F)||u||L2(Omega_0),
    epsilon_src(F)<=C_src delta.                         (S)

The identical normal/area pullback formula holds at the inner wall as well. A_F is not claimed to be self-adjoint in unweighted L2.

Independently of any same-data hypothesis, the actual total sound-soft solution U_-^F[p] for the original p satisfies

    ||U_-^F[p] composed with F||L2(Omega_0)
       <=A_*(F):=M_ext L_p/(1-M_ext C_ext delta).           (P)

The weak load used to obtain (P) is the full nonhomogeneous (partial_R-Lambda_out)p on S_R. In particular, every such F has

    epsilon_src(F) A_*(F)<=1/2<1.                         (C)

Therefore no e in E_F has g_e^F=p on D_+^F, and the two actual sound-soft obstacles D_-^F,D_+^F have different COMPLETE COMPLEX far fields for this same original coefficient-one plane. Every outgoing mode, shell mode, possible nonradiating component, and the full fluid shell is retained.

## An actual nonconfocal family paying the threshold at multiplicity at least three

Let mu be the minimum Dirichlet Rayleigh quotient on {1<|x|<2} among functions odd in x1 and even in x2,x3, and put rho=sqrt(mu)/k. For this special family explicitly choose the confocal parameters

    c=0, alpha_1=alpha_2=alpha_3=0,
    s_-=rho^2, s_+=4rho^2.

Use this normalized actual reference D_-^0=B_rho, D_+^0=B_(2rho), B=B_(rho/4), x0=0, R=4rho in all definitions above. Thus K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2; this identity uses the stated zero alpha_i, not the balls alone. In this particular reference the FULL kernel is exactly three-dimensional: the complete angular/radial spectral comparison in the proof gives

    pi^2+1/2<=mu<=pi^2+2,
    E_0=span of the l=1 first radial mode times its three angular harmonics,
    K_0|E_0=-2I, P_0(z)=(z+2)^3,
    Q_0=partial_v^6(K_0+2)^3, gamma=-720k^6,
    g0>=1/(2rho^2), C_R<=C_ell[1+2rho^2(1+k^2)].

Thus there is no uncounted reference resonance. The latter explicit larger bound for C_R may replace C_R throughout the source and threshold formulas, with all downstream constants computed using that replacement. The ACTUAL deformed kernels below still retain every mode and are asserted to have dimension at least three, without assuming equality.

Every special-family source kernel and threshold uses this same normalized Q_0. In particular p(0)=1 and

    ell_0(h)=-[partial_v^6(K_0+2)^3 h](0)/(720k^6),
    Psi(z)=-[partial_v^6(K_0+2)^3 Phi_k(.-z)](0)/(720k^6).

The special M0,M1 are the maxima of this Psi and its z-gradient on the stated T_test; epsilon_src,C_src,C_hat,delta_* and t_* use those maxima and this reference throughout. No constants from an unspecified shifted confocal parameter choice are imported. The general confocal assertion above retains its original arbitrary alpha_i and characteristic-polynomial definition.

Let b(s)=exp(-1/s) for s>0 and zero otherwise, and H(s)=b(s)/(b(s)+b(1-s)). Define

    tau(r)=H((r-3rho/4)/(rho/8))H((5rho/4-r)/(rho/8)),
    psi(r)=H((r-rho/2)/(rho/4))H((3rho-r)/(3rho/4)),
    f(omega)=omega_1^4+omega_2^4+omega_3^4-3/5,
    V_0(x)=tau(|x|)f(x/|x|)x/|x|, with V_0=0 near 0,
    W(x)=psi(|x|)x, Z(x)=psi(|x|)V_0(x)=V_0(x),
    L_1=max(1,||DV_0||infty),
    C_F=max(1,20L_1||W||C4+4||Z||C4).

For |t|L_1<=1/4 let H_t=id+tV_0. On Omega_t=H_t(Omega_0), let lambda_1(t) be the minimum eigenvalue in the same parity subspace, and set a(t)=sqrt(lambda_1(t))/k. Put

    F_t=id+(a(t)-1)W+a(t)tZ,
    t_* = min(rho/4, 1/(4L_1), delta_*/(2C_F)) >0.

For EVERY 0<|t|<=t_* these are smooth global diffeomorphisms with the required protected regions and

    ||F_t-id||C4<=C_F|t|<=delta_*/2.

Their actual solids have boundaries

    r=a(t)[rho+t f(omega)],   r=2a(t)rho,

are strictly nested, have connected smooth complete walls and connected own exteriors, and are NOT a confocal ellipsoid pair. Their full shell eigenspace at the original fixed k^2 has complex dimension at least three. With eta=L_1|t|,

    (1-eta)^3/(1+eta)^5 <=lambda_1(t)/k^2
                               <=(1+eta)^3/(1-eta)^5,
    exp(-9eta/2)<=a(t)<=exp(5eta)<4,
    |a(t)-1|<=20eta, |lambda_1(t)/k^2-1|<=100eta.

No spectral simplicity or differentiability in t is required. Every fixed actual domain is spatially C-infinity. For these SAME triple-resonant domains, (S), (P) and the stronger payment epsilon_src(F_t)A_*(F_t)<=1/4 hold. Their two actual original-plane far fields are consequently different.

## Scope

This theorem concerns the displayed quantitative neighborhood and family. It does not prove arbitrary nested N or general CB, does not remove any modes, and does not propagate the local inequality along an unproved same-data path. Basic perturbation theory, qualitative openness, the C136 reference annihilator and prior confocal exclusions are reused. No worldwide or whole-library novelty is asserted. The remaining general arrow is full-source separation for arbitrary original geometries outside this paid neighborhood.

<!-- END EXACT SOURCE sources/forward/sources/C137/STATEMENT_PACKET_002.md -->

## Exact historical source: sources/forward/sources/C137/C137_PROOF_PACKET_002.md

UTF-8 bytes: 57762; SHA256: 143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38.

<!-- BEGIN EXACT SOURCE sources/forward/sources/C137/C137_PROOF_PACKET_002.md -->
# C137 proof: a complete source budget and an actual resonant nonconfocal calibration

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong for an omitted special-reference parameter normalization; REPAIR_002.md records the countercheck and repair. No subtheorem acceptance is inherited from that return. The original task is preserved without alteration in ORIGINAL_TASK.md. STATEMENT.md gives the complete mathematical claim and its constants; the proof below supplies their dependencies. C136 packet001's reference algebra is reused and reconstructed here. Its later sections 8A–8D and both coordinator notes are research inputs, not accepted premises.

All spaces and forms are complex. Norms, material normals and all fixed constants are exactly those specified in STATEMENT.md. In particular H2 uses the full Frobenius Hessian norm. A surface anti-dual pairing is linear in the first argument and conjugate-linear in the second. No fields or eigenfunctions are divided by their possibly vanishing values.

# Lemma 1. Bounded-domain foundations with fixed constants

## statement

On a bounded C-infinity domain O with finitely many compact smooth boundary components, weak zero-Dirichlet solutions of -Delta u=f with f in L2 belong to H2. Smooth homogeneous Helmholtz solutions with zero whole-boundary trace are smooth up to the entire boundary. The Dirichlet Laplacian has a complete L2-orthonormal eigenbasis with positive eigenvalues of finite multiplicity tending to infinity. On Omega_0 the constants C_ell,C_tr,C_R in STATEMENT.md have their asserted meanings. None of these statements excludes resonance.

## proof

Here are the analytic ingredients in the exact scopes used. A smooth boundary admits finitely many graph charts with smooth flattening maps of bounded derivatives on smaller compact charts. Reflection in the flattened coordinate and a partition of unity give a bounded H1 extension to a containing cube. Zero extension suffices for H1_0. On a half-space, Fourier transform in the tangential variables and

    (1+|xi|^2)^(1/2)|v(xi,0)|^2
      <= integral_0^infty [|partial_n v|^2+(1+|xi|^2)|v|^2] dx_n

for compactly supported v prove the H1 to H1/2 trace estimate; the displayed inequality follows by integrating the derivative of |v|^2 and applying 2ab<=a^2+b^2. Charts give the whole-boundary trace. Applying the same argument to first derivatives gives H2 to H1/2 normal trace. Smooth functions with zero boundary trace are dense in H2 intersect H1_0: in flattened charts the odd extension of a zero-trace H2 function is H2, because its tangential first traces are zero and its normal first trace matches; symmetric smoothing preserves zero trace. Patch with boundary-adapted cutoffs and interior smoothing.

For completeness, the weak Dirichlet H2 upgrade is not assumed as a consequence of a spectral inverse. In an interior chart test the weak divergence equation with -D_-h(chi^2 D_h u). In a flattened boundary chart use the same test only in tangential directions, which preserves zero trace. The transformed symmetric matrix a is uniformly positive and Lipschitz on the chart. Discrete integration by parts and

    D_h(a grad u)=a(.+h) grad D_hu+(D_h a)grad u

bound the principal term below by alpha||chi grad D_hu||2^2. Derivatives of chi, the bounded D_h a, and the L2 forcing contribute at most

    C(||f||2+||u||H1)(||chi grad D_hu||2+||u||H1).

For the forcing term use ||D_-h v||2<=||partial_tangent v||2; thus it requires no derivative of f. Young's inequality gives a bound independent of h. The elementary difference-quotient criterion follows by weak compactness and testing D_hu against smooth functions: a uniform L2 bound for D_h g yields the corresponding distributional derivative in L2. Hence all tangential second derivatives and all mixed tangential/normal derivatives are L2. In the flattened strong equation the coefficient of partial_nn u is bounded below by alpha>0; solving for that derivative gives the last second derivative in L2. Interior charts use all directions directly. A finite cover proves the claimed H2 upgrade. Repeating tangential differences on differentiated equations and recovering higher normal derivatives from the equation proves the higher-order upgrades. Iteration for -Delta u=k^2u, with smooth coefficients and boundary, gives C-infinity regularity by Sobolev embedding. This is a local regularity argument, not inversion at k^2.

The compact inclusion H1(O)->L2(O) follows from the bounded extension to a cube: the squared Fourier L2 mass above frequency N is bounded by N^-2 times the H1 norm squared, and every fixed set of Fourier coefficients has a convergent subsequence. A diagonal subsequence proves compactness. Poincare on H1_0 follows from zero extension into a cube and its one-dimensional Dirichlet inequality. The positive coercive form integral(grad u grad conjugate(v)+u conjugate(v)) on H1_0 therefore gives a unique solution for each L2 forcing by the Hilbert-space coercive-form theorem. Its L2 inverse T=(-Delta+1)^-1 is compact, positive, self-adjoint and injective, and has dense range. The compact self-adjoint spectral theorem applies: maximizing the Rayleigh quotient on successive orthogonal complements produces orthogonal eigenvectors; compactness makes every nonzero spectral value an eigenvalue of finite multiplicity, forces these values to tend to zero, and shows that the remaining orthogonal complement is the kernel. Since the kernel here is zero, these vectors form a complete basis. Thus A_0 has the asserted discrete positive spectrum. The local H2 upgrade identifies its domain with H2 intersect H1_0.

The coercive-form fact used here has a short Hilbert-space proof. Use the Riesz representation to write the bounded form as (Au,v). If Re(Au,u)>=alpha||u||^2, then ||Au||>=alpha||u||, so A is one-to-one with closed range. Its adjoint obeys the same real coercivity inequality; thus ker A*=0 and range A is dense, hence the whole space. The inverse norm is at most alpha^-1. This also applies to the complex exterior forms below.

We now pay the H2 and L2 normal-trace constants explicitly on the FIXED reference shell. Choose N as in STATEMENT.md. For smooth zero-trace u, integration by parts in the vector field

    (Delta u)grad conjugate(u)-(D2u)grad conjugate(u)

and taking real parts gives

    ||Delta u||2^2-||D2u||2^2
       =integral_boundaryOmega0 H |partial_n u|^2.       (1.1)

Indeed grad u=n partial_n u on the boundary and Delta u-partial_nn u=H partial_n u there. This formula uses the shell outward normal, including its sign on the inner wall. The divergence theorem applied to N|grad u|^2 gives

    ||grad u||L2(boundary)^2
       <=d_N||grad u||2^2+2n||grad u||2||D2u||2.         (1.2)

Combining (1.1)–(1.2), using |H|<=h and absorbing half the Hessian term, gives

    ||D2u||2^2<=2||Delta u||2^2+Cg||grad u||2^2,
    Cg=2h d_N+4h^2n^2.

Also ||grad u||2^2=Re integral(-Delta u)conjugate(u)<= (||Delta u||2^2+||u||2^2)/2. Consequently

    ||u||H2^2 <=[(5+Cg)/2]||Delta u||2^2
                              +[(3+Cg)/2]||u||2^2,
    ||u||H2<=C_ell(||A_0u||2+||u||2),
    ||partial_n u||L2(boundary)<=C_tr||u||H2.            (1.3)

The last line follows from (1.2) and 2ab<=a^2+b^2; the stated C_tr=sqrt(d_N+2n) is a safe upper bound. Density extends these inequalities to H2 intersect H1_0.

Discreteness and divergence of the eigenvalues imply g0=dist(k^2,spec(A_0) minus {k^2})>0. Define R_0 spectrally by dividing every coefficient outside the whole E_0 by lambda_j-k^2 and setting every coefficient in E_0 to zero. Then

    ||R_0 f||2<=g0^-1||f||2,
    ||A_0R_0 f||2<=[1+k^2/g0]||f||2.

Equation (1.3) proves ||R_0 f||H2<=C_R||f||2 with the constant in the statement. This proves all assertions and retains every reference multiplicity. Only the fixed reference gap occurs. The same compactness argument restricted to a closed, symmetry-invariant Dirichlet subspace will be used later; no differentiable spectral branch is required. QED.

# Lemma 2. The complete outgoing sphere operator and the fixed exterior inverse

## statement

The full Lambda_out in STATEMENT.md is bounded H1/2(S_R)->H-1/2(S_R), with norm at most 1+1/R+k. Its real quadratic form is nonpositive and its imaginary quadratic form is positive on every nonzero trace. The reference exterior operator mathcal B_0 is invertible, with finite M_ext, for every k>0. The exterior scattering solution and the usual outgoing uniqueness/Rellich statements in this proof use all angular modes.

## proof

We supply the spherical identities rather than importing a Fredholm assertion from an abstract. For integer l>=0 the outgoing radial solution is

    h_l(z)=(-i)^(l+1)e^(iz)/z sum_(j=0)^l
                  [(l+j)!/(j!(l-j)!)](i/(2z))^j.        (2.1)

Direct substitution checks h''+2h'/z+[1-l(l+1)/z^2]h=0 and its outgoing leading coefficient. For real z>0 set w=z h_l(z) and S=|w|^2. The finite formula makes S a polynomial in z^-1 of degree at most 2l, constant coefficient one, with odd powers absent: its two conjugate factors are A(i/z) and A(-i/z) for a real polynomial A. The equation w''+[1-l(l+1)/z^2]w=0 gives

    S'''+4[1-l(l+1)/z^2]S'+4l(l+1)S/z^3=0.

Comparing coefficients in S=sum_(j=0)^l c_lj z^-2j yields

    c_l,0=1,
    c_l,j+1=(2j+1)(l-j)(l+j+1)c_lj/[2(j+1)],
    c_lj=(2j)!(l+j)!/[2^(2j)(j!)^2(l-j)!]>0.            (2.2)

Thus |h_l(z)|^2=z^-2 sum c_lj z^-2j, with no positive real zero. The same radial ODE gives (z^2 Im(conjugate(h_l)h_l'))'=0; (2.1) at infinity sets its constant to one. Logarithmically differentiating the positive sum in (2.2) gives

    Re[h_l'(z)/h_l(z)]
      =-1/z-(1/z)(sum j c_lj z^-2j)/(sum c_lj z^-2j).

Therefore the full outgoing eigenvalues mu_l satisfy

    -(l+1)/R<=Re mu_l<=-1/R,
    0<Im mu_l=k/[(kR)^2|h_l(kR)|^2]<=k,
    |mu_l|<=(l+1)/R+k.                                (2.3)

These independently derived identities agree with the precise primary formulas NIST DLMF §10.49, equations 10.49.6 and 10.49.17–18, and §10.50.1. Their scope here is integer l>=0 and real positive argument. They are standard identities, not a new theorem of this work. Source identifiers: paper_id=NIST-DLMF-Ch10; theorem_id=10.49.6,10.49.17,10.49.18,10.50.1; arXiv id=not applicable. The equations actually needed, their hypotheses and their derivation are (2.1)–(2.3), so no unexamined source proof is a premise.

The harmonics form a complete orthonormal basis: restrictions of homogeneous harmonic polynomials give the eigenvalue l(l+1) of -Delta_S2; successive subtraction of |x|^2 times lower-degree polynomials decomposes every polynomial into such pieces. Polynomials restricted to the compact sphere are dense in continuous functions and hence L2, giving completeness. Orthogonal normalization on S_R yields exactly the spectral Sobolev norms in STATEMENT.md. Since

    ((l+1)/R+k)/sqrt(1+l(l+1)/R^2)<=1+1/R+k,

(2.3) proves the asserted boundedness. The corresponding forms converge by the H1/2/H-1/2 pairing. Every term of the imaginary form is nonnegative and its coefficient is strictly positive, so a zero imaginary form forces every trace coefficient to be zero; no uniform lower bound in l is asserted or needed.

The operator is genuinely the full outgoing DtN. For a trace g on S_R its radial extension is

    sum_(l,m) g_lm h_l(kr)/h_l(kR) Y_lm(R omega), r>=R. (2.4)

This is a full series, not a finite harmonic ansatz. To check convergence and its trace class, the recurrence in (2.2) gives, for l>=1,

    c_l,j-1/c_lj=2j/[(2j-1)(l+j)(l-j+1)]
                           <=2/[l(l-j+1)].

Consequently the positive sum in (2.2) lies between c_ll z^-2l and c_ll z^-2l exp(2z^2/l). For r in any fixed [R,R1],

    |h_l(kr)/h_l(kR)| <= (R/r)^(l+1) exp((kR1)^2/l),
    |partial_r h_l(kr)| <=[(l+1)/r+k]|h_l(kr)|.        (2.5)

Integrating these bounds in r shows that the H1 norm of the l-th extension on [R,R1] is bounded by a fixed multiple of (1+l) times |g_lm|^2 in squared norm. This follows explicitly from integral_R^R1 (R/r)^(2l+2)dr<=R/(2l+1); angular and radial derivatives contribute at most a constant times (l+1)^2. Thus (2.4) converges in H1 on a finite annulus for g in H1/2, and smoothly away from S_R by the geometric factor. Its conormal is Lambda_out g in H-1/2, by the same bounds and (2.3).

For clarity, outgoingness is not inferred from pointwise-in-l asymptotics alone. At any sphere r=R1>R the smoothly convergent series supplies smooth Cauchy data. The outgoing Green layer on that sphere with those data has, in each harmonic, the exterior radial coefficient in (2.4), by the radial Green identity and its nonzero Wronskian. Orthogonality and the convergence just proved identify it with (2.4) outside R1. The compact-sphere layer kernel has the differentiated Sommerfeld expansion obtained directly from exp(ik|x-y|)/(4pi|x-y|). It is outgoing with its complete far field. This also proves the familiar representation and radiation facts without deleting a tail.

Here is a concrete finiteness check for the exterior trace norm C_S. Let r_-max=max_(x in closure D_-^0)|x-c|<R and choose eta_R=(R-r_-max)/2. The collar R-eta_R<r<R lies in O_0. For each smooth radial harmonic coefficient v_lm(r), put w_l=sqrt(1+l(l+1)/R^2). The one-dimensional endpoint inequality and Young's inequality give

    w_l |v_lm(R)|^2
       <=(1+2/eta_R) integral_(R-eta_R)^R
                              (|v_lm'|^2+w_l^2|v_lm|^2)dr.

The volume factor r^2/R^2 in this collar is bounded below by ((R-eta_R)/R)^2, and the angular energy is l(l+1)/R^2 times the radial squared coefficient. Summing gives

    C_S <= [R/(R-eta_R)] sqrt(1+2/eta_R)<infinity.       (2.6)

Density extends the inequality to H1. Thus all trace and load constants have a specified fixed-geometric source.

On V the form a_0+(k^2+1)(.,.)L2 has real part at least ||w||H1^2 by (2.3), and is bounded by (2.6). The coercive-form argument in Lemma 1 gives its inverse. The mass form is compact V->V', because the H1-to-L2 inclusion proved in Lemma 1 is compact. Factor the resulting operator as B_coercive(I-K), with K compact on V. Here is the finite-dimensional Fredholm reduction in full. Compactness gives a finite-rank operator K_N with ||K-K_N||<1: project the image of the unit ball onto the span of a finite sufficiently fine net. Then

    I-K=[I-(K-K_N)] [I-(I-(K-K_N))^-1 K_N].

The first factor is invertible by its norm-convergent Neumann series. Write L=(I-(K-K_N))^-1 K_N, of finite rank, and W=range L. Relative to V=W direct-sum W-perp the second factor has block form

    [ I_W-L|W   -L|Wperp ; 0   I_Wperp ].

Its kernel and cokernel are those of the square finite-dimensional block I_W-L|W, so have equal finite dimension. It is onto if it is one-to-one, and in that case the block formula gives a bounded inverse. This proves precisely the Fredholm alternative needed here, without presuming a scattering inverse.

To prove injectivity, suppose a_0(w,v)=0 for every v. The imaginary part with v=w and (2.3) give Tr_R w=0 in its entirety. The weak equation in the collar, tested against arbitrary local traces, then gives partial_R w=Lambda_out Tr_Rw=0. Extend w by zero across S_R. Green's formula shows this is a weak homogeneous Helmholtz solution on an open neighborhood of S_R, with neither value nor derivative jump. Interior regularity makes it smooth. For a Helmholtz solution u, exp(ks)u(x) is harmonic in four variables; the mean-value derivative estimates give real analyticity. Hence a solution zero on a nonempty open set vanishes on each connected domain where it solves the equation. O_0 is connected, so w=0. The Fredholm alternative and the bounded inverse theorem yield the claimed finite M_ext.

The same imaginary-flux argument proves uniqueness of an outgoing zero-Dirichlet field in the connected exterior of any fixed smooth obstacle contained in a sphere: the inner whole-wall boundary contribution is zero and the outer form has (2.3). Entire outgoing homogeneous solutions are likewise zero by integration over the whole ball. Finally an outgoing field with zero complete far field has all its outgoing harmonic coefficients zero, since each h_l has the nonzero far-field leading coefficient (-i)^(l+1)/k. It is zero outside a sphere, then on the connected fluid region by analyticity. This is the Rellich implication used below. All coefficient and continuation assertions concern the actual domains of definition. QED.

# Lemma 3. The reference whole-kernel annihilator, reconstructed

## statement

For the complete reference eigenspace E_0 and operators K_0,P_0,Q_0, one has K_0E_0 subset E_0, K_0G_0z=G_0(K_0z) throughout D_+^0, Q_0G_0z=0 for every z in E_0, and Q_0p=gamma p. The inner and outer sources in this assertion belong to the same z. No simplicity, injectivity of a layer map, or nonradiating-mode exclusion is assumed.

## proof

This is precisely the needed C136 packet001 reference assertion, with its full confocal assumptions. We give the short reconstruction so that the new packet does not depend on an old verdict. Write C=|y|^2I-y tensor y+diag(alpha_i), so K_0=div(C grad) with first-order term -2y dot grad. Rotations and constant derivatives commute with Delta, hence [K_0,Delta+k^2]=0. For rho_s=sum y_i^2/(s+alpha_i)-1 put lambda_s=|y|^2-s and B_s=sI+diag(alpha_i)-y tensor y. Direct differentiation gives

    B_s grad rho_s=-2rho_s y,
    (K_0-lambda_s Delta)rho_s=-6rho_s,
    (K_0-lambda_s(Delta+k^2))(rho_s f)
       =rho_s[(K_0-lambda_s(Delta+k^2))f-4y dot grad f-6f]. (3.1)

The reference eigenfunctions are smooth by Lemma 1. A smooth zero-trace function is rho_s times a smooth function in a collar: integrate its normal-coordinate derivative to divide by a defining function with nonvanishing gradient. Apply (3.1) to z on each wall. Since (Delta+k^2)z=0, K_0z has zero traces on both walls and remains a Helmholtz solution. Thus K_0 preserves the entire E_0.

For any smooth shell HELMHOLTZ solution z with zero whole-boundary trace, its zero extension satisfies distributionally

    (Delta+k^2)z^0=q_z delta_Gamma-0-r_z delta_Gamma+0,
    z=S_+r_z-S_-q_z on Omega_0,
    0=S_+r_z-S_-q_z off closure Omega_0.                (3.2)

The first formula follows by integration by parts with shell outward normals -nu_- and nu_+. The hypothesis (Delta+k^2)z=0 is essential: for a general smooth zero-trace z, its right side also contains 1_Omega0(Delta+k^2)z. Every use of (3.2) in this proof is for z in E_0, K_0z in E_0, or an actual e in E_F, so that volume term is indeed zero. Since (Delta+k^2)Phi_k=-delta, the difference between z^0 and the displayed layer difference is globally homogeneous and outgoing, and hence zero by Lemma 2. Smooth whole-wall densities give continuous single layers: in local surface coordinates the 1/|x-y| singularity is integrable with uniformly vanishing integral over a shrinking patch; away from that patch the kernel is smooth. Thus all traces used here are genuine full traces. These are mathematical zero extensions and source potentials, not physical continuation through a material.

Let z in E_0. On D_+^0 the function K_0(S_+r_z)-S_+r_(K_0z) is a homogeneous Helmholtz solution. On the exterior of closure D_-^0 form K_0(S_-q_z)-S_-q_(K_0z). Equations (3.2) for z and K_0z show that these functions agree on the entire shell. Their domains cover R3, so they glue to an entire homogeneous solution. The exterior expression is outgoing. Indeed a layer outside a containing sphere has, with arbitrary fixed derivatives, an expansion e^(ikr)/r times a smooth angular expansion in inverse powers of r, obtained by Taylor expansion of its exact compact-source kernel. Rotations differentiate only angles; constant derivatives have form omega_i partial_r+r^-1(grad_S)_i and preserve the outgoing expansion. Every finite word in these operations does so, and therefore K_0 does. Entire outgoing uniqueness now proves

    K_0G_0z=G_0(K_0z) on all D_+^0.                   (3.3)

Both correlated sources in (3.2) were needed in this gluing argument. No free-density equivariance on an actual deformed wall is being asserted.

The whole E_0 is finite-dimensional by Lemma 1. Cayley–Hamilton for its actual full K_0 matrix yields P_0(K_0)z=0. Iterating (3.3) gives P_0(K_0)G_0z=0. To compute the action on the prescribed plane, for any polynomial R(y) direct differentiation yields

    p^-1 K_0(pR)=K_0R+2ik(Cd) dot grad R
                            +[-k^2 d dot Cd-2ik y dot d]R.

Only multiplication by -k^2[|y|^2-(d dot y)^2] raises polynomial degree by two. Hence p^-1K_0^j p has degree 2j and top homogeneous part (-k^2)^j[|y|^2-(d dot y)^2]^j. Monicity of P_0 implies the same top part with j=m for p^-1P_0(K_0)p. Since partial_v p=0, 2m transverse derivatives remove every lower-degree term and evaluate the top part on the unit v perpendicular to d. Thus

    Q_0p=(2m)!(-k^2)^m p=gamma p,
    Q_0G_0z=0.                                        (3.4)

The assertion includes m=0. Gamma is nonzero, and the actual complex phase p(x0) is retained in ell_0. Expanding Q_0 at x0 produces fixed coefficients c_beta, |beta|<=4m, so

    Psi(z)=sum_(|beta|<=4m) [c_beta/(gamma p(x0))]
                                     partial_x^beta Phi_k(x0-z). (3.5)

No coefficient or multiplicity is discarded. This completes the reference reconstruction. QED.

# Lemma 4. Actual pullback, fixed reduced inverse, and explicit coefficient bounds

## statement

For every actual e in E_F with u=e composed with F, the formulas for A_F,d_A(F) and the fixed decomposition in STATEMENT.md hold. If delta<=1/2 then d_A(F)<=128delta, ||T_F-I||infty,op<=26delta and ||J-1||infty<=5delta. If 128C_ell delta<=1/2, then ||u||H2<=C_reg||u||2. No assertion of self-adjointness for A_F in ordinary L2, or equality of actual and reference kernel dimensions, is made.

## proof

The actual walls are smooth because F is a smooth diffeomorphism. Lemma 1, applied at this fixed actual geometry for regularity only, makes e smooth up to both walls. Thus u belongs to H2 intersect H1_0 on Omega_0. Changing variables in the weak energy equation, or using the chain rule and Piola divergence identity, yields

    grad_x e(Fy)=DF(y)^-T grad_y u,
    A_Fu=-J^-1 div(J DF^-1DF^-T grad u)=k^2u.           (4.1)

The transformed self-adjoint measure would be Jdy; it is not the ordinary L2 measure used for Pi_0 and R_0. Only A_0 is used spectrally.

Let D=I+E with ||E||op<=delta<=1/2. Every singular value is in [1-delta,1+delta], ||D^-1||<=2, and J>0, so 1/8<=J<=27/8. The endpoint determinant bounds give

    |J-1|<=max((1+delta)^3-1,1-(1-delta)^3)
                         <=(19/4)delta<=5delta.

Also ||D^-1-I||<=2delta, and hence ||B_F-I||op<=6delta. Since the C4 norm bounds each derivative partial_i D by delta,

    partial_i D^-1=-D^-1(partial_i D)D^-1,
    ||partial_i B_F||op<=16delta,
    partial_i log J=tr(D^-1 partial_i D),
    |grad log J|<=6sqrt(3)delta.

The vector b in the statement is div B_F+B_F grad log J. Summing its three derivative-row vectors gives |div B_F|<=48delta; ||B_F||op<=4. Therefore

    ||B_F-I||F+|b| <=[48+30sqrt(3)]delta<128delta.       (4.2)

Expanding A_F shows

    (A_0-A_F)u=(B_F-I):D2u+b dot grad u.

Pointwise matrix Cauchy–Schwarz, followed by the H2 norm, proves the claimed operator bound d_A. Finally

    ||T_F-I||op<=J||B_F-I||op+|J-1|
                   <=[(27/8)6+5]delta<26delta.          (4.3)

Set f=(A_0-A_F)u=(A_0-k^2)u. For every z in the FULL E_0, ordinary self-adjointness of A_0 gives (f,z)=(u,(A_0-k^2)z)=0. The fixed spectral expansion from Lemma 1 therefore gives exactly

    u=Pi_0u+R_0(A_0-A_F)u.                            (4.4)

This is valid for each actual u regardless of how any eigenvalue or multiplicity moved. Apply (1.3) to A_0u=k^2u+(A_0-A_F)u. Absorbing C_ell d_A||u||H2 when C_ell d_A<=1/2 gives

    ||u||H2<=2C_ell(1+k^2)||u||2=C_reg||u||2.           (4.5)

Only coefficients through the second spatial derivative of F enter this estimate; the stipulated C4 bound is a sufficient common norm for this and the later construction. QED.

# Lemma 5. Both full source errors, including true normals, area and trace orders

## statement

For each same actual e and u as above, the complete source identity and (S) in STATEMENT.md hold. The displayed epsilon_src(F) is a direct kernel/coefficient bound and is at most C_src delta when delta<=delta_geom and the regularity absorption holds.

## proof

On either reference wall u has zero trace. Its tangential gradient trace vanishes, so grad u=nu_0 partial_nu0 u there, in H1/2 trace sense. The outward material unit normal and physical surface measure transform by

    nu_F(Fy)=D^-T nu_0/|D^-T nu_0|,
    dS_F=J|D^-T nu_0|dS_0,
    (partial_nuF e)(Fy)=|D^-T nu_0| partial_nu0 u.

Consequently, on BOTH walls of the SAME e,

    (partial_nuF e)(Fy)dS_F
       =J|D^-T nu_0|^2 partial_nu0 u dS_0.             (5.1)

It is essential that the unit-normal factor and the area factor both occur. At the outer wall the product is a_F=nu_+^0 dot T_F nu_+^0. Equations (4.3) and the preceding singular-value bounds give

    |a_F-1|<=26delta, |a_F|<=J||B_F||op<=27/2<14.      (5.2)

The formula in the statement for G_F follows by changing variables in the FULL outer single layer; for u=e composed with F it is exactly g_e^F on B. At the inner wall the same formula holds with the inner material normal and inner source q_e, not a separately prescribed density. The shell representation (3.2), now on the actual domain, continues to couple them with signs q_e delta_- -r_e delta_+.

The reference G_0 is a well-defined map on ALL H2 intersect H1_0, not merely E_0. Insert (4.4) into it, and use Lemma 3 on Pi_0u to obtain the exact identity

    ell_0(g_e^F)
      =ell_0((G_F-G_0)u)+ell_0(G_0R_0(A_0-A_F)u).      (5.3)

The two displayed terms are retained in full. The first is the entire kernel/normal/area change; the second is the entire residual of the reference equation. No claim K_0(E_F) subset E_F, no compression of an actual K, and no deletion of a double-layer defect is involved. The exact single-layer representation computes the whole new error by another route.

Let r_test=dist(x0,Gamma_+^0). On T_test one has |z-x0|>=r_test-delta_geom>=r_test/2>0. This compact tube is separated from the only singularity of every term in (3.5). Thus M0,M1 are finite maxima of fixed, explicitly differentiated kernels of orders at most 4m and 4m+1. Differentiation under the layer integral is justified by this separation and the L2 normal trace on the compact wall. In particular it does not require differentiating a normal density 4m times.

Cauchy–Schwarz on the full wall and the fixed trace estimate in (1.3) give

    |ell_0((G_F-G_0)u)|
       <=C_tr||Psi(F.)a_F-Psi||L2(Gamma+0)||u||H2,
    |ell_0(G_0R_0(A_0-A_F)u)|
       <=C_tr||Psi||L2(Gamma+0) C_R d_A(F)||u||H2.      (5.4)

The normal trace used in each line is H1/2, included continuously in L2; for the second line R_0 maps L2 into H2. These are precisely the trace orders being used. Equations (4.5) and (5.4) prove the formula for epsilon_src(F) and the first inequality (S).

For its fixed linear upper bound, each segment y+s(Fy-y), 0<=s<=1, lies in T_test whenever delta<=delta_geom. Hence

    |Psi(Fy)a_F(y)-Psi(y)|
      <=|a_F| |Psi(Fy)-Psi(y)|+|a_F-1||Psi(y)|
      <=[14M1+26M0]delta.

Also ||Psi||L2(Gamma+0)<=sqrt(S0)M0 and d_A<=128delta. Combining these inequalities with (5.4) proves exactly C_src in STATEMENT.md. All constants depend on the fixed complete reference data, the separated kernel and the chosen norm. The assertion applies to every actual eigenfunction, including a nonradiating one; it has not replaced its full shell norm by a far-field norm. QED.

# Lemma 6. Independent original-plane response and the strict paid certificate

## statement

The actual sound-soft field obeys (P) independently of a same-data assertion. For delta<=delta_*, equations (S) and (P) give epsilon_src(F)A_*(F)<=1/2. Under this strict inequality no full source g_e^F can equal the original p on D_+^F, and the two actual full complex far fields differ.

## proof

Because a global diffeomorphism F fixes S_R pointwise, it maps B_R(c) onto itself: the compact image of its closed ball is the bounded side of the same separating sphere. Thus it maps O_0 exactly to the actual truncated fluid O_F=B_R(c) minus closure D_-^F. It is identity on a whole sphere collar, so the outer measure, normal and full outgoing DtN do not change.

The actual TOTAL field satisfies partial_R U-Lambda_out U=(partial_R-Lambda_out)p on S_R. This follows from applying Lambda_out to its outgoing part U-p, not to its total field as though that were outgoing. Pulling the actual weak equation back to O_0 therefore gives

    a_F(w,v)=F_p(v),
    a_F(w,v)=integral_O0 [T_F grad w dot grad conjugate(v)-k^2 Jw conjugate(v)]
                                   -<Lambda_out Tr_Rw,Tr_Rv>,
    F_p(v)=<(partial_R-Lambda_out)p,Tr_Rv>.             (6.1)

We use mathcal B_F for this weak operator and T_F for the tensor. By (4.3) and |J-1|<=5delta,

    ||mathcal B_F-mathcal B_0||V->V'
                         <=(26+5k^2)delta=C_ext delta. (6.2)

The operator bound follows by applying Cauchy–Schwarz separately to the gradient and mass products and the full H1 norms; the stated sum is a safe upper bound.

The prescribed plane has |p|=1, |partial_Rp|<=k, and |grad_tangent p|<=k on S_R. The chosen surface spectral norms have H1 norm squared equal to integral(|p|^2+|grad_tangent p|^2), H1/2<=H1, and H-1/2<=L2. Lemma 2 and the trace bound give

    ||F_p||V'<=C_S[||partial_Rp||H-1/2+C_Lambda||p||H1/2]
               <=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)]=L_p. (6.3)

This is the full original-plane load, not additional measured data. It keeps its actual phase, amplitude and every harmonic. No unknown actual response norm is present in L_p.

Let theta=M_ext C_ext delta<1. Factoring mathcal B_F through mathcal B_0 and summing the norm-convergent Neumann series gives

    ||mathcal B_F^-1||V'->V<=M_ext/(1-theta).

This proves (P) from (6.1)–(6.3). It also constructs the physical solution if existence was not presumed: push the weak solution to O_F and attach, outside S_R, p plus the outgoing extension (2.4) of its trace minus p. Equation (6.1) matches the conormal, so the joined field solves Helmholtz weakly, has zero whole inner trace, and is p plus an outgoing field. Local regularity makes it the ordinary smooth fluid solution. The exterior uniqueness in Lemma 2 identifies it with U_-^F[p]. For D_+^F, existence instead follows by applying the general smooth-obstacle argument of Lemma 2 directly on B_R(c) minus closure D_+^F: the coercive shift, compact mass term and homogeneous injectivity give its own fixed-domain inverse. This uses smoothness and connectedness of that own exterior, not the inner-obstacle Neumann threshold. No outer-obstacle inverse norm or response bound is inherited from M_ext, and none is needed here. Both existence arguments are independent of any comparison between the two far fields.

We spell out the full physical/source chain with its signs. For a smooth nested pair, equal complete far fields imply equality of the two total fields in G_+^F: their outgoing difference has zero far field, so Lemma 2 gives zero outside a sphere and continuation gives zero throughout that connected exterior. The smaller-obstacle field is smooth across Gamma_+^F within its own fluid. Hence e=U_-^F[p]|Omega_F has zero trace on Gamma_+^F as well as Gamma_-^F, and is in the entire E_F. Its inner normal q_e is the actual inner-obstacle normal.

Extend U_-^F by zero into its material. Integration by parts gives (Delta+k^2)U^0=q_e delta_Gamma-F. Thus U^0-p+S_-^F q_e is globally homogeneous and outgoing and is zero by Lemma 2. Consequently

    U_-^F=p-S_-^F q_e in G_-^F,
    S_-^F q_e=p in D_-^F.                             (6.4)

Applying (3.2) on the actual shell to this same e shows S_+^F r_e=S_-^F q_e in D_-^F. The single layer S_+^F r_e and p are both homogeneous Helmholtz solutions on the connected D_+^F. They agree on its open subset D_-^F and hence throughout D_+^F. Therefore equal actual far fields imply g_e^F=p with the actual shell field e; no equality was asserted on an unrelated bounded common-exterior component.

Conversely, suppose any e in E_F has g_e^F=p on D_+^F. The full shell identity then makes p-S_-^Fq_e equal e on Omega_F, with zero inner trace. On the whole G_-^F it is p plus an outgoing homogeneous field, so uniqueness identifies it with U_-^F[p]. This is why (P) applies to a hypothetical matching source even when e was originally described as a shell vector. Its zero outer trace also makes the restriction to G_+^F the outer-obstacle solution. This retains the complete shell, both correlated conormals and all outgoing components.

In either direction a matching source would give

    1=|ell_0(p)|=|ell_0(g_e^F)|
      <=epsilon_src(F)||e composed with F||L2(Omega_0)
      <=epsilon_src(F)A_*(F).                         (6.5)

All four entries in the definition of delta_* are strictly positive and finite: delta_geom is positive by separation, C_ell is explicit and positive, C_ext>0, M_ext is a positive finite inverse norm, and C_hat,L_hat are finite and at least one. For delta<=delta_* we have C_ell d_A<=1/2, theta<=1/2, and

    epsilon_src(F)A_*(F)
       <=C_src delta [2M_ext L_p]
       <=(C_src L_p)/(2C_hat L_hat)<=1/2<1.            (6.6)

This contradicts (6.5). There is no circular definition of a desired separation in delta_*. The number is a proved positive symbolic threshold, not a numerical lower bound for a measured far-field difference. QED.

# Lemma 7. An exact nonconfocal, at-least-threefold resonant family in the paid range

## statement

The concentric reference with the explicit choice c=0, alpha_1=alpha_2=alpha_3=0, s_-=rho^2, s_+=4rho^2, the cutoffs, eigenvalue calibration a(t), maps F_t and t_*>0 defined in STATEMENT.md have all the asserted geometric, spectral and quantitative properties. In particular the SAME actual nonconfocal shells have dim_C E_Ft>=3 and epsilon_src(F_t)A_*(F_t)<=1/4 for every 0<|t|<=t_*.

## proof

Let R_j be coordinate reflection j, acting on functions by composition. On the unit annulus A={1<|x|<2}, the commuting reflections are unitary involutions for both the L2 inner product and the Dirichlet energy. The orthogonal projection onto functions odd in coordinate i and even in the other two is

    P_i=2^-3(I-R_i) product_(j!=i)(I+R_j).             (7.1)

Its range X_i in H1_0(A) is closed and nonzero, as is seen from x_i times a nonzero smooth radial bump supported in the annulus. The ranges for different i are L2 orthogonal. The first Rayleigh infimum mu on X_1 is positive by Poincare and finite by this test. A normalized minimizing sequence is H1_0 bounded, has a weak H1_0 subsequence and a strongly convergent L2 subsequence by Lemma 1, and its nonzero limit lies in X_1. Weak lower semicontinuity yields a minimizer. Taking real and imaginary variations gives its restricted weak eigen-equation. Because (7.1) is self-adjoint for both forms,

    integral grad u grad conjugate(v)=integral grad u grad conjugate(P_i v),
    integral u conjugate(v)=integral u conjugate(P_i v)

for u in X_i. The restricted equation therefore holds against EVERY v in H1_0(A). Thus the minimizer is an actual full-domain weak eigenfunction, smooth by Lemma 1. Coordinate permutations carry the three spaces and their energies onto one another, so their minimum eigenvalues are equal. Their nonzero minimizers are independent. Scaling A by rho=sqrt(mu)/k gives the actual reference Omega_0={rho<|x|<2rho}, with first parity eigenvalue k^2 and dim_C E_0>=3. Other eigenfunctions of E_0 are not excluded or replaced by these three witnesses.

At this point fix the special reference parameters c=0, alpha_1=alpha_2=alpha_3=0, s_-=rho^2 and s_+=4rho^2. They give exactly these two balls and satisfy s_-+alpha_i=rho^2>0. This is an explicit choice of the parameters defining K_0, in addition to choosing the geometry. The general confocal parameters of Lemma 3 remain unrestricted as stated there.

We can identify this particular reference kernel COMPLETELY, rather than just exhibit three modes. In dimensionless radii 1<r<2, expand in the complete spherical harmonics established in Lemma 2 and write v_lm(r)=r u_lm(r). Parseval and integration by parts give the orthogonal direct sum of radial forms

    integral_1^2 [|v'|^2+l(l+1)|v|^2/r^2]dr,
    ||u||L2(A)^2=sum_(l,m) integral_1^2 |v_lm|^2dr,
    v_lm(1)=v_lm(2)=0.                               (7.1a)

Finite angular sums are dense in the form domain by these nonnegative energy sums. Each radial operator T_l=-d^2/dr^2+l(l+1)/r^2 has the complete compact-resolvent Dirichlet spectrum from Lemma 1's one-dimensional argument. Taking their direct sum gives the full annular spectrum: projecting any eigenfunction onto a harmonic yields the radial equation, and conversely every radial eigenfunction times its harmonic is a full annular eigenfunction. Denote these radial eigenvalues by nu_l,n. The complete sine basis for the interval Dirichlet operator and min–max imply

    n^2pi^2+l(l+1)/4<=nu_l,n<=n^2pi^2+l(l+1).         (7.1b)

For fixed l the radial ground eigenvalue is simple: the Wronskian of two solutions at the same eigenvalue is constant and zero at the left Dirichlet endpoint, and ODE uniqueness with the left initial derivative makes the solutions proportional. There is no l=0 component in X_1. For l>=1 the radial form is at least the l=1 form; its ground state times omega_1 lies in X_1. Hence mu=nu_1,1 and pi^2+1/2<=mu<=pi^2+2. For l>=2, comparison of forms on the same interval yields

    nu_l,1>=mu+[l(l+1)-2]/4>=mu+1.

For l=0,nu_0,1=pi^2 is at least 1/2 below mu; every radial level n>=2 is at least 4pi^2, hence at least 3pi^2-2>1/2 above mu. These comparisons cover EVERY angular degree and radial index. The only full eigenfunctions at mu are consequently the three l=1 harmonics times the simple first radial eigenfunction. After scaling, the entire E_0 has exactly dimension three. With the explicit zero alpha_i above, K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2 acts as -2I there, and

    P_0(z)=(z+2)^3, Q_0=partial_v^6(K_0+2)^3,
    gamma=-720k^6, g0>=1/(2rho^2),
    C_R<=C_ell[1+2rho^2(1+k^2)].                      (7.1c)

One may conservatively use the last displayed upper bound as C_R and recompute the source budget and thresholds. This strengthens the definition and finiteness of the fixed reference constants; it introduces no moving spectral denominator. The subsequent actual kernels are still treated in full, with only a lower bound of three on their dimension.

The same choice fixes every source-test constant: since x0=0 and p(0)=1, ell_0(h)=-[partial_v^6(K_0+2)^3h](0)/(720k^6) and Psi(z)=-[partial_v^6(K_0+2)^3Phi_k(.-z)](0)/(720k^6). Take M0,M1 from this Psi on the fixed separated T_test, then use those values in epsilon_src,C_src,C_hat,delta_* and t_* exactly as in the statement. Q_0 has order at most 12 and the kernel estimates use at most 13 derivatives; their finiteness follows from the same positive separation. All geometric, Dirichlet spectral and exterior constants have their original fixed-domain definitions. Nothing here identifies the kernel constants for a different, unspecified common shift of the alpha_i.

The smooth step H in the statement is constant on each side of [0,1], with all matching derivatives. The two cutoffs have the precise properties

    support tau subset [3rho/4,5rho/4],
    tau=1 on [7rho/8,9rho/8],
    psi=1 on [3rho/4,9rho/4],
    psi=0 for r<=rho/2 and r>=3rho.

Endpoint vanishing to all orders makes V_0,W,Z smooth on all R3, with V_0=0 near zero. Their C4 norms are finite, and psi=1 on support V_0 implies Z=V_0. The fixed cubic polynomial f on the sphere has minimum -4/15 (at equal squared coordinates) and maximum 2/5 (on coordinate axes). It is invariant under every signed coordinate permutation and is nonconstant. Consequently V_0(gx)=gV_0(x) for each such orthogonal g.

For eta=L_1|t|<=1/4, the map H_t=id+tV_0 is a global diffeomorphism. Its displacement has Lipschitz constant at most eta<1, and for each y the equation x=y-tV_0(x) has a unique solution by the contraction theorem on R3. Its inverse is smooth by the inverse function theorem, and its determinant is positive because I+s tDV_0 is invertible for every 0<=s<=1. It fixes the outer sphere r=2rho and sends the inner sphere to r=rho+t f(omega). It commutes with the whole signed-permutation group, so composition by H_t bijects each reference parity space with the corresponding actual parity space on Omega_t=H_t(Omega_0).

The Jacobian of H_t is between (1-eta)^3 and (1+eta)^3, and the singular values of DH_t^-T are between (1+eta)^-1 and (1-eta)^-1. For every nonzero u in the entire reference parity space, its actual Rayleigh quotient therefore lies between

    [(1-eta)^3/(1+eta)^5] R_0(u)
             and [(1+eta)^3/(1-eta)^5] R_0(u).          (7.2)

This includes the weighted L2 denominator as well as the energy numerator. Taking the infimum over the bijected parity spaces yields the exact two-sided lambda_1(t)/k^2 inequality in STATEMENT.md. No eigenfunction is selected by analytic perturbation, and no moving spectral gap is introduced.

For a(t)=sqrt(lambda_1(t))/k, taking logarithms in (7.2) and using log(1+eta)<=eta and -log(1-eta)<=eta/(1-eta), with eta<=1/4, gives

    -9eta/2<=log a(t)<=5eta.

In particular a(t)<4, a(t)>0, |a(t)-1|<=20eta, and |a(t)^2-1|<=100eta. For the upper difference use e^s-1<=s e^s and e^(5/4)<4; for the lower use 1-e^-s<=s. These are fixed quantitative bounds, not an unquantified continuity assertion.

The same reflection projections as (7.1) apply to Omega_t because its full domain is group-invariant. Compactness gives a lowest minimizer in each of its three parity spaces; the projection argument promotes each to a full eigenfunction. Coordinate permutations give their common eigenvalue lambda_1(t), and parity gives their mutual L2 orthogonality. On a(t)Omega_t the three fields z(x/a(t)) are full eigenfunctions with eigenvalue lambda_1(t)/a(t)^2=k^2. Thus the physical fixed k has complex multiplicity at least three. Accidental extra degeneracies only increase the full kernel, which remains included in the source estimate.

Now consider the single map F_t in the statement. On a whole neighborhood of closure Omega_0 one has psi=1, so F_t=a(t)H_t. Near closure B_(rho/4) and near S_(4rho) it is identity. The quantitative bounds just proved give

    ||F_t-id||C4
      <=|a(t)-1|||W||C4+a(t)|t|||Z||C4
      <=[20L_1||W||C4+4||Z||C4]|t|<=C_F|t|.           (7.3)

Since t_*<=delta_*/(2C_F), every 0<|t|<=t_* has ||F_t-id||C4<=delta_*/2<=1/4. The same global contraction and derivative-path argument proves F_t is an orientation-preserving C-infinity diffeomorphism. Its spatial smoothness uses only that a(t) is a finite scalar for this fixed t; no differentiability in t is required. Equation (7.3) also proves a(t)->1 and F_t->id quantitatively as t->0.

Because F_t=a(t)H_t on the whole reference shell, its image is exactly the triple-resonant shell a(t)Omega_t. Its two material solids are precisely the radial solids in STATEMENT.md: a smooth global diffeomorphism sends the inner and outer spherical boundaries to the displayed star-shaped boundaries and sends their bounded sides to their bounded sides. Positivity and strict nesting follow explicitly from |t|<=rho/4 and -4/15<=f<=2/5. Such radial solids are nonempty, path-connected, have complete embedded connected C-infinity one-sided boundaries and connected exteriors. Their full shell is connected and retained.

If the inner wall at t!=0 were an ellipsoid, its invariance under every signed coordinate permutation would force its unique center (equivalently its centroid) to be zero. Write its positive-definite quadratic matrix as A. The sign reflections force the off-diagonal entries of A to be zero; permutations force its diagonal entries equal. Thus it would be a sphere. Its actual radius a(t)[rho+t f(omega)] is nonconstant, a contradiction. It is not an ellipsoid in any translated or rotated frame. In particular this pair is genuinely nonconfocal; multiplying by a(t) cannot remove the nonconstant radial part.

Finally, for these SAME domains Lemmas 4–6 apply with delta<=delta_*/2, giving

    epsilon_src(F_t)A_*(F_t)
       <=2C_src M_ext L_p(delta_*/2)<=1/4<1.           (7.4)

The interval (0,t_*] is nonempty because rho,L_1,C_F and every constant in delta_* are finite and positive where required. This proves payment on actual nonzero parameters at at least triple resonance. The calibration defines a geometry family; it does not change k,d,p for a given physical comparison or match any two scattering data by parameter adjustment. QED.

# Main scoped certificate theorem

## statement

<!-- BEGIN COMPLETE MATHEMATICAL STATEMENT -->
# C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong; no subtheorem acceptance is inherited from that return. RH_MODE=RETHLAS_ONLY. No numerical evaluation or Lean formalization is claimed.

## Fixed physical and reference data

Fix k>0, d in S2, and exactly p(x)=exp(ik d dot x), with coefficient one. Let c be a center and use any orthonormal frame for y=x-c. Fix real alpha_1,alpha_2,alpha_3 and s_-<s_+ with s_-+alpha_i>0. Define the complete reference solids and shell by

    D_s^0={sum_i y_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0, D_+^0=D_(s_+)^0,
    Omega_0=D_+^0 minus closure(D_-^0), Gamma_+^0=boundary D_+^0.

Choose a nonempty ball B with closure B contained in D_-^0, x0 in B, and R with closure D_+^0 contained in B_R(c). Put O_0=B_R(c) minus closure D_-^0. All normal derivatives on material walls point from the corresponding material into its fluid; the shell's inner outward normal is the negative of the inner material normal.

Let A_0=-Delta on L2(Omega_0;C), with domain H2 intersect H1_0, and retain its ENTIRE eigenspace E_0=ker(A_0-k^2), including all multiplicities. Set m=dim_C E_0, Pi_0 its ordinary L2 orthogonal projection, and

    K_0=sum_(i<j)(y_i partial_j-y_j partial_i)^2+sum_i alpha_i partial_i^2,
    P_0(z)=det(zI-K_0|E_0),
    Q_0=partial_v^(2m)P_0(K_0), gamma=(2m)!(-k^2)^m,
    ell_0(f)=(Q_0 f)(x0)/(gamma p(x0)),

where v is any fixed real unit vector perpendicular to d. If m=0, P_0=Q_0=1 and gamma=1. The complete reference intertwining and the exact identities ell_0(p)=1 and ell_0(G_0E_0)=0 are included in the proof; separation itself is not assumed.

## Fixed constants with specified norms

For functions on Omega_0 use ||u||H2^2=||u||L2^2+||grad u||L2^2+||D2u||L2,Frobenius^2. For a vector field use ||W||C4=max_(0<=j<=4) sup_R3 ||D^j W||, with Euclidean multilinear operator norms. Surface Sobolev norms on S_R are defined using S_R-orthonormal spherical harmonics by weights [1+l(l+1)/R^2]^s in the squared H^s norm.

Choose any fixed smooth vector field N on closure Omega_0 equal to its outward unit normal on BOTH boundary components. Put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h=||H_boundaryOmega0||infty,
    Cg=2h d_N+4h^2 n^2,
    C_ell=sqrt((5+Cg)/2), C_tr=sqrt(d_N+2n),
    g0=dist(k^2,spectrum(A_0) minus {k^2})>0,
    C_R=C_ell[1+(1+k^2)/g0], C_reg=2C_ell(1+k^2).

Here H is the trace of the shape operator D_tangent nu. Such N exists by disjoint smooth normal collars. The proof establishes the stated elliptic and trace estimates, compact resolvent, g0>0 and ||R_0||L2->H2<=C_R for R_0=(A_0-k^2)^(-1)(I-Pi_0). The only shell spectral gap in these constants is the FIXED reference gap g0.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta_0. Set

    delta_geom=min(1/2,dist(x0,Gamma_+^0)/2),
    Psi(z)=ell_0[Phi_k(.-z)],
    T_test={z:dist(z,Gamma_+^0)<=delta_geom},
    M0=max_T_test |Psi|, M1=max_T_test |grad Psi|,
    S0=area(Gamma_+^0),
    C_src=C_reg C_tr sqrt(S0)[14M1+26M0+128M0 C_R].

These are finite maxima of the explicitly defined fixed kernel. Q_0 has order at most 4m, so at most 4m+1 derivatives of the separated fundamental solution occur. No boundary trace of order 4m is required.

Let V={w in H1(O_0):Tr_Gamma-0 w=0}, with its full H1 norm, and V' its anti-dual. On S_R use the COMPLETE outgoing DtN

    Lambda_out Y_lm=mu_l Y_lm,
    mu_l=k h_l^(1)'(kR)/h_l^(1)(kR), l=0,1,2,...,

without truncating any l or m. Define mathcal B_0:V->V' by

    <mathcal B_0 w,v>=integral_O0 (grad w dot grad conjugate(v)-k^2 w conjugate(v))
                                -<Lambda_out Tr_Rw,Tr_Rv>.

The proof establishes that it is invertible for every k>0 and that

    M_ext=||mathcal B_0^(-1)||V'->V<infinity.

Define the fixed finite trace norm C_S=||Tr_R||V->H1/2(S_R), and put

    C_Lambda=1+1/R+k,
    L_p=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)],
    C_ext=26+5k^2,
    C_hat=max(1,C_src), L_hat=max(1,L_p),
    delta_* = min(delta_geom, 1/(256C_ell),
                  1/(2M_ext C_ext), 1/(4C_hat M_ext L_hat)) >0.

All these quantities are fixed reference data with definitions and finiteness proofs. None contains the desired plane-source distance, any unknown actual-field norm, or any moving internal spectral gap. They are symbolic constants, not evaluated numerical certificates.

## The full source and actual-plane estimates

Let F be an orientation-preserving C-infinity global diffeomorphism, identity on neighborhoods of closure B and S_R, and suppose delta=||F-id||C4<=delta_*. Define D_±^F=F(D_±^0), Omega_F=F(Omega_0), and the ENTIRE complex Dirichlet eigenspace

    E_F={e in H1_0(Omega_F;C):(Delta+k^2)e=0 weakly}.

For e in E_F let u=e composed with F, q_e=partial_nu_-F e and r_e=partial_nu_+F e. These are the two correlated normals of the same complete shell field. Define g_e^F=S_+^F r_e on D_+^F using the full physical single layer with kernel Phi_k.

Write D=DF, J=det D, B_F=D^-1D^-T, T_F=J B_F, and

    A_F=-J^-1 div(T_F grad),
    b_j=J^-1 sum_i partial_i(J(B_F)_ij),
    d_A(F)=||B_F-I||Linf,Frobenius+||b||Linf,Euclidean,
    a_F=nu_+^0 dot T_F nu_+^0 on Gamma_+^0,
    G_Fw(x)=integral_Gamma+0 Phi_k(x-Fy)a_F(y)partial_nu+0 w(y)dS_y,
    epsilon_src(F)=C_reg C_tr [||Psi(F.)a_F-Psi||L2(Gamma+0)
                              +||Psi||L2(Gamma+0)C_R d_A(F)].

Then, for EVERY e in E_F, without any constancy of dim E_F,

    u=Pi_0u+R_0(A_0-A_F)u,
    ell_0(g_e^F)=ell_0((G_F-G_0)u)+ell_0(G_0 R_0(A_0-A_F)u),
    |ell_0(g_e^F)|<=epsilon_src(F)||u||L2(Omega_0),
    epsilon_src(F)<=C_src delta.                         (S)

The identical normal/area pullback formula holds at the inner wall as well. A_F is not claimed to be self-adjoint in unweighted L2.

Independently of any same-data hypothesis, the actual total sound-soft solution U_-^F[p] for the original p satisfies

    ||U_-^F[p] composed with F||L2(Omega_0)
       <=A_*(F):=M_ext L_p/(1-M_ext C_ext delta).           (P)

The weak load used to obtain (P) is the full nonhomogeneous (partial_R-Lambda_out)p on S_R. In particular, every such F has

    epsilon_src(F) A_*(F)<=1/2<1.                         (C)

Therefore no e in E_F has g_e^F=p on D_+^F, and the two actual sound-soft obstacles D_-^F,D_+^F have different COMPLETE COMPLEX far fields for this same original coefficient-one plane. Every outgoing mode, shell mode, possible nonradiating component, and the full fluid shell is retained.

## An actual nonconfocal family paying the threshold at multiplicity at least three

Let mu be the minimum Dirichlet Rayleigh quotient on {1<|x|<2} among functions odd in x1 and even in x2,x3, and put rho=sqrt(mu)/k. For this special family explicitly choose the confocal parameters

    c=0, alpha_1=alpha_2=alpha_3=0,
    s_-=rho^2, s_+=4rho^2.

Use this normalized actual reference D_-^0=B_rho, D_+^0=B_(2rho), B=B_(rho/4), x0=0, R=4rho in all definitions above. Thus K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2; this identity uses the stated zero alpha_i, not the balls alone. In this particular reference the FULL kernel is exactly three-dimensional: the complete angular/radial spectral comparison in the proof gives

    pi^2+1/2<=mu<=pi^2+2,
    E_0=span of the l=1 first radial mode times its three angular harmonics,
    K_0|E_0=-2I, P_0(z)=(z+2)^3,
    Q_0=partial_v^6(K_0+2)^3, gamma=-720k^6,
    g0>=1/(2rho^2), C_R<=C_ell[1+2rho^2(1+k^2)].

Thus there is no uncounted reference resonance. The latter explicit larger bound for C_R may replace C_R throughout the source and threshold formulas, with all downstream constants computed using that replacement. The ACTUAL deformed kernels below still retain every mode and are asserted to have dimension at least three, without assuming equality.

Every special-family source kernel and threshold uses this same normalized Q_0. In particular p(0)=1 and

    ell_0(h)=-[partial_v^6(K_0+2)^3 h](0)/(720k^6),
    Psi(z)=-[partial_v^6(K_0+2)^3 Phi_k(.-z)](0)/(720k^6).

The special M0,M1 are the maxima of this Psi and its z-gradient on the stated T_test; epsilon_src,C_src,C_hat,delta_* and t_* use those maxima and this reference throughout. No constants from an unspecified shifted confocal parameter choice are imported. The general confocal assertion above retains its original arbitrary alpha_i and characteristic-polynomial definition.

Let b(s)=exp(-1/s) for s>0 and zero otherwise, and H(s)=b(s)/(b(s)+b(1-s)). Define

    tau(r)=H((r-3rho/4)/(rho/8))H((5rho/4-r)/(rho/8)),
    psi(r)=H((r-rho/2)/(rho/4))H((3rho-r)/(3rho/4)),
    f(omega)=omega_1^4+omega_2^4+omega_3^4-3/5,
    V_0(x)=tau(|x|)f(x/|x|)x/|x|, with V_0=0 near 0,
    W(x)=psi(|x|)x, Z(x)=psi(|x|)V_0(x)=V_0(x),
    L_1=max(1,||DV_0||infty),
    C_F=max(1,20L_1||W||C4+4||Z||C4).

For |t|L_1<=1/4 let H_t=id+tV_0. On Omega_t=H_t(Omega_0), let lambda_1(t) be the minimum eigenvalue in the same parity subspace, and set a(t)=sqrt(lambda_1(t))/k. Put

    F_t=id+(a(t)-1)W+a(t)tZ,
    t_* = min(rho/4, 1/(4L_1), delta_*/(2C_F)) >0.

For EVERY 0<|t|<=t_* these are smooth global diffeomorphisms with the required protected regions and

    ||F_t-id||C4<=C_F|t|<=delta_*/2.

Their actual solids have boundaries

    r=a(t)[rho+t f(omega)],   r=2a(t)rho,

are strictly nested, have connected smooth complete walls and connected own exteriors, and are NOT a confocal ellipsoid pair. Their full shell eigenspace at the original fixed k^2 has complex dimension at least three. With eta=L_1|t|,

    (1-eta)^3/(1+eta)^5 <=lambda_1(t)/k^2
                               <=(1+eta)^3/(1-eta)^5,
    exp(-9eta/2)<=a(t)<=exp(5eta)<4,
    |a(t)-1|<=20eta, |lambda_1(t)/k^2-1|<=100eta.

No spectral simplicity or differentiability in t is required. Every fixed actual domain is spatially C-infinity. For these SAME triple-resonant domains, (S), (P) and the stronger payment epsilon_src(F_t)A_*(F_t)<=1/4 hold. Their two actual original-plane far fields are consequently different.

## Scope

This theorem concerns the displayed quantitative neighborhood and family. It does not prove arbitrary nested N or general CB, does not remove any modes, and does not propagate the local inequality along an unproved same-data path. Basic perturbation theory, qualitative openness, the C136 reference annihilator and prior confocal exclusions are reused. No worldwide or whole-library novelty is asserted. The remaining general arrow is full-source separation for arbitrary original geometries outside this paid neighborhood.

<!-- END COMPLETE MATHEMATICAL STATEMENT -->

## proof

Lemma 1 proves the fixed regularity, trace and full-spectrum constants. Lemma 2 proves the full outgoing operator, reference exterior inverse and continuation/Rellich facts. Lemma 3 constructs the reference annihilator from the whole kernel and computes its nonzero action on the original plane. Lemmas 4–5 give the exact double error and its explicit fixed coefficient/kernel budget. Lemma 6 supplies the independent nonhomogeneous actual-plane response, physical bridge and paid delta_*; Lemma 7 pays it on the specified nonconfocal at-least-threefold resonant family with an explicit t_*>0. Every denominator is a fixed, proved finite reference constant or the already bounded Neumann margin. This proves the stated local theorem.

## Scope limitation and exactly one first open arrow

The first open general arrow is: for an arbitrary original admissible strictly nested pair outside this paid neighborhood, prove that no e in its entire Dirichlet shell kernel has S_+partial_nu+e=p throughout D_+. No claimed path transports the present local certificate to that arbitrary geometry. General N/CB remain open. This is distinct from the evidence gate: the present complete local candidate still requires an independently bound actual verification return.

## Reproduction

Use the definitions in STATEMENT.md. Recompute (1.1)–(1.3) by integration by parts; (2.1)–(2.3) by the radial ODE and coefficient recurrence; (3.1) by the defining quadrics; (4.2)–(4.3) from DF and its first derivatives; (5.1) from the normal and area transformations; (5.3) from the fixed spectral expansion; (6.1) from the full total-field boundary equation; and (7.2) from the complete weighted Rayleigh quotient. No floating-point scattering, optimization, scan, hidden finite-mode truncation, external model agreement or formal axiom is a premise. No computational theorem certificate is claimed; the displayed all-parameter derivations are the mathematical evidence.

<!-- END EXACT SOURCE sources/forward/sources/C137/C137_PROOF_PACKET_002.md -->

## Exact historical source: sources/forward/sources/C137/C137_ACTUAL_RESPONSE.json

UTF-8 bytes: 2042; SHA256: f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121.

<!-- BEGIN EXACT SOURCE sources/forward/sources/C137/C137_ACTUAL_RESPONSE.json -->
{"verification_report":{"summary":"The repaired C137 packet002 proof is correct for the complete statement supplied in this run. All seven lemmas and the main theorem were checked in textual order, with independent cross-checks and no acceptance inherited from an earlier packet. Lemma 1 establishes the stated regularity, full Dirichlet spectrum, trace constants and fixed reduced-inverse bound. Lemma 2 retains every outgoing harmonic and correctly proves the DtN bounds, whole-series outgoingness, exterior invertibility and uniqueness. The cited spherical Hankel identities and their real-positive-argument specialization match [DLMF §10.49](https://dlmf.nist.gov/10.49) and [DLMF §10.50](https://dlmf.nist.gov/10.50), checked after the required arXiv-first search. Lemma 3 correctly reconstructs the confocal boundary algebra, correlated-source gluing and whole-kernel annihilator, including ell_0(p)=1. Lemmas 4–5 correctly use the ordinary reference L2 projection, both transformed normal/area factors and both source-error terms; the constants 128, 26 and 14 and the resulting epsilon_src bound are valid. Lemma 6 uses the full nonhomogeneous total-field load to obtain (P) independently of equal data, proves the physical/source implications with consistent signs, and obtains epsilon_src A_*<=1/2. Lemma 7 explicitly fixes alpha_i=0; its complete angular/radial comparison proves reference multiplicity exactly three and g0>=1/(2rho^2). The parity minimizers, calibrated scaling, cutoff diffeomorphisms, nonellipsoid argument and all stated parameter bounds are valid, giving actual multiplicity at least three and epsilon_src(F_t)A_*(F_t)<=1/4 for every stipulated nonzero t. All required constants are fixed and finite, and both thresholds are positive. No critical error or gap was found. The verdict covers the stated quantitative neighborhood and family; it does not extend to arbitrary nested geometries or constitute a numerical or Lean certificate.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
<!-- END EXACT SOURCE sources/forward/sources/C137/C137_ACTUAL_RESPONSE.json -->

## Exact historical source: sources/forward/sources/C137/REQUEST_BINDING.json

UTF-8 bytes: 1066; SHA256: 9a2b464932a75e4988e4e4fee35aeea4601b105afd32d66461325ae6d9c1312c.

<!-- BEGIN EXACT SOURCE sources/forward/sources/C137/REQUEST_BINDING.json -->
{
  "at": "2026-10-15T04:02:41.476538+00:00",
  "endpoint": "http://127.0.0.1:8092/verify",
  "method": "POST",
  "attempt": 1,
  "no_automatic_retry": true,
  "request_bytes": 82959,
  "request_sha256": "f753750a274ed52a9f7ea64bc178407faeb2cafcb43ecbddf3a2ac662c25f4e8",
  "files": [
    {
      "file": "STATEMENT_PACKET_002.md",
      "bytes": 10617,
      "sha256": "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4"
    },
    {
      "file": "PROOF_PACKET_002.md",
      "bytes": 57762,
      "sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38"
    },
    {
      "file": "DEPENDENCIES_PACKET_002.md",
      "bytes": 13611,
      "sha256": "6916a8250edb5eae750db415598632d9221f6a576310c4c15ce26d30530302c5"
    }
  ],
  "independent_native_context": true,
  "not_blind_discovery": true,
  "requested_model_from_installed_service": "gpt-6-astra",
  "requested_reasoning_effort_from_installed_service": "ultra",
  "backend_identity": "UNKNOWN",
  "author_acceptance_not_inherited": true
}

<!-- END EXACT SOURCE sources/forward/sources/C137/REQUEST_BINDING.json -->

## Exact historical source: sources/forward/sources/C137/NATIVE_RETURN_BINDING.json

UTF-8 bytes: 467; SHA256: ce45e53d96c56da68aa58da3d1f1d7e28485a4753b301a6f7adfbb10be2e7b5f.

<!-- BEGIN EXACT SOURCE sources/forward/sources/C137/NATIVE_RETURN_BINDING.json -->
{
  "at": "2026-10-15T04:09:13.438633+00:00",
  "native_run_id": "20261015T040241Z_62bfffa4d9dc",
  "native_verification_bytes": 2084,
  "native_verification_sha256": "99420d6bd71fe07ecd6d3be2f148a02d277c5384d24b09ec807b09adcac0630a",
  "api_response_sha256": "f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121",
  "semantic_match": true,
  "verdict": "correct",
  "scope": "Only the bound immutable packet; no global CB or Lean promotion"
}

<!-- END EXACT SOURCE sources/forward/sources/C137/NATIVE_RETURN_BINDING.json -->

## Exact historical source: sources/forward/sources/C137/FINAL_PACKET_BINDING.json

UTF-8 bytes: 875; SHA256: f907e717ca4b7a4051d874c2aacc3ca8bc5f087e7e054f62ebd1f1dea84879d1.

<!-- BEGIN EXACT SOURCE sources/forward/sources/C137/FINAL_PACKET_BINDING.json -->
{
  "at": "2026-10-15T04:08:37.912918+00:00",
  "files": [
    {
      "file": "STATEMENT_PACKET_002.md",
      "original_sha256": "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4",
      "current_sha256": "62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4",
      "unchanged": true
    },
    {
      "file": "PROOF_PACKET_002.md",
      "original_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38",
      "current_sha256": "143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38",
      "unchanged": true
    },
    {
      "file": "DEPENDENCIES_PACKET_002.md",
      "original_sha256": "6916a8250edb5eae750db415598632d9221f6a576310c4c15ce26d30530302c5",
      "current_sha256": "6916a8250edb5eae750db415598632d9221f6a576310c4c15ce26d30530302c5",
      "unchanged": true
    }
  ]
}

<!-- END EXACT SOURCE sources/forward/sources/C137/FINAL_PACKET_BINDING.json -->

## Exact historical source: sources/consumer/sources/C140/candidate_001/STATEMENT.md

UTF-8 bytes: 2443; SHA256: bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C140/candidate_001/STATEMENT.md -->
# C140 precise candidate statement and scope

RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY.
Status: complete author candidate, awaiting coordinator-owned independent review.

For every k>0, d in S^2, c in R^3 and a_parallel>a_perp>0, let

    E={x: ((x-c).d)^2/a_parallel^2
       + (|x-c|^2-((x-c).d)^2)/a_perp^2 <1}.

Consider the ordinary three-dimensional sound-soft exterior scattering fields
for the same coefficient-one plane p(x)=exp(ik d.x). If D is a nonempty bounded
path-connected open material whose full boundary is compact, embedded,
one-sided C-infinity and connected, and whose own exterior is connected, then

    F_D(.;d,k)=F_E(.;d,k) implies D=E.                     T_pro

The complete complex far field is retained. D has no relative-position,
focal-containment, rotational-symmetry, analyticity, star-shapedness, convexity,
near-reference, nonresonance or simple-spectrum assumption. All k>0 and all
stated semiaxes are included. No additional incidence is introduced.

The author candidate contains these carrying intermediate conclusions:

1. For f=sqrt(a_parallel^2-a_perp^2), q=kf and x0=a_parallel/f, the actual
   complete field continues real analytically to R^3\Sigma, with
   Sigma={c+s d:|s|<=f}. Its separated full sum is jointly holomorphic on
   (C\[-1,1]) x C, with every fixed mixed derivative normally convergent.
   PROOF.md (4.3) supplies its explicit factorial tails.
2. On that common complex domain the exact outgoing amplitude and its sharp
   companion satisfy (4.4). Thus their common zeros obey (4.6),(4.7).
3. Every nonconstant common holomorphic germ through real xi=b>1 has b=x0.
   This includes nonproper projections, infinitely many global sheets,
   ramified local branches, and all ends over the removed segment.
4. The actual arbitrary CB wall yields those germs densely; the own-exterior
   comparison uses G_D\Sigma without assuming Sigma⊂D.

These are author claims to be independently checked, not previously accepted
facts. T_pro is the object proposed for review; this packet is not merely an
intermediate-theorem submission. No independent acceptance is claimed, and no
claim concerning arbitrary pairs of nonprolate obstacles is made.

The exact complete original input data/c140.md is reproduced in the final
theorem statement of PROOF.md, after all auxiliary proofs. Its operational
historical text does not override the user's immutable finite run boundaries.


<!-- END EXACT SOURCE sources/consumer/sources/C140/candidate_001/STATEMENT.md -->

## Exact historical source: sources/consumer/sources/C140/candidate_001/PROOF.md

UTF-8 bytes: 43322; SHA256: 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C140/candidate_001/PROOF.md -->
# C140 — full axial prolate response and compact-segment common-curve rigidity

Complete author candidate for independent review; no independent verdict.
RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Fixed parameters: k>0, f>0, x0>1, q=k f. Here x0 is the task's xi0.

## 1. Angular basis and quantitative tails

Write P(z)=z^2-1, d_l=l(l+1), and L_l(t)=sqrt((2l+1)/2) P_l(t), where
P_l(1)=1. The regular zonal-sphere realization of
A=-((1-t^2)v')'+q^2t^2v on L2(-1,1) has real orthonormal eigenfunctions S_n
and ordered eigenvalues

    d_n <= lambda_n <= d_n+q^2.                            (1.1)

This follows from the restricted compact-form construction in C048_P.md §2:
the Legendre basis diagonalizes the unperturbed form, its form-domain
inclusion in L2 is compact, and the bounded nonnegative potential preserves
this construction. Min-max gives (1.1). The exact imported statements and
bindings are in DEPENDENCIES.md. No special-function asymptotic is a premise.

Let V be multiplication by t^2, with norm <=1. Its real symmetric matrix V_ml
in the L_l basis is zero unless m-l is 0 or ±2. Define

    c_nl=<S_n,L_l>,          N=max(2,ceil(q^2)+2).

### Lemma 1.1 — high and low degree leakage

For n>=N and 1<=j<=floor(n/2),

    ||Proj_{l<=n-2j}S_n||_2 <= (q^2/n)^j/j!.              (1.2)

For every integer p>=max(n,N) and j>=0,

    ||Proj_{l>=p+2j}S_n||_2
       <= (q^2/2)^j/[j!(p+1)...(p+j)]
       <= (q^2/2)^j/(j!)^2.                              (1.3)

Empty products are 1.

**Proof.** The compression of A to degrees <=m is bounded above by d_m+q^2.
Projecting the exact eigen-equation, and using bandwidth two, gives

    E_m <= q^2/[lambda_n-d_m-q^2] E_{m+2},

whenever the denominator is positive. At m=n-2j>=0 it is at least

    2j(2n-2j+1)-q^2 >= n j,

since j<=n/2 and n>=N. Iterate from E_n<=1. For the high projection, the
compressed form is bounded below by d_m, so its positive resolvent gives

    F_m <= q^2/[d_m-lambda_n] F_{m-2}.

At m=p+2j, j>=1, its denominator is at least
2j(2p+2j+1)-q^2 >=2j(p+j). Iterating from F_p<=1 proves (1.3).
These are bounded resolvents of compressed forms; no nonzero tail has been
discarded. ∎

### Lemma 1.2 — entire angular continuation, parity and global growth

Each S_n extends to an entire function. Its eigenspace is one dimensional,
S_n(-z)=epsilon_n S_n(z) with epsilon_n in {1,-1}, and S_n(±1)!=0.
For n>=N, epsilon_n=(-1)^n. Put

    M=1+2|z|,   C_S=4(N+2),   a=N+1+2q.

For all n>=0 and z in C,

    |S_n(z)| <= C_S(n+1) M^n exp(a M).                    (1.4)

**Proof.** The Legendre recurrence gives |P_l(z)|<=M^l, so
|L_l(z)|<=sqrt(l+1)M^l. For fixed n, apply (1.3) to both chains starting at
p and p+1, p>=max(n,N). Their factorial-square tails make
sum_l c_nl L_l normally convergent on every disk. Its real L2 sum is S_n.
Termwise derivatives give the entire equation

    (P S_n')'+(q^2 z^2-lambda_n)S_n=0.                    (1.5)

Two entire solutions of (1.5) have constant P times their Wronskian;
evaluation at 1 makes that constant zero. This proves simplicity.
Reflection therefore multiplies S_n by a sign. An analytic solution
vanishing at 1 has every Taylor coefficient zero: the coefficient solving
for its (j+1)st Taylor coefficient has nonzero factor 2(j+1)^2. The analogous
coefficient at -1 is nonzero as well. Thus neither endpoint value vanishes.

For n>=N, restricting (L-lambda_n)S_n=-q^2 V S_n to l!=n gives
||Proj_{l!=n}S_n||_2<=q^2/n<1. Indeed below n the spectral gap is at least
2n, and above n at least 2n+2-q^2>=n. Hence c_nn!=0, forcing parity (-1)^n.

For n>=N, Cauchy-Schwarz bounds the head l<=n by (n+1)M^n. The remaining
parity chain is bounded, using (1.3), by

    sqrt(n+1)M^n sum_{j>=1} sqrt(2j+1)(q^2M^2/2)^j/(j!)^2
       <= sqrt(n+1)M^n exp(2qM),

because sqrt(2j+1)<=2^j and sum x^j/(j!)^2<=exp(2sqrt(x)).
For n<N, keep the head l<=N+1 and use the two chains starting at N,N+1.
Their head and tails are bounded by
3(N+2)M^(N+1)exp(2qM). Since M^(N+1)<=exp((N+1)M), the displayed C_S,a
work for every n. ∎

### Lemma 1.3 — factorial decay of the actual plane coefficients

Let t0=q x0 and define

    I_n(xi)=integral_{-1}^1 exp(iq xi t)S_n(t)dt,
    B=exp(t0+q^2),
    C_I=2exp(t0^2/6)[1+exp(t0)max(1,t0)]+sqrt(2)N!.

Then, for every n>=0,

    |I_n(x0)| <= C_I B^n/n!.                              (1.6)

No I_n is assumed nonzero or used as a denominator.

**Proof.** Rodrigues integration by parts gives the plane's complete
Legendre coefficients b_l(t)=sqrt(2(2l+1))i^l j_l(t). Substitution into
the spherical Bessel equation gives

    j_l(t)=t^l/(2l+1)!! sum_{r>=0}
       (-1)^r t^(2r)/[2^r r! product_{h=1}^r(2l+2h+1)].

Thus, for the fixed positive t0,

    |b_l(t0)|<=2exp(t0^2/6)t0^l/l!,                       (1.7)

using sqrt(2(2l+1))/(2l+1)!!<=2/l!. For n>=N, parity and (1.2) bound
the head of sum_l c_nl b_l(t0), after the factor 2exp(t0^2/6), by

    sum_{j=0}^{floor(n/2)}
             (q^2/n)^j t0^(n-2j)/[j!(n-2j)!]
       =[z^n]exp(t0z+q^2z^2/n)
       <=n^(-n)exp((t0+q^2)n) <=B^n/n!.

The positive-coefficient bound is evaluation at z=n. The rest is bounded by

    sum_{l>n} t0^l/l! <=exp(t0)t0^(n+1)/(n+1)!
                     <=exp(t0)max(1,t0)B^n/n!,

using |c_nl|<=1. For n<N, |I_n(x0)|<=sqrt(2) by Cauchy-Schwarz; the last
term in C_I covers those indices. All scalar products converge absolutely. ∎

The entire integral I_n(xi) also satisfies exactly

    (P I_n')'+(q^2xi^2-lambda_n)I_n=0.                    (1.8)

This follows by two integrations by parts; the endpoint terms vanish because
1-t^2 vanishes and S_n is regular. Equivalently, applying the two separated
operators to exp(iqxi t) gives opposite terms. The angular convention is
+q^2t^2 throughout, without an unannounced eigenvalue shift.

## 2. Outgoing radial construction and combined monodromy

Set Omega=C\[-1,1]. This complex radial domain differs from the physical
focal segment. Its fundamental loop surrounds both regular singularities.

### Lemma 2.1 — a convergent outgoing construction at infinity

For every n a nonzero radial solution R_n^+ satisfies

    R_n^+(xi)=exp(iqxi)/xi [1+O_n(1/xi)]

on the positive real axis, with differentiated asymptotics.
The amplitude xi exp(-iqxi)R_n^+(xi) is holomorphic for |xi|>sqrt(8),
including infinity. This assertion comes from a convergent series.

**Proof.** The exact spherical outgoing functions are

    h_l(w)=(-i)^(l+1)exp(iw)Q_l(i/w)/w,
    Q_l(v)=sum_{m=0}^l (l+m)!v^m/[2^m m!(l-m)!].

They follow by substitution in the spherical radial equation and its l=0,1
initial values. Define

    H_n(xi)=sum_{l>=0} c_nl sqrt(2(2l+1))i^l h_l(qxi).    (2.1)

For fixed r>sqrt(8) and |xi|>=r, positivity of the absolute coefficients,
followed by comparison with the top coefficient of Q_l, gives

    |Q_l(i/(qxi))|<=exp(2qr)(2l-1)!!/(qr)^l
                  <=exp(2qr)2^l l!/(qr)^l.              (2.2)

Indeed the term m=l-p divided by the top term at |xi|=r is at most
(2qr)^p/p!. Include l=0 with (-1)!!=1. For a high-degree chain l=p+2j,
(1.3) gives |c_nl|<=(q^2/2)^j/(j!)^2. Its contribution to
xi exp(-iqxi)H_n is bounded by a fixed-n constant times

    (p+2j+1)^(p+1)(8/r^2)^j.

Here (p+2j)!/(j!)^2 <=(p+2j)^p 4^j, with the j=0 term treated separately.
This series converges; fixed derivatives cost only further polynomial
factors on smaller exterior domains. In w=1/xi it is a normally convergent
sum of polynomials on |w|<=1/r, so the amplitude is holomorphic at w=0.

It remains to check the differential equation. With
J_l=sqrt(2(2l+1))i^l h_l(qxi), the spherical degree derivative recurrence
v_l'=q[l v_{l-1}-(l+1)v_{l+1}]/(2l+1), applied twice, gives

    J_l''=-q^2 sum_m V_ml J_m,
    (P J_l')'+q^2xi^2 J_l=d_l J_l-J_l''.

Only degrees l-2,l,l+2 occur. The negative-degree coefficients vanish at
l=0,1. The i^l factors supply the off-diagonal signs; the normalization is
the same as that of multiplication by t^2 on L_l. Since

    d_m c_nm+q^2 sum_l V_ml c_nl=lambda_n c_nm,

termwise summation proves the radial equation for H_n. The proved derivative
convergence justifies all reindexings. Its amplitude at infinity is

    -i/q sum_l c_nl sqrt(2(2l+1))=-2i S_n(1)/q !=0.

Divide by this constant to define R_n^+. ∎

### Lemma 2.2 — single-valued continuation to Omega

Every solution of the nth radial equation continues single-valuedly to
Omega. Neither individual endpoint is asserted removable.

**Proof.** The entire S=S_n solves the same radial equation. Away from its
zeros, reduction of order gives the second solution

    S(xi) integral dxi/[P(xi)S(xi)^2].                   (2.3)

At a zero z!=±1, ODE uniqueness gives S'(z)!=0. Write
S=a t+b t^2+..., t=xi-z. The equation gives 2b/a=-P'(z)/P(z);
hence 1/(PS^2) has a double pole but zero residue. Its primitive is
single-valued meromorphic there and multiplication by S removes the pole.
At the endpoints the residues are exactly

    1/[2S(1)^2],              -1/[2S(-1)^2],             (2.4)

whose sum is zero by parity. Any loop in Omega winds equally around the two
endpoints. The finitely many zeros of S enclosed by a compact loop have
zero residue. All periods of the integrand therefore vanish, after its zeros
are punctured temporarily; their apparent singularities in (2.3) remove.
This and S span all local solutions. The ODE has no other finite singularity.
Individual endpoint loops are not loops in Omega, and may have logarithmic
monodromy. ∎

On the positive real interval the flux is

    P Im(conjugate(R_n^+)(R_n^+)')=q.                    (2.5)

Differentiation proves constancy and Lemma 2.1 fixes the value. Therefore
R_n^+(x0)!=0. Put r_n=R_n^+/R_n^+(x0). Flux is not being misused as a
uniform denominator bound: that bound is supplied by the next argument.

## 3. Fixed physical boundary and scaled radial propagation

Write the physical prolate map as

    X(xi,omega)=c+f(sqrt(P(xi))omega_perp+xi omega_3 d).

It is smooth for xi>1 in sphere charts including the poles.
Let E={xi<x0}, h=1/2, x1=x0+h, R=f(x1+1), and
X_R=B_R(c)\closure(E). Let T_k be the exact outgoing spherical DtN on
S_R(c), and define on H1(X_R)

    a_k(u,v)=integral_XR(grad u.grad conjugate(v)-k^2u conjugate(v))
                      -<T_k gamma_R u,gamma_R v>.

Let V_0 have zero inner trace. Choose C_a>=1 with
|a_k(u,v)|<=C_a||u||H1||v||H1 on H1(X_R), and put

    beta=inf_{0!=u in V_0} sup_{0!=v in V_0}
                |a_k(u,v)|/(||u||H1||v||H1)>0.           (3.1)

These are independent fixed-domain forward constants. C048_P.md Appendix F
proves their finiteness and positivity: its explicit outgoing multipliers
bound T_k; a coercive zero-frequency form plus a compact perturbation gives
Fredholm index zero; the positive imaginary flux and connected-exterior
continuation give zero kernel. Thus its inverse V_0*->V_0 is bounded.
No all-mode continuation norm or uniformity over different geometries is
assumed in (3.1).

For an explicit lift use chi(xi)=1-(xi-x0)/h on [x0,x1], zero above x1,
and G_n(X(xi,omega))=chi(xi)S_n(omega_3). Define

    C_E^2=f^3 x1^2 h/3+f(x1^2-1)/h+f h/3,
    C_*=C_a(1+C_a/beta)C_E^2/f,
    sigma_n=sqrt(1+lambda_n),       gamma=q+2.

The prolate volume and gradient factors give

    ||G_n||H1(X_R)^2<=2pi C_E^2 sigma_n^2.               (3.2)

The three terms are bounded by 2pi times f^3x1^2 integral chi^2,
f(x1^2-1) integral |chi'|^2, and f lambda_n integral chi^2.
Here integral chi^2=h/3, integral |chi'|^2=1/h.
The piecewise linear lift is H1, sufficient for this argument.

### Lemma 3.1 — actual initial derivative bound

For every n,

    P(x0)|r_n'(x0)|<=C_*sigma_n^2.                       (3.3)

**Proof.** For fixed n, u_n=r_n(xi)S_n(eta) is smooth on the exterior of E,
solves Helmholtz, has inner datum S_n, and is outgoing by Lemma 2.1.
The real-coordinate relation xi=|x-c|/f+O(|x|^(-1)) and its derivatives
give the physical Sommerfeld condition. Thus u_n is the actual outgoing
Dirichlet solution by uniqueness. In X_R, u_n=G_n+w_n, w_n in V_0, with
a_k(w_n,v)=-a_k(G_n,v). Consequently

    ||u_n||H1<=(1+C_a/beta)||G_n||H1.

Green's identity against G_n gives exactly

    a_k(u_n,G_n)=-2pi f P(x0)r_n'(x0).

The minus sign comes from the outward normal of X_R on its inner wall;
dS/h_xi=fP(x0)d omega and integral S_n^2 d omega=2pi.
Combine this identity with (3.2). ∎

### Lemma 3.2 — compact exponential propagation and exterior amplitude

For paths in Omega starting at x0, of lengths at most ell, lying in
|xi|<=rho, |P(xi)|>=delta>0, put b_path=1+delta^(-1)+q^2rho^2.
At their endpoints,

    |r_n|<=(1+C_*sigma_n)exp(b_path ell sigma_n).         (3.4)

Finite path families plus small endpoint disks cover any radial compact
set. Cauchy estimates on slightly enlarged compact sets give each fixed
derivative with its factorial/disk-radius factor.

For the global exterior set define

    r=max(4,x0+1),     ell=r-x0+2pi r,
    b=1+P(x0)^(-1)+q^2r^2,
    H=exp(b ell),
    C_R=r exp(qr)(1+C_*gamma)exp(b ell gamma).

For every n and |xi|>=r,

    |xi exp(-iqxi)r_n(xi)|<=C_R(n+1)H^n.                 (3.5)

**Proof.** The state (r_n,P r_n'/sigma_n) has derivative matrix

              [ 0                     sigma_n/P ]
              [ (lambda_n-q^2xi^2)/sigma_n      0 ].

Its induced l1 norm is at most b_path sigma_n. Its initial l1 norm is
at most 1+C_*sigma_n by (3.3). Gronwall along arc length proves (3.4).
Use 1<=sigma_n<=n+gamma and
1+C_*sigma_n<=(1+C_*gamma)(n+1).

To reach |xi|=r, travel from x0 to r on the positive real axis and then
around the circle. The length is at most ell, |xi|<=r, and
|P|>=P(x0). Lemma 2.2 ensures consistent continuation around the whole circle.
Multiplying (3.4) by |xi exp(-iqxi)|<=r exp(qr) gives (3.5) there.
By Lemma 2.1 this amplitude is holomorphic at infinity. The maximum principle
in 1/xi extends the same bound throughout |xi|>=r. ∎

## 4. The full actual field and explicit summable tails

Define on Omega x C

    S_out(xi,eta)=sum_{n>=0} I_n(x0)r_n(xi)S_n(eta),
    W(xi,eta)=exp(iqxi eta)-S_out(xi,eta).                 (4.1)

### Lemma 4.1 — full normal convergence and physical identification

The sum (4.1) is holomorphic on Omega x C, with every fixed mixed derivative
normally convergent on compact sets. In physical space,

    U_tilde_E(x)=exp(ik d.c)W(xi(x),eta(x))                (4.2)

is real analytic and solves Helmholtz on R3\Sigma, where
Sigma={c+s d:|s|<=f}. It restricts to the actual total field outside E, for
exactly the prescribed coefficient-one incident plane.

**Proof, including the quantitative tail.** For a radial compact K choose
finitely many paths and slightly enlarged endpoint disks as in (3.4). Put

    H_K=exp(b_path ell),
    D_K=(1+C_*gamma)exp(b_path ell gamma).

For an angular compact with |eta|<=Y set M_Y=1+2Y and X_K=B H_K M_Y.
Lemmas 1.2, 1.3, 3.2 bound the nth summand by

    C_I D_K C_S exp(a M_Y)(n+1)^2 X_K^n/n!.

Since (n+1)^2<=4^n for every n>=0, the tail from n=m is at most

    C_I D_K C_S exp(a M_Y+4X_K)(4X_K)^m/m!.               (4.3)

For derivative orders alpha,beta, use the bound on the enlarged product
compact and multiply by
alpha! beta! epsilon_xi^(-alpha) epsilon_eta^(-beta), where the fixed
polydisk radii stay inside that enlarged set. This proves all the stated
derivative convergence with an actual summable tail, rather than an
undefined norm of the desired sum. Termwise second derivatives pass the
separated Helmholtz equation to the sum.

At xi=x0 completeness gives sum I_n(x0)S_n=exp(iq x0 eta) in L2(-1,1).
Normal convergence makes it a pointwise identity there, and the entire
angular identity theorem extends it to all complex eta. Thus W has the
whole zero reference-wall trace.

The coordinate functions
xi=(|x-c-fd|+|x-c+fd|)/(2f) and eta=(x-c).d/(f xi)
are real analytic off Sigma, including the exterior parts of the rotation
axis. Formula (4.2) is therefore analytic there. The coordinate PDE holds
off the axis and extends across it by analyticity. No vanishing polar
coordinate is divided out in this argument.

Radiation is also verified for the full sum. By (3.5), the amplitude
xi exp(-iqxi)S_out has a normally convergent series, including at infinity,
on |xi|>=r and bounded eta; angular derivatives do too. Cauchy estimates
in 1/xi show that it is bounded and its xi derivative is O(xi^(-2)) in the
real far region. Hence S_out=O(1/xi) and
(partial_xi-iq)S_out=O(xi^(-2)), uniformly for real |eta|<=1.
For s=|x-c| and fixed physical direction,
xi=s/f+O(s^(-1)), partial_s xi=1/f+O(s^(-2)), and
partial_s eta=O(s^(-3)), uniformly in direction. The angular derivative
bound gives (partial_s-ik)S_out=O(s^(-2)).
Thus -exp(ikd.c)S_out is outgoing. Exterior Dirichlet uniqueness identifies
(4.2) as the actual total field. Its fixed phase restores exp(ikd.x)
exactly, without altering amplitude, direction or frequency. ∎

### Lemma 4.2 — global correlated-phase estimate

On the conjugation-invariant domain Omega x C define

    W^sharp(xi,eta)=overline(W(conjugate(xi),conjugate(eta))),
    A_out=exp(-iqxi)S_out.

These are holomorphic coefficient reflections, not antiholomorphic
conjugations at complex arguments. Let

    C_A=max(1,C_I C_R C_S),    b_A=a+4BH,
    L=max(1,qr,log(C_A)+2b_A).

For |xi|>=r and all eta,

    max(|A_out|,|A_out^sharp|)
             <=C_A exp(b_A(1+2|eta|))/|xi|.              (4.4)

At every common zero of W and W^sharp,

    exp(iqxi(eta-1))=A_out,
    exp(-iqxi(eta-1))=A_out^sharp,                        (4.5)
    |Im(qxi(eta-1))|<=L(1+|eta|).                        (4.6)

For every Y>=0, such zeros with |eta|<=Y satisfy

    |xi|<=max(r,C_A exp(b_A(1+2Y))).                      (4.7)

**Proof.** Sum (3.5), (1.4) and (1.6), using (n+1)^2<=4^n, to get (4.4).
Reflection has the identical bound and the incoming radial phase.
The two exact zero equations give (4.5), so their larger modulus is
exp(|Im(qxi(eta-1))|). For |xi|>=r this gives

    |xi| exp(|Im(qxi(eta-1))|)
                  <=C_A exp(b_A(1+2|eta|)).              (4.8)

Dropping the exponential proves (4.7). Taking logarithms and using r>=4
gives (4.6) in that region. When |xi|<r, the elementary estimate
|Im(qxi(eta-1))|<=qr(1+|eta|) gives (4.6) directly.
There is no field bound or assigned field value at a slit end in this step. ∎

## 5. Every finite and infinite curve end is paid

### Lemma 5.1 — compact maximum comparison with the segment retained

Let C be a closed connected pure one-dimensional analytic subset of
C_eta x Omega_xi. Suppose |xi| is bounded on C over each bounded eta disk.
For a bounded base disk D, let K be the closure in C^2 of C over closure(D).
Then K is compact. Every point of K not in C has xi in [-1,1].

Suppose F is holomorphic on a neighborhood of the actual portion of C
under consideration, extends continuously to K, and |F|<=b0 on both the
base-circle portion and every added segment end. Then |F|<=b0 on C over D.

**Proof.** Local boundedness of xi gives compactness. Closedness inside
C x Omega shows that only the deleted segment can contain an added radial
point. If |F(p)|>b0, choose b'>b0 with 0<b'<|F(p)|. Let M_K bound
|eta|^2+|xi|^2 on K. Choose epsilon>0 with
epsilon M_K<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+epsilon(|eta|^2+|xi|^2),  log 0=-infinity,

attains a finite maximum away from zeros of F, added ends and the base circle.
On a nonconstant local parametrized analytic branch through that point,
log|F| is harmonic, while the other term has Laplacian
4epsilon(|eta'|^2+|xi'|^2). This is nonnegative and is not identically zero
on any branch disk. An interior maximum would make the pullback constant,
a contradiction. A ramified parametrization may have derivative zero at its
center, but not identically on a neighborhood. Vertical branches are covered
by the xi' term. ∎

The local branch facts used here are the precise elementary analytic-set
construction reconstructed in C139_PROOF.md §2.2: near each point a proper
analytic set in a complex surface has finitely many nonconstant local
parametrizations of each one-dimensional component, obtained from
Weierstrass root polynomials, finite local monodromy and removable bounded
roots after a power substitution. The one-dimensional part is closed and
pure, and its connected components are closed analytic subsets. No finite
global sheet count or proper projection is asserted. See DEPENDENCIES.md
for the complete imported statement and fixed local binding.

### Lemma 5.2 — constant radial coordinate for curves through xi>1

Suppose the C of Lemma 5.1 satisfies, for q>0 and L>=qr with r>=4,

    |Im(q(eta-1)xi)|<=L(1+|eta|).                         (5.1)

If C contains a point with real xi=b>1, then xi is constant on C.

**Proof: global radial bound with nonzero endpoint costs.**
For R>1 put L_R=L(R+2), g=q(eta-1)xi and, over |eta-1|<=R,

    F_R=tanh(pi g/(8L_R))/(eta-1),
    F_R(1,xi)=pi q xi/(8L_R).                            (5.2)

On the curve, (5.1) implies |Im g|<=L_R. The tanh argument has imaginary
part at most pi/8, so no pole occurs near this compact curve portion and
|tanh|<=1 there: use
|tanh(x+iy)|^2=(sinh^2x+sin^2y)/(sinh^2x+cos^2y).
The apparent singularity at eta=1 is removable, since F_R is xi times an
analytic function of g. On the base circle, |F_R|<=1/R.

At every added end xi is in [-1,1]. Thus
|pi g/(8L_R)|<=pi q R/(8L_R)<=pi/32<1/2.
The elementary estimate |tanh w|<=2|w| for |w|<=1/2 gives

    |F_R|<=pi q/(4L_R)<=1/R                             (5.3)

there, also at eta=1. For completeness the elementary estimate follows
from |sinh w|<=sinh|w| and
|cosh w|>=1-(cosh|w|-1)=2-cosh|w|:
sinh s/(2-cosh s)<=2s for 0<=s<=1/2. One may bound
sinh s/s<=sinh(1/2)/(1/2)<11/10 and 2-cosh s>4/5 to obtain it.
The segment's nonzero xi is retained in (5.3); neither xi nor the field
has been assigned zero.

F_R is continuous on the compact K from Lemma 5.1: its poles avoid the
actual curve by (5.1) and avoid the added segment ends by the displayed
small-modulus bound. The lemma now gives |F_R|<=1/R over the whole disk.
At a fixed curve point let R tend to infinity. The tanh Taylor expansion
at zero, including the removable eta=1 value, yields

    |xi|<=8L/(pi q)=:R_bar.                              (5.4)

This rules out every infinite radial end without assuming a proper
projection or an algebraic curve.

**Proof: floor envelope and all remaining finite ends.**
Define on the entire eta plane

    u(eta)=log max(1,sup{|xi|:(eta,xi) in C}),             (5.5)

where an empty fiber contributes 1. It is finite, nonnegative and bounded
above by log R_bar. Whenever the supremum exceeds 1, a maximizing sequence
has an attained limit inside Omega: its modulus excludes the deleted segment.
For eta_j tending to eta, a positive limsup of u similarly has a limiting
actual fiber point. If the limsup is 0, nonnegativity suffices.
Therefore u is upper semicontinuous, including at empty fibers.

Let h be harmonic on a neighborhood of a closed disk, with u<=h on its
circle. Since u>=0, the harmonic minimum principle gives h>=0 in the disk.
Choose a holomorphic H with Re H=h. Apply Lemma 5.1 to

    F=xi exp(-H(eta)).

On the base circle |F|<=1. At an added segment end,
|F|<=exp(-h)<=1 because |xi|<=1. Consequently all actual fiber values
satisfy |xi|<=exp(h), and the floor 1 does too. Thus u<=h throughout.
For h harmonic in the disk and continuous on its closure, replace h by
h(center+s(eta-center)) plus the uniform boundary error, 0<s<1, and let
s increase to 1. These functions extend past the original disk and converge
uniformly to h. This proves full harmonic comparison, hence subharmonicity
of the finite upper-semicontinuous u.

A bounded-above subharmonic function on C is constant. The precise
one-variable fact is recalled in C139_PROOF.md §2.5: any positive mass of
its nonnegative distributional Laplacian would force logarithmic growth
of circle means by the Jensen/Riesz formula; zero mass leaves a harmonic
function bounded above, hence constant. Here the constant is positive
because the given fiber has b>1.

Take an attained fiber maximum xi_* with |xi_*|=exp(u)>1. The holomorphic
coordinate xi has this global maximum modulus on C. The maximum modulus
principle makes xi=xi_* on every local branch through a point with that
value. By the finite local branch description the locus {xi=xi_*} is
relatively open, and it is closed. Connectedness makes it all of C.
The original point forces xi_*=b. ∎

### Lemma 5.3 — positive-real common germs of the actual field

For the complete W in (4.1), any nonconstant holomorphic curve germ gamma
satisfying W∘gamma=W^sharp∘gamma=0 and xi(gamma(0))=b>1 has b=x0.

**Proof.** The common zero set is a proper analytic subset of Omega x C:
for example W(xi,0)=1+O(1/xi) on the large positive real axis, so W is not
identically zero. Its pure one-dimensional part and a closed connected
analytic component C carry the germ, by the local analytic-set statement
in Lemma 5.1. Equations (4.6),(4.7) supply exactly the hypotheses of
Lemma 5.2, including local radial boundedness and a single finite L.
It follows that xi=b on C. Since the original germ is nonconstant, its
eta coordinate is nonconstant; its open image and the entire identity
theorem give W(b,eta)=0 for all eta.

If b!=x0, the same full field is smooth outside the smaller of the two
confocal spheroids, has its whole inner-wall zero trace, is the prescribed
plane plus a complete outgoing field, and also vanishes on the whole larger
confocal surface. Lemma 4.1 and exterior uniqueness identify it as the
actual field of the smaller spheroid. This contradicts precisely C048
statement (A) with empty common outside obstacle: at the same k and axial
coefficient-one plane, the actual field of E_a, 1<a<b, cannot vanish on all
of partial E_b. Translation to center c multiplies by exp(ikd.c), a fixed
nonzero phase, and does not change the physical incident data.
Thus b=x0. No old C048 finite-mode elimination was used before the second
whole confocal wall had actually been proved. ∎

## 6. Arbitrary smooth CB competitors

### Lemma 6.1 — punctured own-exterior comparison without focal containment

Let O be connected and open in R3 and Sigma a closed line segment.
Then O\Sigma is path connected when nonempty.

**Proof.** First connect two points by a finite polygonal path in O.
A compact path is covered by finitely many convex balls with closures in O;
subdivide it and choose intermediate points in successive open overlaps,
outside Sigma. Within each ball connect its two chosen points by two
segments through a further point of that ball. For a fixed endpoint not
in Sigma, points whose joining segment meets Sigma lie in the affine
span of that endpoint and Sigma, of dimension at most two. The two bad
affine subspaces cannot cover a three-dimensional ball. Choose the further
point outside them. Both connecting segments stay in the ball and avoid
Sigma. Concatenation proves the assertion. It uses neither simple
connectivity nor containment of Sigma in O. ∎

Assume now F_D=F_E for the same fixed plane. Far-region Rellich equality
and Lemma 4.1 give U_D=U_tilde_E there. Both solve Helmholtz on
G_D\Sigma, which is connected by Lemma 6.1. Analytic continuation gives

    U_D=U_tilde_E on G_D\Sigma.                           (6.1)

Let M=partial D and q_D=partial_nu U_D, with nu pointing into the actual
exterior. At every point of M\Sigma, taking the actual exterior traces in
a small one-sided wall neighborhood gives

    U_tilde_E=0,          grad U_tilde_E=q_D nu.          (6.2)

This comparison uses U_D only on its own physical exterior. There is no
relative-position condition between D and E, and no assumption Sigma⊂D.

### Lemma 6.2 — dense regular meridian germs

The set of off-axis points in M where q_D!=0 is open dense in M.
At each such point the actual wall supplies a nonconstant holomorphic
common-zero germ of W,W^sharp through a real xi>1.

**Proof.** The detailed zero-extension and local-meridian construction in
C139_PROOF.md §§4–5 applies in the following exact form. If q_D vanished
on an open wall patch, extend U_D by zero across that patch. Both interface
terms in its distributional Helmholtz equation vanish because both Cauchy
traces are zero. Interior elliptic regularity and the harmonic lift
exp(ks)U_D(x) make the extension real analytic; zero on one open side
forces zero in a ball and then throughout the connected G_D.
This contradicts U_D=p+O(1/|x|) with |p|=1. Hence q_D has no open zero
patch. A two-dimensional smooth embedded wall has no open patch in the
axis c+R d. These two open dense conditions give the asserted dense set.

At such a point, the nonzero rotational vector X=d cross (x-c) satisfies
X U_tilde_E=0 by (4.2). Equation (6.2) implies X.nu=0, so X is tangent to
the actual wall locally. ODE uniqueness for its local flow makes a meridian
half-plane transverse to the wall and supplies a regular smooth meridian arc.

The meridian field is complex real analytic and has gradient equal to the
nonzero scalar exp(-ikd.c)q_D times a real meridian normal (with the harmless
coordinate scale accounted for). Rotate by a constant phase so that the real
part has nonzero gradient. Its regular zero curve is analytic by the analytic
implicit function theorem. The smooth wall arc contained in that curve is
a relatively open analytic subarc: project to a coordinate with nonzero
tangent derivative and use uniqueness of the local implicit graph.

Off the axis, the map
rho=f sqrt((xi^2-1)(1-eta^2)), z=f xi eta
has Jacobian

    f^2(xi^2-eta^2)/[sqrt(xi^2-1)sqrt(1-eta^2)]>0.

Thus the analytic meridian arc becomes a nonconstant analytic (xi,eta) arc,
with real xi>1. Complexify its parameter in a small disk. Both W and W^sharp
vanish on its real subarc, so the holomorphic identity theorem gives their
vanishing on the complex disk. No radial graph, proper projection, simple
radial zero or global analyticity of D was assumed. ∎

Lemma 5.3 now gives xi=x0 at every point of this dense wall set.
The coordinate xi(x), defined by the continuous focal-distance formula
even on Sigma, is continuous everywhere. Hence M is contained in
{xi=x0}=partial E. Points of M on Sigma are excluded by this same limit,
since xi=1 on Sigma and x0>1.

The inclusion of the compact smooth full boundary M into the connected
ellipsoid surface is a local diffeomorphism: its tangent spaces have the
same dimension and its derivative is injective. Its image is nonempty,
open and closed, and so M=partial E. The complement of an ellipsoid surface
has exactly its bounded inside and unbounded outside components, as follows
also by an invertible affine map from the sphere. On each component D has
no relative boundary, so it contains that whole component or none of it.
Boundedness excludes the outside and nonemptiness forces the inside.
Therefore D=E. Every stipulated CB hypothesis is preserved; some of its
connectedness assumptions are stronger than this argument needs.

## 7. Proof status and reproduction boundary

The preceding lemmas are a complete author derivation, subject to independent
review. No verification response has been fabricated. The proof uses all
modes and the actual same-plane correlations, not free scattering coefficients.
Its only inherited research claim used to classify the final constant is
C048(A), with the exact request/return binding stated in DEPENDENCIES.md.
The C139 material supplies explicit local analytic-set and physical-wall
arguments, not a claimed spheroidal theorem.

Reproduce by checking the banded projection gaps, the factorial plane bound,
the h_l derivative recurrence and normal sum at infinity, the two endpoint
residues, the fixed-boundary Green pairing, the scaled propagation, and the
tail (4.3). Then check (4.8), both nonzero-end estimates in §5, and the
arbitrary-position physical comparison in §6. No numerical scattering,
optimization, parameter search, interval exhaustion or formal proof is used.

The exact final theorem and complete original input follow at the end of the
frozen manuscript. All auxiliary proofs precede the final target statement.
# theorem T_pro — exact final target

## statement

The complete original input follows verbatim. Its unique mathematical target
is T_pro in §1, with every stated quantifier and CB hypothesis retained.
Its historical operational text is reproduced for exact binding and is not
executed in place of the user's finite C140 run instructions.

````text
# C140：轴向长旋转椭球的全实际场与共同零壁刚性

状态 PREPARED。网页发布仅准备任务，不启动本机。用户向本地控制入口派发固定启动语后，授权一次 C140。接续 Rethlas C139，不恢复旧 Goal、C138/C139 或 Pharos。

## 1. 唯一主目标

终极目标仍是一般 CB 唯一性。本轮攻下一非球形原场，而不是继续优化球附近的扰动半径。

固定 k>0、d∈S²、c∈R³、a_parallel>a_perp>0，取

    E={x: ((x-c)·d)^2/a_parallel^2
          + (|x-c|^2-((x-c)·d)^2)/a_perp^2 < 1}。

入射严格为系数一的 p(x)=exp(ik d·x)，轴线与入射方向平行。这是对参考障碍的公开限制，不是旋转原数据后增加入射。主目标为

    F_D(·;d,k)=F_E(·;d,k)  =>  D=E，                    (T_pro)

其中 D 是任意合法光滑 CB 竞争障碍：非空有界、材料路径连通、完整边界紧致嵌入单侧 C∞ 且连通、自身外域连通。D 不预先是旋转体、椭球、解析、星形、凸或近参考；不要求与 E 嵌套，也不要求包含其焦线。全部共振及原完整复远场保留。

T_pro 是待研究命题，不是已存在结果。即使完成，也不是任意两件非球形障碍的一般 CB；非轴向照射、三轴椭球及一般 N/X 仍分别记范围。

## 2. C139 基线和旧机制边界

仓库 ddd99-debug/single-far-field-root。
C139 数学 ref=6a5d2a2dc566e78aaf92dfedae0cbd329ba58848；最后回执 ref=7cc51ec9ce79bf19e49b0514fa8bfce5756096df。
固定目录、原生响应及旧 C048 入口见 SOURCES.md。

先读取 C139 PROOF/DEPENDENCIES/实际响应/NEXT_DECISION。C139 现有 correct 已覆盖球对任意原 CB 竞争者的 B_all，不重复提交。该回执不覆盖本轮椭球命题。旧文中的 pending 标题按实际冻结绑定解释，不改旧正文。

C048 已有共焦长旋转椭球的原平面波排除、完整角算子和径向方程。这些优先复用，不能再次作为本轮新成果。特别注意：C048 通过“两张共焦零壁”先消去全部高角模，再延拓剩余有限和；它没有自动证明原单椭球实际场的无穷和在整个焦线补集收敛。

MATH_NOTE.md 是本次提出的推导入口，不是新接受事实。先核对每个公式、归一化、域与极限；不得因任务书给出就当作前件。

## 3. 首要困难与必要取舍

先尝试证明指定原实际椭球场有一个单值数学延拓

    U_tilde_E ∈ C^omega(R³\Sigma)，
    Sigma={c+s d: |s|≤f}， f=sqrt(a_parallel²-a_perp²)， (P1)

并在原实际外域等于 U_E=p+s_E，保留全模态及完整出射尾。P1 尚未证明，焦线 Sigma 只是本轮首先检验的充分例外集，不预设它恰为最小非可去奇异集。

不把“精确找出每一个不可去奇点”设为强制先决条件。一个足以支持任意竞争者比较的已证延拓域即可；只有其边界妨碍后续比较时，再支付所需不可去性或端部结构。若 P1 过强，须区分：某种级数不收敛、某条路径有单值化问题、真实场不能延拓——三者不等同。寻找另一合法表示或给出准确失败行，不伪称反例。

P1 本身是工具入口，不是新的唯一性机制。本轮继续追求来自同一实际场两相位的限制，排除任意原竞争壁提供的共同零曲线。优先争取

    W(gamma)=W^sharp(gamma)=0，
    gamma 是通过实 xi>1 点的非恒定全纯曲线芽
          => 该实点 xi=xi0，                           (P2)

或只对原竞争壁产生的曲线芽证明同样结论。P2 不要求消除所有孤立零点，也不预设每点横截。若更强的“所有复共同曲线 xi 恒定”失败，不因此放弃足够的原壁结论。

## 4. 具体数学推进顺序

### 4.1 全场表示与首个统一估计

按 MATH_NOTE 的规范建立轴对称角算子、积分定义的完整入射系数 I_n 和真实出射径向解 R_n^+，避免混淆不同手册的特征值位移或径向归一化。

从 k,f,xi0 固定且 n→∞ 的估计，证明无穷和在声明实/复域中的紧集正规收敛，包括所需固定阶导数、实际轴线处的光滑性、原壁迹和出射性。不得用固定 n 的远场渐近去控制全 n 尾；不得用大 kf 渐近当固定 kf 的全阶定理。

若对复 eta 的全平面估计不能立即成立，写出真实已证域和全尾，说明它是否够用。只列标准球长函数或定义一个未知“全和范数”不是已完成的新估计。

### 4.2 两相位与焦点端部：本轮核心研究

对同一场写出完整 W 和系数共轭全纯化 W^sharp，保留原散射系数。计算 MATH_NOTE 的双相指数关系，证明能用于共同零集的界，而非仅给任意输入的正问题有界性。

具体检查复径向变量 xi=1、xi=-1、分支切口、可能的无穷端及 ramification。区别：真实焦线、坐标轴退化、选定单值化切口、实际场不可去集。每个比较函数必须在全部新增边界端有已证明的值/符号/界；不能照抄球的 t→0 赋零操作。

不要仅把 t 改名 xi 或 xi-1 后调用 C138 的曲线定理。若采用最大模/包络方法，重新证明紧化、边界控制、上半连续性与所用复基域条件。若实际端部不允许同一方法，允许采用保留精确场相关性的另一证明，不强制一般 Cauchy 传递或稳定逆。

### 4.3 任意原竞争者的真实比较

若 P1 已付清，核实三维连通开集去掉固定闭直线段仍路径连通；由同远场在 G_D\Sigma 比较 U_D 和 U_tilde_E。不要要求 Sigma⊂D；边界与焦线相交处仅用远离该集合的稠密正规点再取极限。

从实际 q_D 非开片恒零及旋转切向得到局部正规子午弧，并复化为 P2 所需的实际 germ。只用局部切向即可，不强制先证明整个竞争者有径向图。条件闭合证明见 MATH_NOTE；它本身较短，不应代替首个真正新的全场或端部估计。

若只能证明焦线包含于竞争者等额外条件，准确降低范围；不得仍称任意 CB。若 P2 仅得到常数 xi，再按完整场延拓与 C048 的真实共焦排除证明该常数为 xi0。

## 5. 成果分级与去留标准

主成功：T_pro 的完整原对排除得到实际独立原生 correct，全部承重前件可读，范围准确。
实质中间成果：新的全模态继续域与完整尾估计，或可用于原壁的焦点端部/两相位定量限制；明确其尚未闭合的下一箭头，不算已经扩大唯一性覆盖。
仅表示、分离变量、标准 ODE、去线段连通和条件闭合均是参考/入口；不单独作为本轮主成果。

约90分钟用关键公式回答：新证据是什么、它限制了哪个实际对象、还欠哪个具体全尾或端部估计。没有定理不是默认停机点；在本轮时间内继续实算该难点或改实施办法。禁止为了填满时间重做 C048、再证球唯一性、优化 C137 局部常数或转成大规模辅助入射反测试。

发现合法反向证据要保存，不压下；但不授权原题反例参数搜索或用近零远场冒充精确反例。未证不能写成已否定。

## 6. 执行、审查与 Archon Horizon

初始 RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖读取。一个主作者和一个独立原生验证者为核心，最多3个同时活动模型角色，包含协调器、helper、verifier 与 Horizon；最多一个原生审查在途。不要复建 Pharos 大编排。

成熟对象先冻结完整陈述、证明、依赖和来源；新验证者必须实际收到所用 C139/C048 原文和新推导，重点独立检查全 n 估计、复域、端部、实际数据入口与任意竞争者范围。不以作者报告/旧 correct 代替。拒绝、修复、未返和最终正确版本分别保存。

本机 Archon Horizon 可在完整新承重非形式证明与语义冻结后、现有权限及剩余时间允许时调用；先检查本机帮助和当前安装，不升级重装、不绕过本机工具限制。只形式化 ODE 或最后条件推论不等于证明 T_pro；记录 Lean 构建、公理依赖及未形式化分析。不要为调用 Horizon 而提前牺牲关键研究窗口。

## 7. 时限和交付

一次新 C140，上限4小时。首次本机处理授权（含准备、阅读、上传）之前登记唯一 T0 和 T_stop=T0+14400秒；同轮已活动继承时钟，已结束不重启，有后继不覆盖。更早真实账户硬限额或用户停止优先，不购额、不自动切按量后端、不以耗尽周额度为目标。

前20分钟核对输入/旧范围；20—90分钟实际处理全模态延拓；90—180分钟集中新的两相位或端部难点；约180分钟优先冻结最强成熟对象，及时原生审查；240分钟停止全部本轮模型活动与修订。时间点是安排不是要求第一阶段必须成功才能继续；若直接出现完整反证可提前送审。

保持一份连贯数学主稿和必要配套：STATEMENT.md、PROOF.md、DEPENDENCIES.md、DOMAIN_AND_ENDS.md、RESULT.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd、真实审核/计算/形式化记录。每次实质成果及终场增量上传私有 GitHub author/* 新分支，完整对象索引、哈希、远端逐路径回读齐全；回复给固定仓库链接，不只给本机路径。复用旧固定对象，不反复复制长证明包。

保护 main、C064、原分叉、canonical/control、PR91、C138/C139 冻结证据。旧 Goal 只读确认 paused，旧外层定时任务暂停或不存在均不恢复。停止/保存/上传独立处理，旧任务已删除不能使归档中断。截止后仅非模型工具处理已有字节，不补开模型写总结。结束不自动启动 C141；用户贴回结果后由网页协调者继续评估和准备任务。
````

## proof

Set f=sqrt(a_parallel^2-a_perp^2), q=kf and x0=a_parallel/f.
Sections 1–4 establish the actual coefficient-one axial field, its complete
all-mode analytic continuation off the physical focal segment, and its
correlated complex phase bounds. Section 5 pays all finite segment ends,
all radial-infinity ends and local ramification, then proves the real
positive common-germ classification; its final constant classification uses
only the accurately bound C048 confocal assertion. Section 6 compares the
actual competitor on its connected own exterior with the segment removed,
constructs the requisite germs on a dense set of its actual wall, and closes
the entire boundary and material argument. Hence equal complete complex far
fields imply D=E for every parameter and competitor in the exact statement.
This is the complete author proof proposed for independent review; acceptance
is not inferred before the coordinator's actual review returns.

<!-- END EXACT SOURCE sources/consumer/sources/C140/candidate_001/PROOF.md -->

## Exact historical source: sources/consumer/sources/C140/candidate_001/DEPENDENCIES.md

UTF-8 bytes: 9573; SHA256: 84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C140/candidate_001/DEPENDENCIES.md -->
# C140 exact dependency boundary

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
No claim is imported from an old verdict label alone. All local supplied
bindings are remeasured in SOURCE_CHECK.json. No fresh remote authentication
is claimed by this native author, and no repository branch is changed.

## Carrying local sources: exact statements used

### D1. Fixed-domain outgoing variational foundation

Source: data/c140.refs/C048_P.md, Appendix F, “Actual analytic dependence for a
fixed smooth obstacle.” Its parameter-dependence clauses are unused.

Complete used statement: for a fixed bounded smooth sound-soft obstacle with
connected exterior, a sphere of radius R enclosing its closure, and real k>0,
the exact outgoing spherical operator has multipliers
T_k,l=k h_l'(kR)/h_l(kR). It is bounded H^(1/2)->H^(-1/2).
On the H1 space with zero inner trace, the form
integral(grad u.grad conjugate(v)-k^2u conjugate(v))
minus the outer pairing <T_k gamma u,gamma v> is a bounded invertible map to
the dual. The exterior Dirichlet problem therefore has its unique actual
outgoing solution; smooth data give smooth one-sided traces. Outgoing fields
are O(1/r), and zero complete complex far field implies zero in the connected
exterior. These assertions include every real k>0, without excluding interior
Dirichlet resonances.

The supplied proof provides the explicit spherical outgoing polynomials,
nonzero denominators from their Wronskian, a coercive reference form, compact
perturbation, Fredholm index zero and the positive imaginary outgoing-flux
kernel argument. Its unused forward reference to an amplitude identity is
not relied on. C140 defines C_a and beta in the precise fixed H1 norm in
PROOF §3, and proves a concrete lift estimate and exact Green pairing.
Thus no unknown target full-sum norm is a premise.

### D2. Angular compact spectral construction

Same source, C048_P.md §2. Complete used statement: on the unit sphere the
form integral(|grad Y|^2+q^2 eta^2|Y|^2), domain H1, gives a nonnegative
selfadjoint operator with compact inverse after adding 1 and a complete real
orthonormal spectral basis; its rotation-invariant subspace is invariant.
Restricting to that subspace gives the Legendre baseline l(l+1).
For a potential between 0 and q^2, min-max gives
n(n+1)<=lambda_n<=n(n+1)+q^2. The compactness proof is the complete
spherical-harmonic tail estimate in the supplied text.
C140 supplies all new degree tails, simplicity, parity and entire continuation.

### D3. Exact original-plane confocal exclusion

Sources: data/c140.refs/C048_S.md statement (A), C048_P.md §§1–4 and Appendix F,
and exact C048_req1.json / C048_resp1_body.json.

Complete statement in its used specialization: fix k>0, an axis d and focal
distance f>0. For the same coefficient-one axial plane exp(ik y.d), and
E_t={|y_perp|^2/[f^2(t^2-1)]+(y.d)^2/[f^2t^2]<1}, any 1<a<b have the property
that the actual outgoing sound-soft total field of E_a cannot vanish on the
whole surface partial E_b. Its full surface L2 residual is strictly positive.
The original stronger (A) permits an arbitrary fixed common outside obstacle
C disjoint from closure(E_b), with both exteriors connected; C140 uses C empty.

Its proof uses two whole confocal zero walls to eliminate every angular
coefficient with eigenvalue above q^2 b^2, then extends the resulting finite
sum and contradicts the prescribed plane at infinity. C140 invokes this only
after proving xi constant on the actual common curve and hence obtaining
the second entire confocal zero wall. It does not use that old elimination
to truncate the single-spheroid actual field.

Measured exact request binding: C048_req1.statement is character-for-character
C048_S.md, and C048_req1.proof is C048_P.md. Actual response 1 says correct,
with empty critical_errors and gaps, for precisely (A)–(C); it is supplied
in full. Response 2 and req2c concern additional shield results, unused here.
The recorded DLMF E9/E10 pointer correction and stale unused amplitude pointer
remain preserved in the original C048_ACCEPT.md and are not silently edited.

Fixed remote binding for C048 files:
repository ddd99-debug/single-far-field-root,
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
prefix research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/.
Local filename C048_P.md maps to P.md, etc.
P.md SHA-256 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd;
S.md SHA-256 c30c32f81f82dc850809c96a80db51555ad438abad0a74b610b1a39f154a3519.
SOURCE_CHECK.json expands every exact path, byte count, SHA-256 and Git blob.
paper_id/arXiv_id: not applicable to these local artifacts.

### D4. Local analytic-set and physical-wall arguments

Source: data/c140.refs/C139_PROOF.md §§2.2–2.5 and §§3–6, with
C139_DEPENDENCIES.md and the actual bound response supplied.

Complete local analytic-set statement used: the proper zero set of finitely
many holomorphic functions on a complex surface has a relatively closed pure
one-dimensional part, locally represented by finitely many parametrized
nonconstant analytic branches. A connected component of that part is closed
and analytic in the surface. Local singular branches are handled by a finite
power substitution; this imposes neither a finite global sheet count nor a
proper coordinate projection. The supplied proof constructs the root
polynomial by contour integrals, removes repeated factors, uses finite local
monodromy, and removes bounded singularities of the resulting roots.

The precise subharmonic facts used are also reconstructed there:
a finite upper-semicontinuous locally bounded-above function satisfying disk
harmonic comparison is subharmonic; a bounded-above subharmonic function on
the entire plane is constant. C140 proves its own compact-end comparison,
global radius bound and floor envelope. It does not import the sphere's
zero-at-the-center boundary treatment.

Complete physical-wall facts used: smooth sound-soft exterior fields have
smooth exterior traces; zero Cauchy data on an open wall patch permit
distributional zero extension, elliptic regularity and analytic continuation,
so the actual normal derivative cannot vanish on any nonempty open patch.
At an off-axis point with nonzero normal derivative, a locally tangent
rotational field gives a transverse smooth meridian arc; the nonzero real
phase gradient and the analytic implicit function theorem make it analytic,
and complexification gives a common-zero germ. C140 restates these arguments
with its proved focal-complement continuation and its prolate Jacobian.

C139's sphere response, its positive sphere-radius law and its final B_all
are not premises for any new spheroidal estimate.

Fixed binding:
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
prefix research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/.
C139_PROOF.md maps to PROOF.md;
SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
The complete declared source bindings, not a transcript, define the bytes.
paper_id/arXiv_id: not applicable.

## New derivations and foundational facts

PROOF §§1–4 prove the spheroidal all-degree estimates, outgoing construction,
monodromy and physical continuation from the displayed equations.
The spherical j_l/h_l finite and power-series formulas are rederived there;
they are consistent with the supplied C139 formulas but require no missing
C059 or C138 file. No external research-paper theorem is imported.

Foundational facts used with their assumptions: compact selfadjoint spectral
theory and min-max for the closed forms above; bounded positive resolvent
bounds; the holomorphic identity and maximum principles; termwise derivatives
of normally convergent holomorphic sums; Cauchy estimates; ODE uniqueness and
Gronwall on compact nonsingular paths; the residue theorem and reduction of
order; real analytic implicit functions; local elliptic regularity for the
constant-coefficient Helmholtz equation; and the elementary smooth-surface
inverse function theorem. The Helmholtz analyticity can be seen by the
harmonic lift exp(ks)u(x). All are applied on the domains stated in PROOF.

## Unaccepted suggestions and unused bridge

The input TASK, MATH_NOTE and SOURCES, and the three new coordinator notes,
were read as unaccepted proposals. The manuscript independently proves its
claims. The coordinator's weaker P1 coefficient estimate is not a needed
premise. The compact-end suggestion agrees with the independently developed
floor argument and is checked in full in §5. The Wronskian denominator
proposal is not needed: §3.2 controls the normalized amplitude at infinity
by a compact-circle ODE estimate and the maximum principle. No quantitative
endpoint lower bound or a second-factorial denominator claim is assumed.

Native memory initialization and theorem retrieval were actually refused.
They were not retried or bypassed; the exact refusals are in TOOL_AND_RUN_RECORD.
No new verifier or Horizon request was dispatched by the author.

## First open arrow and scope

No unproved mathematical arrow is identified in the completed author
candidate after its self-audit. The open validation arrow is:
this exact frozen T_pro packet and all carrying source bytes ->
coordinator-dispatched independent native review.
This is not an accepted theorem until that review actually returns and is
adjudicated. No formalization or broader two-nonprolate uniqueness is claimed.


<!-- END EXACT SOURCE sources/consumer/sources/C140/candidate_001/DEPENDENCIES.md -->

## Exact historical source: sources/consumer/sources/C140/candidate_001/DOMAIN_AND_ENDS.md

UTF-8 bytes: 3427; SHA256: c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C140/candidate_001/DOMAIN_AND_ENDS.md -->
# C140 domains, phases, and all ends

This is a map of the proof's domains, not a substitute for PROOF.md.

| Object | Domain | Evidence and boundary treatment |
|---|---|---|
| S_n | Entire complex eta plane | High-degree leakage and normally convergent Legendre sum, §1 |
| Outgoing amplitude xi exp(-iqxi)R_n^+ | |xi|>sqrt(8), including infinity | Convergent Hankel-polynomial transform, §2.1 |
| R_n^+, r_n | Omega=C\[-1,1] | Combined endpoint monodromy cancellation, §2.2 |
| Complete W and W^sharp | Omega x C | Explicit factorial tails (4.3), both coefficient reflections on the same domain |
| U_tilde_E | R^3\Sigma | Analytic focal-distance composition, including the exterior axis, §4.1 |
| Actual competitor equality | G_D\Sigma | Segment-removal connectivity and actual Rellich/continuation, §6 |
| Common-curve compact closure over bounded eta disk | Subset of C^2 | Local radial bound (4.7); added radial values lie in [-1,1] |

The two logarithmic endpoint monodromies are not separately zero.
Reduction of order has residues 1/[2S_n(1)^2] and -1/[2S_n(-1)^2].
Parity cancels the combined period. Each nontrivial outgoing mode is
independent of the real regular solution (its nonzero real-axis flux proves
this), so individual endpoint logarithms need not disappear. No conclusion
about a minimum singular set of the summed actual field is drawn.

The interior points of the chosen cut are finite added boundary ends of the
complex radial domain. They are not additional physical singularities by
definition. Full-sum convergence or a field trace on the cut is not assumed.
Only the coordinate bound |xi|<=1 is used at these ends.

At common zeros the exact same coefficients give

    exp(±iqxi(eta-1))=A_out, A_out^sharp respectively,

and hence the all-degree bound

    |xi|exp(|Im(qxi(eta-1))|)
        <=C_A exp(b_A(1+2|eta|))     for |xi|>=r.

For |xi|<r the phase itself is bounded directly. Thus radial infinity is
excluded over each bounded eta disk, before any compact maximum argument.
The subsequent tanh comparison yields a global radial bound, even as eta
tends to infinity.

For the tanh comparison over |eta-1|<=R, the finite segment cost is

    |F_R|<=pi q/(4L(R+2))<=1/R.

It is retained, not replaced by zero. At eta=1 the quotient is explicitly
removable with value pi q xi/[8L(R+2)]. Its possible ramification is irrelevant
because the strict squared-coordinate-norm term treats every nonconstant
local parametrization, including vertical branches.

For the fiber comparison, u=log max(1,sup|xi|) is nonnegative. A harmonic
majorant with nonnegative boundary values is nonnegative inside, and therefore
each finite segment end satisfies |xi exp(-H)|<=1. Empty fibers have u=0.
Maximizing sequences with u>0 attain their maximum strictly outside the
segment. These are the exact points where the floor is needed.

No field value, field removability, analytic closure of the curve at the
segment, proper projection, finite global branching or radial graph is used.
The real condition b>1 makes the constant envelope positive, allowing an
attained maximum and constant-xi propagation. C048 is used only after that.

Remaining scope: the actual input is the axial prolate coefficient-one plane.
Nonaxial incidence, triaxial ellipsoids and arbitrary pairs of nonprolate CB
obstacles are not covered. All reference semiaxes and all frequencies k>0
within the declared scope are retained.


<!-- END EXACT SOURCE sources/consumer/sources/C140/candidate_001/DOMAIN_AND_ENDS.md -->

## Exact historical source: sources/consumer/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json

UTF-8 bytes: 2242; SHA256: 99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json -->
{"verification_report":{"summary":"The submitted proof is correct for the exact T_pro statement. Sequential verification of Sections 1–7 and the final theorem found no critical mathematical errors or proof gaps. The supplied C048 S/P, including Appendix F, and C139 PROOF/DEPENDENCIES were actually read; their carrying arguments were checked independently of historical verdicts. All 17 indexed source files match the declared byte counts and SHA-256 hashes, and C048's request matches its supplied statement and proof.\n\nSections 1–4 establish the all-degree angular estimates, factorial plane coefficients, convergent outgoing Hankel construction, paired endpoint monodromy cancellation, noncircular fixed-domain derivative bound, and scaled propagation. These justify the explicit full-sum tails, mixed derivatives, analytic continuation off the focal segment, and radiation of the actual coefficient-one field. The coefficient-reflected amplitude has the stated opposite phase, yielding (4.6) and (4.7).\n\nSection 5 correctly handles radial infinity, every added segment end with its nonzero coordinate value, empty fibers, ramification and all local branches. The floored envelope is upper semicontinuous and subharmonic; its positive constant and an attained maximum force constant xi. Only after obtaining the second whole confocal zero wall is the independently checked C048(A) exclusion applied to obtain xi=x0.\n\nSection 6 compares fields on the connected own exterior minus the segment without focal containment. Nonzero-Neumann off-axis wall points are dense and yield the required analytic meridian germs. Continuity, the surface inclusion argument and the complementary-component argument establish the whole boundary and material equality D=E.\n\nSupplementary formula checks agree with the prolate eigenvalue convention and outgoing Hankel normalization. [NIST DLMF 30.13](https://dlmf.nist.gov/30.13), [NIST DLMF 10.49](https://dlmf.nist.gov/10.49). The verdict covers every stated k, semiaxis and admissible competitor for the same axial plane; it makes no assertion about arbitrary pairs of nonprolate obstacles, novelty or Lean formalization.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
<!-- END EXACT SOURCE sources/consumer/sources/C140/final_001/review_001/ACTUAL_RESPONSE.json -->

## Exact historical source: sources/consumer/sources/C140/final_001/review_001/REQUEST_BINDING.json

UTF-8 bytes: 1255; SHA256: 064760f28160c969ce32f006bc91a986ffb9035a61280af4fd023aba3ef9e4b3.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C140/final_001/review_001/REQUEST_BINDING.json -->
{
  "at": "2026-10-15T11:41:33.671776+00:00",
  "request_bytes": 68605,
  "request_sha256": "37014792389d9efb06ff237f5e9ee3ed588249e4ecb3a189dc98e941be57e9cd",
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 2443,
      "sha256": "bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7"
    },
    {
      "file": "PROOF.md",
      "bytes": 43322,
      "sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0"
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 9573,
      "sha256": "84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4"
    },
    {
      "file": "DOMAIN_AND_ENDS.md",
      "bytes": 3427,
      "sha256": "c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f"
    }
  ],
  "full_originals_supplied_locally": true,
  "dependency_provision_sha256": "a54720259623db43c9010be3537c81c727946f26439b465f42f4806e76ea2fdb",
  "attempt": 1,
  "automatic_retry": false,
  "requested_model": "gpt-6-astra",
  "requested_effort": "ultra",
  "backend_identity_beyond_metadata": "UNKNOWN",
  "timeout_seconds": 3600,
  "max_native_inflight": 1,
  "max_active_model_roles": 3,
  "new_context": true,
  "not_blind_discovery": true
}

<!-- END EXACT SOURCE sources/consumer/sources/C140/final_001/review_001/REQUEST_BINDING.json -->

## Exact historical source: sources/consumer/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json

UTF-8 bytes: 467; SHA256: 8635a170c7f41deea7e6f44d3ed724775af86ae92bb0347e76ffb21311bc8076.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json -->
{
  "at": "2026-10-15T11:49:54.079138+00:00",
  "native_run_id": "20261015T114133Z_bedc304362fe",
  "native_verification_bytes": 2284,
  "native_verification_sha256": "b986fb8e11d22abd1a40329ea7ece1875c6c3145176a2256107afbc10e8bad5b",
  "api_response_sha256": "99322709707508302b5bc0b92d224028d0ddb11a25d5daacce50433c0f633d06",
  "semantic_match": true,
  "verdict": "correct",
  "scope": "Only the bound immutable packet; no global CB or Lean promotion"
}

<!-- END EXACT SOURCE sources/consumer/sources/C140/final_001/review_001/NATIVE_RETURN_BINDING.json -->

## Exact historical source: sources/consumer/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json

UTF-8 bytes: 1159; SHA256: ca1f5fecd3810ca46ae6ebef1bbece3915ea35da4199311df0a19a9d39507d1a.

<!-- BEGIN EXACT SOURCE sources/consumer/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json -->
{
  "at": "2026-10-15T11:49:42.702714+00:00",
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 2443,
      "sha256": "bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7",
      "current_sha256": "bedc304362fe5eae80b194d921397efd3981768cdad0f00376c5c4ddfbb03df7",
      "unchanged": true
    },
    {
      "file": "PROOF.md",
      "bytes": 43322,
      "sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0",
      "current_sha256": "9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0",
      "unchanged": true
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 9573,
      "sha256": "84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4",
      "current_sha256": "84fcf418b4c68a8f49e27b1e917d4289cfc05712d0bd492a0691eea152d9dfa4",
      "unchanged": true
    },
    {
      "file": "DOMAIN_AND_ENDS.md",
      "bytes": 3427,
      "sha256": "c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f",
      "current_sha256": "c5c2adcdd1676620f90304c559fb62f41b5cfd2dda8645554d75fff78c3dc26f",
      "unchanged": true
    }
  ]
}

<!-- END EXACT SOURCE sources/consumer/sources/C140/final_001/review_001/FINAL_PACKET_BINDING.json -->

## Exact historical source: sources/C140_dependencies/C048_S.md

UTF-8 bytes: 3062; SHA256: c30c32f81f82dc850809c96a80db51555ad438abad0a74b610b1a39f154a3519.

<!-- BEGIN EXACT SOURCE sources/C140_dependencies/C048_S.md -->
# Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let

 E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.

These are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set

 xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),
 omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.

(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.

(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has

 Z={v in E: v=0 on the WHOLE partial E_b} nonzero.

In fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.

(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle

 C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.

It is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.

Scope: this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.

<!-- END EXACT SOURCE sources/C140_dependencies/C048_S.md -->

## Exact historical source: sources/C140_dependencies/C048_P.md

UTF-8 bytes: 29812; SHA256: 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd.

<!-- BEGIN EXACT SOURCE sources/C140_dependencies/C048_P.md -->
# Full carrying proof for the exact selected statement

# Appendix F: actual outgoing foundation (complete frozen text)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




# Complete independent argument for the confocal design

## 1. Geometry and the exact fixed-frequency operator

We use the symbols and fixed original k,d,c of the final statement. Write q=kc>0 and P(xi)=xi^2-1. The map

 X(xi,omega)=(c sqrt(P) omega_1,c sqrt(P) omega_2,c xi omega_3)

is a smooth diffeomorphism from (1,infinity) times S^2 onto R^3 minus the focal segment. Its inverse is the displayed distance formula in the statement. Indeed squaring the two focal distances gives the usual sums and differences 2c xi and 2c eta, and the defining ellipsoid identity gives |omega|=1. Conversely substitution recovers both distances. This also proves one-to-one coverage. All formulas are smooth off the focal segment: the distances to the two foci are smooth away from them, xi>1, and division by sqrt(P) is harmless. This product description includes BOTH physical axes through ordinary sphere charts; the longitude chart alone is not the definition at a pole.

Away from the poles, in (xi,eta,phi) with omega=(sqrt(1-eta^2)cos(phi),sqrt(1-eta^2)sin(phi),eta), direct differentiation of X gives the diagonal metric

 h_xi^2=c^2(xi^2-eta^2)/P,
 h_eta^2=c^2(xi^2-eta^2)/(1-eta^2),
 h_phi^2=c^2 P(1-eta^2),
 dx=c^3(xi^2-eta^2)d xi d eta d phi.

The orthogonal-coordinate divergence formula follows by the change of variables in integral grad u dot grad test. Multiplying (Delta+k^2)u by c^2(xi^2-eta^2) gives

 [partial_xi(P partial_xi)+Delta_(S^2)+(1/P)partial_phi^2+q^2 xi^2-q^2 eta^2]u=0.       (1)

Here the coefficient splitting is the EXACT identity

 (xi^2-eta^2)/(P(1-eta^2))=1/P+1/(1-eta^2).

The operator in (1) is smooth on each (1,infinity) times S^2: partial_phi is the smooth infinitesimal axial rotation field, including its zeros at the poles. Thus the calculation on the dense longitude chart extends across both axes by continuity for smooth functions, and distributionally by the product-coordinate change of variables. No singular axis boundary condition has been omitted.

## 2. Complete angular eigenbasis, including every azimuthal mode

On L2(S^2) define the nonnegative form

 b(Y,Z)=integral_(S^2)(grad Y dot grad conjugate(Z)+q^2 eta^2 Y conjugate(Z)), domain H1(S^2).

It defines A_q=-Delta_(S^2)+q^2 eta^2. Here are the compactness and spectral details needed below. The usual harmonic homogeneous polynomials restricted to the sphere give an orthonormal basis with eigenvalues l(l+1). Completeness follows because every polynomial restricts to a sum of spherical harmonics (successively subtract multiples of |x|^2 to remove its Laplacian), while polynomials are dense in continuous functions on the sphere and hence in L2. Polynomial density can be obtained by extending a continuous sphere function to a cube and using the multivariable Bernstein polynomial approximation. The squared L2 tail above angular order N of an H1-bounded set is at most [N(N+1)]^-1 times its gradient energy. Finite head compactness therefore proves H1(S^2)->L2(S^2) compact. The integration-by-parts identity for the harmonic polynomials extends by density to H1.

The form b+the L2 inner product is coercive and bounded on H1. Its Riesz solution operator from L2 to H1, followed by the compact inclusion into L2, is compact, positive, selfadjoint and injective with dense range. The compact selfadjoint spectral construction is obtained by successively maximizing its quadratic form on orthogonal complements; a remaining nonzero operator would have a positive maximum and another eigenvector, while compactness forces the eigenvalues to tend to zero. This yields a complete orthonormal eigenbasis of A_q, with real eigenvalues Lambda_j>=0, finite multiplicity and only finitely many Lambda_j below any fixed bound. Each eigenfunction is smooth. For this last assertion, in a smooth sphere chart the equation is uniformly elliptic with smooth coefficients. Tangential difference quotients of a localized weak equation give H2, and successive differentiated equations give H^(r+2) from H^r; finite charts and Sobolev embedding give smoothness. This is the same fixed-chart elliptic estimate mechanism proved for the actual physical fields in the appended foundation, with no varying geometry estimate.

A_q commutes with the unitary axial rotation group. Each of its finite-dimensional eigenspaces is therefore a unitary representation of the circle. A commuting family of unitary finite matrices has a simultaneous orthonormal diagonalization; each resulting continuous character of the circle is exp(i m phi) for an integer m. Consequently the basis can be chosen so that

 A_q Y_j=Lambda_j Y_j, partial_phi^2 Y_j=-m_j^2 Y_j, m_j in Z.                (2)

This includes both signs of m and every multiplicity. Completeness is in the WHOLE sphere space, not just in the zonal subspace. Individual Y_j and all their angular derivatives are bounded on the compact sphere, including its poles.

There is also a nonzero smooth REAL ZONAL eigenfunction Y_0. To obtain one without assuming a special-function expansion, restrict b to the nonzero closed zonal subspace. The same compact selfadjoint construction supplies a real eigenfunction there. The circle average of any test function is zonal, and both b and the L2 pairing against a zonal function equal their pairings against that average. The restricted weak eigen-equation therefore holds against all tests. The same elliptic regularity proves smoothness on the whole sphere. Its eigenvalue will be denoted Lambda_0; no positivity or simplicity of this angular eigenvalue is needed.

Normalization check against the retrieved primary formulas: DLMF 30.13.E9 and Dunster arXiv:1601.00699, equation(1.20), write their angular equation using lambda_D+q^2(1-eta^2). Our eigenvalue is Lambda=lambda_D+q^2, NOT lambda_D. All estimates below use our nonnegative Lambda. These references check the formulas; their special-function asymptotic theorems are not proof premises here.

## 3. Whole-shell energy eliminates the full high tail exactly

Suppose a smooth Helmholtz field U on a neighborhood of the closed shell a<=xi<=b has zero trace on xi=a,b. Smooth up-to-boundary traces from either side suffice. Pull it back by X and define its COMPLETE angular coefficients

 r_j(xi)=integral_(S^2) U(X(xi,omega)) conjugate(Y_j(omega)) d omega.

They are smooth in xi, including one-sided derivatives at the endpoints. Testing (1) against Y_j and using (2) yields

 (P r_j')'+[q^2 xi^2-Lambda_j-m_j^2/P]r_j=0,
 r_j(a)=r_j(b)=0.                                                       (3)

Integration of (3) times conjugate(r_j), with its exact zero endpoint values, gives

 integral_a^b P|r_j'|^2 + integral_a^b(Lambda_j+m_j^2/P)|r_j|^2
       =q^2 integral_a^b xi^2|r_j|^2 <=q^2 b^2 integral_a^b |r_j|^2.       (4)

Every coefficient with Lambda_j>q^2 b^2 is therefore identically zero. Since there are only finitely many remaining indices, completeness of the full angular basis gives the EXACT finite identity U=sum_j r_j Y_j on the shell. Equality first holds in L2 on each sphere; both sides are smooth, so it is pointwise and hence an identity on the open shell. There is no cutoff error, finite-data approximation, omitted azimuthal mode or inference from a small numerical residual.

## 4. The finite field continues on the ACTUAL exterior and decays

For each remaining index, equation(3) has smooth real coefficients and P>0 on (1,infinity). Initial data at any interior point continue uniquely over every compact subinterval of that interval; the first-order linear system estimate precludes finite-interval blowup. Thus r_j extends to all xi>1. The resulting finite V=sum r_j(xi)Y_j(omega) is a smooth Helmholtz field on the complement of the focal segment, by (1) and the smooth product coordinates. No continuation through the focal segment is asserted or needed.

For completeness ALL solutions of each fixed radial equation have the decay needed here, irrespective of incoming/outgoing phase. Put v=sqrt(P)r_j. Removing the first derivative gives

 v''+[q^2+W_j(xi)]v=0,
 W_j=(q^2-Lambda_j)/P+(1-m_j^2)/P^2.                                  (5)

For example, if B=2xi/P, then B'/2+B^2/4=-1/P^2, which verifies the last sign and the m term directly. W_j is real and integrable on every [xi_0,infinity), xi_0>1. For complex v the positive energy E=|v'|^2+q^2|v|^2 obeys

 |E'|=| -2 W_j Re(v conjugate(v')) | <= (|W_j|/q)E.

Integrating this scalar inequality gives a finite bound on E. Hence r_j=O(1/xi). Since only finitely many j remain and |x|^2=c^2(xi^2-1+eta^2), V=O(1/|x|) uniformly in physical direction at infinity. This proof is at the original fixed q, not a large-frequency approximation or an exchange of a mode cutoff with infinity.

Now take the ACTUAL U_a for D_a in statement(A), and suppose it has zero WHOLE trace on partial E_b. The free shell E_b minus closure(E_a) contains no C, so section3 applies; the actual zero trace at partial E_a and fixed boundary regularity are supplied by the physical Dirichlet problem. The focal segment is strictly inside E_a. Therefore V is defined on the entire connected G_a=R^3 minus closure(D_a). U_a-V solves Helmholtz there and is zero on the open shell. Unique continuation gives U_a=V throughout G_a. For clarity, the constant-coefficient continuation fact follows by lifting w(x) to exp(ks)w(x), which is harmonic in four real variables; harmonic mean-value derivative estimates imply local analyticity, and overlapping balls propagate zero on a connected domain.

The actual field also obeys U_a=p+s_a with s_a outgoing and s_a=O(1/|x|) uniformly at infinity, by the full outgoing foundation appended below. Since |p|=1, this contradicts V=O(1/|x|). C has not been deleted: it is still part of G_a's excluded boundary, and the continuation took place only in this actual connected exterior, never inside C or in an inaccessible cavity. No normal-derivative source was set equal to zero from a moment identity.

If D_a,D_b had equal full complex far fields, the difference of their scattered fields would be outgoing with zero far field in G_b. The Rellich expansion and connected-exterior continuation in the complete foundation make the fields equal in G_b. Since closure(C) is separated from E_b, U_a is smooth through partial E_b. U_b has zero whole exterior trace there, so equality implies U_a=0 on all of that surface. The preceding contradiction proves the far-field assertion. Smoothness also implies that its L2 residual cannot be zero. This proves(A), with the same coefficient-one p throughout.

## 5. An exact excited cavity with a WHOLE internal zero wall

Choose any a>1 and the real smooth zonal eigenfunction Y_0 from section2. Let R be the real solution on xi>1 of

 (P R')'+[q^2 xi^2-Lambda_0]R=0, R(a)=0, R'(a)=1.                       (6)

Its nontriviality is fixed by these exact initial data. Every zero in xi>1 is simple, because value and first derivative both zero would force the linear ODE solution to vanish identically. There are infinitely many zeros tending to infinity, as the following elementary oscillation argument shows. For v=sqrt(P)R, equation(5) has Q=q^2+W>=q^2/2 for all sufficiently large xi. Set q_0=q/sqrt(2). The vector (v,v'/q_0) is never zero, so it has a continuous lifted polar angle with v=rho sin(theta), v'=q_0 rho cos(theta). Differentiating these two identities and using v''=-Qv gives

 theta'=q_0 cos^2(theta)+(Q/q_0)sin^2(theta)>=q_0.

Thus theta crosses all sufficiently large multiples of pi, yielding infinitely many simple zeros. At a, R'(a)=1 gives a right interval with R positive and no zeros; zeros have no finite accumulation by uniqueness and continuity of R'. Accordingly the first zero b>a and the next h>b exist and satisfy 1<a<b<h exactly. No decimal root or precision assumption is needed.

The field v_0(X(xi,omega))=R(xi)Y_0(omega) is smooth and nonzero in the bounded connected cavity Omega=E_h minus closure(E_a), including the axes, and has zero whole traces at xi=a,b,h. It lies in H_0^1(Omega) and solves -Delta v_0=k^2 v_0. Therefore it is in the COMPLETE Dirichlet eigenspace E and in Z. The compactness/spectral argument for this bounded smooth domain is the usual form construction spelled out here: extend H_0^1 functions by zero into a containing cube; Fourier tail bounds make the inclusion in L2 compact, and the shifted gradient form is coercive. Its compact positive selfadjoint inverse has a complete eigenbasis with finite multiplicities, by the maximizing argument from section2. Hence the complete E and its trace kernel Z are well defined and finite dimensional even if other modes share k^2.

Since R changes sign across its simple zero b and Y_0 is a real nonzero function somewhere, v_0 changes sign on two open subsets of the connected cavity. A lowest Dirichlet eigenfunction has no such sign change. Here is the needed positivity argument, rather than an assumed spectral simplicity. A real Rayleigh minimizer may be replaced by its absolute value preserving the norm and energy. The nonnegative minimizer obeys -Delta w=lambda_1 w and is smooth; lambda_1>0 follows from the cube Poincare inequality. On any interior ball the Laplace Green representation expresses w as the nonnegative harmonic extension of its boundary values plus the positive Green potential of lambda_1 w. If w has an interior zero, both nonnegative terms there vanish, so w vanishes on that ball; unique continuation makes it zero everywhere, a contradiction. Thus |w| is strictly positive inside. Every real lowest eigenfunction has constant sign. The sign-changing v_0 therefore cannot have eigenvalue lambda_1. This proves the excited assertion in(B). It asserts neither a physical incident wave for v_0 nor excitation of this auxiliary cavity field by p.

## 6. Actual analytic apertured obstacles for this excited design

Let Delta=ell-h and g(xi)=(xi-h)(ell-xi). The inequality defining C_epsilon is supported strictly in h<xi<ell, where the focal segment is absent. On this region g(1-eta) is a real analytic physical function. At its positive level epsilon^2, g>=epsilon^2/2; thus the level is separated from both xi=h and xi=ell, so there are no boundary pieces on these end surfaces. Its only possible angular critical points are the poles eta=+1,-1. The north pole has value zero and is excluded. At the south pole the radial derivative is 2g'(xi), which vanishes only at xi=(h+ell)/2; its value is Delta^2/2, larger than epsilon^2 under the stated bound. At all other points the angular gradient is nonzero. Thus the positive level is regular everywhere, including both axes in physical coordinates. It is compact and its defining gradient does not vanish. The implicit function theorem proves a smooth real analytic two-sided hypersurface bounding the strictly positive side, hence a bounded one-sided analytic obstacle.

Its interior is connected: at fixed xi rotate toward eta=-1, increasing 1-eta and remaining in the strict superlevel. The allowed xi at eta=-1 are exactly the one interval 2g(xi)>epsilon^2, so the south-axis path connects these points. Its complement admits a free aperture around the north axis eta=1. More explicitly, a point with h<xi<ell outside closure(C_epsilon) can be moved at fixed xi toward eta=1, monotonically decreasing g(1-eta), and then moved along the north axis to arbitrarily large xi. A point outside E_a with xi<h can first move on its constant-xi ellipsoid toward the north axis, without encountering either E_a or C_epsilon, and then move outward there. Points with xi>ell are already in the obstacle-free outer region. Boundary-level cases are not exterior points; the same paths for every actual exterior point have strict margin from the obstacle. This proves connectedness of the open exterior of E_a union C_epsilon. The identical argument with b in place of a proves it for E_b union C_epsilon. Standard sphere charts cover the axis endpoints of these paths. No limiting disconnected region has been used as an original exterior.

The components are separated, and closure(E_b) lies strictly inside E_h. Both unions are therefore bounded one-sided analytic original obstacles. For xi<ell the coordinate norm identity gives |x|<c ell, proving fixed bounded support. Their volume difference is precisely E_b minus closure(E_a), since the same C_epsilon is disjoint from both. Its volume is positive: |E_t|=(4pi/3)c^3 t(t^2-1), strictly increasing for t>1. The complete actual scattering solutions for each positive epsilon exist and are outgoing by the appended foundation, with exactly the prescribed p. Apply(A) to this C_epsilon to obtain the strict positive residual and unequal full data at every positive aperture. This proves(C). No conclusion about epsilon->0 amplitudes, resonance detuning or a uniform residual lower bound is extracted from this argument.

## 7. Dependency, literature and reproduction boundary

All new spectral, geometric, oscillation, continuation and radial-decay arguments are supplied in sections1--6. The complete fixed-obstacle outgoing foundation F is included byte-exact before this argument. Only its actual existence/uniqueness, fixed-boundary regularity, O(1/r) outgoing behavior and full Rellich implication are used. Its parameter-analyticity clauses are unused. The alternative forward-reference to an amplitude identity is unnecessary: F includes its full Wronskian proof. No assertion is imported from a historical correct verdict or a missing parent.

Primary formula records: NIST Digital Library of Mathematical Functions, chapter30, sections30.13(i)--(v), equations30.13.E6,E9,E10 (https://dlmf.nist.gov/30.13); paper_id DLMF30.13, theorem_id not applicable, arXiv not applicable. The specific checked formulas are exactly the metric/Laplacian/separated equations displayed in sections1--2, with Lambda=lambda_D+q^2. T. M. Dunster, Asymptotics of Prolate Spheroidal Wave Functions, paper_id arXiv:1601.00699v3, equations(1.1),(1.20),(2.1), theorem_id not applicable, was downloaded and its local definitions and first-derivative-removal computation read. Its gamma->infinity, bounded-m asymptotic theorems are NOT used for our fixed-q/all-m argument. Equation(2.1), after the eigenvalue shift, matches(5). Our integrable-potential energy proof establishes the needed statement for ALL radial solutions independently, without its Floquet/Bessel-series or other uninspected parent results.

Reproduction is analytic: check the coordinate differentiation and eigenvalue shift; reconstruct the compact angular spectral basis; integrate every radial equation with BOTH exact wall values; apply the finite radial energy estimate on the actual connected exterior; construct the consecutive zeros by the displayed Prüfer equation; and check the explicit positive-level gradient and exterior paths. There is no numerical certificate, chosen finite cutoff, claimed interval computation or package dependency. build.py materializes the exact statement/proof/request using UTF-8 write_bytes and copies only F from the frozen source. Checksums locate the artifacts but are not mathematical premises.

First unsupported extension: nonconfocal whole-wall conditions do not give the separate endpoint equations r_j(b)=0 for a single common b. Thus(4), and the finite angular conclusion, cannot simply be applied to arbitrary original pairs. A nonzero element of the constructed Z is an auxiliary cavity eigenfield, not an ACTUAL forced-plane amplitude. The actual endpoint has been excluded for this confocal design only. No terminal original success follows.


# Main selected theorem

## statement

# Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let

 E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.

These are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set

 xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),
 omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.

(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.

(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has

 Z={v in E: v=0 on the WHOLE partial E_b} nonzero.

In fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.

(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle

 C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.

It is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.

Scope: this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.

## proof

Part(A) is established in sections1--4, part(B) in section5 and part(C) in section6, using the complete included foundation F. Section7 records exact dependencies and limitations. No other assertion is included.

<!-- END EXACT SOURCE sources/C140_dependencies/C048_P.md -->

## Exact historical source: sources/C140_dependencies/C048_resp1_body.json

UTF-8 bytes: 4332; SHA256: 6d843df31e8b7892c9d4dd23b85fa409cedbd5258318c8c9e113953a8ce763b8.

<!-- BEGIN EXACT SOURCE sources/C140_dependencies/C048_resp1_body.json -->
{
  "statement": "# Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion\n\nFix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let\n\n E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.\n\nThese are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set\n\n xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),\n omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.\n\n(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.\n\n(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has\n\n Z={v in E: v=0 on the WHOLE partial E_b} nonzero.\n\nIn fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.\n\n(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle\n\n C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.\n\nIt is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.\n\nScope: this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.\n",
  "verification_report": {
    "summary": "PROVED for the exact selected statement (A)-(C). Sequential verification of Appendix F and sections 1-7 found no critical mathematical errors or proof gaps. The full angular basis and two whole-wall conditions yield an exact finite expansion; radial decay and continuation in the actual connected exterior then contradict the prescribed plane wave. Consecutive simple radial zeros construct a sign-changing member of the full cavity eigenspace, and the analytic aperture obstacles satisfy the required geometry for every allowed positive epsilon. Primary formula checks confirm Lambda=lambda_D+q^2 and equation (5): [DLMF 30.13](https://dlmf.nist.gov/30.13), [Dunster, equations (1.1), (1.20), (2.1)](https://arxiv.org/pdf/1601.00699v3). The DLMF angular pointer should read E10 rather than E9, and the unused amplitude-identity pointer is stale; neither affects a mathematical inference. This verdict establishes only the stated confocal nonattainment result, not general uniqueness, a uniform residual bound, or a resonant-limit claim.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": "",
  "endpoint": "http://127.0.0.1:8092/verify"
}

<!-- END EXACT SOURCE sources/C140_dependencies/C048_resp1_body.json -->

## Exact historical source: sources/C140_dependencies/C048_ACCEPT.md

UTF-8 bytes: 2864; SHA256: b0d9094c3cb403fc4a190c39f9f7d23d1cc317ce2e4ff9efef1a355168edbcfb.

<!-- BEGIN EXACT SOURCE sources/C140_dependencies/C048_ACCEPT.md -->
# Author acceptance — phase038

After inspecting the complete carrying F/A/G proofs and BOTH complete actual returned reports, I accept exact req1 S/P(A-C) and exact req2c S2b/P2c(A-D), and only those scopes. Each fresh native request returned correct with zero critical errors and gaps. Both actual verifier health reads explicitly exposed gpt-6-astra and reasoning_effort ultra. Hidden backend identity remains UNVERIFIED. BIND checks exact local request/proof strings and both returned representations; it is not a mathematical premise or a claim of private service-prompt inspection.

The accepted new physical estimate controls the ACTUAL fixed-plane solution in the exact tapered confocal shields at every closed-cavity resonance, with all multiplicities. The complete real outward collar supplies a polynomial gap through the full outer normal-trace Gram and min-max. Actual curved-passage energy gives exponential suppression, and exact inner/outer cutoff equations retain the entire prescribed plane load and both volume commutators. Absorption bounds the unnormalized field and makes its fixed cavity mass vanish. No Z=0, simple spectrum, pointwise normal nonvanishing or arbitrary-load substitution is used.

The separate accepted confocal exclusion uses all angular modes, exact whole-wall conditions, radial decay and continuation only in the actual connected exterior. It applies with arbitrary common outside obstacles. The constructed excited cavity eigenfield and actual aperture obstacles do not give an original counterpair. The spectral-cutoff idea, classical separation and standing outgoing foundations are antecedents rather than new discoveries.

The first request's DLMF angular citation E9 should be E10. Submitted bytes and its actual correct verdict remain unchanged. P2c corrects that single pointer; the underlying formulas and eigenvalue shift were already correct. The unused F amplitude pointer is stale, but its complete Wronskian alternative is the actual carrying proof. All earlier unsubmitted versions are retained. S2b is the exact statement used in req2c; only its earlier pairing with P2b/req2b was unsubmitted. No wrong mathematical verifier return occurred in this phase.

ATTACK and LIT remain author-only outside both theorem statements. In particular neither a tuned-collar geometry nor a high-angular target derivative constructs a nonconfocal second zero wall. The actual field estimate is for fixed geometry parameters and does not classify epsilon-dependent tuning. No source is erased and no disconnected limiting exterior is accepted as an original obstacle.

Original Goal ACTIVE/UNRESOLVED. No full-class uniqueness, exact distinct admissible same-plane pair, final nonauthor original audit or original formalization is accepted. This is scoped native author acceptance, not root original-goal adjudication.

<!-- END EXACT SOURCE sources/C140_dependencies/C048_ACCEPT.md -->

## Exact historical source: sources/C140_dependencies/C139_PROOF.md

UTF-8 bytes: 37249; SHA256: 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.

<!-- BEGIN EXACT SOURCE sources/C140_dependencies/C139_PROOF.md -->
# C139 — B_all: full physical closure and explicit predecessor interface

Complete author candidate for a new independent review. No C139 correct return exists at this freeze. The mathematical proof below uses the exact full-mode sphere field and the audited intermediate C138 positive-radius law; it does not apply the narrower final theorem T_sph as a black box. The full original C138 and C059 texts accompany this proof in the review packet with byte bindings.

## 1. Field, notation and exact imported statements

Let k>0, d∈S², a>0 and c∈R³. Put A=ka, r=|x-c|, t=kr, μ=(x-c)·d/r and z=tμ. Let j_l,y_l be the spherical Bessel functions with j_0(t)=sin(t)/t, y_0(t)=-cos(t)/t and the usual recurrence v_{l+1}=(2l+1)v_l/t-v_{l-1}; let h_l=j_l+i y_l and let P_l be the Legendre polynomial normalized by P_l(1)=1. Define

    a_l(A)=(2l+1)j_l(A)/h_l(A),
    Q_l(w)=sum_{m=0}^l (l+m)!/[m!(l-m)!] (w/2)^m,
    B_A(t,z)=sum_{l=0}^∞ a_l(A) Q_l(i/t)P_l(z/t),
    V_A(t,z)=exp(iz)+i exp(it) B_A(t,z)/t,
    W_A(t,μ)=V_A(t,tμ).                                      (1)

All sums retain every nonnegative angular degree. The Wronskian j_l y_l'−j_l' y_l=t^{-2} implies h_l(A)≠0 for every real A>0. On real t>0 the same function is

    W_A(t,μ)=sum_{l=0}^∞ (2l+1)i^l
        [j_l(t)−j_l(A)h_l(t)/h_l(A)]P_l(μ).                  (2)

The mathematical continuation of the ball's total field is

    Ũ_B(x)=exp(ik d·c) W_A(k|x-c|,(x-c)·d/|x-c|), x≠c.     (3)

The constant factor in (3) restores exactly p(x)=exp(ik d·x), with coefficient one. It does not change the incident data.

**P1 (complete response and continuation).** For every A>0, (1) is holomorphic on C*×C, (2) converges with every finite derivative on compact punctured real sets, and (3) is a real analytic solution of (Δ+k²)Ũ_B=0 on R³\{c}. Its restriction to r>a is the actual total field of the sound-soft ball. It is invariant under rotations about c+R d and equals p+O(1/r) in the real far region. In particular it is not identically zero. Define

    W_A^sharp(t,μ)=overline(W_A(overline(t),overline(μ))).      (4)

This is holomorphic on C*×C and equals the complex conjugate of W_A at real arguments.

P1's exact source is C138_PROOF_PACKET_002.md §§1–2, together with C059_P.md/C059_P_BODY.md §§1–2 and §6 for the real smooth convergence, outgoing condition and physical identification. These are all supplied in full. Their fixed commits, full paths and hashes are in DEPENDENCIES.md and SOURCE_CHECK_001.json. This is a scoped mathematical dependency, not an inference from their acceptance labels.

**P2 (positive-radius common-germ classification).** Fix any A>0. If a nonconstant holomorphic curve germ γ:(Δ,0)→C*×C satisfies W_A∘γ=W_A^sharp∘γ=0 and its t-coordinate at 0 is a positive real number b, then b=A. There is no upper bound assumed on b. There is no hypothesis concerning an obstacle, its position, its center, a proper coordinate projection, global sheet number, a single-valued radial graph, or removability at t=0.

P2 is precisely the intermediate conclusion of C138_PROOF_PACKET_002.md §§3–9, reconstructed below to check the claimed range. C138's separate physical §§10–11 and its final strictly nested T_sph are not imported for C139's physical comparison.

## 2. Reconstruction and scope audit of P1/P2

### 2.1 Full-mode estimates and the two phases

The elementary radial formulas used in the supplied proofs are

    j_l(t)=t^l/(2l+1)!! sum_{m≥0}
       (-1)^m t^{2m}/[2^m m! product_{r=1}^m(2l+2r+1)],
    h_l(t)=(-i)^{l+1}exp(it)Q_l(i/t)/t.                       (5)

The first follows by the radial ODE and the second by the recurrence and the l=0,1 initial values. Rodrigues' formula and integration by parts give exp(itμ)=Σ(2l+1)i^l j_l(t)P_l(μ), yielding (2). The finite expression for h_l gives the positive identity

    |h_l(A)|²=sum_{m=0}^l
      (2m)!(l+m)!/[4^m(m!)²(l-m)!] A^{-2m-2}.                (6)

For example, writing |A h_l(A)|²=Σb_m A^{-2m} in the differentiated radial ODE gives b_0=1 and b_m=(2m−1)[l(l+1)−m(m−1)]b_{m-1}/(2m), which proves (6). Its last term and the absolute series for j_l imply

    |a_l(A)|≤A exp(A²/6)(A²)^l/(l!)².                       (7)

For T=|t|>0 and M=2|z/t|+1, the Legendre recurrence gives |P_l(z/t)|≤M^l. The finite polynomial satisfies |Q_l(i/t)|≤(1+l/T)^l≤2^l[1+(l/T)^l] for l≥1. Using Σx^l/(l!)²≤exp(2√x) and Σx^l l^l/(l!)²≤exp(ex), including l=0, gives

    |B_A(t,z)|≤K_A(T,M),
    K_A(T,M)=A exp(A²/6)
       [exp(2√2 A√M)+exp(2e A² M/T)].                       (8)

These majorants sum uniformly on compact subsets of C*×C, so the series is holomorphic with all local holomorphic derivatives. The real composition in (3) is analytic even on the rotation axis away from c, since r is real analytic there. The separated summands satisfy Helmholtz, and compact derivative convergence passes the equation to the sum.

For physical identification, C059's full outgoing estimate uses (5): on r≥a, the term m=l−p in Q_l(i/(kr)) relative to its top absolute term at kr=A is bounded by (2A)^p/p!. Combined with (7) or the sharper double-factorial estimate, this gives a summable factorial majorant for r times every scattered mode, with any fixed derivatives gaining only polynomial factors in l. The series obeys radiation and cancels the whole trace at r=a. Exterior Dirichlet uniqueness identifies it with the ball field. On real t→∞, |μ|≤1, (8) also gives the uniform scattered bound O(1/t). Thus P1 retains the full outgoing response, including the infinite tail.

Define B_A^sharp by conjugating coefficients and replacing i/t with −i/t; the corresponding V_A^sharp is exp(−iz)−i exp(−it)B_A^sharp(t,z)/t. At a common zero of W_A and W_A^sharp, with g=(μ−1)t, their two equations give exactly

    exp(ig)=−i B_A(t,tμ)/t,
    exp(−ig)= i B_A^sharp(t,tμ)/t.                            (9)

Neither equation divides by an angular coefficient or by a derivative. Since each exponential is nonzero, both B factors are nonzero at that point. Taking the larger modulus in (9) gives

    T exp(|Im((μ−1)t)|)≤K_A(T,2|μ|+1).                       (10)

For |μ|≤R, this yields |t|≤H_A(R), where

    H_A(R)=max{1,A exp(A²/6)[exp(2√2 A√(2R+1))
                                  +exp(2e A²(2R+1))]}.

Indeed use T≥1 in (10), and otherwise T<1. Taking logarithms when T≥1, and using |(μ−1)t|≤1+|μ| when T<1, also gives

    |Im((μ−1)t)|≤L(1+|μ|),
    L=1+|log(2A)|+A²/6+4A+4e A².                            (11)

These bounds apply to every complex common zero, with no lower bound on |t|.

### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.

### 2.3 Compact comparison including arbitrary center ends

For any bounded μ-disk Ω, take

    K=closure in C² of { (μ,t)∈C : μ∈closure(Ω) }.

The local bound H_A makes K compact. Every point of K with t≠0 belongs to C by its relative closedness in M; only t=0 points can have been added. Suppose F is holomorphic on a neighborhood of the indicated nonzero portion of C, continuous on K, zero at all its added t=0 points, and |F|≤b_0 on C over ∂Ω. Then |F|≤b_0 over Ω.

To prove this, if |F(p)|>b_0 choose b'>b_0 with 0<b'<|F(p)|. Let N bound |μ|²+|t|² on K and choose ε>0 with εN<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+ε(|μ|²+|t|²), with log 0=−∞,

attains a finite maximum on K. It cannot attain it at a zero of F, a center end or over ∂Ω. Hence a maximum occurs at a nonzero point of C over Ω. On a nonconstant local branch through that point, log|F| is harmonic nearby and the squared-norm term has Laplacian 4ε times the sum of the squared coordinate derivatives. The pullback is subharmonic and has a local maximum, so would be constant. Its Laplacian is not identically zero on a neighborhood, since the branch is nonconstant. This contradiction proves the comparison. A ramified branch may have zero derivative at its origin; nonconstancy still makes the squared derivative nonzero somewhere arbitrarily nearby, which is all that the argument requires.

No sequence escapes to |t|=∞ over this disk. All t→0 limits are included, with no asserted continuation of W_A through them. This is the precise compactness used below.

### 2.4 Uniform radius bound

On |μ−1|≤R set L_R=L(R+2), g=(μ−1)t and

    F_R(μ,t)=tanh(πg/(8L_R))/(μ−1),
    F_R(1,t)=πt/(8L_R).                                     (12)

Equation (11) implies |Im g|≤L_R. The tanh argument has imaginary part at most π/8, so it has no pole on a neighborhood of this curve set and its modulus is at most 1, by

    |tanh(x+iy)|²=(sinh²x+sin²y)/(sinh²x+cos²y).

The apparent singularity at μ=1 is removable. In fact F_R=t ψ_R(g) with ψ_R holomorphic near 0. Thus F_R tends to zero at every added center point, including μ=1. On the base circle |F_R|≤1/R. The preceding comparison yields this bound throughout C over the disk. Fix a point of C and let R→∞. Using tanh w=w+O(w³) if μ≠1, or the displayed value in (12) if μ=1, gives

    |t|≤8L/π everywhere on C.                               (13)

This is a uniform bound without a proper projection or a global finite covering.

### 2.5 Fiber envelope, maximum and constant radius

Define on the entire μ-plane

    r(μ)=sup({|t|:(μ,t)∈C}∪{0}),
    u(μ)=log r(μ), log 0=−∞.

A positive fiber supremum is attained: (13) bounds a maximizing sequence, and a limit with nonzero modulus remains in C. Similarly, for μ_n→μ_0, any positive limsup of r(μ_n) is attained in the limit by a nonzero fiber point over μ_0. Hence r, and therefore u, is upper semicontinuous, also at empty fibers where r=0. The function u is bounded above by log(8L/π) and finite somewhere because C is nonempty.

If h is harmonic on a neighborhood of a closed disk and u≤h on its boundary, take a holomorphic H with Re H=h on a slightly larger disk. Apply the compact comparison to F=t exp(−H(μ)), which is zero at every added center end. Its boundary modulus is at most 1, so u≤h throughout the disk. For h only harmonic in the disk and continuous on its closure, dilate its argument toward the center by 0<s<1 and add the uniform error of this dilation. These harmonic majorants extend past the original boundary and converge uniformly to h. The same comparison follows by taking s↑1.

Thus u satisfies the full harmonic-comparison criterion for a subharmonic function on C. This criterion permits the value −∞: decreasing continuous boundary majorants, after lower truncation, give the sub-mean inequality by their Poisson extensions and monotone convergence. An upper-semicontinuous locally upper-bounded function with these inequalities, not identically −∞, is subharmonic. A bounded-above subharmonic function on the entire plane is constant: positive mass of its nonnegative distributional Laplacian in any fixed disk would force logarithmic growth of its large-circle means by the Jensen/Riesz formula; zero mass leaves a harmonic function bounded above, hence constant. Since u is finite somewhere, its constant is finite. Write r_0=exp(u)>0.

Take an attained maximum (μ_*,t_*) with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through any point where t=t_*, the maximum modulus principle makes it constant t_*. The set {t=t_*} in C is closed and, by the finite local branch description, also open. It is nonempty, so connectedness gives t=t_* on C.

This checks in particular that empty fibers and arbitrary center ends were not discarded from the envelope, and that a maximum on one branch was not silently propagated to unrelated branches.

### 2.6 The positive constant equals A

For a common germ starting at t=b>0, the preceding argument makes t≡b on its carrying curve. The germ is nonconstant, hence its μ-coordinate is nonconstant; its image contains an open subset of C. The entire function W_A(b,μ) vanishes on that subset, so is identically zero.

For every fixed real s>0, (5) and the singular Frobenius series give

    j_l(s)=s^l/(2l+1)!! [1+O_s(1/l)],
    y_l(s)=−(2l−1)!! s^{−l−1}[1+O_s(1/l)].                   (14)

To retain the whole tail for the second assertion, its exact relative series is Σ_{m≥0}(−1)^m(s²/4)^m/[m!(1/2−l)_m]. For 1≤m≤floor(l/2), the absolute denominator product is at least (l/2)^m, so the sum after 1 is O_s(1/l); for larger m every half-integer factor has modulus at least 1/2, and the tail is bounded by Σ_{m>floor(l/2)}(s²/2)^m/m!=o_s(1/l). The analogous estimate for j_l follows immediately from (5).

For fixed A,b>0 and all sufficiently large l, the ratios are nonzero and

    [j_l(A)/h_l(A)]/[j_l(b)/h_l(b)]
       =(A/b)^{2l+1}[1+O_{A,b}(1/l)].                        (15)

If b≠A, its modulus tends to zero or infinity. Therefore the lth Legendre coefficient

    (2l+1)i^l h_l(b)[j_l(b)/h_l(b)−j_l(A)/h_l(A)]             (16)

cannot vanish for all sufficiently large l. Uniform convergence on μ∈[−1,1] and Legendre orthogonality contradict W_A(b,·)≡0. At b=A all coefficients vanish by (2). Thus b=A, proving P2 for the entire range b>0. Neither b<A nor c∈D occurs anywhere in this reconstruction. In the old C138 proof those assumptions enter only its separate physical use and final contradiction.

## 3. Punctured exterior comparison in every center position

Let D satisfy the complete conditions in the final statement, and assume its full complex far field equals that of B_a(c) for the same p. Denote its actual exterior total field by U_D=p+s_D, defined on G_D=R³\closure(D).

A connected open subset O of R³ is polygonally path-connected: the points reachable from a fixed point by finite polygonal paths form a nonempty relatively open and relatively closed subset of O. Moreover O\{c} is path-connected whenever nonempty. If c∉O there is nothing to remove. Otherwise choose a finite polygonal path between two points different from c, and a small closed ball centered at c contained in O and excluding the endpoints. Replace the path from its first entry into that ball to its last exit by a path on its sphere, which is path-connected. The resulting path avoids c; outside this replaced interval the path is outside the ball. Tangencies can be left unchanged. This proves the assertion with no simple-connectivity hypothesis.

Outside a sufficiently large ball containing both closed obstacles, s_D−s_B is outgoing with zero far field. Rellich's conclusion gives s_D=s_B there. In this setting the conclusion can be read directly from the outgoing spherical-harmonic expansion: the far-field coefficients determine every outgoing radial coefficient; all of them vanish. Thus U_D=Ũ_B on that exterior open set.

Both U_D and Ũ_B solve the same Helmholtz equation on

    O_D=G_D\{c}.

This is connected by the preceding argument and is nonempty since it contains the far region. Their difference is real analytic on O_D, so unique continuation gives

    U_D=Ũ_B on all of O_D.                                 (17)

If c∈D, O_D=G_D. If c∈G_D, the comparison is made only on G_D\{c}; no removability at c is used. If c∈∂D, c is already excluded from the open exterior, so (17) is again legitimate. All comparisons use U_D only where its actual physical solution is defined. The value of the mathematical continuation Ũ_B inside the ball, wherever outside c, is permitted by P1 and makes no assertion about a physical field inside either material.

Write M=∂D and let ν be the unit normal from D into its exterior. Smooth-boundary regularity makes U_D smooth up to the exterior side of M; set

    q_D=∂_ν U_D on M.

For each x∈M\{c}, choose a sufficiently small neighborhood avoiding c in which the one-sided embedded wall separates material and exterior. Equation (17) holds on its fluid side. Taking the smooth exterior limits of the field and its first derivatives, and using the analyticity of Ũ_B across this local wall, yields

    Ũ_B(x)=0,    ∇Ũ_B(x)=q_D(x)ν(x).                       (18)

The second identity includes the zero tangential derivatives of the Dirichlet trace. It does not assume that the two obstacles share a local fluid collar or that x lies outside the reference ball.

## 4. Actual Neumann regular points are dense on the entire wall

The continuous function q_D cannot vanish identically on any nonempty relatively open patch of M. Suppose it did. Choose a small coordinate ball meeting only that smooth wall patch, in which the two sides are material and exterior. Extend the actual U_D from the exterior side by zero to the material side, calling the resulting locally integrable function w. For every compactly supported smooth test function φ in this ball, Green's formula computes the distribution (Δ+k²)w. Its possible interface terms are U_D times a normal derivative of φ and φ times the normal derivative of U_D. Both vanish since U_D=0 and q_D=0 on this patch. Hence (Δ+k²)w=0 distributionally in the whole ball.

Interior elliptic regularity makes w smooth. The function w(x)exp(ks) is harmonic in the extra real variable s together with x, and hence real analytic; thus w is real analytic. It vanishes on the nonempty open material side, so it vanishes throughout a smaller connected ball. Consequently U_D vanishes on a nonempty open subset of its connected exterior G_D; analyticity and continuation imply U_D≡0 on G_D. But in the far region U_D=p+s_D with |p|=1 and s_D=O(1/|x|), which precludes this. The contradiction proves the density assertion.

This proof used the actual physical U_D, not a potentially singular value of Ũ_B. It applies unchanged to a patch containing c if c∈M. Define L_d=c+R d. A two-dimensional embedded smooth surface has no nonempty relatively open patch contained in a line; its coordinate parametrization has rank two. Thus M∩L_d is closed with empty relative interior. Both {q_D≠0} and M\L_d are relatively open dense sets, so

    P={x∈M:q_D(x)≠0 and x∉L_d}                              (19)

is relatively open and dense in all of M. In particular P is nonempty, every point of P differs from c, and no claim is made that q_D is nonzero everywhere.

## 5. Every point of P supplies the precise common germ

Fix x_0∈P. Shrink its wall neighborhood so that it avoids the axis and c and has q_D≠0. Let X(x)=d×(x-c), the infinitesimal rotation about L_d. Axisymmetry of Ũ_B and (18) imply on this neighborhood

    0=XŨ_B=q_D X·ν,
    hence X·ν=0.                                           (20)

Thus X is a nonzero smooth tangent field on this wall neighborhood. Its local intrinsic integral curves agree with ambient rotations by ODE uniqueness, for the short times for which they remain in the neighborhood. Global rotational symmetry of D is unnecessary.

Use dimensionless cylindrical coordinates (ρ,z,φ) centered at c, with axial coordinate z=k(x-c)·d and ρ=k times the distance from L_d. At x_0, ρ>0. The ambient rotation field is the nonzero φ-direction. Since it lies in the tangent plane of M, φ restricted to M has nonzero differential. Therefore a local level set φ=φ_0 cuts M transversely in a regular smooth meridian arc through x_0. This step uses neither a spherical parametrization of M nor a radius graph.

On that half-plane define u(ρ,z)=exp(−ik d·c)Ũ_B(x). It is complex real analytic, and u=W_A(t,μ), where t=√(ρ²+z²)>0 and μ=z/t. Equation (18) and (20) show that at x_0 its meridian gradient equals a nonzero complex scalar α times a nonzero real meridian normal vector: explicitly the dimensionless gradient has scalar exp(−ik d·c)q_D/k. Choose a constant phase θ with exp(−iθ)α positive real. Then

    f(ρ,z)=Re(exp(−iθ)u(ρ,z))

is real analytic and has nonzero gradient at x_0. The real analytic implicit function theorem makes {f=0} a regular analytic curve near x_0. The smooth meridian wall arc is contained in this curve, because u=0 on the wall. Both are regular one-dimensional curves. Project onto a coordinate having nonzero derivative along their common tangent at x_0; both curves are locally graphs over intervals in that coordinate, and the uniqueness in the implicit function theorem forces the smooth graph to equal the analytic graph on a smaller interval. Thus this actual wall arc is a relatively open analytic subarc. No claim about global analyticity of M has been made.

Parametrize it real analytically by s near 0, with nonzero velocity and x(0)=x_0. The coordinate map

    (ρ,z)↦(t,μ)=(√(ρ²+z²),z/√(ρ²+z²))

has Jacobian ρ/t²≠0. Its image along the arc is therefore a nonconstant real analytic curve (t(s),μ(s)); it extends holomorphically to a small complex s-disk, with t remaining nonzero. For real s, both W_A and W_A^sharp vanish along it, by u=0 and the real-conjugation property (4). The one-variable identity theorem gives both vanishing identities on the complex disk. This is exactly the nonconstant common germ in P2, with

    t(0)=k|x_0-c|>0.

No assumption that μ is a parameter, t is a single-valued function of μ, or a radial zero is simple enters this construction. Apply P2 to obtain

    |x_0-c|=a for every x_0∈P.                              (21)

## 6. Dense wall conclusion, full sphere, and full material

The distance function is continuous and P is dense in M. Equation (21) therefore implies

    M⊂S_a(c)={x:|x-c|=a}.                                  (22)

If c were on M, take a sequence from P approaching c. Equation (21) would give a=0, contrary to a>0. This excludes the center-on-wall case as a consequence, without ever taking a trace of Ũ_B at c.

The nonempty full boundary M is a compact embedded smooth two-manifold without boundary. Differentiating (22) gives T_xM⊂T_xS_a(c). Both tangent spaces have dimension two, so the derivative of the inclusion M→S_a(c) is an isomorphism at every point. The inverse function theorem makes its image open in the sphere; compactness makes the image closed. It is nonempty, and S_a(c) is connected, hence

    ∂D=M=S_a(c).                                           (23)

Finally D is open and disjoint from its boundary. The two connected components of R³\S_a(c) are B_a(c) and {x:|x-c|>a}. On each component, D has no relative boundary, so its intersection with that component is both open and closed and is therefore either empty or the entire component. Boundedness excludes the unbounded component; nonemptiness forces the bounded component to be included. Thus D=B_a(c). In particular equality also forces c∈D after the conclusion, rather than assuming it beforehand.

## 7. Dependencies, limitations and reproduction

The only nonlocal carrying mathematics is the exact supplied C138 §§1–9 and the stated C059 response material; the preceding reconstruction exposes the entire interface and its range. Basic holomorphic and subharmonic theory, smooth implicit functions, distributional Green identities, constant-coefficient elliptic regularity and outgoing spherical-harmonic uniqueness are used in the precise forms spelled out here and in DEPENDENCIES.md. No external research-paper theorem or novelty assertion is an omitted premise.

The author audit found no first unsupported mathematical implication in this connected proof. That is an author finding, not an independent verdict. The first open validation arrow at freeze is: this exact full B_all packet, together with its carrying predecessor texts, receives the coordinator-dispatched independent native review. No verified blueprint, general N/X/CB conclusion, center removability assertion, numerical certificate or formal proof is claimed.

To reproduce, compare source bytes to SOURCE_CHECK_001.json; read §§1–2 against complete C138 §§1–9 and C059 §§1–2,6; then check §§3–6 for the arbitrary-position physical closure. The coordinator must provide the full predecessor texts inline in the independent review request. File hashes identify the object under review and are not mathematical evidence by themselves.

# theorem B_all

## statement

For every k>0, d∈S², a>0 and c∈R³, and every nonempty bounded path-connected open material D whose full boundary is compact, embedded, one-sided C∞ and connected and whose own exterior R³\closure(D) is connected, consider ordinary three-dimensional sound-soft scattering with the same coefficient-one incident plane p(x)=exp(ik d·x). Equality of the complete complex far-field patterns of D and B_a(c) on S² at this one k and d implies D=B_a(c). No relative-position or center-location assumption is imposed; all original physical conditions of the stipulated CB class remain in force. The competitor is an arbitrary member of that class, not an a priori ball. No general N/X/CB assertion is made.

The original complete fixed input is included verbatim below for exact task binding; operational historical text is not executed by this author proof.

````text
# C139 — 球对任意合法 CB 竞争障碍的单入射可识别性

状态 PREPARED。固定任务发布不启动本机。用户把启动语派发给本地执行端后，授权执行一次 C139；不恢复 C138 或 Pharos，不自动开启 C140。

## 1. 唯一目标与范围

一般 CB 唯一性仍是终极目标。本轮只补足和核验 C138 已有机制可能支持的更广范围：

    对任意 k>0、d∈S²、a>0、c∈R³，及任意合法光滑 CB 障碍 D，
    F_D(·;d,k)=F_{B_a(c)}(·;d,k)  =>  D=B_a(c)。        (B_all)

D 非空有界、材料路径连通；完整边界紧致、嵌入、单侧 C∞ 且连通；自身外域 G_D=R³\closure(D) 连通。保留原仓库其余物理条件。入射始终是系数一的 p(x)=exp(ik d·x)，只用这一频率、这一方向的完整复远场。

不假设 c∈D；允许 c 在材料内、流体内或原边界上。不假设 D 与球嵌套、相交、分离或接触中的任何一种关系；不假设 D 球形、解析、凸、星形、近球、无共振或简单谱。只要求竞争者属于上述原 CB 类。

成功得到的是“其中一件原障碍为球时，对全部 CB 竞争者的唯一性”，不是两件任意非球形障碍的一般 CB 唯一性。不得用“球类可识别”模糊成竞争者也预先被假设为球。

## 2. 固定前件与准确接受状态

仓库：ddd99-debug/single-far-field-root。
C138 数学固定提交：da9c4f9a6f8d3da072ef7416aa756a0926451809。
前缀 R138：

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/

读取 R138/PROOF_PACKET_002.md、DEPENDENCIES_PACKET_002.md、ACCEPTANCE.json、review_002/ACTUAL_RESPONSE.json；请求/返回/文件绑定从同目录及父级 MANIFEST.json 恢复。实际接受范围仍是旧 T_sph（c∈D 且 closure(D) 严格在球内），不得先修改旧接受记录以包含 B_all。

本轮承重前件是完整证明中 §§1–9 已经给出的球场去中心延拓与共同零曲线半径律，不是旧 T_sph 最后一句结论。须核实这些中间结论本身只要求初始实半径 b>0，并不使用 b<A 或 c∈D。§§10–11 的物理入口需要按本轮新几何重新证明。

新非作者验证工作区必须实际获得所用 C138 正文和依赖，登记 SHA-256、原 commit/path 和本地路径。不要重复 C138 第二审查中“历史文件不在工作区却声称认证历史哈希”的潜在歧义。C059 的历史元数据不与数学复核混算；如直接继承其公式，按 C138 的来源绑定取得原文；若将公式自含重建，明确记录。

CANDIDATE.md 是网页側提出的待核候选证明及来源表，不是新接受事实。发现缺口就修正或保留准确断点，不以任务要求为理由采信结论。C138 末尾复制的旧四小时启动文字仅是历史任务绑定，不作为本轮指令执行。

## 3. 要完成的证明链

按候选稿完整核实以下四步，可以选更短的正确实现：

1. 同远场 => U_D=U_B~ 在 G_D\{c}。先证明三维连通开集去一个点仍路径连通；区分实际场 U_D 与球场的数学延拓 U_B~。不要求球心奇点可去，不穿过 D 延拓 U_D。
2. 对每个离轴、非中心且实际 q_D≠0 的壁点，从球场局部旋转不变性得到旋转场切于壁面；经正规子午弧、实解析隐函数和复化，产生 W_A、W_A^sharp 的非恒定共同零曲线 germ。
3. C138 的正实半径律使上述每个点满足 |x-c|=a。通过正规点稠密和连续性推广到整张边界，特别处理 c∈∂D 与 q_D 的临界零点。
4. 从 ∂D⊂S_a(c) 推出 ∂D=S_a(c)，再由非空、有界、单侧完整边界得到 D=B_a(c)。不能从“存在一个球面壁片”直接跳到整壁相等。

本轮不要求先全局证明 D 轴对称；局部旋转切向已够用。不得在球心不属于材料时直接沿用旧“G_D 内处处是球场定义域”说法。不能将非恒定参数误当作 μ 必须是参数、t 必须是 μ 的单值函数。

## 4. 独立核验重点

冻结一份完整新陈述、连贯证明与依赖后，通过现有真实 Rethlas 原生独立上下文提交完整对象。仅一个提交在途。审查至少重建：

- 去点外域连通及唯一延拓的精确域；c 在三种位置时均合法；
- 球场相等给出的外侧迹和法向是否足够，是否偷用了材料内物理延拓；
- q_D 非零点稠密的局部零延拓证明；离轴正规点仍稠密；
- 局部旋转流/横截子午弧/解析零弧/全纯 germ 的每一接口；
- C138 §§3–9 的正半径律无嵌套前提，保留中心端点、无限全局分支及完整模态；
- 稠密点结论到整壁，以及开闭性到整个球和整个材料的末步。

可复用未变的前件，不为每个小引理安排两份整包冷审；但不能只让审查者看旧 correct 标签。记录作者稿接触情况，不称操作系统级盲审。若发现 C138 承重引理中的疑点，冻结最小问题与证据，C139 记 CHECKPOINT；没有授权撤销或改写旧事实图。

有完整修订可针对真实问题再提交；拒绝、修复前版本和最终绑定均保留。correct 只对应实际冻结版本，未返回记 pending/interrupted；不把无回执当数学错误。RETHLAS_VERIFIED、Lean、人工终审及 root 最终裁决分开记录。

## 5. 角色、时限与本机工具

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖分工读取。一个主作者及一个独立原生验证者为主，最多三个同时活动模型角色，包含协调器、helper、verifier 和 Horizon。最多一个原生验证请求在途。不启动 Pharos。

这是短程范围闭合，不另开非球形场探索。上限90分钟，从首次本地处理本启动授权（含准备、阅读和上传）起登记唯一T0，T_stop=T0+5400秒。约30–35分钟汇总准确证明接口，成熟整稿即送审；不等待统一时点。约60分钟优先冻结修订和交付，到点停止全部模型研究与审查。完成可提前收束，不以时间、额度或fact_id数量为目标。

先核对 C139 和本机活动状态：同轮 active 沿用已有T0，已结束不重启，有后继不回退，其他任务冲突先报告。使用现有已授权账号/后端，不购额、不自动溢出付费API、不升级重装。

本机已有 Archon Horizon。若非形式证明已完成且语义冻结，可以在现有权限允许和剩余时限内调用；本轮不把库开发或完整复分析形式化设为门槛。形式化去点连通等辅助引理不等于整个球可识别性已形式化。保存构建/公理审计，不使用 sorry/admit 或目标等价黑箱；权限不允许就记录，不绕过。

## 6. 定向历史比较与完成后的决策

在不拖延数学闭合的前提下做一次有界的原始文献/旧库对照（建议不超过15分钟，计入本轮时限）。比较准确量词：单个固定实频率与方向、完整复远场、三维声软、参考障碍为球但竞争者任意CB。球半径恢复、竞争者先验为球、共振区小频率、多次照射、仅模数据的特殊结果不能自动视为同一命题。取得原始定理全文才声称覆盖；访问不到则标未核实，不从未搜到推断世界首次。不把文献新颖性作为数学正确性的前提。

若 B_all 完成，在 NEXT_DECISION.md 只做后续评估：哪些步骤特属于球（单点外的全局延拓、轴对称、两相位增长律、正半径分类），哪个非球形子类可能有一个可明确检查的替代接口。最多选一个有依据的下一命题，并列首个未证箭头；没有依据则写明，不编造“直接推广”。本轮不启动这些推导、不自动C140。

用户后续贴回新结果时，网页协调者默认读取评估并给下一轮任务，无需用户重复“制定下一轮”；这不是无限本地续跑、恢复旧Goal或跨轮额度授权。

## 7. 交付、上传和停止

成果先保存为一个完整可复核对象：STATEMENT.md、PROOF.md、DEPENDENCIES.md、REVIEW_REQUEST/RESPONSE与绑定、RESULT.md、SCOPE_DELTA.md、NEXT_DECISION.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd。旧C138正文只按固定链接复用；给验证者的本地副本登记来源。SCOPE_DELTA逐项对照去掉的两项几何前提及仍保留的CB条件。

沿 Rethlas continuation_138 接续到 continuation_139 的新activation，写独立 author/* 分支。成熟数学交付与终场均增量上传私有 GitHub，固定 commit/path 并逐路径回读，生成全对象索引及 SHA-256。回复必须给完整证明、范围、真实验证与回读链接，不仅本机路径。不把归档成功当数学验收。网页任务单独 root/* 分支，不改旧归档、main、C064、原分叉、canonical/control、PR91。

启动时准备不依赖剩余额度的保存/停止/最小归档流程。到点、用户停止或更早真实硬限额时，停止本轮所有模型活动与待返请求；记录取消可见性。旧Goal只读确认paused，旧定时任务暂停或不存在均不重建。停止与上传独立处理，失败单独记录。截止后只允许非模型工具处理已有字节，不继续模型写总结，不自动C140。

本轮最高完成标准：完整 B_all 新范围证明获得准确绑定的独立原生 correct，并已固定归档。若只有范围草图、条件性推论或证据未返，准确CHECKPOINT，不扩大旧C138接受范围。

````

## proof

Assume the far fields are equal. Section 3 compares the actual competitor field with the ball's mathematical continuation precisely on the connected punctured own exterior. Section 4 supplies a dense set of actual nonzero-Neumann off-axis wall points. At every such point Section 5 supplies the nonconstant common holomorphic germ, and the fully scoped positive-radius law of Sections 1–2 forces its radius to be a. Section 6 extends that conclusion to the entire boundary and then to the entire material, obtaining D=B_a(c). All k,d,a,c,D above were arbitrary. This completes the author candidate for B_all, pending the independent review of the exact frozen packet.

<!-- END EXACT SOURCE sources/C140_dependencies/C139_PROOF.md -->

## Exact historical source: sources/C140_dependencies/C139_DEPENDENCIES.md

UTF-8 bytes: 10509; SHA256: c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0.

<!-- BEGIN EXACT SOURCE sources/C140_dependencies/C139_DEPENDENCIES.md -->
# C139 exact dependency boundary

Status: author-audited candidate for B_all; fresh independent review not yet dispatched by this lane. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY, with all accessed historical files supplied inside this workspace.

## Carrying local sources and complete imported claims

**D1 — exact sphere response.** For every k>0, d∈S², a>0 and c∈R³, the complete coefficient-one sound-soft sphere response is

    Ũ_B(x)=exp(ik d·c) Σ_{l≥0}(2l+1)i^l
      [j_l(k|x-c|)−j_l(ka)h_l(k|x-c|)/h_l(ka)]P_l(μ),
    μ=(x-c)·d/|x-c|, x≠c.

Every angular degree is retained. The series converges with every finite derivative on punctured real compact sets, solves Helmholtz there, is axisymmetric about c+R d, and restricts to the actual outgoing-plus-incident total field outside the ball. Its scattered part is O(1/r) at real infinity. Its dimensionless function W_A and its coefficient conjugate W_A^sharp are holomorphic on C*×C. Full proofs: C059_P.md/P_BODY.md §§1–2,6 and C138_PROOF_PACKET_002.md §§1–2. C139 PROOF §2.1 displays the all-mode estimates and physical identification. Source theorem identifiers: C059 S(A), the continuation part of S(D); C138 §§1–2. paper_id/arXiv_id: not applicable to these local proof artifacts.

**D2 — positive-radius common-germ law.** Fix any A>0 and the exact W_A of D1. For every nonconstant holomorphic germ γ:(Δ,0)→C*×C such that W_A∘γ=W_A^sharp∘γ=0 and t(γ(0))=b∈(0,∞), one has b=A. This has no obstacle-position, center-location or b<A assumption. It imposes no proper projection, finite global sheet number, radius graph, analyticity of an unknown wall, or removability of the original field at t=0. Full proof: C138_PROOF_PACKET_002.md §§3–9, reconstructed in C139 PROOF §2. Source theorem identifier: the conclusion of C138 §§8–9, using its §7 common-curve rigidity lemma. paper_id/arXiv_id: not applicable to this local proof artifact.

**D2's precise analytic sublemma.** A nonempty closed connected pure one-dimensional analytic subset C of C_μ×C*_t on which |t| is bounded over every bounded μ-disk and |Im((μ−1)t)|≤L(1+|μ|) for one finite L>0 has constant t. C138 §§4–7 construct the needed curve and prove compact comparison, tanh control, fiber-envelope harmonic comparison, subharmonic Liouville and the connected maximum argument. C139 PROOF §§2.2–2.5 reconstruct these steps. The compact closure is taken in C² only for the comparison function; its added t=0 set need not be analytic. This is not a theorem asserting compactness of the global curve or properness of its projection.

No other historical research result carries B_all. In particular the final C138 T_sph, C138 packet001's algebraic restriction, C137, C059's support-indicator refutation, source-compression construction and rational certificate are not used to infer arbitrary-competitor uniqueness. Complete C059 source and output remain included for faithful source delivery, without rerunning or claiming their numerical work as C139 progress.

## Exact source location convention

Repository declaration supplied with the input: ddd99-debug/single-far-field-root.

C138 fixed ref: da9c4f9a6f8d3da072ef7416aa756a0926451809.

C138 source prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/

Within that prefix the carrying files are PROOF_PACKET_002.md (34538 bytes, SHA-256 07160da7b0e4de73b6176d5bddda194389a9e5d4a0ef2e7cca6e8af35badeb9c) and DEPENDENCIES_PACKET_002.md (9556 bytes, SHA-256 986d19086794e31ae0119ebc195598a86661a140a4cf287e855a07169f07dfdf). The statement, acceptance and actual response are supplied as distinct contextual records, with their exact hashes in SOURCE_CHECK_001.json.

C059 fixed ref: e033c81f139f572fd8e09969dd8c5fcd89bba31f.

C059 source prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_059/phase049/native_phase_049/

The complete S.md is 3675 bytes, SHA-256 2817cfe8f1eae4928b4462a44939ce5a32795bda9532db29654f3c8bdef8780a; P.md is 27005 bytes, SHA-256 21aded9459babc1f89dfe2ec16436cddbfc14f5b497980458fa635b9c4bdff93; P_BODY.md is 20994 bytes, SHA-256 b30accf8c6d5b25cfd5410b40ad9b8b468cf295c9ac23fc62f38db0cca2b2454. The C059 metadata records are supplied separately.

SOURCE_CHECK_001.json expands every source to its full declared commit/path, original data/c139.refs local path, exact review_sources local copy, measured byte count, SHA-256 and Git-blob SHA-1. All supplied sources are copied byte-for-byte, not reconstructed from a transcript. Matching the supplied binding proves local byte identity with that declaration. This lane does not claim a fresh remote GitHub authentication. The full texts are additionally concatenated in INLINE_REVIEW_PACKET_001.md for the coordinator's inline delivery; the constituent files, rather than separator/newline framing, define their original bytes.

## Foundational results with exact assumptions

1. **One-variable holomorphic theory.** Locally uniform holomorphic series admit termwise derivatives on compact subdomains. The identity theorem applies on connected open domains; bounded isolated singularities are removable. Nonconstant holomorphic maps into C are open and satisfy the maximum modulus principle. A harmonic function on a simply connected disk has a harmonic conjugate. These are applied on t≠0 domains, local branch disks or ordinary μ-disks. Removability is used for bounded local root parametrizations and the quotient at μ=1, never to remove the physical center singularity.
2. **Local analytic sets.** In a complex surface the proper common zero set here has only curves and isolated points. The finite-branch construction using a root-counting contour, monodromy and bounded removal is spelled out in C138 §4 and C139 §2.2. It gives the closed pure one-dimensional part and its closed connected analytic component. There is no assumption that its projection is proper or has globally finite fibers.
3. **Subharmonic theory in one complex base variable.** An upper-semicontinuous locally upper-bounded function into [−∞,∞), not identically −∞, with disk harmonic comparison is subharmonic. Its distributional Laplacian is a nonnegative measure and Jensen/Riesz relates circle means to that measure. The bounded-above entire-plane Liouville conclusion and each comparison hypothesis are explained in PROOF §2.5. The strict maximum argument uses the Laplacian of the squared norm of a nonconstant holomorphic branch. No corresponding higher-dimensional Liouville assertion is imported.
4. **Helmholtz continuation and boundary regularity.** Smooth-boundary sound-soft exterior solutions have smooth local exterior traces. A distributional solution of the constant-coefficient elliptic equation (Δ+k²)w=0 is smooth; w(x)exp(ks) is harmonic in one additional real variable and therefore analytic. An analytic solution vanishing on a nonempty open subset of a connected domain vanishes throughout it. The local zero extension requires both zero Cauchy traces and the one-sided smooth wall, all checked in PROOF §4.
5. **Outgoing uniqueness.** Outside an enclosing ball an outgoing Helmholtz solution has a spherical-harmonic expansion with radial h_l^{(1)}. Its complete complex far-field coefficients determine the expansion; zero far field gives the zero solution there. Smooth scattering solutions have s=O(1/r). These facts are used in PROOF §§3–4 only in actual fluid domains. Existence/uniqueness for the ordinary sound-soft scattering problem is part of the stipulated physical setting, and C059 checks the sphere identification explicitly.
6. **Smooth and analytic geometry.** Connected open subsets of R³ are polygonally connected and remain connected after one point is removed, as proved in PROOF §3. A nonzero tangent rotational vector makes an off-axis meridian plane transverse to a smooth wall. A real analytic scalar with nonzero gradient has an analytic regular zero curve; a regular smooth subarc contained in it is locally an open subarc. The map (ρ,z)↦(t,μ) has Jacobian ρ/t². Compactness plus the inverse function theorem makes a full smooth boundary contained in a sphere equal the sphere. Each use is justified in PROOF §§5–6.

These are foundational calculus/analysis statements, not imported research-paper assertions. No paper theorem retrieved in this lane is a hidden dependency. The theorem-search permission refusal is preserved rather than bypassed. Literature comparison and novelty are assigned to the coordinator and are logically separate from this proof.

## New closure obligations and exact use

| Obligation | Hypotheses actually used | Proof location |
| --- | --- | --- |
| C1: punctured own-exterior equality | Connected open G_D, dimension three, same incident field and complete complex far field, D1 | §3 |
| C2: exterior traces away from c | One-sided embedded C∞ full wall, (17), D1 away from c | §3, (18) |
| C3: actual q_D regular points dense | Both physical Cauchy traces on a patch, local zero extension, connected G_D, incident-plus-outgoing asymptotic | §4 |
| C4: local common germ at every off-axis regular point | Axisymmetry of D1, (18), meridian transversality, analytic implicit function and complexification | §5 |
| C5: every such point has radius a | C4 and D2 for arbitrary b>0 | §5, (21) |
| C6: entire wall and material | C3, distance continuity, compact embedded full boundary, nonempty bounded open material | §6 |

## Historical verdict boundary and first open arrow

C138_ACCEPTANCE.json reports an actual correct verdict for the old T_sph with c∈D and strict compact containment in B_a(c). Its actual response expressly says that named historical C059 files were unavailable in that verifier workspace; it checked displayed mathematics, not those unavailable files' hashes. This qualification is preserved and not transferred to the new review workspace. Here all supplied carrying files are actually present and their local bytes measured.

No C139 review response is fabricated or presumed. The sole open validation arrow is the coordinator-dispatched independent native review of this exact frozen B_all proof and all its carrying texts. The author found no unsupported mathematical arrow, which remains subject to that review. Canonical control state, old acceptances, and remote repository state are untouched.

<!-- END EXACT SOURCE sources/C140_dependencies/C139_DEPENDENCIES.md -->

## Exact historical source: sources/C140_dependencies/C139_review_001_ACTUAL_RESPONSE.json

UTF-8 bytes: 2647; SHA256: 0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f.

<!-- BEGIN EXACT SOURCE sources/C140_dependencies/C139_review_001_ACTUAL_RESPONSE.json -->
{"verification_report":{"summary":"The supplied proof establishes B_all for every stated k, d, a, c and admissible smooth CB competitor D, without a relative-position or center-location assumption. The sequential review found no critical errors or gaps. The full-mode sphere construction preserves the coefficient-one incident plane, converges with the required derivatives on punctured compact sets, satisfies radiation outside the ball, and gives the claimed holomorphic continuation. The finite Hankel formula and positive sum-of-squares identity also agree with [NIST DLMF §10.49](https://dlmf.nist.gov/10.49).\n\nThe carrying C138 §§1–9 were rebuilt independently of their historical verdict. The two-phase estimates, closed pure analytic curve, compact maximum argument including all added t=0 limits, tanh radius bound, upper-semicontinuous fiber envelope, harmonic comparison and subharmonic Liouville argument are valid. The attained-maximum argument propagates constant t through every local branch of the connected curve. The all-degree Bessel asymptotics and Legendre orthogonality then force b=A for every positive starting radius b; neither b<A nor c∈D is needed.\n\nFor the new physical closure, G_D with c removed remains connected, so equal far fields give equality with the sphere continuation throughout that precise domain in all three center cases. Exterior traces yield the correct normal-gradient identity. Zero extension of the actual competitor field proves that nonzero Neumann points are dense, including near a possible center-on-boundary point. Every off-axis such point supplies a transverse meridian arc, whose local analyticity and complexification produce exactly the common germ required above. Density gives the whole boundary inside S_a(c); the inverse function theorem and compactness give equality with the sphere, and boundedness and nonemptiness identify the whole material as B_a(c). The unused material-path and boundary-connectedness assumptions are redundant in this chain.\n\nAll supplied carrying predecessor files are locally present, and their measured byte counts and SHA-256 values match the declared bindings; no fresh remote authentication is claimed. The reviewed local PROOF.md has SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. No external research-paper theorem is a premise requiring arXiv theorem retrieval. This verdict covers exactly B_all and its carrying proof, without changing C138's historical acceptance or asserting general two-obstacle uniqueness, novelty or formalization.","critical_errors":[],"gaps":[]},"verdict":"correct","repair_hints":""}
<!-- END EXACT SOURCE sources/C140_dependencies/C139_review_001_ACTUAL_RESPONSE.json -->

## Exact historical source: sources/C142_review/TRANSFERABLE_CRITERION.md

UTF-8 bytes: 19794; SHA256: 80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7.

<!-- BEGIN EXACT SOURCE sources/C142_review/TRANSFERABLE_CRITERION.md -->
# Reference-field identifiability criterion extracted from C142

This is structural reuse of the accepted main proof. It is a conditional theorem with explicit, reference-field hypotheses. It is not a new unconditional nonellipsoid uniqueness theorem and is not used as a premise of T_quartic_product. In particular condition C4 below remains a separate whole-coordinate-layer exclusion; it must be certified independently.

## 1. Objects and independently inspectable hypotheses

Fix the original real k>0 and unit d, with coefficient-one plane p(x)=exp(ik d.x). A CB obstacle means a nonempty bounded path-connected open material with compact embedded one-sided C-infinity connected full boundary and connected own exterior. Fix a reference CB obstacle K. Set Q={omega in C^3:omega.omega=1}, with bilinear dot and Hermitian norm. No assumption in this criterion refers to an unknown competing obstacle's symmetry, analyticity, convexity, star shape, size, nesting or containment of the exceptional set.

**C0 — actual coordinates and reference geometry.** Supply sigma>=0, a compact exceptional set Sigma contained in one real affine plane, and a real analytic diffeomorphism

    X:(sigma,infinity) x S^2 -> R^3\Sigma.

Supply b0>sigma such that partial K=X({b0} x S^2), Sigma is inside K, and dist(partial K,Sigma)>0. The inverse coordinates are denoted z(x),omega(x). Their real Jacobian is invertible everywhere off Sigma, so their local complexifications are biholomorphic near real points. The CB assumptions on K include connected material and exterior, which will select its material once full boundary equality is obtained. These are properties of the reference geometry, not of a competitor. If another exceptional geometry is proposed, the accessible-wall facts proved below must be paid afresh; planarity is a concrete sufficient condition here.

**C1 — the actual continuation, with its equation.** Let Omega_sigma=C\[-sigma,sigma], interpreting sigma=0 as C*. Supply a single-valued holomorphic function W on Omega_sigma x Q and a real normalization phase theta0 such that

    U_tilde(x)=exp(i theta0) W(z(x),omega(x))

is a real analytic Helmholtz solution on ALL R^3\Sigma and agrees on the actual exterior G_K with the total field of K for the original p. In particular W(b0,omega)=0 for real omega. A formula which merely solves a formal separated equation, or agrees only with chosen modes, does not meet C1. The real Helmholtz equation throughout this continuation domain is required; complex holomorphy alone would not imply it.

**C2 — full same-plane phase and actual response control.** Supply q>0, a fixed real unit vector v, and a holomorphic phase Phi on Omega_sigma x Q, real on real coordinates, satisfying

    Phi(z,omega)=k d.X(z,omega)-theta0

for real z>sigma, omega in S^2. Thus Phi is the original incident phase in these coordinates; v is its certified leading angular direction, not a newly chosen incidence. Define on the WHOLE product, before any line restriction,

    S=exp(i Phi)-W,
    W^sharp(z,omega)=conjugate(W(conjugate(z),conjugate(omega))),
    S^sharp(z,omega)=conjugate(S(conjugate(z),conjugate(omega))),
    A=exp(-iqz)S,    A^sharp=exp(+iqz)S^sharp.

Require Phi^sharp=Phi and supply fixed certified C>=1, B>=0, C_Phi>=0 and Z>=max(1,sigma+1) for which, for EVERY omega in Q and |z|>=Z,

    max(|A|,|A^sharp|)<=C exp(B(1+||omega||))/|z|,           (C2a)
    |Phi-qz v.omega|<=C_Phi(1+||omega||).                  (C2b)

The constants must be obtained from given reference formulas and actual-source/operator estimates, not defined by an unknown norm of the desired continuation. A usable independent certificate is an all-mode construction with explicit summable bounds and fixed physical trace norms, as in C142. A bounded-angular Green estimate alone does not certify (C2a) on all of Q. Replacing (C2a)-(C2b) by another sufficient curve estimate would require a new stated proof, not a renamed condition.

**C3 — legal slicing interface.** The complex manifold is the actual Q in C1, its real form is S^2 in C0, and near every real point the complexification of X has nonzero Jacobian. For omega0 in S^2 other than +/-v and any real orthonormal tangent pair u1,u2 at omega0, use BOTH full lines

    ell_+=u1+i u2, ell_-=u1-i u2,
    omega_+(mu)=omega0+ell_+(mu-v.omega0)/(v.ell_+),
    omega_-(mu)=omega0+ell_-(mu-v.omega0)/(v.ell_-).          (C3)

They lie in Q, their denominators are nonzero, and ||omega_+/- (mu)||<=a_line+b_line|mu|. These facts follow from the stated geometry and reality of v, and are proved below. C3 is made explicit to prevent substitution of an arbitrary complex slice, one real wall parameter, or a conjugate line in place of the full reflected function on the same line. It adds no analyticity hypothesis on a competitor.

**C4 — separate whole-layer exclusion certificate.** For each real b>sigma, b!=b0, independently establish

    integral_S2 |W(b,omega)|^2 dOmega >0.                   (C4)

This is only about the explicit one-parameter family of entire coordinate layers. It is not an assumption that arbitrary second real zero surfaces do not exist. C0-C3 will force a regular unknown accessible wall to one of these layers; C4 then chooses which one. Section 4 below gives the exact full energy certificate that verifies C4 for ellipsoids, and identifies which separated tools it uses. A proposed reference without a proved C4 has not met this criterion. Neither smooth forward solvability nor a calculation at finitely many angles establishes C4.

## 2. The compact-cut curve statement being reused

The exact carried analytic theorem is: if a closed connected pure one-dimensional analytic subset C of C_mu x (C_z\[-1,1]) has |z| bounded over every bounded mu disk and

    |Im(q_*(mu-1)z)|<=L(1+|mu|),
    q_*>0, r0>=4, L>=q_* r0,

then the presence of a point with real z>1 implies z is constant on C. This requires no proper projection, finite global sheet number, radial graph, removable cut endpoint or field value on the cut. The local analytic-set fact used with it is that a proper common holomorphic zero set in a complex surface has a closed pure curve part, with finitely many local parametrized branches, and its connected curve components are closed analytic. This is local finiteness, not a finite global covering.

Exact sources: C140_PROOF.md Lemmas 5.1-5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f, SHA-256 9b4775f1e4686342413c0a66ff64f125f1975741fb7b32bdca86d1969252b5c0; the local analytic-set construction is C139_PROOF.md section 2.2, commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a. Full statements and paths are in DEPENDENCIES.md. paper_id values are local-C140 and local-C139, theorem_id values are the indicated sections, arXiv_id not applicable. Both carrying arguments were read. The full curve proof is also reconstructed in accepted C142 PROOF.md Lemma 6.1, SHA-256 f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353.

Its key end control is explicit: compact closure over a bounded base disk adds points only on [-1,1]. On |mu-1|<=R the function tanh(pi q_*(mu-1)z/[8L(R+2)])/(mu-1) has base-circle bound 1/R and nonzero-end bound pi q_*/[4L(R+2)]<=1/R. Compact maximum comparison yields a global bound on |z|. The floored fiber envelope log max(1,sup_fiber |z|) is upper semicontinuous, subharmonic and bounded above; its positive constant value is attained, giving constant z by the analytic-branch maximum principle and connectedness. The segment is not silently deleted.

For sigma>0, replace z by z/sigma and q_* by q sigma, enlarging L if necessary. For sigma=0, a germ through any positive b may be restricted to Omega_h for any 0<h<b; apply the same rescaling to that component. Its constant-z conclusion is a local conclusion for the original germ. This uses no trace on an artificial cut.

## 3. Proof that C0-C4 imply the original reference identifiability

First pay the curve hypotheses from the full field. At a simultaneous W=W^sharp=0 put g=Phi-qz. Exactly

    exp(ig)=A, exp(-ig)=A^sharp,
    |z| exp(|Im g|)<=C exp(B(1+||omega||))                 (3.1)

when |z|>=Z. Dropping the exponential bounds |z| on every bounded angular subset of the common-zero set. Taking logarithms and using (C2b) gives

    |Im(qz(v.omega-1))|<=L0(1+||omega||)                  (3.2)

there, for a specified finite L0 obtained from log C,B,C_Phi. For |z|<Z, the direct bound qZ(1+||omega||) pays (3.2) after increasing L0. Thus it holds on the full common-zero set.

The vectors ell_+,ell_- satisfy omega0.ell=ell.ell=0 and span the complex angular tangent plane; hence the displayed affine lines lie in Q. Since v is real, v.ell=0 would give both v.u1=v.u2=0, forcing omega0=+/-v. This proves the nonzero denominators in C3. On either line, v.omega=mu and its norm grows at most linearly in |mu|. Equations (3.1)-(3.2) therefore supply local radial boundedness and the precise phase inequality in section 2, with a finite line-dependent L. The same-line common zero set is proper: at omega0 real and z sufficiently large positive, |exp(iPhi)|=1 while |S|=O(1/z) by C2a. The common set cannot be the entire complex surface. Its curve component containing any given common germ is consequently a closed analytic curve, to which section 2 applies. Every such germ through positive real z>sigma has constant z.

Now fix ANY TASK-defined CB competitor D with equal COMPLETE COMPLEX far field at the original k,d. Let G_D=R^3\closure(D), M=partial D, and let O_infinity be the unbounded component of G_D\Sigma. It is unique because the complement of a sufficiently large ball is connected and lies there. Define

    A_acc={x in M\Sigma: some sufficiently small whole connected
            exterior wall half-chart at x lies in O_infinity}.  (3.3)

This set is nonempty and relatively clopen in M\Sigma. For openness shrink a wall chart. For relative closedness, a chart at a limit point off Sigma avoids Sigma and has connected exterior half; it intersects an accessible nearby collar, hence lies in the same component. For nonemptiness let n be a unit normal to a plane containing Sigma. The nonempty open material D has a point off that plane. Choose one sign of n so the maximum height h of closure(D) above that plane is positive. At a maximizing wall point x_*, the ray x_*+t n, t>0, is outside closure(D), stays at positive height, avoids Sigma and reaches infinity. Its initial part meets the exterior half-chart, whose connectedness gives accessibility. No assertion that G_D\Sigma is connected is made.

The fixed physical Rellich theorem and unique continuation give U_D=U_tilde only on O_infinity: they agree outside a large ball by equal far fields and both solve Helmholtz on this component. At an accessible wall chart, C1 continues U_tilde across the chart while U_D is its actual smooth exterior restriction. Therefore their actual traces give

    U_tilde=0,  grad U_tilde=(partial_nu U_D)nu_D on A_acc.  (3.4)

Actual nonzero-Neumann points are open dense on every wall patch. If both Dirichlet and Neumann traces vanished on a nonempty patch, extending U_D by zero through that patch would have no interface terms in the distributional Helmholtz equation. Interior elliptic regularity and the harmonic lift exp(kt)U_D make that extension analytic; zero continuation then forces U_D=0 throughout connected G_D, contradicting p+O(1/r), |p|=1. This uses the actual fluid and does not assume analyticity of M. Moreover omega=+/-v describes two one-dimensional coordinate curves off Sigma, whose union cannot contain a two-dimensional wall patch. Thus regular accessible points with nonzero Neumann trace and omega!=+/-v are dense in A_acc.

At such a point the invertible real coordinate map gives dW as a nonzero complex scalar times a real conormal. Choose a constant phase so Re(exp(-i theta)W) has nonzero real gradient. Its real analytic zero surface contains the smooth wall and has the same dimension; their local implicit graphs agree. The wall is therefore locally real analytic as a consequence. Complexify BOTH real wall parameters. The identity theorem in each variable gives W=W^sharp=0 on the resulting smooth complex hypersurface, and dW!=0 makes this exactly the local hypersurface {W=0}. This proves legal complex slicing of the actual wall.

If W_z=0, one of ell_+,ell_- has nonzero angular derivative. On that same line the implicit equation W=0 has a graph mu=psi(z), with nonconstant z, contained in the full common hypersurface. This contradicts the constant-radius common-germ conclusion. Thus W_z!=0. Each of the two lines now gives a local graph z=psi_+(mu) or z=psi_-(mu); each is common-zero and constant-radius. Their derivatives show d_omega W=0. On a small connected regular accessible real wall patch, dW=W_z dz=0 along the wall, so z=b is constant. Its angular projection is an open sphere patch; real analytic identity on connected S^2 gives W(b,.)=0 on the ENTIRE layer. Only now is C4 invoked: it forces b=b0. Density gives

    A_acc subset partial K.                               (3.5)

Finally dist(partial K,Sigma)>0 implies that the closure of A_acc in M cannot approach Sigma. Its relative closedness from (3.3) becomes closedness in all M. It is also nonempty and open in M; the original connectedness of M gives A_acc=M. Thus M subset partial K. Between these two-dimensional smooth surfaces the inclusion has invertible tangent derivative, so its image is open; compactness makes it closed. The connected reference surface is therefore the entire M. Since R^3\partial K is the disjoint union of connected K and connected unbounded G_K, and D has that same full boundary, D has open-and-closed intersection with each. Boundedness excludes G_K, and nonemptiness forces K. Hence D=K.

This proof compares no hidden fluid component, assumes no competitor inclusion of Sigma, and uses positive distance only AFTER the actual accessible-wall containment (3.5).

## 4. How ellipsoids pay the hypotheses; what is not a criterion premise

For nonround ellipsoids the accepted C142 coordinates have sigma=1,

    X=c+f diag(z,sqrt(z^2-alpha),sqrt(z^2-1))omega,
    q=kf, 0<=alpha<=1, b0=a1/f.

At 0<=alpha<1, Sigma is the actual planar focal disk; at alpha=1 it is the focal segment. At alpha=0 the middle square root is exactly z and the oblate endpoint is paid directly. These facts certify C0. A sphere uses sigma=0, Sigma={c}, X=c+a z omega. Sphere and prolate are historical C139/C141 coverage, not new extension outcomes.

Exact A/B commutation, including first-order terms, is a TOOL producing the complete joint L2 basis and radial equations in this example. It is not a hypothesis of the criterion. Finite spherical-degree bandwidth is a TOOL proving the full high/low spectral leakage, entire angular growth and factorial coefficients of this one plane. It is not a hypothesis either. The real outgoing radial construction, fixed-wall inverse and both Green layers give actual modal identities, source bounds, a common infinity radius and single-valued monodromy. The all-degree sums with multiplicities and fixed derivative tails then pay C1 and C2a. Formal separation alone pays neither.

For C2b the actual phase is

    Phi=q[z d1 omega1+sqrt(z^2-alpha)d2 omega2
                         +sqrt(z^2-1)d3 omega3],
    Phi-qz d.omega=q d2(sqrt(z^2-alpha)-z)omega2
                         +q d3(sqrt(z^2-1)-z)omega3.

Both nonzero corrections are retained; their norm is bounded by q||omega||. At alpha=0 only the middle correction vanishes. In all cases v is the original direction expressed in the frame. The two full reflections and both ruling directions pay C3.

The SEPARATE test of C4 is the full current-coordinate energy identity, accepted C142 Lemma 8.1, not a slogan about no second wall. If two whole layers at 1<a0<b1 have zero trace, project the complete W onto its complete joint basis Y_j. With P=(z^2-alpha)(z^2-1), S=sqrt(P), joint eigenvalues 0<=beta_j<=lambda_j, every coefficient r_j obeys

    (S r_j')'+(q^2 z^4-lambda_j z^2+beta_j)r_j/S=0,
    r_j(a0)=r_j(b1)=0,
    integral S|r_j'|^2+integral (lambda_j z^2-beta_j)|r_j|^2/S
                              =q^2 integral z^4|r_j|^2/S.  (4.1)

For lambda_j>q^2 b1^4/(a0^2-1), (4.1) forces r_j=0 exactly. Compact resolvent, with all multiplicities, leaves finitely many modes. Each remaining real radial equation, after v_j=P^(1/4)r_j, has the form v_j''+(q^2+V_j)v_j=0 with real V_j=O_j(z^(-2)). Its energy obeys |E_j'|<=|V_j|E_j/q, so r_j=O(1/z). The finite continued field is therefore O(1/r) on the actual smaller-layer exterior. It agrees on the open shell with the original reference continuation, so ordinary unique continuation there makes it equal at infinity, contradicting the coefficient-one plane plus outgoing response. This exact elimination occurs ONLY after the second ENTIRE layer has been proved; it is no finite-mode approximation. It certifies C4 independently of the curve argument. For a sphere the same identity is integral z^2|r_nm'|^2+n(n+1)integral|r_nm|^2=q^2 integral z^2|r_nm|^2, with threshold n(n+1)>q^2 b1^2.

An alternative reference could certify C4 by another exact integral or geometric argument. Until supplied, C4 remains visible and open for that reference. The criterion has eliminated a requirement to use A/B or a particular separated construction, but has not eliminated the full-field hypotheses those tools establish.

## 5. Relation to the single quartic probe and exact limits

The equal-axis quartic reference is admissible and nonellipsoidal, but spherical coordinates do not make its boundary a single constant layer: r(theta) varies by (2.1) in PROOF.md. Accordingly this probe is not simply an instance of C0-C4 with an unproved label. The new obstruction directly tests the analytically natural whole-quadric product continuation of its ORIGINAL field in those coordinates. It disproves that specific continuation premise even without demanding the stronger all-Q linear growth of C2a. It does not assert that every other coordinate system or angle-cut/branched domain fails.

There is no unconditional new CB reference class from this criterion extraction. The exact missing generalization is a replacement, proved continuation and growth/slicing mechanism for the actual nonellipsoid field, together with an independent whole-layer or other global wall exclusion and accessible-boundary closure. The current single probe supplies a concrete obstruction to one specified continuation route, rather than relabeling those missing inputs.

# conditional theorem T_reference_criterion

## statement

For any reference CB obstacle K, any original real k>0 and real unit direction d with coefficient-one plane exp(ik d.x), if the independently specified reference geometry and actual-field conditions C0-C4 above hold, then equality of the COMPLETE COMPLEX far fields between K and ANY TASK-defined smooth CB competitor D at that same k,d implies D=K. No nesting, exceptional-set inclusion, symmetry, analyticity, convexity, star shape, smallness, spectral simplicity or direction restriction is imposed on D. Condition C4 is an explicitly separate whole-coordinate-layer hypothesis requiring its own certificate. No unconditional nonellipsoid instance is asserted.

## proof

Section 3 proves this statement using the fully stated compact-cut theorem in section 2 and the fixed physical exterior foundation. Section 4 specifies how the frozen ellipsoid proof certifies every hypothesis and which methods are only certification tools. The result is structural reuse; its independent review is part of the present extension packet, not inherited from the main acceptance label.

<!-- END EXACT SOURCE sources/C142_review/TRANSFERABLE_CRITERION.md -->

## Exact historical source: sources/C142_review/review_001/ACTUAL_RESPONSE.json

UTF-8 bytes: 3015; SHA256: f8d7cb47c783e285e35f4de1b323f99ac023c99366142b1eb3377184de7299a3.

<!-- BEGIN EXACT SOURCE sources/C142_review/review_001/ACTUAL_RESPONSE.json -->
{
  "verification_report": {
    "summary": "Both extension claims were checked separately, in the submitted mathematical order, and no critical error or gap was found.\n\nT_quartic_product is proved for every fixed a>0, real c, real orthogonal O, real k>0, real unit d, epsilon in (0,1], and 0<R<rho_epsilon. The geometry establishes a bounded nonempty strictly convex real analytic obstacle with connected smooth full boundary, connected exterior, and unequal axial and diagonal radii excluding an ellipsoid. The fixed outgoing foundation and collar lift bound the two actual physical traces. The signed normalization V=-exp(-ik d.c)u^s, q=ka, exterior double-layer-minus-single-layer formula, physical normals and surface factors are consistent. The common square-root branch gives holomorphic source kernels with the required Sobolev bounds; conjugation supplies both amplitude estimates on the same connected angular neighborhood. Far-exterior identity legitimately identifies these germs with hypothetical H and its full reflection. Two real wall parameters give the common complex wall before restriction to the ruling. The nonzero fourth-order coefficient, four simple branch zeros and order-four pole are correct. The right-half-plane logarithm carries the local common-zero germ to the positive tail, where |Lambda|<=1. There the exact original phases give A A^sharp=1, contradicting |A A^sharp|<=C_epsilon^2/z^2. The full-ray maximum |Lambda|^4=1/2+1/(8epsilon), attained at z=sqrt(2), and the stated Hermitian angular norm bound are correct.\n\nT_reference_criterion is proved conditionally under C0-C4. The full phase and all-Q amplitude hypotheses supply precisely the bounded-radius and phase estimates required on both legal ruling lines. The compact-cut carrying proof retains all segment ends and treats ramification without assuming proper projection. Actual field comparison is confined to the infinity-accessible fluid component. Dense nonzero-Neumann points, two-parameter wall complexification and both rulings reduce accessible patches to whole coordinate layers. C4 is invoked only after that reduction and remains an independent whole-layer exclusion. Positive distance from the exceptional set then closes the entire connected boundary, and the material argument gives D=K. The separate ellipsoid energy certificate and spherical threshold are consistent with their supplied carrying proofs.\n\nThe required local C048, C139, C140 and C142 carrying texts were read and their supplied hashes matched. The preserved author-note scale typo is explicitly corrected and is not used in the proof. This verdict concerns only these two extension claims: it does not re-adjudicate frozen T_ell, establish quartic single-incidence uniqueness or nonuniqueness, locate a singularity, exclude alternative continuation domains, or assert uniform source or inverse bounds as epsilon tends to zero.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

<!-- END EXACT SOURCE sources/C142_review/review_001/ACTUAL_RESPONSE.json -->

## Exact historical source: sources/C142_review/review_001/NATIVE_RETURN_BINDING.json

UTF-8 bytes: 401; SHA256: 5f196707aa373e5369133152aee50bc2cf2b01509c370e6d21eb08149b68db57.

<!-- BEGIN EXACT SOURCE sources/C142_review/review_001/NATIVE_RETURN_BINDING.json -->
{
  "at": "2026-10-15T18:38:34.356751+00:00",
  "native_run_id": "20261015T183053Z_461eca6eceb8",
  "native_verification_sha256": "e55c315288a2c3c6448656a738850490a37fcdbdcd612a54a755cb0132ab1cde",
  "request_sha256": "2893a792ac8788c7c5e90ed965230dbcd76eb2880cf435d72afa7f477f6ec55f",
  "verdict": "correct",
  "actual_native_return": true,
  "HTTP_used": false,
  "semantic_match": true
}

<!-- END EXACT SOURCE sources/C142_review/review_001/NATIVE_RETURN_BINDING.json -->

## Exact historical source: sources/C142_review/review_001/FINAL_PACKET_BINDING.json

UTF-8 bytes: 1889; SHA256: 0f1cb63f9cec0334e0ff15eb380c15442d914ead05a6023da18afe73a78d3fae.

<!-- BEGIN EXACT SOURCE sources/C142_review/review_001/FINAL_PACKET_BINDING.json -->
{
  "at": "2026-10-15T18:39:41.797294+00:00",
  "request_sha256": "2893a792ac8788c7c5e90ed965230dbcd76eb2880cf435d72afa7f477f6ec55f",
  "verdict": "correct",
  "critical_errors": [],
  "gaps": [],
  "files": [
    {
      "file": "STATEMENT.md",
      "bytes": 3369,
      "sha256": "8321c2c941ce7d7d640d1c7ff8ce120a578b8cd914b92f61d13adf58cfd65ef5",
      "current_sha256": "8321c2c941ce7d7d640d1c7ff8ce120a578b8cd914b92f61d13adf58cfd65ef5",
      "unchanged": true
    },
    {
      "file": "PROOF.md",
      "bytes": 23650,
      "sha256": "9e4e9ff4c18b0050ec0a044b362db04a9ba5f0578cb59afdc860635d79ac4831",
      "current_sha256": "9e4e9ff4c18b0050ec0a044b362db04a9ba5f0578cb59afdc860635d79ac4831",
      "unchanged": true
    },
    {
      "file": "DEPENDENCIES.md",
      "bytes": 12216,
      "sha256": "784543fe7b015df336e66b041de3a3f9fc54dba3a2091600a8c17fd558156669",
      "current_sha256": "784543fe7b015df336e66b041de3a3f9fc54dba3a2091600a8c17fd558156669",
      "unchanged": true
    },
    {
      "file": "TRANSFERABLE_CRITERION.md",
      "bytes": 19794,
      "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7",
      "current_sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7",
      "unchanged": true
    },
    {
      "file": "ACTUAL_FIELD_AND_SCOPE.md",
      "bytes": 4254,
      "sha256": "214fd542ac57ae819c5fc1d77e8e1aa72f208216f066d075d7c9dd9b168d77b5",
      "current_sha256": "214fd542ac57ae819c5fc1d77e8e1aa72f208216f066d075d7c9dd9b168d77b5",
      "unchanged": true
    },
    {
      "file": "SOURCE_COUNTERCHECKS.md",
      "bytes": 6678,
      "sha256": "704ead077af57afc88effafbb866d6ced31692958ba69f5811c5193845ad9861",
      "current_sha256": "704ead077af57afc88effafbb866d6ced31692958ba69f5811c5193845ad9861",
      "unchanged": true
    }
  ]
}

<!-- END EXACT SOURCE sources/C142_review/review_001/FINAL_PACKET_BINDING.json -->


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json.
codex
I’ll use the three required verification skills in order, check the proof and its cited inputs, and write the verdict to the specified JSON file. All mathematical checking will be text-only.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 当前最高方向与实际分工：原题反例3C＋唯一性3U

用户原话（2026-10-22）：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U：2026-10-21 20:38:10UTC／香港时间04:38:10；首C证明工人04:35:13先启动。** 当前21:25UTC核实六份研究，按下表自然交接。main加至多一审核总8；旧b15审核21:14:28终结，当前仅a25获一次完整审核授权，实际启动以其native run为准。

**本授权明确替代下文历史UNIQUENESS_ONLY、只证明、禁止原题物理反例的human-closed及全研究N4/X2配置。** 原题固定k/d、系数一同一平面波、完整合法CB及全部复FF4不变。严格原题反例也是解决出口；旧分离材料、自由入射、有限模态或辅助引理反例均不充数。模型/当前账户、单审核、不得外发或接管其它项目/C158保留。U侧继续N两份额、X一份额。

| 份额 | 当前实际角色 | 具体问题、历史复用与非重复边界 | 实际交接 |
|---|---|---|---|
| C1 | stage11n，running round24 | 有限曲率非圆实心环面原题严格N构造，完整原p/全部三维响应；先核C081/C103，避免重复远近圆disk失败 | 20:58UTC新TASK assign/cmp/start；n23自然失败报告全文读后接续 |
| C2 | sub56，PID976300 | R019已审辅助entire入射双壁族向t=1原单位p的全局延续；查真正的几何逃逸/退化/源失配边界 | 21:13:22UTC新原生任务；正颈宽完整卡及最终变分补充自然结束并main全读 |
| C3 | sub57，PID984275 | 镜像相关的两个原CB：实际散射场完整奇部为零能否产生非对称分支；复用C049/C050真实加载，核C087标量假象 | 21:20:32UTC新原生任务；旧多相转移完整卡全读，不重复失败圆迹候选 |
| U1 | stage11r2b，running round25 | 零体积核心邻域中任意完整未知体的统一出射逆/真实源预算，核C043phase032；不偷用双向Mosco | 21:09:04UTC前新TASK实际round25，保留有价值在途证明 |
| U2 | stage11a，running round25 | 每固定轴向prolate强解析邻域的完整CB fiber定理单次gate；全保留a23/r2b24内证及C043/C137/C140/C142 | 21:24:30UTC前assign/cmp/start；a24报告及sub55最终whole审读全文读；唯一审核授权 |
| U3 | sub58，PID986671 | 已接受泛型X后，定向恢复未用原审历史的独立原源机制，服务例外X；先全失败综合，不重复genericity或C侧构造 | 21:22:55UTC原生接续b15自然释放份额；b15接受9c6765dbbdd8695f，211800Z报告已全读 |

**已核最新事实：9c6765dbbdd8695f（58项接受事实）。** 对每固定k,d，每个CB环境同位类中，q_D横截零为C∞开稠密且在光滑形状相对C^m(m≥6)中开稠密；有限零点排除该D的任意原题X竞争体。两种严格N及例外X仍未排除，不是泛型完整唯一性或保数据形变。b15实际correct/0/0、native完整S、完整自然报告均main读；main未冒称全P。非球强解析完整稿仍未接受，sub55最终whole审读无所见gap是advice。

21:15控制已完成全局评估、实际状态/共享候选/最新事实核查与每份额决定；下次21:45:31UTC，宏审核22:15:31UTC，原锚不重置。旧完整报告均按自然门禁读后派工；不强杀、不批量恢复。下文旧禁令、分工及接受前状态按原时点保存，以本节为当前入口。完整实际时间见HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md。

---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc "sed -n '1,280p' ../fact_graph/facts/f0504a2b98a31670.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: f0504a2b98a31670
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [4cd51a75ed22d09d, e069ec44db95bf21, 9777c4cd61c4e2fd, 788781237016f43a]
glossary_introduces: {}
external_refs: [{"key": "C142_reviewed_analytic_input", "authors": ["Historical C142 project manuscript; fixed source and review identity"], "title": "Reference-field identifiability criterion extracted from C142", "arxiv": null, "year": 2026, "cited_for": "Exact reviewed analytic input to the entire internal stage11b8 proof. C0–C4, whole-product holomorphy, full-angle estimates, both legitimate rulings, and independent C4 retained.", "commit": "f4788f132341cad3e94de5e98ab789add29b72bb", "original_review_run": "20261015T183053Z_461eca6eceb8", "paper_id": "local-C142", "path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/TRANSFERABLE_CRITERION.md", "sha256": "80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7", "status_boundary": "Original reviewed external input; not a native acceptance of the new b8 bridge or the present integrated consumer.", "theorem_id": "TRANSFERABLE_CRITERION.md §2 compact-cut theorem and local complex-surface analytic-set input; §3 sliced-germ consequence"}]
---

## statement
# One reference, its actual response neighborhoods, and full FF4 fibers

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is one complete conditional theorem proposed
for a later whole review. The internal n19 response/continuity and b8
C142 arguments are fully reproduced and are not native predecessors.
The direct accepted inputs, at the scopes specified in the proof, are
4cd51a75ed22d09d, e069ec44db95bf21, 9777c4cd61c4e2fd, and
788781237016f43a. No fact_submit is authorized in this round.

## Fixed physical definitions

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing any obstacle.
Keep the incident field \(p(x)=e^{ikd\cdot x}\), with coefficient
exactly one. For \(r>0,c\in\mathbb R^3\), write
\(B_r(c)=\{x:|x-c|<r\}\), \(B_r=B_r(0)\),
\(C\triangle A=(C\setminus A)\cup(A\setminus C)\), and \(|H|\) for
three-dimensional Lebesgue measure. The notation \(K_*\Subset V\)
means that \(K_*\) is a compact subset of the open set \(V\).

An admissible obstacle \(C\) is a nonempty bounded open subset of
\(\mathbb R^3\) with complete compact embedded one-sided
\(C^\infty\) boundary and connected complete exterior
\(G_C=\mathbb R^3\setminus\overline C\). One-sided means that the
material and exterior occupy opposite sides of a smooth graph in
each wall chart. A legal CB obstacle is admissible and additionally
has path-connected material and connected complete boundary.
No genus restriction is imposed.

For every admissible \(C\), \(U_C=p+s_C\) denotes the actual
sound-soft total field on all of \(G_C\):
\[
 (\Delta+k^2)U_C=0,\qquad U_C|_{\partial C}=0,\qquad
 (\partial_r-ik)s_C(r\omega)=o(r^{-1})
\]
uniformly for \(\omega\in\mathbb S^2\). The fields are locally \(H^1\)
up to their own smooth walls. The complete complex FF4 data use
\[
 s_C(r\omega)=\frac{e^{ikr}}{4\pi r}F_C(\omega;d,k)+O(r^{-2}).
\]
Let \(u_C\in H^1_{\rm loc}(\mathbb R^3;\mathbb C)\) be extension of
\(U_C\) by zero in the material \(C\). This extension is not asserted
to solve the homogeneous equation through the wall. Every \(H^1(B_L)\)
norm below includes the whole function and all three weak first
derivatives on the entire ball, including both materials.
For bounded open \(O\), \(H^1_0(O)\) is the \(H^1\)-closure of
\(C_c^\infty(O)\).

For legal \(D\), define
\[
 \mathcal F_{k,d}(D)=
 \{B:\ B\text{ is any legal CB obstacle and }
       F_B(\omega;d,k)=F_D(\omega;d,k)\ \forall\omega\in\mathbb S^2\}.
\]
For such a matched pair, \(E(D,B)\) is the unbounded component of
\(G_D\cap G_B\), and
\[
 O_D=G_D\setminus\overline{E(D,B)}.
\]
This is the complete known-side filled open region, including every
hidden common-fluid component. No initial enclosing ball, response
norm, distance, size, curvature, topology, or nesting constraint is
imposed on a fiber member \(B\).

Fix a smooth admissible reference \(A_0\), an enclosing radius \(R>0\)
with \(\overline{A_0}\subset B_R\), and write
\[
 G_0=G_{A_0},\quad U_0=U_{A_0},\quad u_0=u_{A_0},\quad
 Z_0=\{x\in G_0:U_0(x)=0\},\quad \mathcal O_0=G_0\setminus Z_0.
\]
The following condition is imposed only in the theorem parts that
explicitly name it:
\[
 \text{every complete connected component of }\mathcal O_0
       \text{ is unbounded}.                              \tag{W}
\]
It is independent of admissibility and is not inferred merely from
connectedness of \(G_0\). No simplicity or regular-gradient condition
on \(Z_0\) is imposed. In particular part 0 below assumes neither
(W) nor any other condition on the reference nonzero set.

For \(R<S<L\), let \(\mathfrak D_S\) be the smooth ambient
diffeomorphisms \(\Phi:\mathbb R^3\to\mathbb R^3\) equal to the
identity outside \(B_S\), and set
\[
 t(\Phi)=\sup_{\mathbb R^3}|\Phi(x)-x|
          +\sup_{\mathbb R^3}\|D\Phi(x)-I\|_{\rm op}.
\]
Only this \(C^1\) size will be bounded. Each map is smooth to keep
its image in the original smooth class; there is no uniform bound
on any derivative of order at least two.

For compact \(K_*\subset\mathbb R^3\), fix
\[
 \operatorname{cap}_N(K_*)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \eta\ge1\ {\rm near}\ K_*}}
       \int_{\mathbb R^3}|\nabla\eta|^2 .
\]
For bounded smooth \(C\), \(\lambda_2(C)\) is the second real
Dirichlet eigenvalue on \(H^1_0(C;\mathbb R)\), counted with
multiplicity.

A smooth embedded wall has a real analytic hypersurface germ at
\(x_0\) if some ambient neighborhood \(V\) admits a real analytic
real-valued \(f\) with \(df(x_0)\ne0\) and
\(\partial D\cap V=\{x\in V:f(x)=0\}\), after shrinking \(V\).
The additional known-wall condition is
\[
 \exists x_0\in\partial D:\quad
 \partial D\text{ has no real analytic embedded hypersurface germ
 at }x_0.                                                \tag{NA}
\]
It is a condition on the actual known \(D\), not on a
parametrization, \(A_0\), or the unknown \(B\). It does not require
the chosen point to be a regular zero of a physical field.

## Exact optional C142 reference input

For this input \(K=A_0\) is required to be legal CB. The following
entire C0–C4 block is unchanged from the original reviewed
TRANSFERABLE_CRITERION.md §1, fixed commit
f4788f132341cad3e94de5e98ab789add29b72bb, SHA-256
80638eec15f1434fb76aa5cd9aabb54b2b604cdd35e8451cc582916da14000b7,
paper_id local-C142, theorem_id T_reference_criterion.

All notation inside this block is local to it and the reproduced
b8 proof. In particular its holomorphic \(W\) is not condition (W),
its holomorphic phase \(\Phi\) is not an ambient diffeomorphism,
its \(B\) is a growth constant rather than a competitor, and its
\(S,A,Z\) are not a support radius, reference material, or physical
zero set. Its section references mean the original criterion,
preserved in sources/C142/TRANSFERABLE_CRITERION.md.

<!-- BEGIN VERBATIM C142 C0-C4 -->
Fix the original real k>0 and unit d, with coefficient-one plane p(x)=exp(ik d.x). A CB obstacle means a nonempty bounded path-connected open material with compact embedded one-sided C-infinity connected full boundary and connected own exterior. Fix a reference CB obstacle K. Set Q={omega in C^3:omega.omega=1}, with bilinear dot and Hermitian norm. No assumption in this criterion refers to an unknown competing obstacle's symmetry, analyticity, convexity, star shape, size, nesting or containment of the exceptional set.

**C0 — actual coordinates and reference geometry.** Supply sigma>=0, a compact exceptional set Sigma contained in one real affine plane, and a real analytic diffeomorphism

    X:(sigma,infinity) x S^2 -> R^3\Sigma.

Supply b0>sigma such that partial K=X({b0} x S^2), Sigma is inside K, and dist(partial K,Sigma)>0. The inverse coordinates are denoted z(x),omega(x). Their real Jacobian is invertible everywhere off Sigma, so their local complexifications are biholomorphic near real points. The CB assumptions on K include connected material and exterior, which will select its material once full boundary equality is obtained. These are properties of the reference geometry, not of a competitor. If another exceptional geometry is proposed, the accessible-wall facts proved below must be paid afresh; planarity is a concrete sufficient condition here.

**C1 — the actual continuation, with its equation.** Let Omega_sigma=C\[-sigma,sigma], interpreting sigma=0 as C*. Supply a single-valued holomorphic function W on Omega_sigma x Q and a real normalization phase theta0 such that

    U_tilde(x)=exp(i theta0) W(z(x),omega(x))

is a real analytic Helmholtz solution on ALL R^3\Sigma and agrees on the actual exterior G_K with the total field of K for the original p. In particular W(b0,omega)=0 for real omega. A formula which merely solves a formal separated equation, or agrees only with chosen modes, does not meet C1. The real Helmholtz equation throughout this continuation domain is required; complex holomorphy alone would not imply it.

**C2 — full same-plane phase and actual response control.** Supply q>0, a fixed real unit vector v, and a holomorphic phase Phi on Omega_sigma x Q, real on real coordinates, satisfying

    Phi(z,omega)=k d.X(z,omega)-theta0

for real z>sigma, omega in S^2. Thus Phi is the original incident phase in these coordinates; v is its certified leading angular direction, not a newly chosen incidence. Define on the WHOLE product, before any line restriction,

    S=exp(i Phi)-W,
    W^sharp(z,omega)=conjugate(W(conjugate(z),conjugate(omega))),
    S^sharp(z,omega)=conjugate(S(conjugate(z),conjugate(omega))),
    A=exp(-iqz)S,    A^sharp=exp(+iqz)S^sharp.

Require Phi^sharp=Phi and supply fixed certified C>=1, B>=0, C_Phi>=0 and Z>=max(1,sigma+1) for which, for EVERY omega in Q and |z|>=Z,

    max(|A|,|A^sharp|)<=C exp(B(1+||omega||))/|z|,           (C2a)
    |Phi-qz v.omega|<=C_Phi(1+||omega||).                  (C2b)

The constants must be obtained from given reference formulas and actual-source/operator estimates, not defined by an unknown norm of the desired continuation. A usable independent certificate is an all-mode construction with explicit summable bounds and fixed physical trace norms, as in C142. A bounded-angular Green estimate alone does not certify (C2a) on all of Q. Replacing (C2a)-(C2b) by another sufficient curve estimate would require a new stated proof, not a renamed condition.

**C3 — legal slicing interface.** The complex manifold is the actual Q in C1, its real form is S^2 in C0, and near every real point the complexification of X has nonzero Jacobian. For omega0 in S^2 other than +/-v and any real orthonormal tangent pair u1,u2 at omega0, use BOTH full lines

    ell_+=u1+i u2, ell_-=u1-i u2,
    omega_+(mu)=omega0+ell_+(mu-v.omega0)/(v.ell_+),
    omega_-(mu)=omega0+ell_-(mu-v.omega0)/(v.ell_-).          (C3)

They lie in Q, their denominators are nonzero, and ||omega_+/- (mu)||<=a_line+b_line|mu|. These facts follow from the stated geometry and reality of v, and are proved below. C3 is made explicit to prevent substitution of an arbitrary complex slice, one real wall parameter, or a conjugate line in place of the full reflected function on the same line. It adds no analyticity hypothesis on a competitor.

**C4 — separate whole-layer exclusion certificate.** For each real b>sigma, b!=b0, independently establish

    integral_S2 |W(b,omega)|^2 dOmega >0.                   (C4)

This is only about the explicit one-parameter family of entire coordinate layers. It is not an assumption that arbitrary second real zero surfaces do not exist. C0-C3 will force a regular unknown accessible wall to one of these layers; C4 then chooses which one. Section 4 below gives the exact full energy certificate that verifies C4 for ellipsoids, and identifies which separated tools it uses. A proposed reference without a proved C4 has not met this criterion. Neither smooth forward solvability nor a calculation at finitely many angles establishes C4.
<!-- END VERBATIM C142 C0-C4 -->

The external analytic statements used with this input are precisely
the following reviewed C142 §2 statements. If \(\mathcal C\) is a
closed connected pure one-dimensional complex analytic subset of
\(\mathbb C_\mu\times(\mathbb C_z\setminus[-1,1])\), its \(z\)
coordinate is bounded over every bounded \(\mu\)-disk, and
\[
 |\operatorname{Im}(q_*(\mu-1)z)|\le L_*(1+|\mu|),\qquad
 q_*>0,\quad r_*\ge4,\quad L_*\ge q_*r_*,
\]
then a point of \(\mathcal C\) with real \(z>1\) forces \(z\)
to be constant on \(\mathcal C\). No proper projection, finite
global sheet count, radial graph, removable cut endpoint, or trace
on the cut is assumed. The accompanying local analytic-set statement
is that a proper common holomorphic zero set in a complex surface
has a closed pure curve part, finitely many local parametrized
branches, and closed analytic connected curve components.
These are two-complex-dimensional surface statements.

The complete source identifiers and their actual same-line
specialization are stated in PROOF Part C §1. The carrying source
identities are C140_PROOF.md Lemmas 5.1–5.2 at commit
c7189317c2cfe897a3077d80c41489dd2d02114f and C139_PROOF.md §2.2
at commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848.
The reviewed historical input is retained explicitly; it is not a
native acceptance of the new C142 weak-reference bridge.
C0–C4 are not certified here for any new geometry.

For the C142 conclusion below, let
\(Z_K=\{x\in G_K:U_K(x)=0\}\), \(O_K=G_K\setminus Z_K\).
A complete-component fragment means a union \(M\) of complete
connected components of \(O_K\) and a function
\(w\in H^1(\mathbb R^3;\mathbb C)\) of compact essential support,
vanishing almost everywhere in \(K\), with
\[
 w=\mathbf1_MU_K,\qquad
 \nabla w=\mathbf1_M\nabla U_K
       \quad\text{almost everywhere on the entire }G_K.    \tag{CF}
\]
Here \(\mathcal H^2\) below denotes two-dimensional Hausdorff measure.

## Exact optional sphere input

Fix \(a>0\), \(c\in\mathbb R^3\), and
\(\overline{B_a(c)}\subset B_R\). Put \(A=ka\),
\(t(x)=k|x-c|\), and \(\mu(x)=(x-c)\cdot d/|x-c|\).
Let \(j_\ell,y_\ell\) be spherical Bessel functions,
\(h_\ell^{(1)}=j_\ell+i y_\ell\), and \(P_\ell\) the Legendre
polynomial with \(P_\ell(1)=1\). Define the full series
\[
 W_A(t,\mu)=\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
 \left[j_\ell(t)-
       \frac{j_\ell(A)}{h_\ell^{(1)}(A)}h_\ell^{(1)}(t)\right]
 P_\ell(\mu).
\]

**P1.** For every \(A>0\), this has the C139 holomorphic realization
on \(\mathbb C^*\times\mathbb C\), where
\(\mathbb C^*=\mathbb C\setminus\{0\}\). The full series and every
finite derivative converge on compact punctured real sets.
\(\widetilde U_0(x)=e^{ikd\cdot c}W_A(t(x),\mu(x))\) is real
analytic on \(\mathbb R^3\setminus\{c\}\), solves Helmholtz there,
is invariant under rotations about \(c+\mathbb R d\), and agrees
with the actual ball field on \(G_0\). It is
\(p+O(|x-c|^{-1})\) uniformly in real directions at infinity.
The full reflected holomorphic function is
\(W_A^\sharp(t,\mu)=\overline{W_A(\overline t,\overline\mu)}\).

**P2.** For every \(A>0\), any nonconstant holomorphic disk germ
\(\gamma:(\Delta,0)\to\mathbb C^*\times\mathbb C\) with
\[
 W_A\circ\gamma=W_A^\sharp\circ\gamma=0,\qquad
 t(\gamma(0))=b\in(0,\infty)
\]
satisfies \(b=A\). The disk \(\Delta\) is a neighborhood of zero
in \(\mathbb C\); ramified germs are allowed. There is no upper
bound on \(b\), center-location hypothesis, or competitor-wall
hypothesis.


These are the same complete P1/P2 hypotheses of accepted
788781237016f43a, part 3, from the C139 source at commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df. The sphere application
consumes that accepted conclusion directly. It does not construct a
new series or derive P1/P2 from arbitrary admissibility.

## The integrated conditional theorem

**0. Pure forward geometric continuity, with no (W) hypothesis.**

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc "sed -n '280,505p' ../fact_graph/facts/f0504a2b98a31670.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "rg -n -i -C 10 'do not cite|do-not-cite|禁止引用|不得引用|不能引用|禁止.*来源|source.*ban|撤销|失效' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
**0. Pure forward geometric continuity, with no (W) hypothesis.**
For every fixed admissible \(A_0,k,d\) and every fixed
\(0<R<S<L<\infty\) with \(\overline{A_0}\subset B_R\), for every
\(\eta_H,\eta_V>0\) there exists
\[
 \delta=\delta(A_0,k,d,R,S,L,\eta_H,\eta_V)>0
\]
such that every \(\Phi\in\mathfrak D_S\) with \(t(\Phi)<\delta\)
has \(D=\Phi(A_0)\) admissible, \(\overline D\subset B_R\), and
\[
 \|u_D-u_0\|_{H^1(B_L)}<\eta_H,\qquad
 |D\triangle A_0|<\eta_V.                                 \tag{F0}
\]
The two fields are the actual same-\(p\), material-zero extensions.
This part assumes no matching obstacle, no wall nonanalyticity,
no capacity condition, and no reference nonzero-set hypothesis.
It asserts qualitative Eulerian \(H^1\) continuity, without an
Eulerian linear rate or composition-operator norm convergence.
If \(A_0\) is legal CB then every such image is legal CB and has
the reference's ambient diffeomorphism type.

**1. Response and material-volume criterion under independent (W).**
For every fixed admissible \(A_0,k,d,R\) satisfying (W), and every
fixed \(L>R\), there exist
\(\varepsilon_H,\varepsilon_V>0\), depending only on
\(A_0,k,d,R,L\), such that every legal CB \(D\) with
\[
 \overline D\subset B_R,\qquad
 \|u_D-u_0\|_{H^1(B_L)}<\varepsilon_H,\qquad
 |D\triangle A_0|<\varepsilon_V                            \tag{R1}
\]
satisfies, for every \(B\in\mathcal F_{k,d}(D)\),
\[
 O_D=\varnothing,\qquad
 B\ne D\ \Longrightarrow\ \overline B\Subset D.             \tag{R2}
\]
The prescribed input ball \(B_L\) need not initially enclose the
competitor or the eventual confinement ball. The thresholds are
chosen before \(D\) and \(B\). The full hidden fluid is included
before the emptiness assertion.

**2. Two separate neighborhood realizations.**
If \(A_0\) is legal CB and satisfies (W), then for every
\(R<S<L\) as above there exists
\(\delta_*=\delta_*(A_0,k,d,R,S,L)>0\) such that all
\(\Phi\in\mathfrak D_S\) with \(t(\Phi)<\delta_*\) have legal
\(D=\Phi(A_0)\) satisfying (R1), hence (R2) for every matching
legal \(B\). This follows by part 0 with the two tolerances from
part 1. The known \(D\) retains the reference topology; \(B\) has
no corresponding topological restriction.

Separately, for every admissible \(A_0,k,d,R\) satisfying (W),
part 1 (T1) of accepted 788781237016f43a supplies
\(\varepsilon_{\rm out}(A_0,k,d,R)>0\) such that every legal
\(D\) with
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
                  <\varepsilon_{\rm out}                  \tag{C2}
\]
satisfies (R2) for every \(B\in\mathcal F_{k,d}(D)\).
The capacity is that of the closed symmetric difference. This
alternative imposes no ambient-map representation of \(D\).
No assertion that ordinary \(C^1\) smallness implies (C2) is made,
and (C2) is not a premise of the forward or response proof.

**3. The inherited NA-point exit at the same thresholds.**
In any of the response neighborhood (R1), its \(C^1\) realization,
or the separate capacity neighborhood (C2), every actual known \(D\)
satisfying (NA) has
\[
                 \mathcal F_{k,d}(D)=\{D\}.               \tag{U3}
\]
No threshold is further decreased for this condition and no
\(\lambda_2\) or unknown-inner response bound is required.
Indeed the first assertion of conclusion 1 of accepted
9777c4cd61c4e2fd applies to the original strict pair with
inner \(B\), outer \(D\), and makes the entire outer wall analytic,
including critical zeros. Without (NA), the conclusions of
parts 1–2 leave the possibility of a strict smaller \(B\);
they do not claim such a competitor exists.

**4. Complete C142 reference-input application.**
For every fixed legal CB reference \(K\) satisfying exactly all
C0–C4 and the declared reviewed analytic input, its actual
\(Z_K\) has a countable cover by \(C^1\) images of compact real
intervals, \(\mathcal H^2(Z_K)=0\), and \(O_K\) is polygonally
path connected and contains the exterior of a sufficiently large
ball. Every fragment (CF) is zero. In particular \(K\) satisfies
(W).

Consequently, for every enclosing \(R\), every \(L>R\), and every
\(S\in(R,L)\), parts 1–3 apply with \(A_0=K\). There are fixed
positive \(\varepsilon_H,\varepsilon_V,\delta_*\), and the separate
accepted \(\varepsilon_{\rm out}\), with their displayed
dependencies, giving (R2) in the response, \(C^1\), and capacity
neighborhoods, and (U3) for the members \(D\) satisfying (NA).
There is no assertion of local finiteness or simple zeros, and no
new certificate for a reference outside C0–C4.

**5. Exact fixed-sphere application.**
For every fixed \(k,a>0,d,c,R\) with
\(\overline{B_a(c)}\subset B_R\), under precisely P1/P2, accepted
788781237016f43a part 3 supplies (W) for \(A_0=B_a(c)\).
Thus for every \(L>R\) and \(S\in(R,L)\) the response and \(C^1\)
conclusions of parts 1–3 hold, together with the separate accepted
capacity conclusion. Each threshold depends on this fixed sphere
and the stated radii. In each neighborhood (NA) belongs to the
actual known \(D\), even though its reference sphere is analytic.
No uniform radius in \(k,a\) is asserted. C139's exact-ball
all-frequency theorem keeps its existing attribution.

**6. Independent spectral alternative, only at its accepted capacity scope.**
For any admissible \(A_0,k,d,R\) satisfying (W) and
\(\lambda_2(A_0)>k^2\), part 2 (T2) of accepted
788781237016f43a supplies a possibly smaller
\(\varepsilon_{\rm full}(A_0,k,d,R)>0\) such that
\[
 \overline D\subset B_R,\qquad
 \operatorname{cap}_N(\overline{D\triangle A_0})
                   <\varepsilon_{\rm full}
 \quad\Longrightarrow\quad \mathcal F_{k,d}(D)=\{D\}
\]
for every legal CB \(D\), without (NA).
This applies in particular to a C142 or spherical reference meeting
that independent spectral hypothesis. No extension of this spectral
alternative to the new response or ordinary \(C^1\) neighborhoods
is claimed here.

All assertions keep the original fixed unit plane and complete
complex FF4 data. No general analytic-known-wall closure,
arbitrary-reference (W), density/genericity, new physical family,
or all-CB/SC uniqueness is concluded. C043's mass/mask/component
mechanisms and C137's single-body weak-form method retain their
historical credit; C029 already contains a particular \(C^3\)
near-\(B_{4/k}\) class against arbitrary competitors.

## proof
# Complete internal proof of the integrated theorem

Worker stage11a, continuation round20. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or made.**

This proof establishes the theorem in STATEMENT.md as one conditional
object. The n19 response/C1 proposition (GM 0980325b7ca3aa84), b8 C142
bridge (GM 6805d74715ec3663), and a19 consumer (GM bc8c93b4005bab39)
are author-level sources. None is cited as a native predecessor;
the required mathematics is included here.

The direct native inputs are 4cd51a75ed22d09d part 1 and the hidden
decomposition of part 6; e069ec44db95bf21 parts 1–3;
9777c4cd61c4e2fd's first whole-outer-wall assertion in conclusion 1;
and 788781237016f43a at its unchanged T1/T2/T3 interfaces. The
standard static outgoing-form calculation also agrees with the
last fact's proof §1.2; no Mosco/capacity argument is used for part 0.

The proof order makes the logical separation explicit. Part F proves
the pure forward assertion for every admissible reference, with no
(W). Part R separately assumes (W) and proves the complete response
consumer, including confinement from the prescribed input ball,
hidden restrictions, original mass, full gradient, and complete
components. Part C contains all 509 lines of the b8 C142 bridge.
Part A applies these internal arguments and the unchanged accepted
capacity and wall results to the stated neighborhoods.

Equation numbers in Part F are the preserved n19 labels (29)–(42);
those in Part R are its labels (5)–(28). References within either
part are local unless a letter is given. Within the verbatim Part C,
all numbered sections and equations are its own; cite them as C §1,
C (1), and so on. Its local \(W,\Phi,B,S,A,Z,E,O\) retain their
original meanings and do not redefine the integrated theorem's
weak condition (W), ambient map, competitor, support radius, or
common exterior. Sesquilinear forms are linear in the first variable;
pairings stated without a conjugate are bilinear.

## Part F. Pure forward continuity without any nonzero-set hypothesis

Fix any smooth admissible \(A_0\), the actual original-\(p\) field
\(u_0\), and \(R<S<L\) as in part 0. In this part do not assume
(W), a matched pair, C142, sphere P1/P2, nonanalyticity, or any
interior/shell spectral gap. The following full argument is adapted
from n19 §6, whose original statement was inside a (W)-based context.
The present independent statement and proof are new explicit
interfaces, not a claim that n19 was already a W-free accepted theorem.

### F.1 The full fixed outgoing problem

On the prescribed ball let
\[
 H=H^1(B_L;\mathbb C),\qquad
 V_0=\{v\in H:v=0\text{ a.e. in }A_0\}.                   \tag{29}
\]
This is a closed subspace. For this smooth volume obstacle it is
exactly the space of zero extensions of exterior \(H^1\) functions
with zero trace on the complete inner wall. To check the correspondence,
the two traces of a whole-ball \(H^1\) function agree across a smooth
wall, so a material-side zero value gives the exterior zero trace.
Conversely a zero exterior trace allows zero extension across the
wall in local smooth charts, with the weak gradient extended by zero.
The outer trace \(\gamma:H\to H^{1/2}(S_L)\) is free; (29) is not
\(H^1_0(B_L\setminus\overline{A_0})\).

Let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
Dirichlet-to-Neumann map for the exterior of the ball, with normal
pointing out of the ball. The fixed form and original load are
\[
 \begin{split}
 a_{\rm id}(v,w)
 &=\int_{B_L}\left(\nabla v\cdot\nabla\overline w
                              -k^2v\overline w\right)
          -\langle T_{k,L}\gamma v,\gamma w\rangle,\\
 f_p(w)&=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
 \end{split}                                               \tag{30}
\]
The boundary pairing is linear in its first argument and antilinear
in its second. Thus \(f_p\) belongs to the continuous antidual \(V_0'\).

We recall the complete fixed-sphere facts used to prove invertibility,
also supplied in 788781237016f43a, proof Section 1.2, independently of
its capacity argument. In all spherical harmonic degrees
\(\ell=0,1,\ldots\) and all their orders, the DtN multiplier is
\[
 t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
\]
Writing \(h_\ell^{(1)}=j_\ell+i y_\ell\), the real Wronskian
\(j_\ell y_\ell'-j_\ell' y_\ell=(kL)^{-2}\) at the argument \(kL\)

 succeeded in 0ms:
62-
63-## 2026-10-21 历史机制接续补充（当前有效）
64-
65-用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。
66-
67-- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
68-- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
69-- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
70-- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。
71-
72:## Do not cite / superseded
73-
74-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
75-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
76-- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
77-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
78-
79-## 当前 main 已接收启动指令
80-
81-2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。
82-
--
165-
166-20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。
167-
168-
169-## 20:35实际首个C工人启动
170-
171-sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。
172-
173-C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。
174-
175:当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。
176-
177-Recorded 2026-10-21T20:36:04.494495+00:00

exec
/bin/bash -lc "sed -n '1,105p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 当前最高方向与实际分工：原题反例3C＋唯一性3U

用户原话（2026-10-22）：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U：2026-10-21 20:38:10UTC／香港时间04:38:10；首C证明工人04:35:13先启动。** 当前21:25UTC核实六份研究，按下表自然交接。main加至多一审核总8；旧b15审核21:14:28终结，当前仅a25获一次完整审核授权，实际启动以其native run为准。

**本授权明确替代下文历史UNIQUENESS_ONLY、只证明、禁止原题物理反例的human-closed及全研究N4/X2配置。** 原题固定k/d、系数一同一平面波、完整合法CB及全部复FF4不变。严格原题反例也是解决出口；旧分离材料、自由入射、有限模态或辅助引理反例均不充数。模型/当前账户、单审核、不得外发或接管其它项目/C158保留。U侧继续N两份额、X一份额。

| 份额 | 当前实际角色 | 具体问题、历史复用与非重复边界 | 实际交接 |
|---|---|---|---|
| C1 | stage11n，running round24 | 有限曲率非圆实心环面原题严格N构造，完整原p/全部三维响应；先核C081/C103，避免重复远近圆disk失败 | 20:58UTC新TASK assign/cmp/start；n23自然失败报告全文读后接续 |
| C2 | sub56，PID976300 | R019已审辅助entire入射双壁族向t=1原单位p的全局延续；查真正的几何逃逸/退化/源失配边界 | 21:13:22UTC新原生任务；正颈宽完整卡及最终变分补充自然结束并main全读 |
| C3 | sub57，PID984275 | 镜像相关的两个原CB：实际散射场完整奇部为零能否产生非对称分支；复用C049/C050真实加载，核C087标量假象 | 21:20:32UTC新原生任务；旧多相转移完整卡全读，不重复失败圆迹候选 |
| U1 | stage11r2b，running round25 | 零体积核心邻域中任意完整未知体的统一出射逆/真实源预算，核C043phase032；不偷用双向Mosco | 21:09:04UTC前新TASK实际round25，保留有价值在途证明 |
| U2 | stage11a，running round25 | 每固定轴向prolate强解析邻域的完整CB fiber定理单次gate；全保留a23/r2b24内证及C043/C137/C140/C142 | 21:24:30UTC前assign/cmp/start；a24报告及sub55最终whole审读全文读；唯一审核授权 |
| U3 | sub58，PID986671 | 已接受泛型X后，定向恢复未用原审历史的独立原源机制，服务例外X；先全失败综合，不重复genericity或C侧构造 | 21:22:55UTC原生接续b15自然释放份额；b15接受9c6765dbbdd8695f，211800Z报告已全读 |

**已核最新事实：9c6765dbbdd8695f（58项接受事实）。** 对每固定k,d，每个CB环境同位类中，q_D横截零为C∞开稠密且在光滑形状相对C^m(m≥6)中开稠密；有限零点排除该D的任意原题X竞争体。两种严格N及例外X仍未排除，不是泛型完整唯一性或保数据形变。b15实际correct/0/0、native完整S、完整自然报告均main读；main未冒称全P。非球强解析完整稿仍未接受，sub55最终whole审读无所见gap是advice。

21:15控制已完成全局评估、实际状态/共享候选/最新事实核查与每份额决定；下次21:45:31UTC，宏审核22:15:31UTC，原锚不重置。旧完整报告均按自然门禁读后派工；不强杀、不批量恢复。下文旧禁令、分工及接受前状态按原时点保存，以本节为当前入口。完整实际时间见HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md。

---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

codex
The statement defines its hypotheses explicitly, and the cited native fact has the stated conditional scopes in parts 2 and 4. I’m checking the forward construction next, especially the weighted inverse and the extension of the actual total field.
codex
The forward construction accounts for all azimuthal modes and retains the original plane-wave load. Its weighted estimates support the claimed extension through the fixed shell. I’m now checking the compact-core argument, including how it reaches an arbitrary competitor’s actual wall.
codex
The compact-core argument covers both cases for a strict inner competitor: an accessible wall patch outside the core, and the whole obstacle contained in the core. The remaining checks concern the supplied historical arguments and the external complex-analysis references.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Demailly "compact analytic" "separate points" "5.9" ...
web search: 
web search: Demailly Complex Analytic Differential Geometry June 21 2012 agbook pdf 5.9 ...
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
exec
/bin/bash -lc "curl --max-time 45 --fail --silent --show-error 'https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf' | pdftotext -layout - - | sed -n '5530,5625p;6200,6320p'" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
web search: site:fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf "global holomorphic" "separate" "finite" ...
 succeeded in 4935ms:
                                ′       ′                     ′
         S Aλ ⊂ B). Thus Aλ r (Aλ ∩ B) is dense in Aλ which is dense in Aλ , so
would imply
A r B = Aλ = C.                                                                        

(5.5) Theorem.
           T     For any family (Aλ ) of analytic sets in a complex space X, the inter-
section A = Aλ is an analytic subset of X. Moreover, the intersection is stationary on
every compact subset of X.
Proof. It is sufficient to prove the last statement, namely that every point x ∈ X has a
neighborhood Ω such that A ∩ Ω is already obtained as a finite intersection. However,
since OX,x is Noetherian, the family of germs of finite intersections has a minimum
                        T
element (B, x), B = Aλj , 1 ⩽ j ⩽ N . Let B̃ be the union of the global irreducible
components Bα of B which contain the point x ; clearly (B, x) = (B̃, x). For any set Aλ
in the family, the minimality of B implies (B, x) ⊂ (Aλ , x). Let Bα′ be the regular part of
any global irreducible component Bα of B̃. Then Bα′ ∩ Aλ is a closed analytic subset of
Bα′ containing a non empty open subset (the intersection of Bα′ with some neighborhood
                           ′           ′               ′
                T have Bα ∩ Aλ = Bα . Hence Bα = B α ⊂ Aλ for all Bα ⊂ B̃ and all Aλ ,
of x), so we must
thus B̃ ⊂ A = Aλ . We infer

                              (B, x) = (B̃, x) ⊂ (A, x) ⊂ (B, x),

and the proof is complete.                                                                     

   As a consequence of these general results, it is not difficult to show that a com-
plex space always admits a (locally finite) stratification such that the strata are smooth
manifolds.
104                            Chapter II. Coherent Sheaves and Analytic Spaces

(5.6) Proposition. Let X be a complex space. Then there is a locally stationary in-
creasing sequence of analytic subsets Yk ⊂ X, k ∈ N, such that Y0 is a discrete set and
such that Yk r Yk−1 is a smooth k-dimensional complex manifold for k ⩾ 1. Such a
sequence is called a stratification of X, and the sets Yk r Yk−1 are called the strata (the
strata may of course be empty for some indices k < dim X).
Proof. Let F be the family of irreducible analytic subsets Z ⊂ X which can be obtained
through a finite sequence of steps of the following types:

a) Z is an irreducible component of X ;
                                                      ′
b) Z is an irreducible component of the singular set Zsing of some member Z ′ ∈ F ;
c) Z is an irreducible component of some finite intersection of sets Zj ∈ F.

    Since X has locally finite dimension and since steps b) or c) decrease the dimension of
our sets Z, it is clear that F is a locally finite family of analytic sets
                                                                       S in X. Let Yk be the
union of all sets Z ∈ F of dimension ⩽ k. It is easily seen that Yk = X and that the
irreducible components of (Yk )sing are contained in Yk−1 (these components are either
intersections of components Zj ⊂ Yk or parts of the singular set of some component
Z ⊂ Yk , so there are in either case obtained by step b) or c) above). Hence Yk r Yk−1
is a smooth manifold and it is of course k-dimensional, because the components of Yk of
dimension < k are also contained in Yk−1 by definition.

(5.7) Theorem. Let X be an irreducible complex space. Then every non constant
holomorphic function f on X defines an open map f : X −→ C.
Proof. We show that the image f (Ω) of any neighborhood Ω of x ∈ X contains a neigh-
borhood of f (x). Let (Xl , x) be an irreducible component of the germ (X, x) (embedded
in Cn ) and ∆ = ∆′ × ∆′′ ⊂ Ω a polydisk such that the projection π : Xl ∩ ∆ −→ ∆′ is a
ramified covering. The function f is non constant on the dense open manifold Xreg , so
we may select a complex line L ⊂ ∆′ through 0, not contained in the ramification locus
of π, such that f is non constant on the one dimensional germ π −1 (L). Therefore we can
find a germ of curve
                                (C, 0) ∋ t 7−→ γ(t) ∈ (X, x)
such that f ◦ γ is non constant. This implies that the image of every neighborhood of
0 ∈ C by f ◦ γ already contains a neighborhood of f (x).                           

(5.8) Corollary. If X is a compact irreducible analytic space, then every holomorphic
function f ∈ O(X) is constant.

   In fact, if f ∈ O(X) was non constant, f (X) would be compact and also open in C
by Th. 5.7, a contradiction. This result implies immediately the following consequence.

(5.9) Theorem. Let X be a complex space such that the global holomorphic functions
in O(X) separate the points of X. Then every compact analytic subset A of X is finite.
Proof. A has a finite number of irreducible components Aλ which are also compact.
Every function f ∈ O(X) is constant on Aλ , so Aλ must be reduced to a single point. 
               § 6. Analytic Cycles and Meromorphic Functions                            105

§ 5.2. Coherent Sheaves over Complex Spaces
    Let X be a complex space and OX its structure sheaf. Locally, X can be identified
to an analytic set A in an open set Ω ⊂ Cn , and we have OX = OΩ /IA . Thus OX
is coherent over the sheaf of rings OΩ . It follows immediately that OX is coherent over
itself. Let S be a OX -module. If S̃ denotes the extension of S↾A to Ω obtained by setting
S̃x = 0 for x ∈ Ω r A, then S̃ is a OΩ -module, and it is easily seen that S↾A is coherent
over OX↾A if and only if S̃ is coherent over OΩ . If Y is an analytic subset of X, then Y
is locally given by an analytic subset B of A and the sheaf of ideals of Y in OX is the
quotient IY = IB /IA ; hence IY is coherent. Let us mention the following important
property of supports.

(5.10) Theorem. If S is a coherent OX -module, the support of S , defined as Supp S =
{x ∈ X ; Sx 6= 0} is an analytic subset of X.

Proof. The result is local, thus after extending S by 0, we may as well assume that X is
an open subset Ω ⊂ Cn . By (3.12), there is an exact sequence of sheaves

(7.13) Corollary. If X is a locally irreducible complex space, the normalization π :
Y −→ X is a homeomorphism.                                                        

(7.14) Remark. In general, for any open set U ⊂ X, we have an isomorphism
                                                             
                               π ⋆ : ÕX (U ) −→ OY π −1 (U ) ,
                                               ≃
(7.15)
116                               Chapter II. Coherent Sheaves and Analytic Spaces

whose inverse is given by the comorphism of π −1 : Xreg −→ Y ; note that ÕY (U ) = OY (U )
since Y is normal. Taking the direct limit over all neighborhoods U of a given point
x ∈ X, we get an isomorphism
                                                     M
(7.15′ )                         π ⋆ : ÕX,x −→                  OY,y .
                                                                     j
                                                  yj ∈π −1 (x)


In other words, ÕX is isomorphic to the direct image sheaf π⋆ OY , see (1.12). We will prove
later on the deep fact that the direct image of a coherent sheaf by a proper holomorphic
map is always coherent ([Grauert 1960], see 9.?.1). Hence ÕX = π⋆ OY is a coherent sheaf
over OX .



§ 8. Holomorphic Mappings and Extension Theorems
§ 8.1. Rank of a Holomorphic Mapping
   Our goal here is to introduce the general concept of the rank of a holomorphic map
and to relate the rank to the dimension of the fibers. As in the smooth case, the rank is
shown to satisfy semi-continuity properties.

(8.1) Lemma. Let F : X −→ Y be a holomorphic map from a complex space X to a
complex space Y .
a) If F is finite, i.e. proper with finite fibers, then dim X ⩽ dim Y .
b) If F is finite and surjective, then dim X = dim Y .

Proof. a) Let x ∈ X, (Xj , x) an irreducible component and m = dim(Xj , x).           S If−1(Yk , y)
are the irreducible components of Y at y = F (x), then (Xj , x) is contained in F (Yk ),
hence (Xj , x) is contained in one of the sets F −1 (Yk ). If p = dim(Yk , y), there is a ramified
covering π from some neighborhood of y in Yk onto a polydisk in ∆′ ⊂ Cp . Replacing
X by some neighborhood of x in Xj and F by the finite map π ◦ F↾Xj : Xj −→ ∆′ , we
may suppose that Y = ∆′ and that X is irreducible, dim X = m. Let r = rank dFx0
be the maximum of the rank of the differential of F on Xreg . Then r ⩽ min{m, p} and
the rank of dF is constant equal to r on a neighborhood U of x0 . The constant rank
theorem implies that the fibers F −1 (y) ∩ U are (m − r)-dimensional submanifolds, hence
m − r = 0 and m = r ⩽ p.

b) We only have to show that dim X ⩾ dim Y . Fix a regular point y ∈ Y of maximal
dimension. By taking the restriction F : F −1 (U ) −→ U to a small neighborhood U of y,
we may assume that Y is an open subset of Cp . If dim X < dim Y , then X is a union
of analytic manifolds of dimension < dim Y and Sard’s theorem implies that F (X) has
zero Lebesgue measure in Y , a contradiction.                                        

(8.2) Proposition.  For any holomorphic map F : X −→ Y , the fiber dimension
dim F −1 (F (x)), x is an upper semi-continuous function of x.

Proof. Without loss of generality, we may suppose that X is an analytic set in Ω ⊂ Cn ,
that F (X) is contained in a small neighborhood of F (x) in Y which is embedded in CN ,
              § 8. Holomorphic Mappings and Extension Theorems                             117

and that x = 0, F (x) = 0. Set A = F −1 (0) and s = dim(A, 0). We can find a linear form
ξ1 on Cn such that dim(A ∩ ξ1−1 (0), 0) = s − 1 ; in fact we need only select a point xj 6= 0
on each irreducible component (Aj , 0) of (A, 0) and take ξ1 (xj ) 6= 0. By induction, we
can find linearly independent forms ξ1 , . . . , ξs on Cn such that
                                                               
                         dim A ∩ ξ1−1 (0) ∩ . . . ∩ ξj−1 (0), 0 = s − j

for all j = 1, . . . , s ; in particular 0 is an isolated point in the intersection when j = s.
After a change of coordinates, we may suppose that ξj (z) = zj . Fix r ′′ so small that
           ′′                                                                  ′′
the ball B ⊂ Cn−s of center 0 and radius r ′′ satisfies A ∩ ({0} × B ) = {0}. Then
A is disjoint from the compact set {0} × ∂B ′′ , so there exists a small ball B ′ ⊂ Cs
                                    ′
of center 0 such that A ∩ (B × ∂B ′′ ) = ∅, i.e. F does not vanish on the compact set
              ′
K = X ∩ (B × ∂B ′′ ). Set ε = minK |F |. Then for |y| < ε the fiber F −1 (y) does not
            ′
intersect B × ∂B ′′ . This implies that the projection map π : F −1 (y) ∩ (B ′ × B ′′ ) −→ B ′
is proper. The fibers of π are then compact analytic subsets of B ′′ , so they are finite
by 5.9. Lemma 8.1 a) implies

          dim F −1 (y) ∩ (B ′ × B ′′ ) ⩽ dim B ′ = s = dim(A, 0) = dim(F −1 (0), 0).         


   Let X be a pure dimensional complex space and F : X −→ Y a holomorphic map.
For any point x ∈ X, we define the rank of F at x by
                                                                
(8.3)                   ρF (x) = dim(X, x) − dim F −1 (F (x)), x .

By the above proposition, ρF is a lower semi-continuous function on X. In particular,
if ρF is maximum at some point x0 , it must be constant in a neighborhood of x0 . The
maximum ρ(F ) = maxX ρF is thus attained on Xreg or on any dense open subset X ′ ⊂
Xreg . If X is not pure dimensional, we define ρ(F ) = maxα ρ(F↾Xα ) where (Xα ) are
the irreducible components of X. For a map F : X −→ CN , the constant rank theorem
implies that ρ(F ) is equal to the maximum of the rank of the jacobian matrix dF at
points of Xreg (or of X ′ ).

(8.4) Proposition. If F : X −→ Y is a holomorphic map and Z an analytic subset of
X, then ρ(F↾Z ) ⩽ ρ(F ).
Proof. Since each irreducible component of Z is contained in an irreducible component
of X, we may assume X irreducible. Let π : X̃ −→ X be the normalization of X and
Z̃ = π −1 (Z). Since π is finite and surjective, the fiber of F ◦ π at point x has the same
dimension than the fiber of F at π(x) by Lemma 8.1 b). Therefore ρ(F ◦ π) = ρ(F ) and
ρ(F ◦ π↾Z̃ ) = ρ(F↾Z ), so we may assume X normal. By induction on dim X, we may
also suppose that Z has pure codimension 1 in X (every point of Z has a neighborhood
V ⊂ X such that Z ∩ V is contained in a pure one codimensional analytic subset of V ).
But then Zreg ∩ Xreg is dense in Zreg because codim Xsing ⩾ 2. Thus we are reduced to
the case when X is a manifold and Z a submanifold, and this case is clear if we consider
the rank of the jacobian matrix.                                                          

(8.5) Theorem. Let F : X −→ Y be a holomorphic map. If Y is pure dimensional and
ρ(F ) < dim Y , then F (X) has empty interior in Y .
118                             Chapter II. Coherent Sheaves and Analytic Spaces

Proof. Taking the restriction of F to F −1 (Yreg ), we may assume that Y is a manifold.
Since X is a countable union of compact sets, so is F (X), and Baire’s theorem shows
that the result is local for X. By Prop. 8.4 and an induction on dim X, F (Xsing ) has
empty interior in Y . The set Z ⊂ Xreg of points where the jacobian matrix of F has rank
< ρ(F ) is an analytic subset hence, by induction again, F (Z) has empty interior. The

codex
The supplied C140 argument supports the curve conclusion used after dividing out the reference wall. The source searches also confirm Denkowski’s division lemma and the Mosco-convergence lemma cited in C043. I’m finishing the exact Demailly and special-function reference checks.
web search: 
web search: "Demailly" "agbook.pdf" "2012" "finite" ...
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: '(1.20)'
codex
The reference checks are complete. Demailly’s cited results match the uses in the proof, including the definition of a finite map as proper with finite fibers. I’m consolidating the findings and writing the verification JSON.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..04b38472e27dd92f1ea8e84a9e1bc175b6fe20d3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct for the stated strong analytic confocal-graph neighborhood of every fixed axial prolate reference. Sequential verification of Parts I–III and the historical arguments used in them found no critical errors or gaps. The two new internal modules were checked as proofs, without inheriting acceptance from their provenance or historical review labels.\n\nPart I establishes the full angular basis estimates uniformly in all azimuthal indices, including both tails and both directions of the weighted basis change. The multiplier estimates, diagonal reference inverse, same-weight forcing space, and negative-weight adjoint calculation justify the perturbation bound and Neumann inverse. The transparent load retains the original coefficient-one plane. The outgoing difference has the required weighted trace bound; radial propagation and normal convergence then give the claimed single-valued continuation on the entire fixed tube. Its identification with the actual field holds at every required real exterior point. All choices precede the perturbation and competitor.\n\nPart II correctly proves the capacity formula 8*pi*f/log((b+1)/(b-1)), constructs complex coordinate products inside the supplied tube, and removes the known reference-wall divisor. The supplied C140 carrying argument supports the required constant-radial-coordinate conclusion. The resulting common-zero dimension bound includes critical zeros and both branches of each axis fiber. Fixed side-boundary margins and proper finite projections establish stability under perturbation; the radial division formula supplies the quantitative quotient estimates. For a strict inner competitor, a maximizing confocal wall point supplies actual fluid access and a nonzero-conormal patch, producing the forbidden complex hypersurface. The complementary case places the entire competitor in the small-capacity core, where the supplied C043 phase031(B) applies at its stated arbitrary-competitor scope.\n\nThe actual fact-graph statement of f0504a2b98a31670 was read. Its parts 4 and 2 are applied with their stated hypotheses: C142 C0–C4 and the compact-cut analytic input establish the reference condition (W), and the constructed global ambient diffeomorphism meets the required support and C1 bounds. Consequently every distinct matching legal CB obstacle is strictly inside D_g, with the full hidden-fluid scope retained. Part III identifies the physical materials and reference continuations, restricts to a common tube, and chooses a positive final epsilon that supplies every consumer premise without circular dependence.\n\nExternal references were checked using arXiv theorem search first and primary-source retrieval where needed. The cited finite-projection results match [Demailly, version 2012-06-21, II.5.9 and II.8.1–8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). The division method matches [Denkowski, arXiv:1406.5310v1, Lemma 2.1](https://arxiv.org/pdf/1406.5310); the proof uses its explicit integral and does not assume a parameter theorem on a Banach ball. The historical Hilbert-space antecedent matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y). The coordinate, eigenvalue-shift and Hankel formulas agree with [DLMF 30.13](https://dlmf.nist.gov/30.13), [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and the cited equations of [Dunster v3](https://arxiv.org/pdf/1601.00699v3).\n\nNo applicable P1, P3, P5, P6, or inherited conditional-premise violation was found. The verdict establishes the stated singleton full fibers, with parameter-dependent thresholds; it does not extend the result to arbitrary known-body geometries or merely C1-small analytic perturbations.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..04b38472e27dd92f1ea8e84a9e1bc175b6fe20d3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct for the stated strong analytic confocal-graph neighborhood of every fixed axial prolate reference. Sequential verification of Parts I–III and the historical arguments used in them found no critical errors or gaps. The two new internal modules were checked as proofs, without inheriting acceptance from their provenance or historical review labels.\n\nPart I establishes the full angular basis estimates uniformly in all azimuthal indices, including both tails and both directions of the weighted basis change. The multiplier estimates, diagonal reference inverse, same-weight forcing space, and negative-weight adjoint calculation justify the perturbation bound and Neumann inverse. The transparent load retains the original coefficient-one plane. The outgoing difference has the required weighted trace bound; radial propagation and normal convergence then give the claimed single-valued continuation on the entire fixed tube. Its identification with the actual field holds at every required real exterior point. All choices precede the perturbation and competitor.\n\nPart II correctly proves the capacity formula 8*pi*f/log((b+1)/(b-1)), constructs complex coordinate products inside the supplied tube, and removes the known reference-wall divisor. The supplied C140 carrying argument supports the required constant-radial-coordinate conclusion. The resulting common-zero dimension bound includes critical zeros and both branches of each axis fiber. Fixed side-boundary margins and proper finite projections establish stability under perturbation; the radial division formula supplies the quantitative quotient estimates. For a strict inner competitor, a maximizing confocal wall point supplies actual fluid access and a nonzero-conormal patch, producing the forbidden complex hypersurface. The complementary case places the entire competitor in the small-capacity core, where the supplied C043 phase031(B) applies at its stated arbitrary-competitor scope.\n\nThe actual fact-graph statement of f0504a2b98a31670 was read. Its parts 4 and 2 are applied with their stated hypotheses: C142 C0–C4 and the compact-cut analytic input establish the reference condition (W), and the constructed global ambient diffeomorphism meets the required support and C1 bounds. Consequently every distinct matching legal CB obstacle is strictly inside D_g, with the full hidden-fluid scope retained. Part III identifies the physical materials and reference continuations, restricts to a common tube, and chooses a positive final epsilon that supplies every consumer premise without circular dependence.\n\nExternal references were checked using arXiv theorem search first and primary-source retrieval where needed. The cited finite-projection results match [Demailly, version 2012-06-21, II.5.9 and II.8.1–8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). The division method matches [Denkowski, arXiv:1406.5310v1, Lemma 2.1](https://arxiv.org/pdf/1406.5310); the proof uses its explicit integral and does not assume a parameter theorem on a Banach ball. The historical Hilbert-space antecedent matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y). The coordinate, eigenvalue-shift and Hankel formulas agree with [DLMF 30.13](https://dlmf.nist.gov/30.13), [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and the cited equations of [Dunster v3](https://arxiv.org/pdf/1601.00699v3).\n\nNo applicable P1, P3, P5, P6, or inherited conditional-premise violation was found. The verdict establishes the stated singleton full fibers, with parameter-dependent thresholds; it does not extend the result to arbitrary known-body geometries or merely C1-small analytic perturbations.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct for the stated strong analytic confocal-graph neighborhood of every fixed axial prolate reference. Sequential verification of Parts I–III and the historical arguments used in them found no critical errors or gaps. The two new internal modules were checked as proofs, without inheriting acceptance from their provenance or historical review labels.\n\nPart I establishes the full angular basis estimates uniformly in all azimuthal indices, including both tails and both directions of the weighted basis change. The multiplier estimates, diagonal reference inverse, same-weight forcing space, and negative-weight adjoint calculation justify the perturbation bound and Neumann inverse. The transparent load retains the original coefficient-one plane. The outgoing difference has the required weighted trace bound; radial propagation and normal convergence then give the claimed single-valued continuation on the entire fixed tube. Its identification with the actual field holds at every required real exterior point. All choices precede the perturbation and competitor.\n\nPart II correctly proves the capacity formula 8*pi*f/log((b+1)/(b-1)), constructs complex coordinate products inside the supplied tube, and removes the known reference-wall divisor. The supplied C140 carrying argument supports the required constant-radial-coordinate conclusion. The resulting common-zero dimension bound includes critical zeros and both branches of each axis fiber. Fixed side-boundary margins and proper finite projections establish stability under perturbation; the radial division formula supplies the quantitative quotient estimates. For a strict inner competitor, a maximizing confocal wall point supplies actual fluid access and a nonzero-conormal patch, producing the forbidden complex hypersurface. The complementary case places the entire competitor in the small-capacity core, where the supplied C043 phase031(B) applies at its stated arbitrary-competitor scope.\n\nThe actual fact-graph statement of f0504a2b98a31670 was read. Its parts 4 and 2 are applied with their stated hypotheses: C142 C0–C4 and the compact-cut analytic input establish the reference condition (W), and the constructed global ambient diffeomorphism meets the required support and C1 bounds. Consequently every distinct matching legal CB obstacle is strictly inside D_g, with the full hidden-fluid scope retained. Part III identifies the physical materials and reference continuations, restricts to a common tube, and chooses a positive final epsilon that supplies every consumer premise without circular dependence.\n\nExternal references were checked using arXiv theorem search first and primary-source retrieval where needed. The cited finite-projection results match [Demailly, version 2012-06-21, II.5.9 and II.8.1–8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). The division method matches [Denkowski, arXiv:1406.5310v1, Lemma 2.1](https://arxiv.org/pdf/1406.5310); the proof uses its explicit integral and does not assume a parameter theorem on a Banach ball. The historical Hilbert-space antecedent matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y). The coordinate, eigenvalue-shift and Hankel formulas agree with [DLMF 30.13](https://dlmf.nist.gov/30.13), [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and the cited equations of [Dunster v3](https://arxiv.org/pdf/1601.00699v3).\n\nNo applicable P1, P3, P5, P6, or inherited conditional-premise violation was found. The verdict establishes the stated singleton full fibers, with parameter-dependent thresholds; it does not extend the result to arbitrary known-body geometries or merely C1-small analytic perturbations.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..04b38472e27dd92f1ea8e84a9e1bc175b6fe20d3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct for the stated strong analytic confocal-graph neighborhood of every fixed axial prolate reference. Sequential verification of Parts I–III and the historical arguments used in them found no critical errors or gaps. The two new internal modules were checked as proofs, without inheriting acceptance from their provenance or historical review labels.\n\nPart I establishes the full angular basis estimates uniformly in all azimuthal indices, including both tails and both directions of the weighted basis change. The multiplier estimates, diagonal reference inverse, same-weight forcing space, and negative-weight adjoint calculation justify the perturbation bound and Neumann inverse. The transparent load retains the original coefficient-one plane. The outgoing difference has the required weighted trace bound; radial propagation and normal convergence then give the claimed single-valued continuation on the entire fixed tube. Its identification with the actual field holds at every required real exterior point. All choices precede the perturbation and competitor.\n\nPart II correctly proves the capacity formula 8*pi*f/log((b+1)/(b-1)), constructs complex coordinate products inside the supplied tube, and removes the known reference-wall divisor. The supplied C140 carrying argument supports the required constant-radial-coordinate conclusion. The resulting common-zero dimension bound includes critical zeros and both branches of each axis fiber. Fixed side-boundary margins and proper finite projections establish stability under perturbation; the radial division formula supplies the quantitative quotient estimates. For a strict inner competitor, a maximizing confocal wall point supplies actual fluid access and a nonzero-conormal patch, producing the forbidden complex hypersurface. The complementary case places the entire competitor in the small-capacity core, where the supplied C043 phase031(B) applies at its stated arbitrary-competitor scope.\n\nThe actual fact-graph statement of f0504a2b98a31670 was read. Its parts 4 and 2 are applied with their stated hypotheses: C142 C0–C4 and the compact-cut analytic input establish the reference condition (W), and the constructed global ambient diffeomorphism meets the required support and C1 bounds. Consequently every distinct matching legal CB obstacle is strictly inside D_g, with the full hidden-fluid scope retained. Part III identifies the physical materials and reference continuations, restricts to a common tube, and chooses a positive final epsilon that supplies every consumer premise without circular dependence.\n\nExternal references were checked using arXiv theorem search first and primary-source retrieval where needed. The cited finite-projection results match [Demailly, version 2012-06-21, II.5.9 and II.8.1–8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). The division method matches [Denkowski, arXiv:1406.5310v1, Lemma 2.1](https://arxiv.org/pdf/1406.5310); the proof uses its explicit integral and does not assume a parameter theorem on a Banach ball. The historical Hilbert-space antecedent matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y). The coordinate, eigenvalue-shift and Hankel formulas agree with [DLMF 30.13](https://dlmf.nist.gov/30.13), [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and the cited equations of [Dunster v3](https://arxiv.org/pdf/1601.00699v3).\n\nNo applicable P1, P3, P5, P6, or inherited conditional-premise violation was found. The verdict establishes the stated singleton full fibers, with parameter-dependent thresholds; it does not extend the result to arbitrary known-body geometries or merely C1-small analytic perturbations.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof is correct for the stated strong analytic confocal-graph neighborhood of every fixed axial prolate reference. Sequential verification of Parts I–III and the historical arguments used in them found no critical errors or gaps. The two new internal modules were checked as proofs, without inheriting acceptance from their provenance or historical review labels.\n\nPart I establishes the full angular basis estimates uniformly in all azimuthal indices, including both tails and both directions of the weighted basis change. The multiplier estimates, diagonal reference inverse, same-weight forcing space, and negative-weight adjoint calculation justify the perturbation bound and Neumann inverse. The transparent load retains the original coefficient-one plane. The outgoing difference has the required weighted trace bound; radial propagation and normal convergence then give the claimed single-valued continuation on the entire fixed tube. Its identification with the actual field holds at every required real exterior point. All choices precede the perturbation and competitor.\n\nPart II correctly proves the capacity formula 8*pi*f/log((b+1)/(b-1)), constructs complex coordinate products inside the supplied tube, and removes the known reference-wall divisor. The supplied C140 carrying argument supports the required constant-radial-coordinate conclusion. The resulting common-zero dimension bound includes critical zeros and both branches of each axis fiber. Fixed side-boundary margins and proper finite projections establish stability under perturbation; the radial division formula supplies the quantitative quotient estimates. For a strict inner competitor, a maximizing confocal wall point supplies actual fluid access and a nonzero-conormal patch, producing the forbidden complex hypersurface. The complementary case places the entire competitor in the small-capacity core, where the supplied C043 phase031(B) applies at its stated arbitrary-competitor scope.\n\nThe actual fact-graph statement of f0504a2b98a31670 was read. Its parts 4 and 2 are applied with their stated hypotheses: C142 C0–C4 and the compact-cut analytic input establish the reference condition (W), and the constructed global ambient diffeomorphism meets the required support and C1 bounds. Consequently every distinct matching legal CB obstacle is strictly inside D_g, with the full hidden-fluid scope retained. Part III identifies the physical materials and reference continuations, restricts to a common tube, and chooses a positive final epsilon that supplies every consumer premise without circular dependence.\n\nExternal references were checked using arXiv theorem search first and primary-source retrieval where needed. The cited finite-projection results match [Demailly, version 2012-06-21, II.5.9 and II.8.1–8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). The division method matches [Denkowski, arXiv:1406.5310v1, Lemma 2.1](https://arxiv.org/pdf/1406.5310); the proof uses its explicit integral and does not assume a parameter theorem on a Banach ball. The historical Hilbert-space antecedent matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y). The coordinate, eigenvalue-shift and Hankel formulas agree with [DLMF 30.13](https://dlmf.nist.gov/30.13), [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and the cited equations of [Dunster v3](https://arxiv.org/pdf/1601.00699v3).\n\nNo applicable P1, P3, P5, P6, or inherited conditional-premise violation was found. The verdict establishes the stated singleton full fibers, with parameter-dependent thresholds; it does not extend the result to arbitrary known-body geometries or merely C1-small analytic perturbations.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..04b38472e27dd92f1ea8e84a9e1bc175b6fe20d3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261021T213348Z_4d6a4a01a5eb/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct for the stated strong analytic confocal-graph neighborhood of every fixed axial prolate reference. Sequential verification of Parts I–III and the historical arguments used in them found no critical errors or gaps. The two new internal modules were checked as proofs, without inheriting acceptance from their provenance or historical review labels.\n\nPart I establishes the full angular basis estimates uniformly in all azimuthal indices, including both tails and both directions of the weighted basis change. The multiplier estimates, diagonal reference inverse, same-weight forcing space, and negative-weight adjoint calculation justify the perturbation bound and Neumann inverse. The transparent load retains the original coefficient-one plane. The outgoing difference has the required weighted trace bound; radial propagation and normal convergence then give the claimed single-valued continuation on the entire fixed tube. Its identification with the actual field holds at every required real exterior point. All choices precede the perturbation and competitor.\n\nPart II correctly proves the capacity formula 8*pi*f/log((b+1)/(b-1)), constructs complex coordinate products inside the supplied tube, and removes the known reference-wall divisor. The supplied C140 carrying argument supports the required constant-radial-coordinate conclusion. The resulting common-zero dimension bound includes critical zeros and both branches of each axis fiber. Fixed side-boundary margins and proper finite projections establish stability under perturbation; the radial division formula supplies the quantitative quotient estimates. For a strict inner competitor, a maximizing confocal wall point supplies actual fluid access and a nonzero-conormal patch, producing the forbidden complex hypersurface. The complementary case places the entire competitor in the small-capacity core, where the supplied C043 phase031(B) applies at its stated arbitrary-competitor scope.\n\nThe actual fact-graph statement of f0504a2b98a31670 was read. Its parts 4 and 2 are applied with their stated hypotheses: C142 C0–C4 and the compact-cut analytic input establish the reference condition (W), and the constructed global ambient diffeomorphism meets the required support and C1 bounds. Consequently every distinct matching legal CB obstacle is strictly inside D_g, with the full hidden-fluid scope retained. Part III identifies the physical materials and reference continuations, restricts to a common tube, and chooses a positive final epsilon that supplies every consumer premise without circular dependence.\n\nExternal references were checked using arXiv theorem search first and primary-source retrieval where needed. The cited finite-projection results match [Demailly, version 2012-06-21, II.5.9 and II.8.1–8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). The division method matches [Denkowski, arXiv:1406.5310v1, Lemma 2.1](https://arxiv.org/pdf/1406.5310); the proof uses its explicit integral and does not assume a parameter theorem on a Banach ball. The historical Hilbert-space antecedent matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y). The coordinate, eigenvalue-shift and Hankel formulas agree with [DLMF 30.13](https://dlmf.nist.gov/30.13), [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and the cited equations of [Dunster v3](https://arxiv.org/pdf/1601.00699v3).\n\nNo applicable P1, P3, P5, P6, or inherited conditional-premise violation was found. The verdict establishes the stated singleton full fibers, with parameter-dependent thresholds; it does not extend the result to arbitrary known-body geometries or merely C1-small analytic perturbations.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
246,944
{
  "verification_report": {
    "summary": "The proof is correct for the stated strong analytic confocal-graph neighborhood of every fixed axial prolate reference. Sequential verification of Parts I–III and the historical arguments used in them found no critical errors or gaps. The two new internal modules were checked as proofs, without inheriting acceptance from their provenance or historical review labels.\n\nPart I establishes the full angular basis estimates uniformly in all azimuthal indices, including both tails and both directions of the weighted basis change. The multiplier estimates, diagonal reference inverse, same-weight forcing space, and negative-weight adjoint calculation justify the perturbation bound and Neumann inverse. The transparent load retains the original coefficient-one plane. The outgoing difference has the required weighted trace bound; radial propagation and normal convergence then give the claimed single-valued continuation on the entire fixed tube. Its identification with the actual field holds at every required real exterior point. All choices precede the perturbation and competitor.\n\nPart II correctly proves the capacity formula 8*pi*f/log((b+1)/(b-1)), constructs complex coordinate products inside the supplied tube, and removes the known reference-wall divisor. The supplied C140 carrying argument supports the required constant-radial-coordinate conclusion. The resulting common-zero dimension bound includes critical zeros and both branches of each axis fiber. Fixed side-boundary margins and proper finite projections establish stability under perturbation; the radial division formula supplies the quantitative quotient estimates. For a strict inner competitor, a maximizing confocal wall point supplies actual fluid access and a nonzero-conormal patch, producing the forbidden complex hypersurface. The complementary case places the entire competitor in the small-capacity core, where the supplied C043 phase031(B) applies at its stated arbitrary-competitor scope.\n\nThe actual fact-graph statement of f0504a2b98a31670 was read. Its parts 4 and 2 are applied with their stated hypotheses: C142 C0–C4 and the compact-cut analytic input establish the reference condition (W), and the constructed global ambient diffeomorphism meets the required support and C1 bounds. Consequently every distinct matching legal CB obstacle is strictly inside D_g, with the full hidden-fluid scope retained. Part III identifies the physical materials and reference continuations, restricts to a common tube, and chooses a positive final epsilon that supplies every consumer premise without circular dependence.\n\nExternal references were checked using arXiv theorem search first and primary-source retrieval where needed. The cited finite-projection results match [Demailly, version 2012-06-21, II.5.9 and II.8.1–8.2](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). The division method matches [Denkowski, arXiv:1406.5310v1, Lemma 2.1](https://arxiv.org/pdf/1406.5310); the proof uses its explicit integral and does not assume a parameter theorem on a Banach ball. The historical Hilbert-space antecedent matches [Chandler-Wilde et al., Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y). The coordinate, eigenvalue-shift and Hankel formulas agree with [DLMF 30.13](https://dlmf.nist.gov/30.13), [DLMF 10.49](https://dlmf.nist.gov/10.49), [DLMF 10.50](https://dlmf.nist.gov/10.50), and the cited equations of [Dunster v3](https://arxiv.org/pdf/1601.00699v3).\n\nNo applicable P1, P3, P5, P6, or inherited conditional-premise violation was found. The verdict establishes the stated singleton full fibers, with parameter-dependent thresholds; it does not extend the result to arbitrary known-body geometries or merely C1-small analytic perturbations.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
