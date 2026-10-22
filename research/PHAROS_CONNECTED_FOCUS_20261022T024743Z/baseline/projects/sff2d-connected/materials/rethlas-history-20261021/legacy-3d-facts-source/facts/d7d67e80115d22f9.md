---
fact_id: d7d67e80115d22f9
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual phase rank transfer at a genuine zero-twist endpoint

Author stage11r2b. Stage 20261014T075449Z, round05. PHAROS.
Whole native-review payload based on the complete frozen round02 object.
NECESSARY_CONSTRAINT / SCOPED_PHASE_RESTRICTION. Proof: PROOF.md.
Acceptance is determined only by the native terminal receipt and fact graph.
This endpoint statement is separate from accepted zero-arc fact 13151e527ea18cb0.

Fix arbitrary k>0 and d in S^2 and retain p(x)=exp(ik d dot x), with
coefficient one. For i=1,2 let D_i be nonempty bounded open obstacles
with path-connected materials, complete compact connected embedded
one-sided smooth walls Gamma_i, and connected own exteriors
G_i=R^3 minus closure(D_i). Their actual sound-soft fields U_i=p+s_i
are locally H^1 up to their walls, solve (Delta+k^2)U_i=0 throughout G_i,
vanish on the whole Gamma_i, and have outgoing scattered fields s_i.
Use the complete complex FF4 convention

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Suppose F_1=F_2. Let E be the unbounded component of G_1 intersect G_2.
Assume the original walls meet orthogonally along a smooth embedded
closed curve gamma contained in Gamma_1 intersect Gamma_2 intersect
boundary(E). Orient its arclength t by T=nu_1 cross nu_2, with nu_i the
normal from material into its own fluid. Put e_1=nu_2,e_2=nu_1 and

    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

At a chosen point t=0 use the actual tube
Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t). Write the walls as

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+O(r^4),
    f_2=e r^2+f r^3+O(r^4),
    delta=b+f, C=-2ae-b-ax+ey+xy/2.

The coefficients include their Taylor factorials; every higher actual
wall coefficient is retained in the proof. Assume tau=0 on I=(-eta,0)
and tau!=0 at points arbitrarily close to 0 on the positive side. Thus
0 is a genuine endpoint. The positive side may have a single adjacent
nonzero interval, infinitely many components, isolated zeros or
accumulating zero sets. Assume C(0)!=0 and shrink I so C is nonzero
there. No assumption is made on C away from this neighborhood.

The actual common exposed jets are named in the positive real gauge
W=(1-xX-yY)^(1/2)U. Write W_j for its degree-j homogeneous normal
section. For positive even j let z_j be the coefficient of
H_j=Im(X+iY)^j in the TOP harmonic part of W_j. This is a fixed finite
linear functional of the actual normal jet; it is defined smoothly
across all twist zeros. Let n be the least degree nonzero as a complex
section on I. Then n is positive even, W_j=0 for j<n on I, and
W_n=A H_n with A=z_n. Lower sections may be nonzero on the positive
side despite being flat at 0.

**Proposed endpoint restriction.** If Re A and Im A are independent real
functions on I, then w(0)=Im(conjugate(A(0))A'(0)) is nonzero. There is
a neighborhood of 0 with the following property. For any connected
component J of {tau!=0} on the positive side which either has 0 as
its endpoint or has BOTH endpoints in that neighborhood, and every
t_* in J, the finite actual matrix

    M_<n(t_*)=[(Re z_j(t_*), Im z_j(t_*))]_(j=2,4,...,n-2)

has real rank TWO. Its rank is independent of the interior point t_*.

Equivalently, take either original conormal source q_i=partial_(nu_i)U_i
in its graph coordinate r and write

    a_(i,ell)(t)=partial_r^ell q_i(t,0)/ell!.

Then the finite matrix with rows
(Re a_(i,j-1)(t_*),Im a_(i,j-1)(t_*)), j=2,4,...,n-2, has rank two.
All lower forced responses are included in the equivalence; the change
from z_j to these source coefficients is a real lower triangular matrix
with nonzero diagonal, reconstructed from the entire PDE and both wall
substitutions. This is a necessary condition on the actual source, not
an extra physical observation or a source prescription.

Consequently n=2 or n=4 cannot have two independent leading real phases
at such a genuine endpoint. For those two origins, A has one constant
complex phase on the connected regular-C zero arc. The other actual
real phase has a finite later normal origin after that constant phase
is eliminated; it has NOT been excluded. Thus this conclusion is a
scoped phase restriction, not a pair-uniqueness theorem.

For n=6 the required source condition is explicitly

    Delta_i(t)=Im(conjugate(a_(i,1)(t))a_(i,3)(t)) != 0

on every component under consideration. With all the original source
terms retained, these determinants satisfy

    Delta_2=-Delta_1,
    Delta_i'=-(tau'/tau+8delta/tau)Delta_i.

They are nevertheless flat at 0. Their nonzero values away from 0 do
not contradict finite boundary order of the higher whole field.

The complete finite transport is specified in PROOF.md
Sections 2--3. Its undivided rows are

    K_j{tau z_j'+[tau'/2+(j+1)delta]z_j}+F_j=0,
    K_j=j(j+2)/(j+1),

where F_j is evaluated by the full polynomial source and both exact
binomial wall substitutions, with every lower coordinate and forced
section retained. On each nonzero component this gives a real triangular
finite system for the two actual phase columns. Its homogeneous part
has diagonal -tau'/(2tau)-(j+1)delta/tau; all off-diagonal coefficients
are explicitly generated by that finite procedure. Endpoint limits are
taken only after adding the complete forced and homogeneous responses.
The entire first nontrivial F_4 is printed in proof Section 6.

