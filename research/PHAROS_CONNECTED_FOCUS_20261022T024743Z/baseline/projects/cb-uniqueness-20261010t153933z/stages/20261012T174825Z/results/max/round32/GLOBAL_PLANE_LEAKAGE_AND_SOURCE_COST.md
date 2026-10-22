# B32 — global plane leakage and its complete original-source cost

Worker max, controlled round32, Stage07. Execution backend: PHAROS.
AUTHOR / UNVERIFIED throughout except for the explicitly cited accepted
fact. No fact submission or helper is authorized or used. This is one
integrated proof attempt, including its source comparison and limitation.
It proves no A1/A2 or general N/X/CB/SC uniqueness claim.

## 1. Original fields, complete filled domains, and conventions

Fix the original k>0, unit d in R^3 and coefficient-one plane

    p(x)=exp(ik d.x), L=Delta+k^2, T=partial_d-ik.

Let D_1,D_2 be the original nonempty bounded smooth one-sided obstacles,
with connected own exteriors G_j=R^3 minus closure(D_j). For the CB
application their materials and complete boundaries Gamma_j are also
connected. Put U_j=p+s_j, LU_j=0 in G_j, U_j=0 on all Gamma_j, and assume
the outgoing s_j have identical complete complex FF4 far field F:

    s_j(r omega)=exp(ikr)F(omega)/(4pi r)+O(r^-2).

Let E be the unbounded component of G_1 intersect G_2. Accepted fact
edce6d1507222d53 supplies equality U_1=U_2 on E, the complete own-wall
source and Green conventions, and the force/optical/derivative identities
used below. No equality on a bounded common-fluid component is assumed.
The material-outward normals are nu_j, q_j=partial_nu_j U_j, and
delta_j=d.nu_j. All original-wall integrals below include every point,
including zeros of q_j. Define

    v_j=T U_j=T s_j,        gamma=k/(16pi^2),
    t(omega)=d.omega,       w(omega)=1-t(omega),
    A(omega)=-ik w(omega)F(omega),
    E_D=gamma integral_S2 |A|^2,
    Fwd=2 gamma k integral_S2 w |F|^2.

Here v_j is minus the field called v_D in the accepted fact; E_D is
unchanged. In particular its accepted complete-wall/source identities are

    integral_Gamma_j delta_j |q_j|^2 = -Fwd,
    Im F(d)=gamma ||F||^2,
    Fwd-E_D/k
       = k^2/(16pi^2) integral_S2 [1-t^2]|F|^2 > 0.       (1.1)

For each j put O_j=G_j minus closure(E). These bounded open filled sets
include all hidden fluid on that side. An empty O_j is allowed and all
its integrals are zero. If D_1 differs from D_2 at least one O_j is
nonempty: smooth one-sided obstacles are regular open sets, so distinct
ones have an open material piece in at least one other's own exterior.
For a nonempty O_j the restriction u_j=U_j|O_j is nonzero and
belongs to H_0^1(O_j), with L u_j=0. This interface is rederived here,
rather than imported as a verified statement from A29.

Indeed boundary(O_j) is contained in Gamma_1 union Gamma_2, so it has
volume zero. U_j vanishes at its own wall. At boundary(E) inside G_j it
equals the other field from E, and that other field has zero trace on its
original wall. Thus u_j is zero on the entire boundary of O_j. Smoothness
on compact subsets of the own exterior up to its smooth zero wall makes
the zero extension of U_j across that wall locally Lipschitz. Consequently

    |u_j(x)| <= C_j dist(x,boundary(O_j)).

Distance cutoffs removing an epsilon boundary strip converge to u_j in
H^1: the cutoff gradient is O(1/epsilon), canceled by this bound, and the
strip volume tends to zero. The cutoff functions can be approximated by
smooth compactly supported functions in O_j. This proves H_0^1 without
any Lipschitz or finite-component assertion about the filled boundary.
The PDE then gives the variational eigen-equation. Nonzero follows from
unique continuation in the connected own exterior and the nonzero plane
at infinity. No analytic collar or special crossing geometry is used.

