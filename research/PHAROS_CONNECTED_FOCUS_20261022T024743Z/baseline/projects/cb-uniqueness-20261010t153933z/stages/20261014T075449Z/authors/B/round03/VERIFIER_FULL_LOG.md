started_at_utc: 2026-10-14T09:56:12.745071+00:00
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
session id: 01a139d7-4d7d-7362-85f9-adcbc5d83ac1
--------
user
Run_id: 20261014T095612Z_34400cd4fb43. Statement: # Zero-twist arcs: complete successor, actual currents, and a two-phase indicial exclusion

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
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, inspect its cited facts, and write the verdict to the requested JSON file. I’ll check the algebra by written reasoning without running the audit scripts.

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
/bin/bash -lc 'pwd; rg --files -g AGENTS.md -g SKILL.md .agents /home/ddd/src/Pharos/agents/skills/verify' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/e134fee5ad2d6fa8.md ../fact_graph/facts/2c98210dc59fde04.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: e134fee5ad2d6fa8
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof
# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

The orthonormal frame satisfies
\[
 t'=\kappa_1\nu_1+\kappa_2\nu_2,\quad
 \nu_1'=-\kappa_1t+\tau\nu_2,\quad
 \nu_2'=-\kappa_2t-\tau\nu_1.
\]
Put \(h=1-\kappa_1x-\kappa_2y\), \(r^2=x^2+y^2\), and
\(A=x\partial_y-y\partial_x\). Then
\(X_s=ht+\tau(x\nu_2-y\nu_1)\), \(X_x=\nu_1\),
\(X_y=\nu_2\), and the volume density is \(h\). Directly using
\(h^{-1}\partial_i(hg^{ij}\partial_j)\) gives
\[
 \Delta=\Delta_{x,y}-\frac{\kappa_1\partial_x+\kappa_2\partial_y}{h}
       +\frac1h(\partial_s-\tau A)\frac1h(\partial_s-\tau A).
\tag{4}
\]
For example, the inverse metric has
\(g^{ss}=h^{-2}\), \(g^{sx}=\tau y h^{-2}\),
\(g^{sy}=-\tau xh^{-2}\); its normal block is the identity plus the
corresponding rank-one block. This verifies both the sign and placement of
the two factors in (4).

For \(j\geq0\), write
\(H_j=\operatorname{Im}(x+iy)^j\) and
\(C_j=\operatorname{Re}(x+iy)^j\).
The lowest equation is \(\Delta_{x,y}P_m=0\). Its two boundary values on
the coordinate axes vanish. A homogeneous harmonic polynomial is a linear
combination of \(C_m,H_m\); the value at \(y=0\) kills \(C_m\), and the
value at \(x=0\) requires \(m\) even. Degrees zero and one cannot survive.
Thus \(m\geq2\) is even and \(P_m=aH_m\), with a smooth periodic complex
coefficient \(a\) not identically zero. This conclusion holds even at zeros
of \(a\).

At normal degree \(m-1\), (4) gives
\[
 \Delta_{x,y}P_{m+1}
 =am(\kappa_1H_{m-1}+\kappa_2C_{m-1}).
\]
Since \(\Delta(r^2H_{m-1})=4mH_{m-1}\), and likewise for \(C_{m-1}\),
the two wall substitutions determine the harmonic correction uniquely:
\[
 \begin{split}
 P_{m+1}=a\big[&\tfrac14r^2(\kappa_1H_{m-1}+\kappa_2C_{m-1})\\
 &-(m\alpha_2/2+\kappa_2/4)C_{m+1}
 +(m\alpha_1/2+\kappa_1/4)H_{m+1}\big].
 \end{split}
\tag{5}
\]
To check the values, set \(\epsilon=(-1)^{m/2}\). Substitution in the first
wall requires \(P_{m+1}(0,1)=am\epsilon\alpha_1/2\); the second requires
\(P_{m+1}(1,0)=-am\alpha_2/2\). Equation (5) has exactly those values.
Because \(m+1\) is odd, these two values fix both harmonic coefficients.

## 3. The first resonant compatibility equation

The equation at degree \(m\) is
\[
 \begin{split}
 \Delta_{x,y}P_{m+2}={}&
 (\kappa_1\partial_x+\kappa_2\partial_y)P_{m+1}
 +(\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\\
 &-(\partial_s-\tau A)^2P_m-k^2P_m.
 \end{split}
\tag{6}
\]
Terms containing \(h-1\) in the longitudinal part have degree at least
\(m+1\), hence do not enter (6). The longitudinal contribution is
\[
 -(a''-m^2\tau^2a+k^2a)H_m
       +m(2\tau a'+\tau'a)C_m.
\tag{7}
\]
The right side of (6) is a linear combination of
\(H_m,C_m,r^2H_{m-2},r^2C_{m-2}\). Its \(C_m\) coefficient is
\[
 c_m=\frac{am(m+1)}2(\alpha_1\kappa_2-\alpha_2\kappa_1)
       +m(2\tau a'+\tau'a).
\tag{8}
\]
Here are the cancellations in (8). The \(r^2\) term in (5) contributes zero
to \(C_m\), because
\(\partial_y(r^2H_{m-1})=-C_m+mr^2C_{m-2}\) and
\(\partial_x(r^2C_{m-1})=C_m+mr^2C_{m-2}\). The harmonic terms in (5)
give the first term of (8). The two cross terms in
\((\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\)
cancel in \(C_m\), using
\(xC_{m-1}=(C_m+r^2C_{m-2})/2\) and
\(yH_{m-1}=(-C_m+r^2C_{m-2})/2\).

Write \(b_x=P_{m+2}(1,0)\), \(b_y=P_{m+2}(0,1)\). The degree
\(m+2\) wall substitutions give
\[
 \begin{split}
 b_x&=-am\beta_2/6-am\alpha_2[\kappa_1+(m+1)\alpha_1]/4,\\
 b_y&=am\epsilon\beta_1/6
       +am\epsilon\alpha_1[\kappa_2+(m+1)\alpha_2]/4.
 \end{split}
\tag{9}
\]
For instance, differentiation of (5) gives
\(\partial_yP_{m+1}(1,0)=am[\kappa_1+(m+1)\alpha_1]/2\) and
\(\partial_xP_{m+1}(0,1)=-am\epsilon[\kappa_2+(m+1)\alpha_2]/2\).
The second normal derivative of \(H_m\) on the relevant axis is zero,
so no quadratic graph-substitution term has been omitted at this degree.
Consequently
\[
 b_x+\epsilon b_y
 =am\left[\frac{\beta_1-\beta_2}{6}
             +\frac{\alpha_1\kappa_2-\alpha_2\kappa_1}{4}\right].
\tag{10}
\]

Set \(n=m+2\), and restrict (6) to the unit normal circle. If \(P(\theta)\)
is that restriction of \(P_{m+2}\), its angular equation is
\(P''+n^2P=F(\theta)\). Multiplication by \(\sin(n\theta)\) and integration
over \([0,\pi/2]\) yields
\[
 \int_0^{\pi/2}\sin(n\theta)F(\theta)\,d\theta
       =n(b_x+\epsilon b_y).
\]
The integrals against \(\sin(m\theta)\), \(\sin((m-2)\theta)\), and
\(\cos((m-2)\theta)\) vanish. The latter statement also holds for \(m=2\).
The one remaining integral is
\[
 \int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)\,d\theta
       =\frac{m+2}{2(m+1)}.
\]
Thus \(b_x+\epsilon b_y=c_m/[2(m+1)]\). Comparing (8) and (10) cancels
the curvature term and gives (3). This is a necessary condition for each
actual smooth jet, not a sufficient criterion for realizing prescribed jets.

## 4. Closed-loop, torsion-zero, and phase consequences

When \(\tau\ne0\), equation (3) is an ordinary scalar equation with smooth
real coefficients. Its complete solution is
\[
 a(s)=a(0)\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}
       \exp\left(\frac{m+1}{6}\int_0^s
                     \frac{\beta_1-\beta_2}{\tau}\,dt\right).
\tag{11}
\]
The choice of initial point can be made where \(a\ne0\). This formula
then proves nonvanishing everywhere, hence constant transverse order, without
assuming it in advance. Periodicity gives (2), since the exponent in (11) is
real. The positive real multiplier gives constant complex phase.

Choose a constant phase \(\vartheta\) so that
\(e^{-i\vartheta}a(s)>0\) for every \(s\). The common jets of
\(\operatorname{Im}(e^{-i\vartheta}U_j)\) vanish through degree \(m\).
This real solution cannot vanish on an open subset of its connected own
exterior: unique continuation would make it zero everywhere, whereas at
\(x=rd\) it equals \(\sin(kr-\vartheta)+O(1/r)\). The same statement holds
for every nontrivial real combination of the two components. Section 5
therefore gives a finite normal order \(n>m\). Repeating Sections 2--3 for
this real solution makes \(n\) even and its leading amplitude a real nonzero
solution of (3), with \(n\) in place of \(m\). Equation (11) again makes
that order constant on the loop. No extra physical illumination was used;
these are components of the one given field.

The original complete normal sources also record the condition. In the wall
coordinates (1), their first nonzero coefficients are
\[
 q_1(s,y)=-m(-1)^{m/2}a(s)y^{m-1}+O(y^m),\qquad
 q_2(s,x)=ma(s)x^{m-1}+O(x^m).
\tag{12}
\]
The unit normal differs from the relevant frame normal by \(O(|x|+|y|)\),
which only changes higher terms. Thus (3) is a restriction on the actual
source coefficients, including their complex phase.

The derivation of (3) itself did not divide by \(\tau\). It also applies on
any open interval of the curve: choose the least normal Taylor degree which
is not identically zero on that interval, and repeat Sections 2--3 verbatim.
This justifies the next two cases without assuming a constant order near a
zero of \(\tau\).

