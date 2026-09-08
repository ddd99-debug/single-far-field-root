# Actual completed second-order contrast at the two-sphere base

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Candidate assembled from the complete first-order solution and complete
first-radiation reduction, with the new angular-symbol, ideal-sector,
and completed-transfer proofs. No verifier verdict is a premise.
The final theorem is for this prescribed first-order solution at this
two-sphere base; it is not unrestricted sound-soft uniqueness.

## 1. Exact data and the assertion

Set k=1. Let a<b be the first two positive zeros of j_1, let

    xi=a/b, beta=b^2/a, C=xi/[2b^2(1-xi^2)],
    A_a=C, A_b=C xi,
    gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a,
    chi_a^3=b^4/a, chi_b^3=b^3,
    kappa_R=sin(R)/R=cos(R), R=a,b.                       (1.1)

Use precisely the complete bounded first-order solution of
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, its standing comparison and
the explicit first radiation of FIRST_BORN_ACTUAL_REDUCTION.md.
Write f#(t)=conjugate(f(conjugate(t))) and Ev f=(f(t)+f(-t))/2.
The real completed output V acts after expansion in P_l':

    V(P_l')=nu_l P_l', nu_l=y_l(b)/y_l(a), l>=1,          (1.2)

with the prescribed finite real extension at any exceptional index.
Pi removes the l=1 component. The actual second-order defect N is
the one in SECOND_ORDER_RANGE_AUDIT.md. Its complete first-radiation
reduction is reproduced in Section 2, so (1.2) never acts separately
on two factors of a product.

Fix any compact angular interval 0<theta_1<=theta<=theta_2<pi/2,
and choose a slightly larger interval still inside (0,pi/2) for
holomorphic error estimates. Put

    t=T exp(i(pi/2+theta)),
    w=(i b^3t/4)^(1/3), arg(i b^3t/4)=-pi+theta.        (1.3)

The assertion is the uniform actual asymptotic

    Ev N(t)=K_b^0(t)(W_b^0)#(t)/w
              *{ B_*+O(1/w) },
    B_* =1/(kappa_a a xi^4)-1/(kappa_b b xi^2) < 0.      (1.4)

Here K_R^0 is the exact standing boundary function, and W_R^0 is the
entire function given by the exact first-radiation formula, not a
finite approximation or an allowed perturbation model. In particular

    K_b^0(t)=2i A_b b^3t exp(-ibt)[1+O(1/t)],
    (W_b^0)#(t)=-(gamma_b/(2sqrt(3))) w^3 exp(3w)
                                                   [1+O(1/w)]. (1.5)

Consequently N is not in E2, where E2 means an entire function bounded
globally by C exp(A(1+|t|)^(1/2)). The necessary central second-order
outgoing range condition at this base therefore fails for this exact
first-order plane direction. The conversion of this failure into any
statement about nonlinear families must retain the hypotheses of the
complete range theorem; no arbitrary shape family or obstacle pair is
classified by (1.4).

## 2. The complete actual load and its retained errors

The exact quantities in the first-radiation formula, in the large tail,
are

    d_l=l(l-1)/(2(2l+1)), p_l=(-i)^l,
    e_l^0=nu_l-nu_(l-2), Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a), s_l^0=-(Delta_(l-2)+Delta_l)/(2e_l^0),
    (Q_v s)_l=[(1+2d_l)v_l+(1+2d_(l-2))v_(l-2)]s_l
              +2d_(l-2)v_(l-2)s_(l-2)+2(1+d_l)v_l s_(l+2),
    I_l=-[(Q_v s^0)_l+(v_(l-2)j_(l-2)(a)+v_lj_l(a))/2]/e_l^0,
    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0,
    K_a^0=sum p_l f_l^0 P_l'', K_b^0=sum p_l nu_l f_l^0 P_l'',
    W_R^0=sum p_l w_(R,l)^0 P_l''.                       (2.1)