Inner products are (f,g)=integral conjugate(f)g. On a bounded open O let
A_O be the positive variational Dirichlet Laplacian, L_O=k^2-A_O,
H_O=ker L_O, Pi its entire orthogonal projection, Q=1-Pi and

    R=(L_O|H_O-perp)^(-1) Q.

The embedding of H_0^1(O) into L^2 is compact by zero extension into a
fixed ball. Thus H_O has finite dimension and the complement inverse is
bounded. Its actual spectral distance
g_O=dist(k^2,spec(A_O) minus {k^2})>0 is retained; no smallness,
uniform spectral gap, or nonresonance is assumed. Every assertion involving
u,Pi,R below uses the full O and the entire multiplicity of k^2.

## 2. Product domains and a quantitative full-eigenspace loss

Write ell=d.x and m_a=exp(i a k ell), a real. A bounded smooth multiplier
with bounded first two derivatives preserves H_0^1(O). If z is in the
variational operator domain, Delta z is L^2, and the weak product formula
shows that the multiplied function is still in that domain. This avoids
assuming H^2 regularity at the filled boundary.

For a nonzero u in H_O, coordinate multiplication therefore gives

    L_O(ell u)=2 partial_d u,
    Pi partial_d u=0.                                    (2.1)

Pairing with EVERY eigenvector proves the second assertion. In particular
(u,partial_d u)=0, including its imaginary part. Set N=||u||^2 and
X=||partial_d u||^2. The eigen-equation gives

    0 <= X <= k^2 N,       ||grad u||^2=k^2 N.

For a nonzero a define z_a=m_a u, f_a=L_O z_a, h_a=Q z_a. Directly,

    f_a=m_a(2iak partial_d u-a^2 k^2 u),
    Pi f_a=0,             h_a=R f_a,
    (z_a,f_a)=-a^2 k^2 N,
    ||f_a||^2=4a^2 k^2 X+a^4 k^4 N.                     (2.2)

The cross terms vanish by (2.1), rather than by a real-eigenfunction
assumption. Since (z_a,f_a)=(h_a,f_a), Cauchy--Schwarz yields

    ||Q m_a u||^2 >= a^2 k^2 N^2/(4X+a^2 k^2 N)
                   >= a^2 N/(a^2+4),
    ||Pi m_a Pi||^2 <= 4/(a^2+4).                       (2.3)

Thus the original multiplication by p has compression norm at most
2/sqrt(5). This is an explicit bound, not an unnamed finite-dimensional
constant. Its source in terms of the actual v=T u is

    L_O(pu)=p(2ik v-3k^2 u).                            (2.4)

In particular multiplication by p does not preserve the PDE or the
coefficient-one incident term. The additional term in (2.4) cannot be
dropped. We use the following reflected modulation for the source test.

Let Jz=p^2 conjugate(z). It is an antiunitary involution of L^2, and
ordinary conjugation preserves H_O. Taking a=2 in (2.3) gives

    ||Pi J Pi|| <= 1/sqrt(2).                           (2.5)

There is also a direct strictness check: if u and Ju both solved L=0,
the product identity below would force T u=0. The zero extension of
p^-1 u is compactly supported H^1 with derivative zero in direction d;
its one-dimensional slices are constant and compactly supported, hence
zero. This check uses the zero Dirichlet trace, not derivative closure of
an incidence space. Estimate (2.5) is stronger than that strictness check.

## 3. The entire projected defect, resonant correction, and positive energy

For the nonempty filled domains, put u=U_j|O_j, v=v_j|O_j, and w_0=Ju.
The subscript distinguishes w_0 from the angular weight w.
Product differentiation gives exactly

    f=L_O w_0=4ik Jv,     Pi Jv=0,
    h=Q w_0=4ik R Jv,    Pi v=-ik u.                    (3.1)

To check the sign, partial_d conjugate(u)=conjugate(v)-ik conjugate(u).
The term 4ik times -ik cancels -4k^2 from Delta p^2, leaving (3.1).
The conjugation of the scalar 4ik is never suppressed in a pairing.