Suppose \(\tau(s_0)=0\) and \(\tau'(s_0)\ne0\). Choose a sufficiently small
interval around \(s_0\) with no other twist zero, and choose its least
nonzero normal degree \(m\). Write \(t=s-s_0\) and
\(\delta=\beta_1-\beta_2\). On the two punctured halves, equation (3) is
\[
 a'=\left[\frac{\lambda}{t}+c(t)\right]a,
 \qquad
 \lambda=\frac{(m+1)\delta(s_0)}{6\tau'(s_0)}-\frac12,
\tag{14}
\]
where \(c\) is smooth across zero. To see this smoothness, write
\(\tau=tb(t)\) with smooth nonzero \(b\); subtract the residue \(\lambda\)
from the smooth numerator before dividing by \(t\).
The solutions on the punctured halves are
\(a(t)=C_\pm |t|^\lambda e^{\int_0^t c(r)dr}\).
At least one \(C_\pm\) is nonzero. Smoothness at zero then requires
\(\lambda=\ell\) to be a nonnegative integer: negative exponents are
unbounded and nonintegral nonnegative exponents fail smoothness at a finite
derivative. The \(\ell\)-th derivative also forces the constants on both
sides to match with the sign of \(t^\ell\); in particular no nonzero smooth
solution can be flat on one half and nonzero on the other. Solving (14) for
\(\delta(s_0)/(3\tau'(s_0))\) gives (13).

If \(\tau\equiv0\) on an open arc and \(\delta\ne0\) at one point, shrink
to an interval on which \(\delta\ne0\). Its least nonzero coefficient
would satisfy \((m+1)\delta a=0\), which is impossible. Thus \(\delta=0\)
on that arc. Existence of a least nonzero normal degree on every interval
again follows from Section 5.

## 5. Finite boundary order needed by the application

This section reproduces the substance of R007/R033's finite-order argument,
as an internal proof obligation rather than a citation to an unverified fact.
It proves: a nonzero real Helmholtz solution, smooth to and zero on a smooth
one-sided boundary, has some nonzero finite jet at every boundary point.

First let \(v\) be harmonic in \(\Omega=\{z_n>f(z')\}\), smooth to and zero
on the graph, near the origin, with \(f(0)=Df(0)=0\),
\(\|D^2f\|\le M\). Suppose \(v\) is nonzero in every interior open set.
For a fixed interior center \(y\), radius \(s\), \(Z=z-y\), and
\(w=s^2-|Z|^2\), integrate over \(\Omega\cap B_s(y)\) and set
\[
 H_y=\int v^2w,\quad I_y=\int|\nabla v|^2w^2,\quad
 J_y=\int(Z\cdot\nabla v)^2w.
\]
Integration of \(\operatorname{div}(v\nabla v\,w^2)\) gives
\(I_y=4\int v(Z\cdot\nabla v)w\). Integration of
\(\operatorname{div}(Zv^2w)\), followed by differentiating \(H_y\), gives
\[
 H_y'=(n+2)H_y/s+I_y/(2s).
\]
The Rellich identity
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\), integrated with \(w^2\), gives
\[
 sI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_s(y)}
             (Z\cdot\nu)|\nabla v|^2w^2.
\]
Here \(\nu\) is the outward fluid normal. Its sign is essential: the
unweighted Rellich vector has normal value
\(-(Z\cdot\nu)|\nabla v|^2\) at the zero boundary. Cauchy--Schwarz gives
\(I_y^2\le16H_yJ_y\), so \(N_y=I_y/H_y\) obeys \(N_y'\ge0\) wherever
\(Z\cdot\nu\ge0\). Thus \(\log H_y\) is convex as a function of
\(\log s\) in that range. The weighted integrals justify the calculations
first for regular radii and then in integrated form by absolute continuity.

Choose \(A>M+1\), \(a=Ar^2\), \(y=ae_n\). For small \(r\), every graph
point \(z\in B_r(0)\) satisfies
\[
 (z-y)\cdot\nu
 =\frac{z'\cdot Df(z')-f(z')+a}{\sqrt{1+|Df(z')|^2}}\ge0,
\]
because \(|z'\cdot Df-f|\le M|z'|^2/2\). Hence the convexity applies for
\(s\le r-a\). Let
\(G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2)\).
The pointwise weight comparison
\((s^2-|z-y|^2)_+\le((s+a)^2-|z|^2)_+\), and its reverse-center version,
give, with \(s_1=r/4-a\), \(s_2=r/2+a\), \(s_3=r-a\),
\[
 H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Log convexity yields
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\qquad
 L(e)=\frac{\log[(1/2+e)/(1/4-e)]}{\log[(1-e)/(1/2+e)]}
       \le1+Ce
\]
for sufficiently small \(e\ge0\). On dyadic radii \(r_j=2^{-j}r_0\),
the successive log ratios are bounded by their initial value times
\(\prod_j(1+CAr_j)<\infty\). Consequently \(G(r)\ge cr^\lambda\) for
some finite \(\lambda\) and all small \(r\). An infinite jet zero would
give \(G(r)\le C_Nr^{2N+n+2}\) for every \(N\), a contradiction.

For a real Helmholtz solution \(u(x)\), the local function
\(v(x,t)=e^{kt}u(x)\) is harmonic in four dimensions on the product of the
same graph domain with a \(t\)-interval. The graph is independent of \(t\)
and has the same Hessian bound. The argument just given applies and proves
finite order for \(u\). Interior nonvanishing follows from analytic unique
continuation. For each real projection of an actual \(U_j\), it follows
also from the nonzero oscillatory plane at infinity, as in Section 4.

Finally, if every normal Taylor section \(P_r(s,\cdot)\) were identically
zero, all its tangential derivatives would be zero too. The tube coordinate
map would then make the full jet zero at each point of \(C\), contrary to
this lemma. This pays for the initial choice of \(m\).

## 6. Transfer interpretation and limitations

An arbitrary zero Dirichlet trace is not admissible Cauchy data. A precise
local data space is the space of actual smooth one-sided Helmholtz germs
with zero wall trace, or its injective image under the full Cauchy trace on
an open wall patch. Injectivity follows by zero-Cauchy extension, elliptic
regularity, and unique continuation. Continuation from one patch to another
is only a partial map on germs which really extend through a specified
connected true-fluid domain. Existence is not provided for arbitrary data.

For a cover of the exposed loop, patch restrictions of a pre-existing
physical field satisfy every overlap and closed-loop consistency condition
by construction. That assertion alone adds no new restriction. There is no
claimed continuation through material, no bounded operator on all Sobolev
Cauchy data, and no finite-dimensional monodromy of all germs.

Equation (3) has a different status: it is derived from the next resonant
degree of the full admissible jets and supplies the independently testable
condition (2). It is valid for every possible even leading degree, not a
cutoff calculation. It is only a necessary projection of the complete
Cauchy problem. It does not make (2) sufficient, reconstruct a field from
\(a\), or determine subsequent Taylor coefficients.

Every hidden fluid component remains part of each original forward field.
No continuation into a hidden component, no finite hidden-cell geometry,
no spectrum truncation, and no positivity of a Helmholtz energy is used.
Other exposed loops and all other wall patches remain unchanged. The
constant-phase conclusion concerns a leading coefficient, not the total
field. Indeed the independent imaginary projection has a larger finite
order and cannot be discarded.

The plane wave is used only to supply the lawful same-data equality and
nontriviality of every real phase projection. Its precise direction and
unit amplitude do not create a new separation estimate in this proof. The
first OPEN arrow after this candidate is a restriction excluding the actual
complete field when the displayed geometric conditions hold, or covering
nonorthogonal loops and the remaining degenerate zeros of \(\tau\). Neither
CB topology nor (3) presently supplies that arrow.

## 7. Why the geometric conditions are not angle identities

The two graph functions in (1) are independent smooth surface data. In the
fixed tube, a small ambient diffeomorphism changing only the first obstacle
can replace \(f(s,y)\) by \(f(s,y)+\varepsilon b(s)y^3\) near the curve,
with a smooth cutoff away from it. The defining vector field in tube
coordinates points in the \(x\) direction and vanishes to third normal
order on the curve. Therefore the curve, both wall normals along it, the
orthogonal angle, \(\tau\), and the lower graph coefficients are unchanged,
whereas \(\beta_1\) changes by \(6\varepsilon b\).

This is a geometric variation of an assumed legal comparison geometry, not
a construction of a matched pair. A sufficiently small compactly supported
ambient diffeomorphism preserves the first obstacle's smoothness, material
connectivity, and connected own exterior. The second obstacle is left intact.
Transversality preserves the local crossing curve. Exposure persists after
shrinking the tube and the variation: a fixed point in the common-fluid
quadrant has a compact path to a far point, with positive clearance from the
original walls except in the chosen small starting chart; that chart still
contains the corresponding perturbed quadrant. Compactness covers the loop
by finitely many such charts. This retains the original class of comparison
geometries, but makes no assertion about equality of their data.

If \(\tau\) is nowhere zero, choose \(b=\tau\). The integral in (2) changes
by exactly \(6\varepsilon L\). Thus it is not a consequence of a fixed
rational angle, a closed loop, or unchanged normal framing alone. At a
simple zero, choosing \(b(s_0)\ne0\) varies the ratio in (13) continuously
without changing that zero or its derivative. This also separates (13) from
the old rational-angle test. This argument is conditional on a legal
geometry in the printed subclass; it is not a global nonemptiness claim
for every possible normal framing.

## Dependencies and source audit

- Verified fact predecessors: none currently available; none fabricated.
- The finite-order proof in Section 5 is supplied in full from the mechanism
  in R007/R033. Before submission, either keep it internal for review or
  replace it by a real accepted fact_id with exactly the same scope.
- Basic smooth boundary regularity, constant-coefficient interior analytic
  continuation, and the all-mode Rellich argument are used in their printed
  scopes. No exterior field is asserted analytic across a smooth wall.
- Literature mechanism read: A. Fernandez-Bertolin, K. Grochenig, P. Jaming,
  *From Heisenberg uniqueness pairs to properties of the Helmholtz and
  Laplace equations*, arXiv:1711.05520v2 (2019), Theorem 4.1 and its proof.
  Its statement excludes irrational-angle zeros for a solution on a full
  ambient neighborhood. It is not invoked as a theorem here; the present
  calculation treats the rational orthogonal case with actual one-sided
  jets. Current v2 was checked on the arXiv record. Targeted theorem search
  for this torsion equation returned no relevant hit; novelty is UNKNOWN.

No computation, verifier invocation, independent review, external contact,
or publication was performed for this draft.


# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

## intuition
The first resonance after an even transverse leading order produces a real scalar transport equation along an orthogonal exposed curve. Its periodicity and regular-singular compatibility give geometric exclusions while retaining the actual one-sided complex field. This is a scoped candidate, not general CB uniqueness.
---
fact_id: 2c98210dc59fde04
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
glossary_introduces: {}
external_refs: []
---

## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof
# Proof

## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

In a smooth fluid normal collar the Euclidean metric is
dt^2+g_t, with
 g_t(v,w)=g((Id+tS)v,(Id+tS)w).
Writing H_t=partial_t log(sqrt(det g_t)), the real collar equation is
 U_tt+H_t U_t+Delta_(g_t)U+k^2 U=0.                      (3.1)
At t=0 its value is zero and U_t=q.

Fix y and theta and suppose every tangential derivative at y of
Im(exp(-i theta)q) is zero. Every tangential derivative of w_theta
itself at t=0 is already zero, from the entire Dirichlet trace.
We prove by induction on normal order that
partial_y^alpha partial_t^j w_theta(y,0)=0 for every multiindex alpha.
Orders j=0,1 are the two data just stated. For j>=2, differentiate
(3.1) j-2 times in t and arbitrarily in y. The coefficient of
partial_t^j is one. Every other term is a smooth real coefficient
times a derivative with normal order at most j-1, possibly with
more tangential derivatives. The induction hypothesis makes all
such terms zero. Thus the full one-sided jet is zero. This contradicts
Section 2. Smooth coordinate changes preserve flatness.

If all complex tangential q derivatives at y spanned a real space
of dimension at most one, there would be a real theta annihilating
their imaginary parts after multiplication by exp(-i theta).
This is precisely the excluded case. The span is therefore C,
and two finite derivatives have a nonzero real two-by-two determinant,
equivalently the imaginary determinant in part 1 of the statement.

For the uniform order, write q_R=Re q, q_I=Im q, and define the
symmetric real two-by-two matrix
 G_N(y)_(ab)=sum_(j=0)^N
       <nabla_Gamma^j q_a,nabla_Gamma^j q_b>,
       a,b in {R,I}.
Covariant and coordinate derivatives up through a finite order are
related by triangular real transformations with the identity at the
top order. Thus they generate the same span. At every y some finite
N makes G_N(y) positive definite by the just proved rank result.
This remains true on a neighborhood by continuity. A finite cover
of compact Gamma and monotonicity G_(N+1)>=G_N as quadratic forms
give a single N for which G_N is positive definite everywhere.
Its least eigenvalue has a positive minimum c.
The unit coefficient vector (-sin theta,cos theta) has quadratic
form exactly
sum_(j=0)^N|nabla_Gamma^j Im(exp(-i theta)q)|^2.
This proves the claimed phase-uniform bound on the complete wall.

## 4. First nonzero source current, including critical zeros

Take smooth coordinates z on the wall at a point. Section 3 ensures
that q has a first nonzero finite homogeneous Taylor polynomial P_m.
Multiplying finite Taylor expansions shows that the first possible
current coefficient is Im(conjugate(P_m)dP_m), of degree 2m-1.
If it is nonzero, no higher q term can contribute at that degree.

If it is zero, write P_m=A+iB with real homogeneous polynomials.
If A is identically zero, rotate by a constant phase first. On a
connected ball where A!=0, A dB-B dA=0 says d(B/A)=0.
The ratio is a real constant c there; the polynomial B-cA vanishes
on an open set and hence is the zero polynomial (successive
one-variable polynomial identities prove this). Therefore P_m has
one constant complex phase globally. Rotate to make it real A_m.
Section 3 still excludes vanishing of all imaginary derivatives,
so the rotated imaginary part has a first nonzero homogeneous
polynomial B_n at a finite n>m.

Write the rotated q=a+ib. Its current is a db-b da. The first
homogeneous coefficient is
 A_m dB_n-B_n dA_m,
because a starts at m and b at n; every unused term has strictly
higher coefficient degree. Euler's identities for homogeneous
polynomials give its contraction with E_z as (n-m)A_m B_n.
Both factors are nonzero polynomials and n-m>0, so this product
is nonzero. Thus the current has a nonzero finite jet at this point.
This covers m=0, for which the first possible expression
Im(conjugate(P_0)dP_0) is zero, and all critical zeros m>=1.
All order comparisons are finite smooth Taylor comparisons.

At each point some finite tensor derivative of kappa is nonzero.
For a sufficiently large finite M its squared derivative sum is
positive on a neighborhood. The finite-cover argument on compact
Gamma, followed by a positive minimum, gives c_K and one M for the
whole wall. No convergence or geometry-uniform order has entered.

## 5. The actual one-sided fluid current

The metric formula in Section 3 gives
 H_t=tr[S(Id+tS)^(-1)], H_0=H,
 partial_t H_t|_0=-tr(S^2).
At t=0 all tangential derivatives of U vanish. Evaluate (3.1) and
its first t derivative there:
 U_t=q, U_tt=-Hq,
 U_ttt=(H^2+|S|^2-k^2)q-Delta_Gamma q.                   (5.1)
In differentiating Delta_(g_t)U, the derivative of its coefficients
acts on a zero tangential jet; the remaining term is Delta_Gamma q.
Taylor's theorem gives the stated cubic field expansion with
smooth tangential remainders.

For J=Im(conjugate(U)grad U), the Helmholtz equation and real k give
 div J=Im(grad(conjugate(U))·grad U-k^2|U|^2)=0.
The pulled-back tangential one-form is
Im(conjugate(U)d_y U)=t^2 kappa+O(t^3).
Conversion to physical tangential vectors uses g_t and Id+tS,
both agreeing with their t=0 values to order t, so the leading
vector term is t^2 K.

For the normal component write U=tq+t^2 a+t^3 b+O(t^4), where
a=-Hq/2 and b is one sixth of the last expression in (5.1).
The coefficient at t^2 of Im(conjugate(U)U_t) is
Im(conjugate(q)a)=0. Its coefficient at t^3 is
2Im(conjugate(q)b)=-(1/3)Im(conjugate(q)Delta_Gamma q).
The product rule gives
div_Gamma K=Im(conjugate(q)Delta_Gamma q),
since the contraction of conjugate(grad_Gamma q) with grad_Gamma q
is real. This proves the displayed normal component and its sign.
In particular its first normal divergence cancels the first tangential
divergence, as required by div J=0.
For every mixed tangential jet of kappa, the corresponding mixed jet
of the coefficient of t^2 in the actual pulled-back current equals it.
Nonflatness therefore has a genuine fluid-side coefficient.
No sign of div_Gamma K or nonzero integrated flux is claimed.

## 6. Whole-wall sublevel estimates

We prove the elementary real one-dimensional estimate used here.
Let f be C^r on a bounded interval, r>=1, and |f^(r)|>=a>0 everywhere
on it. If the set S_e={x:|f(x)|<=e} has length ell>0, select
r+1 ordered points x_0,...,x_r in its closure with consecutive
spacings at least ell/(2r). One way is to use the distribution
function of Lebesgue measure restricted to S_e and choose successive
measure quantiles; coordinate distance is at least the intervening
measure. If an endpoint is not attained in the open interval,
approximate from within it, leaving the factor 2 in the spacing.
At each chosen point |f|<=e by continuity. The order-r divided
difference is
 sum_(j=0)^r f(x_j)/product_(l!=j)(x_j-x_l),
and its modulus is at most (r+1)e(2r/ell)^r.
Repeated Rolle's theorem applied to f minus its degree-r interpolation
polynomial identifies this divided difference with f^(r)(xi)/r!
for a point between the selected endpoints. Its modulus is at least
a/r!. It follows that
 length S_e <= C_r(e/a)^(1/r).                            (6.1)
Limit approximations handle unattained quantiles; sets of length zero
already obey the estimate.

Let f_theta(y)=Im(exp(-i theta)q(y)). At every point of the compact
product Gamma times R/(2pi Z), Section 3 gives a nonzero finite
coordinate derivative of f_theta. If its order r>=1, the symmetric
order-r derivative tensor is nonzero. Its homogeneous directional
polynomial cannot be identically zero; therefore some fixed coordinate
direction v has partial_v^r f_theta!=0 there. On a sufficiently small
rectangular coordinate patch, with one axis in direction v, and
sufficiently small phase interval, its absolute value has a positive
lower bound. If order zero suffices, |f_theta| itself has a positive
lower bound on such a product patch.

Choose finitely many smaller rectangles and phase intervals covering
the compact product, with the derivative lower bounds valid on each
whole rectangle. For fixed theta use all patches whose phase
interval contains theta. They cover Gamma at this theta. Apply (6.1)
on each line slice in the chosen direction, integrate in the other
coordinate, and use bounded smooth surface Jacobians. The largest
positive derivative order across these finitely many patches, or
one if none is positive, is an integer N_0>=1. Choose epsilon_0<=1
below every order-zero lower bound. Those patches then contain no
sublevel points. For r<=N_0 and 0<epsilon<=1,
epsilon^(1/r)<=epsilon^(1/N_0).
Summing the finite slice bounds proves the first area estimate,
uniformly in theta for this one fixed q.

For kappa, at each point Section 4 gives a nonzero finite coordinate
derivative of at least one of its real coordinate components.
Apply the same directional argument to that scalar component.
On a fixed chart |kappa|<=epsilon implies that component's absolute
value is at most C_patch epsilon by metric comparability.
A finite cover of Gamma gives an integer M_0>=1 and the second
area estimate. Enlarge C and decrease epsilon_0 to handle both.
The total wall area is finite. Letting epsilon decrease to zero
and using continuity from above of finite measure proves the
positive-area fixed-phase exclusion and area-zero current zero set.
An intersection curve has surface area zero, so the next section's
identically zero current on that curve is consistent with this result.

## 7. General exposed curves and the full coefficient tower

By Section 1 the two fields agree on E. At a transverse exposed
point choose the two smooth wall defining functions as two coordinates,
with their positive values denoting their own fluid sides; a third
coordinate runs along their intersection. A sufficiently small
coordinate box has connected common-fluid positive quadrant. Since
the point is in boundary E, the quadrant meets E and hence lies in E.
All Cartesian derivatives of the fields agree there. Smoothness to
each own wall makes their boundary derivative limits agree at the
curve. The zero wall trace implies
grad U_j=q_j nu_j on C_curve. Equality of these vectors and the
nonparallel real normals force both q_j and the common gradient to
be zero. This argument applies to every curve point and asserts
no equality on bounded common-fluid components.

The curve has a periodic unit tangent. In each oriented wall its
cross product with the wall normal is a nonvanishing conormal.
A smooth tubular wall coordinate along that vector supplies signed
r and periodic s on a sufficiently small collar of the compact curve.
Any specified smooth such coordinates may be used. Since q_j(s,0)=0,
its finite Taylor coefficients are a_l, l>=1. Multiplying finite
Taylor polynomials for conjugate(q_j)partial_r q_j gives coefficients
j Im(conjugate(a_i)a_j). The terms with i=j are zero; pairing the
(i,j) and (j,i) terms leaves (j-i)D_ij. The s component has coefficient
E_ij at degree i+j. The product rule gives
 D_ij'=Im(conjugate(a_i')a_j)+Im(conjugate(a_i)a_j')
       =-E_ji+E_ij.
Writing q_j=u+iv also gives
d kappa=d(u dv-v du)=2du wedge dv.
These statements hold to every finite order with Taylor remainders.
No convergence of the displayed infinite notation is used and no
inverse metric occurs in these covector identities.

The full current jet at every point of this curve is nonzero by
Section 4 applied to the original wall. The value itself vanishes
because q_j=0. If after one constant phase rotation the real and
imaginary sources begin at a<b with coefficients A,B, substitute
those two finite expansions into u dv-v du. The first transverse
term is (b-a)AB r^(a+b-1); the first longitudinal term is
(AB'-BA')r^(a+b). Higher real coefficients cannot change these terms
because the imaginary part has no degree below b. This proves the
two-phase coefficient formulas with their complete order conventions.

## 8. Forced transport and the conditional periodic consumer

For a regular scalar differential equation in the statement, solving
only for its highest derivative gives Y'=BY+f. Reality of B and
the product rule applied to conjugate(Y)Y^T yield
 W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
The same product rule for conjugate(Y_i)Y_j^T proves the mixed-system
identity, including both forcing terms and unequal matrix sizes.
When f=0, differentiating Phi(s,s0)^(-1)Y(s) shows it is constant.
The real fundamental matrix is invertible, because its inverse solves
the inverse linear equation with identity initial value. Therefore
W(s)=Phi W(s0)Phi^T and rank, including zero versus nonzero, propagates
on that regular connected interval. Periodic coefficients and actual
periodic Y give the stated monodromy constraint on W. This constraint
is necessary, not a converse reconstruction of Y. Directly differentiating
w=Im(conjugate(A)A') in the second-order case gives
w'=Im(conjugate(A)A''); insertion of the equation proves its forced
formula. If F=0, integration gives the loop condition
[exp(-integral_0^L c_1/c_2)-1]w(0)=0.
For an equation of order one its homogeneous complex solutions have
constant phase, but the mixed-system identity can still carry a
nonzero determinant between different onset degrees. All divisions
in this paragraph require the stipulated nonzero top coefficient.

For the physical filtration, V has dimension two by Section 1.
The source on the selected curve is zero for every element of V,
so V_1=V. The map w -> a_n[w] on V_n has kernel exactly V_(n+1).
It consequently induces an injective real map
 V_n/V_(n+1) -> C-infinity(R/(LZ);R).                     (8.1)
If w lies in every V_n, every transverse derivative of its source
vanishes as a function along the whole curve. Every further s
derivative also vanishes. Thus the complete tangential jet of
partial_nu_1 w is zero at every curve point. The collar induction
in Section 3 makes its full field jet zero there. If w were nonzero,
it would be a nonzero multiple of a w_theta and violate Section 2.
Hence the intersection of the descending V_n is {0}.

A decreasing sequence of subspaces of a two-dimensional space can
have only two strict dimension drops. After its last drop it is
constant; since its intersection is zero, it eventually is zero.
Dimension differences therefore telescope to
sum_(n>=1)dim(V_n/V_(n+1))=dim V=2.
Under the statement's additional hypothesis L_n a_n[w]=0, (8.1)
has image in ker_per L_n. Degrees outside A contribute zero by
hypothesis. Summing the dimension inequalities proves the consumer,
also if one of the kernel dimensions or their sum is infinite.
No L_n, bound on that sum, or general-geometry monodromy conclusion
has been assumed without being stated as an extra hypothesis.
In applying a derived coefficient recurrence, it must apply
homogeneously to the first nonzero coefficient of each actual
real phase in the indicated filtration. The equations of subsequent
coefficients may be forced, and the product-rule identities above
retain that forcing.

## 9. The existing orthogonal loop, with both physical phases retained

All hypotheses of e134fee5ad2d6fa8(B) now hold: the original same-plane
pair, exposed smooth closed orthogonal loop, exact stated tube and
wall graphs, and nowhere-zero real tau. That predecessor's statement
gives a constant phase rotation, distinct even field orders m<n,
and everywhere nonzero real amplitudes a_m,a_n for the physical
real and imaginary components. It gives the full logarithmic
transport
 a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau)
for each l=m,n, with beta_1,beta_2 the third wall derivatives,
including their factorial convention. It also gives the two
complete leading normal-source signs:
wall 2 multiplies a_l by l, and wall 1 multiplies it by
-l(-1)^(l/2).

Thus on either fixed wall the real source begins at a=m-1 with
coefficient A, and the imaginary source begins at b=n-1 with
coefficient B, exactly as defined in the statement. Their real
multipliers are constants in s. Adding and subtracting the two
logarithmic equations yields
 (AB)'=[-tau'/tau+(m+n+2)delta/(6tau)]AB,
 AB'-BA'=(n-m)delta AB/(6tau).
The functions A and B are nowhere zero, hence so is D_mix=AB.
Solving this scalar real equation gives its displayed formula with
|tau(0)|/|tau(s)|; the absolute value is legitimate because continuous
tau is nowhere zero and therefore has constant sign. Inserting these
identities into Section 7 proves both current coefficients.

At r=0 the derivative of order m-1 of the rotated q_j is
(m-1)! A, a real number. The imaginary part of its derivative
of order n-1 is (n-1)! B. Any real coefficient at that latter
degree contributes only a real product. Hence their imaginary
determinant is (m-1)!(n-1)!AB, nonzero everywhere.
Both the current and this determinant are invariant under the
constant phase rotation. Since the exponential in D_mix is real
and D_mix is nonzero and periodic, periodicity says exactly
integral_0^L delta/tau=0; this condition already belongs to the
predecessor. The computation furnishes no new exclusion if that
condition holds. It demonstrates the retained later phase of the
actual original source rather than a realization of arbitrary
solutions of the scalar equations.

## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

The proved chain starts from the original unit plane and connected
own fluid domain, obtains finite boundary order for every constant
real phase, obtains rank two of the whole tangential source jet
at every wall point, identifies its first nonzero current determinant,
and carries that coefficient into the actual fluid collar.
Compactness strengthens this to field-dependent finite orders and
area estimates on the complete original wall. The two-wall statements
retain all mixed curve coefficients and all transport forcing.
In the already accepted orthogonal subclass the explicit nonzero
later-phase determinant survives the leading constant-phase amplitude.

To turn this necessary source theorem into an exclusion one would
still have to derive, from the complete actual pair and its full
global source equations, a contradiction to this full rank/current
condition, for example flatness of the entire current at an original
wall point, or the stipulated periodic-kernel bound at most one.
Vanishing of the current on the curve is automatic and supplies no
such contradiction. The local diagnostic rules out a purely local
smooth-jet argument forcing rank one in arbitrary geometry; it does
not rule out an argument using the original complete outgoing field.
No unverified closed-restriction propagation principle or analytic
extension through material is used. No source budget, boundary-control
kernel phase locking, or general N/X/CB/SC uniqueness follows.

## intuition
Every fixed real phase of the original unit-plane field has finite boundary order. Its complete normal-source jet therefore has real rank two at every original wall point. The first mixed homogeneous determinant makes the full phase-current jet nonflat, with actual fluid coefficients and whole-wall sublevel consequences; all curve forcing and later physical phases are retained.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# CURRENT independent ten-hour activation20261014T075449Z

Explicit human authorization supersedes only old timing/activation. Unique T0=2026-10-14T07:54:49.309805UTC, ALLSTOP17:54:49.309805UTC; same main/currentGoal, no reset. Old20261013T170103Z sealed. LIVE_STAGE and stages/20261014T075449Z/control/MAIN_INSTRUCTIONS.md plus complete fixed TASK/MATH_TARGETS govern.37 accepted unchanged. Current complete route/coverage record is this new stage delivery; three new authors stage11r2a/b/n only. Six actual actors INCLUDINGrootops, checker OR verifier sixth, one submit. GeneralN/X/CB/SCOPEN. No paid fallback, model/account switch, outer automation or nextstage. New stage conservative5% quota reserve applies. N seat first6h;30min controls and2h comparisons adjust methods, not early-stop gates.

---
Older dated entries below are historical.

# CURRENT Stage11 sole twelve-hour authorization —2026-10-13

LIVE_STAGE.json and stages/20261013T170103Z/control/STAGE11_MAIN_INSTRUCTIONS.md plus sole TASK/MATH_TARGETS commitbbbeeaa447a7e291404a203bec96ceb1c7b72dd1 govern. T0=2026-10-13T17:01:03.796838Z; ALLSTOP=2026-10-14T05:01:03.796838Z, all preparation/review counts. Same real current Goal/thread/counters; do not create/reset/complete/block it. Six actual actors INCLUDINGreservedrootops1; main+three native authors normally5, sixthcheckerORverifier, one submission. No built-in helpers, account/model/API/credits/reset changes, old queue or outer automation.

Continuously pursue GENERALCB via A full surviving-origin coupling, B actual uncovered X geometry, N original whole two-wall source. N keeps a seat first6h. Local theorem/no bridge/natural author finish is not whole-stage stop. Thirty-minute controls and two-hour formula comparisons adjust methods; they are not early-freeze gates. Native accepted facts retain exact scopes, C044 is historical until properly gated if used, and main personally derives. Ops owns publication/watchdog. Full current route decisions and source limits: stages/20261013T170103Z/delivery/ROUTES.md. All older CURRENT/deadline/quota-only/stop labels below are historical only.

---
Preserved dated expert guidance follows.

# CURRENT Stage08 override and control — 2026-10-13 05:09UTC

The human canceled the30-minute cutoff: “取消30分钟截止，持续到当前订阅额度耗尽”. Same Stage08T0; NO wallclock/replacement deadline. Stop at current desktop subscription exhaustion/nativehardlimit/userstop only; no paidcredit/API/reset/accountswitch/automatic nextstage. Target16 useful Pharos actors independent of transientops, up to24 INCLUDING verifier/waitingauthors, one fact_submit. Current native helpers ONLY pharos sub, main owns meaningful refill after real terminal/math checks at most5min apart. Outer automation PAUSED; ops owns publication and nonmodel quota watch. Old clocks/caps/early-freeze rules below are historical.

30 actual accepted facts; latest2c98210dc59fde04 fully main-bound. Max2/35 terminal released, max37 andmax2/36 whole distinct preparation ZERO calls. N/X/CB/SC OPEN. Current native Goal UUID differs due documented ops incident; same objective/thread/T0, but counters reset, never counted as whole-stage usage. Current full checkpoint2610130507 and ROUTES govern mathematical position. No new project/main/Goal.

---
Dated guidance history follows.

# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.


Stage07 current20:46UTC (supersedes only older live status):26 accepted facts; cebbd3205314890e complete conditional resonant/conormal transfer independently bound and full finalS/P read. Whole B33 actualcall20:44:26 pending, soleturn; A33 global geometric/current continuation zero calls. MAIN17 full radial weightedsource finitepartReF(d) AUTHOR/UNVERIFIED. Mature control and official checkpoint2610122046 saved. Original21:33 no-newlong/21:45reserve/21:48ALLSTOP; no nextstage.

Stage07 current21:03UTC: B33 accepted4cd51a75ed22d09d,27facts, full main/native/source/log bindingPASS; natural205247 read, sole call released. A33 complete global geometric source body/source ledger read, still unverified and finishing natural report. MAIN18 cylindrical stream-function comparison unverified, finite source cost not A2. Original clocks unchanged.

Stage07 actual21:18 control complete:27facts unchanged; A33 natural210459 final body frozen. Existing max34 sole targeted whole nonauthor/native check (call only if complete by21:20); no helper/automatic max2 round34. Main18--20a fixed-interaction comparison keeps exact finite source cost and full relative-source cancellation. General N/X/CB/SC OPEN. Final macro/checkpoint before21:45; immutable ALLSTOP21:48:25.925401; no nextstage.

Stage07 final mathematical state 2026-10-12T21:28:15.968578+00:00:28 accepted, new whole geometric-source f8b1ea68664329c2 fully main-bound;27prior bytes unchanged. B34 terminal slot released, no further call/round. Main18--20a fixed-interaction source cancellation UNVERIFIED. General N/X/CB/SC OPEN. Final whole checkpoint and original21:45reserve/21:48ALLSTOP, no nextstage.

Stage08 AUTHORIZED 2026-10-13T03:12:20.440789+00:00: sole2864f821 TASK in stages/20261013T030350Z/materials/task_packet replaces oldstage timing/caps. OriginalGoal active; T0 03:03:50.871359UTC, ALLSTOP03:33:50.871359, no reset/nextstage. Main deployed12native A--F distinctauthorhelpers+2targetedcheckers03:11:15, plusmain/rootops=16target,cap24. No helper submits/children. Main mathematical synthesis;12minconcentrate,22review,27checkpoint.28acceptedbaseline unchanged, generalN/X/CB/SC OPEN.

exec
/bin/bash -lc 'cat AGENTS.md /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

exec
/bin/bash -lc 'cat ../fact_graph/facts/352e15c5acb74e86.md ../fact_graph/facts/5c672a0e2a039ba2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 352e15c5acb74e86
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.

## proof
# Complete proof candidate for finite-order twist zeros

Stage11 author stage11b, round02; PHAROS; AUTHOR_UNVERIFIED.
This is one whole candidate. Its only accepted mathematical inputs are
e134fee5ad2d6fa8, 2c98210dc59fde04, and the finite algebra of
5c672a0e2a039ba2 at the precisely explained scope below.
The earlier B01 and main advice are source drafts, not predecessors.
The delayed Q=3 work is separate and is not used here.

All geometric symbols are defined in STATEMENT.md. Temporary symbols
below are local to their displayed equations. In Sections3--5, the letter
M means the integer n+1; the primitive M(t) is used only from Section7.
The tube gauge h=1-rho in Sections2--6 is distinct from the integer
vanishing order h of tau in Sections6--10.

## 1. Actual jet entrance and a least section germ

Assume equality of the complete complex far fields. Facts
e134fee5ad2d6fa8 and 2c98210dc59fde04(4) identify U_1 and U_2 on E.
At every exposed transverse point the two fluid defining functions
and a curve coordinate form a smooth chart with a connected positive
quadrant. Exposure makes this quadrant meet E, so it lies in E.
Equality of all interior derivatives and their continuous own-fluid
limits gives a common full one-sided jet on the curve. Both original
wall traces may be substituted into it. A smooth extension can name
coefficients of this jet, but is not asserted to satisfy any PDE in
material. No bounded common-fluid component is used.

Let V=span_R{Re U_1,Im U_1}. A nontrivial real combination is a nonzero
constant multiple of Im(exp(-i theta)U_1). On the ray R d its incident
part is a sine of nonzero amplitude and the scattered part is O(R^-1).
The combination is therefore not the zero field. Thus dim_R V=2.
Fact 2c98210dc59fde04(1) states that every nonzero element of V has a
nonzero finite full boundary derivative at each original wall point.

For v0 in V, let W_r be the degree-r normal Taylor section of the real
gauged field defined in Section2. If every coefficient of every W_r
were flat in s at s0, every mixed tangential/normal derivative would
vanish there. The coordinate diffeomorphism and the nonzero smooth
gauge unit would make the whole boundary jet of v0 zero, contradicting
that fact. Consequently, for nonzero v0 some section has a nonzero
germ at s0. Let n be the least degree with a nonzero germ. Finitely
many lower section germs are zero, so on one sufficiently small arc
I about s0 all sections below n vanish identically. The section W_n
need not have a nonzero value at s0.

The lowest PDE is Delta_perp W_n=0, and its two tangent-wall values
are zero. Write C_r=Re(X+iY)^r and H_r=Im(X+iY)^r, with C_0=1,H_0=0.
For r>=1 these span the real degree-r harmonic polynomials; the
degree-zero case is the constants. The first ray eliminates C_n,
and the second eliminates H_n unless n is even. Constants and linear
polynomials cannot survive both rays. Thus n>=2 is even and
W_n=A(s)H_n, where A is a nonzero smooth germ.

In the predecessor e134fee5ad2d6fa8 the normal coordinates are u=Y,v=X,
its twist is tau_old=-tau, and its cubic derivatives are beta_1=6b,
beta_2=-6f. For sigma=(-1)^(n/2), Im(u+iv)^n=-sigma H_n.
Its undivided equation, or Section3 below, therefore gives

    T_n A=tau A'+[tau'/2+(n+1)delta]A=0.              (1.1)

Only this undivided identity is used before the zero geometry has been
analyzed. In particular nonflatness of A is not assumed. Section6 uses
the ENTIRE tower to rule out irregular cases in which individual
homogeneous amplitudes could indeed be flat.

## 2. Exact gauged tube operator

Put rho=xX+yY, h=1-rho, r2=X^2+Y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot, and
beta=D rho=xi1 X+xi2 Y, so D beta=eta1 X+eta2 Y.
In a sufficiently small tube h>0. The metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,

with volume density h. Inverse-metric substitution gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                       +h^-2 D^2+h^-3 beta D.

For the actual jet set W=h^(1/2)v0. Differentiating the real smooth unit
and using D h=-beta yields the exact conjugated equation

    [Delta_perp+D(h^-2 D)+k^2+K/(4h^2)
             +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.       (2.1)

For example D(h^-1/2)=beta h^-3/2/2 and
D^2(h^-1/2)=(D beta)h^-3/2/2+3beta^2 h^-5/2/4. The transverse
first-order terms cancel, leaving K/(4h^2), and the longitudinal
first-order terms sum to 2beta h^-3 D. These give every term of (2.1).
The terms of relative normal degree 0,1,2 outside Delta_perp are

    L0=D^2+V0,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                  +3rho(D beta)/2+5beta^2/4.          (2.2)

All products act on everything to the right. Higher operator degrees
cannot reach normal degree n+2 from a field starting at n. Thus the
complete rows needed are

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L0 W_n,
    Delta_perp W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta_perp W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.    (2.3)

The factor h^(1/2) preserves both zero wall substitutions and the first
nonzero degree. No division by tau or A has occurred in this section.

Write v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0). For all integers j>=0,
H_j=Im(X+iY)^j,C_j=Re(X+iY)^j, with H_0=0,C_0=1. The polynomial
identities used are Jrot H_j=j C_j, Jrot C_j=-j H_j, and

    Delta_perp(r2^q H_j)=4q(j+q)r2^(q-1)H_j,
    Delta_perp(r2^q C_j)=4q(j+q)r2^(q-1)C_j.             (2.4)

The q=0 right sides are zero. These are differentiation identities,
also at j=0.

## 3. All lower sections without division by the leading amplitude

Set M=n+1, N=(n+1)(n+3), sigma=(-1)^(n/2), and define smooth functions

    FH=A''-n^2 tau^2 A,
    FC=-n(2tau A'+tau' A),
    P=-[A''+(V0-n^2 tau^2)A]/(4M),
    Q=n(2tau A'+tau' A)/(4M),
    Bn=n[v+M ae]A.                                    (3.1)

The degree n+1 wall values determine the entire odd harmonic section:

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                (3.2)

Equation (2.4) and the two degree n+2 wall values then give

    W_(n+2)^0=r2(P H_n+Q C_n)+Bn C_(n+2),
    W_(n+2)=W_(n+2)^0+z(s)H_(n+2).                    (3.3)