For any surviving same-origin rank-two branch at n>=6, a further precise
norm consequence holds. Let J_i(t) be the lower source matrix just
defined and let E_0 have columns (Re z_n(0),(Re z_n)'(0)) and
(Im z_n(0),(Im z_n)'(0)). On the actual two-dimensional source image,
define T_i(t)[J_i(t)v]=E_0v for v in R^2. With the ordinary Euclidean
norms on these fixed finite-jet spaces, for every integer M>=0 one has

    ||T_i(t)|| >= c_M t^-M

on the relevant components sufficiently close to 0, for some c_M>0.
This follows from flatness of all lower source entries and invertibility
of E_0. It is a necessary growth cost, not a physical upper bound.

The proof also supplies an independent full own-fluid quotient argument
for the degree-two case. It factors both physical real phases by the
two actual wall defining functions, retains their conormal sources,
and derives 2tau R'=0 from the actual Helmholtz equations and symmetry
of the mixed Hessian. At higher multiplicity extra real nodal sheets
prevent the required quotient from being a smooth unit; their source
response is not discarded.

The blanket assertion that flat lower forcing divided by flat tau is
bounded is false at the auxiliary finite-operator level. Proof Section 7
gives an exact smooth construction satisfying the full first two tube
rows with C=1 on the zero arc and C(0)=1 (hence C nonzero near 0)
and a nonflat upper section, but F_4/tau unbounded.
It is neither a physical counterpair nor a realization of the infinite
tower or of the original scattering source.

Only accepted e134fee5ad2d6fa8, 352e15c5acb74e86 and 2c98210dc59fde04
are proposed mathematical predecessors. The regular second-order
zero-arc row is reconstructed internally from the accepted full raw row;
round01 is not adopted as a fact. No division by a possibly vanishing
physical amplitude, analytic wall, equality in hidden fluid, material
PDE extension, nonresonance, convexity, or changed incident field occurs.
The C(0)=0 class, two independent flat lower states at n>=6, later
distinct physical origins, and general N/X/CB/SC remain unresolved.

## proof
# Complete lower-state transfer at a genuine zero-arc endpoint

Stage 20261014T075449Z. Author stage11r2b, round05. PHAROS.
Whole native-review payload preserving the complete round02 derivation.
Acceptance is determined only by the native terminal receipt and fact graph.
The separate zero-arc theorem is accepted fact 13151e527ea18cb0; it is
an overlap check, not a predecessor of this endpoint object.
General N/X/CB/SC remain OPEN.

## 1. Original physical scope and precise question

Fix k>0 and d in S^2 and the coefficient-one plane p(x)=exp(ik d dot x).
Let D_1,D_2 be the original nonempty bounded CB obstacles with complete
compact smooth embedded one-sided connected walls Gamma_i, path-connected
materials, and connected own exteriors G_i=R^3 minus closure(D_i). Their
actual fields U_i=p+s_i are locally H^1 up to their walls, solve
(Delta+k^2)U_i=0 in the WHOLE own G_i, vanish on the
WHOLE own Gamma_i, and have outgoing s_i. Use FF4 far fields
s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).
Suppose F_1=F_2. Only in the unbounded common component E are the fields
identified. Let an exposed smooth closed orthogonal intersection curve have
arclength t, t=0 at the endpoint under study, frame

    T=nu_1 cross nu_2, e_1=nu_2, e_2=nu_1,
    T'=x e_1+y e_2, e_1'=-xT+tau e_2, e_2'=-yT-tau e_1.

The actual wall graphs in Phi(t,X,Y)=gamma(t)+X e_1(t)+Y e_2(t) are

    Gamma_1: (X,Y)=(r,f_1(t,r)),
    Gamma_2: (X,Y)=(-f_2(t,r),r),
    f_1=a r^2+b r^3+c r^4+d_1 r^5+...,
    f_2=e r^2+f r^3+g r^4+d_2 r^5+....

All factorials are included in these real smooth Taylor coefficients;
all omitted higher actual coefficients are retained in the recursion.
Write delta=b+f, v=(f-b)/2. A prime means d/dt.

Assume tau=0 on I=(-eta,0), and that 0 is a genuine endpoint: there
are points with tau!=0 arbitrarily close on the positive side. A single
adjacent component (0,beta) is NOT assumed unless explicitly stated.
Smoothness makes tau flat at 0. Accepted 352e15c5acb74e86 then makes
delta flat at 0; accepted e134fee5ad2d6fa8 makes delta=0 on I.

Let h=1-xX-yY, W=h^(1/2)U, and W_r its degree-r homogeneous normal
Taylor section. The common exposed jets and their legitimate actual
own-fluid interpretation are those of accepted e134fee5ad2d6fa8.
Let H_r=Im(X+iY)^r, C_r=Re(X+iY)^r, H_0=0,C_0=1. The coefficient z_r
for even r>=2 will mean the TOP H_r harmonic in the Fischer decomposition
of W_r; this fixes its representative without dividing by a physical
amplitude. Its real and imaginary parts are the two actual phase data.

Take n to be the least complex normal degree nonzero on I. On I,
W_r=0 for r<n and W_n=A H_n, A=z_n. Such a finite n exists by accepted
2c98210dc59fde04, and n is positive even. All W_r with r<n are flat
at 0, but need not vanish on the positive side. No such vanishing is
assumed below.

For the same-origin phase conclusion, assume C is nonzero up to and
through 0, where the zero-arc coefficients are

    K=x^2+y^2,
    C=-2ae-b-ax+ey+xy/2,
    D=2(ae)'+b'+xa'-ye',
    B=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2)-a'e',
    V=(K/4)C-(2ae+b)k^2+(-a x''+e y'')/4
                              +(x y''+y x'')/8+5x'y'/24.

The zero-arc row, reconstructed below from the accepted full raw row, is

    L_n A=C A''+[C'+(n+2)D]A'
                 +[(n+1)(n+3)B+(n+1)D'/2+V]A=0.        (1.1)

The round01 manuscript is not used as a predecessor. For a self-contained
endpoint proof, Section 1.1 supplies the needed reduction directly from
accepted 352e15c5acb74e86. It is an internal calculation of this whole
unaccepted argument. In particular

    (C w)'+(n+2)D w=0, w=Im(conjugate(A)A'),           (1.2)

so two independent real leading amplitudes on I give w(0)!=0 when C
stays regular through 0. Conversely w(0)=0 forces w=0 on the connected
regular-C portion of I. The first transport at the endpoint is to be
computed using ALL lower sections, not by declaring T_n A=0 outside I.

### 1.1. Internal regularity calculation from the accepted raw row

Here the only input is the full undivided raw row in accepted
352e15c5acb74e86 Sections 3--4, with tau=delta=0 on I. It retains the
arbitrary next harmonic Z H_(n+2) and its whole odd response. That
column contributes exactly K_(n+2)T_(n+2)Z=0, so the complete row is
Rraw_n[A]=0; this is not an instruction to set Z=0 in the actual tower.

For explicit reduction put M=n+1,L=n+3,N=ML,V_0=k^2+K/4 and define

    H_op u=u''+V_0 u,
    R_x u=xu''+x'u'+(Kx+x'')u/4,
    R_y u=yu''+y'u'+(Ky+y'')u/4,
    B_0=d_1-d_2+2(ag+ec)-(2ae+3b)(a^2+e^2),
    G_A=xyA''+(xy)'A'
              +[Kxy/4+(xy''+yx'')/4+5x'y'/12]A.

Substitute tau=delta=0, f=-b in that accepted COMPLETE source and BOTH
wall differences. Their unreduced scalar sum is

    Rraw_n[A]/[n(n+4)] =
      B_0 A+[a H_op(eA)+e H_op(aA)]/2
      -(b+L ae)H_op A/(2M)
      +[-a R_x A+e R_y A]/(2M)
      -H_op((M ae-b)A)/(2L)
      +[R_x(aA)-R_y(eA)]/(2L)+G_A/(2N).              (1.3)

For instance, the wall difference divided by n before the PDE projection
is B_0A+[aH_op(eA)+eH_op(aA)]/2+[-aR_xA+eR_yA]/(2M)
-(b+L ae)H_op A/(2M). The remaining three terms in (1.3) are exactly
the projected source, including the radial particular section whose
fourth longitudinal derivative has zero angular projection. This
identifies all parts of the accepted raw formula being collected.

There is no derivative higher than A'' in (1.3). After multiplying it
by N, its A'' coefficient is C: the ae terms give
N ae[1-L/(2M)-M/(2L)]=-2ae; the b terms give -b; the R_x,R_y pair gives
-ax+ey; G_A gives xy/2. Its A' coefficient is

    M[2(ae)'+b'+xa'-ye']-ax'+ey'+(xy)'/2
                                               =C'+(n+2)D.

The A coefficient is N(B_0-a'e')+M D'/2+V. To check the derivative
terms, the second derivatives of ae combine to (ae)''/L, those of b
to b''/(2L), and the x a', y e' terms to (xa'-ye')'/(2L); the remaining
product derivative is -a'e'. The remaining potential is

    -(2ae+b)V_0-[a(Kx+x'')-e(Ky+y'')]/4
                   +Kxy/8+(xy''+yx'')/8+5x'y'/24=V.

Thus Rraw_n=n(n+4)L_n/N, including n=2 where C_0 must be kept in the
accepted projection. This proves (1.1) internally. In fact the endpoint
rank argument only needs the real second-order character of (1.3) and
its nonzero A'' coefficient C, not a separate claim about the other
collected coefficients. Smooth regular second-order uniqueness up to 0
then makes independent leading amplitudes have nonzero endpoint
Wronskian. This pays the precise entrance used in Sections 4--5.

## 2. Complete finite reconstruction, with no suppressed lower load

Here is an explicit finite algorithm for every load used below. It is
the undivided tower of accepted 352e15c5acb74e86 Section 6, in the fixed
rotational polynomial inverse convention just specified.

Set rho=xX+yY, J=-Y partial_X+X partial_Y,
mathcal D=partial_t-tau J, beta=mathcal D rho. The exact gauged operator is

    Delta_perp+mathcal D(h^-2 mathcal D)+k^2+K/(4h^2)
                      +(mathcal D beta)/(2h^3)+5beta^2/(4h^4).

For a>=0 its normal-degree-a term outside Delta_perp is

    Q_a=(a+1)rho^a(mathcal D^2+K/4)
        +a(a+1)rho^(a-1)beta mathcal D
        +a(a+1)rho^(a-1)(mathcal D beta)/4
        +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0). (2.1)

