# G1 continuation02 — a whole-source budget for an exposed contact divisor

AUTHOR DERIVATION / UNVERIFIED. No submission or descendants. Same original
helper home and Stage08; the direct user cancellation of the old deadline
applies. This is the principal mathematical body. All conclusions remain
author advice, pending any main-owned worker and native verification.

## First formula: a global source test rather than another cap coefficient

Let H=H_2(omega)>H_1(omega), h=H-H_1(omega), and let x_0 be any exposed
point of the original second wall. For a real unit e perpendicular to
omega and d, put Q=integral_Gamma1 |q_1|. The COMPLETE first-obstacle source
gives, on the entire complex strip |Im z|<h,

    F_e(z)=p_0-integral_Gamma1 Phi_k(x_0+z e-y)q_1(y)dS_y,
    p_0=exp(ik d.x_0),  |p_0|=1.                         (S1)

The complex kernel uses the analytic square root of
(x_0+z e-y).(x_0+z e-y), positive on the real axis. For 0<a<h,

    |F_e(z)|<=M_a:=1+e^(ka)Q/(4pi sqrt(h^2-a^2))
                                         (|Im z|<a).   (S2)

Let N=m+l be the genuine leading plane order in C30. F_e has a zero of
order at least N at zero, even when G_m(e)V_l(e)=0. The strip-to-disk map
z -> tanh(pi z/(4a)) and the elementary Schwarz lemma therefore give

    |F_e(R)|<=M_a tanh(pi |R|/(4a))^N.                 (S3)

For r_R=dist(x_0+R e,Gamma_1), the same COMPLETE source and the coefficient
one plane give |F_e(R)|>=1-Q/(4pi r_R). Consequently every actual exposed
divisor obeys, writing rho_R=tanh(pi |R|/(4a)),

    Q >= 4pi(1-rho_R^N)
                /[r_R^(-1)+e^(ka)(h^2-a^2)^(-1/2)rho_R^N].    (S4)

This is a concrete source cost for the actual contact order; no local
Helmholtz recurrence yields it. All q_1 components are retained. A full
proof, sharpened whole-source version, divisor/next-jet tests, and exact
remaining transition terms are being developed below. This first saved
formula is a candidate, not an accepted fact or a uniqueness claim.

## 1. Exact scope and the contact data used below

Fix the original k>0, d in S^2, p=exp(ik d.x) with coefficient ONE, and an
original same-complex-far-field CB pair. Only for this directional
consumer suppose H_2(omega)>H_1(omega). Write H=H_2(omega), h=H-H_1(omega)>0,
P={omega.x=H}, and K={x in Gamma_2:omega.x=H}. All q_j are the complete
actual material-outward normal derivatives. Put

    Q_1=integral_Gamma1 |q_1|,   Q_2=(integral_Gamma1 |q_1|^2)^(1/2).

The subscript on Q indicates its L^1 or L^2 norm, NOT the obstacle number.
Both refer to q_1 on ALL of Gamma_1. They are finite by accepted smooth
own-wall regularity. No source projection, real-frequency inverse, free
density, additional physical incidence, or removal of resonant terms is
used. In particular no nonresonance assumption enters any formula.

The actual source representation is accepted edce6d1507222d53(1), with
its proof Section 2 read at the complete one-obstacle scope:

    U_1(x)=p(x)-integral_Gamma1 Phi_k(x-z)q_1(z)dS_z, x in G_1,
    integral_Gamma1 Phi_k(x-z)q_1(z)dS_z=p(x), x in D_1.   (S5)

The second identity is retained but not used to invent an upper bound on
Q_1 or Q_2. The source and current rank theorem 2c98210dc59fde04 is used
only in Section 8 at its exact statement part 1; its COMPLETE native
statement and 658-line proof were read. Accepted 4cd51a75ed22d09d(6)
supplies the compact relative source at the precise scope of Section 7.

Here is a reconstruction of the needed contact entrance, so previous
unverified helper work is not silently used as a fact. On a sufficiently
shallow upper slab all Gamma_2 normals have positive omega component.
This follows by compactness and the normal condition at a support point.
An upward ray cannot enter material there: all wall crossings are
transverse exits. Hence every common-fluid point in that slab lies in E,
the unbounded common exterior. The slab lies wholly in G_1. Thus U_1
vanishes on the entire upper Gamma_2 graph, including all its components,
and agrees with U_2 and its conormal on the fluid side. Hidden fluid
outside this slab remains in the full relative source.

