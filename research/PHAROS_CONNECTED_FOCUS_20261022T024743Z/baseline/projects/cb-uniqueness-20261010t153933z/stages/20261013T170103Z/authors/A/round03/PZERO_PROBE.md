# The complete third-period diagonal on P identically zero

Stage11 A03, one separate probe. Execution backend: PHAROS.
AUTHOR_UNVERIFIED. Zero fact_submit authorization and zero calls.
This is a whole conditional formal/source proposition with its proof,
not a new claim that the original P-zero branch has been excluded.

## 1. Statement and exact original inputs

Fix k>0 and a unit direction d before selecting the two original CB
obstacles D_1,D_2, with complete connected smooth embedded one-sided
walls Gamma_j, path-connected material and connected own exteriors G_j.
The normal nu_j points from D_j into G_j.
The prescribed coefficient-one plane is p=exp(ik d.x), its complete
outgoing responses are U_j=p+s_j, and FF4 means
s_j(R omega)=exp(ikR)F_j(omega)/(4pi R)+O(R^-2). Only E, the unbounded
common exterior component, is identified by equal far fields.

Impose the exposed orthogonal closed-curve, nowhere-zero-twist and D0
hypotheses of accepted aa913544e84338bb, with its entire original wall
germs, but NOW assume its second-period polynomial P is identically
zero. To fix every local object, orient s modulo L on the curve gamma
by T=nu_1 cross nu_2; put e_1=nu_2,e_2=nu_1 and

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1,
    rho=xX+yY, Jrot=-Y partial_X+X partial_Y,
    D=partial_s-tau Jrot, beta=D rho, Kc=x^2+y^2.

The two full walls in gamma+X e_1+Y e_2 are (t,f_1(s,t)) and
(-f_2(s,t),t). Write f_(i,a)=[t^a]f_i, with a>=2 and factorials
included; all are actual smooth periodic functions. Set

    delta=f_(1,3)+f_(2,3), psi(s)=integral_0^s delta/tau,
    psi(L)=0, w=exp(2psi),
    h_j=sqrt(|tau(0)|/|tau(s)|)exp(-(j+1)psi),
    c_j=j(j+2)tau/(j+1),
    L_j v=c_j[v'-(h_j'/h_j)v],        j=2,4,6,... .

Let J_form be the real vector space of smooth periodic homogeneous
transverse towers W=sum W_l which satisfy both complete wall zeros
and the conjugated Helmholtz equation

    [Delta_perp+D((1-rho)^(-2)D)+k^2+Kc/(4(1-rho)^2)
         +(D beta)/(2(1-rho)^3)+5 beta^2/(4(1-rho)^4)]W=0.

Its degree-raising coefficients for a>=0 are

    Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
      +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)D beta/4
      +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).

Here Delta_perp=partial_X^2+partial_Y^2. Zero-prefactor terms are
omitted before powers are read. Products
differentiate the full expression to their right. Put H_l=Im(X+iY)^l,
C_l=Re(X+iY)^l and sigma_l=(-1)^(l/2) for even l. Put
zeta=X+iY, zetabar=X-iY. Define the real harmonic-free
inverse I on zeta^a zetabar^b by division by
4(a+1)(b+1) and multiplication by zeta zetabar.

The following is the accepted complete interval construction, stated
here to specify the new matrix. Start W_0=W_1=0, and use ray vectors
v_1=(1,0),v_2=(0,1),w_1=(0,1),w_2=(-1,0). Given lower sections, put

    F_l=-sum_(a=0)^(l-2) Q_a W_(l-2-a),
    S_(i,l)=[t^l]sum_(v<l)W_v(s,t v_i+f_i(s,t)w_i),
    W_l^0=I(F_l)+[-S_(1,l)-I(F_l)(v_1)]C_l,
    R_l=integral_0^(pi/2)sin(l theta)F_l(s,cos theta,sin theta)dtheta
                                 +l(S_(1,l)-sigma_l S_(2,l)).

