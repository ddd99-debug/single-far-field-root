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
