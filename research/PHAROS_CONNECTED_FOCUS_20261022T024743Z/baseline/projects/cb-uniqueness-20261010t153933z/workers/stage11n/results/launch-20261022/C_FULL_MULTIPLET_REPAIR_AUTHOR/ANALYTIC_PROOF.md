### 7A. Complete complex propagation, branches, and wall targets

This section supplies the entire analytic interface of S, part F. It
does not use the rejected phrase "after a width loss" as an assumption.
Write L=L_l and use exactly the data I,delta_-,delta_+,sigma_-,sigma_+,
tau,s,epsilon,a_* and the finite wall atlas of F2--F10.

**Uniform radial estimates, including the low degrees.**
For an integer a>=0 the finite spherical Hankel identity from carrying
N27 §2 can be written

    h_a^(1)(w)=-i(2a-1)!! w^(-a-1) B_a(w),
    B_a(w)=e^(iw) sum_(m=0)^a (-iw)^m b_(a,m)/m!,
    b_(a,m)=product_(q=0)^(m-1) [2(a-q)/(2a-q)].                    (7A.1)

Use (-1)!!=1 and the empty product=1; for a=0 the sum is 1.
For a>=1, 0<=b_(a,m)<=1 and

    0<=1-b_(a,m)<=sum_(q=0)^(m-1) q/(2a-q)
                                   <=m(m-1)/(2a).                 (7A.2)

On |w|<=W the difference between the polynomial in (7A.1) and e^(-iw)
is bounded by (1/(2a))sum_m m(m-1)W^m/m! plus the exponential tail
sum_(m>a) W^m/m!. The latter is at most
(1/a)sum_m m W^m/m!. Thus

    sup_(|w|<=W) |B_a(w)-1| <= C(W)/a,                             (7A.3)

with the explicit finite bound
C(W)=e^W[(W²/2)e^W+We^W] sufficient. This proves the needed uniform
complex estimate rather than a real-ray asymptotic alone.

For every real b>0, h_a^(1)(kb) is nonzero: j_a and y_a cannot vanish
together because their Wronskian is 1/(kb)^2. For all sufficiently large a
(7A.3) bounds B_a(kb) away from zero and bounds B_a(kz) on the CLOSED
radial neighborhood. The finitely many remaining ratios are bounded
there because z stays away from zero. Consequently there is a finite
C_rad(k,b,I,delta_+) such that, for ALL a>=0,

    M_a(b):=sup_(z in D_(I,delta_+))
                  |h_a^(1)(kz)/h_a^(1)(kb)|
            <= C_rad (b/a_*)^(a+1).                               (7A.4)

This definition of the constant includes the finitely many low outgoing
degrees, without a large-degree threshold hidden in a uniform formula.
It may be evaluated as the maximum of those finite suprema and the
large-degree bound from (7A.3). No computation is used here.

For r in I the open disk |z-r|<delta_+ lies in D_(I,delta_+).
Cauchy's formula with radii increasing to delta_+ gives
sup_I |partial_r^j ratio|<=j! delta_+^(-j)M_a(b).
For z in D_(I,delta_-) the same argument has radius
delta_+-delta_-. These estimates pay every stated radial derivative
and compact radial interval.

**Every complex angular mode.**
For omega in Q_sigma write t=asinh|Im omega|. The quadric equation gives

    |Re omega|=cosh t,    Re omega·Im omega=0.

The polynomial continuation of the addition identity, with its second
argument conjugate(omega), yields

    sum_m |Y_(a,m)(omega)|²
       =(2a+1) P_a(omega·conjugate(omega))/(4pi)
       =(2a+1) P_a(cosh(2t))/(4pi)
       <=(2a+1)e^(2at)/(4pi).                                    (7A.5)

Here the elementary integral
P_a(cosh v)=(2pi)^(-1)int_0^(2pi)(cosh v+sinh v cos theta)^a dtheta
proves the last inequality. To verify that integral, sum its coefficients
against q^a near q=0, integrate the resulting geometric series and use
the substitution tan(theta/2); the integral is
(1-2q cosh v+q²)^(-1/2), the Legendre generating function. Thus no
complex spherical harmonic bound is being imported without its proof.

