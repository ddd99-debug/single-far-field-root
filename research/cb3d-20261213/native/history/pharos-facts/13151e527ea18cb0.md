---
fact_id: 13151e527ea18cb0
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86]
glossary_introduces: {}
external_refs: []
---

## statement
# Zero-twist arcs: complete successor, actual currents, and a two-phase indicial exclusion

Author: stage11r2b. Project cb-uniqueness-20261010t153933z.
Stage 20261014T075449Z, author round02 frozen candidate. Execution backend PHAROS.
Status **AUTHOR_UNVERIFIED**. No fact_submit is authorized in this round;
none has been made. This manuscript is a single proof candidate, not a
new accepted fact. General N/X/CB/SC remain independently OPEN.

## 1. Complete physical statement and notation

Fix arbitrary k>0 and d in S^2 before choosing the obstacles, and retain
only p(z)=exp(ik d dot z), with coefficient exactly one. For j=1,2 let D_j
be nonempty bounded open subsets of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundaries
Gamma_j and connected own exteriors G_j=R^3 minus closure(D_j).
Let U_j=p+s_j be their actual sound-soft fields, locally H^1 to their
walls, satisfying (Delta+k^2)U_j=0 in the WHOLE G_j, U_j=0 on the WHOLE
Gamma_j, with outgoing s_j. Set

    s_j(R omega)=exp(ikR)F_j(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded connected component of G_1 intersect G_2.
Suppose Gamma_1 intersect Gamma_2 intersect boundary(E) contains a smooth
embedded closed orthogonal curve gamma. Take its arclength s, oriented by
T=gamma'=nu_1 cross nu_2, where nu_j points out of the corresponding
material and into its own fluid. Write e_1=nu_2, e_2=nu_1 and

    T'=x e_1+y e_2,
    e_1'=-xT+tau e_2,       e_2'=-yT-tau e_1.

The real smooth functions x,y are curvature components. In the actual tube

    Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s),

write the original wall graphs, with their Taylor factorials included, as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

Here d_1,d_2 are graph coefficients, distinct from the obstacles D_j.
All graph coefficients are real smooth functions of s. All higher wall
coefficients remain the actual ones. A prime means d/ds.

Choose a nonempty connected open arc I of gamma on which tau is
IDENTICALLY zero. No extension of this condition outside I is assumed.
Under F_1=F_2, fact e134fee5ad2d6fa8 forces

    delta=b+f=0 on I, hence f=-b.                         (1.1)

All formulas below concern this actual zero-twist arc and use (1.1).
Define the four real geometric coefficients

    K=x^2+y^2,
    C=-2ae-b-ax+ey+xy/2,
    D=2(ae)'+b'+x a'-y e',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(K/4)C-(2ae+b)k^2+(-a x''+e y'')/4
                           +(x y''+y x'')/8+5x'y'/24.     (1.2)

