# Complete AUTHOR_UNVERIFIED actual all-mode oblate forward and face-stability proof

Worker stage11a, continuation round26; execution_backend: PHAROS.
No fact_submit is authorized or made. One complete author result follows.
Accepted fact536348d713ad1b11 is reused only at valid method scope; all oblate transitions are internal.

<!-- BEGIN S.md -->
# Actual all-mode oblate continuation and physical-face stability

execution_backend: PHAROS. Worker stage11a, continuation round26.
Status: AUTHOR_UNVERIFIED complete proof attempt. No fact_submit is
authorized or performed. This statement is not a new accepted fact.

Fix k>0, a real unit vector d, c in R^3, a>0, and s>0. The only incident
field is p(x)=exp(ik d·x), with coefficient exactly one. Put

    eta=d·omega, omega_perp=omega-eta d,
    X(xi,omega)=c+a[sqrt(1+xi^2) omega_perp+xi eta d],
    K={c+y:y·d=0, |y|<=a}.

For real xi>0 and omega in S^2 this map is a real analytic diffeomorphism
onto R^3\K. Write xi(x),omega(x) for its inverse. Extend xi by zero on K.
The reference obstacle is E=K union {x outside K:0<xi(x)<s}; its semiaxes
are a sqrt(1+s^2), a sqrt(1+s^2), as, and its short axis is parallel to d.

Let Q={omega in C^3:omega·omega=1}, with bilinear dot product, and let
Q_S={omega in Q:|Im omega|<S}. Complex vector norms are Hermitian.
Its closure in Q is compact. A perturbation g is holomorphic on a
neighborhood of this closure, real on S^2, with norm
||g||_S=sup_(Q_S)|g|. Define the whole material

    D_g=K union {x outside K:0<xi(x)<s+g(omega(x))}.

A legal CB obstacle here means a nonempty bounded open material with
path-connected material, a connected complete compact embedded
one-sided C-infinity boundary, and connected own exterior. For such a
body D let U_D=p+u_D be its actual whole-exterior sound-soft total field,
with outgoing u_D and FF4 normalization

    u_D(r theta)=exp(ikr)F_D(theta;d,k)/(4 pi r)+O(r^-2).

All modes and all complex far-field values are retained.

## Forward theorem

There are finite S,C>0 and epsilon>0, depending only on the fixed
k,d,c,a,s, and a connected conjugation-invariant open set
mathcal D in C^3 containing all of R^3\K, such that every allowed g
with ||g||_S<epsilon has the following properties.

1. D_g is a legal CB obstacle. Its entire boundary is
   {X(s+g(omega),omega):omega in S^2}. It is the image of E under a
   global C-infinity diffeomorphism equal to the identity near K and
   outside a fixed compact set. In particular the displayed disk is
   inside the open material, not a separately appended boundary.

2. The actual U_(D_g) has a single-valued holomorphic continuation H_g
   to mathcal D, solving sum_j partial_(z_j)^2 H_g+k^2 H_g=0 there.
   It agrees with the actual field on EVERY real point of its own
   exterior, and

       sup_(mathcal D)|H_g-H_0| <= C ||g||_S.                 (S1)

   Here H_0 is constructed by the same full outgoing inverse with
   g=0. On R^3\K it is the actual reference continuation supplied by
   C142, by equality on the exterior and analytic continuation.
   C142 is not assumed to supply the perturbed continuation.

   Thus, for every fixed compact T subset R^3\K, a tau_T>0 chosen
   independently of g gives T_(tau_T)(T) subset mathcal D and the
   same bound there. All fixed derivatives have bounds
   C_(T,r)||g||_S on a smaller tube. T may be the whole compact set
   {|x-c|<=R, dist(x,K)>=rho}, for preassigned finite R and rho>0,
   or any larger compact required by a later consumer. There is no
   restriction to a boundary collar or to an exterior compact.

3. More precisely, put b=s+2, h=1/4, and

       Omega={xi:-h<Re xi<b+2, |Im xi|<h}.

   There is a jointly holomorphic separated-coordinate field
   mathcal H_g on Omega x Q_1, with

       sup_(Omega x Q_1)|mathcal H_g-mathcal H_0|
                                  <= C_sep ||g||_S,          (S2)

   whose real positive-xi restriction agrees with H_g(X(xi,omega))
   wherever 0<xi<b+2. It is given by the normally convergent full
   outgoing expansion

       mathcal H_g(xi,omega)
         =exp(ik d·c)exp(ika xi eta)
             +sum_(n>=0, |m|<=n) A_(g,n,m) r_(n,m)(xi;b)
                                                     Psi_(n,m)(omega).

   Psi_(n,m) is an orthonormal full-sphere eigenbasis of
   -Delta_S+(ka)^2(1-eta^2), simultaneously diagonalizing longitude
   rotations; r_(n,m) is its ACTUAL outgoing radial solution normalized
   at xi=b. The coefficients are obtained from the complete physical
   total-field inverse and its original p load. All fixed derivatives
   converge normally on smaller product charts, including through
   xi=0. No m=0 assumption is imposed on g or this field.

4. Fix any closed interior annulus

       P={c+y:y·d=0, r_-<=|y|<=r_+},  0<r_-<r_+<a.

   There are a common complex neighborhood mathcal F_P of a fixed
   real cylinder {y+t d:y in P, |t|<=delta_P}, with delta_P>0, and
   two holomorphic fields H_g^+,H_g^- on mathcal F_P. All choices are
   independent of g. On positive real heights H_g^+ agrees with H_g;
   on negative real heights H_g^- agrees with H_g. They give the
   two PHYSICAL one-sided traces of the continuation fixed by the
   actual exterior:

       H_g^+(y)=lim_(delta down to 0)H_g(y+delta d),
       H_g^-(y)=lim_(delta down to 0)H_g(y-delta d).           (S3)

   Each limit is uniform on P. After fixed shrinkage of the
   neighborhood, for either sign and every fixed derivative order r,

       ||H_g^sign-H_0^sign||_(C^r on the closed cylinder)
                                         <= C_(P,r)||g||_S,
       sup_(mathcal F_P)|H_g^sign-H_0^sign|
                                         <= C_P||g||_S.     (S4)

   In particular, the bound for the physical heights +delta and
   -delta has NO negative power of delta and is uniform for
   0<delta<=delta_P. Its difference from the corresponding face
   difference is bounded by C_(P,1) delta ||g||_S.
   The separate absolute height-to-trace errors are at most M_P delta,
   with M_P fixed before g.

   The two charts cover opposite sheets of the disk. This assertion
   does not identify H_g^+ and H_g^- across P or extend H_g as a
   single ambient field across a nonzero jump.

## Original-reference jump consequence, with its input paid internally

For each fixed parameter set above, there is a fixed annulus P_* as in
part 4 and j_*>0 for which

    |H_0^+(y)-H_0^-(y)|>=j_*  (y in P_*).                    (S5)

The proof of this reference statement is included, using the full odd
original-plane load and actual outgoing flux. It is the mechanism
identified in stage11r2b round26, GMf955d04191cbe097; that unverified
packet is not a predecessor. No estimate from it is assumed.

With C_* the value constant from (S4) on this fixed annulus, decrease
epsilon to epsilon_J<=min(epsilon,j_*/(8(C_*+1))). Then every such g
has face jump at least 3j_*/4. There is a fixed delta_J>0 such that

    |H_g(y+delta d)-H_g(y-delta d)|>=j_*/2
                 (y in P_*, 0<delta<=delta_J).               (S6)

Consequently no ambient H^1 function on a neighborhood of K agrees
with this continuation off K. Any H^1 filling on
P_* x (-delta,delta) with these physical end values has energy at least
|P_*| j_*^2/(8 delta). This concerns attempted fillings, not an
unproved assertion about edge-energy blowup of H_g.

All thresholds, domains and annuli are chosen before g and before any
arbitrary competitor. There is no uniformity as k,a,s degenerate.
This is a forward and face-stability theorem in a fixed strong analytic
topology. It does not assert stability for all C^1-small analytic walls,
arbitrary-incidence geometry, a new full-CB-fiber theorem, or the
project's general CB uniqueness target.

<!-- END S.md -->

<!-- BEGIN P.md -->
# Complete author proof of the actual oblate forward theorem

execution_backend: PHAROS. AUTHOR_UNVERIFIED. Round26, stage11a.
No fact_submit, independent verdict, or new accepted fact is claimed.
All new estimates are internal steps of this one complete result.