The complete source norms and energy are

    ||v||^2=X+k^2N,
    ||f||^2=16k^2(X+k^2N),
    ||h||^2 >= k^2N^2/(X+k^2N) >= N/2,
    ||Pi w_0||^2 <= NX/(X+k^2N) <= N/2,
    ||grad h||^2-k^2||h||^2=4k^2 N.                     (3.2)

Indeed (w_0,Jv)=(v,u)=ikN, so (w_0,f)=-4k^2N.
The eigenprojection is orthogonal for the Helmholtz form as well as in
L^2. This proves the last identity and the leakage bound by the same
Cauchy argument as in Section2.

For a complete orthonormal Dirichlet eigenbasis e_l, A_O e_l=lambda_l e_l,
these are the exact complement formulas

    h=4ik sum_(lambda_l != k^2)
             (e_l,Jv)/(k^2-lambda_l) e_l,
    ||h||^2=16k^2 sum_(lambda_l != k^2)
             |(e_l,Jv)|^2/(lambda_l-k^2)^2,
    16k^2 sum_(lambda_l != k^2)
             |(e_l,Jv)|^2/(lambda_l-k^2)=4k^2N.          (3.3)

All lower and upper eigenvalues occur in the last SIGNED sum. The zero
projection is explicitly present in (3.1)-(3.2). The standard finite
bound ||h||<=4k g_O^(-1)||v|| is valid but has no asserted small constant.

The actual correction needed to compare to the original source is

    e=w_0-u,       L_O e=f,       Qe=h,
    ||Pi e|| >= (1-1/sqrt(2))||u||,
    ||e||^2 >= (2-sqrt(2))N,
    (e,f)=-4k^2N.                                       (3.4)

Thus returning the modulated field to u costs a nonzero resonant
correction as well as its entire complement. It is not a fixed point
of the compressed modulation.

There is a useful completely real expression for this same cost. Define

    U_j/p=a_j+i b_j,              a_j,b_j real,
    e_j=J U_j-U_j=-2ip b_j.                             (3.5)

On O_j both a_j and b_j have zero trace. For any region in G_j, pointwise,

    |grad e_j|^2-k^2|e_j|^2=4|grad b_j|^2.              (3.6)

On the filled domain, writing N_j=||u_j||^2 and
X_j=||partial_d u_j||^2, equations (3.2)-(3.4) give

    integral_Oj |grad b_j|^2=k^2N_j,
    integral_Oj |v_j|^2=X_j+k^2N_j,
    integral_Oj [2|grad b_j|^2-|v_j|^2]
           =k^2N_j-X_j=||grad_(d-perp)u_j||^2 >= 0.     (3.7)

For nonzero u_j the last quantity is strictly positive: otherwise the
zero extension has zero transverse gradient, is constant on almost every
transverse plane, and compact support forces it to be zero. One can also
check (3.7) in the gauge equation Delta(a+ib)+2ik partial_d(a+ib)=0:
testing its bilinear version by a+ib gives equal gradient energies for
a and b, while (2.1) gives their sum as 2k^2N_j. No choice of the plane's
phase or coefficient is being made in this calculation.

## 4. Original q source, weak conormal pairing, and the tempting cancellation

All the entries above have their actual source, without a new density.
With Phi(x)=exp(ik|x|)/(4pi|x|), L Phi=-delta_0, accepted
edce6d1507222d53 gives on each own exterior

    U_j=p-S_jq_j,
    S_jq_j(x)=integral_Gamma_j Phi(x-y)q_j(y)dS_y,
    v_j=-T S_jq_j,
    f_j=-4ik p^2 conjugate(T S_jq_j).                   (4.1)

Consequently (3.3) is a definite full-source quadratic in this particular
q_j. Its coefficient is (e_l,p^2 conjugate(-T S_jq_j)); no free source
or chosen resonant amplitude appears. These coefficients are L^2 volume
pairings of the actual smooth field, so no unsupported interchange at a
singular surface kernel is required. In addition

    N_j=integral_Oj |p-S_jq_j|^2,
    X_j=integral_Oj |ikp-partial_d S_jq_j|^2.             (4.2)