All actual finite conventions are retained. The full first-order
linear equation proves Re s-s^0 in A5 and Im s-I in A7, where Ar
means a bound CA^l/(l!)^r. This is the complete bootstrap using the
real and imaginary equations, not a finite inverse estimate. Its
entire version is F_R-K_R^0 in E5 and W_R-W_R^0 in E7.

Let mu_(R,l)=y_l'(R)/y_l(R), J_(R,l)^0=1/[R^2y_l(R)^2] in the large
tail, with the fixed finite real conventions. Superscripts 0 and 2
mean diagonal action in P_l and P_l'' respectively. Define

    D_R^0 f=(mu_R)^0((1-t^2)f)-(1-t^2)(mu_R)^2 f,
    Q_R^0 f=(J_R^0)^0((1-t^2)f)+(1-t^2)(J_R^0)^2 f,
    G_R^0=-sum (2l+1)i^l P_l/[R^2 y_l(R)],
    W_R^(p,0)=-sum (2l+1)i^l j_l(R)P_l/[R^2 y_l(R)^2].  (2.2)

The explicit even first radiation load is exactly

    q_R^B=-Ev{ -K_R^0 D_R^0(W_R^0)#
                 +W_R^0 D_R^0(K_R^0)#
                 +K_R^0 Q_R^0(K_R^0)#
                 +K_R^0 W_R^(p,0)+W_R^0 G_R^0 }/kappa_R. (2.3)

The full actual equation, not just its comparison, is

    Ev N=Pi(V q_a^B-q_b^B)+E3
               +finite sums of Pi V(U_j E_j) and Pi(U_j E_j), (2.4)

