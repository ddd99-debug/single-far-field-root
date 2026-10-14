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