For z in Dom(L_O) and eta in H^1(O), define the full weak conormal form

    B_O(eta,z)=(eta,L_O z)
                +integral_O grad(conjugate(eta)).grad z
                -k^2 integral_O conjugate(eta)z.         (4.3)

It is the pairing with the whole boundary conormal, not only an exposed
wall patch. If L eta=0 and z has zero Dirichlet trace, the last two terms
sum to zero. Thus on each full filled domain

    B_O(v,h)=4ik integral_O p^2 conjugate(v)^2,
    B_O(v,Pi w_0)=0.                                   (4.4)

On any smooth boundary face the integrand for w_0 is
(d.n)p^2 conjugate(partial_n u)^2, with n the outward filled-domain
normal. Formula (4.3) defines the complete expression without asserting
that all filled-boundary intersections form smooth faces. Neither the
complex square in (4.4) nor its real or imaginary part is a norm.

A possible attempt to obtain a positive forcing pairing tests against
Jv instead. It must keep the equation of that test field:

    L(Jv)=4ik J(Tv).

The exact interior Green difference for w_0=Ju is

    (Jv,Lw_0)-(LJv,w_0)
      =4ik [ ||v||^2+(u,Tv) ]=0.                       (4.5)

For the last equality, integrate T by parts with u in H_0^1:
(u,Tv)=(-Tu,v)=-||v||^2. This cancels the putative positive term on the
SAME actual field. The weak boundary identity in (4.5) is the complete
translation balance, not a wall-free coercive source identity. This is
a direct logical test of the proposed operation; no physical counterpair
or auxiliary density is constructed.

## 5. The full exterior correction retains the unit plane and is not outgoing

The same correction (3.5) is defined throughout each G_j. Crucially,
because the ORIGINAL plane coefficient is exactly one,

    J U_j=p+p^2 conjugate(s_j),
    e_j=p^2 conjugate(s_j)-s_j,
    L e_j=f_j=4ik Jv_j.                                (5.1)

The plane cancels in e_j by this exact identity, not by a new incidence.
It has zero trace on the complete own wall, but its forcing is noncompact.
For r large both original exteriors have the same e,v,f. Uniformly in
omega, with first spatial derivatives included in the remainders,

    e(r omega)=[exp(ikr(2t-1))conjugate(F)
                         -exp(ikr)F]/(4pi r)+O(r^-2),
    v(r omega)=exp(ikr)A/(4pi r)+O(r^-2),
    (partial_r-ik)e
       =-2ik w exp(ikr(2t-1))conjugate(F)/(4pi r)
                                                    +O(r^-2). (5.2)

These differentiated expansions follow by differentiating the accepted
compact smooth-wall source integral (4.1). They imply the exact positive
Sommerfeld defect

    lim_(R->infty) integral_SR |(partial_r-ik)e|^2
                       =4 E_D/k > 0.                   (5.3)

It would therefore be incorrect to treat J U as p plus an outgoing field,
or to use an outgoing homogeneous Green identity for e.

We give all the exterior quadratic costs. For any enclosing R_0 and
R tending to infinity, ordinary spheres are centered at the original
origin used for F and p; B_R={x:|x|<R}, S_R=boundary(B_R). Put

    Q_j^e(R)=integral_(Gj intersect B_R)
                          (|grad e_j|^2-k^2|e_j|^2).

Then

    Q_j^e(R)=4 integral_(Gj intersect B_R)|grad b_j|^2
                       =2 Fwd R+O(log R),
    integral_(Gj intersect B_R)|v_j|^2
                       =(E_D/k)R+O(log R),
    integral_(Gj intersect B_R)|f_j|^2
                       =16k E_D R+O(log R).             (5.4)

These costs are not finite outgoing energies. For completeness, any smooth
angular amplitude c satisfies

    integral_S2 exp(2ikr(t-1))c(omega)domega=O(r^-1).     (5.5)

Average c over rotations about d and integrate once in t from -1 to 1;
the average is smooth up to both endpoints. This proves (5.5) with its
endpoint terms retained. With z=p^2 conjugate(s), the leading real
Helmholtz energy of z-s is

    4k^2 w [ |F|^2
                 +Re(exp(2ikr(t-1))conjugate(F)^2) ]
                                      /(16pi^2 r^2).