Indeed the required two ray values are
A[-nb+nM ae] and sigma A[-nf-nM ae], whereas (3.3) gives Q+Bn
and sigma(Q-Bn). Their sum requires Q=-n delta A/2, which is exactly
(1.1); their difference gives Bn. The unknown z is retained as a
smooth function. No A^-1 or tau^-1 appears in (3.1)--(3.3).

For the degree n+3 particular column define

    Da=(Aa)'-M tau A e,    De=(Ae)'+M tau A a,
    Ua=(Aa)''-M^2 tau^2 Aa-M[2tau(Ae)'+tau' A e],
    Ue=(Ae)''-M^2 tau^2 Ae+M[2tau(Aa)'+tau' A a].       (3.4)

The complete source -L0 W_(n+1)-L1 W_n has the following four angular
coefficients, with radial powers restoring homogeneity as in (3.6):

    SplusC=n(Ua+V0 Aa)+y FH-x FC+xi2 A'+n tau xi1 A
                                           +(K y+eta2)A/4,
    SplusH=n(Ue+V0 Ae)-x FH-y FC-xi1 A'+n tau xi2 A
                                           -(K x+eta1)A/4,
    SminusC=-y FH-x FC-xi2 A'+n tau xi1 A-(K y+eta2)A/4,
    SminusH=-x FH+y FC-xi1 A'-n tau xi2 A-(K x+eta1)A/4.  (3.5)

The plus frequencies are n+1 and the minus frequencies are n-1.
For instance XH_n=(H_(n+1)+r2 H_(n-1))/2 and
YH_n=(r2 C_(n-1)-C_(n+1))/2; substituting these and the corresponding
C_n identities in (2.2) gives (3.5), including V0 a and V0 e.
A particular polynomial is

    P3=r2[SplusC C_(n+1)+SplusH H_(n+1)]/[4(n+2)]
         +r2^2[SminusC C_(n-1)+SminusH H_(n-1)]/[8M].   (3.6)

Set Ac=(n^2+3n-1)/3 and

    T1=n[(-c+M e b-Ac a^3)A-a P],
    T2w=n[(-g-M a f-Ac e^3)A-e P].                    (3.7)

These are the required ray values for the z=0 column, divided by
1 and sigma respectively. On wall1 the lower shifts are
nA c-n(n-1)(n-2)A a^3/6, -nM A e b+n^2 M A a^3/2, and n a P.
Their negative sum is T1. On wall2, after division by sigma, the
three shifts are nA g-n(n-1)(n-2)A e^3/6,
nM A a f+n^2 M A e^3/2, and n e P. They give T2w.
The entire z=0 odd column is consequently

    W_(n+3)^0=P3+[T1-P3(v1)]C_(n+3)
                          +[P3(v2)/sigma-T2w]H_(n+3). (3.8)

Define the two normal derivatives of this column by

    Z1=SplusH/2-SminusH/(2M)-(n+3)T2w,
    Z2=(n+3)T1-SplusC/2-SminusC/(2M).                  (3.9)

They equal partial_(w1)W_(n+3)^0(v1) and
partial_(w2)W_(n+3)^0(v2)/sigma. Differentiation of (3.6)--(3.8)
gives these factors: the plus radial/harmonic pair contributes a
factor 2(n+2), the minus pair a factor 4, and the sine ray signs are
sigma,-sigma,-sigma for n+1,n-1,n+3. Thus no endpoint term is omitted.

## 4. The complete smooth raw load and every resonant freedom

The degree n+4 lower wall difference, wall1 minus sigma wall2, is

    Sigma=n(d_1-d_2)A
       +n(n^2+5n-2)(a^2b-e^2f)A/2-nM(ec+ag)A
       +n^2 M(n-1)ae(a^2+e^2)A/6+nP(b-f)
       -M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2
       +aZ1-eZ2.                                    (4.1)

Here is an explicit accounting by lower section:

| Section | Contribution to the wall difference |
| --- | --- |
| W_n | n(d_1-d_2)A-n(n-1)(n-2)(a^2b-e^2f)A/2 |
| W_(n+1) | -nM(ec+ag)A+n^2M(a^2b-e^2f)A+n^2M(n-1)ae(a^2+e^2)A/6 |
| W_(n+2)^0 | nP(b-f)-M[(n-2)Q(a^2-e^2)+(n+2)Bn(a^2+e^2)]/2 |
| W_(n+3)^0 | aZ1-eZ2 |

Put r=n+4 and let P_r Q0 be integral_0^(pi/2) sin(r theta)
Q0(s,cos theta,sin theta) dtheta. Define

    VB=Bn''+[V0-(n+2)^2 tau^2]Bn,
    Zop=xUa-yUe+xi1 Da-xi2 De
                           +[(Kx+eta1)a-(Ky+eta2)e]A/4,
    G=xy FH+S A'+(2n+3)tau E0 A+Kxy A/4+T2 A/4
          +5xi1 xi2 A/12
          +(2n+3)(2tau A'+tau' A)(x^2-y^2)/2.          (4.2)

The complete source projection is

    P_r[-L0 W_(n+2)^0-L1 W_(n+1)-L2 W_n]
       =-r VB/[2(n+3)]+nr Zop/[2(n+3)]+nr G/(2N).      (4.3)

For an explicit check of (4.3), projections of H_n,H_(n+2),H_(n-2),
C_n vanish, and those of C_(n+2),C_(n-2) are r/[2(n+3)],r/[6M].
When n=2, H_0=0 and the C_0 projection is 1/3. The needed product
projections are

| Polynomial on the unit circle | P_r value |
| --- | --- |
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi1 r/[4(n+3)], -xi2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta1 r/[4(n+3)], -eta2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E0/(12N) |
| rho(D beta)H_n | -nr T2/(12N) |
| beta^2 H_n | -nr xi1 xi2/(6N) |

These follow by expanding products into sines and cosines and integrating.
For example rho^2=K/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta),
which gives the two rho^2 rows from the listed cosine projections.
Bilinear polarization gives the mixed rows. This accounts for each term
of L1 and L2. The radial P,Q terms under L0 retain angular frequency n
and have zero projection, including all their s derivatives.

For every homogeneous polynomial Q0 of degree r, integration by parts
in theta gives

    P_r Delta_perp Q0=r[Q0(v1)-sigma Q0(v2)].           (4.4)

The desired ray values are minus the two lower wall shifts. Accordingly
define the complete raw residual by

    Rraw_n[A]=r[ Sigma-VB/(2(n+3))+nZop/(2(n+3))+nG/(2N)].             (4.5)

This is a smooth linear differential expression in A of order at most
two. Formulas (3.1)--(4.5) divide only by nonzero integers, never by A
or tau. In particular they define the actual forcing at s0.

The full degree n+3 response to the retained zH_(n+2) is

    -(n+2)z[a C_(n+3)+e H_(n+3)].                    (4.6)

It is harmonic and supplies both necessary quadratic-wall shifts. Write
K_j=j(j+2)/(j+1). Its contribution together with zH_j, j=n+2, to the
raw degree j+2 compatibility is exactly K_j T_j z. Indeed the C_j
coefficient of -L0(zH_j) is j(2tau z'+tau'z), whose angular projection
multiplies it by (j+2)/(2(j+1)); the two complete wall shifts add
j(j+2)delta z, with the quadratic-wall products cancelling. Thus

    K_(n+2) T_(n+2) z = -Rraw_n[A].                  (4.7)

This is the first complete forced row, including every source and wall
term. A new free function multiplying H_(n+4) also remains at degree
n+4 after (4.7) is satisfied; it has zero transverse Laplacian and both
ray values zero, so does not enter this row. The smooth unknown z was
never set to zero in the actual state. Taking z=0 in the named particular
column (3.3),(3.8) is only a coordinate choice restored by (4.6)--(4.7).

## 5. Pointwise rational reduction on a punctured arc

Here divisions are made **only where tau and A are nonzero**. Section 7
proves nonvanishing there. Set ell=A'/A, u=delta/tau, ell0=-tau'/(2tau).
By (1.1), ell=ell0-Mu. Define

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    Vaux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
        +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
        +3(ay+ex)/2+(x^2-y^2)/2,
    Sder=tau Vaux'+2delta Vaux.                       (5.1)

Using the B,R defined in the statement, the full rational identity is

    F_n:=Rraw_n[A]/[n(n+4)A]
       =(d_1-d_2)+n Lcal+B+R/(n+1)+(Sder-R)/(n+3).    (5.2)

This is a pointwise identity, before any integral or residue. To make
its algebra auditable, divide the smooth expressions (3.1)--(4.2) by A
and replace derivatives using

    (Az)'/A=z'+ell z,
    (Az)''/A=z''+2ell z'+(ell'+ell^2)z,
    ell'+ell^2=ell0'+ell0^2-M(u'+2ell0 u)+M^2 u^2,
    2tau ell+tau'=-2M delta,
    ell0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.                   (5.3)

Substitution in (4.5) gives the following full coefficient identity:

| Power of n in N[F_n-(d_1-d_2)] | Coefficient |
| --- | --- |
| 3 | Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+Sder |
| 0 | 3B+2R+Sder |
| greater than 3 | 0 |

In performing this collection the apparent factor 1/n cancels because
Bn=n[v+M ae]A. Details separating all derivative terms are as follows.
The second-derivative part of Sder is

    (ae)''-(tau'/tau)(ae)'
      +(a''x+a'x'-e''y-e'y')/2
      -(tau'/tau)(a'x-e'y)/2
      +(b''-f'')/4-(tau'/tau)(b'-f')/4.

Its delta terms are tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], plus 2delta times the first
four summands of Vaux. Its remaining terms are
3tau(ay+ex)'/2+3delta(ay+ex)+tau(xx'-yy')+delta(x^2-y^2).
The coefficient of the pole at n=-1 is precisely R, using
ell0'+ell0^2=-tau''/(2tau)+3(tau')^2/(4tau^2); the coefficient at
n=-3 is Sder-R. After subtracting these two rational terms, the
remaining expression is nLcal+B. Its wall-fourth-jet and cubic-product
terms are 2(ag+ec) and (-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
The remaining derivative, frame, and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These enumerate every term of B. Multiplication by
N=n^2+4n+3 gives the printed coefficient table and proves (5.2).
The k^2 part supplies a separate check: the two contributing normalized
terms are k^2[(n-1)ae+v]/[2(n+1)] and
-k^2[v+(n+1)ae]/[2(n+3)], whose sum is k^2(v-2ae)/N,
exactly the k^2 part of 2R/N. No division by n-2 occurs, so n=2 is
included, with the C_0 term already accounted for in (4.3).

This reconstructs the pointwise algebra in accepted
`5c672a0e2a039ba2` from the displayed finite rows. Its global theorem,
its periodic weights, and its assumption tau!=0 on a whole loop have
not been extended by assertion to the present zero.

## 6. The entire tower and the flatness induction

This section treats all normal degrees, not a truncation at the first
row. Let Q_a be the normal-degree-a term of the exact operator (2.1)
outside Delta_perp, for every a>=0. Thus Q_0=L0,Q_1=L1,Q_2=L2.
Each Q_a is a finite smooth differential operator in s preserving
normal degree apart from its indicated increase a. The row for a
homogeneous section of degree r is

    Delta_perp W_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a).    (6.1)

For r<2 the sum is empty. All derivatives in this row are of finite
order and all coefficients are smooth even when tau=0.

For clarity, choose a fixed polynomial right inverse of Delta_perp.
If F is homogeneous of degree r-2, let I_X mean integration in X with
zero constant term. Then

    P_r F=sum_(q>=0) (-1)^q I_X^(2q+2) partial_Y^(2q)F              (6.2)

is finite, homogeneous of degree r, and Delta_perp P_r F=F.
Indeed the X second derivatives give the sum with I_X^(2q), and
the Y second derivatives give the negative of its terms q>=1.
Only its q=0 term F remains. In particular the inverse acts by a
fixed finite linear map on polynomial coefficients and preserves
flatness of those coefficient functions at s0.

The lower wall shift at degree r is a finite polynomial expression
in lower section coefficients and actual wall Taylor coefficients.
It also preserves flatness of the lower sections. The harmonic
kernel of (6.1) is span{C_r,H_r}. When r is odd, the ray values of
these two harmonics are independent, so the two wall values uniquely
fix both coefficients. When r is positive even, the first wall fixes
the C_r coefficient and leaves a free real smooth coefficient z_r
multiplying H_r; the second wall gives a compatibility of lower
sections. We use this as a decomposition of an ACTUAL tower, so its
already occurring compatibilities are satisfied, not silently assumed
solvable for arbitrary lower data.

More precisely, for each positive even j, W_j has a particular part
determined by W_0,...,W_(j-1), plus z_j H_j. Its next odd section is
a lower-state part plus

    -j z_j[a C_(j+1)+e H_(j+1)].                     (6.3)

The reason is that (6.1) for W_(j+1) involves only sections through
j-1, so a change z_j H_j has a harmonic odd response; its two quadratic
wall shifts give exactly (6.3). Its contribution to the degree j+2
compatibility is

    K_j T_j z_j,   K_j=j(j+2)/(j+1).                 (6.4)

To verify the coefficient for arbitrary j, project against H_(j+2).
The C_j source coefficient of -L0(z_j H_j) is
j(2tau z_j'+tau' z_j), and its projection is multiplied by
(j+2)/(2(j+1)). The cubic wall shifts and (6.3) contribute
j(j+2)delta z_j, while the two quadratic-wall products cancel.
The sum is precisely (6.4). This is the calculation behind (4.6)--(4.7)
with arbitrary j, and entails no division by tau. Hence the actual row
has the triangular form

    K_j T_j z_j+F_j(W_0,...,W_(j-1))=0.              (6.5)

Here F_j is the complete linear lower-state load, obtained by (6.1),
(6.2), both wall substitutions, and the displayed angular projection.
It is a finite combination of derivatives of the lower coefficients
with smooth geometric multipliers. Therefore if all lower coefficients
are flat at s0, so is F_j. No source term has been dropped.

The initial sections W_0,W_1 are zero on the curve arc: both tangent-wall
values kill the degree-zero and degree-one harmonic polynomials.
Suppose now tau has finite order h>=1 and delta has finite order
l<h-1. For a smooth z with least nonzero Taylor coefficient z_m at
degree m, write tau=t^h b0 and delta=t^l d_l, with b0(0)d_l(0)!=0.
The product (j+1)delta z has first nonzero Taylor coefficient
(j+1)d_l(0)z_m at degree l+m. The other terms tau z' and tau'z/2
have Taylor order at least h+m-1, strictly larger; for m=0 the
derivative term has at least this order as well. Thus T_j z cannot
be flat. Equivalently,

    T_j z flat implies z flat                       (6.6)

in this case. If tau is flat and delta has finite order, both terms
containing tau have zero Taylor series and multiplication by delta
is injective on nonzero formal Taylor series. Equation (6.6) remains
valid. This reasoning concerns Taylor series of smooth functions
only; it does not assume their convergence.

Apply (6.5) at j=2. The lower load is flat, so z_2 is flat by (6.6).
Its particular part and the following odd section are flat by their
explicit finite constructions. Repeating for j=4,6,... shows that
EVERY coefficient of EVERY W_r is flat at s0. Consequently the full
boundary jet of v0 is zero, contradicting the accepted finite-order
statement in Section1. This works for any nonzero v0 in V.

We have proved the necessary inequality ord_0(delta)>=h-1 whenever
ord_0(tau)=h is finite, and proved that delta is flat whenever tau
is flat. In the latter case the proof stops: if both are flat,
(6.6) is unavailable and (6.5) by itself supplies no flatness
propagation or pair exclusion.

## 7. Legitimate reduction, exact order, and indicial arithmetic

At a finite zero write tau=t^h b0, with b0 smooth and nonzero after
shrinking I. The conclusion of Section6 and smooth Taylor division
give delta=t^(h-1)d0 with d0 smooth, possibly zero at zero for now.
Equation (1.1) factors as t^(h-1) times

    t b0 A'+[h b0/2+t b0'/2+(n+1)d0]A=0.            (7.1)

All coefficients in (7.1) are smooth. The equation holds for t!=0
by division and at t=0 by continuity. Conversely it implies (1.1)
by multiplication. There is no independent point-supported smooth
solution lost by this reduction.

Put c=d0(0)/b0(0) and

    alpha_n=-h/2-(n+1)c,
    mu(t)=(d0(t)/b0(t)-c)/t,
    M(t)=integral_0^t mu(u)du.                       (7.2)

The numerator of mu is smooth and vanishes at zero, so mu is smooth.
Off zero, (7.1) is

    A'/A=alpha_n/t-b0'/(2b0)-(n+1)mu                (7.3)

whenever A is nonzero. Its full homogeneous solution on each
punctured half is a real constant times

    |t|^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).       (7.4)

This expression solves the linear equation, and scalar regular ODE
uniqueness on each half shows it describes ALL solutions there,
including the zero solution. Since A is a nonzero germ, at least
one side constant is nonzero.

If alpha_n<0, a nonzero side solution is unbounded. If alpha_n>=0
is not an integer, differentiating the power through order
floor(alpha_n)+1 leaves a nonzero power of negative exponent;
the smooth unit cannot cancel its first singular derivative.
It therefore fails to be smooth. Thus a nonzero smooth germ requires
alpha_n to be a nonnegative integer. Its alpha_n-th derivative
at zero matches the two side constants with the sign of t^alpha_n.
A zero constant on one side forces the other to be zero.
Consequently the full smooth homogeneous kernel is one-dimensional:

    A=c_n h_n, h_n=t^alpha_n |b0|^(-1/2)e^(-(n+1)M),               (7.5)

with a single real constant c_n. A nonzero solution has precisely
finite order alpha_n and is nonzero on BOTH punctured halves.
This pays for every division by A in Section5.

If d0(0)=0, alpha_n=-h/2<0. Since a least nonzero section germ exists,
this is impossible. Thus ord_0(delta)=h-1 exactly. Moreover (7.2)
and alpha_n>=0 imply

    lambda=-2d0(0)/b0(0)=(2alpha_n+h)/(n+1)>0.       (7.6)

Reduce this rational number to P/Q. The denominator n+1 is odd,
so Q is odd. Cancellation is by an odd divisor and hence preserves
the parity of the numerator; P has the parity of h. Coprimality
gives Q|(n+1). Conversely, for any even n>=2 with Q|(n+1),
P congruent h modulo2, and P(n+1)/Q>=h, formula (7.5) is a
smooth nonzero homogeneous germ. This is a scalar converse only,
not realization of a physical field or complete tower.

In this notation (7.2) is precisely mu=delta/tau+lambda/(2t).
A local origin is defined by a nonzero section GERM. The proof did
not require A(s0)!=0 and in particular includes alpha_n=0 and
every positive alpha_n. It also does not say that the set of
admissible n is finite: after one admissible n, every n+2Q r,
r a nonnegative integer, is admissible with exponent alpha_n+Pr.

## 8. Full first successor, excess powers, and the necessary residue

Assume Q=1, write its numerator as P, and retain an actual origin n.
Then P>0, P congruent h modulo2, alpha_n>=0, and
alpha_(n+2)=alpha_n+P is also a nonnegative integer. Define w as in
the statement. From (7.5),

    h_n/h_(n+2)=t^(-P)e^(2M)=w,
    w'=2delta w/tau.                                (8.1)

The factor |b0|^(-1/2) in BOTH generators is essential; it cancels
in their ratio but not in either homogeneous equation. All powers
of t here are INTEGER powers, so these are identities on both
sides of zero with one common smooth unit.

Let A=c_n h_n, c_n!=0. Sections3--4 give the complete smooth raw
forcing, with every lower wall, frame, k^2 and odd-response term:

    T_(n+2)z=f_raw,
    f_raw=-Rraw_n[A]/K_(n+2).                        (8.2)

Here z is the actual coefficient of H_(n+2) after the printed
particular choice; it is a smooth real function on I. It was
never set to zero in the actual tower. Section5 and (8.1) imply,
on the two punctured halves,

    (z/h_(n+2))'
       =-c_n*n(n+3)/(n+2)*(w/tau)F_n.               (8.3)

Necessity of a residue condition follows directly from actual
smoothness: with beta=alpha_(n+2),
z/h_(n+2)=t^(-beta) times a smooth function. The derivative of a
finite Laurent-smooth function has zero t^(-1) coefficient. This
does not require any sufficiency theorem for (8.2).

For h>1 there are further, logically separate necessary conditions.
Its undivided left side is t^(h-1) times a smooth function. Thus

    f_raw^(r)(0)=0, 0<=r<h-1.                       (8.4)

Equivalently, write h_(n+2)=t^beta g, where g=|b0|^(-1/2)e^(-(n+3)M)
is a smooth nonzero unit. The function
f_raw/(tau h_(n+2))=t^(-h-beta) f_raw/(b0 g)
cannot have powers t^(-h-beta),...,t^(-beta-2), since the derivative
of t^(-beta) times a smooth function has lowest possible power
t^(-beta-1). Vanishing of these h-1 excess coefficients is
equivalent to (8.4). Even after (8.4), the coefficient at t^-1
must vanish. These are retained conditions on the COMPLETE f_raw.
We neither replace (8.4) by the residue nor claim residue sufficiency.

For the finite geometric evaluation, tau'/tau has pole order at
most1, tau''/tau at most2, and delta/tau has pole order1.
Inspection of the full B,R in the statement gives poles of order
at most2. Hence (w/tau)(d_1-d_2+B) and (w/tau)R have poles at most

    P+h+2.                                         (8.5)

The auxiliary Vaux of (5.1) has pole at most h+1, since its
delta/tau^2 term has that order; w Vaux remains Laurent-smooth
of finite integer pole order. This explicitly treats the
higher-order zero rather than using the simple-zero pole count.

If H=t^-q a with a smooth, finite Taylor expansion of a determines
all negative Laurent coefficients. Increasing q leaves the same
coefficients. Differentiation gives no t^-1 term: an integer power
t^r differentiates to r t^(r-1), whose possible r=0 contribution
is zero. The smooth remainder has no negative powers. Thus every
derivative of a finite Laurent-smooth function has zero residue
in the real definition of the statement.

Now use the COMPLETE pointwise identity (5.2). Equations(5.1),(8.1)
give exact derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)Sder=(w Vaux)'.                           (8.6)

They are valid on both punctured halves; both primitives have
finite integer Laurent orders across zero. Their derivative
residues vanish, but their source contributions have not been
deleted from (8.2). Taking the residue in (5.2) gives

    Res_0[(w/tau)F_n]
       =J_h+[1/(n+1)-1/(n+3)]R_h
       =J_h+2R_h/[(n+1)(n+3)].                      (8.7)

The left side is zero by (8.3), and its prefactor there is nonzero.
This proves the full first-successor NECESSARY condition, including
n=2. No negative-frequency truncation or division by n-2 occurs
in Sections3--5; the C_0 projection was included in (4.3).

A legitimate smooth particular-coordinate change at degree n+2
adds chi H_(n+2), with its entire odd response (4.6). Its raw
load changes by K_(n+2)T_(n+2)chi. After the corresponding division
its change is (chi/h_(n+2))', of zero residue. The added raw source
is also divisible by t^(h-1). Thus both (8.4) and the residue
necessity are invariant under such a coordinate change. A smooth
homogeneous multiple of h_(n+2) remains available whenever a smooth
particular solution exists; subsequent rows may restrict it. The
still higher free H_(n+4) section never enters (8.2).

The fifth-wall contribution provides a concrete nonzero coefficient
in the test, without any physical deformation:

    Res_0[(w/tau)(d_1-d_2)]
       =[t^(P+h-1)] e^(2M)(d_1-d_2)/b0.

The coefficient multiplying (d_1-d_2)^(P+h-1)(0) is exactly
1/[b0(0)(P+h-1)!], which is nonzero. Neither R_h nor the other
terms of J_h involve this fifth-wall derivative. This is only an
identity in the stated actual geometric data, not a construction
of an equal-data pair or a claim that its values are generic.

## 9. Two actual origins, including at a multiple zero

Choose two independent v_1,v_2 in V. Each has a least nonzero
transverse section germ by Section1 and an admissible even origin
by Section7. If their origins differ, label them n<m. If both
start at n, their leading coefficients are c_1 h_n,c_2 h_n with
nonzero REAL constants, on a common small arc around s0.
The field v_2-(c_2/c_1)v_1 is nonzero by independence in the actual
own exterior. Its sections through n are identically zero on that
arc, while finite boundary order at s0 supplies a finite next
origin m>n. Its amplitude again belongs to span_R{h_m}.
This yields two distinct actual origins without assuming either
leading value is nonzero at the distinguished point.

If Q=1, applying (8.7) to both gives

    J_h+2R_h/[(n+1)(n+3)]=0,
    J_h+2R_h/[(m+1)(m+3)]=0.

The two positive denominators differ strictly for n<m. Subtraction
gives R_h=0, and either equation then gives J_h=0. Therefore a
nonzero residue pair excludes the original equal-far-field pair.

Both original sources remain present. On wall1 the first coefficients
are nA and mA_m; on wall2 they are -(-1)^(n/2)nA and
-(-1)^(m/2)mA_m. Real normalizations, actual unit normals, and the
smooth gauge act triangularly in normal order. In particular these
are the two original real phases, not independent prescribed
densities. The amplitudes may vanish at s0 but have finite
tangential orders there; the accepted full finite-jet injection
is exactly what is used.