Terms with a zero prefactor are omitted, so no negative power of rho
is used. Expanding h^-2,h^-3,h^-4 and differentiating rho^a proves
(2.1). It includes all longitudinal, twist, curvature and k terms.

Starting with W_0=W_1=0, for each degree r>=2 let

    G_r=-sum_(a=0)^(r-2) Q_a W_(r-2-a).              (2.2)

For a harmonic decomposition of a homogeneous source of degree r-2,
replace every term R2^q H_l or R2^q C_l, R2=X^2+Y^2, by respectively

    R2^(q+1)H_l/[4(q+1)(l+q+1)],
    R2^(q+1)C_l/[4(q+1)(l+q+1)].                    (2.3)

Call this finite linear right inverse P_r. The polynomial identity
Delta_perp(R2^(q+1)H_l)=4(q+1)(l+q+1)R2^q H_l and its cosine version
prove Delta_perp P_r G_r=G_r. There is no top harmonic in P_r G_r.

Put v_1=(1,0),w_1=(0,1),v_2=(0,1),w_2=(-1,0). The ENTIRE lower wall
shift is the finite coefficient sum

    S_(i,r)=sum_(ell<r) sum_(q=1)^ell
       [(partial_(w_i)^q W_ell)(v_i)/q!]
                      [u^(r-ell+q)] f_i(t,u)^q.     (2.4)

The bracket extracts the indicated Taylor coefficient. Formula (2.4)
is obtained by substituting u v_i+f_i(t,u)w_i into each homogeneous
W_ell; it includes every relevant wall coefficient and every lower
section, not just its leading harmonic.

Set c_r=-S_(1,r)-(P_rG_r)(v_1). For odd r>=3 the unique section is

    W_r=P_rG_r+c_r C_r+
             [-S_(2,r)-(P_rG_r)(v_2)]H_r/sin(rpi/2). (2.5)

For positive even r it is

    W_r=P_rG_r+c_r C_r+z_r H_r,                     (2.6)

subject to the second-ray compatibility. Here W_0=W_1=0. The divided
constants in (2.3),(2.5) are fixed nonzero numbers only.

For even r define sigma_r=(-1)^(r/2) and

    Pi_r G=integral_0^(pi/2)sin(rtheta)G(cos theta,sin theta)dtheta,
    R_r=Pi_r G_r+r[S_(1,r)-sigma_r S_(2,r)].          (2.7)

Integration by parts gives Pi_r Delta_perp W_r=r[W_r(v_1)-sigma_rW_r(v_2)],
so the actual compatibility is exactly R_r=0. For even j, insert z_j H_j
and its ENTIRE next odd response -jz_j[aC_(j+1)+eH_(j+1)] into (2.7)
at r=j+2. Their combined contribution is

    K_j T_j z_j,
    K_j=j(j+2)/(j+1),
    T_j=tau partial_t+tau'/2+(j+1)delta.              (2.8)

Indeed -Q_0(z_jH_j) has C_j coefficient j(2tau z_j'+tau'z_j),
whose projection is (j+2)/(2(j+1)); the complete two wall shifts add
j(j+2)delta z_j after their quadratic products cancel. Thus the exact
row is

    K_j T_j z_j+F_j=0.                              (2.9)

Here F_j is NOT an unspecified remainder: it is exactly (2.2)--(2.7)
at r=j+2 after setting ONLY the current coordinate z_j=0 in (2.6),
rebuilding its whole odd response, and retaining every earlier z_i
and every previously forced section. This finite recipe determines all
derivative coefficients in F_j from the original geometry. It preserves
flatness and is linear in the earlier z_i and their finite derivatives.

## 3. Exact first transport of both phase columns on a nonzero component

Let J be any connected component of {tau!=0} in the positive side.
Fix t_* in J and an even N. Write Z=(z_2,z_4,...,z_N)^T. Equations
(2.1)--(2.9) reduce to an EXPLICIT real lower triangular first-order
system on J,

    Z'=B_N(t)Z,  (B_N)_(j,j)=alpha_j
             =-tau'/(2tau)-(j+1)delta/tau.           (3.1)

The off-diagonal rows are obtained as follows, which fixes them fully.
Suppose earlier rows B_<j have been obtained. Write F_j as its finite
sum of differential operators on earlier z_i using (2.1)--(2.7).
Replace d^a z_i/dt^a by E_(i,a)Z_<j, starting with E_(i,0) the i-th
coordinate row and using

    E_(i,a+1)=E_(i,a)'+E_(i,a) B_<j.                 (3.2)

Then set the lower part of row j equal to -F_j/(K_j tau) after this
replacement. All lower derivatives, particular responses and source
terms are present. At j=2 the lower row is empty. Smooth coefficients
on each J suffice for ordinary first-order uniqueness on compact
subintervals; no boundedness at an endpoint is asserted.

Let Phi_N(t,t_*) be the real fundamental matrix with value Id at t_*.
The two ACTUAL real phase states obey

    [Z^R(t),Z^I(t)]=Phi_N(t,t_*)[Z^R(t_*),Z^I(t_*)]. (3.3)

This is the complete finite transfer, with no lost homogeneous
constants. Its lower block is invertible, so the real rank of the
matrix of lower even coordinates is constant on J. It is a finite-jet
test: z_j(t_*) is a fixed harmonic coefficient of the degree-j normal
jet of the original gauged field at that exposed curve point.

For additional detail at the first potentially nonflat degree n, put

    h_n(t)=|tau(t)|^(-1/2)
               exp(-(n+1) integral_(t_*)^t delta/tau),
    I_n(t)=integral_(t_*)^t F_n(u)/(K_n tau(u)h_n(u))du.

Then the whole last coordinate is

    z_n(t)=h_n(t)[z_n(t_*)/h_n(t_*)-I_n(t)].          (3.4)