where each E_j is E7. The U_j are the explicit standing functions
K_R^0, G_R^0, D_R^0 K_R^0 and their # transforms, with possible fixed
polynomial factors. To check completeness, expand the exact even load

    -Ev{-F D W#+W D F#+F Q F#+W Q W#+F W^p+W F^p}/kappa.

An E5 real error times E3 is E3. An E7 radiation error times a standing
factor is retained in (2.4). The exact coefficient differences
C-mu in A4 and J-J^0 in A6 send the relevant radiation/standing inputs
to E7 when they must multiply a standing factor; the remaining products
are E3. The plane errors F^p-G^0 in E5 and W^p-W^(p,0) in E7 have the
same two possibilities. The term W Q W# is E3. These are all terms of
the finite substitution, which establishes the error list in (2.4).
The pure output replacement error is E5 and is included in E3.

## 3. Actual angular symbols and their sector consequences

The complete ANGULAR_SYMBOL_CLOSURE.md proves all the following
statements from the exact Bessel-symbol formulas and the finite
Legendre identities, including normally convergent infinite angular
tails and the O(exp(-Ln)) integer remainder for every fixed L.

First, every standing U_j in (2.4) has, for every sufficiently small
delta>0, an exact finite signed Mellin representation by polynomial
carriers P_q(t)exp(+-izqt), delta<=q<=1, with z<=beta at a and z<=b
at b, plus an entire error of exponential type at most delta z. The
endpoint atom of K_R^0 has mass 1 in its normalized ordinary Taylor
symbol. Thus on (1.3)

    K_R^0=2i A_R z_R^3t exp(-iz_Rt)[1+O(1/t)],
    (G_R^0)#=-2it exp(-iRt)[1+O(1/t)],
    D_R^0 K_R^0/K_R^0=O(1/t),                            (3.1)

where z_a=beta, z_b=b. Their opposite-carrier evaluations have
arbitrarily small linear exponential type on this sector. These are
finite-integral conclusions, not inferences from a bare O(1/l) tail.

Second, the entire functions (W_R^0)# and their D transforms have
global order at most 1/3, and satisfy on a slightly larger sector

    (W_R^0)#=-(gamma_R/(2sqrt(3))) w_R^3 exp(3w_R)
                                                      [1+O(1/w_R)],
    D_R^0(W_R^0)#/(W_R^0)#=2/(R w_R)+O(w_R^-2),        (3.2)

where w_R=(i chi_R^3 t/4)^(1/3) on the branch in (1.3). These
functions, and the nonzero transforms in (3.2), are zero-free for
large t there and have logarithmic derivatives O(|t|^-2/3).

Third, at the outer sphere the full Q and plane-radiation functions
obey

    Q_b^0(K_b^0)#/(W_b^0)#
              =(4A_b/gamma_b)[1-1/w+O(w^-2)],
    W_b^(p,0)/(W_b^0)#=O(w^-3).                         (3.3)

The Q function at a has cubic scale a b^2, strictly below chi_a^3;
the plane-radiation function there has cubic scale a^3. These functions
also have the actual uniform one-root estimates and their global
order-1/3 bounds.

The first correction in (3.3) is load-bearing. Its proof uses the
principal Taylor polynomials

    A4(n)=2n^4-7n^2/2+3n/2,
    B4(n)=4n^4-4n^3-n^2+n

for W# and Q(K^0)#, and the actual matching first endpoint densities
-3b^2/4. The two downwards Q tails first enter at inverse orders 3
and 7; the lower angular conversion enters at order 5. The D double
tail cannot change its first density 2/R. The complete ideal-sector
proof then gives D^3F/D^4F=1/w+O(w^-2) and the uniform Mellin endpoint
integrations. This identifies (3.3) with a total O(w^-2) error rather
than guessing it by a formal saddle substitution.

## 4. The completed output and standing-times-E7 errors

We give the exact use of output transfer. For every L>0 the localized
Volterra identity is

    V f=S_xi f+integral_0^L e^y m(y)S_(xi exp(-y))f dy+R_L f,
    S_s(P_l')=s^(l+1)P_l',                              (4.1)

where m is real entire on finite intervals and the coefficient
multiplier of R_L is bounded by C_L(xi exp(-L))^l. For every fixed
entire exponential-type input, choosing L sufficiently large bounds
R_L f by C_epsilon exp(epsilon|t|). This fact follows from the complete
angular projection estimate, not from uniform boundedness of m as
L tends to infinity. L is fixed once chosen.

The complete sector-transfer theorem proves, uniformly for s in the
fixed interval [xi exp(-L),xi] and for a fixed small complex disk about
the positive carrier w0=-izq,

    S_s[e^(w0 t)H(t)]
        =s^2 e^(s w0 t)H(st)[1+O(1/t)],                 (4.2)

whenever H is entire of global order below one and has the larger-
sector zero-free/logarithmic-derivative properties in (3.2). Its proof
uses the whole exact pure-exponential analytic multiplier and its
translated resolvent. A polynomial carrier factor can be absorbed into
H; its finitely many zeros are outside the large sector, and its
logarithmic derivative adds only O(1/t). Estimates are uniform for the
linear polynomials arising from a compact q interval near 1.

For K_R^0 H, insert the exact standing Mellin representation from
Section 3 before using (4.2). A fixed neighborhood of q=1 supplies the
atom and its endpoint density; all parameters are compact. The density
part is smaller by O(1/t), as is the complete multiplier remainder.
Support separated from 1 has a strict linear exponential gap. The
standing small-type remainder is handled without assigning it a
directional carrier: its Borel transform is analytic outside its
exponential-type disk, so represent it on a fixed circle of radius
2 delta z. The absolute completed bound (4.5), with E3 in place of
E7, applies to each pure exponential on that circle and bounds its
S_s output by a polynomial times exp(2s delta z |t|+C|t|^(1/3)).
This is negligible after choosing delta small relative to the forward
carrier. The fixed contour has finite norm and all interchanges follow
from the exact entire pure kernel. It follows that

    S_s[K_R^0 H](t)=s^2 K_R^0(st)H(st)[1+O(1/t)]        (4.3)

uniformly on this interval. The same argument gives the proper
O(1/t) suppression for D_R^0K_R^0 in place of K_R^0, and an upper
bound with the stated linear carrier and the actual cubic scale for
the other functions in Section 3.

In (4.1), the integral y>=eta>0 is smaller than the y=0 main term by
a strict linear exponential gap. For 0<=y<=eta, the logarithmic
derivatives in (3.2) give the ratio bound

    |H(xi exp(-y)t)/H(xi t)| <= C exp(C y |t|^(1/3)).

The corresponding standing carrier ratio is at most
C exp(-c y|t|), with a bounded polynomial ratio. Since m is bounded
on this finite interval, its whole integral is O(1/|t|) relative to
the main term. Consequently (4.3) implies the completed V statement

    V[K_R^0 H](t)=xi^2 K_R^0(xi t)H(xi t)[1+O(1/t)].    (4.4)

No factor in the input has been transferred separately in this proof.

Here are also the bounds for every retained error in (2.4). The
complete pure kernel and shrinking Borel contour give, for arbitrary
H in E7 and for either carrier sign,

    |S_s[e^(w0 t)H(t)]|
       <=C(1+|t|)^M exp(max(0,Re(sw0t))+C|t|^(1/7)).    (4.5)

This estimate needs no zero-free assertion for H. Integrate it over
the actual standing finite Mellin measures, and choose their small-
type remainders below half the positive linear carrier in (1.3).
Then use (4.1), choosing its fixed L large enough for the same purpose.
At the outer scale, all retained terms in (2.4) are bounded by

    C(1+T)^M exp(b T cos(theta)+C T^(1/7))
                  +C exp(c T), c<b cos(theta_2).        (4.6)

Constants are uniform for theta in its fixed compact interval. This
is exponentially smaller on the cubic scale than (1.4), since
Re w is bounded below by a positive multiple of T^(1/3).
The pure E3 terms have no positive linear carrier and are smaller
still. Pi changes the result only by a finite polynomial.

## 5. The full even-load contrast at each sphere

Each of K^0,W^0,G^0 and W^(p,0) is phase preserving in the sense
f#(-t)=f(t). All real operators D,Q commute with # and parity.
Expand Ev in (2.3) explicitly. On the sector (1.3), all terms with
a backward standing carrier are smaller by a strict linear gap.
The complete terms that can have the forward standing carrier are
therefore

    q_R^B(t)=1/(2kappa_R) {
         K_R^0 D_R^0(W_R^0)# -(W_R^0)# D_R^0K_R^0
         -K_R^0 Q_R^0(K_R^0)# -K_R^0 W_R^(p,0)
         -(W_R^0)#(G_R^0)# } +smaller terms.             (5.1)

The factor 1/2 is from Ev and is retained throughout. For example
the forward plane term in (5.1) comes from the value at -t of W G;
it is not obtained by replacing Im_# with a pointwise imaginary part.
The smaller terms in (5.1) are controlled by the both-sign version
of (4.5) with the global E3 functions, hence have no competing positive
linear carrier. The same conclusion holds after their completed V.

At a, the first term in (5.1) is dominant. Its D factor gives
2/(a w_a). The second term is relatively O(1/t). The Q and
plane-radiation terms have the smaller cubic scales a b^2 and a^3,
respectively. The plane term has linear exponent a<beta. Thus

    q_a^B(t)=K_a^0(t)(W_a^0)#(t)/(kappa_a a w_a)
                                                   [1+O(1/w_a)]. (5.2)

For transferring (5.2), use the exact first term
K_a^0 D_a^0(W_a^0)#/(2kappa_a), whose second factor is entire and
has the hypotheses of (4.4); do not apply an entire-function theorem
directly to the branch-valued approximation (W_a^0)#/w_a. Every other
term has the strict linear/cubic gap or O(1/t) suppression just
described, preserved by (4.2)--(4.5). It follows that

    V q_a^B(t)=xi^2 K_a^0(xi t)(W_a^0)#(xi t)
                         /(kappa_a a w) [1+O(1/w)].     (5.3)

At b, Q and the plane have the same leading size. Precisely

    c_b=4A_b/gamma_b=1/(A_b b^3)
                      =2(1-xi^2)/(b xi^2),
    (G_b^0)#/K_b^0=-c_b[1+O(1/t)].                    (5.4)

The leading Q and plane constants in (5.1) therefore cancel. Retain
the next term of (3.3), not only its leading value. Equations
(3.1)--(3.3) give the complete bracket in (5.1), divided by
K_b^0(W_b^0)#, as

    2/(bw)-O(1/t)-c_b(1-1/w+O(w^-2))
                       -O(w^-3)+c_b(1+O(1/t))
       =(2/b+c_b)/w+O(w^-2)
       =2/(b xi^2 w)+O(w^-2).                         (5.5)

All potential same-scale terms of (2.3) occur in (5.5). Hence

    q_b^B(t)=K_b^0(t)(W_b^0)#(t)/(kappa_b b xi^2 w)
                                                   [1+O(1/w)]. (5.6)

## 6. Completion of the actual two-radius calculation

The ordinary endpoint formulas give

    K_b^0(t)=xi^3 K_a^0(xi t)[1+O(1/t)],
    (W_b^0)#(t)=xi^3(W_a^0)#(xi t)[1+O(1/w)].          (6.1)

For the first identity use A_b=xi A_a, beta=b/xi, and the extra
factor xi t in (3.1). For the second, the exact ideal kernels have
gamma_b=xi^3 gamma_a and chi_a^3 xi=chi_b^3. The actual endpoint
atoms are both 1; their possibly different first densities affect
only the displayed O(1/w) relative error.

Insert (6.1) in (5.3), subtract (5.6), and use the full error bound
(4.6) in (2.4). The result is exactly (1.4). The signs in its constant
are fixed: the first j_1 root is in (pi,3pi/2), where cos(a)<0, and
the second is in (2pi,5pi/2), where cos(b)>0. The equation tan R=R
and monotonicity on these intervals identify these roots, so
kappa_a<0<kappa_b. Each term in B_* is strictly negative.

Finally (1.5) and (1.4) imply

    log|Ev N(t)|=b T cos(theta)+3Re w+O(log T)          (6.2)

uniformly on the fixed sector. Its positive linear term is incompatible
with the E2 bound. Since Ev preserves E2, N itself is not E2. This
finishes the asserted actual comparison, once the accompanying complete
ideal-sector and completed-transfer lemmas are included as carrying
proofs. It does not claim that a failure of this particular smooth
second-order continuation proves the original uniqueness Goal.

## 7. Dependency and audit boundary

The carrying inputs are the complete first-order M33 construction;
SECOND_ORDER_RANGE_AUDIT.md and its actual N definition;
TRIPLE_FACTORIAL_DECOMPOSITION.md; the complete localized output
representation; FIRST_BORN_ACTUAL_REDUCTION.md with its A5/A7 proof;
ACTUAL_BESSEL_SYMBOLS_v3.md and FIRST_ENDPOINT_COEFFICIENTS.md;
the new ANGULAR_SYMBOL_CLOSURE.md; the new complete ideal cubic-sector
proof; and COMPLETED_SECTOR_TRANSFER.md. A final source/hash manifest
will bind their exact bytes before this candidate is frozen. No
historical PASS is substituted for any of these proofs.

The original working file remains as the record of the failed
outer-plane dominance guess and the initially unproved next-order
calculation. Exact finite Fraction checks accompany the new angular
proof, but certify only the stated algebraic identities, not its
analytic all-tail conclusions. No numerical finite coefficient growth
is used to prove (1.4) or the failure of E2.