## 10. Explicit simple-zero specialization and precise boundary of scope

When h=1, lambda=P/Q has positive odd coprime numerator and denominator.
This is the accepted simple-zero arithmetic in the present coordinates.
For Q=1, P is positive odd and

    alpha_n=[P(n+1)-1]/2,
    h_n=t^alpha_n |b0|^(-1/2)e^(-(n+1)M),
    w=t^-P e^(2M), pole bound P+3.

To compare with B01's normalization, put
mu_old=(delta+(P/2)tau')/tau and M_old=int_0^t mu_old.
Then

    mu_old=mu+(P/2)b0'/b0,
    M_old=M+(P/2)log(|b0(t)|/|b0(0)|),
    tau^-P e^(2M_old)=b0(0)^(-P) w.                 (10.1)

The factor is nonzero, including when b0 is negative. The two residue
pairs differ by precisely this common nonzero factor and therefore
give the same vanishing tests on both sides. The old leading generator
tau^alpha_n e^(-(n+1)M_old) is also a nonzero real constant multiple
of (7.5). Thus the claimed simple-zero inclusion is an actual
specialization, not a change in hypotheses.

For h=1, (8.4) is empty. For h>1 its h-1 conditions are not omitted.
No sufficiency of the residue alone is asserted in either the theorem
or its physical consumer. All results are local at the selected zero;
other parts of the closed curve can contain arbitrary zeros or zero
arcs. No periodic inverse from a nowhere-zero loop is carried through
this zero.

The full proved-on-paper chain is: original equal-data pair ->
actual exposed two-wall jets and two independent real phases ->
entire-tower restriction on orders and regular-singular generators ->
complete first-successor residue equations -> contradiction if
(J_h,R_h)!=(0,0). The first arrow not supplied toward a general-CB
proof is that an arbitrary surviving pair has an applicable selected
zero with Q=1 and a nonzero residue pair, or another condition that
excludes the remaining actual two-origin towers. In particular Q>1,
both residues zero, simultaneous flat tau/delta, nonorthogonal
intersections, and the general nested branch are not resolved.

## intuition
Use every even transport row to force the entire boundary jet flat when the twist/cubic orders mismatch, then classify the regular-singular germs. In the integer-gap case the complete first inhomogeneous source has two finite geometric residues; two independent original real phases force two distinct origins and hence both residues vanish. This is a scoped finite-order twist-zero theorem, not general CB uniqueness.
---
fact_id: 5c672a0e2a039ba2
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04]
glossary_introduces: {}
external_refs: []
---

## statement
# Nondegenerate orthogonal-loop exclusion for the original pair

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are
\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,
\qquad Z=\int_0^L\frac w\tau B\,ds,
\qquad K_{\rm new}=4\int_0^L\frac w\tau R\,ds.
\]
They depend on the specified geometry, frame, origin and \(k\), and contain
no unknown physical field.

Here is a finite-row definition of the obstruction in the theorem. It is
given before its evaluation, to fix its normalization independently of
the proposed formula. Let \(n\ge2\) be any even integer. For every integer
\(j\ge0\) define \(H_j,C_j\), and for every positive even integer \(j\)
define \(h_j\), by
\[
H_j=\operatorname{Im}(X+iY)^j,\quad
C_j=\operatorname{Re}(X+iY)^j,\quad r_\perp^2=X^2+Y^2,
\quad h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},
\quad A=h_n.
\]
In particular \(H_0=0,C_0=1\). Put \(\rho=xX+yY\),
\(h=1-\rho\), \(J_{\rm rot}=-Y\partial_X+X\partial_Y\),
\(D=\partial_s-\tau J_{\rm rot}\), and \(\beta=D\rho\).
All operator products act on everything to their right. Define the
homogeneous-degree-preserving, raising-one and raising-two operators
\[
\begin{split}
L_0&=D^2+V_0,\\
L_1&=2\rho D^2+2\beta D+K_c\rho/2+(D\beta)/2,\\
L_2&=3\rho^2D^2+6\rho\beta D+3K_c\rho^2/4
                          +3\rho(D\beta)/2+5\beta^2/4.
\end{split}
\]
Construct homogeneous polynomials \(W_n,W_{n+1},W_{n+2},W_{n+3}\), with
smooth periodic coefficients, by \(W_n=AH_n\) and
\[
\Delta_\perp W_{n+1}=0,\quad
\Delta_\perp W_{n+2}=-L_0W_n,\quad
\Delta_\perp W_{n+3}=-L_0W_{n+1}-L_1W_n.
\]
At each degree impose the full Taylor substitution of both stated wall
graphs to that degree, with all degrees below \(n\) zero. The odd sections
are unique. For the even section fix the representative with no additional
\(H_{n+2}\) summand:
\[
\begin{gathered}
M=n+1,\quad \ell=A'/A=\ell_0-(n+1)\delta/\tau,\quad
C_\tau=2\tau\ell+\tau',\\
p_n=-[\ell'+\ell^2-n^2\tau^2+V_0]/(4M),\quad
q_n=nC_\tau/(4M),\quad B_n=n[v+M ae],\\
W_{n+2}=A\{r_\perp^2(p_nH_n+q_nC_n)+B_nC_{n+2}\}.
\end{gathered}
\]
This construction is well defined: \(A\) solves the first compatibility
equation, as the proof shows. It is a finite polynomial construction; no
infinite formal solution is required.

Let \(r=n+4\), \(\sigma=(-1)^{n/2}\), and
\[
\begin{split}
S_1&=[t^r]\sum_{j=n}^{n+3}W_j(s,t,f_1(s,t)),\\
S_2&=[t^r]\sum_{j=n}^{n+3}W_j(s,-f_2(s,t),t),\\
\mathscr F&=-L_0W_{n+2}-L_1W_{n+1}-L_2W_n,\\
\mathscr P_rQ&=\int_0^{\pi/2}\sin(r\theta)
                           Q(s,\cos\theta,\sin\theta)\,d\theta,\\
\mathscr R_n&=\mathscr P_r\mathscr F+r(S_1-\sigma S_2),\\
c_{n+2,1}&=\frac{(n+2)(n+4)}{n+3}\tau,\qquad
O_n=\int_0^L\frac{\mathscr R_n}{c_{n+2,1}h_{n+2}}\,ds.
\end{split}
\]
Here \([t^r]\) means the degree-\(r\) coefficient of the finite Taylor
substitution. Thus \(O_n\) is defined from the complete PDE row and both
original walls, not from the following identity.

**Theorem.** For every positive even integer \(n\), this obstruction obeys
\[
\boxed{\frac{O_n}{n(n+3)/(n+2)}
          =J_5+Z+\frac{K_{\rm new}}{2(n+1)(n+3)}.}
\]
For each nonzero real projection of an actual common field arising from
\(F_1=F_2\), its first transverse order is a finite positive even integer
\(n\), its leading coefficient is a nonzero real multiple of \(h_n\), and
the entire next forced periodic row requires \(O_n=0\). All homogeneous
constants of that forced row are retained. Two independent real
projections of the original unit-plane field require two distinct such
origins, after a real constant elimination if their initial origins agree.
Consequently a hypothetical equal-far-field pair necessarily satisfies
\[
K_{\rm new}=0,\qquad J_5+Z=0.
\]
In particular, under precisely the geometric hypotheses printed here,
\[
\boxed{(K_{\rm new},J_5+Z)\ne(0,0)\quad\Longrightarrow\quad
                 F_1\not\equiv F_2\text{ on }\mathbb S^2.}
\]
This is exclusion of the stated original pair. It asserts no genericity,
density or nonemptiness of the allowed geometric family, and makes no
claim for the simultaneous-zero case, twist zeros, other intersection
angles, or general uniqueness. Every use of a boundary Taylor polynomial
is finite and one-sided; no analytic wall or convergent normal series is
assumed.

## proof
# Proof of the nondegenerate orthogonal original-pair exclusion

## 1. Verified inputs and the exact orientation

The only mathematical predecessors are facts e134fee5ad2d6fa8 and
2c98210dc59fde04. We use the former's exact orthogonal transport and common
one-sided-jet scope, and the latter's finite boundary order for every real
projection of the actual coefficient-one field. Their native statements
and carrying proofs were read. The higher obstruction proved here is not
a conclusion of either predecessor.

Assume for contradiction that the two complete complex far fields in the
statement agree. Fact 2c98210dc59fde04(4), equivalently the jet entrance of
e134fee5ad2d6fa8, identifies U_1 and U_2 only on E. Near a point of the
exposed transverse curve, the two defining functions for the fluid sides,
together with a coordinate along the curve, give a connected common-fluid
positive quadrant. It meets E by exposure, hence is contained in E. Equality
of all derivatives there and their continuous one-sided limits gives one
common full jet on the curve. The zero traces of the two original fields
give both original wall substitutions of this jet. Naming the jet by a
smooth extension through one wall asserts no PDE through that material.

Here is the conversion to the predecessor, including the orientation and
factorials. Denote its normal coordinates by (u,v), so

    gamma + u nu_1 + v nu_2 = gamma + X e_1 + Y e_2,
    u=Y, v=X.

Its arclength orientation is the same T=nu_1 cross nu_2 as in this theorem.
Its twist, called tau_old here, is
nu_1' dot nu_2=e_2' dot e_1=-tau. Its first graph is
u=f_1(s,v); its second is v=-f_2(s,u). Therefore

    beta_1=6b, beta_2=-6f, beta_1-beta_2=6delta.

For even n and sigma=(-1)^(n/2),

    Im(u+iv)^n=Im(i^n conjugate(X+iY)^n)=-sigma H_n(X,Y).

Thus A=-sigma a_old. Substitution in the predecessor's exact equation
2 tau_old a_old'+tau_old' a_old=(n+1)(beta_1-beta_2)a_old/3
gives precisely

    tau A'+[tau'/2+(n+1)delta]A=0.                    (1.1)

No positive orientation of (T,e_1,e_2) is required for the metric below.
In fact the chosen swapped frame has negative orientation. The fixed
orientation is part of this statement; no extra change-of-frame invariance
is claimed.

Every nonzero real projection of U_1 is a nonzero real multiple of
Im(exp(-i theta)U_1) for some constant theta. It is nonzero in its connected
own exterior: on x=R d its incident term is an oscillatory real sine with
nonzero amplitude, and its scattered term is O(R^-1). Fact
2c98210dc59fde04(1) supplies a nonzero finite full boundary derivative for
every such projection at every original wall point.

Consequently its transverse homogeneous Taylor sections along the loop
cannot all vanish identically. If they did, differentiating them in s
would make the entire one-sided jet zero at every curve point, contrary to
that accepted finite-order statement. There is therefore a least transverse
degree n. The lowest PDE and two tangent-wall values say that this section
is a harmonic homogeneous polynomial vanishing on both axes. It must have
the form A(s)H_n; the constant and degree-one cases are zero, and the second
axis requires n even. Thus n is a positive even integer. Equation (1.1)
holds for this first section by the predecessor, or by the direct
calculation in Section 3 below.

Since tau is nowhere zero, a nonzero solution of (1.1) is alpha h_n for
one nonzero constant alpha. For a real projection alpha is real. The
function h_n in the statement is positive, periodic, and nowhere zero;
periodicity uses psi(L)=0. This proves that this actual origin degree is
constant along the loop, rather than assuming constant order in advance.

## 2. The complete operator on finite jets

The derivatives of Phi are

    Phi_s=h T+tau(Xe_2-Ye_1), Phi_X=e_1, Phi_Y=e_2,
    h=1-rho, rho=xX+yY.

The metric and positive volume density are

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,     h.

Shrink the tube so that h>0. Applying
h^-1 partial_i(h g^(ij) partial_j) gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-1 D h^-1 D
         =Delta_perp-h^-1(x partial_X+y partial_Y)
                          +h^-2 D^2+h^-3 beta D,
    D=partial_s-tau J_rot, beta=D rho=xi_1 X+xi_2 Y,
    D beta=eta_1 X+eta_2 Y.                            (2.1)

In particular D acts on every coefficient to its right, including tau,
h, beta, and the s-dependent amplitudes. For example D h=-beta,
D(h^-2)=2 beta h^-3 and

    D(h^(-1/2))=beta h^(-3/2)/2,
    D^2(h^(-1/2))=(D beta)h^(-3/2)/2+3 beta^2 h^(-5/2)/4.

Set W=h^(1/2)U. Direct product differentiation in (2.1) gives the exact
equation

    [Delta_perp+D(h^-2 D)+k^2+K_c/(4h^2)
                   +(D beta)/(2h^3)+5 beta^2/(4h^4)]W=0.      (2.2)

For the transverse part the first derivatives of W cancel and leave
K_c/(4h^2). For the longitudinal part the two first-derivative terms
combine to 2 beta h^-3 D, and the two beta^2 terms have coefficients
3/4 and 1/2, giving 5/4. These observations verify the potential as well
as the placement of D.

The terms of transverse degree zero, one and two in the operator other
than Delta_perp are exactly L_0,L_1,L_2 in the statement. Terms of degree
at least three cannot act on an origin n to enter degree n+2. The
required finite equations are consequently

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L_0 W_n,
    Delta_perp W_(n+3)=-L_0 W_(n+1)-L_1 W_n,
    Delta_perp W_(n+4)=-L_0 W_(n+2)-L_1 W_(n+1)-L_2 W_n.     (2.3)

All degrees below n vanish. The real positive unit h^(1/2) preserves the
zero substitution on each actual wall and the real span of the physical
components. Equations (2.1)--(2.3) are equalities of finite one-sided jets,
not an asserted convergent expansion of U.

We use H_j,C_j as defined in the statement, r_perp^2=X^2+Y^2, and the rays

    v_1=(1,0), v_2=(0,1), w_1=(0,1), w_2=(-1,0).

Here w_i is the transverse direction used by the corresponding graph;
w_2 is minus the physical normal nu_2 at the curve. For positive integers
j and integers q>=0, polynomial differentiation gives

    J_rot H_j=j C_j, J_rot C_j=-j H_j,
    Delta_perp(r_perp^(2q) H_j)=4q(j+q)r_perp^(2q-2)H_j,
    Delta_perp(r_perp^(2q) C_j)=4q(j+q)r_perp^(2q-2)C_j.       (2.4)

The q=0 right sides are zero. The formulas with C_0 also hold.

## 3. The first two corrections and the first compatibility

First take the normalized A=h_n; a general alpha h_n is restored by
linearity. Let

    M=n+1, N=(n+1)(n+3), ell=A'/A=ell_0-M delta/tau,
    Ctau=2tau ell+tau'=-2M delta,
    F_H=ell'+ell^2-n^2 tau^2, F_C=-n Ctau.

The two degree n+1 wall values fix the harmonic section to be

    W_(n+1)=-n A[a C_(n+1)+e H_(n+1)].                 (3.1)

Indeed its values on v_1,v_2 are -nAa and -sigma nAe, the negatives of
the first wall shifts of A H_n. Since n+1 is odd, C_(n+1) and H_(n+1)
have independent values on the two rays, so there is no free harmonic
coefficient at this degree.

The next PDE has H_n,C_n coefficients -A(F_H+V_0), -A F_C. By (2.4)
its complete solution with the first-wall harmonic value imposed has form

    W_(n+2)=A[r_perp^2(p H_n+q C_n)+B_n C_(n+2)]
                                                     +z(s)H_(n+2),
    p=-(F_H+V_0)/(4M), q=n Ctau/(4M),
    B_n=n[v+M ae].                                    (3.2)

The wall requirements for its two ray values divided respectively by
A and sigma A are

    -nb+nM ae,                 -nf-nM ae.              (3.3)

The polynomial in (3.2) has respective values q+B_n and q-B_n.
Adding (3.3) gives q=-n delta/2; its comparison with n Ctau/(4M) is
exactly (1.1). Subtracting (3.3) gives the displayed B_n. This derives
the first transport directly from the full finite row and pays for the
quadratic-wall terms. If performed before normalizing A, replace A ell
by A' and A(ell'+ell^2) by A''; the resulting equation is (1.1) without
division at a zero of A.

The smooth periodic function z is the actual next resonant coefficient,
and is not set to zero in the full state. In Sections 4--6 we compute the
forcing column by choosing the representative z=0. Its full contribution,
including its response in W_(n+3), will be restored in Section 7.

## 4. Every part of the third correction

