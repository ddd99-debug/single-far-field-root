# External analytic collars and finite-jet characteristic extension

Worker max, project sff2d-connected, 2026-10-22 UTC.
AUTHOR THEOREM AND PROOF, UNVERIFIED. No native submission is authorized.
This is one local linear extension result. It has no native predecessors.

## 1. Statement

Fix k>0, a=k/sqrt(2), K=k^2/4 and lambda=exp(i pi/8). A sector
always carries the indicated continuous argument. On

    S={0<|z|<R: -9pi/16<arg z<17pi/16}

define h(z)=exp(-lambda z^(-1/2)), H_0=h, and

    H_m(z)=1/(m-1)! integral_0^z (z-t)^(m-1)h(t)dt, m>=1,
    W(Z,Xi)=sum_(m>=0) (-K)^m Xi^m H_m(Z)/m!,
    q(x,y)=Re W(x+iy,x-iy),
    u_epsilon(x,y)=sin(ax)sin(ay)+epsilon q(x,y).         (1.1)

All integrals from 0 are radial improper integrals with their continuous
endpoint value. Fix a sufficiently small nonzero real epsilon. Shrink R
as necessary, with epsilon fixed. Let y=g_h(x) and x=g_v(y) be the two
complete real zero walls of (1.1) flat to the axes, including their
vertex at 0. Define

    H_h=B_R intersect {y>g_h(x)},
    H_v=B_R intersect {x>g_v(y)}, Omega=H_h union H_v.    (1.2)

The walls and their sides in (1.2) are the actual ones. The artificial
outer circle may be shrunk. Smoothness on a closed half-domain means
local C-infinity smoothness up to its entire wall, including 0.

Let v_h,v_v be real C-infinity functions on these closed half-domains,
solve (Delta+k^2)v_j=0 on the corresponding open half-domains, and
agree on the entire actual open overlap. They define one v on Omega
and common vertex jets. Assume only

    v_h(t,g_h(t))=0, v_v(g_v(t),t)=0                   (1.3)

on all negative wall portions inside the local domains. All parameter
intervals below are shortened once to stay inside the original B_R.

No zero value is assumed on either positive wall half. Let A be a real
analytic solution of (Delta+k^2)A=0 in a neighborhood of 0, zero on
both full axes, and suppose J_10 v=J_10 A, where J_10 denotes all
partial derivatives of total order at most 10 at 0.

The following conclusions hold.