At a real source xi the addition identity gives
sum_m |Y_(a,m)(xi)|²=(2a+1)/(4pi).
The sum of squared spherical gradients is rotation invariant; integrating
it and using -Delta_S² Y_(a,m)=a(a+1)Y_(a,m) gives
sum_m |grad_S² Y_(a,m)(xi)|²=a(a+1)(2a+1)/(4pi).
Cauchy--Schwarz and physical tangential scaling by L^(-1) now give
exactly the two majorants K_+,K'_+ in F5.

By (7A.4), each term of either majorant is bounded by a fixed polynomial
in a times exp[-(log(a_*/L)-sigma_+)a]. F2 gives a strictly positive
exponent gap. The Weierstrass criterion therefore gives uniform absolute
convergence of the COMPLETE kernel and of its source-tangential
derivative in the X_+ norm. It gives bounded maps from measures by
integration of this majorant. Holomorphy follows from locally uniform
convergence; all derivatives needed for the Helmholtz equation converge
on smaller neighborhoods by Cauchy's formula. Every summand solves the
complexified Helmholtz equation. Hence the sum gives one holomorphic
Helmholtz field. On real r>L it agrees with the outgoing exterior
Dirichlet kernel, by its full harmonic expansion and uniqueness.
All degrees a=0,1,... and all m=-a,...,a are retained.

For the coefficient norm F6, a measure of variation at most M has
degree-a coefficient-vector norm at most
L^(-2)M |ratio| sqrt((2a+1)/(4pi)).
Sum the derivative versions through q=j using the previous Cauchy
bound. The result is precisely K_j M, and source differentiation is
bounded by K'_j M. The weighted l1 sum of the C^j(I) spaces is Banach,
so F6 is a complete norm, not a highest-derivative seminorm. The positive gap log(a_*/L)-tau pays any fixed factor (1+a)^s.
This proves F6--F7, including full radial derivatives. The single-sphere
case F1 with ANY 0<tau<log(rho/L) follows by choosing a sufficiently short nondegenerate I around rho and
delta_+,sigma_+,epsilon small enough. No positive angular width is lost
from the stated single-sphere range.

**One physical domain and explicit distance branches.**
The radial neighborhood lies in Re z>0. If x=z omega, then x·x=z².
The square of a number with positive real part is never on the
nonpositive real axis. The principal square root gives z uniquely,
and omega=x/z. Thus F3's product map is a biholomorphism onto the
specified Omega, with that single inverse; it is not a collection
of independent continuations at different real points.

For a real xi set u=omega·xi. If t>0, the orthogonality of Re omega and
Im omega shows that u lies in the filled ellipse with semiaxes
cosh t and sinh t: write u=cosh t alpha+i sinh t beta,
alpha²+beta²<=1. The roots lambda,lambda^(-1) of
lambda²-2u lambda+1=0 both have modulus between e^(-t) and e^t.
Indeed, a root of modulus R>e^t would write u as
[(R+R^(-1))/2]cos theta+i[(R-R^(-1))/2]sin theta,
outside that ellipse; the root product is one. At t=0 the interval
[-1,1] gives roots of modulus one.

For |q|e^(sigma_+)<1 define

    LogD2(q,u)=-sum_(m>=1) q^m[lambda^m+lambda^(-m)]/m,
    D(q,u)=exp(LogD2(q,u)/2).                                         (7A.6)

The bracket is a polynomial in u (its recurrence is
S_(m+1)=2uS_m-S_(m-1), S_0=2,S_1=2u).
The bound 2e^(m sigma_+) proves uniform convergence on every smaller
q disk; the expression does not depend on the choice of either root.
Its exponential squares to 1-2qu+q², by the logarithm series of the
two factors. It is nonzero and equals 1 at q=0. Since F2 implies
|L/z|e^(sigma_+)<1 with a strict uniform margin, zD(L/z,u) is the
claimed nonvanishing distance branch. For real geometry its value
is the positive distance. Thus the radial factors and the fundamental
distance branch both avoid their possible complex singularities.
The Dirichlet kernel itself is the normally convergent F4 series;
no further branch or unknown singularity is assumed away.