For any scalar coefficient u define nabla u=u'+ell u. Introduce

    D_a=nabla a-M tau e,       D_e=nabla e+M tau a,
    U_a=nabla^2 a-M^2 tau^2 a-M(2tau nabla e+tau'e),
    U_e=nabla^2 e-M^2 tau^2 e+M(2tau nabla a+tau'a).       (4.1)

These are the C/H coefficients of D and D^2 acting on
W_(n+1)/(-nA). On the unit normal circle the source
[-L_0 W_(n+1)-L_1W_n]/A has the four coefficients

    S_+C=n(U_a+V_0 a)+y F_H-x F_C+xi_2 ell+n tau xi_1
                                             +(K_c y+eta_2)/4,
    S_+H=n(U_e+V_0 e)-x F_H-y F_C-xi_1 ell+n tau xi_2
                                             -(K_c x+eta_1)/4,
    S_-C=-y F_H-x F_C-xi_2 ell+n tau xi_1
                                             -(K_c y+eta_2)/4,
    S_-H=-x F_H+y F_C-xi_1 ell-n tau xi_2
                                             -(K_c x+eta_1)/4.        (4.2)

The plus modes have frequency n+1 and the minus modes n-1. For example,
XH_n=(H_(n+1)+r_perp^2 H_(n-1))/2 and
YH_n=(r_perp^2 C_(n-1)-C_(n+1))/2; the corresponding formulas for C_n
give all four lines by substitution in L_1. In particular both potential
terms n V_0 a and n V_0 e are present in (4.2).

A particular polynomial for W_(n+3)/A is

    P_3=r_perp^2[S_+C C_(n+1)+S_+H H_(n+1)]/[4(n+2)]
       +r_perp^4[S_-C C_(n-1)+S_-H H_(n-1)]/[8(n+1)].       (4.3)

This follows from (2.4), including at n=2. Put

    A_c=(n^2+3n-1)/3,
    T_1=n[-c+M e b-a p-A_c a^3],
    T_2w=n[-g-M a f-e p-A_c e^3].                         (4.4)

The full degree n+3 wall substitutions require respectively
W_(n+3)(v_1)/A=T_1 and W_(n+3)(v_2)/(sigma A)=T_2w.
For the first of these, the lower shifts are

    W_n:       n c-n(n-1)(n-2)a^3/6,
    W_(n+1):  -nM e b+n^2 M a^3/2,
    W_(n+2):   n a p.

Negating their sum gives T_1, because
(n-1)(n-2)/6-nM/2=-(n^2+3n-1)/3.
For the second wall divided by sigma A, the corresponding three shifts are

    n g-n(n-1)(n-2)e^3/6,
    nM a f+n^2 M e^3/2,
    n e p.

Their negative sum is T_2w. Thus all graph-composition factorials used here
are explicit.

Since n+3 is odd, the complete polynomial is uniquely

    W_(n+3)/A=P_3+[T_1-P_3(v_1)]C_(n+3)
                         +[P_3(v_2)/sigma-T_2w]H_(n+3).       (4.5)

Its two derivatives needed at the next boundary row are

    Z_1=partial_(w_1)W_(n+3)(v_1)/A
                    =S_+H/2-S_-H/(2M)-(n+3)T_2w,
    Z_2=partial_(w_2)W_(n+3)(v_2)/(sigma A)
                    =(n+3)T_1-S_+C/2-S_-C/(2M).             (4.6)

For verification of the multipliers, the plus-mode derivative in (4.3)
and its harmonic correction together multiply by 2(n+2), which cancels
4(n+2) to give 1/2. The minus-mode pair multiplies by 4, leaving
1/[2(n+1)]. On the second ray the sine values of frequencies
n+1,n-1,n+3 are respectively sigma,-sigma,-sigma; inserting those values
in (4.5) gives exactly the two signs in (4.6). All formulas in this section
refer to the z=0 column; there has been no inversion of a periodic
transport equation.

## 5. The complete final PDE row and both wall substitutions

Let r=n+4. Define Sigma=(S_1-sigma S_2)/A for the lower four sections of
the z=0 column, exactly as in the statement. The contribution from each
section is as follows:

| Lower section | Contribution to Sigma |
|---|---|
| W_n | n(d_1-d_2)-n(n-1)(n-2)(a^2b-e^2f)/2 |
| W_(n+1) | -nM(ec+ag)+n^2M(a^2b-e^2f)+n^2M(n-1)ae(a^2+e^2)/6 |
| W_(n+2) | np(b-f)-M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2 |
| W_(n+3) | a Z_1-e Z_2 |

For the first row of this table, the first and third normal derivatives
of H_n at either ray, with the second ray divided by sigma, are n and
-n(n-1)(n-2). The second and fourth are zero. The coefficient of t^r
from its cubic shift is therefore the third derivative times a^2b/2
on wall 1 and e^2f/2 on wall 2. The derivatives of (3.1) give the second
row: its first shift uses c,g, its second uses ab,ef and its third uses
a^3/6,e^3/6. For the third row, the first derivatives of (3.2) divided
by A and sigma A are both np. The second derivatives of its radial
q part are both -M(n-2)q, and those of its C_(n+2) part are
-M(n+2)B_n and +M(n+2)B_n. This yields the printed third row.
The last row uses (4.6). No higher shift can enter degree r.

Collecting the table gives

    Sigma=n(d_1-d_2)+n(n^2+5n-2)(a^2b-e^2f)/2-nM(ec+ag)
       +n^2M(n-1)ae(a^2+e^2)/6+np(b-f)
       -M[(n-2)q(a^2-e^2)+(n+2)B_n(a^2+e^2)]/2
       +aZ_1-eZ_2.                                             (5.1)

The full degree n+2 PDE source is

    mathscr F=-L_0 W_(n+2)-L_1 W_(n+1)-L_2 W_n.             (5.2)

There is no W_(n+3) in this source, since the gauged operator has no term
lowering transverse degree by one. Its nonzero boundary contribution
in (5.1) is nevertheless essential.

For brevity write P=mathscr P_r. When restricting a polynomial to the unit
circle, radial factors are one. Product-to-sum integration gives

    P(H_n)=P(H_(n+2))=P(H_(n-2))=P(C_n)=0,
    P(C_(n+2))=r/[2(n+3)],
    P(C_(n-2))=r/[6(n+1)].                              (5.3)

Here H_0=0 and P(C_0)=1/3 when n=2, agreeing with the last formula.
For a direct check of the two cosine values, use
sin(r theta)cos(j theta)=[sin((r+j)theta)+sin((r-j)theta)]/2;
r-j equals 2 or 6, and r+j is 2 modulo 4. The sine projections vanish
by the same elementary integration of products of distinct even modes.

The following projection table evaluates all factors in L_1,L_2, and
also fixes their signs:

| Polynomial on the unit circle | P of the polynomial |
|---|---|
| rho C_(n+1), rho H_(n+1) | xr/[4(n+3)], -yr/[4(n+3)] |
| beta C_(n+1), beta H_(n+1) | xi_1 r/[4(n+3)], -xi_2 r/[4(n+3)] |
| (D beta) C_(n+1), (D beta) H_(n+1) | eta_1 r/[4(n+3)], -eta_2 r/[4(n+3)] |
| rho^2 H_n | -nr xy/(6N) |
| rho^2 C_n | r(2n+3)(x^2-y^2)/(12N) |
| rho beta H_n | -nr S/(12N) |
| rho beta C_n | r(2n+3)E_aux/(12N) |
| rho(D beta)H_n | -nr T_2/(12N) |
| beta^2 H_n | -nr xi_1 xi_2/(6N) |

For example
rho^2=K_c/2+(x^2-y^2)cos(2theta)/2+xy sin(2theta).
Multiplying by H_n and using (5.3) gives
xy[P(C_(n-2))-P(C_(n+2))]/2=-nr xy/(6N).
Multiplying by C_n gives
(x^2-y^2)[P(C_(n-2))+P(C_(n+2))]/4.
The mixed rows follow by replacing the two factors of rho separately
by beta or D beta; this is a bilinear identity and includes their cross
terms. The first three rows follow directly from multiplying a frequency
n+1 mode by X or Y.

Define the following completely evaluated scalar coefficients:

    Z_op=xU_a-yU_e+xi_1 D_a-xi_2 D_e
                              +[(K_c x+eta_1)a-(K_c y+eta_2)e]/4,
    V_B=(nabla^2+V_0-(n+2)^2 tau^2)B_n,
    G=xy F_H+S ell+(2n+3)tau E_aux+K_cxy/4+T_2/4
                  +5xi_1xi_2/12+(2n+3)Ctau(x^2-y^2)/2.        (5.4)

All p,q terms of L_0 W_(n+2), including their s derivatives, have angular
frequency n and hence zero projection. The remaining C_(n+2) coefficient
is A V_B. The L_1 term follows from the first three rows of the table.
The L_2 terms follow from its last six rows and
D(AH_n)/A=ell H_n-n tau C_n,
D^2(AH_n)/A=F_H H_n+F_C C_n.
In particular the projected 3 rho^2 F_C C_n is present. The result is

    P(mathscr F)/A=-r V_B/[2(n+3)]
                   +nr Z_op/[2(n+3)]+nr G/(2N).          (5.5)

For a homogeneous polynomial Q of degree r, integration by parts gives

    P(Delta_perp Q)=r[Q(v_1)-sigma Q(v_2)].              (5.6)

Indeed its restriction satisfies Delta_perp Q=Q_thetatheta+r^2 Q and
sin(r pi/2)=0, cos(r pi/2)=sigma. The required ray values of W_(n+4)
are -S_1,-S_2. Thus its necessary angular compatibility is
P(mathscr F)+r(S_1-sigma S_2)=0.
This is exactly the residual mathscr R_n in the statement.
Equations (5.1) and (5.5), rather than the target identity, now define

    F_n=Sigma/n-V_B/[2n(n+3)]+Z_op/[2(n+3)]+G/(2N),
    mathscr R_n=n(n+4)A F_n.                            (5.7)

Every quantity on the right of the first line has been evaluated by
(3.2), (4.1)--(4.6), (5.1), and (5.4).

## 6. An all-degree rational identity

We reduce the finite expressions (5.7). Define functions independent of n:

    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    V_aux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
       +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
       +3(ay+ex)/2+(x^2-y^2)/2,
    S_der=tau V_aux'+2delta V_aux.                      (6.1)

With B,R as explicitly defined in the statement, the identity to prove is

    F_n=(d_1-d_2)+n Lcal+B+R/(n+1)+(S_der-R)/(n+3).     (6.2)

Here is a finite polynomial coefficient verification, valid for an
indeterminate n. It supplies an algebra check for all degrees, rather
than substituting finitely many values of n. Write u=delta/tau. In
(3.2), (4.1)--(4.6) and (5.1), (5.4), replace every occurrence of nabla^2 z,
ell and ell'+ell^2 by

    nabla^2 z=z''+2ell z'+(ell'+ell^2)z,
    ell=ell_0-(n+1)u,
    ell'+ell^2=ell_0'+ell_0^2
                   -(n+1)(u'+2ell_0 u)+(n+1)^2u^2,      (6.3)
    Ctau=-2(n+1)delta, q=-n delta/2,
    ell_0'=-tau''/(2tau)+(tau')^2/(2tau^2),
    u'=delta'/tau-delta tau'/tau^2.

Multiply (5.7) minus (d_1-d_2) by N=n^2+4n+3.
The apparent factor 1/n cancels upon inserting B_n=n[v+(n+1)ae]
and the two derivative expressions (4.6). Expanding by (6.3) and
collecting powers gives the following complete coefficient table:

| Power of n | Coefficient in N[F_n-(d_1-d_2)] |
|---|---|
| 3 | delta(a^2-e^2)+tau(aa'-ee') = Lcal |
| 2 | 4Lcal+B |
| 1 | 3Lcal+4B+tau V_aux'+2delta V_aux |
| 0 | 3B+2R+tau V_aux'+2delta V_aux |
| powers above 3 | 0 |

This table is an identity between the explicit scalar expressions already
printed; it entails no PDE assumption beyond the earlier rows. Some
details of the collection, useful for verifying all its derivative and
potential terms, are as follows. The sum of the two simple-pole residues
in (5.7) is S_der. Its second-derivative part is

    (ae)''-(tau'/tau)(ae)'
     +(a''x+a'x'-e''y-e'y')/2-(tau'/tau)(a'x-e'y)/2
     +(b''-f'')/4-(tau'/tau)(b'-f')/4.                  (6.4)

These are exactly tau times the derivatives of the first three terms of
V_aux. The terms involving delta or delta' are
tau times the derivative of
(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2], together with 2delta
times those first four terms. The remaining part is

    3tau(ay+ex)'/2+3delta(ay+ex)
                       +tau(xx'-yy')+delta(x^2-y^2),   (6.5)

which is tau times the derivative plus 2delta times the last two terms
of V_aux. The residue at n=-1 is

    (v/2-ae)[V_0-tau^2+ell_0'+ell_0^2]
      +[-a J(x)+e J(y)]/8
      +3tau(ay'+ex')/4-tau'(ay+ex)/8+G_-/4 = R.        (6.6)

The equality in (6.6) uses
ell_0'+ell_0^2=-tau''/(2tau)+3(tau')^2/(4tau^2).
The other residue is S_der-R. Removing them from (5.7) leaves the
polynomial n Lcal+B. Its fourth-wall-jet terms are 2(ag+ec);
its cubic products are
(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2.
Its remaining derivative, frame and u terms are respectively

    tau(aa'-ee')-a'e'-tau(a'y+e'x),
    -ae tau^2-3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2+v tau^2,
    u^2[-2ae-ax+ey+v+xy/2]+u[-2(ae)'-a'x+e'y+v'].

These are exactly all remaining terms of B. Together (6.3)--(6.6)
and the coefficient table give the explicit polynomial identity

    N[F_n-(d_1-d_2)]
       =Lcal n^3+(4Lcal+B)n^2
           +(3Lcal+4B+S_der)n+(3B+2R+S_der),           (6.7)

which is equivalent to (6.2) by multiplying out its right side.

There is also a short separate check on the full k^2 dependence, where
omitting the potential in (4.2) would change the answer. The k^2 part of
Sigma/n is
k^2[(n-1)ae+v]/[2(n+1)], and that of
-V_B/[2n(n+3)] is -k^2[v+(n+1)ae]/[2(n+3)].
Z_op and G contain no k^2. Their sum is
k^2(v-2ae)/[(n+1)(n+3)], agreeing with 2R/N.
In particular nV_0a and nV_0e in (4.2) contribute +aeV_0 to F_n
through aZ_1-eZ_2. There is no -aeV_0 constant left in B:
its printed term is -ae tau^2.

All divisions in the calculation are by nonzero integers or products of
n, n+1, n+2, n+3 and tau. They are valid at every even n>=2. There is no
division by n-2; at n=2 the factor n-2 in (5.1) is simply zero. The
frequency n-1 is then one, and the occurrence of frequency n-2 is C_0
or H_0, already included in (5.3). The rational identity (6.7) therefore
includes the lowest origin without a limiting convention.

Finally w'=2delta w/tau. Direct product differentiation gives the two
weighted derivative identities

    (w/tau)Lcal=[w(a^2-e^2)/2]',
    (w/tau)S_der=(w V_aux)'.                           (6.8)

Every factor on the right is smooth and periodic because psi(L)=0.
Their integrals over [0,L] vanish.

## 7. The full forced equation, every free constant, and normalization

The previous sections computed the column with normalized A=h_n and z=0.
For a physical real projection A=alpha h_n with alpha a nonzero real
constant, every displayed lower forcing section is multiplied by alpha.
The general even section still contains z(s)H_(n+2).
Its complete degree n+3 response is

    -(n+2)z(s)[a C_(n+3)+e H_(n+3)],                  (7.1)

in addition to alpha times (4.5). This response has zero transverse
Laplacian and is forced by the two quadratic-wall shifts of zH_(n+2).
Both harmonic coefficients in that odd degree are fixed by these wall
values. In particular (7.1) is included when the full row is restored.

For any even j define the scalar operator

    L_j z=j(j+2)/(j+1) [tau z'+(tau'/2+(j+1)delta)z],
    c_(j,1)=j(j+2)tau/(j+1).                          (7.2)

To compute the z contribution to the raw angular residual directly, put
j=n+2. The source -L_0(zH_j) has C_j coefficient
j(2tau z'+tau'z). Its projection against H_(j+2) multiplies this by
(j+2)/[2(j+1)]. Its two complete wall shifts from zH_j and (7.1)
have combined contribution j delta z, multiplied by j+2 in the
boundary residual. The quadratic products cancel between the walls,
as in (3.3). Summing gives exactly (7.2), with no normalization factor
left unaccounted for. The entire equation is therefore

    L_(n+2) z = -alpha n(n+4)h_n F_n.                 (7.3)

This is the complete forced equation, not a homogeneous approximation.
Since L_j h_j=0, its full solution on [0,L] is

    z(s)=h_(n+2)(s)
       [C-alpha*n(n+3)/(n+2)
                    * integral_0^s (w(t)/tau(t))F_n(t) dt],            (7.4)

where C is an arbitrary real constant for a real projection, and an
arbitrary complex constant for complex data. We used

    h_n/h_(n+2)=w,
    c_(n+2,1)*[n(n+3)/(n+2)]=n(n+4)tau.               (7.5)

Thus z is smooth periodic if and only if alpha O_n=0, where the
definition of O_n in the statement and (5.7) give

    O_n=[n(n+3)/(n+2)] integral_0^L (w/tau)F_n ds.     (7.6)

When alpha O_n=0 all values of C remain allowed at this row. Subsequent
rows, which are outside this proof, may constrain C, but cannot be used
to set it to zero here.

For completeness, the degree n+4 unknown is not removed either.
Delta_perp maps the finite-dimensional homogeneous polynomials of degree
n+4 onto those of degree n+2. A polynomial right inverse can be obtained
by integrating twice in X and then finitely correcting with alternating
X antiderivatives of successive even Y derivatives; the last derivative
vanishes because the input is a polynomial. Its kernel is
span{C_(n+4),H_(n+4)}. Condition (5.6) is exactly the compatibility
of its two ray values. When it holds, the C_(n+4) coefficient fixes
the first ray and hence the second, and an arbitrary smooth periodic
coefficient times H_(n+4) remains. That free function has zero Laplacian
and both ray values zero; it cannot affect (7.3). No higher amplitude
enters the row.

A different smooth periodic representative for the section (3.2)
differs by alpha chi(s)H_(n+2), for some real smooth periodic chi in
the real case. Its degree n+3 section changes by the corresponding
response (7.1), and its raw load changes by alpha L_(n+2)chi.
Upon division by c_(n+2,1)h_(n+2), this change is
alpha (chi/h_(n+2))'. It has zero integral. Equivalently the same
actual field is described by replacing z with z-alpha chi.
This proves independence from the legal periodic particular choice.

The use of W=h^(1/2)U also preserves the first unsolved obstruction.
Here is the residual-level argument, so that the real unit is not
silently discarded. The conjugated differential equation is obtained by
applying h^(1/2) to the original equation for h^(-1/2)W. Set r=n+4
and write W_r=U_r+Q, where Q is the homogeneous polynomial of degree r
contributed by lower sections. Denote the source terms in their degree
r-2 PDE equations by mathscr F_W and mathscr F_U, so that the equations
are Delta_perp W_r-mathscr F_W=0 and
Delta_perp U_r-mathscr F_U=0. Multiplication by a unit whose constant
term is one changes that residual only by lower PDE residuals, all
already zero. Hence mathscr F_W=mathscr F_U+Delta_perp Q.
If S_(W,i),S_(U,i) are the corresponding degree-r lower wall shifts,
the identity W=h^(1/2)U on the actual wall and the vanishing lower
wall residuals give S_(W,i)=S_(U,i)-Q(v_i). Thus the change in the
raw angular residual is exactly

    P(Delta_perp Q)-r[Q(v_1)-sigma Q(v_2)]=0

by (5.6). This pays for both the source and boundary changes.
The leading A is unchanged because h^(1/2)=1+O(r_perp);
the next resonant coordinate can undergo only the periodic
particular change just treated. Hence the normalization (7.2)--(7.6)
is also the original-field normalization. No current, phase, or
source is replaced by an unrelated object.

Integrating (6.2) against w/tau, and using (6.8), now proves

    integral_0^L (w/tau)F_n
       =J_5+Z+[1/(n+1)-1/(n+3)] integral_0^L (w/tau)R
       =J_5+Z+K_new/[2(n+1)(n+3)].                    (7.7)

Equations (7.6) and (7.7) prove the stated all-degree evaluation of O_n.
The value on the right has been derived from the full row; it was not
used to define that row.

## 8. Two actual physical origins and the contradiction

Let V=span_R{Re U_1,Im U_1}. Every nonzero real coefficient vector gives
a nonzero field in G_1 by the plane-at-infinity argument in Section 1;
therefore dim_R V=2. Its elements have common two-wall finite jets because
they are real projections of the two original equal fields on E.
Every nonzero element has a finite first degree by the scoped finite-order
input from fact 2c98210dc59fde04. For each such first degree, the lowest
section and (1.1) show that the degree is even and that its leading
real coefficient lies in span_R{h_n}.

Choose two real linearly independent elements v_1,v_2 of V. If their
first degrees differ, label them n<m. If their first degrees coincide
at n, write their leading coefficients alpha_1 h_n and alpha_2 h_n.
The scalar alpha_2/alpha_1 is REAL and independent of s. The field

    v_2-(alpha_2/alpha_1)v_1

is a nonzero element of V, by the independence of v_1,v_2. Its jets
through degree n vanish, so its finite first degree m is strictly
greater than n. It has a leading nonzero real multiple of h_m.
Thus the full actual two-dimensional space always supplies two
different positive even origins. This elimination does not throw away
the later physical phase or replace it by a formal solution.

One may make the same conclusion using one constant complex phase
rotation. The first complex leading coefficient is a constant complex
multiple of the positive h_n. Rotate to make it real. The imaginary
projection has no section at or below n and is still a nonzero original
real projection. Its finite first degree is m>n. Write the first real
and imaginary field coefficients as alpha h_n and beta h_m, with
nonzero real alpha,beta.

The relationship with both complete original sources is explicit.
Let q_j=partial_(nu_j)U_j. On wall 1 its leading coefficients are
n alpha h_n and m beta h_m; on wall 2 they are
-sigma_n n alpha h_n and -sigma_m m beta h_m, where
sigma_l=(-1)^(l/2). Indeed nu_1=e_2 and nu_2=e_1 at the curve, so the
leading derivatives of H_l on the respective rays are l and
-sigma_l l. The actual unit normals, the graph substitutions and the
unit h^(-1/2) are real and triangular in transverse order. They change
only higher coefficients of these source expansions. Thus after the
constant rotation, on the respective complete sources the first
transverse current coefficients are

    [t^(n+m-3)] Im(conjugate(q_1) partial_t q_1)
                      =nm(m-n)alpha beta h_n h_m,
    [t^(n+m-3)] Im(conjugate(q_2) partial_t q_2)
                      =sigma_n sigma_m nm(m-n)alpha beta h_n h_m.   (8.1)

Both are nowhere zero. To check this without suppressing any lower real
term, write q=u+iv. Then Im(conjugate(q)q_t)=u v_t-v u_t.
Its first term is (m-n) times the two leading coefficients, at degree
n+m-3. Every later real coefficient times the leading imaginary one
has larger degree, and the imaginary source has no earlier coefficient.
This is also exactly the two-origin mechanism in
2c98210dc59fde04(4)--(5). All other source coefficients and all other
parts of the two original walls remain present; (8.1) records necessary
coefficients of their full sources, not substitute sources.

Apply (7.3)--(7.7) separately to these two actual real projections.
Both actual next coefficients are periodic, so

    0=J_5+Z+K_new/[2(n+1)(n+3)],
    0=J_5+Z+K_new/[2(m+1)(m+3)].                       (8.2)

The positive integers satisfy n<m, and
(n+1)(n+3)<(m+1)(m+3). Subtracting the two equations in (8.2)
forces K_new=0; either equation then forces J_5+Z=0.
This contradicts the stated nondegeneracy assumption and proves
F_1 is not identically equal to F_2.

The argument proves necessity for actual finite jets and uses the original
unit incident plane to guarantee two independent physical real phases.
It needs no realization or convergence of any infinite formal tower.
It asserts no equality of the fields in a hidden common-fluid component,
no continuation through material, and no exclusion in the simultaneous
zero case. This completes the scoped original-pair theorem.

## intuition
The complete degree n+4 obstruction reduces, after two periodic weighted derivatives vanish, to an affine function of 1/((n+1)(n+3)). Nondegeneracy permits at most one positive even physical origin, whereas the original coefficient-one field has two real independent finite origins.

exec
/bin/bash -lc "rg -n '"'^#|''^fact_id:|''^predecessors:|''^external_refs:|''^## Statement|''^## Proof'"' ../fact_graph/facts/e134fee5ad2d6fa8.md ../fact_graph/facts/2c98210dc59fde04.md ../fact_graph/facts/352e15c5acb74e86.md ../fact_graph/facts/5c672a0e2a039ba2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/5c672a0e2a039ba2.md:2:fact_id: 5c672a0e2a039ba2
../fact_graph/facts/5c672a0e2a039ba2.md:5:predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04]
../fact_graph/facts/5c672a0e2a039ba2.md:7:external_refs: []
../fact_graph/facts/5c672a0e2a039ba2.md:10:## statement
../fact_graph/facts/5c672a0e2a039ba2.md:11:# Nondegenerate orthogonal-loop exclusion for the original pair
../fact_graph/facts/5c672a0e2a039ba2.md:197:## proof
../fact_graph/facts/5c672a0e2a039ba2.md:198:# Proof of the nondegenerate orthogonal original-pair exclusion
../fact_graph/facts/5c672a0e2a039ba2.md:200:## 1. Verified inputs and the exact orientation
../fact_graph/facts/5c672a0e2a039ba2.md:272:## 2. The complete operator on finite jets
../fact_graph/facts/5c672a0e2a039ba2.md:342:## 3. The first two corrections and the first compatibility
../fact_graph/facts/5c672a0e2a039ba2.md:386:## 4. Every part of the third correction
../fact_graph/facts/5c672a0e2a039ba2.md:464:## 5. The complete final PDE row and both wall substitutions
../fact_graph/facts/5c672a0e2a039ba2.md:579:## 6. An all-degree rational identity
../fact_graph/facts/5c672a0e2a039ba2.md:694:## 7. The full forced equation, every free constant, and normalization
../fact_graph/facts/5c672a0e2a039ba2.md:804:## 8. Two actual physical origins and the contradiction
../fact_graph/facts/5c672a0e2a039ba2.md:883:## intuition
../fact_graph/facts/352e15c5acb74e86.md:2:fact_id: 352e15c5acb74e86
../fact_graph/facts/352e15c5acb74e86.md:5:predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 5c672a0e2a039ba2]
../fact_graph/facts/352e15c5acb74e86.md:7:external_refs: []
../fact_graph/facts/352e15c5acb74e86.md:10:## statement
../fact_graph/facts/352e15c5acb74e86.md:11:# Finite-order twist-zero restriction and full first-successor residue exclusion
../fact_graph/facts/352e15c5acb74e86.md:163:## proof
../fact_graph/facts/352e15c5acb74e86.md:164:# Complete proof candidate for finite-order twist zeros
../fact_graph/facts/352e15c5acb74e86.md:179:## 1. Actual jet entrance and a least section germ
../fact_graph/facts/352e15c5acb74e86.md:230:## 2. Exact gauged tube operator
../fact_graph/facts/352e15c5acb74e86.md:284:## 3. All lower sections without division by the leading amplitude
../fact_graph/facts/352e15c5acb74e86.md:361:## 4. The complete smooth raw load and every resonant freedom
../fact_graph/facts/352e15c5acb74e86.md:453:## 5. Pointwise rational reduction on a punctured arc
../fact_graph/facts/352e15c5acb74e86.md:528:## 6. The entire tower and the flatness induction
../fact_graph/facts/352e15c5acb74e86.md:629:## 7. Legitimate reduction, exact order, and indicial arithmetic
../fact_graph/facts/352e15c5acb74e86.md:701:## 8. Full first successor, excess powers, and the necessary residue
../fact_graph/facts/352e15c5acb74e86.md:813:## 9. Two actual origins, including at a multiple zero
../fact_graph/facts/352e15c5acb74e86.md:845:## 10. Explicit simple-zero specialization and precise boundary of scope
../fact_graph/facts/352e15c5acb74e86.md:888:## intuition
../fact_graph/facts/2c98210dc59fde04.md:2:fact_id: 2c98210dc59fde04
../fact_graph/facts/2c98210dc59fde04.md:5:predecessors: [edce6d1507222d53, e134fee5ad2d6fa8]
../fact_graph/facts/2c98210dc59fde04.md:7:external_refs: []
../fact_graph/facts/2c98210dc59fde04.md:10:## statement
../fact_graph/facts/2c98210dc59fde04.md:11:# Complete actual-wall source rank and phase current
../fact_graph/facts/2c98210dc59fde04.md:217:## proof
../fact_graph/facts/2c98210dc59fde04.md:218:# Proof
../fact_graph/facts/2c98210dc59fde04.md:220:## 1. Dependencies, actual domains, and interior continuation
../fact_graph/facts/2c98210dc59fde04.md:293:## 2. Complete finite-boundary-order proof
../fact_graph/facts/2c98210dc59fde04.md:404:## 3. The complete original source jet and compactness
../fact_graph/facts/2c98210dc59fde04.md:451:## 4. First nonzero source current, including critical zeros
../fact_graph/facts/2c98210dc59fde04.md:488:## 5. The actual one-sided fluid current
../fact_graph/facts/2c98210dc59fde04.md:526:## 6. Whole-wall sublevel estimates
../fact_graph/facts/2c98210dc59fde04.md:587:## 7. General exposed curves and the full coefficient tower
../fact_graph/facts/2c98210dc59fde04.md:631:## 8. Forced transport and the conditional periodic consumer
../fact_graph/facts/2c98210dc59fde04.md:685:## 9. The existing orthogonal loop, with both physical phases retained
../fact_graph/facts/2c98210dc59fde04.md:728:## 10. Complete local smooth-wall diagnostic
../fact_graph/facts/2c98210dc59fde04.md:851:## 11. Scope and the remaining consumer
../fact_graph/facts/2c98210dc59fde04.md:877:## intuition
../fact_graph/facts/e134fee5ad2d6fa8.md:2:fact_id: e134fee5ad2d6fa8
../fact_graph/facts/e134fee5ad2d6fa8.md:5:predecessors: []
../fact_graph/facts/e134fee5ad2d6fa8.md:7:external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Lemma 2.5 and Lemma 2.7, printed pp. 105–106; outgoing asymptotics and Rellich uniqueness outside a containing ball. Exact standard statement, FF4 conversion and application in appended PDE source addendum.", "source_location": "literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt lines 700–845; PDF pp.17–19", "url": "https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf"}, {"key": "HunterPDE2", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 2", "cited_for": "Theorem 2.10 and Corollary 2.11, printed pp.24–25; harmonic analyticity and connected-domain continuation, applied to exp(kt) times each real Helmholtz component. Exact statements and applicability in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf", "version": "Author-hosted chapter personally read 2026-10-10; no arXiv identifier; full local PDF archive not claimed"}, {"key": "HunterPDE4", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations, Chapter 4", "cited_for": "Theorems 4.28 and 4.31, printed pp.114,116, with weak formulation (4.34)–(4.35) and boundary argument in Theorem 4.30; H^{r+2} regularity for existing weak solutions and iterative smoothness at each original smooth Dirichlet wall. Exact specialization and nonresonant-free hypothesis check in appended source addendum.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf", "version": "Author-hosted chapter personally read 2026-10-10; two arXiv theorem searches did not ground this exact source; full local PDF archive not claimed"}]
../fact_graph/facts/e134fee5ad2d6fa8.md:10:## statement
../fact_graph/facts/e134fee5ad2d6fa8.md:92:## proof
../fact_graph/facts/e134fee5ad2d6fa8.md:93:# Orthogonal exposed-loop transport: candidate v2
../fact_graph/facts/e134fee5ad2d6fa8.md:99:## Exact scope and proposed result
../fact_graph/facts/e134fee5ad2d6fa8.md:183:## 1. Lawful jets, without a reflected physical field
../fact_graph/facts/e134fee5ad2d6fa8.md:212:## 2. Exact tube Laplacian and the leading two terms
../fact_graph/facts/e134fee5ad2d6fa8.md:267:## 3. The first resonant compatibility equation
../fact_graph/facts/e134fee5ad2d6fa8.md:345:## 4. Closed-loop, torsion-zero, and phase consequences
../fact_graph/facts/e134fee5ad2d6fa8.md:419:## 5. Finite boundary order needed by the application
../fact_graph/facts/e134fee5ad2d6fa8.md:498:## 6. Transfer interpretation and limitations
../fact_graph/facts/e134fee5ad2d6fa8.md:537:## 7. Why the geometric conditions are not angle identities
../fact_graph/facts/e134fee5ad2d6fa8.md:569:## Dependencies and source audit
../fact_graph/facts/e134fee5ad2d6fa8.md:591:# Standard PDE inputs consulted for the X candidates
../fact_graph/facts/e134fee5ad2d6fa8.md:660:## intuition

exec
/bin/bash -lc "rg -n -i -C 3 'do not cite|withdrawn|1610\\.03237' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
168-
169-Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.
170-
171:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
172-
173-Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.
174-

exec
/bin/bash -lc "sed -n '10,92p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
Fix a real number k>0 and a unit vector d in R^3. Put p(x)=exp(ik d dot x).
For j=1,2 let D_j be a nonempty bounded open subset of R^3 with one-sided
embedded C-infinity boundary Gamma_j and connected exterior
G_j=R^3 minus closure(D_j). Let U_j=p+s_j solve (Delta+k^2)U_j=0 in G_j,
with U_j=0 on all of Gamma_j and s_j outgoing. Suppose the complete complex
far fields of s_1 and s_2 agree, using the convention
s_j(r theta)=exp(ikr)F_j(theta)/(4 pi r)+O(r^-2). Let E be the unbounded
connected component of G_1 intersect G_2. Write nu_j for the unit normal
of Gamma_j pointing from its material to G_j.

Suppose C is a smooth embedded closed curve contained in
Gamma_1 intersect Gamma_2 intersect boundary(E), and nu_1 dot nu_2=0 at
every point of C. Let gamma:R/(L Z)->C be its arclength parametrization,
where L>0 is its length and gamma'=nu_1 cross nu_2. Write s for this
parameter, t=gamma', kappa_j=t' dot nu_j and tau=nu_1' dot nu_2, where
a prime denotes differentiation in s along gamma. Use the tube coordinates
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s). For sufficiently small x,y, define
the real smooth periodic graph functions f,g by
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x). At zero they satisfy
f=f_y=g=g_x=0. Define
alpha_1(s)=f_yy(s,0), beta_1(s)=f_yyy(s,0),
alpha_2(s)=g_xx(s,0), beta_2(s)=g_xxx(s,0), and delta=beta_1-beta_2.
All of these coefficients refer to the stated Euclidean tube chart.