Odd sections have the unique additional H_l coefficient enforcing
the second ray value. At even l append B_l H_l, construct its full
next odd response, and let R_(l+2)^0 be the next residual with B_l=0.
For a scalar b_l define

    Pi_l=integral_0^L R_(l+2)^0/(c_l h_l),
    B_l=h_l[b_l-integral_0^s R_(l+2)^0/(c_l h_l)].       (1.1)

Rebuild W_l and W_(l+1) with this entire function before advancing.
Every scalar sequence (b_2,b_4,...) defines an interval tower, whose
periodicity must still be imposed. Forced functions are never set to
zero merely because their homogeneous scalar constants are zero.

For every positive even n take the normalized origin h_n H_n and
zero lower sections. In pass one set the degree n+2 free harmonic
to zero and construct through n+3. In pass two restore z_n(C), set
the degree n+4 free harmonic to zero and rebuild through n+5. Let
E_n^(1),E_n^(2)(C),E_n^(3)(C,C4) be the accepted complete finite raw
residuals divided respectively by (n+4)h_n,(n+6)h_n,(n+8)h_n, with
full successive forced functions

    z_n(C)=h_(n+2)[C-(n+3)/(n+2)integral_0^s(w/tau)E_n^(1)],
    y_n(C,C4)=h_(n+4)[C4-(n+5)/(n+4)
                                    integral_0^s(w^2/tau)E_n^(2)(C)].

The D0 condition is O_n^(1)=0 for all positive even n, where
O_n^(1)=(n+3)/(n+2)integral_0^L(w/tau)E_n^(1). The second periods
are D_n=(n+5)/(n+4)integral_0^L(w^2/tau)E_n^(2)(0). Their accepted
polynomial satisfies D_n=n(n+5)P(n)/[(n+4)(n+1)(n+3)(n+5)]. Thus
P identically zero means precisely that every D_n is zero.

In the third pass set the degree n+6 free harmonic to zero and rebuild
all sections through n+7 using z_n and y_n. The WHOLE final source is

    F_(n+8)=-Q_0W_(n+6)-Q_1W_(n+5)-Q_2W_(n+4)
             -Q_3W_(n+3)-Q_4W_(n+2)-Q_5W_(n+1)-Q_6W_n.

Write G_8=F_(n+8)/h_n on the unit transverse circle, with cosine
coefficients G^c_(8,q) at frequency n+q, and write
U_(1,8)=S_(1,n+8)/h_n, U_(2,8)=S_(2,n+8)/(sigma_n h_n). Then

    E_n^(3)=U_(1,8)-U_(2,8)
       +G^c_(8,-6)/(14(n+1))+G^c_(8,-2)/(10(n+3))
       +G^c_(8,2)/(6(n+5))+G^c_(8,6)/(2(n+7)),
    K_n=(n+7)/(n+6)integral_0^L(w^3/tau)E_n^(3)(0,0). (1.2)

Coincident signed modes are added and zero sine modes are zero; these
are the full degree polynomials, not a selected angular truncation.
On the present P-zero layer both lower periods vanish at every origin.
All z_n,y_n are periodic and the two old-constant responses of K_n
vanish by aa913544e84338bb(S14). The functions themselves remain.

For positive even i<j define A3_(j,i) as Pi_(j+6) in the complete
interval column b_i=1, all other scalar b's zero, through degree j+8.
The preceding prescriptions define a rational family K(z) whose value
at every positive even n is K_n. Let

    Delta(z)=product_(a=1)^7(z+a),
    Q3(z)=Delta(z)^9 K(z).

The proposition below proves that Q3 is a real polynomial; the
exponent nine is a deliberately crude clearing denominator, not a
new root optimization. Assume for the finite conclusions that Q3
is not the zero polynomial. Let its positive even zeros be
B3={m_1<...<m_t}. Process even j in increasing order through m_t:

    K_j b_j+sum_(i<j)A3_(j,i)b_i=0.                    (1.3)

At a nonzero K_j substitute its unique solution for b_j into all
descendants. At a zero K_j retain b_j=lambda_a and retain the full
equation on earlier lambda's as row a of a t-by-t matrix M3. Zero
rows remain. For t=0 use the empty matrix. This is a finite exact
construction conditional on the complete root set, not a numerical
root search or a decision algorithm for arbitrary smooth data.