It is understood componentwise for the two real phases, with their
own entire lower load F_n. Put c_n=z_n(t_*)/h_n(t_*). In an adjacent
component J=(0,beta), its
actual endpoint trace is the limit of the COMPLETE two-vector

    (z_n,z_n')=
      (h_n(c_n-I_n), alpha_n h_n(c_n-I_n)-F_n/(K_n tau)). (3.5)

No term in (3.5) is allowed a separate finite-limit assumption.
More explicitly, fix 0<epsilon<beta with t_* in (0,epsilon]. The trace
domain consists of those c in R^(N/2) for which Phi_N(t,t_*)c extends
to a C-infinity vector on [0,epsilon], with all components z_j for j<n
flat at 0. Its ordinary seminorms are the suprema of all coordinate
derivatives through any fixed order on this compact interval. The
undivided formulas then make every reconstructed section through N+1
smooth; R_(N+2)=0 is already the last system row, while the next free
harmonic at N+2 is unrestricted. This is an exact extension domain, not a claim
that arbitrary initial vectors are physical or smoothly extendable.
The actual states belong to it. All C^m seminorms refer to the complete
reconstructed smooth sections, never separately to the two summands
in (3.5).

The exact scalar current source at this row, without a phase rotation, is

    K_n tau Im(conjugate(z_n)z_n')
                         =-Im(conjugate(z_n)F_n).   (3.6)

Flatness of F_n at 0 does not by itself estimate the quotient in
(3.6). Sections 4--6 develop a finite rank consumer that avoids it.

### 3.1. Equivalent finite-jet test on either ORIGINAL conormal source

Let q_i=partial_(nu_i)U_i, using the original complex physical fields.
In each wall's graph parameter r write

    q_i(t,r)=sum_(ell>=1) a_(i,ell)(t) r^ell

as finite Taylor notation, with factorials included. The coefficient
a_(i,ell) is an actual source derivative, not an additional observed
field. Here is the complete reason its lower-state rank agrees with
(4.1), including curvature, twist and all forced sections.

For wall 1 set F=Y-f_1(t,X). The zero trace gives grad U_1=U_Y grad F
on that wall. The inverse tube metric and W=h^(1/2)U_1 give exactly

    q_1=mu_1 W_Y(t,r,f_1(t,r)),
    mu_1=h^(-1/2)
       sqrt(1+f_(1,r)^2+h^-2[f_(1,t)+tau(r+f_1 f_(1,r))]^2). (3.7)

All quantities in mu_1 are evaluated on that wall. It is real positive
and equals one at r=0. For wall 2, F=X+f_2(t,Y) instead gives

    q_2=mu_2 W_X(t,-f_2(t,r),r),
    mu_2=h^(-1/2)
       sqrt(1+f_(2,r)^2+h^-2[f_(2,t)+tau(r+f_2 f_(2,r))]^2). (3.8)

These are the actual material-outward normals. In (3.7), the new column
z_j H_j first contributes j z_j r^(j-1); in (3.8) it first contributes
-j(-1)^(j/2) z_j r^(j-1), for positive even j. All other terms in that
coefficient come from strictly lower normal coordinates and their
complete forced particular sections. In particular a top harmonic has
no earlier conormal contribution.

On a nonzero component, eliminate all such lower t derivatives by
(3.1)--(3.2). It follows that

    (a_(i,1),a_(i,3),...,a_(i,n-3))^T
                         =P_i(t)(z_2,z_4,...,z_(n-2))^T,           (3.9)

where P_i(t) is an exactly reconstructible REAL lower triangular
matrix with diagonal entries j for i=1 and -j(-1)^(j/2) for i=2.
Each is invertible at every interior component point. Formula (3.9)
retains the lower derivatives by conversion, not by omission; the
coefficients may grow towards the endpoint and no limit is claimed for
P_i separately.

Thus (4.1) has rank two exactly when the finite matrix of real and
imaginary parts of these odd conormal coefficients has rank two, on
EITHER wall. For n=6 the condition is the particularly concrete

    Im(conjugate(a_(i,1)) a_(i,3)) != 0,             (3.10)

at any chosen point of the component. For general n, at least one
minor Im(conjugate(a_(i,2r-1))a_(i,2s-1)) with 1<=r<s<n/2 must be
nonzero. Their values need not have a nonzero endpoint limit: the whole
lower state is flat there. The test concerns finite jets of the actual
unchanged source, not a new physical observation or a prescribed source.

For completeness the whole lower phase-minor matrix
mathcal W_(i,j)=Im(conjugate(z_i)z_j) obeys

    mathcal W'=B_<n mathcal W+mathcal W B_<n^T.      (3.11)

This follows by differentiating the two actual columns of (3.3); its
off-diagonal B entries contain all the eliminated forcing. On either
wall it is transformed to P_i mathcal W P_i^T, so no current coefficient
has been identified with its leading unforced approximation.

At the first remaining same-origin possibility n=6, write
D_24=Im(conjugate(z_2)z_4) and
Delta_i=Im(conjugate(a_(i,1))a_(i,3)). Since the two diagonal transports
are alpha_2,alpha_4, (3.11) and det P_1=8, det P_2=-8 give exactly

    Delta_1=8D_24, Delta_2=-8D_24,
    Delta_i'=-(tau'/tau+8delta/tau)Delta_i,
    Delta_i(t)=Delta_i(t_*) |tau(t_*)|/|tau(t)|
                    exp(-8 integral_(t_*)^t delta/tau).           (3.12)

Under the rank-two endpoint alternative these quantities must be
nonzero everywhere on each relevant nonzero component, while all their
endpoint Taylor coefficients at 0 vanish. This is a specific actual
source transition cost, not an exclusion: a flat nonzero determinant is
not inconsistent with finite boundary order of the higher full field.

## 4. Finite rank transfer restriction, first for an adjacent component

Suppose the two real leading amplitudes on I are independent. By (1.1)
with C(0)!=0, their initial value/derivative vectors at 0 are independent;
equivalently w(0)!=0. No nonzero constant real phase combination of
z_n can be flat at 0.

On an adjacent component J=(0,beta), form the finite actual lower matrix

    M_<n(t_*)=[(Re z_j(t_*), Im z_j(t_*))]_(j=2,4,...,n-2). (4.1)

**Claim inside this whole proof:** its rank must be TWO.

If its rank is zero, (3.1)--(3.3) make all lower sections zero on J for
both phases. Both z_n then solve the same real homogeneous T_n equation,
so their Wronskian is zero on J and at 0, a contradiction.

If its rank is one, there is a fixed nonzero real phase v in its kernel.
The lower-block uniqueness in (3.3) makes EVERY lower coordinate and
every reconstructed lower section of v zero on all of J. This is the
justified cancellation of the complete lower state, not a replacement
of the original forced equation by a homogeneous one. Hence its
g=z_n[v] solves T_n g=0 on J. It is not identically zero, since otherwise
w would vanish on J near 0. A nonzero solution is nowhere zero on J.

Choose an independent phase u. Its lower state is nonzero. Take its least
nonzero normal degree m<n on J. It is positive even and its leading
f=z_m[u] solves T_m f=0 and is nowhere zero on J. Both f and g extend
smoothly to 0 as actual coefficients, and f is flat there.

Eliminating delta from the two homogeneous equations gives the exact
integer-power relation, with a real nonzero constant c_J,

    g^(m+1)=c_J tau^((n-m)/2) f^(n+1).              (4.2)

For example, differentiation of logarithmic absolute values is
legitimate on J because f,g,tau have just been proved nonzero; it
gives (n+1)f'/f-(m+1)g'/g=-(n-m)tau'/(2tau).
The signs are absorbed into c_J. Relation (4.2) itself has no division
by either physical amplitude and extends to the endpoint.

Its right side is flat at 0. A smooth g with a finite first Taylor
order would give g^(m+1) a finite Taylor order, contradicting (4.2).
Thus g is flat. But on I it is a nonzero real combination of the two
independent solutions of the regular equation (1.1). The zero initial
data g(0)=g'(0)=0 force that solution to vanish, a contradiction.

This proves the rank-two requirement while retaining every lower forced
response. In particular n=2 or n=4 is impossible for this same-origin
rank-two alternative: (4.1) has respectively zero rows or one row.
If at any n a computed actual lower matrix has rank at most one, the
same conclusion holds. This is an actual-source finite-jet condition;
it is not asserted for arbitrary n or arbitrary actual fields.

## 5. The actual zero set: accumulating components, with no neighbor assumption

The restriction also yields the n=2,4 conclusion at a genuine endpoint
without a neighboring nonzero interval. Assume w(0)!=0 and shrink the
full coordinate neighborhood so w=Im(conjugate(z_n)z_n') is nonzero
there. Choose one constant phase so A_1=Re z_n never vanishes there.
Then (A_2/A_1)'=w/A_1^2 has a fixed nonzero sign. Consequently every
nonzero constant real combination of A_1,A_2 has at most ONE zero in
this neighborhood.

Consider a component J=(a,b) of {tau!=0} whose two endpoints lie in this
neighborhood. They satisfy tau(a)=tau(b)=0, regardless of their order
or whether other zeros accumulate at them. If the lower rank is zero,
w=0 on J as before. If the lower rank is one, the exact complete-state
cancellation produces f,g,m and (4.2) on J exactly as above. The actual
coefficient f is bounded at BOTH endpoints. Since n>m, (4.2) forces
g(a)=g(b)=0. These are two different zeros of the same nonzero real
combination of A_1,A_2, contradicting the preceding monotonicity.

Thus every such complete component must have lower rank two. If a
component has 0 as endpoint, Section 4 applies instead. If there is
no such adjacent component and nonzero points accumulate at 0, there
are arbitrarily close complete components contained in the chosen
neighborhood. One can see this by first selecting a zero point between
0 and its right boundary; all still closer nonzero components are
bounded by zeros inside that interval. Rank at most one on all these
components is impossible.

Therefore, for the ACTUAL zero set and a regular C endpoint, a leading
normal origin n=2 or 4 on the zero arc cannot carry two independent
real amplitudes. Its complex leading amplitude has constant phase on
the connected regular-C zero arc. The other physical phase persists:
accepted 2c98210dc59fde04 forces it to have some finite later normal
origin after constant phase elimination. This result does not exclude
the original pair by itself and does not delete that later phase.

For n>=6 the precise conclusion is the rank-two requirement on complete
nearby nonzero components (and on an adjacent one if present). Both
independent physical phases must already occur among their lower
states, despite those states being flat at 0. No universal bound on
their divided forcing has been derived.

## 6. Entire first nontrivial forcing: the order-four transfer

This section prints F_4 rather than leaving the first nontrivial load
inside the general coefficient-extraction recipe. Take A=z_2, with its
actual leading equation T_2 A=0 on the selected nonzero component.
The formulas are complex-linear and therefore transfer BOTH real phases.
No division by A occurs. Define

    V_0=k^2+K/4,
    xi_1=x'-tau y, xi_2=y'+tau x,
    eta_1=xi_1'-tau xi_2, eta_2=xi_2'+tau xi_1,
    S=x xi_2+y xi_1, E_0=x xi_1-y xi_2,
    T_0=x eta_2+y eta_1,
    F_H=A''-4tau^2 A, F_C=-2(2tau A'+tau'A),
    P=-[A''+(V_0-4tau^2)A]/12,
    Q=(2tau A'+tau'A)/6,
    J_2=2(v+3ae)A.                                  (6.1)

Here T_0 is a curvature expression, distinct from T_j in (2.8).
All second-order actual sections, including the free fourth section, are

    W_2=A H_2,
    W_3=-2A(aC_3+eH_3),
    W_4=R2(PH_2+QC_2)+J_2 C_4+z_4 H_4.             (6.2)

The identity Q=-delta A follows from T_2 A=0 and ensures BOTH ray
values of (6.2). Define

    D_a=(Aa)'-3tau Ae, D_e=(Ae)'+3tau Aa,
    U_a=(Aa)''-9tau^2 Aa-3[2tau(Ae)'+tau'Ae],
    U_e=(Ae)''-9tau^2 Ae+3[2tau(Aa)'+tau'Aa],
    S_+C=2(U_a+V_0 Aa)+yF_H-xF_C+xi_2 A'
                                      +2tau xi_1 A+(Ky+eta_2)A/4,
    S_+H=2(U_e+V_0 Ae)-xF_H-yF_C-xi_1 A'
                                      +2tau xi_2 A-(Kx+eta_1)A/4,
    S_-C=-yF_H-xF_C-xi_2 A'+2tau xi_1 A-(Ky+eta_2)A/4,
    S_-H=-xF_H+yF_C-xi_1 A'-2tau xi_2 A-(Kx+eta_1)A/4,
    P_5=R2(S_+C C_3+S_+H H_3)/16
                              +R2^2(S_-C C_1+S_-H H_1)/24,
    T_1=2[(-c+3eb-3a^3)A-aP],
    T_2w=2[(-g-3af-3e^3)A-eP],
    W_5^0=P_5+[T_1-P_5(v_1)]C_5
                              +[-P_5(v_2)-T_2w]H_5,
    Z_1=S_+H/2-S_-H/6-5T_2w,
    Z_2=5T_1-S_+C/2-S_-C/6.                         (6.3)

The COMPLETE fifth section is

    W_5=W_5^0-4z_4(aC_5+eH_5).                     (6.4)

Thus the forced response of the unknown fourth harmonic is retained.
The total sixth-degree lower-wall difference, excluding only that named
z_4 column which is restored by (6.4), is

    Sigma=2(d_1-d_2)A+12(a^2b-e^2f)A-6(ec+ag)A
          +2ae(a^2+e^2)A+2P(b-f)-6J_2(a^2+e^2)
          +aZ_1-eZ_2.                              (6.5)

Its contributions come respectively from W_2,W_3,W_4^0,W_5^0 under
both original graph substitutions; (2.4) gives the same sum.
The full source projection uses

    V_J=J_2''+(V_0-16tau^2)J_2,
    Z_op=xU_a-yU_e+xi_1D_a-xi_2D_e
                            +[(Kx+eta_1)a-(Ky+eta_2)e]A/4,
    G=xyF_H+S A'+7tau E_0 A+Kxy A/4+T_0 A/4
       +5xi_1xi_2 A/12+(7/2)(2tau A'+tau'A)(x^2-y^2).

Then the ENTIRE first forcing is

    F_4=Rraw_2[A]=6[Sigma-V_J/10+Z_op/5+G/15],
    (24/5){tau z_4'+[tau'/2+5delta]z_4}=-F_4.        (6.6)

These formulas are obtained by specializing the full smooth raw row of
accepted 352e15c5acb74e86 Sections 3--4 to n=2. The coefficient of C_0
in the angular source is retained: its projection against H_6 is 1/3.
There are no singular integer denominators at this lowest origin.
The free degree-six H_6 harmonic is still absent from this row and has
not been prescribed zero in the actual tower.

At t=0, modulo flat coefficient functions, F_4=(4/5)L_2 A, so the
normalized transfer reads T_4 z_4=-(1/6)L_2 A modulo such flat terms.
That congruence is NOT used to divide by tau on the positive side;
(6.6), not its Taylor quotient, is the full transport there. In
particular every term involving the actual k, curvature derivatives,
wall coefficients and the forced lower A survives in (6.6).

## 7. Failed flat-forcing estimate: an exact auxiliary operator diagnostic

The proposed implication under test is: smooth flat lower sections and
a smooth nonflat upper section make the lower forcing divided by flat
tau bounded, or make it controlled by a finite unweighted C^r norm.
This is false at the auxiliary transport level, even with a compatible
lower homogeneous row and a regular second-order successor operator.
The following is NOT a physical pair, original-wall construction, or
claim that the full geometric F_j can be replaced by this model.

For small positive t put

    f_0(t)=exp(-1/t^2), a_0(t)=cos(kt),
    L_0=partial_t^2+k^2, lambda=1/6,
    tau_0(t)=3lambda a_0(t)^3 f_0(t)^(-5)
       integral_0^t f_0(u)^5 L_0 f_0(u)/a_0(u)^4 du,
    delta_0(t)=-[tau_0(t) f_0'(t)/f_0(t)+tau_0'(t)/2]/3. (7.1)

Take t small enough that a_0>0 and L_0 f_0>0. Set f_0=tau_0=delta_0=0
for t<=0 and retain the smooth a_0=cos(kt) there. Each of f_0,tau_0,
delta_0 is C-infinity and flat at 0, while tau_0>0 for t>0.

Here is a written check of the regularity rather than an appeal to a
formal expansion. The integrand is
e^(-6/t^2)(4t^-6-6t^-4+k^2)/a_0(t)^4. Every derivative is bounded by
C_r t^-M_r e^(-6/t^2). The integral itself has the same kind of bound,
by monotonicity of t^-M e^(-6/t^2) on a sufficiently small interval.
Product differentiation of f_0^-5 times this integral therefore bounds
every derivative of tau_0 by a power of t^-1 times e^(-1/t^2).
The formula for delta_0 has the same property because f_0'/f_0=2t^-3.
Extension by zero is consequently smooth and flat.

Differentiation of the integral in (7.1) gives exactly

    tau_0'+[5 f_0'/f_0-3a_0'/a_0]tau_0
                                      =3lambda L_0 f_0/a_0.       (7.2)

Define T_j^0=tau_0 partial_t+tau_0'/2+(j+1)delta_0. Then

    T_2^0 f_0=0,
    T_4^0 a_0=-lambda L_0 f_0,
    L_0 a_0=0.                                      (7.3)

All equalities hold smoothly across 0. Thus both the flat lower state
and the nonflat smooth upper state obey their complete chosen rows.
One can retain an entire explicitly defined nearest-neighbor auxiliary
hierarchy by setting z_2=f_0,z_4=a_0,z_j=0 for j>=6 and imposing

    K_j T_j^0 z_j+d_j L_0 z_(j-2)=0,
    d_j=(j-2)(j+2)/[(j-1)(j+1)], z_0=0.              (7.4)

The j=4 ratio d_4/K_4 is lambda; j=6 uses L_0 a_0=0 and all later rows
are zero. This hierarchy is DEFINED as an auxiliary operator model;
it is not the actual tube tower, whose additional terms are (2.1)--(2.7).

For the precise failure, integration by parts with
(e^(-6/t^2))'=12t^-3e^(-6/t^2) gives

    integral_0^t f_0^5 L_0 f_0/a_0^4
            =(1/3)t^-3 e^(-6/t^2)(1+O(t^2)),
    tau_0=lambda t^-3 e^(-1/t^2)(1+O(t^2)),
    lambda L_0 f_0/tau_0=4t^-3(1+O(t^2)).            (7.5)

The last quotient is unbounded despite all smooth extension and flatness
properties in (7.3). The integration-by-parts remainder is O(t^2)
relative to its boundary term because the differentiated prefactor has
two fewer singular powers after one more use of the exponential
derivative. No numerical computation is needed.

More generally division by a fixed flat function is not a map from the
Fréchet ideal of flat C-infinity germs to bounded continuous functions:
for tau=exp(-1/t^2), the flat germ exp(-1/(2t^2)) already has an unbounded
quotient. All ordinary finite C^r seminorms of these functions on a
compact interval are finite, while the quotient has infinite supremum.
A weighted domain requiring sup|F/tau|<infinity would be an additional
hypothesis. Neither accepted finite boundary order nor smoothness pays it.

This failure is deliberately narrower than the physical question.
The complex phase determinant in (3.6) can cancel an unbounded forcing
parallel to z_n; the real example (7.3) does exactly that. It refutes
the blanket flat/tau estimate, not an actual same-field angular estimate
or general endpoint uniqueness. The materially different finite-rank
method in Sections 4--5 uses the ORIGINAL two-phase space and complete
lower-state cancellation, and does not require the failed estimate.

The same failed bound can be embedded in the EXACT first two finite
tube rows, not only the defined nearest-neighbor hierarchy. This is an
auxiliary finite-jet operator check, still not a physical obstacle pair
or an outgoing-field construction. Set

    x=y=a=e=c=g=0,
    b=delta_0/2-1, f=delta_0/2+1,
    d_1-d_2=-(14/15)tau_0^2,
    z_2=f_0, z_4=a_0.                               (7.6)

Use tau=tau_0 in the exact operator. A straight curve can have a rotating
normal frame, so x=y=0 does not assert tau=0 in this check. In (6.1)--(6.6)
one now has J_2=2f_0, all S modes and Z_1,Z_2 zero, and

    F_4=12(d_1-d_2)f_0+(4/5)(f_0''+k^2f_0)
                                      +(56/5)tau_0^2 f_0
       =(4/5)L_0 f_0.                              (7.7)

Thus the FULL geometric first successor is exactly
(24/5)T_4^0 a_0=-(4/5)L_0 f_0, as required by (7.3).
The degree-three and degree-five sections are zero, the entire fourth
section is (6.2), and the sixth section is obtained from (2.2)--(2.6)
with its arbitrary H_6 harmonic retained. Its compatibility has just
been checked, so all finite PDE/wall rows through that section hold.
On t<0 the first nonzero section is a_0 H_4, with regular zero-arc
C=1,D=B=0,V=k^2 and L_4 a_0=0. Nevertheless F_4/(K_4tau_0) is the
unbounded quotient in (7.5). Smoothness and finite nonzero upper jets
therefore do not repair the estimate even at this exact finite tube
interface. The entire infinite actual tower and the complete original
scattering source are NOT supplied by (7.6); no conclusion about their
possible additional restrictions is drawn from this finite diagnostic.

## 8. A second own-fluid continuation test: the quotient and its exact cost

This test uses the full physical PDE instead of dividing a transport row.
At a point where the leading normal degree is TWO and its complex
amplitude A has Im(conjugate(A)A')!=0, choose a constant real phase so
its real amplitude is nonzero. In local fluid defining coordinates
y_1,y_2 for the two walls, the common actual real field u and imaginary
field v factor on each of their actual fluid sides as

    u=y_1 y_2 b_u, v=y_1 y_2 b_v, b_u!=0.            (8.1)

This is a legitimate smooth division on the union of the own fluids.
For example, on y_1>=0 first divide the zero trace on y_1=0 by y_1 using
the one-sided integral formula. For y_1>0, the second wall is in that
actual fluid and the quotient vanishes on y_2=0; its continuous boundary
limit has the same property. Divide by y_2 there by the ordinary integral
formula. The nonzero degree-two cross coefficient makes b_u a smooth
unit. Repeat in the other own fluid. The two quotients agree where the
fields agree in the exposed common quadrant, and their full edge jets
agree. No PDE or equality in material is assumed.

Thus R=b_v/b_u is smooth on those own-fluid neighborhoods, including
their boundary limits, and v=uR. The two actual Helmholtz equations give

    2 grad u dot grad R+u Delta R=0.                 (8.2)

On each wall off the edge, its nonzero real conormal source gives
partial_(nu_i)R=0; smoothness extends this to the edge. Therefore grad R
is R'T at the edge. Differentiate the first wall's Neumann relation in
the tangent direction nu_2, and the second one's in nu_1. Symmetry of
the second fundamental forms, and of the common Hessian of R, gives

    Hess R(nu_2,nu_1)=tau R',
    Hess R(nu_1,nu_2)=-tau R',
    2tau R'=0.                                      (8.3)

For example T dot partial_(nu_2)nu_1=nu_2 dot partial_T nu_1=-tau,
whereas T dot partial_(nu_1)nu_2=+tau, with the frame in Section 1.
At the edge R'=Im(conjugate(A)A')/(Re A)^2. It is nonzero and remains
so nearby. Equation (8.3) forces tau=0 on a whole neighborhood of that
point, so it cannot be a genuine zero-arc endpoint. This supplies an
independent actual own-fluid check of the n=2 part of Sections 4--5,
without C regularity and without any divided flat forcing.

For higher origins this argument has a concrete unpaid division. At
n=4 the leading real polynomial is a nonzero multiple of
H_4=4XY(X^2-Y^2), so there is an additional real nodal sheet inside the
common quadrant. The imaginary field is not known to vanish on that
sheet. The full zero-arc sixth section includes the arbitrary Z H_6;
at theta=pi/4, H_4=0 and H_6=-1. The determinant Im(conjugate(A)Z)
is retained in the actual source currents and is not set to zero by
the complete first successor. Divisibility of v by u across that extra
nodal sheet is therefore not supplied by the two original walls.
The step (8.1) with b_u a unit fails at that higher multiplicity.

This is a precise limitation of the quotient continuation method, not
a claim that an original pair realizing such a pole exists. The rank
method reaches n=4 despite that division problem. For n>=6, neither
this quotient method nor the finite lower-state rank condition yet
excludes two independent flat lower states feeding the two nonflat
endpoint data. An additional restriction on the ORIGINAL source or a
stronger complete-state estimate remains necessary for that class.

## 9. Exact norm cost of the remaining actual-source transfer

This section quantifies the missing estimate without asserting it.
Suppose the same-origin rank-two branch at n>=6 survives all the preceding
tests. Let E_0 be the invertible real matrix whose two columns are
(Re z_n(0),(Re z_n)'(0)) and (Im z_n(0),(Im z_n)'(0)). For either original
wall let J_i(t) be the (n/2-1)-by-2 real matrix with rows
(Re a_(i,j-1)(t),Im a_(i,j-1)(t)), j=2,4,...,n-2. These are finite
conormal-source jets with factorials included. On any component where
the rank-two condition has been proved, J_i(t) is injective.

Give R^2 and R^(n/2-1) their ordinary Euclidean norms, with the fixed
arclength and graph coordinates already specified. On the ACTUAL
two-dimensional source image range J_i(t), there is a unique endpoint
transfer map

    mathcal T_i(t):range J_i(t) -> R^2,
    mathcal T_i(t)[J_i(t)v]=E_0v, v in R^2.           (9.1)

This map is specific to the original field's two real phases, not an
operator asserted on arbitrary boundary data. Since all entries of
J_i are flat at 0, for every integer M>=0 there is a finite C_M with
||J_i(t)||<=C_M t^M near 0. The positive number sigma_min(E_0) then gives

    ||mathcal T_i(t)|| >= sigma_min(E_0)/||J_i(t)||
                                      >= c_M t^-M. (9.2)

The first inequality follows by evaluating the operator on J_i(t)v for
any unit v and using |E_0v|>=sigma_min(E_0), |J_i(t)v|<=||J_i(t)||.
Thus any surviving rank-two transfer is necessarily worse than every
fixed power in these finite-jet norms, along the relevant components.
Finite boundary order of the FULL field certifies finite origins; the
regular scalar row and the assumed two-dimensional leading image give
the nondegenerate E_0. Neither supplies a contradictory upper bound for
(9.1). The actual lower source alone tends to zero faster than every
power while the higher phase data remain nonflat.

A same-field upper bound ||mathcal T_i(t)||<=C t^-M0 for one finite M0,
if obtained from a genuinely additional complete own-fluid/source
argument, would exclude this branch by (9.2). Such a bound is not proved
here, not assumed, and is not a mandatory universal route to closure.
The exact-source restriction (4.1)/(3.9) is already valid at its stated
scope; a different direct original-source contradiction could replace
this possible quantitative arrow.

## 10. Status and precise remaining question

The first complete endpoint formula is (2.1)--(3.6), and the proposed
actual consumer is (4.1)--(5). The entire first nontrivial source is printed in
Section 6. Section 7 tests and refutes the blanket flat-forcing estimate
at its exact auxiliary scope. Section 8 tests an independent complete
own-fluid quotient method, including its source/nodal-sheet cost.

Accepted mathematical inputs: e134fee5ad2d6fa8 (actual common jets and
undivided leading row), 352e15c5acb74e86 (entire finite tower and flat
tau=>flat delta), 2c98210dc59fde04 (every actual phase has finite boundary
order and the fixed unit-plane phase space has real dimension two).
No external theorem or unaccepted finding is used as a fact. The
zero-arc second-order collection and endpoint argument are internal
steps of this whole proof. The concrete source and hypothesis audit is
Appendix A below and SOURCE_READINGS.md in this same round05 packet.
The complete original round02 bytes are preserved in source_snapshot/
ENDPOINT_STATEMENT.md and source_snapshot/ENDPOINT_TRANSFER.md. The
separate independent advice is copied in audit_snapshot/; it supplies
no mathematical premise. No computation was used in these derivations.

## Appendix A. Concrete dependency and elementary-input audit

This appendix adds no conclusion to the round02 theorem. It records the
exact accepted inputs and proves the elementary finite-dimensional steps
used in Sections 1--9. It is part of the submitted proof, not an external
carrying appendix. Paths here are relative to this round05 packet.

### A.1. Accepted inputs, conventions, and hypothesis checks

The declared predecessors are exactly e134fee5ad2d6fa8,
2c98210dc59fde04, and 352e15c5acb74e86. Their current native with-proof
responses are native/GET_<fact_id>.json; their complete decoded statements
and proofs and actual graph bytes are source_snapshot/<fact_id>_STATEMENT.md,
source_snapshot/<fact_id>_PROOF.md, and source_snapshot/<fact_id>_GRAPH.md.
These concrete copies are provenance evidence. The named accepted fact IDs,
with the exact applications below, are the mathematical dependencies.

Fact e134fee5ad2d6fa8 supplies equality of the full one-sided jets on the
exposed orthogonal curve, the least positive even origin on every open
arc, its undivided leading equation, and part (D): zero twist on an arc
forces zero cubic mismatch there. Its proof Section 1 supplies the actual
common-quadrant interpretation and Section 4 the zero-arc application.
Its coordinates (u,v) are (Y,X) here. Its twist is -tau and its cubic
mismatch is 6(b+f)=6delta: its first graph is u=f_1(t,v) and its second
is v=-f_2(t,u). For even n, Im(u+iv)^n=-(-1)^(n/2)H_n. Thus its
2tau_old a'+tau_old' a=(n+1)delta_old a/3 becomes exactly
tau A'+[tau'/2+(n+1)delta]A=0 in this proof. In particular its
zero-arc mismatch conclusion is delta=0 here, without a sign ambiguity.
The gauge h^(1/2) has constant normal term one and preserves the first
nonzero section. No whole-loop divided inverse from that fact is used.