Its nonoscillatory sphere integral is 2 Fwd. The oscillatory part is
O(r^-1) after sphere integration, and all differentiated remainder terms
contribute O(r^-1) there as well. Radial integration proves (5.4).
The other two formulas follow directly from the A expansion and |f|=4k|v|.
The constant term and O(log R) are allowed to depend on the unchanged
original geometry and source; they are not claimed small.

The signed flux and the full source-work pairing also have definite values:

    lim_R Im integral_SR conjugate(e)partial_r e
          =2 gamma integral_S2 t|F|^2
          =2 Im F(d)-Fwd/k,
    lim_R Re integral_SR conjugate(e)partial_r e=0,
    Re integral_(Gj intersect B_R) conjugate(e_j)f_j
          =-2 Fwd R+O(log R),
    lim_R Im integral_(Gj intersect B_R) conjugate(e_j)f_j
          =2 Im F(d)-Fwd/k.                            (5.6)

To see every cross term, the leading sphere integrand, after pulling
surface area back to the unit sphere, is

    ik/(16pi^2) {2t|F|^2
              -(2t-1)exp(2ikR(t-1))conjugate(F)^2
              -exp(-2ikR(t-1))F^2}.

Both oscillatory integrals tend to zero by (5.5); the nonoscillatory term
gives the flux in (5.6). Green on the own exterior truncation, using
e_j=0 on its complete inner wall, gives

    (e_j,f_j)_(Gj intersect B_R)
       =integral_SR conjugate(e)partial_r e-Q_j^e(R).

This proves the source-work formulas, including the forward optical term.
The limiting flux in (5.6) has no asserted sign. In particular neither
this flux nor the bulk forcing can be replaced by the outgoing norm E_D.

## 6. Mixed Green: the forward term is paid before cancellation

At every point of the complete own wall,

    v_j=delta_j q_j,
    partial_nu_j v_j=d_T.grad_Gamma_j q_j
                         -h_Gamma_j delta_j q_j-ikq_j,
    e_j=0,       partial_nu_j e_j=p^2 conjugate(q_j)-q_j. (6.1)

Here d_T=d-delta_j nu_j and h_Gamma_j=div_Gamma_j nu_j.
The first two formulas are minus the accepted v_D traces. The last
formula has no derivative-of-p contribution because U_j vanishes there.
Define the complex original-source wall moment

    C_j^p=integral_Gamma_j delta_j p^2 conjugate(q_j)^2.

For every sufficiently large R, Green gives, with the material-outward
wall normal and hence the negative inner fluid normal,

    4ik integral_(Gj intersect B_R) p^2 conjugate(v_j)^2
      = B_R(v,e)-C_j^p-Fwd,
    B_R(v,e)=integral_SR[conjugate(v)partial_r e
                                    -e partial_r conjugate(v)]. (6.2)

The Fwd term in this equation is indispensable: the complete own-wall
pairing is C_j^p-integral delta_j|q_j|^2=C_j^p+Fwd.

Here is its exact outer-sphere evaluation. For z=p^2 conjugate(s),
B_R(v,z) has leading integrand

    2ik t exp(2ikR(t-1))conjugate(A)conjugate(F)/(16pi^2),

whose integral tends to zero by (5.5). The forward endpoint also has
A(d)=0. The outgoing-outgoing part is

    lim_R B_R(v,s)=2i gamma integral_S2 F conjugate(A)
                 =-Fwd.

Since e=z-s, one obtains

    lim_R B_R(v,e)=Fwd,
    C_j^p=-4ik lim_R integral_(Gj intersect B_R)
                                      p^2 conjugate(v_j)^2. (6.3)

The integral in (6.3) is the spherical improper limit furnished by (6.2),
not an absolutely convergent exterior volume norm. The two appearances
of Fwd cancel ONLY after the full source and outgoing cross term have
been evaluated. No new opposite sign remains from this pairing.

## 7. Both walls and every hidden-fluid contribution

Use R enclosing both original materials. Up to sets of volume zero,

    Gj intersect B_R=(E intersect B_R) disjoint union O_j.