**Bounded outgoing continuation from a whole trace.**
Let g be in A_(rho,tau_0,s_0). Multiplication of its degree-a coefficient
vector by the radial ratio and evaluation using (7A.5) proves

    ||E_rho g||_(X_+)
       <= [sup_a M_a(rho)e^(sigma_+ a)sqrt((2a+1)/(4pi))
                         e^(-tau_0 a)(1+a)^(-s_0)]
                                                    ||g||_(rho,tau_0,s_0).
                                                                    (7A.7)

By (7A.4) and F9 the bracket is finite: a polynomial times
exp(-epsilon_0 a) is bounded. The same majorant proves joint holomorphy,
so the operation is an actual continuation of the complete outgoing
series. If the source field is an outgoing exterior solution, equality
on a real outer annulus follows coefficient by coefficient; continuation
then gives this same realization throughout Omega. The radial derivative
bound stated after F9 follows from Cauchy on the nested radial domains.
This proves a bounded restriction/continuation operator with a declared
domain and codomain. It does not claim that unrestricted analytic
continuation from an arbitrary smooth trace is bounded.

**Full columns at the same tuned root.**
The relative aperture proof of §6 and corrected carrying N27 §10A gives
uniform variation bounds for nu_(h,j), convergence of every aperture
mass, and d_h<=C_l h/k, all at f_h(t_h²A).
For each j the exact representation is

    t_h^(-1)w_j^phys=sum_p int_(aperture p) P_y dnu_(h,j)(y).

Subtract H_j, first replace each P_y by P_(y_p), then subtract its
limiting mass. The first error has X_+ norm at most d_h K'_+ M_TV,
using the shortest source-sphere arc and the full source derivative.
The second has norm at most K_+ epsilon_mass(h).
For an arbitrary vector c, sum |c_j| times these bounds and use
sum |c_j|<=sqrt(n)||c||_2. This proves F12 with its explicit dimension
factor. The same reasoning with K_j,K'_j proves the F6 version.
No norm of a measure difference to Dirac is used. The full analytic
output converges although total-variation convergence of such measures
would generally be false.

For the background choose the b in S after F12 and put
q_h=v_(h,e)-V_e. It is outgoing and homogeneous for r>L and
||q_h||_(H¹(B_T))<=C_l h^(3/2), with T chosen beyond b.
Its trace g_h(b omega) has
||g_h||_(L²(S²,domega))<=C_trace(b,T) C_l h^(3/2).
The complete outgoing expansion outside S_b, continued by (7A.4),
has X_+ norm at most

    C_b ||g_h||_2,
    C_b=[sum_(a>=0) M_a(b)^2 (2a+1)e^(2sigma_+ a)/(4pi)]^(1/2).
                                                                    (7A.8)

This is Cauchy--Schwarz over ALL degree and magnetic coefficients.
The chosen b makes b e^(sigma_+)<a_*, so the series is finite.
For F6 replace C_b by

    [sum_(a>=0) e^(2tau a)(1+a)^(2s)
       (sum_(q=0)^j sup_(r in I)|partial_r^q
                  (h_a^(1)(kr)/h_a^(1)(kb))|)^2]^(1/2).               (7A.9)