Fact 2c98210dc59fde04 part 1 states that every nonzero constant real
phase projection of the prescribed actual field has a nonzero finite
full boundary derivative at every wall point, and the tangential
derivatives of its actual conormal span C over R. Its proof Sections 1--3
establish these assertions on the complete connected own fluid, using
the fixed plane to make its two real phases independent. Its part 4 and
proof Sections 7--8 supply the exposed common jets and full real forced
transport interpretation. We use finite full boundary order only for a
whole actual real phase: to obtain a finite origin and to retain the
later phase after a constant leading-phase cancellation. It is not a
finite-order claim for an individual lower coefficient. The norm
conclusion in Section 9 uses no upper estimate from that predecessor.

Fact 352e15c5acb74e86 uses exactly this frame, gauge, and factorial
convention. Its proof Section 2 gives the exact smooth gauged operator;
Sections 3--4 give the complete undivided raw row and both wall loads,
including the arbitrary next harmonic and its entire odd response;
Section 6 gives the all-degree undivided recurrence and its flatness
induction. Its statement part 2 gives flat tau implies flat delta.
The raw operator and polynomial identities in those proof sections
have smooth coefficients and divide only by the printed nonzero
integers. Therefore they apply at this flat endpoint as identities
of actual finite jets. Its finite-order indicial classification and
residue divisions are not used at this endpoint. Sections 1.1 and 6
of the present proof evaluate the required raw row explicitly, and
Section 2 fixes its top-harmonic representative and all lower loads.