All e_j,v_j,f_j agree on E. The filled-domain calculations thus give
the exact finite-radius decompositions

    integral_(Gj intersect B_R)|grad b_j|^2
        =integral_(E intersect B_R)|grad b|^2+k^2N_j,
    integral_(Gj intersect B_R)|v_j|^2
        =integral_(E intersect B_R)|v|^2+X_j+k^2N_j,
    integral_(Gj intersect B_R) conjugate(e_j)f_j
        =integral_(E intersect B_R) conjugate(e)f-4k^2N_j. (7.1)

In particular each source-work contribution from O_j is the real,
evaluated value -4k^2N_j. The corresponding full filled energy is
4k^2N_j. Subtracting the j=1 and j=2 formulas retains exactly those
finite offsets, while the exterior divergence is common.

For an explicit accounting of hidden fluid, let

    H=(G_1 intersect G_2) minus closure(E),
    M_1=D_2 intersect G_1,       M_2=D_1 intersect G_2.

Then, up to original-wall sets of zero volume,

    N_j=integral_Mj |U_j|^2+integral_H |U_j|^2,
    X_j=integral_Mj |partial_d U_j|^2
                                +integral_H |partial_d U_j|^2. (7.2)

The two terms over H use their respective OWN fields. Their differences
are never replaced by zero. This includes every bounded component,
even if there are infinitely many.

Subtracting (6.3) on the two complete original walls removes only the
common E integral and gives the finite, source-sensitive identity

    C_1^p-C_2^p=-4ik [ integral_O1 p^2 conjugate(v_1)^2
                           -integral_O2 p^2 conjugate(v_2)^2 ],
    |C_1^p-C_2^p| <=4k [X_1+X_2+k^2(N_1+N_2)]
                    <=8k^3(N_1+N_2).                  (7.3)

The first bracket equals the two material-piece integrals plus
integral_H p^2(conjugate(v_1)^2-conjugate(v_2)^2). This is its exact
hidden-fluid term. Estimate (7.3) is an actual full-source bound by
(4.1)-(4.2), not a freely prescribed wall moment. It has no opposite
phase-current sign and is not an estimate by a strict fraction of Fwd.

There is also a compact distributional check of every surface and bulk
source. Extend U_j by zero in D_j, calling the result W_j; put
H_0=W_1-W_2 and mu=q_1 delta_Gamma1-q_2 delta_Gamma2. Then H_0 is
compactly supported H^1, LH_0=mu, and T H_0 is the compact L^2 function

    1_G1 v_1-1_G2 v_2.

There is no derivative delta here, because W_j has zero trace at its
wall. Multiplication and conjugation give the complete equation

    L(JH_0)=Jmu+4ik J(T H_0).                           (7.4)

For distributions, Jmu means multiplication by p^2 after conjugation.
Writing hats for Fourier transform with exp(-i xi.x), evaluate (7.4)
on the radiation sphere k omega. Let xi=k(2d-omega). Then

    widehat(Jmu)(k omega)
       =conjugate((k^2-|xi|^2)widehat(H_0)(xi))
       =-4k^2 w conjugate(widehat(H_0)(xi)),
    4ik widehat(J T H_0)(k omega)
       =+4k^2 w conjugate(widehat(H_0)(xi)).              (7.5)

They cancel exactly. Thus transforming only the two wall densities and
discarding the bulk defect would create a spurious radiating source.
The compact calculation keeps the hidden field U_1-U_2 inside H_0 and
uses the actual source equation, not extra off-shell measurements.

## 8. Exact comparison with E_D/k and the remaining A2 inequality

The calculation has transferred the full spectral loss to the original
source and has evaluated its exterior cost. To identify precisely what
is and is not supplied, define on the unchanged fields

    S_j(R)=integral_(Gj intersect B_R)
                                  [2|grad b_j|^2-|v_j|^2],
    S_E(R)=integral_(E intersect B_R)
                                  [2|grad b|^2-|v|^2].

Equations (3.7),(5.4),(7.1) prove

    S_j(R)=S_E(R)+||grad_(d-perp)u_j||^2,
    lim_R S_j(R)/R=lim_R S_E(R)/R=Fwd-E_D/k>0.           (8.1)