**Proposed proposition.**

(a) On the entire interval parameter space,

    Pi_2=Pi_4=Pi_6=0,
    Pi_(j+6)=K_j b_j+sum_(i<j)A3_(j,i)b_i.             (1.4)

There are no b_(j+2), b_(j+4), b_(j+6) terms. Formula (1.4) retains
all forced state and all higher free constants.

(b) Q3 is a polynomial (one coarse bound is degree at most 75).
Thus either K_n=0 for all positive even n, or its positive even zero
set is finite. On changing the marked origin from 0 to b on the
same oriented curve, every K_n is multiplied by exp(-6psi(b))>0.
This does not change its zero set.

(c) If Q3 is not zero, the complete formal space satisfies

    J_form isomorphic over R to ker M3,
    dim_R J_form=N3:=t-rank M3.

The matrix uses terminal degree m_t+8. After processing the row
indexed by j, coefficients through j+1 are stabilized; exactly the
three later scalar constants b_(j+2),b_(j+4),b_(j+6) remain pending.
Every completed coefficient is smooth periodic with all derivatives
matching at the endpoints. No convergence estimate is asserted.

(d) Let C be the space of all smooth complete common Dirichlet field
pairs, equal on E and with no growth restriction. Let I_com be all
entire Helmholtz inputs with matched outgoing responses for this pair.
Then

    dim_C C=dim_C I_com<=N3.

In particular N3<=1 excludes the original equal-data pair on this
P-identically-zero branch. If the prescribed far fields are equal
and N3=2, with common far field F and original normal sources
q_j=partial_nu_j U_j, the entire source space
is exactly

    I_com=span_C{p, exp(-ik d.x)-i c H_(JF)},
    q_j[a]=alpha q_j+beta bar q_j,
    a=alpha p+beta[exp(-ik d.x)-i c H_(JF)],
    c=k/(8pi^2), (JF)(omega)=bar F(-omega).

For H_T(x)=<T,exp(ik omega.x)> the complete angular common kernel is
span{delta_d,delta_-d-i c (JF)domega}, with zero L^2 intersection and
no second unit-plane direction. These conclusions refer to all
actual complete sources and all entire inputs, not just the two
chosen formal jets.

This is a finite third-diagonal consumer when the third family is
nonzero. It asserts neither automatic nonvanishing of Q3 nor an
automatic bound N3<=1. Q3 identically zero remains an uncovered
deeper-degenerate branch; it is not assigned a finite root count.

## 2. Proof of the delayed diagonal with all lower state

The entire interval construction (1.1), its raw equation
L_l B_l+R_(l+2)^0=0 and the identification of its scalar periods are
accepted in aa913544e84338bb, assertions 1--2 and proof Section 6.
Those assertions explicitly remain valid for P identically zero.

Every section is linear in the scalar constants and involves only
constants at its own or earlier degree. In Pi_(j+6), the last
possible earlier constant is b_(j+4); its own b_(j+6) does not enter
the raw forcing. Changing b_(j+4) starts exactly the normalized
first-period chain at origin j+4, so its coefficient is
O_(j+4)^(1)=0. Changing b_(j+2) starts the FULL second-period chain:
its next forced function is z_(j+2)(0), with its entire odd response.
Its coefficient is D_(j+2)=0 because P is identically zero.

Changing b_j starts the complete third chain at origin j. In this
unit interval column the degree j+2 function is z_j(0), not zero,
and the degree j+4 function is y_j(0,0), not zero. Their every
derivative and odd response are propagated before the raw degree
j+8 source is formed. The resulting period is precisely (1.2).
Its coefficient is K_j. All earlier constants give the A3_(j,i)
defined from the same full interval columns. This proves (1.4) on
the entire parameter space, without first declaring any individual
column periodic. Pi_2=0 by the leading homogeneous transport,
Pi_4=b_2 O_2^(1)=0, and Pi_6=b_2 D_2+b_4 O_4^(1)=0.