Every physical hypothesis of these three inputs holds here: the same
fixed positive k and coefficient-one plane, both original nonempty
bounded obstacles, complete smooth one-sided walls, connected own
exteriors, their actual outgoing sound-soft fields with zero whole-wall
trace, equality of complete complex FF4 data, and the exposed smooth
closed orthogonal intersection. The additional material and boundary
connectedness assumed here also matches 352e15c5acb74e86. All equalities
of two fields used in Section 8 lie in the common exposed quadrant;
each PDE elsewhere is imposed only in its own fluid. This is exactly
the predecessor scope, with no extension into material or hidden fluid.

Accepted fact 13151e527ea18cb0 was retrieved for overlap checking. It
contains the zero-arc row, flat-point indicial and whole-loop conclusions,
but not the endpoint finite lower-state rank theorem proved here. It is
not a declared predecessor: the needed row is reconstructed in Section
1.1 from the declared raw-row input. The round04 manuscript and the
independent audit are not mathematical inputs. The appendix of published
PDE references already contained in e134fee5ad2d6fa8 remains part of that
accepted predecessor; no new external published theorem is invoked in
this submission. The structured external_refs list is consequently empty.

### A.2. Finite polynomial decomposition and compatibility

For degree r, use complex variables z=X+iY and zbar=X-iY only as linear
coordinates on the polynomial space. The monomials z^p zbar^(r-p),
0<=p<=r, form a basis. Factoring (zzbar)^min(p,r-p)=R2^min(p,r-p)
shows that each homogeneous polynomial is a unique sum of radial powers
times H_l,C_l, with l=r,r-2,...,0 or 1 and H_0 omitted. Uniqueness also
follows by the distinct Fourier frequencies after restriction to the
unit circle. Differentiation gives the Laplacian multiplier in (2.3),
whose denominator is positive because q>=0,l>=0. This proves existence
and uniqueness of the chosen finite inverse with no top harmonic.
The two ray values of C_r,H_r are (1,0) and
(cos(rpi/2),sin(rpi/2)); for odd r the second sine is 1 or -1,
and for positive even r it is zero. This is exactly the distinction
used in (2.5)--(2.7). Binomial substitution and angular integration
by parts prove those formulas without an additional theorem.