The accepted native fact 536348d713ad1b11 contains the earlier prolate
full-field method, including its weighted angular and full-real-inverse
proofs. Its conclusion remains prolate. Below the reusable angular
argument is reproduced for the bounded potential Q(1-eta²); the oblate
weak form, radial propagation through zero, and physical sheet/domain
arguments are derived explicitly. No oblate conclusion is obtained by
substituting a sign into the statement of that fact.

The exact C137 packet002 Lemma2 and first part of Lemma6 supply the
original full outgoing foundation used also in that accepted proof.
Section3 below states and reconstructs it in the present realization.
C142's existing actual ellipsoid field receives its original credit.
We construct the reference by our own inverse as well, so no unverified
reference or sibling estimate is a carrying premise.

Use area d omega of mass 4pi on S², inner products linear first, and
anti-duals of conjugate-linear continuous functionals. A rigid choice
of frame puts e3=d and retains the phase exp(ik d·c). Set

    q=ka, Q=q², P(xi)=1+xi², eta=omega3,
    L_j=(e_j cross omega)·grad_S, Z=L_3=partial_phi.

The L_j are global polynomial tangent fields on the complex quadric.
The letter P for the polynomial P(xi) is distinguished by its argument
from a physical disk annulus P in the statement.

## 0. Exact geometry, smoothness, and the real weak form

For real x outside K, write v=x-c, z=v·d, v_perp=v-zd, and R²=v·v.
Define

    Delta=(R²-a²)²+4a²z²,
    u=(R²-a²+sqrt(Delta))/(2a²),
    xi=sqrt(u),
    omega_perp=v_perp/[a sqrt(1+u)], eta=z/(a xi).       (0.1)

Delta>0 outside the focal rim and u>0 precisely on R³\K. The positive
roots in (0.1) therefore define a real analytic inverse on R³\K.
Indeed u is the unique positive root of

    a²u²+(a²-R²)u-z²=0,

equivalently |v_perp|²/[a²(1+u)]+z²/(a²u)=1. This identity proves
omega·omega=1 and X(xi,omega)=x, including the axes. The inverse is
global without a longitude angle. Continuity of xi extended by zero
on K follows directly from this formula. E is exactly the open ellipsoid
|v_perp|²/[a²(1+s²)]+z²/(a²s²)<1.

For xi>0 the squared metric factors in coordinates (xi,eta,phi) are

    a²(xi²+eta²)/P, a²(xi²+eta²)/(1-eta²),
    a²P(1-eta²).

The volume factor is a³(xi²+eta²). The angular identity is

    (xi²+eta²)/[P(1-eta²)]=1/(1-eta²)-1/P.

Consequently the exact physical weak energy on a confocal shell is

 a integral [ P u_xi conjugate(v_xi)
       +sum_j L_j u conjugate(L_j v)
       -P^(-1) Zu conjugate(Zv)
       -Q(xi²+eta²)u conjugate(v)] dxi d omega,        (0.2)

and the outer normal-area pairing on xi=b is

    (partial_nu u)dS=a P(b)u_xi d omega.              (0.3)

These follow by differentiation of X and extend across the axes in
smooth sphere charts. On every fixed xi interval bounded below by a
positive number the energy metric is uniformly elliptic: in particular
||grad_Su||²-P^(-1)|Zu|² >= (1-P^(-1))||grad_Su||²,
and 1-P^(-1)=xi²/P>0. None of these real ellipticity bounds is used at
xi=0. The extension there will use a regular radial ODE and separate
physical charts.

The formulas agree with the primary coordinate check DLMF30.14,
equations30.14.1,3–7. Our angular parameter in DLMF30.2 is gamma²=-q²
and its eigenvalue is our lambda. The metric and operator needed here
have been derived rather than imported as asymptotic estimates.

## 1. The fixed angular spaces and a two-sided factorial matrix bound

Let Y_(ell,m), ell>=|m|, be the area-orthonormal complex spherical harmonics,
with -Delta_S Y_(ell,m)=ell(ell+1)Y_(ell,m) and ZY_(ell,m)=imY_(ell,m).
For each m, the closed span of these harmonics is invariant under

    A_q=-Delta_S+Q(1-eta²).

Its diagonal unperturbed operator has compact resolvent. Adding the bounded nonnegative
self-adjoint multiplication Q(1-eta²) preserves self-adjointness and compact
resolvent, for example by the resolvent identity at a sufficiently negative
real point. The min-max principle applied on this fixed m space gives an
orthonormal eigenbasis Psi_(n,m), n>=|m|, with

    n(n+1)<=lambda_(n,m)<=n(n+1)+Q.                    (1.1)

Choose this basis also to diagonalize the commuting reflection eta->-eta
on each finite-dimensional eigenspace; in the m=0 sector choose it real.
No prescribed degree-parity sign or simplicity is assumed.
All m spaces together give the full L² sphere basis. There is no global
simple-spectrum assumption, and every cross-m degeneracy is retained.
The parameter q and these eigenvectors remain real-parameter objects
throughout; they are not reselected at complex shape parameters.

Write C^(m)_(ell,n)=<Psi_(n,m),Y_(ell,m)>. These matrices are unitary on
their respective sequence spaces. Multiplication by eta sends degree ell
only to ell-1 and ell+1, preserving m: the product is a degree ell+1
polynomial, and orthogonality against lower harmonics eliminates degrees
below ell-1. Its parity eliminates degree ell. Consequently V=Q(1-eta²) has bandwidth two, is nonnegative,
and has norm <=Q, independently of m. Both tail recurrences below
apply to this V, including its diagonal part.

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


## 3. The complete fixed outgoing inverse and all separated modes