At x_0 in K use x=x_0+y-t omega, y in omega-perp, and write the wall
t=g(y), where g>=0, g(0)=0, grad g(0)=0. The actual function u(y,t)=U_1(x)
is analytic on a full neighborhood, because that neighborhood is in G_1.
Put f(y)=u(y,0), v(y)=u_t(y,0), and a(y)=u_t(y,g(y)). Then

    u(y,t)=(t-g(y)) A(y,t),
    A(y,t)=integral_0^1 u_t(y,g(y)+s(t-g(y)))ds.          (S6)

Analyticity on the whole plane and (S5) at planar infinity imply f is
not identically zero. Thus g cannot be infinitely flat at zero. Let m
be its first homogeneous degree, with polynomial G_m. Then m>=2 is even,
and G_m is real, nonnegative, nonzero; coercivity is NOT asserted.

Let P_{l+1}(y,t) be the first homogeneous polynomial of the analytic u.
It is harmonic and zero at t=0. Its normal Cauchy polynomial A_l is
nonzero, since a harmonic polynomial with both zero plane Cauchy data
is zero by its elementary recursion in powers of t. Specifically

    P_{l+1}=sum_(j>=0) (-1)^j t^(2j+1) Delta_y^j A_l/(2j+1)!.

The finite sum also proves that a and v both start with A_l. Taking
the first homogeneous term of (S6) at t=0 gives

    N:=ord_0 f=m+l,   F_N=-G_m V_l,   V_l=A_l !=0.     (S7)

Here F_n,V_n denote the homogeneous polynomials of f,v. This includes
all critical conormal zeros l>=1, as well as l=0. No division by a,
V_l or G_m is made. Both m and l are allowed to depend on x_0.

## 2. The global complex strip is supplied by the COMPLETE inner source

Take ANY real unit tangent direction e in omega-perp. A base point b
can be any point of P, including x_0. Set c_e=d.e and, for complex z,

    F_b,e(z)=U_1(b+ze) by analytic source continuation,
    H_b,e(z)=exp(-ik c_e z) F_b,e(z),
    p_b=exp(ik d.b), |p_b|=1.                           (S8)

To justify this globally on |Im z|<h, fix a source point w in Gamma_1,
write B=e.(w-b) and beta=|projection_(e-perp)(b-w)|>=h, and put

    R_w(z)=sqrt((z-B)^2+beta^2).

For z=s+it with |t|<h, the radicand has positive real part:
(s-B)^2+beta^2-t^2>0. The root with positive real part is analytic
on the WHOLE strip and agrees with Euclidean distance for real z.
If R_w=u+iv then u^2>= (s-B)^2, uv=(s-B)t, so |v|<=|t|.
For |t|<=a<h one also has

    |R_w|>=sqrt(beta^2-a^2)>=sqrt(h^2-a^2),
    |exp(ikR_w)|<=exp(ka).                             (S9)

Uniform bounds on compact substrips justify differentiation of the
whole compact source integral. This proves a holomorphic function
without extending an arbitrary original field through its material.
Only the separated source kernel is continued into complex variables.

Define the more precise whole-source quantities

    B_a(b,e)=exp(k(1+|c_e|)a)/(4pi)
               integral_Gamma1 |q_1(w)|/sqrt(beta(w)^2-a^2)dS_w,
    M_a(b,e)=1+B_a(b,e),
    b_R(b,e)=(1/(4pi)) integral_Gamma1
                      |q_1(w)|/|b+Re-w| dS_w.          (S10)

Then, for |Im z|<a,

    |H_b,e(z)|<=M_a(b,e)
       <=1+exp(k(1+|c_e|)a)Q_1/(4pi sqrt(h^2-a^2)),
    |H_b,e(R)|>=1-b_R(b,e)
       >=1-Q_1/(4pi dist(b+Re,Gamma_1)).               (S11)

The first term ONE in M_a and in the lower bound is the exact unit
incident coefficient; it is not a freely normalized local Cauchy datum.
For e perpendicular also to d, (S8) has no dephasing, giving (S1)-(S2).
Such an e always exists in dimension three. General e is useful for
testing all directions of a noncoercive leading polynomial.