### A.3. The precise ODE facts, with a direct proof

For a finite real matrix B(t) continuous on a compact interval containing
t_*, there is a unique matrix Phi solving Phi'=B Phi, Phi(t_*)=Id, and
it is invertible at every point. To prove existence, iterate
Phi=Id+integral_(t_*)^t B(u)Phi(u)du. The r-th iterated integral has norm
at most (M|t-t_*|)^r/r!, where M is a bound for ||B||; its series and
the differentiated series converge uniformly. This proves the equation.
For uniqueness, if a solution difference has zero initial value, its
integral equation, iterated r times, bounds it by its compact supremum
times (M|t-t_*|)^r/r!, which tends to zero. Solve Psi'=-Psi B with
Psi(t_*)=Id by the same series; then (Psi Phi)'=0, so Psi Phi=Id.
Square finite matrices with a left inverse are invertible. Reality
follows from real coefficients and real initial data. Smooth B makes
Phi smooth by differentiating its equation. Applying this on overlapping
compact subintervals gives the claimed result on any connected open J;
no uniform endpoint bound is required.

In Section 3, B_N is smooth on each J because tau is nonzero there,
the geometric coefficients are smooth, and the finite derivative
elimination only differentiates and divides by tau within J. The above
proof applies separately to every finite N. The lower block is closed,
so its fixed real kernel vector propagates as a constant phase vector.
For the homogeneous scalar row T_j g=0 on J, direct differentiation
shows g(t)=g(t_*)exp(integral_(t_*)^t alpha_j). This formula includes
zero initial data and proves all nonvanishing assertions before logs
are taken in Section 4. It implies the integer-power identity (4.2)
by logarithmic differentiation and a constant nonzero real sign.