The letters C,D,B,V in (1.2) are scalar functions, not a curve, obstacle,
or physical field space. For every positive even integer n define

    L_n A =
      C A''+[C'+(n+2)D]A'
       +[(n+1)(n+3)B+(n+1)D'/2+V]A.                     (1.3)

No coefficient in (1.2) divides by tau, C, D, or a field amplitude.

Here are the candidate conclusions.

(a) Suppose a real or complex actual phase combination u has all transverse
Taylor sections below n identically zero on an open subarc and has
nonzero section W_n=A(s)H_n there, in the real positive gauge

    h=1-xX-yY, W=h^(1/2)u, H_r=Im(X+iY)^r,
    C_r=Re(X+iY)^r, H_0=0, C_0=1.

Then n is positive even and its FIRST COMPLETE degree n+4 compatibility
is exactly L_n A=0. Its unscaled angular residual is

    n(n+4)/[(n+1)(n+3)] L_n A.                          (1.4)

The arbitrary harmonic amplitude Z(s)H_(n+2) at the next even degree
contributes zero to this row ONLY after including its whole degree n+3
wall response. The arbitrary degree n+4 harmonic also remains free in
this row. Neither function is set to zero in the actual tower.

(b) For the original-source assertions in this part, apply (a) to the
ORIGINAL COMPLEX common jet of U_1,U_2, and take its actual amplitudes
A and Z. Put w=Im(conjugate(A)A'). The undivided current law is

    (Cw)'+(n+2)D w=0.                                  (1.5)

On a connected subarc J where C is nowhere zero,

    C(s)w(s) exp((n+2) integral_(s_*)^s D/C)=constant.    (1.6)

This allows w to be nonzero. It is a restriction on the spatial phase
of the actual leading source, not a claim of constant phase.

Let q_j=partial_(nu_j)U_j on each original wall. In the two graph
coordinates r used above, the leading longitudinal current is

    Im(conjugate(q_j)partial_s q_j)
       =n^2 w r^(2n-2)+O(r^(2n-1)),                   (1.7)

for both j. More precisely, writing P=-(A''+(k^2+K/4)A)/[4(n+1)],
the leading potentially nonzero transverse current coefficients are

    Im(conjugate(q_1)partial_r q_1)
       =[2n(n+2)Im(conjugate(A)Z)-n^2 w'/[2(n+1)]]
          r^(2n-1)+O(r^(2n)),
    Im(conjugate(q_2)partial_r q_2)
       =[-2n(n+2)Im(conjugate(A)Z)-n^2 w'/[2(n+1)]]
          r^(2n-1)+O(r^(2n)).                          (1.8)

In particular Z disappears from (1.3), but does NOT disappear from the
actual conormal phase currents. No unknown current is discarded.

(c) On any J where C is nowhere zero, the two actual real phases have
the following exhaustive leading alternatives. Either their leading
coefficient image has real dimension two at one common n, in which case
w is nowhere zero for the complex leading A; or one constant phase
rotation gives distinct finite even section origins n<m, with real
nonzero leading sections A_n H_n and A_m H_m, respectively.
The functions A_n,A_m may have zeros; nonzero means nonzero as sections.

For the latter alternative put Q=A_n A_m and
W_nm=A_n A_m'-A_m A_n'. The FULL mixed-current relation is

    (C W_nm)' + (n+m+4)D W_nm/2
      =-(m-n)/2 [(D Q)'+2(n+m+4)B Q].                  (1.9)

The forcing on the right is retained. On a wall, replace A_n,A_m by
their corresponding constant real conormal multipliers; the same
relation holds for the resulting product and determinant.

If instead C=0 identically and D is nowhere zero on J, every first
coefficient has a one-dimensional real solution space and the actual
phases have two distinct origins after constant phase elimination.
Setting E_0=V-B-D'/2, their determinant has the more explicit form

    W_nm=(m-n)/D [E_0/((n+2)(m+2))-B]Q.                (1.10)

No assumption of common orders, common nonvanishing amplitudes, or an
order that stays constant across singular points is made.

(d) Here is an explicit original-pair exclusion. Suppose a subarc J of I
has C=D=0 identically, and at some s_0 in J there is a sign epsilon in
{1,-1} such that

    epsilon B(s_0)>=0,
    epsilon[15B(s_0)+V(s_0)]>0.                        (1.11)

Then F_1 cannot equal F_2. This is an actual condition on the unchanged
geometry and the originally fixed k. No geometric modification or
realization of prescribed coefficients is used.

More generally, the following FINITE POINT conditions suffice; C and D
need not vanish identically on a neighborhood. At a point s_0 in I assume

    C(s_0)=C'(s_0)=D(s_0)=0,
    c_*=C''(s_0)/2, d_*=D'(s_0),
    b_*=B(s_0), v_*=V(s_0).                           (1.12)

For positive even n and nonnegative integer m set

    I_n(m)=c_* m(m+1)+(n+2)d_* m
            +(n+1)(n+3)b_*+(n+1)d_*/2+v_*,
    R_*={(n,m): n>=2 even, m>=0 integer, I_n(m)=0}.    (1.13)

Equality F_1=F_2 necessarily implies that R_* contains at least TWO
DISTINCT pairs. The index n is the first normal degree with a nonflat
tangential coefficient at s_0; it need not be the first nonzero section
germ. The two phases can share n and have different m. Neither lower
flat section germs nor their forced successors are deleted.

Here is a finite geometric sufficient condition for exclusion. Put
e_*=15b_*+3d_*/2+v_*. Suppose one sign epsilon satisfies

    epsilon c_*>=0, epsilon d_*>=0, epsilon b_*>=0,
    epsilon e_*>=0,                                  (1.14)

and either epsilon e_*>0, or all of

    e_*=0,
    epsilon(2c_*+4d_*)>0,
    epsilon(20b_*+d_*)>0.                             (1.15)

Then R_* has at most one pair, so F_1 cannot equal F_2.
Condition (1.11) is included by c_*=d_*=0 and epsilon e_*>0.

There is also a useful straight-arc specialization not requiring
epsilon d_*>=0. If x=y=0 on I and C(s_0)=C'(s_0)=0, then
d_*=-2c_*, v_*=0. The sufficient test

    epsilon c_*>=0, epsilon(b_*-c_*)>0                (1.16)

also excludes equality for every actual positive even origin.

At such a straight-arc point with c_*!=0, equality also necessarily
requires b_*/c_* to be a rational number at most one whose reduced
numerator and denominator are both odd (the numerator may be negative).
This arithmetic concerns a double zero of C inside the zero-twist
class, not a finite-order zero of tau.

For the general coefficients in (1.12), equality forces c_*,d_*,b_*
to be linearly dependent over Q. Indeed the two distinct indicial
equations eliminate v_* and leave a nonzero rational linear relation.
No such rational dependence is assumed for an arbitrary original pair.

Finally, (1.12)--(1.16) and the two-index necessity remain valid if the
zero-arc hypothesis is replaced by tau being FLAT at s_0: every
s-derivative of tau vanishes there. In this extension delta is flat
by accepted 352e15c5acb74e86. Only the indicial assertions and their
exclusions are extended. The exact interval equation (1.3) and its
interval current laws are NOT asserted where tau is nonzero.

(e) The row is not an identity on the zero-twist class: its coefficient
of the independently occurring fifth-wall difference is
(n+1)(n+3)(d_1-d_2)A. Special geometries can make the row identically zero.
Section 10 gives a fully evaluated next independent whole row in a
precise such subclass and states why no universal finite independent
row exists for every smooth zero-arc geometry.

(f) Here is a separate WHOLE-LOOP specialization. Assume, in addition,
that tau=0 on the entire original closed curve, not merely I. All
coefficients in (1.2) are then periodic. If one sign epsilon satisfies

    epsilon C>0 everywhere on the loop,
    epsilon B<=0 everywhere,
    epsilon H<=0 everywhere, H=15B+V-D'/2,
    at least one of B,H,D' is not identically zero,   (1.17)

then F_1 cannot equal F_2. This additional conclusion is not used to
extend an arbitrary zero arc around the whole loop. Under the three
sign conditions, the exact remaining first-row borderline is
B=H=D'=0 identically. Then V=0, D is constant and every positive
even n has a one-dimensional real periodic constant kernel for L_n.
No exclusion of that borderline by this first-row test is claimed.

All these conclusions are finite one-sided jet assertions. They assert
neither convergence of an infinite tower nor a Helmholtz extension into
material, equality in hidden fluid, extra observed incidence, removal of
resonant kernels, or general N/X/CB/SC uniqueness.

## proof
# Proof for the zero-twist successor and two-phase exclusions

All symbols and original-pair assumptions are defined in STATEMENT.md.
Status AUTHOR_UNVERIFIED; no fact_submit authorized or made.

## 2. Actual own-fluid entrance and finite origins

We use accepted e134fee5ad2d6fa8 for the common exposed jets and undivided
leading transport, and accepted 2c98210dc59fde04 for finite boundary order
of EVERY actual nonzero real phase and the complete source/current scope.
The carrying finite operator and full raw row in accepted
352e15c5acb74e86 and 5c672a0e2a039ba2 were read; Sections 3--6 below
derive the zero-arc row directly, without importing their divided
nonzero-twist reductions.

Equal complete complex far fields give U_1=U_2 only on E. In a small
chart at an exposed transverse point, the two fluid defining functions
and s form coordinates. Their common positive quadrant is connected.
Exposure makes it meet E, so it lies in E. All derivatives agree there;
their smooth own-fluid boundary limits give the common full jet.
Both actual wall traces may be substituted into that jet. A smooth
extension merely names the jet and is not asserted to solve any PDE in
material.

Let the real space of actual fields be
mathcal P=span_R{Re U_1,Im U_1}. Every nonzero real linear combination
is a nonzero constant multiple of Im(exp(-i theta)U_1). On the ray Rd
its incident part is a sine of nonzero amplitude and its scattered
part is O(R^-1). It is not identically zero in connected G_1.
Thus dim_R mathcal P=2. Fact 2c98210dc59fde04 supplies finite full
boundary order for every nonzero member at every original wall point.

For any such member, the transverse sections cannot all vanish
identically on any open arc: all their s derivatives would then vanish
at each arc point, making the entire boundary jet zero. Hence there is
a least nonzero section degree on every chosen open arc.
At a chosen s_0 one can instead take the least degree with nonzero
section GERM. There are only finitely many lower degrees; their zero
germs vanish identically on a common neighborhood of s_0. This preserves
possible pointwise order increases and amplitudes that vanish at s_0.

The lowest PDE is Delta_perp W_n=0. The two tangent-wall values kill
C_n and require n even for H_n. Constants and linear polynomials cannot
survive both axes. Thus n>=2 is even and W_n=A H_n, with A a nonzero
section or germ as appropriate. No division by A occurs below.

For orientation comparison with e134fee5ad2d6fa8, its coordinates are
(u,v)=(Y,X), its twist is -tau, and its cubic derivatives are
beta_1=6b,beta_2=-6f. If sigma=(-1)^(n/2), its leading amplitude is
-sigma A. Its undivided transport becomes

    tau A'+[tau'/2+(n+1)(b+f)]A=0.

Its zero-arc conclusion gives (1.1) without requiring A nowhere zero.

## 3. Exact zero-twist operator and the first two corrections

On I, the tube metric is h^2 ds^2+dX^2+dY^2, with
rho=xX+yY and h=1-rho>0 after shrinking the tube.
Write beta=rho'=x'X+y'Y and beta'=x''X+y''Y.
The inverse-metric formula and product differentiation give

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-2 partial_s^2+h^-3 beta partial_s,

    [Delta_perp+partial_s(h^-2 partial_s)+k^2+K/(4h^2)
                    +beta'/(2h^3)+5beta^2/(4h^4)]W=0.   (3.1)

For example partial_s h^-1/2=beta h^-3/2/2 and its second derivative
is beta' h^-3/2/2+3 beta^2 h^-5/2/4. The transverse first derivatives
cancel under the gauge. The longitudinal first derivatives combine
to 2 beta h^-3 partial_s. These facts give every term in (3.1).

Set V_0=k^2+K/4. The operator terms of normal degrees zero, one and two
outside Delta_perp are

    Q_0=partial_s^2+V_0,
    Q_1=2rho partial_s^2+2beta partial_s+(K rho+beta')/2,
    Q_2=3rho^2 partial_s^2+6rho beta partial_s
                      +3K rho^2/4+3rho beta'/2+5beta^2/4. (3.2)

Every derivative acts on the complete expression to its right.
The full equations through the requested row are

    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-Q_0 W_n,
    Delta_perp W_(n+3)=-Q_0 W_(n+1)-Q_1 W_n,
    Delta_perp W_(n+4)=-Q_0 W_(n+2)-Q_1 W_(n+1)-Q_2 W_n. (3.3)

No higher operator term can reach the last source degree n+2.

For r2=X^2+Y^2 and integers h>=0,q>=0,

    Delta_perp(r2^q H_h)=4q(h+q)r2^(q-1)H_h,
    Delta_perp(r2^q C_h)=4q(h+q)r2^(q-1)C_h.           (3.4)

The q=0 right sides are zero, H_0=0 and C_0=1.
Let M=n+1, L=n+3, N=ML and sigma=(-1)^(n/2).
The degree n+1 wall requirements uniquely give

    W_(n+1)=-nA[a C_(n+1)+e H_(n+1)].                (3.5)

Their values are -nAa and -sigma nAe on the two rays.
Define

    P=-[A''+V_0 A]/(4M),
    J_n=n[-b+M ae]A.                                 (3.6)

Then the complete degree n+2 section is

    W_(n+2)=r2 P H_n+J_n C_(n+2)+Z H_(n+2).          (3.7)

Indeed its required ray values are A[-nb+nM ae] and
sigma A[nb-nM ae], respectively. The first is J_n and the second
is -sigma J_n. The radial H_n term and the free H_(n+2) vanish there.
The leading compatibility is identically zero because tau=b+f=0,
but the particular radial term P and the arbitrary Z remain.

## 4. Entire odd response and both fifth-order wall shifts

For a scalar u define

    H_op u=u''+V_0 u,
    R_x u=x u''+x'u'+(Kx+x'')u/4,
    R_y u=y u''+y'u'+(Ky+y'')u/4.

For the column with named representative Z=0, the four angular source
coefficients of -Q_0 W_(n+1)-Q_1 W_n are

    S_+C=n H_op(aA)+R_y A,
    S_+H=n H_op(eA)-R_x A,
    S_-C=-R_y A,             S_-H=-R_x A.             (4.1)

Plus modes have frequency n+1 and minus modes frequency n-1.
They follow by XH_n=(H_(n+1)+r2 H_(n-1))/2,
YH_n=(r2 C_(n-1)-C_(n+1))/2 and the corresponding cosine identities.
The V_0 terms, curvature derivatives and A' terms are all present.

A particular polynomial is

    P_3=r2[S_+C C_(n+1)+S_+H H_(n+1)]/[4(n+2)]
          +r2^2[S_-C C_(n-1)+S_-H H_(n-1)]/(8M).      (4.2)

Write A_c=(n^2+3n-1)/3 and

    T_1=n[(-c+M e b-A_c a^3)A-aP],
    T_2=n[(-g+M a b-A_c e^3)A-eP].                   (4.3)

These are the required degree n+3 ray values, the second divided by
sigma. On wall 1 the shifts from W_n,W_(n+1),W_(n+2) are

    nAc-n(n-1)(n-2)Aa^3/6,
    -nM A e b+n^2 M Aa^3/2,
    n a P,

whose negative sum is T_1. On wall 2, after division by sigma, they are

    nAg-n(n-1)(n-2)Ae^3/6,
    -nM A a b+n^2 M Ae^3/2,
    n e P,

whose negative sum is T_2. Thus both exact substitutions are retained.
Writing v_1=(1,0),v_2=(0,1), the entire representative is

    W_(n+3)^0=P_3+[T_1-P_3(v_1)]C_(n+3)
                      +[P_3(v_2)/sigma-T_2]H_(n+3). (4.4)

Its two needed graph-normal derivatives, divided on wall 2 by sigma,
are

    Z_1=S_+H/2-S_-H/(2M)-L T_2,
    Z_2=L T_1-S_+C/2-S_-C/(2M).                      (4.5)

Here Z_1,Z_2 are derivative abbreviations, not the free function Z.
Differentiation of (4.2)--(4.4) proves (4.5). The plus-mode pair supplies
2(n+2), the minus-mode pair supplies 4, and the second-ray sine signs
at frequencies n+1,n-1,n+3 are sigma,-sigma,-sigma.

At degree n+4, let Sigma be wall 1's complete lower shift minus sigma
times wall 2's. Its four parts are

| Lower section | Contribution to Sigma |
| --- | --- |
| W_n | n(d_1-d_2)A-n(n-1)(n-2)b(a^2+e^2)A/2 |
| W_(n+1) | -nM(ec+ag)A+n^2M b(a^2+e^2)A+n^2M(n-1)ae(a^2+e^2)A/6 |
| W_(n+2)^0 | 2nbP-M(n+2)J_n(a^2+e^2)/2 |
| W_(n+3)^0 | aZ_1-eZ_2 |

Every graph-composition factorial is included: the cubic normal shift
from W_n has coefficient a^2b/2 or e^2f/2; the W_(n+1) shifts use
c,g; ab,ef; and a^3/6,e^3/6. The degree n+2 radial term has first
normal derivative nP on each ray after the second-ray normalization.
The cosine term has second normal derivatives -M(n+2)J_n and
+M(n+2)J_n. These give the table, with f=-b.

The full free response omitted only in the named representative is

    W_(n+3)-W_(n+3)^0
        =-(n+2)Z[a C_(n+3)+e H_(n+3)].               (4.6)

It is harmonic and supplies both quadratic shifts of Z H_(n+2).
Thus setting Z=0 in (4.1)--(4.5) has not removed Z from the actual state.

## 5. Projection of the complete PDE source, including n=2

Put r=n+4 and
Pi_r F=integral_0^(pi/2) sin(r theta)F(cos theta,sin theta)dtheta.
For any homogeneous degree-r polynomial Q,

    Pi_r Delta_perp Q=r[Q(v_1)-sigma Q(v_2)].          (5.1)

This follows by integrating the angular equation
Delta_perp Q=Q_thetatheta+r^2Q twice. Its endpoint sine values are
zero and cos(r pi/2)=sigma.

The needed elementary integrals are

    Pi_r H_n=Pi_r H_(n+2)=Pi_r H_(n-2)=Pi_r C_n=0,
    Pi_r C_(n+2)=r/[2(n+3)],
    Pi_r C_(n-2)=r/[6(n+1)].                          (5.2)

For n=2 the last cosine is C_0=1 and its integral is 1/3, agreeing
with (5.2); H_0 is zero, not an independent mode.
Product-to-sum uses signed frequencies before merging coincident
terms. No division by n-2 or dropping a zero-frequency cosine occurs.

For example rho^2=K/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta), giving

    Pi_r(rho^2 H_n)=-nr xy/(6N),
    Pi_r(rho beta H_n)=-nr(xy'+yx')/(12N),
    Pi_r(rho beta' H_n)=-nr(xy''+yx'')/(12N),
    Pi_r(beta^2 H_n)=-nr x'y'/(6N).

The mixed identities follow by bilinear polarization of the rho^2
identity. Also
Pi_r(rho C_(n+1))=xr/(4L),
Pi_r(rho H_(n+1))=-yr/(4L), with x,y replaced by their derivatives
for beta or beta'. These identities evaluate every term of (3.2).

Define

    G_A=xy A''+(xy)'A'
            +[Kxy/4+(xy''+yx'')/4+5x'y'/12]A.        (5.3)

The COMPLETE source projection for the representative is

    Pi_r[-Q_0 W_(n+2)^0-Q_1 W_(n+1)-Q_2 W_n]
      =-r H_op(J_n)/(2L)
        +nr[R_x(aA)-R_y(eA)]/(2L)+nr G_A/(2N).       (5.4)

The radial P H_n part retains frequency n under Q_0, so its projection
is zero, including all derivatives of P. This explains the disappearance
of apparent A'''' terms; they have not been discarded as small.
Equations (5.1) and the actual ray values -S_1,-S_2 give raw residual

    R_n[A]=r[ Sigma-H_op(J_n)/(2L)
                     +n(R_x(aA)-R_y(eA))/(2L)+nG_A/(2N)]. (5.5)

For the free Z column at order j=n+2, Q_0(ZH_j) contains only H_j;
its projection at degree j+2 is zero. The two complete wall shifts
from ZH_j and -jZ[a C_(j+1)+e H_(j+1)] cancel their quadratic-wall
products and leave j(j+2)(b+f)Z=0. This is also the undivided
K_j T_j Z, with K_j=j(j+2)/(j+1). There are no Z'',Z',Z terms in
(5.5) after the whole response is restored. A free H_(n+4) has zero
Laplacian and both ray values zero; it is absent from this row.

## 6. All-degree collection and the scalar pencil

The table in Section 4 and (4.5) simplify before expanding derivatives.
Set

    B_geom=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2).

Then

    Sigma/n =
      B_geom A+[a H_op(eA)+e H_op(aA)]/2
        +[-a R_x A+e R_y A]/(2M)
        -(b+L ae)H_op A/(2M).                        (6.1)

For explicit arithmetic, the b(a^2+e^2) coefficient is
(n^2+5n-2)/2+M(n+2)/2-LM=-3.
The ae(a^2+e^2) coefficient is
nM(n-1)/6-M^2(n+2)/2+L(n^2+3n-1)/3=-2.
The ag+ec coefficient is L-M=2. The remaining derivative terms are
exactly the last three summands in (6.1).

Insert (6.1) and J_n=n(Mae-b)A into (5.5). Dividing only by the nonzero
integer nr gives the COMPLETE unreduced expression

    R_n[A]/(nr)=
      B_geom A+[a H_op(eA)+e H_op(aA)]/2
      -(b+L ae)H_op A/(2M)
      +[-a R_x A+e R_y A]/(2M)
      -H_op((Mae-b)A)/(2L)
      +[R_x(aA)-R_y(eA)]/(2L)+G_A/(2N).              (6.2)

Collect A'',A',A after multiplying by N. The three coefficients are

    A'':  -2ae-b-ax+ey+xy/2 = C,
    A':   M[2(ae)'+b'+x a'-y e']
                      -ax'+ey'+(xy)'/2 = C'+(n+2)D,
    A:    N[B_geom-a'e']+M D'/2+V.                  (6.3)

For the first line,
ae[1-L/(2M)-M/(2L)]=-2ae/N, and
-b/(2M)+b/(2L)=-b/N. The two R terms contribute
(-ax+ey)/N, and G_A contributes xy/(2N).
For the second line the product rule gives the printed coefficient
directly. The identity
C'+D=-ax'+ey'+(xy)'/2 then gives its alternative form.
For the last line, the second derivatives of ae combine to
(ae)''/L and those of b to b''/(2L); together with
(xa'-ye')'/(2L) they give D'/(2L). The remaining product-rule term
is -a'e'. The potential terms are

    -(2ae+b)V_0
       -[a(Kx+x'')-e(Ky+y'')]/4
       +Kxy/8+(xy''+yx'')/8+5x'y'/24,

which equal V in (1.2). This verifies every k^2, curvature and derivative
term without using a logarithmic derivative of A.

Equations (6.2)--(6.3) prove (1.4) for every positive even n, including
n=2. They are a written algebraic proof, independently of the computation
audit. With t=n+2, the same operator has the useful symmetric form

    L_n A=(C A')'+t[D A'+D'A/2]
                        +[t^2 B+V-B-D'/2]A.          (6.4)

On C!=0, put J(s)=integral D/C and A=exp(-tJ/2)Y. Product
differentiation gives

    L_n A=exp(-tJ/2)
      { (C Y')'+[t^2(B-D^2/(4C))+V-B-D'/2]Y }.        (6.5)

This is a local change of dependent variable, not a periodicity or
global boundary condition. It does not eliminate either solution of a
regular second-order equation.

## 7. Actual currents, free Z, and two different physical orders

For the original source formulas in this section, A and Z are the
coefficients of the ORIGINAL COMPLEX fields' common jet. Their real
phase projections are used separately only in the phase alternatives
and indicial arguments. Take Im(conjugate(A) times (1.3)). Since
Im(conjugate(A)A'')=w' and all coefficients are real, this gives
Cw'+[C'+(n+2)D]w=0. It proves (1.5) everywhere, including zeros of C.
Integration only where C!=0 proves (1.6).

To derive (1.7)--(1.8), use the exact zero-wall identities on wall 1:

    U_X=-f_(1,r)U_Y,       U_s=-f_(1,s)U_Y,
    q_1=sqrt(1+f_(1,r)^2+f_(1,s)^2/h^2) U_Y.

Because W=0 on the wall, U_Y=h^-1/2 W_Y there. The square-root/gauge
multiplier is real, with constant term one. Consequently for real
smooth functions u_1,v_1 (whose explicit values are irrelevant to an
imaginary determinant),

    q_1=nA r^(n-1)+u_1 A r^n
                 +[(n+2)Z+nP+v_1 A]r^(n+1)+O(r^(n+2)). (7.1)

There is no hidden A' in this coefficient: wall trace differentiation
has already incorporated the entire s component of the normal.
On wall 2 the corresponding exact formula uses U_X, with real positive
multiplier and constant term one. Since
partial_X H_n(0,r)=-n sigma r^(n-1) and
partial_X H_(n+2)(0,r)=(n+2)sigma r^(n+1),

    q_2=-n sigma A r^(n-1)+u_2 A r^n
           +[sigma((n+2)Z-nP)+v_2 A]r^(n+1)+O(r^(n+2)), (7.2)

with u_2,v_2 real. Taylor remainders here retain all fixed tangential
derivatives on compact subarcs.

For q=sum a_j r^j, the coefficient of its transverse current from
indices i<j is (j-i)Im(conjugate(a_i)a_j)r^(i+j-1).
The indices n-1,n have collinear complex coefficients, so contribute
zero. At indices n-1,n+1 insert (7.1),(7.2), and use

    Im(conjugate(A)P)=-w'/[4(n+1)].

This yields (1.8). The lowest longitudinal term is the square of
the real leading multiplier times w, giving (1.7).
In particular the sum of the two transverse coefficients is
-n^2 w'/(n+1), while their difference is
4n(n+2)Im(conjugate(A)Z). The original source retains the missing Z phase.

For the physical phase alternatives, work first on a connected regular
subarc C!=0 and choose the least complex section degree n for U.
The image of the real two-dimensional space mathcal P in its degree-n
amplitude functions has rank one or two. Every image solves the same
real second-order equation. For two such real solutions, the Wronskian
satisfies (1.5). Vanishing of the Wronskian at one point implies it
vanishes everywhere by (1.6). A nonzero solution's value and derivative
cannot both vanish at a point: write the equation as a first-order real
two-component system; an integral estimate on a small interval gives
uniqueness for zero initial data, and successive intervals give uniqueness
on J. Therefore zero Wronskian makes the two solutions constant real
multiples on J. This proves rank two is exactly w nowhere zero.

If the rank is one, choose one constant phase rotation making the whole
leading A real. Its imaginary physical phase is nonzero in its own
exterior by the fixed incident-plane argument. The accepted finite-order
result forces a finite next least section degree m>n on J. It is even and
its leading A_m satisfies the same derived row at m. This permits isolated
zeros of A_n or A_m and makes no crossing claim at C=0.

For two real leading amplitudes, subtract A_m L_n A_n from
A_n L_m A_m. Writing Q=A_n A_m and W_nm=A_n A_m'-A_m A_n',
the zeroth coefficient difference is

    E_m-E_n=(m-n)[(n+m+4)B+D'/2].

The first derivative terms split into
[(n+m+4)/2]D W_nm+[(m-n)/2]D Q'.
The resulting equality is exactly (1.9).
For the conormal amplitudes on either wall, the multipliers are
c_(1,l)=l and c_(2,l)=-l(-1)^(l/2), for l=n,m.
Multiplying both Q and W_nm by their product preserves (1.9).

These are the leading actual current coefficients after the phase rotation:

    kappa_(j,r)=(m-n)c_(j,n)c_(j,m)Q r^(n+m-3)
                                       +O(r^(n+m-2)),
    kappa_(j,s)=c_(j,n)c_(j,m)W_nm r^(n+m-2)
                                       +O(r^(n+m-1)). (7.3)

They hold also at zeros of the amplitudes as finite coefficient identities.
No nonzero-current assertion is made at a zero of their printed leading
product; later coefficients remain present there.

When C=0 identically and D!=0, the coefficient of A' in (1.3) is
(n+2)D, so the equation is a regular real first-order equation. A nonzero
solution is a nonzero real constant times a nowhere-zero real generator.
Thus the rank-one elimination and finite later phase apply. Its logarithmic
derivative is

    A_n'/A_n=-[(n+2)B+D'/2+(V-B-D'/2)/(n+2)]/D.

Subtracting the n and m formulas gives (1.10). This is not a reason to
delete the later phase: the transverse determinant in (7.3) is then
nowhere zero.

## 8. Complete own-fluid consumer for the explicit local exclusion

Assume (1.11) and suppose, for contradiction, that F_1=F_2.
Take ANY nonzero member of mathcal P and at s_0 take its least nonzero
section GERM, of positive even degree n, as justified in Section 2.
Shrink within J so the finitely many lower sections vanish identically.
The derived equation for this actual leading germ, since C=D=0 on J, is

    [(n+1)(n+3)B+V]A=0.                               (8.1)

At s_0 its scalar multiplier has sign epsilon, because

    epsilon[(n+1)(n+3)B+V]
      =epsilon(15B+V)
            +[(n+1)(n+3)-15]epsilon B >0.

The last inequality uses n>=2 even. This continuous multiplier remains
nonzero on a neighborhood, which may depend on n. Equation (8.1) makes
A identically zero there, contradicting its nonzero germ.
Thus no nonzero real physical phase is possible. In particular the
two-dimensional actual phase space supplied by the unchanged unit plane
is impossible.

All continuation in this proof occurred in E or in the original connected
own exterior used to certify each phase nonzero. The finite-order theorem
concerns the original own-fluid boundary limit. The proof never propagates
through material or identifies fields in hidden common fluid; it does not
prescribe a source, remove an eigenmode, or vary an original obstacle.
This proves the claimed scoped pair exclusion as an author candidate.

### 8.1. Complete tower modulo flat coefficients

We prove the stronger point conclusion without assuming that the first
nonzero section germ has finite tangential order.
Let F_0 be the ideal of smooth scalar germs flat at s_0. Products by
smooth coefficients, sums and s derivatives preserve F_0. Taking all
s-Taylor coefficients therefore commutes with every finite PDE row,
polynomial Laplacian inverse and wall substitution used in Sections 3--6.
This is a statement about formal Taylor coefficients, not convergence.

For a nonzero actual real phase v, fact 2c98210dc59fde04 gives a
nonzero finite full boundary jet at s_0. Thus some transverse section
has a coefficient outside F_0. Let n be the least such normal degree.
All coefficients of the finitely many sections below n are flat.
In the quotient by F_0 the lowest PDE and the two tangent-wall values
make the section exactly A H_n, with n positive even and A a nonzero
formal Taylor series. Let m>=0 be its least tangential exponent,
and write A=a_m t^m+O(t^(m+1)), t=s-s_0, a_m real and nonzero.
Terms below n can be nonzero smooth germs; only their Taylor series
are zero, which is precisely why this quotient is needed.

The finite construction of the next three sections still applies in
this quotient. A fixed polynomial right inverse exists without dividing
by any geometric coefficient: on a homogeneous polynomial F use

    P_r F=sum_(q>=0)(-1)^q I_X^(2q+2) partial_Y^(2q)F,

where I_X is integration in X with zero integration constant.
The sum is finite. Differentiating twice in X and Y cancels every
term except F, proving Delta_perp P_r F=F. It preserves flat
coefficient functions. The harmonic ray corrections also use only
fixed nonzero integer coefficients, so preserve flatness.

In particular the arbitrary coefficient of H_(n+2) need not be flat.
Its COMPLETE response is kept in the quotient just as in
(3.7),(4.6); it cancels from the degree n+4 compatibility exactly as
proved in Section 5. The H_(n+4) freedom is absent from that row.
All contributions from lower flat sections remain flat after every
derivative and substitution. Therefore the full actual degree n+4 row,
modulo F_0, is

    L_n A=0 as a formal Taylor series.                (8.2)

This is a complete-tower argument: no successor is assumed zero and
no lower forcing is replaced by a homogeneous equation unless its
entire Taylor series has actually been shown zero.

### 8.2. Indicial coefficient and the two actual indices

Under (1.12), Taylor's formula gives

    C=c_* t^2+O(t^3), D=d_* t+O(t^2),
    C'+(n+2)D=[2c_*+(n+2)d_*]t+O(t^2).

The zeroth-order coefficient in L_n has value
(n+1)(n+3)b_*+(n+1)d_*/2+v_*.
Substitute A=a_m t^m+O(t^(m+1)) in the ENTIRE formal equation
(8.2). The coefficient of t^m is exactly a_m I_n(m).
Terms of higher Taylor order cannot contribute to t^m, including for
m=0 and m=1 where the appropriate derivative prefactors are zero.
Since a_m is nonzero, I_n(m)=0.

Apply this to two independent actual real phases. If their first
nonflat index pairs differ, two distinct elements of R_* are already
obtained. If both pairs are (n,m), let their nonzero real leading
coefficients be a_m and b_m. Subtract (b_m/a_m) times the first
actual field from the second. This is a nonzero actual real phase:
the two physical fields in mathcal P are independent in connected G_1.
Its complete boundary jet cannot be flat by 2c98210dc59fde04.
All previous normal sections are still flat; its coefficient at
(n,m) is now zero. Its next first nonflat pair is either (n,m') with
m'>m or a pair with greater normal degree. The argument above again
puts this different pair in R_*.

This proves #R_*>=2 with the exact actual two-phase consumer. It does
not assume identical section origins, a nowhere-zero leading value,
or that a flat lower germ is identically zero.

### 8.3. Finite sign tests and the straight-arc arithmetic

For all allowed n,m,

    I_n(m)-e_*
      =c_*m(m+1)+(n+2)d_*m
          +[(n+1)(n+3)-15]b_*+(n-2)d_*/2.           (8.3)

Under (1.14), multiplying by epsilon makes every term on the right
nonnegative. If epsilon e_*>0, there are no roots.
If e_*=0, an m>=1 contributes at least epsilon(2c_*+4d_*),
and an n>=4 contributes at least epsilon(20b_*+d_*).
Under (1.15), the only possible root is (n,m)=(2,0).
Either case contradicts #R_*>=2.

On a straight zero-twist arc, the definitions give exactly

    C=-2ae-b, D=-C', V=k^2 C.

At a point where C=C'=0 this gives d_*=-2c_* and v_*=0.
The full indicial expression factors as

    I_n(m)=c_*(m-n-1)(m-n-2)
                        +(n+1)(n+3)(b_*-c_*).       (8.4)

The two factors m-n-1 and m-n-2 are consecutive integers, whose
product is nonnegative for EVERY integer m, including 0 and 1.
Condition (1.16) therefore makes epsilon I_n(m)>0 for all n,m.
No physical field with a finite boundary jet could satisfy this.
All functions here are evaluated on the original walls; this is not
a prescribed-jet construction or a claim of a generic condition.

If c_*!=0 and any index pair is allowed, (8.4) gives

    b_*/c_*=1-(m-n-1)(m-n-2)/[(n+1)(n+3)].           (8.5)

The numerator of the subtracted fraction is an even nonnegative
integer and its denominator is odd. After subtraction and cancellation,
both numerator and denominator of b_*/c_* are odd; it is at most one.
This proves the straight-arc arithmetic assertion, with no sign
restriction on its nonzero odd numerator.

For general coefficients, subtract two distinct equations in (1.13).
The resulting coefficients of c_*,d_*,b_* are rational. They cannot
all vanish. If the two n values differ, (n+1)(n+3) differs strictly;
if n agrees and m differs, the d_* coefficient differs by the nonzero
number (n+2) times the m difference. Thus a nontrivial rational
linear relation among c_*,d_*,b_* is forced. Equivalently the full
quadruple lies in a countable union of codimension-two linear
subspaces of R^4: each indicial row has last coordinate one, and
two different rows are linearly independent by the same argument.
This is a statement in coefficient space, with no claim of genericity
or realizability for the original obstacle class.

### 8.4. Extension to a flat twist point, without declaring it an arc

Assume now only that tau is flat at s_0 on the exposed orthogonal
curve. Under equal data, accepted 352e15c5acb74e86(2) forces delta=b+f
to be flat there too. In the quotient by F_0, tau and all its
derivatives vanish and f=-b exactly. The FULL undivided tube operator
of that accepted fact is

    Delta_perp+D_s(h^-2 D_s)+k^2+K/(4h^2)
                   +(D_s beta)/(2h^3)+5beta^2/(4h^4),
    D_s=partial_s-tau(-Y partial_X+X partial_Y),
    beta=D_s(xX+yY).

Modulo F_0 it is precisely (3.1), since every term containing tau or
one of its derivatives has flat coefficients. The two wall substitutions
also reduce exactly to the f=-b substitutions. No inverse of tau,
division by t, or division by a field appears in this reduction.
The complete quotient proof of Sections 8.1--8.3 therefore applies
unchanged. This proves only the pointwise formal-indicial restriction
and its actual finite-order exclusions at the flat point.

It does not say that a flat zero is an open zero arc, and does not
extend the exact interval Wronskian law into a region where tau!=0.
Isolated flat zeros, accumulating zeros and zero arcs are distinguished
geometrically even though they have the same Taylor quotient at this point.

### 8.5. Whole-zero-loop energy consumer

Under the ADDITIONAL assumption tau=0 around the complete closed curve,
the gauge, coefficients and each actual amplitude are smooth periodic.
Every nonzero actual real phase has a finite least section degree n
on that loop by Section 2; the corresponding A is a nonzero real
periodic solution of L_n A=0.

Integrating A times (6.4) over one period gives the exact identity

    0=-integral C(A')^2
          +integral [(n+1)(n+3)B+V-D'/2]A^2.         (8.6)

Indeed the periodic boundary term from (C A')' is zero, while
integral [D A A'+D' A^2/2]=0 by the product rule.
This cancellation uses the COMPLETE skew first-derivative term in
(6.4); replacing it by D A' would give the wrong potential.
No division by tau, C or A and no periodic inverse is involved.

Multiply (8.6) by epsilon and put H=15B+V-D'/2.
Its potential is H+[(n+1)(n+3)-15]B.
Under (1.17), both terms in the integrated equality are nonpositive.
Since epsilon C is strictly positive on the compact loop, it follows
that A'=0 everywhere. Thus any surviving A is constant.
If H is not identically zero, its weak sign and continuity make
epsilon H strictly negative on an open set. The integrated potential
then excludes a nonzero constant A at every positive even n.

If H is identically zero but B is not, every n>=4 is excluded because
(n+1)(n+3)>15 and epsilon B is strictly negative on an open set.
At n=2 the real leading amplitude space has dimension at most one,
consisting of constants; the pointwise equation may reduce it further.
If either of two independent actual phases starts at n>=4, it is
already excluded. Otherwise both start at n=2 and their constant real
leading coefficients can be cancelled by a real constant combination.
The resulting actual nonzero phase has a finite later even origin by
accepted 2c98210dc59fde04, hence n>=4, a contradiction. All later
coefficients and their freedom are retained in that actual phase.

It remains to check B=H=0. Now V=D'/2. Substituting the already forced
constant A into the FULL pointwise equation (1.3), not just its integral,
gives

    (n+2)D'A/2=0.                                  (8.7)

If D' is not identically zero, (8.7) excludes every nonzero constant A.
This proves the strengthened condition (1.17) in all its cases.

Only B=H=D'=0 identically survives this first-row test. In that case
D is constant, V=0 and L_n A=(C A')'+(n+2)D A'. The same energy identity
forces every periodic real solution to be constant, and every constant
is indeed a solution. There is one real kernel direction at EACH
positive even n. The later forced equations and the full original
source remain; this first-row borderline has not been excluded.

This proves (1.17) as a scoped own-fluid pair exclusion. It uses a
genuine global geometric condition on the entire zero-twist loop,
not an inference that the selected local zero arc is global.

## 9. What the first row leaves free

The entire leading operator T_n vanishes on I, but the derived L_n is
not identically zero on the zero-twist class. Fifth-wall coefficients enter
B explicitly, while C,D,V depend on lower wall data and curvature.
No limit of delta/tau, and no nonzero-twist inverse, was used.

The first row alone does not exclude a regular C!=0 interval: a real
second-order equation permits two independent solutions and a nonzero
weighted Wronskian. This does not realize a physical scattering pair; it
identifies the exact missing implication.

Likewise, a restriction allowing only one degree n does not by itself
force a one-dimensional amplitude space. When C=D=0 and
(n+1)(n+3)B+V vanishes identically for one n, that row puts no differential
condition on its A. Arbitrary smooth A is still allowed by this row,
although the whole tower and global physical problem may restrict it.

Z also persists beyond its explicit current in (1.8). By linear
superposition of the complete finite columns, its contribution to the
degree n+6 compatibility, after propagation through degrees n+4 and n+5,
is exactly

    (n+2)(n+6)/[(n+3)(n+5)] L_(n+2) Z.                (9.1)

This follows by applying the proved first-successor computation to the
difference column whose first term is Z H_(n+2); its lower sections are
zero. The new degree n+4 harmonic has only its T_(n+4) response in that
row and therefore again contributes zero. Formula (9.1) identifies the
complete Z response, not the complete independent A-forcing at degree
n+6. We do not replace that forcing by zero or claim to have evaluated
it in arbitrary geometry.

The first unproved arrow for a general zero arc is an additional
restriction on the surviving physical amplitudes and later coefficients
that contradicts the original full source. Equations (1.5)--(1.10)
provide necessary source-phase restrictions, not that contradiction.

## 10. Identically zero first rows: a next whole row and the exact limit

Here is a concrete subcase in which (1.3) really is the zero operator.
Assume on an open subarc that x=y=0 (a straight curve with parallel
normal frame), tau=0, and both actual wall graphs have vanishing
coefficients through degree five. Retain the arbitrary sixth and
seventh coefficients as

    f_1=alpha_6 r^6+alpha_7 r^7+O(r^8),
    f_2=beta_6 r^6+beta_7 r^7+O(r^8).                  (10.1)

Thus a=b=c=d_1=e=f=g=d_2=0 and C=D=B=V=0. The entire first
successor (1.3) is identically zero for every n. We now derive the
next whole row, rather than treating that zero as an obstruction.

Let H_op=partial_s^2+k^2 in this paragraph, R2=X^2+Y^2 and retain
arbitrary actual successor functions Z and Y_4. The full lower
sections are

    W_n=A H_n,                W_(n+1)=0,
    W_(n+2)=-H_op A R2 H_n/[4(n+1)]+Z H_(n+2),
    W_(n+3)=0,
    W_(n+4)=H_op^2 A R2^2 H_n/[32(n+1)(n+2)]
                  -H_op Z R2 H_(n+2)/[4(n+3)]+Y_4 H_(n+4),
    W_(n+5)=-nA[alpha_6 C_(n+5)+beta_6 H_(n+5)].       (10.2)

The first five formulas follow by applying Delta_perp and both
zero tangent-wall values; the identity (3.4) gives the displayed
denominators. The source for W_(n+5) is zero since W_(n+3)=0.
Its two required values are -n alpha_6 A and -sigma n beta_6 A,
which uniquely give the last formula. All A'''' and Z'' contributions
are explicitly present in W_(n+4), and Y_4 has not been removed.

At degree r=n+6 the source is -H_op W_(n+4). On the unit circle it
contains only H_n,H_(n+2),H_(n+4); each is orthogonal on [0,pi/2]
to H_(n+6). Thus its complete angular projection is zero, including
every derivative of A,Z,Y_4 and every k term.

The only lower wall shifts at this degree are n alpha_7 A on wall 1
and sigma n beta_7 A on wall 2. No shift of W_(n+2) can occur before
degree (n+2)-1+6=n+7. The shift of W_(n+5) first occurs at n+10.
The sixth wall terms already determined the odd section and do not
enter this row. Since cos((n+6)pi/2)=-sigma, the COMPLETE residual is

    n(n+6)(alpha_7+beta_7)A.                           (10.3)

This is the next independent whole row in this subclass; it is a
sum, not a difference. If alpha_7+beta_7 is nonzero at some point,
the least-germ argument in Section 8 excludes the original equal-data
pair. This is a further scoped actual test, with both sixth coefficients
arbitrary. It is not a claim about arbitrary geometries with L_n=0.

There cannot be a universal finite independent row on every zero arc.
For x=y=0 and wall jets equal to the coordinate axes to ALL orders,
one can check this algebraically, without constructing a scattering pair.
For any smooth A, the formal sections

    W_(n+2j)=(-H_op)^j A
       (X^2+Y^2)^j H_n/[4^j j! (n+1)(n+2)...(n+j)],
       j>=0,                                         (10.4)
    W_(n+2j+1)=0,

satisfy every finite Helmholtz jet equation and both wall substitutions;
the empty product at j=0 is one. Applying (3.4) gives cancellation
against H_op W_(n+2j-2), and H_n vanishes on both axes. The construction
is only a formal coefficient diagnostic; convergence and global
physical realization are not asserted. Arbitrary smooth A is permitted
by these finite equations, so every projected compatibility there is
dependent. The accepted local diagnostic in 2c98210dc59fde04(6) also
retains an actual local-fluid field with nonzero spatial phase current
and flat nonanalytic walls. That fact supplies no outgoing bounded
obstacle pair, and we do not seek one.

Accordingly, (10.3) evaluates the first independent whole row when its
specified seventh-wall coefficient is nonzero. If all transverse wall
jets are flat, an exclusion of this entire formal class cannot follow
from these finite jet rows alone; the original global source restrictions
remain unused. This is a limitation of this method, not a refutation of
uniqueness for the original physical problem.

## 11. Proof audit and status

The independently derived core formula (6.2)--(6.3), the source-current
calculation (7.1)--(7.3), and the germ consumer in Section 8 are the
carrying argument. The flat-through-five calculation in Section 10 is
an explicit degeneration test and continuation of the same complete-row
mechanism. No result in this manuscript has been promoted to fact.

Two narrow default-tier computations were used only as algebraic audits:

1. computation/stage11r2b_zeroarc_alln_check.py checks the coefficient
   collection from the complete raw scalar expression with n symbolic
   and all s-jets independent. It returned exact difference zero.
2. computation/stage11r2b_zeroarc_n2_direct.py reconstructs the n=2
   columns independently using a monomial right inverse of Delta_perp
   and BOTH graph substitutions. The leading degree-four row is zero;
   the full degree-six row agrees exactly with (1.4), with every Z
   derivative absent. Its JSON output records PASS.

An initial version of audit 1 failed before doing mathematics because
SymPy interpreted a digit-containing symbol-range name as an empty tuple.
The corrected version creates jet symbols individually. The failed script
is preserved as computation/stage11r2b_zeroarc_alln_check_v1.py.
This was an operational script correction, not a mathematical discrepancy.
No bare Python, heavy tier, physical counterpair, root, radius, donor,
new source, external model actor, or verifier call was used.

The source/dependency and immutable-input ledger is the complete copied
round01 ledger INHERITED_SOURCE_READINGS.md; its exact original path is
stages/20261014T075449Z/authors/B/round01/SOURCE_READINGS.md.
No external theorem is imported beyond the accepted fact graph.
The title and all conclusions refer only to the printed zero-arc class.

## intuition
The complete undivided successor on a zero-twist arc is a real second-order pencil. Its actual source currents and two-phase finite-jet filtration give precisely scoped indicial and whole-loop exclusions while retaining every free response.