The two physical fields have the same full one-sided Taylor jet at C.
Let P_r(s,x,y) be the homogeneous polynomial of degree r in the normal
variables x,y in that jet. This polynomial can be named through a smooth
extension of either field through its own wall; no such extension is
asserted to solve a PDE through material.

Then the following necessary compatibility conditions hold.

(A) On any nonempty connected open arc I of C, and also on C itself, there
is a smallest integer m such that P_m is not identically zero as a section
over I. It is even and m>=2. There is a smooth complex function a on I,
not identically zero, such that P_m(s,x,y)=a(s) Im(x+iy)^m and

    2 tau a' + tau' a = ((m+1)/3) delta a.

The statement allows a to vanish and the pointwise order to increase.

(B) If tau is nowhere zero on C, the m in (A) for the whole loop is the
pointwise transverse order everywhere, a is nowhere zero, and

    integral_0^L delta(s)/tau(s) ds = 0.

For any choice of starting point, the leading coefficient is

    a(s)=a(0) sqrt(|tau(0)|/|tau(s)|)
         exp(((m+1)/6) integral_0^s delta(t)/tau(t) dt).

In particular its complex phase is constant. There exists a constant real
phase vartheta such that the real and imaginary parts of
exp(-i vartheta)U_j have two distinct, constant, even transverse orders
m<n along C; the imaginary part has the larger order. Each leading
coefficient obeys the same displayed transport equation with its own order.
With the wall coordinates above and q_j=partial_(nu_j)U_j, the leading
source coefficients are

    q_1(s,y)=-m(-1)^(m/2) a(s)y^(m-1)+O(y^m),
    q_2(s,x)=m a(s)x^(m-1)+O(x^m).