It is finite for the same reason. These formulas specify C_bg completely
in terms of a fixed trace constant, the already established full
complement bound and convergent known-kernel series. They are independent
of h. The continued fields agree with the actual fields on a nonempty
real outer region and hence on their common real exterior. V_e has
the representation p_e-P_L[p_e|S_L], with physical area measure in
P_L; this proves its analytic realization. The incident term is entire
and bounded here, for example by
exp(k(r_++delta_+)sqrt(cosh(2sigma_+))). For completeness, its F6
norm is finite as well. Expand the plane as
sum_(v>=0)(ikr)^v(e·omega)^v/v!. The degree-a projection vanishes
when a>v, and has L² norm at most sqrt(4pi) for the polynomial
(e·omega)^v on the real sphere. After q radial derivatives its
coefficient is bounded by k^v r_+^(v-q)/(v-q)! for v>=q.
Summing the F6 weights first over a<=v costs at most
(v+1)^(s+1)e^(tau v). The remaining factorial series converges
for every fixed q<=j. The Poisson part is already covered by F7.

The full far-field convergence remains in every fixed C^m(S²) by the
factorial tail in carrying N27 §2/§7. In the Euclidean-to-L² operator
norm it implies

    ||Gtilde_h-G||_op
       <= (||Ftilde_h||_op+||F||_op)||Ftilde_h-F||_op ->0,
    ||btilde_h-b||_2
       <=4pi ||Ftilde_h-F||_(C^n->C^0(S²)) ->0,                    (7A.10)

where Ftilde_h=t_h^(-1)F_h. The latter evaluation bound uses the
Euclidean norm of the row (f_1(-e),...,f_n(-e)); its norm equals the
norm of the associated scalar linear functional even without conjugates.
If a Frobenius Gram estimate is desired, multiply the first bound by
sqrt(n). No dimension-free Frobenius estimate is inferred.

**Finite complex wall atlas and completeness.**
Take the fixed charts of F10. Their images are all inside the same
Omega_+ and their inverse coordinates are the same holomorphic r,omega
just proved. Thus the pullbacks of any u in X_+ are holomorphic on
D^2_(R_nu), bounded by ||u||_(X_+), and agree whenever two complex chart points
have the same physical image.
Restriction to D^2_(r_nu) proves ||R_Sigma||<=1.

A uniform Cauchy sequence in H^infinity converges uniformly to a bounded
function and locally uniformly to a holomorphic function, so H^infinity
is Banach. Its finite product is also Banach. The conditions
of equality at complex overlap points are intersections of kernels of
continuous evaluation differences, hence closed. A tuple determines
one function on the complete wall because the smaller real patches
cover it; holomorphic uniqueness on the real chart prevents any
extra arbitrary complex extension for a fixed trace. This proves
the claimed complete target is a Banach space. Cauchy's formula in
each complex chart variable, with radii approaching R_nu-r_nu,
gives exactly F11, retaining mixed derivatives and every angular mode.

To justify the quantified per-wall statement, first enclose any fixed
compact analytic Sigma outside B_L in the INTERIOR of a compact radial
interval I. Choose positive delta_+ and sigma_+ sufficiently small for
F2, with smaller positive delta_-,sigma_-. Real analytic local
parametrizations extend holomorphically near each real point. A nonzero
two-by-two derivative minor remains nonzero locally; the holomorphic
inverse of that coordinate projection gives a local embedding. Shrink
to such an embedding chart before choosing its closed polydisc.
At that point the radial coordinate is a positive real number in
int(I), and the angular coordinate has zero imaginary part.
Continuity, the positive radial branch and a further shrinking of
each complex polydisc enforce F10 on its closure. Start with smaller
real neighborhoods that still cover Sigma and use compactness to
extract finitely many; shrink extensions while retaining that cover,
then choose t_nu<r_nu<R_nu. This supplies a finite atlas satisfying
all conditions. It gives no common width over an unrestricted family
of analytic walls. A family with a supplied common atlas bound and
the same strict inclusions does inherit these same constants.

Finally apply this bounded restriction to the actual column and
background differences. The finite-vector inverse estimate in §8
then gives F13 in X_+ and the identical bound in the ENTIRE wall
space. Thus no new analytic regularity of the moving source boundary
is being assumed; analyticity comes from full exterior propagation
to a fixed separated tube. A smooth nonanalytic wall can use the
already established full Sobolev traces, with its own fixed trace
constant. A whole-wall zero or a nonlinear phase repair is a separate
hypothesis, as retained in §9.