The complete bounded filled contribution is positive and finite. It
does not create an opposite sign; divided by R it tends to zero. Both
the Fwd growth coefficient and the E_D/k growth coefficient are carried
by the common unbounded exterior. Merely strengthening the compression
norm or the bounded-domain spectral gap does not change these identities.

For the A2 application, retain the exact accepted collar hypotheses and
the complete quantities C(s),L_j(s) in part6 of edce6d1507222d53. No such
collar is claimed for an arbitrary CB pair. That accepted identity is

    C(s)+L_j(s)=-Fwd.

Thus its proposed independent A2 lower bound

    L_j(s)>=-C(s)-E_D/k

is equivalent, on this same actual source, to Fwd<=E_D/k. The present
global multiplier realizes its exact unpaid comparison in either form

    lim_R S_E(R)/R <= 0,                                (8.2)

or, equivalently,

    lim_R Q_j^e(R)/(2R)
       <= (1/4) lim_R integral_SR |(partial_r-ik)e|^2.    (8.3)

The left side in (8.3) is Fwd and the right side is E_D/k, with EVERY
term evaluated in (5.3)-(5.6). An independent two-wall geometric proof
of (8.2) would be a contradiction to (1.1). None is supplied by the
bounded spectral loss: the exact filled term in (8.1) has the other
sign and only contributes a finite offset. The complete source moment
(7.3) is complex and bounded, not the signed exterior growth estimate
(8.2). Equation (4.5) shows why pairing the defect against its transformed
derivative cannot turn it into that estimate by discarding a bulk term.

This does not prove (8.2) impossible for a hypothetical distinct matching
pair. It identifies the additional physical comparison required for
this mechanism. No arbitrary outgoing test field is substituted for
the original source, and no statement about a uniform estimate on free
densities is used to reject an actual-pair estimate.

## 9. Scope, literature, and current result

The new complete author result consists of (2.3), the full projected
source and resonant/complement bounds (3.1)-(3.4), the source realization
(4.1)-(4.4), the non-outgoing cost and forward terms (5.3)-(6.3), and
the complete two-wall/hidden-fluid identities (7.1)-(8.3). These are
internal steps of one manuscript, not separately accepted facts.

The spectral algebra is related to the established exponential-multiplier
sum-rule method. The exact source read was Harrell and Stubbe, *Trace
identities for commutators, with applications to the distribution of
eigenvalues*, arXiv:0903.0563v1 (2009), Theorems2.1-2.2 and their proofs,
Section3 through Proposition3.1 and its proof, and the opening unitary
identities in Section6. Section3 explicitly includes the Dirichlet
Laplacian and unrestricted real modulation vectors. Its averaged spectral
first and second moments are the same mechanism as (2.2). Our single-field
calculation is proved above, including the full rough-domain product
check; the paper's abstract trace theorem is not needed as a black box.
No novelty claim is made for modulation or its spectral moment method.

Demirel and Harrell, arXiv:0911.1896v1 (2009), Theorem2.13 and the
exponential-multiplier step of the proof of Theorem2.11 were first read
as a pointer to that original source. Their graph vertex conditions
are not hypotheses imposed on O_j. Exact versions, searches, downloads,
and reading scopes are recorded separately in SOURCE_SCOPE_LEDGER.md.
Neither source supplies an original scattering-source or A2 estimate.

A29's finite joint-space realization, MAIN01 Section14, and the old
nested incidence conjugation note were read as exposed unverified
direction. This proof does not assume their acceptance, does not infer
derivative or pointwise-conjugation closure of an incidence space, and
does not use their local asymptotic transfer estimates.

Outcome: the requested complete source-sensitive leakage/defect analysis
is obtained at AUTHOR / UNVERIFIED scope. The universal compression gain
survives, but its actual source correction has the exact nonzero exterior
cost above. No A2, weaker actual-pair contradiction, or general CB/SC
uniqueness is established. Continuing this route would require a new
estimate on the common-exterior quantity (8.2), not another compression
constant, an unweighted radiation Gram, or deletion of the bulk defect.