(C) If s_0 is a simple zero of tau, namely tau(s_0)=0 and tau'(s_0)!=0,
then delta(s_0)/(3 tau'(s_0)) is a positive rational number whose numerator
and denominator, when reduced, are both odd. More precisely, for the
least degree m on a sufficiently small arc around s_0, there is an integer
ell>=0 with

    delta(s_0)/(3 tau'(s_0))=(2 ell+1)/(m+1).

(D) If tau is identically zero on an open arc, delta is identically zero
on that arc.

Thus equal far fields are excluded if an exposed orthogonal loop has
nowhere-zero tau but a nonzero integral in (B), or if it contains a simple
zero violating (C), or a zero-twist open arc violating (D). These are
subclass exclusions only. No conclusion is asserted for a nonorthogonal
loop, or when all the displayed necessary conditions hold. No material
nonresonance, simple spectrum, analytic wall, finite hidden-intersection
geometry, or equality in a bounded common-fluid component is assumed.

## proof

exec
/bin/bash -lc "sed -n '10,217p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Complete actual-wall source rank and phase current

Fix k>0 and d in the unit sphere S^2, and retain the coefficient-one
incident plane p(x)=exp(ik d·x). Let D be a nonempty bounded open subset
of R^3 with complete compact embedded one-sided C-infinity boundary
Gamma and connected own exterior G=R^3\closure(D). Let U=p+s be its
actual sound-soft field: (Delta+k^2)U=0 in G, U=0 on all of Gamma,
and s is outgoing. Use the full complex far-field convention
s(R omega)=exp(ikR)F(omega)/(4 pi R)+O(R^-2), uniformly in omega in S^2.
The solution is locally H^1 up to the wall and therefore smooth there,
as supplied in fact edce6d1507222d53. Put q=partial_nu U, where nu points
from D into G. Every wall derivative below is its actual fluid-side
limit. The material and boundary need not be connected.

Let g be the induced metric on Gamma, nabla_Gamma its Levi-Civita
covariant derivative, and d_Gamma its exterior derivative. Tensor norms
and inner products use g. Define the real one-form and its dual vector
field
    kappa=Im(conjugate(q)d_Gamma q),       K=kappa^sharp.
Area means induced two-dimensional surface measure.

1. At every y in Gamma and for every real theta, the real field
w_theta=Im(exp(-i theta)U) has a nonzero finite full boundary Taylor
derivative. At every y the complex tangential derivatives of q span
C over R. Equivalently, in every smooth wall chart centered at y there
are finite multiindices alpha,beta with
    Im(conjugate(partial^alpha q(y))partial^beta q(y)) != 0.
There are integers N,M>=0 and constants c,c_K>0, depending on this
fixed field and its complete wall, such that
    sum_(j=0)^N |nabla_Gamma^j Im(exp(-i theta)q)(y)|^2 >= c
        for every y in Gamma and theta in R,
    sum_(j=0)^M |nabla_Gamma^j kappa(y)|^2 >= c_K
        for every y in Gamma.
In particular the complete current jet is nonflat at every wall point,
including every critical zero of q.

Here is the first nonzero current term in smooth coordinates z=(z1,z2)
centered at y. Let P_m be the first nonzero homogeneous Taylor term of q,
of degree m>=0. If Omega=Im(conjugate(P_m)dP_m) is nonzero, it is the
first homogeneous term of kappa, of coefficient degree 2m-1. If Omega=0,
one constant phase rotation makes P_m=A_m real and nonzero. The first
nonzero imaginary homogeneous term then has some degree n>m; call it
B_n. The first term of kappa is
    A_m dB_n-B_n dA_m,
of coefficient degree m+n-1, and its contraction with
E_z=z1 partial_z1+z2 partial_z2 is (n-m)A_m B_n != 0.
These are finite Taylor assertions; convergence of wall jets is not
asserted.

2. Put S=d nu on the tangent bundle, H=tr S, and |S|^2=tr(S^2).
For the actual fluid collar x=y+t nu(y), t>=0, let
J=Im(conjugate(U)grad U). Its divergence in G is zero, and
    U(y+t nu)=tq-(H/2)t^2 q
       +(t^3/6)[(H^2+|S|^2-k^2)q-Delta_Gamma q]+O(t^4),
    Im(conjugate(U)d_y U)=t^2 kappa+O(t^3),
    J(y+t nu)·nu(y)=-(t^3/3)div_Gamma K+O(t^4).
The second formula is the tangential covector pulled back to Gamma;
its vector version has first term t^2 K. The remainders are uniform
on compact wall charts with any fixed number of tangential derivatives.
Only t>=0 in actual fluid is involved.

3. There are C,epsilon_0>0 and integers N_0,M_0>=1, depending on U and
the entire Gamma, such that for every real theta and
0<epsilon<=epsilon_0,
    area{y: |Im(exp(-i theta)q(y))|<=epsilon}
        <= C epsilon^(1/N_0),
    area{y: |kappa(y)|<=epsilon}
        <= C epsilon^(1/M_0).
Thus q cannot lie in any fixed real complex line exp(i theta)R on a
positive-area subset of Gamma, and kappa is nonzero almost everywhere.
No constants uniform over a class of geometries or fields are asserted.

4. For the following curve assertions, let D_1,D_2 and U_1,U_2 each
satisfy the one-obstacle hypotheses for this same p. Assume their
complete complex far fields agree. Let E be the unbounded connected
component of G_1 intersect G_2, and let C_curve be a smooth embedded
closed curve contained in Gamma_1 intersect Gamma_2 intersect boundary E
where the two normals are not parallel. Only on E are the fields
identified. Their complete one-sided Cartesian jets agree on C_curve;
there grad U_j=0 and q_j=partial_nu_j U_j=0.

For either original wall choose smooth periodic coordinates (s,r)
near C_curve, with s arclength of period L>0 and r=0 the curve. Define
a_l(s)=partial_r^l q_j(s,0)/l! for integers l>=1. With a prime meaning
d/ds, put
    D_ij=Im(conjugate(a_i)a_j),
    E_ij=Im(conjugate(a_i)a_j').
The exact finite-jet identities, written as formal Taylor series only,
are
    kappa_r ~ sum_(1<=i<j) (j-i)D_ij r^(i+j-1),
    kappa_s ~ sum_(i,j>=1) E_ij r^(i+j),
    D_ij'=E_ij-E_ji,
    d kappa=2 d(Re q_j) wedge d(Im q_j).
Here kappa=kappa_r dr+kappa_s ds on the selected wall.
At every point of C_curve at least one finite mixed s,r derivative
of these current components is nonzero, although kappa itself is zero
on the curve.

If on a connected arc a single constant phase rotation gives
    Re q_j=A(s)r^a+O(r^(a+1)),
    Im q_j=B(s)r^b+O(r^(b+1)),
where 1<=a<b are integers and A,B are smooth real functions with AB
nowhere zero, then
    kappa_r=(b-a)AB r^(a+b-1)+O(r^(a+b)),
    kappa_s=(AB'-BA')r^(a+b)+O(r^(a+b+1)).
All curve remainder assertions hold with fixed tangential derivatives
on compact subarcs.

The exact transport that can be applied to a rigorously derived
amplitude equation is as follows. On a connected interval let
sum_(l=0)^r c_l(s)A^(l)(s)=F(s), with r>=1, smooth real c_l,
c_r nowhere zero, and smooth complex A,F. Set
Y=(A,A',...,A^(r-1))^T, f=e_r F/c_r, and let B be the real companion
matrix whose superdiagonal entries are one and last row is
(-c_0/c_r,...,-c_(r-1)/c_r). The vector e_r is the last coordinate
vector. For W=Im(conjugate(Y)Y^T),
    W'=BW+WB^T+Im(conjugate(f)Y^T+conjugate(Y)f^T).
For two systems Y_i'=B_iY_i+f_i, Y_j'=B_jY_j+f_j with real matrices
and possibly different sizes, M_ij=Im(conjugate(Y_i)Y_j^T) satisfies
    M_ij'=B_iM_ij+M_ijB_j^T
             +Im(conjugate(f_i)Y_j^T+conjugate(Y_i)f_j^T).
If f=0 and Phi(s,s0) is the real fundamental matrix, then
W(s)=Phi(s,s0)W(s0)Phi(s,s0)^T. If f=0 and B is L-periodic, then W(L)=M W(0)M^T,
where M=Phi(L,0). If this solution Y is also L-periodic, then
W(0)=M W(0)M^T. The latter additional hypothesis holds for the
actual smooth periodic amplitudes when this identity is applied
on the closed curve.
For r=2, w=Im(conjugate(A)A') obeys
    w'=-(c_1/c_2)w+Im(conjugate(A)F)/c_2.
These statements do not remove forcing or allow division at a zero
of the top coefficient.

Here is a precise conditional periodic-kernel consumer. On wall 1
let V=span_R{Re U_1,Im U_1}, a two-dimensional real space of actual
fields. For w in V put
a_l[w](s)=partial_r^l(partial_nu_1 w)(s,0)/l!.
Define V_n={w in V: a_l[w] identically zero for 0<=l<n}, n>=1.
Then V_1=V, V_n eventually equals {0}, and
    sum_(n>=1)dim_R(V_n/V_(n+1))=2.
For any index set A of positive integers and any real linear
differential operators L_n with smooth periodic coefficients, suppose
V_n=V_(n+1) for n outside A and
    L_n a_n[w]=0 for every w in V_n, n in A.
With ker_per L_n={a in C-infinity(R/(LZ);R):L_n a=0}, one has
    2 <= sum_(n in A)dim_R ker_per L_n.
Thus a proved upper bound of one would exclude such a pair.
Existence of a family with that upper bound is not asserted; a
leading recurrence by itself supplies no such bound. In particular
a later forced amplitude is not replaced by a homogeneous one.

5. There is the following explicit consequence in the exact additional
scope of fact e134fee5ad2d6fa8(B). Suppose the loop of part 4 is
orthogonal, nu_1·nu_2=0. Orient its parametrization gamma by
gamma'=nu_1 cross nu_2, put tau=nu_1'·nu_2, and assume tau is nowhere
zero on the whole loop. In the exact tube
X(s,x,y)=gamma(s)+x nu_1(s)+y nu_2(s), write the walls as
Gamma_1: x=f(s,y), Gamma_2: y=g(s,x), with
f(s,0)=f_y(s,0)=g(s,0)=g_x(s,0)=0. Define
beta_1=f_yyy(s,0), beta_2=g_xxx(s,0), delta=beta_1-beta_2.

After a single constant phase rotation of both physical fields, their
real and imaginary parts have distinct even transverse orders m<n
and nowhere-zero real leading amplitudes a_m,a_n:
their leading homogeneous normal polynomials are respectively
a_m(s)Im(x+iy)^m and a_n(s)Im(x+iy)^n. The predecessor supplies these
orders and amplitudes, including
    a_l'/a_l=-tau'/(2tau)+(l+1)delta/(6tau), l=m,n.
For wall 2 use r=x and set A=m a_m, B=n a_n. For wall 1 use r=y and set
A=-m(-1)^(m/2)a_m, B=-n(-1)^(n/2)a_n.
On each wall put D_mix=AB. It is nowhere zero on the entire loop and
    D_mix'=[-tau'/tau+(m+n+2)delta/(6tau)]D_mix,
    D_mix(s)=D_mix(0)|tau(0)|/|tau(s)|
       exp((m+n+2)/6 integral_0^s delta/tau),
    kappa_r=(n-m)D_mix r^(m+n-3)+O(r^(m+n-2)),
    kappa_s=(n-m)delta D_mix/(6tau) r^(m+n-2)
                +O(r^(m+n-1)),
    Im(conjugate(partial_r^(m-1)q_j)
                     partial_r^(n-1)q_j)|_(r=0)
        =(m-1)!(n-1)! D_mix != 0.
The current and determinant are unchanged by the constant phase
rotation. Periodicity recovers only the already accepted condition
integral_0^L delta/tau=0. It supplies no further exclusion after that
condition holds, and explicitly retains the later physical phase.

6. The local limitation is real: for every k>0 there are two smooth
transverse local zero walls with accessible straight intersection,
smooth nonanalytic wall germs, and a common actual local-fluid
Helmholtz field U=exp(iks)v(x,y), with v=xy+h and h flat at (0,0),
whose first-wall source in coordinate r=x is
    q(s,r)=exp(iks)Q(r), Q(r)=r+flat(r), Q real smooth.
They satisfy
    Im(conjugate(q_r(s,0))q_sr(s,0))=k,
    kappa_s=k Q(r)^2, kappa_r=0.
The proof supplies the complete functions, the actual local fluid
domains, and both normal source distributions. Each local field has
no analytic full-neighborhood continuation across its edge.
This is a local diagnostic, not a bounded physical scattering pair,
a closed-loop example, or an outgoing source for p.

The theorem concerns the complete original physical source. It proves
neither a source-budget upper inequality nor phase locking of an
actual boundary-control kernel. It does not exclude a general matching
pair or establish general N/X/CB/SC uniqueness. All constants in parts
1 and 3 concern a fixed actual field, and every equality and continuation
is confined to the specified actual fluid domains.

## proof

exec
/bin/bash -lc "sed -n '10,163p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Finite-order twist-zero restriction and full first-successor residue exclusion

Stage11 author stage11b, round02. Execution backend PHAROS.
Status AUTHOR_UNVERIFIED. Classifications NECESSARY_CONSTRAINT and
SCOPED_PAIR_EXCLUSION candidate. No native submission or fact_id.

Fix k>0 and d in the unit sphere S^2 before choosing two obstacles, and
keep the coefficient-one plane p(x)=exp(ik d dot x). For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
solving (Delta+k^2)U_i=0 throughout G_i and U_i=0 on all of Gamma_i,
with outgoing s_i. Use the complete complex far-field convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2).

Let E be the unbounded component of G_1 intersect G_2. Suppose a smooth
embedded closed curve gamma lies in Gamma_1 intersect Gamma_2 intersect
boundary(E) and the material-outward normals satisfy nu_1 dot nu_2=0
along gamma. Give gamma arclength s of period L>0 and orientation
T=gamma'=nu_1 cross nu_2. Set e_1=nu_2, e_2=nu_1. Define the smooth
real functions x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the ACTUAL walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+O(r^6),
    f_2=e r^2+f r^3+g r^4+d_2 r^5+O(r^6).

The coefficients include their Taylor factorial denominators and are
real smooth functions. Here d_1,d_2 are wall coefficients, not obstacles.
All higher actual wall coefficients remain present. Primes mean d/ds.
Put delta=b+f and v=(f-b)/2. For a smooth function u at a selected curve
point s0, ord_0(u) is its least nonzero Taylor order there, or infinity
when its entire Taylor jet is zero. The latter is called flatness.
Use t=s-s0 as signed arclength near s0.

Here are all geometric quantities needed for the residue conclusion.
Set K=x^2+y^2, V0=k^2+K/4 and

    xi1=x'-tau y, xi2=y'+tau x,
    eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
    S=x xi2+y xi1, E0=x xi1-y xi2, T2=x eta2+y eta1.

Where tau is nonzero define

    ell0=-tau'/(2tau),
    Vstar=V0-tau^2-tau''/(2tau)+3(tau')^2/(4tau^2),
    Jop z=z''-2(tau'/tau)z'
             +[K-9tau^2-2tau''/tau+3(tau'/tau)^2]z,
    Gminus=xy(ell0'+ell0^2-tau^2)+S ell0+tau E0
             +Kxy/4+T2/4+5xi1 xi2/12,
    R=(v/2-ae)Vstar+[-a Jop x+e Jop y]/8
        +3tau(ay'+ex')/4-tau'(ay+ex)/8+Gminus/4,
    B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-delta(a^2-e^2)/2
        +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
        -3delta(ay+ex)-delta(x^2-y^2)-tau^2xy/2
        +(delta^2/tau^2)[-2ae-ax+ey+v+xy/2]
        +(delta/tau)[-2(ae)'-a'x+e'y+v']+v tau^2.

If t^q H extends smoothly through zero for some positive integer q,
define the real smooth Laurent residue

    Res_0 H=(t^q H)^(q-1)(0)/(q-1)!.

It is independent of increasing q; no complex analytic extension is
involved.

**Candidate theorem.** Suppose F_1=F_2 on the entire sphere.

1. At any point with tau(s0)=0 of finite order h>=1, one necessarily has

       ord_0(delta)=h-1.

   Write tau=t^h b0(t), delta=t^(h-1)d0(t), with smooth nonvanishing
   b0,d0 at zero. Then lambda=-2d0(0)/b0(0)>0 is rational. Write
   lambda=P/Q in lowest terms, with P,Q positive coprime integers.
   Necessarily Q is odd and P has the same parity as h.

   Every nonzero real projection of the original common field has a
   finite least transverse degree n as a germ along gamma at s0; n is
   even, n>=2, and

       Q divides n+1,
       alpha_n=[P(n+1)/Q-h]/2 is a nonnegative integer.

   In particular these are statements about the section germ; its value
   at s0 is allowed to vanish. Put

       mu=delta/tau+lambda/(2t), M(t)=integral_0^t mu(u)du.

   The removable quotient mu is smooth, and the leading amplitude is
   a nonzero real multiple of the two-sided smooth generator

       h_n(t)=t^alpha_n |b0(t)|^(-1/2)exp(-(n+1)M(t)).

   Each admissible homogeneous kernel has real dimension one. The
   actual two-dimensional real space span_R{Re U_1,Im U_1} yields TWO
   DISTINCT such n after real constant elimination.

2. If tau is flat at s0, then delta must be flat there as well. This
   asserts no further obstruction when both jets are flat, whether
   tau has an isolated flat zero, accumulating zeros, or a zero arc.

3. At a finite-order zero as in part1, suppose the additional geometric
   condition Q=1 holds. Thus P is a positive integer of the same parity
   as h. Set

       w(t)=t^(-P)exp(2M(t)),
       J_h=Res_0 [(w/tau)(d_1-d_2+B)],
       R_h=Res_0 [(w/tau)R].

   Both residues are defined with the common admissible pole bound
   q=P+h+2. Every actual origin n in part1 obeys the FULL first-successor
   necessary compatibility

       J_h+2R_h/[(n+1)(n+3)]=0.

   Consequently J_h=R_h=0. A nonzero pair (J_h,R_h) therefore excludes
   equality of the complete far fields of the stated original pair.

   The successor assertion retains the entire smooth raw forcing and
   its unknown amplitude z at transverse degree n+2, with operator

       T_(n+2)z=tau z'+[tau'/2+(n+3)delta]z.

   For h>1, existence of a smooth z ALSO requires that the complete raw
   right side be divisible by t^(h-1). Equivalently the divided source
   has no excess negative powers before the possible residue. No
   sufficiency of residue vanishing alone is asserted. Every smooth
   homogeneous freedom and all higher sections remain part of the
   actual tower.

For h=1, part1 specializes to the already accepted odd/odd simple-zero
arithmetic, and part3 applies to positive odd P. The proof explicitly
identifies the weight with the earlier simple-zero normalization up to
a nonzero constant. For h>1 the all-tower argument, exact order condition,
and necessary residue exclusion remove the simple-zero hypothesis.

There is no restriction on twist elsewhere on the curve. No claim is
made that an arbitrary original pair has the stated exposed orthogonal
curve, Q=1, or a nonzero residue pair. Other reduced denominators, the
simultaneously zero residues, and simultaneously flat tau/delta are not
excluded by part3. General N/X/CB/SC uniqueness remains open.
Every expansion is a finite one-sided jet in the actual own fluids; no
analytic wall, convergent tower, equality in hidden fluid, physical
source prescription, or Helmholtz extension into material is assumed.

## proof

exec
/bin/bash -lc "sed -n '10,197p' ../fact_graph/facts/5c672a0e2a039ba2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Nondegenerate orthogonal-loop exclusion for the original pair

Fix \(k>0\) and \(d\in\mathbb S^2\), and keep the coefficient-one incident
plane \(p(x)=\exp(ikd\cdot x)\). For \(j=1,2\), let \(D_j\subset\mathbb R^3\)
be a nonempty bounded open obstacle with path-connected material, connected
complete compact embedded one-sided \(C^\infty\) boundary \(\Gamma_j\), and
connected own exterior \(G_j=\mathbb R^3\setminus\overline{D_j}\).
Let \(U_j=p+s_j\) be its actual sound-soft field, locally \(H^1\) up to the
wall, with \((\Delta+k^2)U_j=0\) in \(G_j\), zero trace on all of
\(\Gamma_j\), and outgoing scattered field \(s_j\). Write its complete
complex far field in the convention
\[
s_j(R\omega)=\frac{e^{ikR}}{4\pi R}F_j(\omega)+O(R^{-2}),
\qquad \omega\in\mathbb S^2.
\]
Let \(E\) denote the unbounded connected component of \(G_1\cap G_2\), and
let \(\nu_j\) point from material into the own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(\gamma\) on which \(\nu_1\cdot\nu_2=0\). Fix an origin on
this curve and its arclength parameter \(s\in\mathbb R/(L\mathbb Z)\), with
\(L>0\), oriented by \(T=\gamma'=\nu_1\times\nu_2\). Put
\(e_1=\nu_2\), \(e_2=\nu_1\). Define real smooth periodic functions
\(x,y,\tau\) by
\[
T'=xe_1+ye_2,\qquad e_1'=-xT+\tau e_2,
\qquad e_2'=-yT-\tau e_1.
\]
Here \(x,y\) are curvature components. Assume \(\tau(s)\ne0\) everywhere.
In the tube
\[
\Phi(s,X,Y)=\gamma(s)+Xe_1(s)+Ye_2(s),
\]
use the actual original wall graphs
\[
\Gamma_1:(X,Y)=(t,f_1(s,t)),\qquad
\Gamma_2:(X,Y)=(-f_2(s,t),t),
\]
where
\[
\begin{split}
f_1&=a t^2+b t^3+c t^4+d_1t^5+O(t^6),\\
f_2&=e t^2+f t^3+g t^4+d_2t^5+O(t^6).
\end{split}
\]
The letters \(a,b,c,d_1,e,f,g,d_2\) denote smooth real periodic Taylor
coefficients, with their factorial denominators included. In particular
\(d_1,d_2\) here are functions, not the obstacles. All higher actual wall
coefficients are retained. A prime below always means \(d/ds\).

Define
\[
\begin{gathered}
\delta=b+f,\quad v=(f-b)/2,\quad
\psi(s)=\int_0^s\delta(t)/\tau(t)\,dt,\quad w=e^{2\psi},
\qquad \psi(L)=0,\\
K_c=x^2+y^2,\quad V_0=k^2+K_c/4,\quad
\ell_0=-\tau'/(2\tau),\\
\xi_1=x'-\tau y,\quad \xi_2=y'+\tau x,\quad
\eta_1=\xi_1'-\tau\xi_2,\quad \eta_2=\xi_2'+\tau\xi_1,\\
S=x\xi_2+y\xi_1,\quad E_{\rm aux}=x\xi_1-y\xi_2,
\quad T_2=x\eta_2+y\eta_1.
\end{gathered}
\]
Thus \(w\) is positive and periodic. The scalar \(E_{\rm aux}\) is distinct
from the common exterior \(E\). For a smooth real function \(z\), set
\[
\begin{split}
V_*&=V_0-\tau^2-\frac{\tau''}{2\tau}
                         +\frac{3(\tau')^2}{4\tau^2},\\
\mathcal J z&=z''-2\frac{\tau'}\tau z'
 +\left[K_c-9\tau^2-2\frac{\tau''}\tau
                      +3\left(\frac{\tau'}\tau\right)^2\right]z,\\
G_-&=xy(\ell_0'+\ell_0^2-\tau^2)+S\ell_0+\tau E_{\rm aux}
                      +K_cxy/4+T_2/4+5\xi_1\xi_2/12,\\
R&=(v/2-ae)V_*+[-a\mathcal Jx+e\mathcal Jy]/8
             +3\tau(ay'+ex')/4-\tau'(ay+ex)/8+G_-/4,\\
B&=2(ag+ec)+(-2ae+3v)(a^2+e^2)-\delta(a^2-e^2)/2
       +\tau(aa'-ee')-ae\tau^2-a'e'-\tau(a'y+e'x)\\
 &\quad-3\delta(ay+ex)-\delta(x^2-y^2)-\tau^2xy/2\\
 &\quad+\frac{\delta^2}{\tau^2}[-2ae-ax+ey+v+xy/2]
       +\frac\delta\tau[-2(ae)'-a'x+e'y+v']+v\tau^2.
\end{split}
\]
The three real geometric scalars to be used are
\[
J_5=\int_0^L\frac w\tau(d_1-d_2)\,ds,
\qquad Z=\int_0^L\frac w\tau B\,ds,
\qquad K_{\rm new}=4\int_0^L\frac w\tau R\,ds.
\]
They depend on the specified geometry, frame, origin and \(k\), and contain
no unknown physical field.

Here is a finite-row definition of the obstruction in the theorem. It is
given before its evaluation, to fix its normalization independently of
the proposed formula. Let \(n\ge2\) be any even integer. For every integer
\(j\ge0\) define \(H_j,C_j\), and for every positive even integer \(j\)
define \(h_j\), by
\[
H_j=\operatorname{Im}(X+iY)^j,\quad
C_j=\operatorname{Re}(X+iY)^j,\quad r_\perp^2=X^2+Y^2,
\quad h_j=\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}e^{-(j+1)\psi(s)},
\quad A=h_n.
\]
In particular \(H_0=0,C_0=1\). Put \(\rho=xX+yY\),
\(h=1-\rho\), \(J_{\rm rot}=-Y\partial_X+X\partial_Y\),
\(D=\partial_s-\tau J_{\rm rot}\), and \(\beta=D\rho\).
All operator products act on everything to their right. Define the
homogeneous-degree-preserving, raising-one and raising-two operators
\[
\begin{split}
L_0&=D^2+V_0,\\
L_1&=2\rho D^2+2\beta D+K_c\rho/2+(D\beta)/2,\\
L_2&=3\rho^2D^2+6\rho\beta D+3K_c\rho^2/4
                          +3\rho(D\beta)/2+5\beta^2/4.
\end{split}
\]
Construct homogeneous polynomials \(W_n,W_{n+1},W_{n+2},W_{n+3}\), with
smooth periodic coefficients, by \(W_n=AH_n\) and
\[
\Delta_\perp W_{n+1}=0,\quad
\Delta_\perp W_{n+2}=-L_0W_n,\quad
\Delta_\perp W_{n+3}=-L_0W_{n+1}-L_1W_n.
\]
At each degree impose the full Taylor substitution of both stated wall
graphs to that degree, with all degrees below \(n\) zero. The odd sections
are unique. For the even section fix the representative with no additional
\(H_{n+2}\) summand:
\[
\begin{gathered}
M=n+1,\quad \ell=A'/A=\ell_0-(n+1)\delta/\tau,\quad
C_\tau=2\tau\ell+\tau',\\
p_n=-[\ell'+\ell^2-n^2\tau^2+V_0]/(4M),\quad
q_n=nC_\tau/(4M),\quad B_n=n[v+M ae],\\
W_{n+2}=A\{r_\perp^2(p_nH_n+q_nC_n)+B_nC_{n+2}\}.
\end{gathered}
\]
This construction is well defined: \(A\) solves the first compatibility
equation, as the proof shows. It is a finite polynomial construction; no
infinite formal solution is required.

Let \(r=n+4\), \(\sigma=(-1)^{n/2}\), and
\[
\begin{split}
S_1&=[t^r]\sum_{j=n}^{n+3}W_j(s,t,f_1(s,t)),\\
S_2&=[t^r]\sum_{j=n}^{n+3}W_j(s,-f_2(s,t),t),\\
\mathscr F&=-L_0W_{n+2}-L_1W_{n+1}-L_2W_n,\\
\mathscr P_rQ&=\int_0^{\pi/2}\sin(r\theta)
                           Q(s,\cos\theta,\sin\theta)\,d\theta,\\
\mathscr R_n&=\mathscr P_r\mathscr F+r(S_1-\sigma S_2),\\
c_{n+2,1}&=\frac{(n+2)(n+4)}{n+3}\tau,\qquad
O_n=\int_0^L\frac{\mathscr R_n}{c_{n+2,1}h_{n+2}}\,ds.
\end{split}
\]
Here \([t^r]\) means the degree-\(r\) coefficient of the finite Taylor
substitution. Thus \(O_n\) is defined from the complete PDE row and both
original walls, not from the following identity.

**Theorem.** For every positive even integer \(n\), this obstruction obeys
\[
\boxed{\frac{O_n}{n(n+3)/(n+2)}
          =J_5+Z+\frac{K_{\rm new}}{2(n+1)(n+3)}.}
\]
For each nonzero real projection of an actual common field arising from
\(F_1=F_2\), its first transverse order is a finite positive even integer
\(n\), its leading coefficient is a nonzero real multiple of \(h_n\), and
the entire next forced periodic row requires \(O_n=0\). All homogeneous
constants of that forced row are retained. Two independent real
projections of the original unit-plane field require two distinct such
origins, after a real constant elimination if their initial origins agree.
Consequently a hypothetical equal-far-field pair necessarily satisfies
\[
K_{\rm new}=0,\qquad J_5+Z=0.
\]
In particular, under precisely the geometric hypotheses printed here,
\[
\boxed{(K_{\rm new},J_5+Z)\ne(0,0)\quad\Longrightarrow\quad
                 F_1\not\equiv F_2\text{ on }\mathbb S^2.}
\]
This is exclusion of the stated original pair. It asserts no genericity,
density or nonemptiness of the allowed geometric family, and makes no
claim for the simultaneous-zero case, twist zeros, other intersection
angles, or general uniqueness. Every use of a boundary Taylor polynomial
is finite and one-sided; no analytic wall or convergent normal series is
assumed.

## proof

codex
The four cited fact statements match the uses made of them: common exposed jets, finite boundary order for both real phases, and flatness of the cubic mismatch at a flat twist point. I found no unproven residual-narrowing premise in those statements. I’m now checking the successor calculation and its free harmonic terms.

exec
/bin/bash -lc "sed -n '179,284p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. Actual jet entrance and a least section germ

Assume equality of the complete complex far fields. Facts
e134fee5ad2d6fa8 and 2c98210dc59fde04(4) identify U_1 and U_2 on E.
At every exposed transverse point the two fluid defining functions
and a curve coordinate form a smooth chart with a connected positive
quadrant. Exposure makes this quadrant meet E, so it lies in E.
Equality of all interior derivatives and their continuous own-fluid
limits gives a common full one-sided jet on the curve. Both original
wall traces may be substituted into it. A smooth extension can name
coefficients of this jet, but is not asserted to satisfy any PDE in
material. No bounded common-fluid component is used.

Let V=span_R{Re U_1,Im U_1}. A nontrivial real combination is a nonzero
constant multiple of Im(exp(-i theta)U_1). On the ray R d its incident
part is a sine of nonzero amplitude and the scattered part is O(R^-1).
The combination is therefore not the zero field. Thus dim_R V=2.
Fact 2c98210dc59fde04(1) states that every nonzero element of V has a
nonzero finite full boundary derivative at each original wall point.

For v0 in V, let W_r be the degree-r normal Taylor section of the real
gauged field defined in Section2. If every coefficient of every W_r
were flat in s at s0, every mixed tangential/normal derivative would
vanish there. The coordinate diffeomorphism and the nonzero smooth
gauge unit would make the whole boundary jet of v0 zero, contradicting
that fact. Consequently, for nonzero v0 some section has a nonzero
germ at s0. Let n be the least degree with a nonzero germ. Finitely
many lower section germs are zero, so on one sufficiently small arc
I about s0 all sections below n vanish identically. The section W_n
need not have a nonzero value at s0.

The lowest PDE is Delta_perp W_n=0, and its two tangent-wall values
are zero. Write C_r=Re(X+iY)^r and H_r=Im(X+iY)^r, with C_0=1,H_0=0.
For r>=1 these span the real degree-r harmonic polynomials; the
degree-zero case is the constants. The first ray eliminates C_n,
and the second eliminates H_n unless n is even. Constants and linear
polynomials cannot survive both rays. Thus n>=2 is even and
W_n=A(s)H_n, where A is a nonzero smooth germ.

In the predecessor e134fee5ad2d6fa8 the normal coordinates are u=Y,v=X,
its twist is tau_old=-tau, and its cubic derivatives are beta_1=6b,
beta_2=-6f. For sigma=(-1)^(n/2), Im(u+iv)^n=-sigma H_n.
Its undivided equation, or Section3 below, therefore gives

    T_n A=tau A'+[tau'/2+(n+1)delta]A=0.              (1.1)

Only this undivided identity is used before the zero geometry has been
analyzed. In particular nonflatness of A is not assumed. Section6 uses
the ENTIRE tower to rule out irregular cases in which individual
homogeneous amplitudes could indeed be flat.

## 2. Exact gauged tube operator

Put rho=xX+yY, h=1-rho, r2=X^2+Y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot, and
beta=D rho=xi1 X+xi2 Y, so D beta=eta1 X+eta2 Y.
In a sufficiently small tube h>0. The metric is

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,

with volume density h. Inverse-metric substitution gives

    Delta=Delta_perp-h^-1(x partial_X+y partial_Y)
                       +h^-2 D^2+h^-3 beta D.

For the actual jet set W=h^(1/2)v0. Differentiating the real smooth unit
and using D h=-beta yields the exact conjugated equation

    [Delta_perp+D(h^-2 D)+k^2+K/(4h^2)
             +(D beta)/(2h^3)+5beta^2/(4h^4)]W=0.       (2.1)

For example D(h^-1/2)=beta h^-3/2/2 and
D^2(h^-1/2)=(D beta)h^-3/2/2+3beta^2 h^-5/2/4. The transverse
first-order terms cancel, leaving K/(4h^2), and the longitudinal
first-order terms sum to 2beta h^-3 D. These give every term of (2.1).
The terms of relative normal degree 0,1,2 outside Delta_perp are

    L0=D^2+V0,
    L1=2rho D^2+2beta D+K rho/2+(D beta)/2,
    L2=3rho^2 D^2+6rho beta D+3K rho^2/4
                                  +3rho(D beta)/2+5beta^2/4.          (2.2)

All products act on everything to the right. Higher operator degrees
cannot reach normal degree n+2 from a field starting at n. Thus the
complete rows needed are

    W_n=A H_n,
    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-L0 W_n,
    Delta_perp W_(n+3)=-L0 W_(n+1)-L1 W_n,
    Delta_perp W_(n+4)=-L0 W_(n+2)-L1 W_(n+1)-L2 W_n.    (2.3)

The factor h^(1/2) preserves both zero wall substitutions and the first
nonzero degree. No division by tau or A has occurred in this section.

Write v1=(1,0),v2=(0,1),w1=(0,1),w2=(-1,0). For all integers j>=0,
H_j=Im(X+iY)^j,C_j=Re(X+iY)^j, with H_0=0,C_0=1. The polynomial
identities used are Jrot H_j=j C_j, Jrot C_j=-j H_j, and

    Delta_perp(r2^q H_j)=4q(j+q)r2^(q-1)H_j,
    Delta_perp(r2^q C_j)=4q(j+q)r2^(q-1)C_j.             (2.4)

The q=0 right sides are zero. These are differentiation identities,
also at j=0.

## 3. All lower sections without division by the leading amplitude

exec
/bin/bash -lc "sed -n '528,629p' ../fact_graph/facts/352e15c5acb74e86.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 6. The entire tower and the flatness induction

This section treats all normal degrees, not a truncation at the first
row. Let Q_a be the normal-degree-a term of the exact operator (2.1)
outside Delta_perp, for every a>=0. Thus Q_0=L0,Q_1=L1,Q_2=L2.
Each Q_a is a finite smooth differential operator in s preserving
normal degree apart from its indicated increase a. The row for a
homogeneous section of degree r is

    Delta_perp W_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a).    (6.1)

For r<2 the sum is empty. All derivatives in this row are of finite
order and all coefficients are smooth even when tau=0.

For clarity, choose a fixed polynomial right inverse of Delta_perp.
If F is homogeneous of degree r-2, let I_X mean integration in X with
zero constant term. Then

    P_r F=sum_(q>=0) (-1)^q I_X^(2q+2) partial_Y^(2q)F              (6.2)

is finite, homogeneous of degree r, and Delta_perp P_r F=F.
Indeed the X second derivatives give the sum with I_X^(2q), and
the Y second derivatives give the negative of its terms q>=1.
Only its q=0 term F remains. In particular the inverse acts by a
fixed finite linear map on polynomial coefficients and preserves
flatness of those coefficient functions at s0.

The lower wall shift at degree r is a finite polynomial expression
in lower section coefficients and actual wall Taylor coefficients.
It also preserves flatness of the lower sections. The harmonic
kernel of (6.1) is span{C_r,H_r}. When r is odd, the ray values of
these two harmonics are independent, so the two wall values uniquely
fix both coefficients. When r is positive even, the first wall fixes
the C_r coefficient and leaves a free real smooth coefficient z_r
multiplying H_r; the second wall gives a compatibility of lower
sections. We use this as a decomposition of an ACTUAL tower, so its
already occurring compatibilities are satisfied, not silently assumed
solvable for arbitrary lower data.

More precisely, for each positive even j, W_j has a particular part
determined by W_0,...,W_(j-1), plus z_j H_j. Its next odd section is
a lower-state part plus

    -j z_j[a C_(j+1)+e H_(j+1)].                     (6.3)

The reason is that (6.1) for W_(j+1) involves only sections through
j-1, so a change z_j H_j has a harmonic odd response; its two quadratic
wall shifts give exactly (6.3). Its contribution to the degree j+2
compatibility is

    K_j T_j z_j,   K_j=j(j+2)/(j+1).                 (6.4)

To verify the coefficient for arbitrary j, project against H_(j+2).
The C_j source coefficient of -L0(z_j H_j) is
j(2tau z_j'+tau' z_j), and its projection is multiplied by
(j+2)/(2(j+1)). The cubic wall shifts and (6.3) contribute
j(j+2)delta z_j, while the two quadratic-wall products cancel.
The sum is precisely (6.4). This is the calculation behind (4.6)--(4.7)
with arbitrary j, and entails no division by tau. Hence the actual row
has the triangular form

    K_j T_j z_j+F_j(W_0,...,W_(j-1))=0.              (6.5)

Here F_j is the complete linear lower-state load, obtained by (6.1),
(6.2), both wall substitutions, and the displayed angular projection.
It is a finite combination of derivatives of the lower coefficients
with smooth geometric multipliers. Therefore if all lower coefficients
are flat at s0, so is F_j. No source term has been dropped.

The initial sections W_0,W_1 are zero on the curve arc: both tangent-wall
values kill the degree-zero and degree-one harmonic polynomials.
Suppose now tau has finite order h>=1 and delta has finite order
l<h-1. For a smooth z with least nonzero Taylor coefficient z_m at
degree m, write tau=t^h b0 and delta=t^l d_l, with b0(0)d_l(0)!=0.
The product (j+1)delta z has first nonzero Taylor coefficient
(j+1)d_l(0)z_m at degree l+m. The other terms tau z' and tau'z/2
have Taylor order at least h+m-1, strictly larger; for m=0 the
derivative term has at least this order as well. Thus T_j z cannot
be flat. Equivalently,

    T_j z flat implies z flat                       (6.6)

in this case. If tau is flat and delta has finite order, both terms
containing tau have zero Taylor series and multiplication by delta
is injective on nonzero formal Taylor series. Equation (6.6) remains
valid. This reasoning concerns Taylor series of smooth functions
only; it does not assume their convergence.

Apply (6.5) at j=2. The lower load is flat, so z_2 is flat by (6.6).
Its particular part and the following odd section are flat by their
explicit finite constructions. Repeating for j=4,6,... shows that
EVERY coefficient of EVERY W_r is flat at s0. Consequently the full
boundary jet of v0 is zero, contradicting the accepted finite-order
statement in Section1. This works for any nonzero v0 in V.

We have proved the necessary inequality ord_0(delta)>=h-1 whenever
ord_0(tau)=h is finite, and proved that delta is flat whenever tau
is flat. In the latter case the proof stops: if both are flat,
(6.6) is unavailable and (6.5) by itself supplies no flatness
propagation or pair exclusion.

## 7. Legitimate reduction, exact order, and indicial arithmetic

exec
/bin/bash -lc "sed -n '220,404p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. Dependencies, actual domains, and interior continuation

The predecessors are edce6d1507222d53 and e134fee5ad2d6fa8.
The first supplies smoothness up to the complete original smooth wall
and the actual outgoing/source convention under precisely the
one-obstacle hypotheses here; its proof Section 0 was read.
The second is used only for the orthogonal, nowhere-zero-twist
consequence in Section 9 of this proof, with all its hypotheses retained.
Its full statement and carrying physical-phase consequence were read.

The finite-boundary-order argument below is reproduced and checked
in full. It is not imported by enlarging the planar-third-angle
statement of f240adcc527d81d1. Its proof Section 1 and the historical
C044 proof contain this argument, but here the argument itself is part
of the submission. The open-patch constant-phase obstruction already
appears in ccec61f8b1a236b2; the present conclusion concerns finite jets
at every point and the resulting complete current and area estimates.
No unverified general-curve recurrence is a premise.

For completeness, the interior continuation and common-exterior
identification used here have direct constant-coefficient proofs.
For a smooth Helmholtz solution u in a ball, Green's formula with
Phi_k(z)=exp(ik|z|)/(4pi|z|), satisfying
(Delta+k^2)Phi_k=-delta_0, gives its values on a smaller ball as
integrals over the larger sphere of u and its normal derivative
against Phi_k and its normal derivative. The kernels are separated
from their singularities. At an interior point their square-root,
reciprocal and exponential power series converge in a complex
neighborhood uniformly in the sphere variable. Termwise integration
therefore yields a convergent power series for u. This proves interior
real analyticity. The set of points where the entire jet of an
analytic solution is zero is relatively closed by continuity of
each derivative and relatively open by Taylor convergence. In a
connected domain an open zero set consequently propagates throughout.

For the common-exterior identification, the complete original-source
formula in edce6d1507222d53(1) gives
 s_j(x)=-integral_(Gamma_j)Phi_k(x-y)q_j(y)dS_y.
It applies separately in each actual G_j, and in particular outside
one ball containing both original walls. Thus v=s_1-s_2 is a signed
sum of two fixed compact-source integrals there. The smooth densities
and compact surfaces justify all derivatives of these separated kernels.

In this compact-source representation put x=R omega and t=1/R.
Since
 |R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
the kernels, after factoring exp(ikR)/R, have genuinely convergent
power series in t near zero, uniformly in omega and y and with all
fixed angular derivatives. The apparent quotient
[sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity.
Thus
 v(R omega)=exp(ikR)sum_(h>=0)R^(-h-1)b_h(omega),
where b_0=F_v/(4pi). Substitution in the polar Helmholtz equation gives
 2ik(h+1)b_(h+1)=[Delta_(S^2)+h(h+1)]b_h.
Here Delta_(S^2) is the unit-sphere Laplace-Beltrami operator. If F_v=0, induction makes every b_h zero.
Convergence gives v=0 outside a sphere, and interior continuation
propagates this only through its connected domain. Applied to s_1-s_2,
this proves U_1=U_2 in the unbounded common component E. No regularity
or connectedness of the entire boundary of E is needed.

For every real theta the field
 w_theta=Im(exp(-i theta)U)
is a smooth real solution with zero Dirichlet wall trace. It is not
zero in G: along x=R d it equals
 sin(kR-theta)+O(R^-1),
which tends to one along R=(theta+pi/2+2pi h)/k as integers h tend to
infinity. If it vanished on an interior open set, the preceding
continuation argument would make it zero in connected G, a contradiction.
The same reasoning applies to every nontrivial real linear combination
of Re U and Im U, since it is a nonzero constant multiple of some w_theta.
It also proves their real linear independence. These components of the
one fixed physical field do not introduce a second incident measurement.

## 2. Complete finite-boundary-order proof

We first prove the following local harmonic assertion in dimension b.
Let Omega be the side x_b>f(x') near zero, where f is real smooth,
f(0)=Df(0)=0 and the operator norm of D^2 f is at most M_f.
Let v be real harmonic in Omega, smooth to and zero on its graph,
and nonzero on every interior open subset. Then its full jet at zero
is nonzero. All radii below are chosen so that the balls remain in
this graph chart; no artificial chart boundary enters an integral.

For an interior center y and radius t put X=x-y, w=t^2-|X|^2, and
integrate over Omega intersect B_t(y):
 H_y(t)=integral v^2 w,
 I_y(t)=integral |grad v|^2 w^2,
 J_y(t)=integral (X·grad v)^2 w.
The quantities are nonnegative and H_y(t)>0. The graph trace of v
and the vanishing spherical weight eliminate the corresponding
boundary terms. Integrating div(v grad v w^2) gives
 I_y=4 integral v(X·grad v)w.                            (2.1)
Integrating div(X v^2 w) and differentiating H_y gives
 t H_y'=(b+2)H_y+I_y/2.                                (2.2)
Indeed div(X v^2 w) integrates to zero and its integral is
 (b+2)H_y+2 integral v(X·grad v)w
                 -2t^2 integral v^2,
while H_y'=2t integral v^2.

Let nu_Omega be the outward normal of the graph side. The product
rule and Delta v=0 give
 div(|grad v|^2 X-2(X·grad v)grad v)=(b-2)|grad v|^2.
On the graph grad v=(partial_nuOmega v)nu_Omega, so this vector's
outward flux is -(X·nu_Omega)|grad v|^2. Integrating against w^2,
using grad(w^2)=-4wX, yields
 t I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(graph intersect B_t(y))
             (X·nu_Omega)|grad v|^2 w^2.                (2.3)
In detail the integrated identity is
 -B_y=(b-2)I_y-4 integral |grad v|^2 |X|^2 w+8J_y.
Replace |X|^2 by t^2-w and use
I_y'=4t integral |grad v|^2 w to obtain (2.3).
Thus the boundary term has the displayed plus sign.

Cauchy-Schwarz in (2.1) gives I_y^2<=16H_yJ_y. On a radius range
where X·nu_Omega>=0 on the graph, the quotient N_y=I_y/H_y obeys
 N_y'=B_y/(tH_y)+8J_y/(tH_y)-N_y^2/(2t)>=0.            (2.4)
By (2.2), d(log H_y)/d(log t)=b+2+N_y/2, so log H_y is convex
as a function of log t. All these identities hold at regular radii
and then in integrated form: the weighted integrals are absolutely
continuous, and the zero weights remove the spherical edge terms.
For 0<t_1<t_2<t_3 in this range,
 log[H_y(t_2)/H_y(t_1)] <=
 [log(t_2/t_1)/log(t_3/t_2)]log[H_y(t_3)/H_y(t_2)].       (2.5)

It remains to arrange the sign without any convexity of the wall.
Fix A_f>M_f+1. For each sufficiently small r>0 put a=A_f r^2 and
y=a e_b, which is interior. At a graph point with |x|<=r,
 (x-y)·nu_Omega=
 [x'·Df(x')-f(x')+a]/sqrt(1+|Df(x')|^2)>=0.
To check the estimate, write
 x'·Df(x')-f(x')=
 integral_0^1 t x'^T D^2f(tx')x' dt;
its absolute value is at most M_f|x'|^2/2.
Every point of B_(r-a)(y) lies in B_r(0), so (2.4)-(2.5) apply
for all t<=r-a with this fixed center y.

Define the positive nondecreasing function
 G_0(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2).
Centers separated by a obey the pointwise comparison
 (t^2-|x-y|^2)_+ <= ((t+a)^2-|x|^2)_+.
When the left side is positive,
 |x|^2-|x-y|^2<=2a|x-y|+a^2<=2at+a^2,
which proves the comparison, including its support. Interchanging
the centers proves the reverse-center version. Hence for
 t_1=r/4-a, t_2=r/2+a, t_3=r-a,
which are positive and ordered for sufficiently small r,
 H_y(t_1)<=G_0(r/4), H_y(t_2)>=G_0(r/2),
 H_y(t_3)<=G_0(r).
Substitution in (2.5) is legitimate in both ratios and gives
 log[G_0(r/2)/G_0(r/4)] <= L(A_f r)log[G_0(r)/G_0(r/2)],
 L(e)=log[(1/2+e)/(1/4-e)]/
                         log[(1-e)/(1/2+e)].            (2.6)
The function L is positive and smooth near e=0, with L(0)=1,
so L(e)<=1+C_f e on a fixed small nonnegative interval.

Choose r_0 in that interval and put r_h=2^(-h)r_0 and
F_h=log[G_0(r_h)/G_0(r_(h+1))]>=0. Formula (2.6) gives
 F_(h+1)<=L(A_f r_h)F_h,
 F_h<=F_0 exp(C_f A_f sum_(j>=0)r_j)=:C_*<infinity.
Consequently
 G_0(r_h)>=G_0(r_0)exp(-h C_*).
For r_(h+1)<=r<=r_h use G_0(r)>=G_0(r_(h+1)).
Since r_h=2^(-h)r_0, this gives G_0(r)>=c_* r^B for some
finite positive B and c_*>0, after increasing B if needed.
If every Taylor derivative of v at zero vanished, smooth Taylor
estimates in a flattened boundary chart would give
|v(x)|<=C_q|x|^q on the one-sided chart for each positive integer q.
The chart distance and |x| are locally comparable. Integration would
give G_0(r)<=C'_q r^(2q+b+2), contradicting the fixed power lower bound
when 2q+b+2>B. This proves the harmonic assertion.

For a real Helmholtz field w in three dimensions, the function
v(x,z)=exp(kz)w(x) is harmonic in the four-dimensional product of its
one-sided chart with a z interval. The product boundary is a smooth
graph independent of z, and v has zero graph trace. Nontriviality on
each interior open subset is inherited from w. If the entire jet of w
at a wall point were zero, so would be the jet of v at that point
with z=0. The harmonic assertion excludes this. Applied to the
w_theta of Section 1, this proves the finite boundary order for
every constant real phase at every original wall point. This proof
never constructs a Helmholtz field inside material and never assumes
convergence of a smooth boundary Taylor series.

## 3. The complete original source jet and compactness

exec
/bin/bash -lc "sed -n '183,212p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

codex
The calculation through degree \(n+4\) checks out so far, including the \(n=2\) zero-frequency term. The free \(Z H_{n+2}\) term cancels only after its degree-\(n+3\) wall response is included. I’m now checking the current formulas and the two-phase exclusions.

exec
/bin/bash -lc "sed -n '200,272p' ../fact_graph/facts/5c672a0e2a039ba2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 1. Verified inputs and the exact orientation

The only mathematical predecessors are facts e134fee5ad2d6fa8 and
2c98210dc59fde04. We use the former's exact orthogonal transport and common
one-sided-jet scope, and the latter's finite boundary order for every real
projection of the actual coefficient-one field. Their native statements
and carrying proofs were read. The higher obstruction proved here is not
a conclusion of either predecessor.

Assume for contradiction that the two complete complex far fields in the
statement agree. Fact 2c98210dc59fde04(4), equivalently the jet entrance of
e134fee5ad2d6fa8, identifies U_1 and U_2 only on E. Near a point of the
exposed transverse curve, the two defining functions for the fluid sides,
together with a coordinate along the curve, give a connected common-fluid
positive quadrant. It meets E by exposure, hence is contained in E. Equality
of all derivatives there and their continuous one-sided limits gives one
common full jet on the curve. The zero traces of the two original fields
give both original wall substitutions of this jet. Naming the jet by a
smooth extension through one wall asserts no PDE through that material.

Here is the conversion to the predecessor, including the orientation and
factorials. Denote its normal coordinates by (u,v), so

    gamma + u nu_1 + v nu_2 = gamma + X e_1 + Y e_2,
    u=Y, v=X.

Its arclength orientation is the same T=nu_1 cross nu_2 as in this theorem.
Its twist, called tau_old here, is
nu_1' dot nu_2=e_2' dot e_1=-tau. Its first graph is
u=f_1(s,v); its second is v=-f_2(s,u). Therefore

    beta_1=6b, beta_2=-6f, beta_1-beta_2=6delta.

For even n and sigma=(-1)^(n/2),

    Im(u+iv)^n=Im(i^n conjugate(X+iY)^n)=-sigma H_n(X,Y).

Thus A=-sigma a_old. Substitution in the predecessor's exact equation
2 tau_old a_old'+tau_old' a_old=(n+1)(beta_1-beta_2)a_old/3
gives precisely

    tau A'+[tau'/2+(n+1)delta]A=0.                    (1.1)

No positive orientation of (T,e_1,e_2) is required for the metric below.
In fact the chosen swapped frame has negative orientation. The fixed
orientation is part of this statement; no extra change-of-frame invariance
is claimed.

Every nonzero real projection of U_1 is a nonzero real multiple of
Im(exp(-i theta)U_1) for some constant theta. It is nonzero in its connected
own exterior: on x=R d its incident term is an oscillatory real sine with
nonzero amplitude, and its scattered term is O(R^-1). Fact
2c98210dc59fde04(1) supplies a nonzero finite full boundary derivative for
every such projection at every original wall point.

Consequently its transverse homogeneous Taylor sections along the loop
cannot all vanish identically. If they did, differentiating them in s
would make the entire one-sided jet zero at every curve point, contrary to
that accepted finite-order statement. There is therefore a least transverse
degree n. The lowest PDE and two tangent-wall values say that this section
is a harmonic homogeneous polynomial vanishing on both axes. It must have
the form A(s)H_n; the constant and degree-one cases are zero, and the second
axis requires n even. Thus n is a positive even integer. Equation (1.1)
holds for this first section by the predecessor, or by the direct
calculation in Section 3 below.

Since tau is nowhere zero, a nonzero solution of (1.1) is alpha h_n for
one nonzero constant alpha. For a real projection alpha is real. The
function h_n in the statement is positive, periodic, and nowhere zero;
periodicity uses psi(L)=0. This proves that this actual origin degree is
constant along the loop, rather than assuming constant order in advance.

## 2. The complete operator on finite jets

exec
/bin/bash -lc "sed -n '345,419p' ../fact_graph/facts/e134fee5ad2d6fa8.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 4. Closed-loop, torsion-zero, and phase consequences

When \(\tau\ne0\), equation (3) is an ordinary scalar equation with smooth
real coefficients. Its complete solution is
\[
 a(s)=a(0)\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}
       \exp\left(\frac{m+1}{6}\int_0^s
                     \frac{\beta_1-\beta_2}{\tau}\,dt\right).
\tag{11}
\]
The choice of initial point can be made where \(a\ne0\). This formula
then proves nonvanishing everywhere, hence constant transverse order, without
assuming it in advance. Periodicity gives (2), since the exponent in (11) is
real. The positive real multiplier gives constant complex phase.

Choose a constant phase \(\vartheta\) so that
\(e^{-i\vartheta}a(s)>0\) for every \(s\). The common jets of
\(\operatorname{Im}(e^{-i\vartheta}U_j)\) vanish through degree \(m\).
This real solution cannot vanish on an open subset of its connected own
exterior: unique continuation would make it zero everywhere, whereas at
\(x=rd\) it equals \(\sin(kr-\vartheta)+O(1/r)\). The same statement holds
for every nontrivial real combination of the two components. Section 5
therefore gives a finite normal order \(n>m\). Repeating Sections 2--3 for
this real solution makes \(n\) even and its leading amplitude a real nonzero
solution of (3), with \(n\) in place of \(m\). Equation (11) again makes
that order constant on the loop. No extra physical illumination was used;
these are components of the one given field.

The original complete normal sources also record the condition. In the wall
coordinates (1), their first nonzero coefficients are
\[
 q_1(s,y)=-m(-1)^{m/2}a(s)y^{m-1}+O(y^m),\qquad
 q_2(s,x)=ma(s)x^{m-1}+O(x^m).
\tag{12}
\]
The unit normal differs from the relevant frame normal by \(O(|x|+|y|)\),
which only changes higher terms. Thus (3) is a restriction on the actual
source coefficients, including their complex phase.

The derivation of (3) itself did not divide by \(\tau\). It also applies on
any open interval of the curve: choose the least normal Taylor degree which
is not identically zero on that interval, and repeat Sections 2--3 verbatim.
This justifies the next two cases without assuming a constant order near a
zero of \(\tau\).

Suppose \(\tau(s_0)=0\) and \(\tau'(s_0)\ne0\). Choose a sufficiently small
interval around \(s_0\) with no other twist zero, and choose its least
nonzero normal degree \(m\). Write \(t=s-s_0\) and
\(\delta=\beta_1-\beta_2\). On the two punctured halves, equation (3) is
\[
 a'=\left[\frac{\lambda}{t}+c(t)\right]a,
 \qquad
 \lambda=\frac{(m+1)\delta(s_0)}{6\tau'(s_0)}-\frac12,
\tag{14}
\]
where \(c\) is smooth across zero. To see this smoothness, write
\(\tau=tb(t)\) with smooth nonzero \(b\); subtract the residue \(\lambda\)
from the smooth numerator before dividing by \(t\).
The solutions on the punctured halves are
\(a(t)=C_\pm |t|^\lambda e^{\int_0^t c(r)dr}\).
At least one \(C_\pm\) is nonzero. Smoothness at zero then requires
\(\lambda=\ell\) to be a nonnegative integer: negative exponents are
unbounded and nonintegral nonnegative exponents fail smoothness at a finite
derivative. The \(\ell\)-th derivative also forces the constants on both
sides to match with the sign of \(t^\ell\); in particular no nonzero smooth
solution can be flat on one half and nonzero on the other. Solving (14) for
\(\delta(s_0)/(3\tau'(s_0))\) gives (13).

If \(\tau\equiv0\) on an open arc and \(\delta\ne0\) at one point, shrink
to an interval on which \(\delta\ne0\). Its least nonzero coefficient
would satisfy \((m+1)\delta a=0\), which is impossible. Thus \(\delta=0\)
on that arc. Existence of a least nonzero normal degree on every interval
again follows from Section 5.

## 5. Finite boundary order needed by the application

exec
/bin/bash -lc "sed -n '728,851p' ../fact_graph/facts/2c98210dc59fde04.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 10. Complete local smooth-wall diagnostic

This section reproduces the carrying local construction rather than
invoking an unexplained historical label. It is the construction in
C055, continuation_055/phase045/native_phase_045/P.md, Sections 7-10,
read at the exact fixed source recorded in the source ledger.
It is used only for the local limitation, not as an original pair.

Let z=x+iy, eta_0=pi/48, and for j=1,2,3 let S_j be the punctured
sector with continuous argument
 -pi/2-j eta_0 < arg z < pi+j eta_0.
These intervals have width less than 2pi. Put
w=exp(-i pi/4)z. On S_3 choose the holomorphic square-root branch
for which |arg w|<13pi/16, and define
 H_flat(z)=exp(-w^(-1/2)).
Then |H_flat(z)|<=exp(-c|z|^(-1/2)) with c=cos(13pi/32)>0.
Every derivative of order l is a finite sum of H_flat times powers
of w^(-1/2) and w^(-1); for 0<|z|<1 its absolute value is at most
C_l|z|^(-3l/2)exp(-c|z|^(-1/2)).
All these derivatives decay faster than any positive power of |z|.

Choose a real smooth angular cutoff chi equal to one on the closed
angular interval of S_1 and supported within S_2. Define
h(z)=chi(arg z)Re H_flat(z) on S_3, zero outside its angular support,
and h(0)=0. Such a cutoff is smooth on the angle circle since its
support avoids the omitted negative-quadrant ray. Angular derivatives
cost only powers of |z|^(-1), so the derivative bounds just given
show that h is real C-infinity on a small disk and all its derivatives
at zero vanish. On S_1 it equals Re H_flat and is harmonic.
Let v(x,y)=xy+h(x,y). It is exactly harmonic on S_1 and its Taylor
series at zero is xy, but no harmonicity is claimed in the angular
transition region.

To construct actual zero sheets, for x!=0 and |t|<1/4 write
 v(x,xt)/x^2=t+h(x,xt)/x^2.
Every derivative of the second term is a finite sum of derivatives
of h times powers of x^(-1); flatness makes it smoothly extend to
x=0 with every x derivative zero, uniformly for these t.
The smooth implicit function theorem, whose t derivative here is
one at (0,0), gives a smooth flat T(x) solving this zero equation.
Thus f(x)=xT(x) is a smooth flat function with v(x,f(x))=0.
Interchanging x and y yields smooth flat g(y) with v(g(y),y)=0.
After shrinking the disk,
 |f(x)|<=eta|x|, |g(y)|<=eta|y|, eta<min(1,sin(eta_0)/2).
Their graphs intersect only at zero: x=g(f(x)) implies
|x|<=eta^2|x|. Their tangent lines are the coordinate axes.
Away from zero each graph lies in S_1, and
v_y(x,f(x))=x+flat(x), respectively v_x(g(y),y)=y+flat(y),
is nonzero at sufficiently small nonzero points.

The graphs are nonanalytic at zero. On the positive real axis,
 h(x,0)=exp(-x^(-1/2)cos(pi/8))
                           cos(x^(-1/2)sin(pi/8)).
At x_h=(sin(pi/8)/(2pi h))^2 for positive integers h this is
strictly positive. If the flat f were analytic, it would vanish
identically near zero, contradicting its zero equation at these
x_h. The identical computation on the positive imaginary axis
proves nonanalyticity of g.

Choose rho>0 small enough for all these assertions and let
Q_loc=B_rho^2 times (-1,1), with third coordinate s. Within this
open cylinder define the relative solids and actual fluid sides
 D_1loc={y<f(x)}, G_1loc={y>f(x)},
 D_2loc={x<g(y)}, G_2loc={x>g(y)}.
Their internal walls are Sigma_1={y=f(x)} and Sigma_2={x=g(y)}.
They are smooth one-sided sheets meeting along x=y=0 with normals
(0,1,0) and (1,0,0). Their common exterior contains the positive
diagonal (x,y)=(a,a) for sufficiently small a>0, so the edge is
accessible.

The actual-domain check is essential. A nonzero point outside S_1
has angle between pi+eta_0 and 3pi/2-eta_0 and therefore
 x<=-sin(eta_0)|z|, y<=-sin(eta_0)|z|.
But f(x)>=-eta|z| and g(y)>=-eta|z|. It follows that y<f(x) and
x<g(y); the point lies inside both local solids. Consequently the
union of the two local exteriors is contained in S_1 times (-1,1).
The cutoff transition is hidden inside both solids. On the full
union of actual local fluid domains the functions
 U_j(x,y,s)=exp(iks)v(x,y)
therefore solve (Delta+k^2)U_j=0, agree on the common fluid, and
have zero trace on their entire internal own sheet. They are smooth
up to those sheets. Their real and imaginary parts are independent:
on the positive diagonal v>0 and the functions cos(ks),sin(ks)
are real linearly independent on (-1,1) for k>0.

Their full smooth jets at the edge equal those of exp(iks)xy.
If either admitted an analytic full-neighborhood continuation at
(0,0,s_0), its Taylor series would force equality with exp(iks)xy
in a neighborhood. Along x=y=a>0, however,
h(a,a)=exp(-(sqrt(2)a)^(-1/2))>0.
Those diagonal points lie in each actual fluid domain arbitrarily
near the edge. The asserted continuation is impossible. This is
a local statement with smooth walls, independent real phases
as local functions, and the exact homogeneous equation on
both actual fluid sides.

On Sigma_1, using v_x+f'v_y=0, its outward-solid normal source is
 q(s,r)=exp(iks)Q(r), r=x,
 Q(r)=sqrt(1+f'(r)^2)v_y(r,f(r))=r+flat(r).
The real function Q has Q(0)=0 and Q'(0)=1. Therefore
 q_r(s,0)=exp(iks), q_sr(s,0)=ik exp(iks),
 Im(conjugate(q_r(s,0))q_sr(s,0))=k,
 kappa_s=kQ(r)^2, kappa_r=0,
as asserted. In particular local two-wall equations and all common
jets coexist with rank-two source jets at every edge point.

Both local normal source distributions are retained. Extend U_j
by zero into its own local solid, obtaining u_j on Q_loc.
The zero trace makes this a locally H^1 function: in a graph chart
its piecewise first derivatives are bounded on compact subsets and
there is no value jump. For any smooth compactly supported test phi
inside Q_loc, integration by parts on the fluid side, whose wall
outward normal is minus the solid normal, gives
 <(Delta+k^2)u_j,phi>=integral_(Sigma_j)phi q_j dS.
There are no lateral or end terms for this compactly supported test.
On Sigma_2 its source is
exp(iks)sqrt(1+g'(y)^2)v_x(g(y),y), also nonzero off the edge.
Both sources vanish on the edge but each distribution is nonzero;
their signed difference is nonzero since off the edge the sheets
are disjoint. No complete far field, bounded global obstacle
completion, or outgoing realization for p is supplied by this local
construction.

## 11. Scope and the remaining consumer

exec
/bin/bash -lc "rg -n '\"N\"|\"X\"|\"CB\"|\"SC\"|N/X/CB/SC|phase combination' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

codex
The conormal current formulas check out, including the \(Z\)-dependent terms. The point argument also preserves lower sections that are flat at \(s_0\), and the phase-elimination step produces two distinct indicial pairs. I’m finishing the whole-loop energy argument and the degenerate-row cases.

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

codex
The review is complete. I found no critical errors or gaps in the stated scope, including the whole-loop exclusion and the limits of the degenerate-row argument. I’m writing a `"correct"` verdict to the requested file.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..eb85dd354035ac25f708381c6865204b333421a3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 2–11 sequentially under the stated original-pair hypotheses. The cited fact statements and relevant proofs support the common exposed jets, finite boundary order of every nonzero real phase, and flat-twist reduction; no inherited unproven conditional premise was found. The written calculation correctly derives the complete degree-n+4 residual, including the n=2 case, both wall substitutions, and cancellation of the free Z column only after its full odd response. The conormal currents, regular-interval phase alternatives, mixed-current forcing, and first-order specialization are consistent. The quotient by flat germs preserves all lower forcing and successor freedoms, and constant real elimination correctly forces two distinct indicial pairs. The sign tests, straight-arc arithmetic, rational dependence, flat-twist extension, and whole-loop energy exclusion follow with their stated hypotheses. The next row in the flat-through-five subclass and the formal all-flat limitation are also correct. The algebraic audit scripts were not executed or relied upon. No directly cited external-paper theorem required additional retrieval, and no hard-prohibition violation or unsupported extension of scope was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..eb85dd354035ac25f708381c6865204b333421a3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 2–11 sequentially under the stated original-pair hypotheses. The cited fact statements and relevant proofs support the common exposed jets, finite boundary order of every nonzero real phase, and flat-twist reduction; no inherited unproven conditional premise was found. The written calculation correctly derives the complete degree-n+4 residual, including the n=2 case, both wall substitutions, and cancellation of the free Z column only after its full odd response. The conormal currents, regular-interval phase alternatives, mixed-current forcing, and first-order specialization are consistent. The quotient by flat germs preserves all lower forcing and successor freedoms, and constant real elimination correctly forces two distinct indicial pairs. The sign tests, straight-arc arithmetic, rational dependence, flat-twist extension, and whole-loop energy exclusion follow with their stated hypotheses. The next row in the flat-through-five subclass and the formal all-flat limitation are also correct. The algebraic audit scripts were not executed or relied upon. No directly cited external-paper theorem required additional retrieval, and no hard-prohibition violation or unsupported extension of scope was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified Sections 2–11 sequentially under the stated original-pair hypotheses. The cited fact statements and relevant proofs support the common exposed jets, finite boundary order of every nonzero real phase, and flat-twist reduction; no inherited unproven conditional premise was found. The written calculation correctly derives the complete degree-n+4 residual, including the n=2 case, both wall substitutions, and cancellation of the free Z column only after its full odd response. The conormal currents, regular-interval phase alternatives, mixed-current forcing, and first-order specialization are consistent. The quotient by flat germs preserves all lower forcing and successor freedoms, and constant real elimination correctly forces two distinct indicial pairs. The sign tests, straight-arc arithmetic, rational dependence, flat-twist extension, and whole-loop energy exclusion follow with their stated hypotheses. The next row in the flat-through-five subclass and the formal all-flat limitation are also correct. The algebraic audit scripts were not executed or relied upon. No directly cited external-paper theorem required additional retrieval, and no hard-prohibition violation or unsupported extension of scope was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..eb85dd354035ac25f708381c6865204b333421a3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 2–11 sequentially under the stated original-pair hypotheses. The cited fact statements and relevant proofs support the common exposed jets, finite boundary order of every nonzero real phase, and flat-twist reduction; no inherited unproven conditional premise was found. The written calculation correctly derives the complete degree-n+4 residual, including the n=2 case, both wall substitutions, and cancellation of the free Z column only after its full odd response. The conormal currents, regular-interval phase alternatives, mixed-current forcing, and first-order specialization are consistent. The quotient by flat germs preserves all lower forcing and successor freedoms, and constant real elimination correctly forces two distinct indicial pairs. The sign tests, straight-arc arithmetic, rational dependence, flat-twist extension, and whole-loop energy exclusion follow with their stated hypotheses. The next row in the flat-through-five subclass and the formal all-flat limitation are also correct. The algebraic audit scripts were not executed or relied upon. No directly cited external-paper theorem required additional retrieval, and no hard-prohibition violation or unsupported extension of scope was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified Sections 2–11 sequentially under the stated original-pair hypotheses. The cited fact statements and relevant proofs support the common exposed jets, finite boundary order of every nonzero real phase, and flat-twist reduction; no inherited unproven conditional premise was found. The written calculation correctly derives the complete degree-n+4 residual, including the n=2 case, both wall substitutions, and cancellation of the free Z column only after its full odd response. The conormal currents, regular-interval phase alternatives, mixed-current forcing, and first-order specialization are consistent. The quotient by flat germs preserves all lower forcing and successor freedoms, and constant real elimination correctly forces two distinct indicial pairs. The sign tests, straight-arc arithmetic, rational dependence, flat-twist extension, and whole-loop energy exclusion follow with their stated hypotheses. The next row in the flat-through-five subclass and the formal all-flat limitation are also correct. The algebraic audit scripts were not executed or relied upon. No directly cited external-paper theorem required additional retrieval, and no hard-prohibition violation or unsupported extension of scope was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..eb85dd354035ac25f708381c6865204b333421a3
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T095612Z_34400cd4fb43/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 2–11 sequentially under the stated original-pair hypotheses. The cited fact statements and relevant proofs support the common exposed jets, finite boundary order of every nonzero real phase, and flat-twist reduction; no inherited unproven conditional premise was found. The written calculation correctly derives the complete degree-n+4 residual, including the n=2 case, both wall substitutions, and cancellation of the free Z column only after its full odd response. The conormal currents, regular-interval phase alternatives, mixed-current forcing, and first-order specialization are consistent. The quotient by flat germs preserves all lower forcing and successor freedoms, and constant real elimination correctly forces two distinct indicial pairs. The sign tests, straight-arc arithmetic, rational dependence, flat-twist extension, and whole-loop energy exclusion follow with their stated hypotheses. The next row in the flat-through-five subclass and the formal all-flat limitation are also correct. The algebraic audit scripts were not executed or relied upon. No directly cited external-paper theorem required additional retrieval, and no hard-prohibition violation or unsupported extension of scope was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
96,420
{
  "verification_report": {
    "summary": "Verified Sections 2–11 sequentially under the stated original-pair hypotheses. The cited fact statements and relevant proofs support the common exposed jets, finite boundary order of every nonzero real phase, and flat-twist reduction; no inherited unproven conditional premise was found. The written calculation correctly derives the complete degree-n+4 residual, including the n=2 case, both wall substitutions, and cancellation of the free Z column only after its full odd response. The conormal currents, regular-interval phase alternatives, mixed-current forcing, and first-order specialization are consistent. The quotient by flat germs preserves all lower forcing and successor freedoms, and constant real elimination correctly forces two distinct indicial pairs. The sign tests, straight-arc arithmetic, rational dependence, flat-twist extension, and whole-loop energy exclusion follow with their stated hypotheses. The next row in the flat-through-five subclass and the formal all-flat limitation are also correct. The algebraic audit scripts were not executed or relied upon. No directly cited external-paper theorem required additional retrieval, and no hard-prohibition violation or unsupported extension of scope was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