Fix b=s+2 and I=(s,b). Let V be the zero-inner-trace space with norm

    ||u||_V²=sum_(n,m) integral_I
                  (|u'_(n,m)|²+(n+1)²|u_(n,m)|²) dxi. (3.1)

It equals physical H¹ on this fixed shell with equivalent norms.
Indeed (0.2) has a uniformly positive metric here, and
< A_q u,u >=||grad_Su||²+Q||(1-eta²)^(1/2)u||².
Together with (1.1) this identifies the degree norm. The endpoint trace
estimate, with N=n+1, is

    N|u_(n,m)(b)|²<=C_I integral_I(|u'|²+N²|u|²).     (3.2)

Integrate the fundamental theorem over the last interval of length
min((b-s)/2,1/N), and use 2N|u u'|<=N²|u|²+|u'|².
This proves (3.2) with a uniform N constant. A right inverse at b is

    Eh=rho(xi) sum h_(n,m)e^(-N(b-xi))Psi_(n,m),

where rho is one near b and zero near s. Integration of the exponential
gives ||Eh||_V²<=C sum N|h_(n,m)|². There is the same outward lift at b
on a fixed collar. Section1 identifies these trace norms with the full
physical H^(1/2) and, by duality, H^(-1/2). All these constructions
commute with inserting an exponential angular weight.

Here is the fixed outgoing foundation in the exact scope used. For any
fixed smooth obstacle with connected exterior and any enclosing sphere
of radius R, the form integral(grad u·grad conjugate(v)-k²u conjugate(v))
minus the COMPLETE outgoing sphere DtN pairing is an isomorphism from
zero-whole-inner-trace H¹ onto its anti-dual. It constructs the actual
outgoing solution for every k>0, with no excluded interior frequency.
This is C137 packet002 Lemma2, explicitly present in the accepted proof
of native fact536348d713ad1b11; the complete needed mechanism follows.

For spherical degree ell the outgoing function is

 h_ell(z)=(-i)^(ell+1)e^(iz)/z
      sum_(j=0)^ell [(ell+j)!/(j!(ell-j)!)](i/(2z))^j.

Its positive square is

 |h_ell(z)|²=z^-2 sum_(j=0)^ell c_(ell,j)z^(-2j),
 c_(ell,j)=(2j)!(ell+j)!/[2^(2j)(j!)²(ell-j)!]>0

for real z>0. Substitution in the radial equation checks the finite
formula. Differentiating |z h_ell|² gives
S'''+4[1-ell(ell+1)/z²]S'+4ell(ell+1)S/z³=0;
coefficient comparison gives precisely the displayed c_(ell,j), with
c_(ell,0)=1. The outgoing Wronskian is z² Im(conjugate(h_ell)h'_ell)=1.
Thus the exact sphere multipliers mu_ell=k h'_ell(kR)/h_ell(kR) obey

    -(ell+1)/R<=Re mu_ell<=-1/R,
    0<Im mu_ell<=k, |mu_ell|<=(ell+1)/R+k.            (3.3)

Their full form is bounded H^(1/2)->H^(-1/2); its imaginary quadratic
form is strictly positive on every nonzero trace. For a trace f, the
full exterior series has radial factors h_ell(kr)/h_ell(kR).
The coefficient ratios
c_(ell,j-1)/c_(ell,j)<=2/[ell(ell-j+1)] imply, on each fixed
R<=r<=R1 and ell>=1,

 |h_ell(kr)/h_ell(kR)|<=(R/r)^(ell+1)e^((kR1)²/ell),
 |partial_r h_ell(kr)|<=[(ell+1)/r+k]|h_ell(kr)|.

Integration gives the complete H¹ extension bound from H^(1/2);
its conormal is the full multiplier in (3.3). On any larger sphere
this series is smooth. The outgoing Green layer of those Cauchy data
has the same harmonic coefficients by the radial Green identity;
therefore it equals the complete extension. Its compact-surface kernel
gives the Sommerfeld and full far-field expansions. This establishes
whole-series radiation without interchanging an uncontrolled modal
limit with infinity.

Adding (k²+1) times the volume L² pairing to the bounded form makes its
real part coercive by (3.3). The H¹->L² embedding on the fixed smooth
bounded region is compact: finite boundary charts give an H¹ extension
to boxes and Fourier tail truncation gives compactness. Thus subtracting
the mass is a compact perturbation of an isomorphism of index zero.
For specificity, approximating the compact operator by finite-rank K_N
with ||K-K_N||<1 factors I-K into an invertible Neumann factor and
I-L with finite-rank L. Relative to range(L) and its orthogonal
complement the latter is an upper triangular matrix with one square
finite-dimensional block and an identity block. Its injectivity is
equivalent to surjectivity and a bounded inverse.

A kernel vector has zero sphere trace by the strictly positive
imaginary form in (3.3), and zero conormal by the weak equation.
Zero extension across the sphere is a homogeneous weak Helmholtz field.
Interior regularity and analyticity make it zero on the connected
truncated exterior. Analyticity follows, for example, by observing that
e^(kt)u(x) is harmonic in four variables. This proves injectivity and
the finite inverse. The same argument proves outgoing uniqueness for
every real D_g below. Nonzero inner Dirichlet data are handled by an
H¹ lift, and the exterior solution is attached by the full sphere
operator. This proves the stated foundation with its own fixed-domain
constants, not a numerical constant transported from another geometry.

Apply it to the fixed ellipsoid xi=b. Its full outgoing Poisson
operator is denoted P_b. Define D_b h=partial_xi P_b h at b in the weak
sense. Green's formula, (0.3), and the outward lift give

    ||D_b h||_(H^(-1/2)_q)<=C_b||h||_(H^(1/2)_q).     (3.4)

Pair its conormal with a collar lift of the test trace and bound the
volume energy by the two H¹ norms. Thus (3.4) is obtained from real
physical estimates before any inward continuation.

For h=Psi_(n,m), project the actual Poisson solution at each xi onto
that angular mode. Its projection r solves

    (P r')'+[Q P-lambda_(n,m)+m²/P]r=0, r(b)=1.       (3.5)

This sign follows from (0.2): its modal angular term is
lambda-Q-m²/P, so its total zeroth-order weak coefficient is
lambda-QP-m²/P. At large xi,
|X-c|=a xi+O(xi^-1) and its unit direction is omega+O(xi^-2), with
differentiated uniform expansions. The actual complete spherical
radiation expansion gives r=O(xi^-1), (partial_xi-iq)r=O(xi^-2).
Consequently r Psi_(n,m) is an outgoing Euclidean solution with the
same boundary trace. Fixed exterior uniqueness identifies it with
P_b Psi_(n,m). This holds for every signed m and every multiplicity.

Write this actual normalized solution as r_(n,m)(xi;b) and
mu_(n,m)=r'_(n,m)(b;b). From (3.4) on a single mode,

    D_b Psi_(n,m)=mu_(n,m)Psi_(n,m),
    |mu_(n,m)|<=C_b(n+1).                            (3.6)

There is no division by an assumed complex zero-free radial function.
Normalization at b is supplied by the boundary problem itself.
For every h in H^(1/2)_q, continuity of P_b and full basis convergence
give

    P_b h=sum_(n,m)h_(n,m)r_(n,m)(xi;b)Psi_(n,m)       (3.7)

in H¹ on every fixed finite real exterior shell. Its conormal is the
complete diagonal D_b, including both infinite degree tails.

## 4. Confocal realization and the exact positive-weight inverse

On V let B_0 be (0.2) minus a P(b)<D_b u_b,v_b>. Dividing by a gives

 sum_(n,m) { integral_I[P u' conjugate(v')
          +(lambda_(n,m)-QP-m²/P)u conjugate(v)] dxi
                  -P(b)mu_(n,m)u(b)conjugate(v(b)) }. (4.1)

It is bounded V->V' by (3.2),(3.4). The WHOLE operator, including the
outer conormal-area term, is diagonal. The physical unit-normal DtN
alone is not being called diagonal.

To prove onto, choose an enclosing sphere outside xi=b. For F in V',
apply F to the restriction of a test function on the larger
zero-inner-trace H¹ space. This defines a bounded functional there.
Solve by section3. Outside b the result is homogeneous and outgoing,
so is P_b of its trace. Restrict the result to I. Extend any test in V
past b by its trace lift and use Green's identity to cancel the exterior
volume term with (0.3). This gives B_0 u=F and a finite bound
||u||_V<=M_0||F||_(V'). Conversely a kernel vector glued to its outgoing
P_b extension solves the zero-forcing larger problem and vanishes.
Thus B_0 is an isomorphism with ||B_0^-1||<=M_0.
No sign for Re D_b and no interior nonresonance premise was used.

Let W_t multiply the (n,m) coefficient by e^(tn), also on anti-dual
coefficients. For finite real t set

    V_t={u:W_tu in V}, Y_t={F:W_tF in V'},
    ||u||_(V_t)=||W_tu||_V, ||F||_(Y_t)=||W_tF||_(V').

For positive t these are genuine subspaces of V and V'. Y_t is NOT
the ordinary anti-dual of V_t, which would have the opposite weight.
For negative t use completions of finite arrays where needed.
Equation (4.1) commutes with W_t on finite arrays. Each mode and its
orthogonal complement are invariant under B_0 and its inverse by
uniqueness. Orthogonal summation of their inverse estimates and
density give

    ||B_0^-1||_(Y_t->V_t)<=M_0                       (4.2)

for every finite t>=0. This is a weighted realization of one fixed real
inverse. It does not require inversion of a large complex deformation.

## 5. Complete oblate pullback and the negative-weight dual estimate

Choose a fixed smooth cutoff chi on (0,infinity), zero near zero,
one near s, and zero on a neighborhood of b and above. Its support
can be contained in (s/2,b). For the fixed radial coordinate v put

    T_g(v,omega)=v+chi(v)g(omega), J_g=1+chi'(v)g,
    h_j=chi L_jg, h_Z=chi Zg.

If g is real and small in C¹, J_g>0 and T_g>0. The map
Phi_g(X(v,omega))=X(T_g(v,omega),omega) is a global real diffeomorphism
off K: each ray maps increasingly onto itself and the inverse is smooth
in sphere charts. It equals the identity on an open confocal ellipsoid
about K, so extends smoothly through K by the identity. It is identity
outside a compact set, sends E onto precisely D_g, and transports the
whole boundary and both material and exterior connectedness. This proves
all CB legality assertions. The cutoff and Cauchy bound (2.6) also give
||Phi_g-Id||_(C¹)<=C_S||g||_S with fixed constants.

The chain rule is
u_xi=w_v/J_g, L_ju=L_jw-h_jw_v/J_g, Zu=Zw-h_Zw_v/J_g,
and dxi=J_g dv. Substitution in (0.2) gives the complete pulled form

 a integral [ P(T_g)/J_g w_v conjugate(z_v)
  +J_g sum_j(L_jw-h_jw_v/J_g)
                         (conjugate(L_jz)-h_j conjugate(z_v)/J_g)
  -J_g/P(T_g)(Zw-h_Zw_v/J_g)
                         (conjugate(Zz)-h_Z conjugate(z_v)/J_g)
  -Q(T_g²+eta²)J_g w conjugate(z)] dv d omega.        (5.1)

The outer term is unchanged, because the map is the identity on its
whole collar. For complex g, (5.1) means holomorphic coefficient
extension: h_j,h_Z,J_g,P(T_g) in its second factors are NOT conjugated.
This is the inverse-transpose complexified geometric formula.

The complete scalar coefficient list is

 w_v conjugate(z_v):
       P(T_g)/J_g+sum_j h_j²/J_g-h_Z²/[J_g P(T_g)];
 L_jw conjugate(L_jz): J_g;
 Zw conjugate(Zz): -J_g/P(T_g);
 L_jw conjugate(z_v), w_v conjugate(L_jz): -h_j;
 Zw conjugate(z_v), w_v conjugate(Zz): +h_Z/P(T_g);
 w conjugate(z): -Q(T_g²+eta²)J_g.                  (5.2)

The physical volume a³(T_g²+eta²)J_g has canceled the Laplacian
denominator. In (5.2) the ONLY denominators are J_g and 1+T_g².
In particular the complex equation T_g²+eta²=0 introduces no inverse
coefficient in the weak operator. This is essential for a wide angular
analytic input; small real C¹ control alone would not suffice.

Fix finite t>=0 provisionally, put sigma_1=sinh(t+2), and S=sigma_1+1.
Cauchy (2.6) bounds h_j on Q_sigma1 by C||g||_S uniformly in v.
Choose epsilon_0>0 so that ||g||_S<epsilon_0 gives
|J_g-1|<1/2 and |T_g-v|<min(s/4,1/4) on I x Q_sigma1.
Since v is real and |Im T_g|<1/4, Re(1+T_g²)>15/16.
All inverse coefficients are bounded. The differences of every
coefficient in (5.2) from its g=0 value have sup norm <=C_(t,S)||g||_S
on Q_sigma1, uniformly in v. This follows by the reciprocal-difference
identity, the displayed linear and quadratic h terms, and
|eta|²<=1+sigma_1². Choose epsilon_0<=1 to absorb quadratic g terms.
The term eta²(J_g-1) is included.

The analytic multiplier bound (2.4), with T=t+1, and the two basis
changes (1.4) give, for each coefficient difference c,

    sup_v||W_(+/-t) M_c W_(+/-t)^-1||_(L²->L²)
                                     <=C_(t,S)||g||_S. (5.3)

For D equal to partial_v, any L_j, Z, or the identity, (2.5) gives

    ||W_(+/-t)D W_(+/-t)^-1||_(V->L²)<=C_t.          (5.4)

If D* is the unweighted anti-dual adjoint, exact pairing on finite
arrays gives

    W_t D* W_t^-1=(W_-t D W_-t^-1)*.                 (5.5)

Thus the negative-weight estimate in (5.4), not an unproved dual
positive-weight assertion, bounds (5.5) from L² to V'. Each term
of B_g-B_0 is D* M_c E. Multiplying these three bounded conjugations,
then summing the finite coefficient list, proves

    ||W_t(B_g-B_0)W_t^-1||_(V->V')
                                    <=A_(t,S)||g||_S. (5.6)

The factorial envelope (1.4) and multiplier sum (2.4) pay all
infinite sums. These are same-weight estimates; iterations will not
spend angular width. Every constant is known from fixed geometry,
the real inverse, and a convergent scalar majorant.

## 6. The original load, the complete inverse, and actual-field identity

On xi=b put

    p_b=exp(ik d·c)exp(iq b eta), p'_b=iq eta p_b,
    F_p(v)=a P(b)<p'_b-D_b p_b,v_b>.                  (6.1)

This is the TOTAL-field transparent load, because only U-p is outgoing.
The pullback is identity near b, so this load is independent of g.
No new illumination, angular incident derivative, or free source is
introduced. The translation phase and coefficient one are preserved.

For every finite t, p_b and p'_b are bounded and holomorphic on every
finite Q_sigma. Choose T>t+1 in (2.1), sum its entire exponential
tail with the trace polynomial factors, and use (1.4). This gives
p_b in H^(1/2)_(t,q), p'_b in H^(-1/2)_(t,q). By (3.6), D_b maps
the first to the second. The weighted trace (3.2) therefore gives

    ||F_p||_(Y_t)<=L_t<infinity.                     (6.2)

This bound is for the specified original load before solving, not for
an unknown solution trace.

If M_0 A_(t,S)||g||_S<1/2, the norm-convergent Neumann series on the
SINGLE space V_t gives

    w_g=B_g^-1 F_p, ||B_g^-1||_(Y_t->V_t)<=2M_0,
    ||w_g-w_0||_(V_t)<=2M_0² A_(t,S)L_t||g||_S.      (6.3)

For real g, w_g lies in V. Push it through Phi_g into the actual
truncated fluid, and attach outside b the field
p+P_b(w_g(b)-p_b). Values match, and (5.1),(6.1) match conormals.
Green's formula gives a homogeneous Helmholtz field with zero entire
inner trace and outgoing scattered part. Interior and smooth-boundary
regularity give the usual physical solution. The uniqueness proved
in section3 identifies it with U_(D_g) on its COMPLETE own exterior.

Set A_g=w_g(b)-p_b and h_g=A_g-A_0. They are full angular arrays, and

    ||A_g||_(H^(1/2)_(t,q))<=C_t,
    ||h_g||_(H^(1/2)_(t,q))<=C_h||g||_S.             (6.4)

Here C_t is uniform for the chosen small ball. In coefficients the
second bound means sum_(n,m)(n+1)e^(2tn)|h_(g,n,m)|²<=C_h²||g||_S².
Thus the field has been identified physically, with its full original
load, before defining any continuation inside the obstacle.

## 7. All-m radial propagation through zero and normal convergence

Now choose the finite t used in sections5–6. Let h=1/4 and
Omega={-h<Re xi<b+2, |Im xi|<h}. On its closure put

    delta=min|1+xi²|>0, Pmax=max|1+xi²|,
    ell_Omega=max|xi-b|.

In fact Re(1+xi²)>=15/16. The radial equation (3.5) has holomorphic
nonsingular coefficients on a neighborhood of this closure. Its actual
initial data (1,mu_(n,m)) at b define a single-valued holomorphic
solution there by ordinary linear ODE uniqueness; the rectangle is
simply connected. In particular zero is an ordinary point of this
equation, for EVERY azimuthal order.

For N=n+1 the state y=(r,P r'/N) satisfies exactly

 y'=[ 0                         N/P
      (lambda_(n,m)-m²/P-QP)/N     0 ] y.             (7.1)

Using |m|<=n and (1.1), the induced l¹ matrix norm is at most B N,
where B=2+2/delta+Q(1+Pmax) is a safe fixed bound. The initial state
has norm at most 1+P(b)C_b by (3.6). Gronwall on the straight segment
from b gives

    sup_(Omega)|r_(n,m)|<=C_rad exp(L_rad n),
    L_rad=B ell_Omega,
    C_rad=(1+P(b)C_b)exp(L_rad).                     (7.2)

The full term -m²/P in (7.1) is retained. No fixed-m asymptotic
or sign argument near the disk is substituted for this uniform bound.

Combine (7.2) with (2.8) on Q_1. Put L_out=L_rad+asinh(1) and choose

    t=L_out+2, sigma_1=sinh(t+2), S=sigma_1+1.        (7.3)

All are finite and fixed before g. For any A in H^(1/2)_(t,q),

 sup_(Omega x Q_1)|sum A_(n,m)r_(n,m)Psi_(n,m)|
   <=C ||A||_(H^(1/2)_(t,q))
                  [sum_(n>=0)(2n+1)e^(-2(t-L_out)n)]^(1/2). (7.4)

This is Cauchy-Schwarz after dividing each term by
sqrt(n+1)e^(tn). The complete multiplicity 2n+1 is present.
The same estimate with n>=N gives a tail tending to zero uniformly.
It proves normal absolute convergence, joint holomorphy, and all fixed
mixed derivative convergence by Cauchy estimates on smaller product
charts. This includes xi=0 and negative xi in Omega.

Define

 mathcal H_g(xi,omega)=exp(ik d·c)exp(iq xi eta)
                     +sum A_(g,n,m)r_(n,m)(xi;b)Psi_(n,m)(omega). (7.5)

Equations (6.4),(7.4) prove (S2), a uniform absolute bound as well,
and the analogous derivative bounds on smaller products. For real
b<xi<b+1 its scattered series agrees with the actual P_b A_g by
(3.7). H¹ agreement implies pointwise agreement since both sides
are continuous. Each summand solves physical Helmholtz on xi>0 by
(0.2),(3.5); normal derivative convergence passes the equation to the
sum, including the physical axes.

For real g reduce epsilon so s/2<s+g<b. The set

    {X(xi,omega):s+g(omega)<xi<b+2}

is connected: move outward at fixed omega to any fixed leaf between
sup(s+g) and b+2, then along that connected leaf. Analytic unique
continuation from b<xi<b+1 identifies (7.5) with the actual U_(D_g)
on this ENTIRE real fluid set. No inward continuation was used to
construct the physical inverse. In particular its limit on xi=s+g
is the actual zero whole-wall trace.

## 8. One common physical complex domain covering all real points off K

This section supplies a single-valued physical domain, not merely
separated-coordinate notation. For a complex point z in C³ set
v=z-c, Z=v·d, V=v-Zd, R2=v·v, and define

    D(z)=(R2-a²)²+4a² Z²,
    u(z)=(R2-a²+sqrt(D(z)))/(2a²),
    xi(z)=sqrt(u(z)),
    omega(z)=V/[a sqrt(1+u(z))]+[Z/(a xi(z))]d.       (8.1)

Start where Re D>0 and Re u>0, using the principal square roots.
Also require xi in Omega and omega in Q_1. These conditions define
an open branch domain D_br. The identity
a²u²+(a²-R2)u-Z²=0 proves omega·omega=1 there.
Since Re u>0, sqrt(1+u) is unambiguous; alternatively it is the
positive continuation of sqrt(P(xi)). Formula (8.1) has no polar
angle or division by a transverse radius. Every real point with
0<xi<b+2 belongs to this domain.

On D_br the function H_in,g=mathcal H_g(xi(z),omega(z)) is
single-valued holomorphic with the uniform difference bound (7.4).
On the component containing the real shell it solves complex
Helmholtz: the holomorphic differential expression vanishes on the
real open shell and hence identically by the several-variable
identity theorem (apply the one-variable identity theorem successively
in local real boxes). The same reasoning applies to any restriction
below. The real shell is connected, so is contained in one component.

To attach a common complex exterior, set

    R0=a sqrt(1+(b+1/2)²),
    ell=[a(b+2)-R0]/10>0.

Positivity follows from b=s+2>2. Every point of the real sphere
|x-c|=R0 has b+1/2<=xi<=sqrt(1+(b+1/2)²)<b+1.
Thus this whole sphere and a fixed collar are within the already
identified exterior and the convergent continuation.

On the larger real collar
R0+ell/2<=|x-c|<=R0+4ell, the coordinates still satisfy 0<xi<b+2.
Its compactness gives theta>0 so that its complex tube of width
2theta lies in D_br, has coordinates in smaller product subsets,
and theta<ell/2. Shrink theta if necessary for the same coordinate
and derivative controls on the sphere |x-c|=R0 and a collar of it.
All choices involve only the fixed data.

Let D_in be the connected component, containing the indicated real
points, of

    D_br intersect {|Re(z-c)|<R0+3ell, |Im z|<theta}.

It contains every real x outside K with |x-c|<R0+3ell. To see that
these real points are connected, write the radial upper bound as
xi<sqrt(((R0+3ell)/a)²-1+eta²), whose minimum is positive.
Each point can move on its confocal ray to a common sufficiently
small positive xi leaf, and that leaf is connected. D_in is
conjugation invariant because its defining conditions are and the
component contains a real set.

Let

    D_out={z:|Re(z-c)|>R0+ell, |Im z|<theta}.

For y on the sphere S_R0 and z=x+i v in D_out,

    Re((z-y)·(z-y))=|x-y|²-|v|²>ell²-theta²>0.

The principal outgoing kernel
Phi_k(z-y)=exp(ik sqrt((z-y)·(z-y)))/(4pi sqrt((z-y)·(z-y)))
is therefore holomorphic there. Use the actual scattered Cauchy
data f_g=H_in,g-p and t_g=partial_nu(H_in,g-p) on S_R0 and define

 H_out,g(z)=p(z)+integral_(S_R0)
             [f_g(y)partial_(nu_y)Phi_k(z-y)-Phi_k(z-y)t_g(y)]dS_y. (8.2)

The sign uses the normal directed out of the ball. On the real
exterior it is exactly the actual outgoing representation, by section3
and Green's identity. Both data and their differences are bounded in
C^0 by C and C||g||_S respectively, from (7.4) and Cauchy estimates
on the fixed sphere collar. Thus (8.2) is a complete physical
representation, not an independently prescribed layer density.

The kernel and its indicated y derivative are uniformly bounded
throughout D_out. Indeed the squared root has modulus bounded away
from zero by ell²-theta²; as |x| grows its modulus grows proportionally
to |x-y|. Moreover |Im sqrt((x-y+i v)²)|<=|v|<=theta:
squaring the usual formula for the imaginary part reduces this to
((x-y)·v)²<=|x-y|²|v|². Hence its exponential is bounded by e^(k theta).
The differentiated kernel contains only fixed k, reciprocal powers
of this root, and bounded ratios of |z-y| to the root. This proves

    sup_(D_out)|H_out,g-H_out,0|<=C_out||g||_S.       (8.3)

Differentiation on compact subsets or under the compact-surface
integral proves holomorphy and the complex Helmholtz equation.

The intersection D_in intersect D_out is EXACTLY the tube-shaped set
R0+ell<|Re(z-c)|<R0+3ell, |Im z|<theta: the whole of this set
was placed in D_br by the compact collar choice and is connected,
so it lies in the chosen D_in component. This intersection is
connected and contains the real full collar. On that collar (7.5)
and (8.2) equal the same actual field. The holomorphic identity
theorem gives equality throughout the intersection.

We may therefore glue them on

    mathcal D=D_in union D_out.                     (8.4)

It is a fixed connected conjugation-invariant open set, and contains
ALL real R³\K. Formula (8.4) and the two proven sup bounds give (S1).
The gluing has been checked on the entire overlap, so no unexplained
monodromy or incompatible continuation branch is being suppressed.
On every real exterior point the glued field is the actual U_(D_g).

Every compact T subset R³\K has a positive tube radius inside this
open set by compactness; Cauchy estimates on a smaller tube give
the stated derivative bounds. This holds even when T includes the
whole material-interior region outside a prescribed neighborhood
of K. The real field is single-valued on all R³\K; no statement about
a single physical value on K has been made.

For g=0 our field is the unique actual reference field outside E.
C142 Lemma5.1 supplies a real analytic single-valued continuation
on the same connected R³\K; analytic unique continuation therefore
identifies it with H_0 there. At its oblate endpoint, C142 uses
z_old=sqrt(1+xi²), alpha=0 and
A=-Delta+q²(1-eta²), B=-L_12². Changing variable in its radial equation
gives exactly (3.5). Thus geometry, normalization, and every active
mode agree. The old exact-ellipsoid uniqueness result is not being
reproved or claimed as new.

## 9. Explicit physical face charts and uniform height estimates

Fix 0<r_-<r_+<a and its physical annulus P. Write a nearby complex
point as c+v+z d, where v·d=0, and set

    A=a²-v·v-z²,
    D=A²+4a² z²,
    B=sqrt(A+sqrt(D)),
    xi_+=sqrt(2)z/B, xi_-=-sqrt(2)z/B,
    eta_+=B/(a sqrt(2)), eta_-=-B/(a sqrt(2)),
    omega_perp=v/[a sqrt(1+xi_+²)],
    omega_+=omega_perp+eta_+d, omega_-=omega_perp+eta_-d. (9.1)

On the real annulus at z=0, A=a²-|v|²>0,
B=sqrt(2(a²-|v|²))>0. Compactness gives a complex neighborhood
mathcal F of a fixed real cylinder with y in P and |z|<=2delta_P
where all roots in (9.1) have their positive branches, the two maps
are holomorphic, and their images lie in smaller subsets of
Omega x Q_1. Take the annulus slightly enlarged first, still away
from center and rim, so subsequent Cauchy estimates have a fixed
buffer. This choice and delta_P are made independently of g.

The algebraic identity
(-A+sqrt(D))(A+sqrt(D))=4a²z² shows xi_+²=u and
omega_perp·omega_perp+eta_+²=1. Also a xi_+eta_+=z.
Thus X(xi_sign,omega_sign)=c+v+z d on both charts. These are
explicit nonsingular inverse charts even at z=0. For real z>0,
xi_+>0 and eta_+>0, so the plus chart equals the physical inverse
(8.1). For real z<0, xi_->0 and eta_-<0, so the minus chart equals
that physical inverse. The same is true when v varies over the
whole annulus; this is not a limit confined to a coordinate ray.

Define H_g^sign=mathcal H_g(xi_sign,omega_sign) on mathcal F.
They are holomorphic and agree with H_g on their respective open
real half-cylinders. The identity theorem also gives the Helmholtz
equation on each whole chart. On z=0 their coordinates are

    (0, v/a +sqrt(1-|v|²/a²)d) for the upper face,
    (0, v/a -sqrt(1-|v|²/a²)d) for the lower face.     (9.2)

This proves (S3) as the actual PHYSICAL one-sided limits of the
continuation fixed by the exterior.

The maps in (9.1) are fixed independently of g. Pulling back (7.4)
gives sup_mathcalF |H_g^sign-H_0^sign|<=C_P||g||_S.
On a slightly smaller fixed neighborhood, Cauchy's formula gives
all C^r estimates in (S4). In particular with a fixed C_(P,1),

 |[(H_g-H_0)(y+delta d)]-[(H_g^+-H_0^+)(y)]|
                    <=C_(P,1)delta||g||_S,
 |[(H_g-H_0)(y-delta d)]-[(H_g^--H_0^-)(y)]|
                    <=C_(P,1)delta||g||_S.          (9.3)

These hold uniformly for y in P and 0<delta<=delta_P. Applying
the same derivative estimate to the uniformly bounded absolute
field, or adding the fixed reference derivative bound, gives
|H_g(y±delta d)-H_g^±(y)|<=M_P delta with M_P fixed before g.

There is NO division by physical height in these bounds. The disk
rim, where A can vanish, is excluded from the fixed annulus; this
is why the chart constants remain finite down to delta=0. Their
possible deterioration as r_+ approaches a is not a hidden
delta-dependence.

The involution (xi,omega_perp,eta)->(-xi,omega_perp,-eta) leaves
X unchanged. At a disk point it exchanges the two lifts in (9.2).
The separated field need not be invariant under it. Continuing the
plus chart to negative physical heights gives its continuation
through the disk on that sheet, not generally the original lower
physical branch. We never glue these two charts together as one
field across P when their values differ.

## 10. Paying the fixed reference jump and retaining it for all perturbations

This section reproduces only the reference mechanism needed for the
jump consequence, with credit to stage11r2b round26. Its unverified
bounds and its separate zero-volume-core source theorem are not
premises. Our already proved all-mode normal convergence replaces
any additional assumption about reference tails.

For each n,m, the real radial equation (3.5) has real coefficients.
Thus its flux

    J_(n,m)=P(xi) Im(conjugate(r_(n,m))r'_(n,m))

is constant for real xi, including through zero. It is strictly
positive. To see this without an assumed special-function
normalization, integrate the actual separated exterior solution
from xi=b to a large sphere. Its imaginary flux at b is
a P(b) Im(mu_(n,m)), since ||Psi||_2=1. It equals the sphere
outgoing imaginary form, a sum of the strictly positive weights
in (3.3) times squared sphere trace coefficients. The trace is
nonzero: if it were zero then its outgoing conormal would also be
zero, and uniqueness would contradict boundary Psi at b.
Therefore J_(n,m)>0. It follows that r_(n,m)(0;b) and
r_(n,m)(s;b) are nonzero, as is r'_(n,m)(0;b).
No excluded frequency or selected nonzero low mode is involved.

At g=0, the normal series converges on xi=s and equals the actual
zero boundary value there. If p_(s,n,m) are the complete coefficients
of exp(ik d·c)exp(iq s eta), then

    A_(0,n,m) r_(n,m)(s;b)=-p_(s,n,m).               (10.1)

This follows by integrating the uniformly convergent series against
each basis mode. For m!=0 the right side is zero, so the corresponding
A_(0,n,m) is zero. This is a symmetry statement for the reference
only; the perturbed series throughout sections5–9 retains all m.

In the m=0 angular sector, reflection R:eta->-eta commutes with the
real self-adjoint A_q. Choose its orthonormal eigenbasis real and
simultaneously diagonalizing R, with signs e_n in {+1,-1}.
This is possible on every finite-dimensional eigenspace, and the
whole spectrum is retained. Its odd eigenvectors span the full
odd subspace. No need to assume an ordering parity for low modes
or simplicity across different m.

The odd component of the original wall load is
exp(ik d·c)i sin(qs eta). Parseval gives the EXACT positive mass

    sum_(e_n=-1)|p_(s,n,0)|²
       =2pi[1-sin(2qs)/(2qs)]>0.                   (10.2)

The bracket is positive because qs>0 and sin(qs eta) is not
identically zero on (-1,1). All coefficients, including any
individual zeros, remain in (10.2).

Set J(omega)=mathcal H_0(0,omega)-mathcal H_0(0,R omega).
The plane term cancels. By (10.1) and the already proved normal
convergence,

    J(omega)=-2 sum_(e_n=-1)
       p_(s,n,0)[r_(n,0)(0;b)/r_(n,0)(s;b)]Psi_(n,0)(omega). (10.3)

This is the full odd reference jump. Its coefficients equal those
of the normally convergent original sum at zero, so the potentially
small denominators in the alternate expression (10.3) introduce no
unproved summability assertion. Parseval, (10.2), and the nonzero
radial factors show ||J||_L²(S²)>0. Thus cancellation of the whole
jump is impossible. J is axisymmetric, continuous and odd in eta.
There is an eta_0 strictly between zero and one with
gamma=|J(eta_0)|>0. Its smooth derivative is bounded by some fixed
M on [eta_0/2,(1+eta_0)/2], as follows from the product-chart
Cauchy estimates at xi=0.

Choose

    h_*=min(eta_0/2,(1-eta_0)/2,gamma/[2(M+1)])>0,
    j_*=gamma/2,
    r_-=a sqrt(1-(eta_0+h_*)²),
    r_+=a sqrt(1-(eta_0-h_*)²).

If necessary decrease h_* strictly so 0<r_-<r_+<a.
The mean-value bound gives |J|>=j_* on this whole eta interval,
hence on its complete physical annulus P_*. All its quantities
are fixed reference data, obtained before g or any competitor.
This proves (S5) internally. No unverified reference estimate has
entered the theorem, and no exact-oblate uniqueness is being
counted as a new result.

Apply section9 to this fixed annulus and let C_* be its value
difference constant. With
epsilon_J<=min(epsilon,j_*/[8(C_*+1)]), the two face errors total
at most j_*/4. The perturbed face jump is at least 3j_*/4.
Let M_0^face be a fixed bound for each reference normal derivative
on the two closed half-cylinders. Choose, before g,

    delta_J=min(delta_P,j_*/[8(M_0^face+1)]).

The reference jump at opposite heights differs from its face
jump by at most 2M_0^face delta<=j_*/4. The two perturbed height
errors are at most 2C_*||g||_S<=j_*/4 uniformly down to zero.
This proves (S6) with j_*/2, in the order
reference and annulus -> constants -> epsilon_J,delta_J -> g,delta.

If an ambient H¹ function near K agreed with H_g off K, its almost
everywhere normal slices through P_* would be one-dimensional H¹
functions, hence have equal continuous one-sided values. Their
agreement with the two smooth half-chart fields would force the
two traces equal almost everywhere, contradicting the positive
jump on the whole annulus. Slicing follows by smooth approximation
in the fixed Lipschitz annular cylinder and Fubini for the function
and its weak normal derivative. For an H¹ filling with the end
values in (S6), the one-dimensional inequality gives

 |v(y,delta)-v(y,-delta)|²
      <=2delta integral_(-delta)^delta|partial_d v(y,t)|²dt.

Integrating over the annulus yields |P_*|j_*²/(8delta).
This is an obstruction to an ambient filling; no claim about
divergence of H_g's own deleted-rim energy is needed.

## 11. Complete order of choices and downstream scope

Choose b=s+2 and the cutoff; build the fixed real inverse, Poisson
operator, C_b and M_0. Then choose the radial rectangle and its
finite loss L_rad, t=L_rad+asinh(1)+2, and the finite strong
analytic width S in (7.3). The coefficient constants A_(t,S),
load constant L_t, and trace constants are now fixed independently
of g. Choose epsilon>0 less than all of:

* the Cauchy-to-real-C¹ bound required for the global Phi_g;
* the two coefficient bounds in section5, and 1;
* 1/[2M_0(A_(t,S)+1)];
* s/2 and a number ensuring s+g<b.

Use strict smaller thresholds if an equality could occur. These
are finitely many positive numbers. The separated estimates then
hold simultaneously. Choose R0,ell,theta and mathcal D from the
fixed geometry and product domain. For any prescribed annulus
choose its fixed face chart and height. These operations can be
performed before g; no norm of an unknown continuation appears
in any smallness requirement. Section10 chooses the fixed
reference annulus and further positive epsilon_J,delta_J before
any perturbation. Equivalently all constructions can be listed
and their finite minimum taken at the end.

The original g=0 field can be constructed at any chosen finite
weight using the same diagonal B_0 and original plane load.
Uniqueness in V identifies these constructions. Thus the
reference used to select the annulus does not depend on a
circular choice of an unknown perturbed trace or neighborhood.

The conclusion supplies a whole actual forward continuation,
uniform all-mode stability on one connected physical complex
domain, and both physical disk faces with uniform height control.
The positive disk capacity is neither assumed small nor removed.
No competitor enters the construction or thresholds.

A perturbed-oblate full-fiber consumer is still separate: it must
combine an accepted whole-confined-body/source theorem with the
needed known-wall/common-zero and accessible-wall reduction for
arbitrary original legal CB competitors. GM030158f23ed65c17 is
AUTHOR_UNVERIFIED and unused here. The reference C142 and native
f0504a2b98a31670 do not automatically furnish that new integrated
consumer. No new full-fiber or general CB conclusion is asserted.
The entire present result remains an author proof attempt until
a separately authorized whole verification.


<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# Result of the oblate forward assignment

execution_backend: PHAROS. AUTHOR_UNVERIFIED; no gate or new fact.

The answer in this author proof is affirmative for every fixed axial
oblate reference and a sufficiently small, preselected strong analytic
neighborhood. The same coefficient-one plane produces the actual
complete field, including every azimuthal mode of an arbitrary
two-angle perturbation.

The construction gives one connected, conjugation-invariant physical
complex domain containing all real R^3 outside the focal disk. On this
domain the continued field differs from the reference by at most
C||g||_S. It therefore supplies whole compact off-disk regions needed
by a later zero-set argument, not merely an exterior collar.

The radial equation is regular at xi=0 for all m. Its scaled ODE has
a fixed exponential loss in n; the strong angular weight pays it.
Explicit plus and minus physical charts then give uniform face bounds
C_P||g||_S and the same bound at heights +/-delta all the way down to
zero. The error in replacing a height difference by its face difference
is O(delta ||g||_S). There is no hidden inverse power of delta.

The full weighted proof includes both angular tails, rows and columns,
both basis directions, same-weight multipliers, the negative-weight
adjoint estimate, the exact original-plane transparent load, and the
complete outgoing inverse. The physical domain is constructed by
principal branches near the punctured disk and an explicit outgoing
Green layer outside a fixed sphere; equality is checked on the entire
connected overlap.

The reference nonzero-jump mechanism from stage11r2b round26 is credited
and reproduced internally using this construction's own estimates.
Actual radial flux makes every radial factor nonzero at zero and s.
The whole odd original load has squared norm
2pi[1-sin(2kas)/(2kas)]>0. Parseval rules out complete cancellation,
so a fixed annulus and positive margin exist. For an explicit further
epsilon choice, every perturbation keeps a positive actual jump and
has no ambient H^1 extension across the disk. No unverified sibling
result is used as a predecessor.

The prolate conclusion of accepted fact536348d713ad1b11 is not enlarged
by citation. Its reusable methods are adapted inside this complete new
proof. C137 retains the full real outgoing foundation, and C142 retains
the exact reference field and exact ellipsoid uniqueness. The new
oblate statement has not been verified.

Route worth continuing: yes. The next useful step is one complete
independent reading of S/P, particularly the all-m negative-weight
operator estimate, the global physical-domain gluing, and the two
face maps. Main must decide any later whole gate or integration.

A perturbed-oblate full-fiber theorem remains separate. The uniform
source-budget packet GM030158f23ed65c17 remains unverified, and a whole
arbitrary-competitor/common-zero/accessibility consumer still needs its
proper integration and gate. Neither that result nor general CB
uniqueness is claimed here. This assignment ends naturally after full
GM publication/readback and the mandatory report; no next round or
auxiliary submission is launched.


<!-- END RESULT.md -->

<!-- BEGIN SOURCE_SCOPE.md -->
# Source scope, reuse bindings, and actual reading

execution_backend: PHAROS. All new claims are AUTHOR_UNVERIFIED.
No fact_submit is authorized or performed. Old acceptance is recorded
only for the exact old scope, not for this oblate forward theorem.

## Assignment and memory

Read TASK.md first, then own recent local notes. Native indexed
gm_search/fact_search preceded proof work. Relevant findings were the
terminal prolate acceptance, the source-budget candidate
GM030158f23ed65c17, and the exact-reference disk-jump candidate
GMf955d04191cbe097. The latter's full native entry was fetched and its
entire mathematical P read in two portions; its source map and result
were read. It is saved as sources/R2B26_GM.json. No private sibling
directory was read. The source-budget candidate was context only.

The fixed PROBLEM.md and the current guidance entry, historical reuse
rule, and exact do-not-cite section were read. The initial long guidance
display was truncated; no claim is made to have freshly read every
historical control update. The current TASK was snapshotted and byte
compared unchanged before publication. Its no-gate, no-computation,
single-object and natural-stop limits govern this round.

Skills applied: query-memory; immediate-consequence assessment;
search-math-results for the named oblate radial/face issue; and
direct-proving for the complete construction. Routine internal
consequences were retained in this one author object rather than
published as auxiliary fragments.

## Accepted native prolate method, at its exact scope

Native fact_id: 536348d713ad1b11.
The native statement/predecessor record was fetched and saved in
sources/native/536348d713ad1b11.json. Its actual verdict was read in
full and copied from the existing own terminal gate archive:
correct, zero critical errors, zero gaps. That verdict establishes
the prolate strong-analytic full-fiber theorem, not the present result.

The complete earlier forward proof P was read, saved unchanged as
sources/method/PROLATE_FORWARD_P.md, and its SHA-256 is

    ffe0e1d08b8be179712ae49f8cdd62c3e89a95e4badf07d5cd5b43f5d1716396

Administrative byte checks establish that this exact forward P is
included in the accepted whole AUTHOR_PROOF.md and that this entire
author proof is included in the known native graph file
fact_graph/facts/536348d713ad1b11.md. That single known graph file was
read only for inclusion checking; the fact graph was not scanned or
modified. This check is not a new personal reading of the entire
old compact-core consumer or source appendix.

The valid reusable pieces are the bandwidth-two angular comparison,
the full inverse construction, the weighted-space convention, and
the analytic multiplier/negative-dual method. P1–2 reproduce the
angular argument for the NONNEGATIVE potential Q(1-eta²). The
physical oblate weak form has the opposite longitudinal-energy
correction and the radial equation has +m²/P in the strong form.
P0, P3, P5 and P7 derive and retain these signs. The prolate
focal-segment domain is not substituted for the disk.

## Original C137 foundation

Fixed original commit: 99e34bc1c748dda09f0130ed9220dc87be4813da.
Original path prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_137/activations/20261015T031630Z/publication/
    archives/final_001/files/math/

The existing own exact copies of STATEMENT_PACKET_002,
PROOF_PACKET_002, ACTUAL_RESPONSE and FINAL_PACKET_BINDING were copied
unchanged into sources/C137. This round personally read the complete
statement, P70–155 (Lemma2), P306–341 (original total-field load), the
complete actual response and final packet binding.

Source hashes:

* S: 62bfffa4d9dc54ab77179f5b6f2c7b49dc407c028c70810ec512247367e844f4
* P: 143c26f3a0aeffdd98dc1f4ddb02b027ddbe1296792cc31d76f9a853efcb5b38
* Actual response: f37e519bf3d2f218a91d2706cc4eb7ed84c3f3fd9add266d6216d2f2ef350121

Original run: 20261015T040241Z_62bfffa4d9dc, correct with no critical
errors or gaps. Its frozen repaired-author header is not the terminal
status. The reused foundation is the complete spherical outgoing
operator, the fixed smooth-obstacle H^1-to-anti-dual inverse, uniqueness,
and the actual nonhomogeneous plane load. P3 reconstructs the whole
mechanism and P4 supplies its present confocal realization. The source
annihilator, resonance family, and pairwise budget theorem are not
premises here. No claim to a fresh read of all 647 original proof lines
is made.

## Original C142 actual field, for identity and historical credit

Read-only original project repository:
materials/rethlas-history-20261021/repository.git.
Fixed commit: f4788f132341cad3e94de5e98ab789add29b72bb.
Original prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/
    continuation_142/activations/20261015T170717Z/publication/archives/

Retrieved the exact candidate_001/files/math/PROOF.md and
accepted_main_001/files/math/ACCEPTANCE.json plus its
review_001/ACTUAL_RESPONSE.json. No working-tree history or broad
repository scan was used. Personal proof reading this round:
P1–125, P512–635, P970–1055; the complete actual response and
acceptance were read. These cover the exact oblate geometry/operator,
full continuation and actual-field identity, endpoint and old-scope
checks. Unread intervening parts are not claimed as freshly read.

* P SHA-256: f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353
* Actual response SHA-256: caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421
* Original actual run: 20261015T174455Z_bf98fee39a42, correct/0/0.

The complete used identification is C142 Lemma5.1: its normally
convergent plane-minus-outgoing series is the actual coefficient-one
field outside the reference ellipsoid and a single-valued real
analytic Helmholtz continuation off the focal disk. At alpha=0,
z_old=sqrt(1+xi²) and its angular A=-Delta+q²(1-eta²), B=-L_12²
are exactly the present operators. Our independently constructed H_0
agrees on the exterior and hence on the connected deleted-disk real
domain. C142 is used to identify the historical reference, not to
assert a perturbed continuation or a face estimate.

C048's original confocal/fixed-inverse credit through C142 is retained;
it is not an additional directly used premise here because C137's
actual full foundation has been supplied. No fresh C048 reading or
new registration is claimed.

## Stage11r2b reference mechanism and the new interface

GMf955d04191cbe097 remains AUTHOR_UNVERIFIED. Its actual flux,
whole-odd-loading and positive-annulus mechanism is credited in S/P.
It motivates P10, but no estimate in that entry is used as a brick:
P3 constructs the actual all-mode outgoing radial field; P7 pays
normal convergence through zero; P10 proves strict positive actual
flux, nonzero radial factors, the exact odd mass and Parseval;
P9 proves the explicit physical charts. This is a reconstruction of
the needed reference consequence inside the new theorem, not a new
claim of discovery of the reference mechanism.

The forward theorem is independent for ANY preassigned fixed interior
annulus. The extra internally paid reference consequence makes the
persisting positive jump unconditional for every fixed axial oblate
parameter set. GM030158f23ed65c17 is neither imported nor reproved.

## Targeted primary retrieval

The exact Matlas query for all-degree/all-order oblate outgoing
radial continuation and two disk sheets returned unrelated
1801.04037 Cor2.6, 2311.15140 Thm5.1, and 2005.04676 Lemma3.4.
None was used; the full search return is saved as SEARCH_RECORD.json.
This was a weak match, not an outage or an absence theorem.

The primary fallback read official NIST DLMF Chapter30, H. Volkmer,
online version1.2.8, release2026-09-15, accessed2026-10-21 UTC:
[30.14](https://dlmf.nist.gov/30.14) coordinates, metric, Laplacian and
separation, especially equations30.14.1 and30.14.3–7; and
[30.2](https://dlmf.nist.gov/30.2) equation30.2.1 and its parameter
definition. The public retrieval is saved as PRIMARY_READBACK.txt.
The DLMF gamma²=-q² convention is checked directly against P0/P3.
No fixed-m asymptotic, book theorem, or external paper is imported
as an all-mode estimate. The needed missing bound is proved by the
scaled regular ODE (7.1). No PDF was needed or claimed read.

## Operation and delivery boundaries

The 15 SOURCE_BINDINGS.json identity/scope checks passed. They check
old source bytes and old actual verdicts, not correctness of the
new theorem. The full manuscript was read back and matched the
assembled text. S/P/RESULT/SOURCE_SCOPE/SELF_AUDIT constitute one
complete author object and are published together as one native
proof_attempt, followed by exact full evidence readback.

No fact_submit, mathematical computation, new actor, Goal operation,
root/truth edit, other project/C158 access, private sibling-memory
read, model/account change, or outward publication occurred.
Document copying, hashing and equality checks are administrative,
not mathematical numerical evidence. The required report is written
at worker_report/stage11a before the natural round stop.


<!-- END SOURCE_SCOPE.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Author audit of the whole oblate forward construction

execution_backend: PHAROS. This is an author self-audit only.
No independent verification or acceptance is claimed.

1. Geometry: the quadratic inverse has u>0 exactly off the disk.
   The global cutoff diffeomorphism is identity on an open neighborhood
   of K, so D_g is the whole open image of E. Complete material,
   boundary and own-exterior connectedness are paid.

2. Oblate signs: direct metric derivation gives angular energy
   sum|L_j u|²-|Zu|²/P, and the angular operator is
   -Delta+Q(1-eta²). The strong radial equation is
   (P r')'+(QP-lambda+m²/P)r=0. The weak pullback retains every cross
   term and the negative longitudinal correction. Real coercivity is
   used only for xi bounded away from zero.

3. Angular tails: the bounded nonnegative potential has bandwidth two.
   Both compressed tails give a distance-only factorial-square
   envelope, controlling rows, columns, both basis directions, signed
   exponential weights and all relevant Sobolev weights uniformly in m.

4. Analytic multiplication: actual coefficient functions are bounded
   on a preselected larger quadric neighborhood. Degree triangle rules
   and full Schur sums give a same-weight operator bound; the proof does
   not silently lose radius at each Neumann iteration.

5. Duality: Y_t is not (V_t)'. The formula
   W_t D* W_t^-1=(W_-t D W_-t^-1)* uses the negative-weight estimate
   before bounding a weak term. The original load is in Y_t before
   the inverse is applied.

6. Full outgoing inverse: spherical radiation is proved for the
   complete series, including its H^1 extension and Green layer.
   Confocal invertibility follows by restriction and gluing with
   the actual full Poisson operator; no real-part sign for confocal
   DtN or interior nonresonance is assumed.

7. Actual radial modes: projection of an actual Poisson solution,
   physical outgoingness and uniqueness identify the separated mode.
   The bound mu_nm=O(n+1) follows from full physical trace estimates.
   No free radial solution or assumed zero-free complex denominator is
   inserted.

8. Original load and field: the transparent total-field load is
   aP(b)(p'_b-D_b p_b). The original phase, coefficient one, fixed k,d
   and all modes remain. Conormal gluing identifies the actual complete
   exterior solution before inward continuation is defined.

9. Crossing zero: P=1+xi² is bounded away from zero on a fixed
   rectangle through zero. The scaled state includes the full
   m²/P term with |m|<=n; its cost is only exp(L n).
   A strictly larger input weight pays the complete multiplicity
   sum. Cauchy estimates follow only after normal convergence.

10. Physical global domain: the principal branches in P8 exclude the
    focal disk and define a single-valued interior branch. The outer
    Green layer uses the actual Cauchy data on a complete fixed sphere.
    The chosen overlap is exactly one connected complex collar, so
    identity on real points pays gluing on the entire overlap.
    The resulting fixed connected domain contains all real R^3\K.
    The statement never infers a disk value from this domain.

11. Face charts: the explicit B=sqrt(A+sqrt(A²+4a²z²)) is nonzero on
    a common neighborhood of a fixed annulus. The upper and lower
    physical branches have xi of opposite signed continuations and
    eta of opposite sign. Their images stay in fixed compact product
    charts even at height zero. Thus the value and derivative
    difference bounds have no delta singularity.

12. Reference jump: the basis is selected with reflection from the
    start, retaining all eigenspaces; no low-mode parity ordering or
    selected nonzero coefficient is assumed. Strict actual outgoing
    flux forces r(0),r(s) nonzero. The complete odd original loading
    has positive L^2 norm, and Parseval applies to the already normally
    convergent trace. The reference annulus and margin are therefore
    obtained internally, with the r2b26 mechanism credited.

13. Limits and quantifiers: S and epsilon are fixed before all g and
    competitors. For a positive reference margin the extra epsilon_J
    is chosen independently of delta, and then one delta_J works
    uniformly for every g. The filling obstruction uses true value
    jumps of the physical continuation; it does not assert a
    divergent edge-energy integral.

14. Scope and source identity: old C137/C142/prolate acceptance is not
    transferred to this theorem. The source-budget candidate is unused.
    No new exact ellipsoid uniqueness or general CB theorem is claimed.
    The complete new proof still requires a permitted whole gate.
    All 15 administrative source checks passed, and full P readback
    matched the assembled manuscript.

The author found no remaining internal carrying gap in this written
construction. That assessment is not a verifier verdict. The primary
independent-reading targets are P5's dual-weight realization, P8's
entire-overlap gluing, and P9's physical sheet identification.


<!-- END SELF_AUDIT.md -->