(a) There are R'>0, 0<delta<pi/16 and a single real Helmholtz solution
vtilde on

    S_delta={0<|z|<R': -pi/2-delta<arg z<pi+delta}        (1.4)

which agrees with both original fields wherever their domains meet
S_delta. For every closed angular interval strictly inside (1.4),

    |partial^alpha(vtilde-A)(z)|<=C |z|^(11-|alpha|),
    |alpha|<=2.                                        (1.5)

In fact the construction gives this bound uniformly on a slightly
larger sector than the stated one, after decreasing R'. The angular
constant delta is selected from fixed rescaled analytic wall moduli
and ellipticity constants. It does not depend on v or A. The radius
and the constant in (1.5) may depend on v,A,k,epsilon.

(b) For any continuous function f on a closed radial segment define
the complete operators

    T_K f(z)=f(z)+sum_(m>=1) (-K)^m |z|^(2m)/[m!(m-1)!]
                    integral_0^1 (1-t)^(m-1) f(tz)dt,
    S_K f(z)=f(z)+sum_(m>=1) K^m |z|^(2m)/[m!(m-1)!]
                    integral_0^1 t^(m-1)(1-t)^(m-1)f(tz)dt. (1.6)

Here f(0) is its limit along the segment. On the field in (a), this
limit exists and is independent of direction. Then

    T_K S_K vtilde=vtilde, H:=S_K vtilde is harmonic.    (1.7)

The inverse identity in (1.7) is an identity of complete Volterra
operators on continuous ray functions, not an identity of formal jets.
Put H_A=S_K A. Choose the holomorphic potentials F,F_A with real
parts H,H_A and with limits F(0)=F_A(0)=0. Then on smaller closed
sectors, for j=0,1,2,

    |(F-F_A)^(j)(z)|<=C |z|^(11-j).                    (1.8)

F_A is holomorphic in a full disk; F need not be holomorphic at 0.

(c) Put S_delta^*={conjugate(z):z in S_delta}, with argument
(-pi-delta,pi/2+delta), and F^*(Xi)=overline(F(overline(Xi))). Define

    B_F(Z,Xi)=[F(Z)+F^*(Xi)]/2,
    V(Z,Xi)=B_F(Z,Xi)
       +sum_(m>=1) (-K)^m(Z Xi)^m/[m!(m-1)!]
                integral_0^1(1-t)^(m-1)B_F(tZ,tXi)dt.  (1.9)

This is a single holomorphic function on S_delta x S_delta^*. It solves
partial_Z partial_Xi V=-K V and restricts to vtilde at Xi=conjugate(Z).
Let mathcal A denote the holomorphic complexification of A in the
same coordinates. For 0<gamma<delta and 0<r<R'/4 define the product
sets

    P_gamma(r)={r/2<=|Z|,|Xi|<=2r,
      -pi/2-delta+gamma<=arg Z<=pi+delta-gamma,
      -pi-delta+gamma<=arg Xi<=pi/2+delta-gamma}.         (1.10)

After any needed final radius decrease, for every such gamma,

    |partial_Z^p partial_Xi^q(V-mathcal A)|
           <=C_gamma r^(11-p-q), p,q>=0, p+q<=2,
                                      on P_gamma(r).  (1.11)

(d) There is one holomorphic continuation g_j^+ of each positive real
wall graph to a sector containing the closed right half-disk
0<|tau|<R', |arg tau|<=pi/2. Write c=cos(pi/8), b=sin(pi/8), and

    E(tau)=|exp(-lambda tau^(-1/2))|
               +|exp(-conjugate(lambda) tau^(-1/2))|.    (1.12)

These use the branch continued from tau>0. On that closed half-disk,

    |g_j^+(tau)|<=C |epsilon| |tau|^(-1) E(tau).        (1.13)

For 0<r=|tau|<R'/4, all the following points, including complex
|s|<=2, belong to P_(delta/2)(r), after one common decrease of R':

    (Z,Xi)=(s g_v^+(tau)+i tau, s g_v^+(tau)-i tau),
    (Z,Xi)=(tau+i s g_h^+(tau), tau-i s g_h^+(tau)).     (1.14)

Thus (1.11) holds on all the required straight segments s in [0,1]
and on a complex neighborhood of them. It also holds on both negative
physical axes and their actual physical wall-to-axis segments, with
the same 0<r<R'/4:

    (Z,Xi)=(-r+i s g_h(-r),-r-i s g_h(-r)),
    (Z,Xi)=(s g_v(-r)-ir,s g_v(-r)+ir), 0<=s<=1.       (1.15)

The branches in (1.14) and (1.15) are kept distinct. No identity
between a rotated positive-parameter graph and a physical negative
graph is part of the assertion.

## 2. The known geometry, including its complex moduli

Let S^* be the conjugate sector of S and put
h^*(Xi)=overline(h(overline(Xi))) on S^*. The full holomorphic
complexification of the known real field q is

    Q(Z,Xi)=1/2 sum_(m>=0) (-K)^m/m!
                    [Xi^m H_m(Z)+Z^m H_m^*(Xi)].       (2.1)

For physical points this equals q. On S the argument of lambda
z^(-1/2) lies between -13pi/32 and 13pi/32. Consequently its real
part is positive. On any of the compact angular regions used below,
for beta>0 fixed by that region,

    |h(z)|<=exp(-beta/sqrt(|z|)),
    |H_m(z)|<=|z|^m exp(-beta/sqrt(|z|))/m!.            (2.2)

The latter follows by parametrizing the integral by t=s z and using
Re(lambda (s z)^(-1/2))=s^(-1/2)Re(lambda z^(-1/2)).
The same statements hold for h^*,H_m^*. The series (2.1), and its
derivatives on smaller open subsets, therefore converge locally
normally. H_m'=H_(m-1), including H_1'=h, proves the exact equation
partial_Z partial_Xi Q=-K Q. The original Euclidean Helmholtz
equation follows on the physical slice, since Delta=4partial_Z
partial_Xi there. No truncation of W has been made.

Choose eta>0 so small that, for any real t_0 of either sign, r=|t_0|,
the complex boxes

    |tau-t_0|<16 eta r, |n|<16 eta r,
    (Z,Xi)=(tau+i n,tau-i n),
    or (Z,Xi)=(n+i tau,n-i tau)                         (2.3)

lie in S x S^* with a fixed angular margin and with both moduli
between r/2 and 2r. For the negative horizontal box, the branch of Z
is near pi and the branch of Xi is near -pi. For the negative vertical
box they are near -pi/2 and pi/2. This convention is possible since
each of these directions is strictly inside the original sectors.

The bound (2.2) and the double-factorial majorant give, on a slightly
smaller box, with b_0>0 independent of t_0 and r,

    |Q|<=C exp(-b_0/sqrt(r)),
    |partial_n Q|<=C r^(-1)exp(-b_0/sqrt(r)).           (2.4)

Here b_0 may be reduced once between nested boxes; the derivative
bound follows from Cauchy's formula in n on a disk of radius eta r.
All fixed orders follow with Cauchy factorial bounds. This deliberately
uses a weaker exponential than the sharp negative-axis envelope.

Write Q_h(tau,n)=Q(tau+i n,tau-i n) and
Q_v(tau,n)=Q(n+i tau,n-i tau). In either orientation the complex
equation for the zero graph is

    D(tau)n+R_0(tau,n)+epsilon Q_j(tau,n)=0,
    D(tau)=a sin(a tau),
    R_0(tau,n)=sin(a tau)[sin(a n)-a n].                (2.5)

Since |tau| is comparable to r and a is fixed, reducing R gives
|D(tau)|>=c_k r throughout the parameter disks in (2.3). Also
|R_0|<=C_k r |n|^3, |partial_n R_0|<=C_k r |n|^2.
The map

    n -> -[R_0(tau,n)+epsilon Q_j(tau,n)]/D(tau)

maps |n|<=C_1 |epsilon| r^(-1)exp(-b_0/sqrt(r)) into
itself and has derivative at most 1/2 when R is small. Choose C_1
larger than twice the bound for its value at n=0, and then shrink R
for the derivative estimate. The contraction is uniform on a parameter
disk |tau-t_0|<8 eta r. Its iterates are holomorphic, so its unique
fixed point is holomorphic there. For real tau it is the real small
zero of u_epsilon: complex conjugation fixes (2.5), and uniqueness
forces reality. It is therefore the prescribed physical graph.

In particular

    sup_(|zeta|<8eta) |r^(-1)g_j(t_0+r zeta)|
        <=C |epsilon| r^(-2)exp(-b_0/sqrt(r)).           (2.6)

Its derivatives in zeta on |zeta|<4eta satisfy the corresponding
Cauchy bounds. The normal derivative in (2.5) is D(tau)(1+o(1))
uniformly on the small graph. All denominators used here have
modulus comparable to r, including on the negative half-axes.

For completeness, these graphs do give the stated complete real walls.
The leading term of u_epsilon is a^2xy, while q and each of its fixed
physical derivatives are exponentially flat. On a circle of radius r,
u_epsilon/r^2 is a small C^1 perturbation of a^2 cos(theta)sin(theta)
on the sector containing all four axial directions. Its four simple
zeros persist; outside fixed small neighborhoods of those directions
the leading term is bounded away from zero. Equation (2.5) selects
these four arcs. Differentiation of the graph equation introduces
only finitely many inverse powers of r at each fixed order. Thus
opposite arcs join with all derivatives of g_j equal to zero at 0.
The sides in (1.2), and their open overlap, remain the stated sides.
For small R both fluid halves, except the vertex, are contained in S.

## 3. Uniform analytic boundary estimates for the remainder

Put w=v-A on the actual union. The common order-10 jet and smoothness
on each full closed half-domain imply

    |D^alpha w(x,y)|<=M |(x,y)|^(11-|alpha|), |alpha|<=2,
                     on the two original closed halves. (3.1)

One way to justify Taylor's formula here without a star-shaped-domain
assumption is to take smooth local extensions of each smooth function
on its smooth closed half-domain. Their jets at 0 are the prescribed
common jets. Taylor's integral remainder in these extensions gives
(3.1) on their restrictions. These extensions are used only for this
estimate; they are never used as Helmholtz fields or radial inputs.

Fix a negative horizontal wall parameter t_0, r=|t_0|, and define

    G(xi)=r^(-1)g_h(t_0+r xi),
    Phi(xi,nu)=(t_0+r xi,r[nu+G(xi)]).

The true fluid side is nu>0. After multiplication by r^2 the exact
pulled-back Euclidean operator is

    L_r=partial_xi^2-2G' partial_xi partial_nu
        +(1+(G')^2)partial_nu^2-G'' partial_nu+(kr)^2.  (3.2)

Its principal matrix is [[1,-G'],[-G',1+(G')^2]], of determinant one.
By (2.6), on fixed nested boxes of xi-radius at most 4eta, the
coefficients have a common analytic factorial modulus and tend in
every fixed C^j norm to those of the flat principal operator. Their
ellipticity constants are bounded above and below independently of r.
The normal coefficient 1+(G')^2 is bounded away from zero in a
smaller complex box as well. The Dirichlet boundary operator is the
identity trace and has fixed covering constant. The potential is
exactly (kr)^2; choose R so kr<=1. No mixed or lower term is removed.

Let W_r=w composed with Phi. Although the original v has zero trace
on this external wall, W_r does not. Its trace is the analytic function

    b_r(xi)=-A(t_0+r xi,g_h(t_0+r xi)).                 (3.3)

A has a holomorphic extension to a small complex bidisk and is zero
on both coordinate axes there. Division of its convergent power
series gives A(x,y)=xy A_1(x,y), with A_1 holomorphic. Hence on the
complex xi-disk in (2.6), after shrinking R to the radius for A,

    |b_r|<=C_A |epsilon| exp(-b_0/sqrt(r)).             (3.4)

Cauchy estimates on fixed nested xi-disks bound every derivative by
the right side times B^(j+1)j!, with B independent of r,v,A. Define
B_r(xi,nu)=b_r(xi) and Y_r=W_r-B_r. Then precisely

    L_r Y_r=f_r=-b_r''-(kr)^2 b_r, Y_r|_(nu=0)=0.      (3.5)

Thus the analytic inhomogeneous boundary data have been paid by an
explicit analytic lift. Equation (3.2) is still the full operator on
Y_r. From (3.1), the Jacobian of Phi and (2.6), on a fixed half-box,

    ||Y_r||_(H^1)<=C M_1 r^11,
    ||D^beta f_r||_(L^2)<=M_1 r^11 B_1^(|beta|+1)|beta|!.
                                                               (3.6)

Indeed exp(-b_0/sqrt(r))<=C r^11 and the two extra derivatives of
b_r can be absorbed in a larger fixed factorial constant B_1.
M_1 is allowed to depend on v,A,k,epsilon. Neither B_1 nor the fixed
domains depends on v or A.

Here is the precise external analytic estimate being used. For an
analytic second-order elliptic system L on a domain and its analytic
boundary part Gamma, with analytic first-order boundary operators T
and order-zero operators D satisfying the covering condition, take
fixed local domains Omega_j=U_j intersect Omega, where the closure
of U_1 is contained in U_2 and U_2 intersect the physical boundary
is contained in Gamma. If u is H^2 on the larger
domain, the finite analytic estimate is, for integer p>=2,

    |u|_(H^p(Omega_1))/p! <= C_0^(p+1) [||u||_(H^1(Omega_2))
      +sum_(ell=0)^(p-2) ( |Lu|_(H^ell(Omega_2))
          +||Tu||_(H^(ell+1/2)(Gamma_2))
          +||Du||_(H^(ell+3/2)(Gamma_2)) )/ell!].       (3.7)

This is CDN, hal-00453934v2, Theorem 2.7.1(i), formula (2.68),
and arXiv:1002.1772v3, Proposition 2.1, formula (2.1). Only the
scalar Dirichlet case T absent, D=trace is used. The carrying proof
is Part I Sections 2.4-2.7: a localized H^2 estimate, tangential
nested-domain differentiation with analytic commutators, recovery of
normal derivatives by the noncharacteristic coefficient, then the
factorial estimate. Remark 2.6.8 specifies continuous dependence on
the fixed local radius, the H^2 estimate constant, the inverse normal
principal coefficient, and the analytic coefficient moduli.

All these inputs are uniform for (3.2). To check the only low-order
estimate input, first take compactly supported zero-Dirichlet tests
in the fixed half-box. Their odd extensions across nu=0 are H^2.
The Fourier estimate for the Laplacian on the full plane gives
||D^2 Y||_2<=C||Delta Y||_2. The principal difference of L_r from
Delta has norm at most C sup|G'| in this estimate and is absorbed
for small R. The remaining first- and zero-order terms are bounded
by a uniform constant times ||Y||_(H^1). Fixed cutoffs add only that
same low-order norm. This is the uniform base estimate (2.47) for
the homogeneous Dirichlet case. The analytic lift (3.5) has already
removed all inhomogeneous trace terms. In the scalar constant-trace
case used here, tangential differentiation preserves zero trace, so
the homogeneous base estimate suffices at every nested induction
step in Proposition 2.6.3. The subsequent recovery of normal
derivatives uses the inverse coefficient 1/(1+(G')^2). Thus no
uniform estimate for an unaccounted boundary datum is needed in
this specialization. The analytic moduli were checked above.

Consequently the proof of (3.7), with the same fixed nested boxes at
every r, gives from (3.5)-(3.6)

    ||Y_r||_(H^p(Q_1^+))<=M_2 r^11 B_2^(p+1)p!, p>=0. (3.8)

For p=0,1 use (3.6); for p>=2 use (3.7) and sum the geometric
majorant for the forcing. B_2 is fixed by the uniform inputs, while
M_2 may depend on the fields. Adding B_r gives (3.8) for W_r.
The Sobolev embedding H^2 -> C^0 in dimension two, applied to each
derivative on a still smaller fixed half-box, gives

    sup_(Q_0^+ union its flat base)|D^alpha W_r|
                <=M_3 r^11 B_3^(|alpha|+1)|alpha|!.    (3.9)

The factors (|alpha|+2)!/|alpha|! are absorbed into B_3^(|alpha|+1).
The constants and half-boxes here are independent of the order.

Choose rho>0 less than eta/100 and less than a sufficiently small
multiple of B_3^(-1). The Taylor series at (xi,nu)=(0,0) converges
holomorphically on |xi|,|nu|<4rho and is bounded there by C M_3 r^11.
Taylor's remainder formula and (3.9), on segments in the upper
half-box, show that this Taylor function equals W_r there. It is
therefore a genuine extension. Its equation L_r W_r=0 extends as a
holomorphic identity. On the real part of this polydisk it is real.
After the inverse chart it solves the original Euclidean Helmholtz
equation. Cauchy estimates and the uniform chart derivatives give

    |D^alpha w_ext|<=C M_3 r^(11-|alpha|), |alpha|<=2,  (3.10)

on |x-t_0|<rho r, |y-g_h(x)|<rho r. The same argument on the
external negative vertical wall uses
Phi(xi,nu)=(r[nu+G(xi)],t_0+r xi) and gives the identical operator
(3.2) and estimate. Only the negative-wall zero conditions (1.3)
have been used.

## 4. Gluing across all scales and both original halves

Choose R_0<R/4 after all preceding radius reductions. For every
-R_0<t<0 use the real graph rectangle

    U_h(t)={|x-t|<rho|t|, |y-g_h(x)|<rho|t|},
    U_v(t)={|y-t|<rho|t|, |x-g_v(y)|<rho|t|}.           (4.1)

The preceding construction gives an extension of w on each rectangle.
Two horizontal rectangles with nonempty intersection have a common
x-interval; in their common graph coordinates their intersection is
that interval times |y-g_h(x)|<rho min(|t|,|t'|). It is connected
and contains an open upper-fluid strip. Both extensions equal w on
that strip, so real analytic uniqueness makes them equal on the
entire intersection. This works for every pair of scales, without
selecting a sequence of unrelated reflected branches. The vertical
argument is the same, with the right-fluid strip.

Take rho<1/20 and decrease the radius until |g_j(t)|<=rho|t|/10.
The two families of negative rectangles are disjoint, because they
lie respectively in narrow cones about the negative horizontal and
negative vertical directions. A horizontal rectangle has x<0 and
|y|<=3rho|x|. Since g_v is flat, it contains no point of H_v outside
H_h: the inequality x>g_v(y) is impossible there, for sufficiently
small radius. Thus its intersection with the original union is
exactly its upper-fluid portion. The analogous statement holds for
a vertical rectangle. These observations prove that the extensions
and the original single w glue on

    D=Omega union (union_(-R_0<t<0) U_h(t))
                    union (union_(-R_0<t<0) U_v(t)),   (4.2)

with the harmless outer truncations understood. Compatibility on
H_h intersect H_v was part of the input, so no new choice of values
is made there. Analytic uniqueness here can be read directly from
convergent real power series: equality on a nonempty open set
continues across overlapping power-series balls in a connected set.

For a fixed small delta>0, say delta<min(pi/32,rho/100), D contains
the sector S_(2delta) after reducing its outer radius. To see this,
directions a fixed distance inside (-pi/2,pi) have either x or y
positive by a fixed multiple of |z|, and hence lie in H_v or H_h
once the flat graphs are small. A direction within 2delta of pi
has x<0 and |y|<=|x|tan(2delta); with t=x its distance to the graph
in (4.1) is less than rho|x|. The analogous choice t=y covers the
2delta neighborhood of -pi/2. These two descriptions overlap the
interior region, and cover the claimed sector.

Set vtilde=A+w_ext and restrict to S_delta with a smaller R'. In
the rectangles |z| is comparable to |t|; (3.10) gives (1.5).
In the original union (3.1) gives it. This proves (a), including
the uniform angular surplus and the unchanged physical PDE.

## 5. The complete Volterra inverse on continuous rays

This section proves the endpoint inverse needed in (1.7), without
using analyticity at the vertex. Fix one physical ray and 0<=r<=R'.
For any f in C([0,R']), both series (1.6) define bounded operators:

    ||T_K||,||S_K||<=sum_(m>=0)(|K|R'^2)^m/(m!)^2
                            <=exp(|K|R'^2).            (5.1)

For T use integral_0^1(1-t)^(m-1)dt=1/m; for S bound its additional
factor t^(m-1) by one. Define the entire real-variable kernel

    G(r,s)=K r s sum_(j>=0) (-K)^j r^j(r-s)^j/[j!(j+1)!].

Changing variables from t to s=tr in (1.6) gives

    T_K f(r)=f(r)-integral_0^r G(r,s)f(s)/s ds,
    S_K f(r)=f(r)+integral_0^r G(s,r)f(s)/s ds.          (5.2)

All quotients at s=0 are removable; their series are continuous on
the full compact triangle 0<=s<=r<=R'. Fubini therefore applies.
For 0<=t<=r the exact kernel identity is

    G(t,r)-G(r,t)=integral_t^r G(t,s)G(r,s)/s ds.        (5.3)

Here is its full coefficient check. For nonnegative integers j,l,

    integral_t^r s(r-s)^j(t-s)^l ds
      =(-1)^l(r-t)^(j+l+1)j!l![r(l+1)+t(j+1)]/(j+l+2)!.
                                                               (5.4)

Substitute s=t+(r-t)u and integrate the two beta integrals to obtain
(5.4), including t=0 and t=r by continuity. Substitution of the
convergent G series and setting n=j+l+1 gives the right side of
(5.3) as

    Krt sum_(n>=1) K^n(r-t)^n/[n!(n+1)!]
      sum_(j=0)^(n-1) [
       -binom(n,j+1)(-r)^(j+1)t^(n-j-1)
       +binom(n,j)(-r)^j t^(n-j)].                     (5.5)

The finite inner sum telescopes to t^n-(-r)^n. The left side of
(5.3), from its defining series, is precisely the same sum; its
n=0 term is zero. Thus (5.3) holds for the full kernels. The
coefficient of f(t) in T_K S_K f-f is

    [G(t,r)-G(r,t)-integral_t^r G(t,s)G(r,s)/s ds]/t,

and vanishes, with the removable endpoint interpreted as above.
This proves T_K S_K=I on C([0,R']). Also T_K=I+V for a bounded
Volterra kernel, and ||V^n||<=M^n R'^n/n! if M bounds that kernel.
The Neumann series sum_(-V)^n converges in operator norm, proving
invertibility. Hence S_K T_K=I as well. This is the boundary-ray
extension of the continuous-function inverse in MHP11, Theorem
2.5(i); the computation here supplies all endpoint hypotheses.

## 6. Harmonic reduction and its finite-order potential

Let E=x partial_x+y partial_y. For j>=1 set

    (E+j)^(-1)f=integral_0^1 t^(j-1)f(tx,ty)dt.

The identity (E+j)(E+j)^(-1)f=f follows by integrating the derivative
of t^j f(tx,ty). Its lower endpoint is zero for bounded f. Define

    B_0(E)=I,
    B_m(E)f=1/[m!(m-1)!]
              integral_0^1 t^(m-1)(1-t)^(m-1)f(tx,ty)dt.

Direct differentiation and integration by parts give

    Delta B_m(E)f=B_m(E+2)Delta f,
    (m+1)(E+m+1)B_(m+1)(E)=B_m(E+2).                 (6.1)

For the second identity when m>=1 integrate the derivative of
t^(m+1)(1-t)^m f(tx,ty); both endpoints vanish. When m=0 its
t=1 endpoint is f(x,y), giving (E+1)B_1=I. These arguments require
only the bounded endpoint values and the integrability of the
derivatives in question, not a power series at the endpoint.

For vtilde=A+w_ext, (1.5) gives bounded derivatives through order
two, with the common endpoint values of A. On any closed smaller
sector the series for S_K vtilde and its derivatives through order
two converge uniformly by factorial majorants. Use the exact
two-dimensional product identity

    Delta[|z|^(2m)f]=|z|^(2m)Delta f
                       +4m|z|^(2m-2)(E+m)f.

In Delta S_K vtilde, the term
-4K^(m+1)|z|^(2m)B_m(E+2)vtilde cancels the product term with
index m+1, by (6.1). Hence H=S_K vtilde is harmonic. This also
applies to A on its full disk. All radial segments used now belong
to the physical sector already constructed in Section 4.

Differentiation of (1.6) and (1.5) gives, for D=H-H_A,

    |D^alpha D(z)|<=C |z|^(11-|alpha|), |alpha|<=2.    (6.2)

For clarity, when |beta| derivatives hit |z|^(2m) and the other
|alpha|-|beta| derivatives hit w(tz), the latter bring a factor
t^(|alpha|-|beta|); its bound contributes
(t|z|)^(11-|alpha|+|beta|). Their product has t^11 and the radial
power |z|^(11+2m-|alpha|). The finite product-rule coefficients
are polynomial in m of degree at most two, absorbed by the factorial
series. The m=0 term is (1.5). This proves (6.2) without a hidden
endpoint derivative assumption.

The punctured sector has opening less than 2pi and is simply
connected. The holomorphic function D_x-iD_y has a primitive G_0.
Equation (6.2) shows |G_0'|<=Cr^10, |G_0''|<=Cr^9. Its radial
limits at 0 exist. They are the same for different angles: the
integral along an angular arc of radius r is O(r^11). The real
part of G_0 differs from D by a constant. Choose its constant so
G_0(0)=0 and Re G_0=D. Then

    G_0(z)=integral_0^1 [D_x(tz)-iD_y(tz)]z dt,
    |G_0(z)|<=C |z|^11.                               (6.3)

H_A has a holomorphic potential F_A on a disk with F_A(0)=0,
since A(0)=0. Set F=F_A+G_0. This proves (1.8). Finally (5.3)
applied on every ray proves T_K H=vtilde exactly. Every unknown
flat contribution in v is retained by this identity.

## 7. The single two-characteristic complexification

For any holomorphic function F on the sector with a continuous
endpoint value, define its radial primitives F_m in the same way
as H_m in (1.1). The integral form (1.9) is equivalently

    V(Z,Xi)=1/2 sum_(m>=0) (-K)^m/m!
                        [Xi^m F_m(Z)+Z^m F_m^*(Xi)].   (7.1)

The two independent variables may have different arguments and
moduli. Their radial segments stay in their respective sectors.
The continuous endpoint value and boundedness on smaller sectors
give a locally normal double-factorial majorant for (7.1). Its
holomorphy and differentiated series therefore follow. The identity
F_m'=F_(m-1), and the corresponding starred identity, show
partial_Z partial_Xi V=-K V. This also proves that the mixed terms
of the complexified Euclidean Helmholtz operator are all present.

On the physical slice Xi=conjugate(Z), B_F=Re F=H; (1.9) is
T_K H. By Section 5 its value is vtilde. The same construction for
F_A gives A on that slice and hence equals its ordinary holomorphic
complexification mathcal A. To justify the last uniqueness directly,
a holomorphic function of complex x,y zero on a real open rectangle
vanishes there by the one-variable identity theorem first in x and
then in y, and then throughout its connected complex neighborhood.

Put G=F-F_A. On closed angular subsectors, (1.8) bounds G(tZ) by
C(t|Z|)^11 and G^*(tXi) by C(t|Xi|)^11. For moduli <=2r the
zero-order difference in (1.9) is consequently bounded by

    C r^11 [1+sum_(m>=1)(4|K|r^2)^m/[m!(m-1)!]]
                                                       <=C' r^11. (7.2)

For a point in P_gamma(r), a product of disks of radii c_gamma r
is contained in the product of slightly larger angular subsectors,
with moduli between r/4 and 3r. Their radii are fixed multiples of
r since the angular margins and the lower modulus bound are fixed.
Apply (7.2) there and Cauchy's formula to obtain (1.11), including
both pure and mixed derivatives of total order at most two. The
linear change between (Z,Xi) and complex (x,y) transfers the same
bounds, up to fixed constants, to all complex coordinate derivatives.

## 8. Positive wall branches, exact envelopes and all needed segments

The chart argument of Section 2 also applies to complex tau in
an open sector |arg tau|<pi/2+sigma, with a sufficiently small fixed
sigma>0. For the horizontal equation use
(Z,Xi)=(tau+i n,tau-i n); for the vertical equation use
(Z,Xi)=(n+i tau,n-i tau). For small |n|/|tau| all these arguments
belong to the ORIGINAL S x S^*, with uniform positive decay
constants when sigma<pi/32. The same small-root contraction glues
to holomorphic g_h^+,g_v^+ throughout that parameter sector. On
positive real tau they equal the actual real graphs. Uniqueness of
the small root, rather than any rotation convention, specifies them.

We now sharpen their estimate on |arg tau|<=pi/2, and write r=|tau|.
At the horizontal axis the two primitive base functions are
exp(-lambda tau^(-1/2)) and exp(-conjugate(lambda)tau^(-1/2)).
At the vertical axis they occur in the opposite order, since

    lambda(i tau)^(-1/2)=conjugate(lambda)tau^(-1/2),
    conjugate(lambda)(-i tau)^(-1/2)=lambda tau^(-1/2).

Both identities use the specified branches. Their real exponent
coefficients are at least b=sin(pi/8)>0 on this closed half-disk.
By (2.2) and the full series (2.1), the axis values of Q are bounded
by C E(tau). Consider |n|<=M |epsilon|r^(-1)E(tau). The change in
each base exponent under the shift of Z or Xi has modulus at most

    C r^(-3/2)|n|<=C M |epsilon|r^(-5/2)E(tau)=o(1).  (8.1)

Consequently the shifted base exponential moduli are at most a
fixed multiple of their axis values. Their radial primitives obey
the same estimate (2.2) with these shifted endpoint values, since
the real parts of their exponent coefficients remain positive.
The whole Q is therefore bounded by C E(tau) on this disk.
Differentiating the full series, with H_m'=H_(m-1) for m>=1 and
h'=lambda z^(-3/2)h/2 for m=0, gives

    |partial_n Q|<=C r^(-3/2)E(tau).                  (8.2)

Terms differentiating powers of Z or Xi satisfy the same weaker
bound for r<1. This is a uniform absolute envelope bound; it does
not divide by either oscillating real part of an exponential.

On the disk just considered, (2.5) therefore has a contraction with
derivative bounded by C|n|^2+C|epsilon|r^(-5/2)E(tau)<1/2.
Taking M sufficiently large makes it invariant. Its fixed point is
the previously specified small graph, so (1.13) follows with the
EXACT envelope (1.12), not a smaller exponent substituted for b.
This sharp envelope is used only for known wall positions here.
No such exponential bound is asserted for the unknown remainder.

For the unshifted vertical characteristic pair (i tau,-i tau), the
argument intervals are [0,pi] and [-pi,0]. For the horizontal pair
(tau,tau) both are [-pi/2,pi/2]. Each lies a distance at least delta
from the corresponding boundary of S_delta or S_delta^*. By
(1.13), 2|g_j^+(tau)|/r tends uniformly to zero. Choose R' smaller
so it is less than a fixed sufficiently small multiple of delta.
The perturbations for |s|<=2 in (1.14) have moduli between r/2
and 2r and angular change less than delta/2. This proves their
membership in P_(delta/2)(r). Equation (2.6) on the real negative
parameters gives the same membership for (1.15). The estimates
and all intervening segments now follow from (1.11).

For avoidance of a possible branch error, at tau=ir the unshifted
vertical positive-branch point is (Z,Xi)=(-r,r). The negative
horizontal PHYSICAL point is (-r,-r), with argument pi for Z and
-pi for Xi. At tau=-ir the positive-branch pair is (r,-r).
Neither is a negative physical axis point. The exact values
g_v^+(ir) and g_h(-r) have not been identified. Their roles in a
later wall identity must remain different. This completes the proof
of the one stated interface.

## 9. Counterchecks, source ledger and exact remaining scope

The proof uses only a polynomial bound on the unknown part of F.
The sector modes z^4 exp(-d/sqrt(z)), with d=mc+ib and integer
m>=2, have exponentially different traces under rotation. On a
sufficiently narrow enlargement of the three-quadrant sector they
and their derivatives are flat, and the full T_K preserves their
sectorial nature. They do not satisfy the prescribed moving-wall
conditions in general. They test, and invalidate, any proposed
step transporting a real-ray exponential error by mere analyticity.
No step above does that: Section 8 transports only the explicit
known exponentials; Section 7 keeps the unknown part at order 11.

Similarly the zero-frequency two-phase construction from a
holomorphic P with u=Im P and v=Im P^2 is compatible with such
collars. This theorem does not fill the missing quadrant or force
a convergent full vertex Taylor series. The positive k potential
is present in (3.2), (5.2), (6.1) and (7.1).

External result used: the finite analytic boundary estimate (3.7),
with its precise uniformity inputs, from CDN. The paper's general
systems vocabulary is specialized above to a scalar strongly elliptic
operator with the identity Dirichlet trace; its covering and
noncharacteristic conditions were verified, not inferred from the
word "analytic." The moving scales and gluing are proved here.

External technique source, re-proved for the required endpoint:
MHP11 Definitions 2.3-2.4 and Theorem 2.5(i)-(iii). With dimension
N=2, omega=k and m=ell+1 their two kernels equal (1.6). Their
theorem on an open star-shaped domain containing the origin says
that the two operators are mutually inverse on continuous functions,
send harmonic functions to Helmholtz solutions, and send Helmholtz
solutions to harmonic functions. The source's origin is interior.
Sections 5-6 above independently pay the boundary endpoint and do
not invoke the interior-origin statement as a black box.

The exact sources read were:

* Martin Costabel, Monique Dauge, Serge Nicaise, "Corner Singularities
  and Analytic Regularity for Linear Elliptic Systems. Part I:
  Smooth domains", hal-00453934v2, 8 February 2010. Sections 2.4-2.7,
  in particular (2.47), Propositions 2.6.3-2.6.7, Remark 2.6.8 and
  Theorem 2.7.1 with the carrying proof, printed pp. 94-107.
  PDF SHA256 56b1b579f7f0ae055ba8366da69307f461e37a0e20faf5c30d336df6ebbc9a38.
* Same authors, "Analytic Regularity for Linear Elliptic Systems in
  Polygons and Polyhedra", arXiv:1002.1772v3, 28 October 2011,
  Proposition 2.1. M3AS 22 (2012), 1250015,
  DOI 10.1142/S0218202512500157. No polygon/polyhedron conclusion
  is used. PDF SHA256 a946d204aa1c825857a8f054760b8d48aca1780a4d5bc0a153a2c5ba64781467.
* Andrea Moiola, Ralf Hiptmair, Ilaria Perugia, "Vekua theory for the
  Helmholtz operator", ZAMP 62 (2011), 779-807,
  DOI 10.1007/s00033-011-0142-3. The exact file read is the Accepted
  Version at https://centaur.reading.ac.uk/28022/2/Vekua-Zamp-Final.pdf,
  PDF SHA256 4d39f229159aaa950d19b8771f509971efa9aada0d72bc6c0f192c9cd7ddfca0.
  Assumption 2.1, Definitions 2.3-2.4 and the full proof of Theorem
  2.5 were read. No arXiv identifier is invented for this source.

The Matlas analytic-estimate query returned unrelated statements;
none was imported. The exact sources assigned in TASK were read
directly. The arXiv version page confirms v3 as the latest listed
version. No applicable correction was identified in the project
do-not-cite list. The supplied U3 manuscript and advisory audits are
motivation and definitions, not native predecessors. Their needed
geometry and radial identities are proved within this unit.

The first unpaid nonlinear consumer is to add the two positive
physical wall zero conditions, continue the resulting exact wall
quotient identities in the product domains (1.14), retain the
separate negative physical traces (1.15), and prove the complete
weighted T_K/S_K error comparison with the two reference defects.
This result supplies the extension and polynomial remainder input
for that task. It does not prove that nonlinear obstruction, QCE,
or original coefficient-one single-plane far-field uniqueness.

Route worth continuing: YES, at author level, for independent review
and a later explicitly assigned whole-result gate, then the stated
nonlinear consumer. No native correctness claim is made here.