In particular the C-response vanishes only AFTER the full period;
pointwise E_n^(3)(C,C4) still changes by the shifted complete old
forcing. Nothing in the proof replaces its primitive or any Q_a
action by a homogeneous substitute.

## 3. All-origin rationality is finite symbolic algebra

This step is a written all-parameter argument, not interpolation from
sampled origins. Normalize each degree n+j section by h_n, and use
the accepted tagged cosine/sine arrays at frequencies n+q. The
transport operator on a pair (u,v) at q is

    T_q(u,v)=(u'+ell_n u-tau(n+q)v,
              v'+ell_n v+tau(n+q)u),
    ell_n=-tau'/(2tau)-(n+1)delta/tau.

It is polynomial of degree at most one in n; a Q_a applies at most
two such factors. Multiplication by rho, beta or D beta only shifts
the finite offset list and uses coefficients independent of n.
At relative degree j a nonharmonic inverse has denominator

    (j-q)(2n+j+q)=2(j-q)(n+(j+q)/2),
              q=2-j,4-j,...,j-2.                     (3.1)

For 2<=j<=7 its variable factor is one of n+1,...,n+6.
The h-th wall displacement has a coefficient polynomial of degree
at most h in n: it is the coefficient of the appropriate powers in
(1+iu)^(n+(j+q)/2)(1-iu)^((j-q)/2). This includes every binomial
wall term through degree nine. The explicit projections in (1.2)
and its preceding passes divide only by n+1,n+3,n+5,n+7. The two
restored primitive factors divide by n+2 and n+4, and the final
period factor divides by n+6. Ratios h_(n+2a)/h_n=w^(-a) are
independent of n. Differentiation, integration and fixed-origin
primitives act only on the coefficient functions, not on n.

Hence the entire finite expression for K lies in the coefficient
algebra generated by geometric smooth functions, their derivatives
and the specified integrals, with n adjoined and with only n+a,
1<=a<=7, inverted. Its final coefficients are real numbers.

For a concrete coarse denominator audit, record a pair (m,p) for a
normalized family if multiplication by Delta^m is polynomial and
its rational growth at n=infinity is O(n^p). The following bounds
follow by the preceding finite operations. They are upper bounds,
not claims that any displayed leading coefficient is nonzero.

    first pass:
      V0 (0,0), V1 (0,1), V2 (1,2), V3 (1,3),
      E1 (2,4), z_n(0)/h_n (3,4);
    second pass with full z restored:
      V2 (3,4), V3 (3,5), V4 (4,6), V5 (4,7),
      E2 (5,8), y_n(0,0)/h_n (6,8);
    third pass with full z and y restored:
      V4 (6,8), V5 (6,9), V6 (7,10), V7 (7,11),
      E3 (8,12), K (9,12).

Here Vj denotes the complete normalized relative degree-j array in
the indicated pass. To verify each entry, a transverse inverse
adds at most one denominator and subtracts one from the growth
degree after a Q_a adds at most two; a lower-wall term from degree
l to degree j adds at most j-l to the growth degree and no variable
denominator. Each restored primitive adds at most one denominator
and its displayed ratio has degree zero at infinity. The final
projection adds at most one denominator. Maxima over the finite
sums give exactly these bounds. Thus Delta^9 K is polynomial, and
its degree is at most 7*9+12=75.

The tags remain valid at every actual n>=2. All denominators in
(3.1) are nonzero there. If opposite tags represent the same small-
n mode, they are added as polynomials, and a zero sine is zero.
Their inverse multipliers agree on the actual coincident polynomial,
as the harmonic-free inverse (1.1) requires. Therefore no small-
origin exception is hidden in the rational family. Nonphysical
values of n are only a device for this algebraic degree argument.

A nonzero real polynomial has only finitely many distinct zeros;
Delta is positive on all positive even n. This proves the claimed
dichotomy. The bound 75 is not used to claim a useful small root
count, and no computation or root search is performed.

For the marked-origin change, h_n is multiplied by the constant
h_n(b)^(-1), while w becomes exp(-2psi(b))w. Changing the basepoint
of the two restored primitives changes their full states by exactly
the old C,C4 responses. On P identically zero their completed third
period responses vanish by the accepted S14 laws. The leading
normalization cancels in E3, leaving just the new weight w^3.
Thus K_n changes by exp(-6psi(b)), as stated. This is a period
assertion, not a pointwise equality of the local forced densities.

## 4. Complete finite elimination and delayed stabilization

Assume Q3 is nonzero. Every formal periodic tower determines its
interval scalar sequence uniquely by b_l=B_l(0), because h_l(0)=1
and the primitives in (1.1) are based at zero. Conversely the
interval recursion determines all its pointwise sections uniquely
from those scalars. The accepted raw construction solves the PDE
and both wall equations at every degree. Its remaining requirement
is smooth periodicity of each complete coefficient.

By (1.4), process the scalar equations in increasing even j. At
K_j!=0 they uniquely assign b_j as a linear combination of earlier
scalars. At K_j=0 they impose a constraint only on earlier scalars
and leave b_j as an independent candidate parameter. All intermediate
nonzero-diagonal columns are substituted into all their descendants;
none is replaced by its homogeneous part. After the last zero m_t,
every subsequent K_j is nonzero, so there is no new condition on the
retained root parameters. The resulting finite matrix M3 is strictly
lower triangular, and its root coordinates are exactly those of ker M3.

To prove sufficiency rather than just a dimension upper bound, fix
lambda in ker M3, assign every root scalar its prescribed component,
and recursively assign each nonroot scalar by (1.3). The three
startup periods vanish, and (1.4) then makes every later Pi_l zero.
Induct on even l in (1.1). If all previous sections are smooth
periodic, the provisional source and next odd response are finite
derivatives and polynomial operations on those sections and the
original periodic geometry. Their forcing R_(l+2)^0/(c_l h_l) is
smooth periodic. Its primitive has matching endpoint values exactly
when Pi_l=0; all its positive-order derivatives match because the
integrand and all its derivatives do. Multiplying by h_l and
rebuilding W_l,W_(l+1) completes the induction. The base is
B_2=b_2 h_2. Thus the whole constructed tower lies in J_form.

The delayed scheduling is explicit. At the row indexed by j, with
terminal degree j+8, b_j has just been assigned or retained as a
root coordinate. The constants b_(j+2),b_(j+4),b_(j+6) already
present in the longer interval list remain pending. They do not
affect this period by (1.4). A section of degree at most j+1 uses
none of them, and is now stabilized. For any finite cutoff l,
processing all even j<=l fixes every constant entering that cutoff,
using terminal degree at most l+8. Later assignments alter only
higher sections. These compatible finite lists have a coefficientwise
inverse limit, the smooth periodic tower just constructed. There is
no convergence of the transverse series asserted.

If every root scalar is zero, all other scalars and then every
section are zero. If the root set is empty the same induction
starts at b_2=0 and gives only the zero tower. This proves both
directions of the isomorphism and the nullity formula.

## 5. The endpoint is the actual whole-source restriction

Here the proof is provided within this probe rather than taking the
unverified A03 source manuscript as a predecessor. A complete common
field pair gives common one-sided jets on the exposed common sector.
Conjugating by the real positive (1-rho)^(1/2) inserts its jets into
J_form. If its tower is zero, all full jets vanish at a curve point.
The general boundary finite-order argument in accepted
2c98210dc59fde04, proof Section 2, applied to each real component,
forces that component to vanish in its connected own exterior.
Thus C injects into the complexification of J_form and has dimension
at most N3. The original real phases remain independent by their
cosine/sine coefficient-one asymptotics at infinity.

For this source proof define
S_j^+q(x)=integral_Gamma_j exp(ik|x-y|)q(y)/(4pi|x-y|)dS_y,
and let S_j^- use exp(-ik|x-y|) instead; Phi_k(z)=exp(ik|z|)/(4pi|z|).
For every such field pair V let q_j=partial_nu_j V_j. The zero
extension satisfies (Delta+k^2)Vtilde_j=q_j delta_Gamma_j. Therefore
a_j=Vtilde_j+S_j^+q_j is entire, using the source sign and regularity
in accepted edce6d1507222d53, proof Sections 0--2. Their difference
is entire and equals an outgoing compact-layer difference outside
an enclosing ball, since the actual fields match there. Its zero
whole-ball imaginary Green flux forces zero far field, and outgoing
uniqueness gives a_1=a_2. Conversely a common entire input has this
representation and gives a unique common field pair. This proves
dim I_com=dim C, retaining the complete wall source and every interior
zero mode, with no growth hypothesis on the original common fields.

If N3<=1, two independent actual phases cannot fit, which excludes
the prescribed equal-data pair. If N3=2, the actual common space is
exactly the span of U and bar U. The FF4 source identities give

    U_j=p-S_j^+q_j,
    bar U_j=bar p-S_j^-bar q_j
        =[bar p-i c H_(JF)]-S_j^+bar q_j,

because Phi_k-Phi_-k=i c integral_S2 exp(ik omega.(x-y)). Thus the
entire inputs of these two columns are exactly the pair in part (d),
and all common sources have its same two scalar coefficients.

For completeness H_T is injective on distributions: a zero entire
function annihilates all angular monomial moments by derivatives at
x=0; the rotation-invariant polynomial kernels
(m+1)/(4pi)((1+omega.eta)/2)^m approximate every smooth test in
C-infinity (unit mass, concentration at eta, and commutation with
every rotation derivative). Hence all distributional pairings vanish.
This gives the stated exact distribution kernel. A nonzero original
F is forced by outgoing uniqueness and the impossible zero trace of
p alone. Therefore the smooth correction is nonzero. Comparing the
two distinct point masses d,-d proves the zero L^2 intersection and
excludes the bare opposite plane and all other unit planes.

The proposed result is consequently an all-origin restriction of
the actual source image on this separate P-zero branch, not just a
numerator degree or one extra necessary integral. It is still
conditional on the first nonzero complete period being the third
and on the calculated nullity test for any exclusion.

## 6. Direct screens of the still-unpaid rigidity

Two direct attempts to turn this consumer into an automatic original-
pair exclusion do not close.

First, old-constant independence does not prove K_j!=0. The complete
accepted source extraction is

    K_n=n(n+7)/(n+6)[J9+B_n^(3)],
    J9=integral(w^3/tau)(f_(1,9)-f_(2,9)),

and B_n^(3) contains the full two restored primitive states. Its
eighth-wall part is exactly 6 integral(w^3/tau)
[f_(2,2)f_(1,8)+f_(1,2)f_(2,8)]. D0 and P=0 are constraints through
lower wall orders, so they provide no prescribed value of these
actual eighth/ninth coefficients. The displayed sum has no supplied
sign, and the remaining lower-state terms have not been shown to
be positive. This diagnoses a missing argument; it does not prove
that a physical pair can realize Q3=0. No wall is altered here.

Second, even Q3 nonzero only gives the exact matrix M3. If its nullity
is at least two, every later nonzero third-diagonal row fixes its own
pending scalar and does not decrease that nullity. The sufficiency
proof in Section 4 makes this failure precise: appending further
rows of this same complete recurrence cannot manufacture an extra
constraint. An actual-source realizability argument would still be
needed, just as on the prior P-nonzero branch.

A minimal logical screen of the automatic-nonvanishing claim remains
inconclusive: no permissible complete original geometry with P=0 and
Q3=0 has been constructed or excluded. Formal arbitrary assignments
of scalar periods are not treated as realizable geometries. The
probe therefore does not mark that claim refuted or proved. Its
conditional classification is the delimited author result; its
first unpaid arrow is a full-source/geometric reason forcing
Q3 nonzero with N3<=1, or a contradiction on the resulting actual
source subspace. Repeating another higher-degree period without
such a mechanism is not recommended.

Accepted predecessors used: aa913544e84338bb, 2c98210dc59fde04,
edce6d1507222d53. No unaccepted note or external result is a premise.
No computation, root search, radius search, material extension,
physical counterpair or additional illumination is performed.
General CB/SC/N/X and the remaining P-zero degeneracy stay OPEN.