For Section 1, C(0)!=0 and continuity give a compact one-sided interval
ending at 0 with C nowhere zero. Divide (1.1) only by this C and write
its real companion system for (A,A'). Its coefficients extend smoothly
to 0, so the same series argument applies up to the endpoint. If two
real solutions have dependent endpoint data, a nontrivial constant real
combination has data (0,0) and hence vanishes throughout that regular
connected interval by uniqueness. Conversely, independent solutions
have independent endpoint data. Differentiating their Wronskian gives
(1.2); its integrating factor stays finite and nonzero up to 0. These
observations prove precisely the endpoint use of regular second-order
uniqueness. They make no assertion about a singular C endpoint.

### A.4. Smooth division, flatness, and the finite norm estimate

The smooth division used in Section 8 is the integral identity
u(y_1,y_2,t)=y_1 integral_0^1 partial_1 u(s y_1,y_2,t)ds when
u(0,y_2,t)=0. The segment stays in the first own-fluid coordinate
half-box. For y_1>0, equality in E makes the resulting quotient vanish
at y_2=0; continuity gives the same vanishing at y_1=0. Apply the
identical integral formula in y_2 with y_1 fixed. Each segment remains
in that same own-fluid half-box. Repeating in the other own fluid
gives matching full edge jets because the coefficients agree on the
open common quadrant. A nonzero degree-two cross coefficient makes
b_u nonzero after shrinking by continuity, so division by b_u is
legitimate there. Differentiation of the two actual PDEs gives (8.2),
and differentiating the wall relations gives (8.3); the symmetry used
is equality of second derivatives of these smooth local functions
and of the Hessian of a smooth wall defining function. These steps
require no PDE extension through the missing material quadrant.

A scalar coefficient smooth through 0 and zero on a negative interval
has all derivatives zero at 0. For each integer M>=1, Taylor's integral
formula bounds its absolute value for small positive t by
t^M sup_(0<=u<=epsilon)|f^(M)(u)|/M!. The bound for M=0 is continuity.
Finite derivatives, products with smooth geometric coefficients, and
finite sums preserve flatness. This pays flatness in the undivided
reconstruction and the uniform finite-matrix estimate in Section 9,
even over infinitely many components. If a smooth real g has least
nonzero Taylor term c t^r, c!=0, then g^p has least term c^p t^(rp)
for every positive integer p; hence a flat positive integer power
forces g flat. This is the precise endpoint inference in Section 4.
Finally, E_0 is invertible, so the minimum of |E_0v| over the compact
unit circle is a positive number. Injectivity of J_i(t) defines the
map (9.1) unambiguously, and its operator norm on that actual image
satisfies exactly (9.2). These are finite-dimensional facts, and yield
no physical upper bound on that map.

## intuition
Close every finite lower-state row into a real triangular system on each nonzero twist component, then cancel an entire rank-one lower phase by one constant real vector. Compare the two resulting leading homogeneous amplitudes by an integer-power identity; endpoint flatness or two endpoint zeros contradict independent regular zero-arc data. Convert the resulting rank necessity to both original conormal sources through the complete triangular finite-jet map.