In particular H_b,e is not identically zero: b_R tends to zero along
the real axis at both ends. Therefore its real zeros are isolated and
there are only finitely many, since they lie in a compact interval.
Every exposed point on this line is one of those actual zeros.

## 3. The concrete strip test and its complete proof

Let z_j be finitely many distinct REAL zeros of H_b,e in the strip,
with actual multiplicities n_j. For any real R distinct from them,

    |H_b,e(R)| <= M_a(b,e)
       product_j |tanh(pi(R-z_j)/(4a))|^(n_j).          (S12)

This is an explicit global complex test, not a local Helmholtz identity.
Here is the analytic argument, including its boundedness assertion.
The map w=tanh(pi z/(4a)) maps the horizontal strip bijectively to the
unit disk: its inverse is (2a/pi) log((1+w)/(1-w)), whose imaginary part
lies in (-a,a). The zeros become real w_j. In disk coordinates divide
H by the finite product of factors (w-w_j)/(1-w_j w), with their actual
multiplicities. Each singularity is removable. On circles |w|=r tending
to one, the minimum modulus of the finite product tends uniformly to
one. The maximum-modulus principle applied inside those circles gives
that the quotient is bounded by M_a. The subtraction formula for tanh
then proves (S12). This also proves the multiplicity version of the
Schwarz lemma used in the first saved formula; no boundary values at
the two ends of the infinite strip were assumed.

Using (S11), whenever b_R<1,

    sum_j n_j L_a(R-z_j)
       <=log[M_a/(1-b_R)],
    L_a(s):=-log|tanh(pi s/(4a))|>0.                   (S13)

Every positive term is retained. Other zeros, whether real or complex,
can be omitted only to WEAKEN this upper bound; there is no signed
zero cancellation. The sources in M_a and b_R remain complete.

At the chosen exposed x_0 take b=x_0 and z_0=0. The order n_e of f(ze)
may exceed N if G_m(e)V_l(e)=0, but it always satisfies n_e>=N=m+l.
Thus (S12) gives (S3), and rearranging the two bounds (S11) gives,
for R!=0, r_R=dist(x_0+Re,Gamma_1), and rho=tanh(pi|R|/(4a)),

    Q_1 >=4pi(1-rho^N)/
        [r_R^(-1)+exp(k(1+|c_e|)a)(h^2-a^2)^(-1/2)rho^N]. (S14)

No positivity of 1-Q_1/(4pi r_R) is needed for this rearrangement:
the lower and upper bounds still imply it when that lower bound is
negative. For c_e=0 this is exactly the first saved formula (S4).

For an explicit finite order upper bound choose c_e=0 and define

    L_e=max_(w in Gamma_1)|e.(w-x_0)|,
    R_e=L_e+h+Q_1/(2pi),
    a=h/2,
    M_0=1+exp(kh/2)Q_1/(2pi sqrt(3)h).

Then r_(R_e)>=R_e-L_e>Q_1/(2pi), so |H(R_e)|>1/2. Consequently

    m+l <= n_e <= log(2M_0)/[-log tanh(pi R_e/(2h))]
           <= (1/2)exp(pi R_e/h)log(2M_0).             (S15)

The last inequality follows from
log((1+t)/(1-t))>=2t for 0<t<1, using t=exp(-pi R_e/h).
The bound may be large but is finite, explicit, and depends only on
the complete actual inner source, its geometry, the strict gap and k.
It makes no uniform claim over all original obstacles or all h>0.

The coefficient of z^N at an exposed point, even when zero on this
particular direction, also obeys

    |G_m(e)V_l(e)|<=M_a(x_0,e) (pi/(4a))^N.            (S16)

Indeed after removing the zero of order at least N in disk coordinates,
the quotient has value of modulus at most M_a at zero. The derivative
of the strip map at zero is pi/(4a); lower coefficients of H vanish,
so the dephasing does not change this first coefficient. Formula (S16)
is an UPPER budget for the product, not a lower bound for either factor.

## 4. Uniform intersection multiplicity and finite exposed length

The same argument controls arbitrary exposure, without replacing G_m
by a coercive polynomial. First, the zero value and the whole source
at each x in K give

    1=|integral_Gamma1 Phi_k(x-w)q_1(w)dS_w|
            <=Q_1/(4pi dist(x,Gamma_1)).               (S17)

In particular Q_1>0, h<=Q_1/(4pi), and K lies within distance Q_1/(4pi)
of Gamma_1. Choose any w_* in Gamma_1 and let x_c be its orthogonal
projection to P. With

    D=diam(Gamma_1),    R_K=D+Q_1/(4pi),

one has K contained in the closed planar disk of center x_c and radius
R_K: project x-w_* into P and compare with a nearest source point.

Take an arbitrary planar line x_c+b e_perp+s e, |b|<=R_K, where e,e_perp
is an orthonormal tangent frame. Its complete source strip still has
width h, and |e.(w-x_c)|<=D for every source point w. Define constants
independent of b,e and the exposed points on the line:

    a=h/2,
    R_*=R_K+h+Q_1/(2pi),
    M_*=1+exp(kh)Q_1/(2pi sqrt(3)h),
    B_*=log(2M_*)/[-log tanh(pi(R_*+R_K)/(2h))].        (S18)

At s=R_* the distance to every source point is at least R_*-D>
Q_1/(2pi), so |H(R_*)|>1/2. Each exposed coordinate s_j lies in
[-R_K,R_K]. Therefore
L_(h/2)(R_*-s_j)>=L_(h/2)(R_*+R_K). Applying (S13) to ANY finite
selection of exposed zeros yields

    sum_(x_j in K on this line) n_e(x_j) <= B_*,
    sum_(x_j in K on this line) (m(x_j)+l(x_j)) <= B_*.
                                                               (S19)

The finite-selection bound itself precludes infinitely many exposed
points; alternatively isolated zeros in a compact interval give the
same finiteness. Since every n_e>=2,

    #(K intersect any planar line) <= floor(B_*/2).     (S20)

This is a uniform count for ALL lines and ALL their directions in P,
not a generic-line assertion. In particular K contains no straight
segment. Moreover, along EVERY line through an exposed point the
smooth height g(se) has finite order r_e>=2, and the smooth factor
A(se,0) in (S6) has finite order t_e>=0. Otherwise their product would
be flat and the nonzero analytic line trace would be identically zero.
The product rule gives

    n_e=r_e+t_e,  r_e>=m, t_e>=l, r_e+t_e<=B_*.        (S21)

Thus directions in which G_m or V_l vanishes have a controlled later
onset; they are never discarded or replaced by a coercive assumption.
This does NOT imply g(y)>=c|y|^B uniformly along arbitrary curved paths.

There is also a finite-length consequence, beyond the earlier dimension
bound. In the support plane, f is nonzero real analytic. Choose a real
or imaginary component that is not identically zero. At any of its
zeros some finite derivative is the first nonzero one; its predecessor
derivative has a regular zero curve through that point. The countable
set of derivative indices and countable coordinate neighborhoods give
a countable cover of K by smooth curve charts. This proves countable
rectifiability without claiming K itself is a manifold.

For clarity the elementary projection estimate used on that cover is
as follows. For a countably rectifiable Borel planar set S and unit v,

    integral_S |T(x).v| dH^1(x)
       =integral_R #(S intersect {x:x.v=t})dt,         (S22)

where T is either unit tangent at almost every point. To verify it,
partition S measurably among countably many injective smooth curve
charts, then among the open intervals where the derivative of the
scalar projection is nonzero. On each such interval the ordinary
one-variable substitution formula, also for Borel subsets, gives
(S22). The zero-derivative portion contributes zero on the left and
has projection measure zero: on a compact parametrization interval
cover its zero-derivative set by an open set on which |projection'|<eps;
the sum of image lengths over its disjoint intervals is at most eps
times the interval length. Let eps decrease to zero and use a countable
compact exhaustion. Adding the partition proves (S22), with infinite
values allowed before the estimate. Tangents of two smooth charts agree
at almost every point of their intersection; transverse intersections
are isolated locally and form a countable set. This makes the choice
of chart immaterial outside an H^1-null set.

Apply (S22) to K for two orthogonal v_1,v_2. Each projection is supported
in an interval of length 2R_K, and every fiber has at most floor(B_*/2)
points by (S20). Since |T.v_1|+|T.v_2|>=1,

    H^1(K) <= 4R_K floor(B_*/2).                       (S23)

The measure is the ordinary Euclidean length in P, equal to ambient
H^1. No regularity of the exposed set beyond that established above,
no area or curvature lower bound, and no isolated maximum is required.
The estimates allow finite-length curved exposed sets and ordinary
isolated contacts. They do not force K to be empty.
