# Full Airy radius sign and complete actual signed pressure on the fixed balanced sequence

Frozen author candidate, **UNVERIFIED**. This is one new theorem, with the
single direct native predecessor **4a6b18fc73ef4082**. Its native dependency
closure includes **459d8bd60c5aab79** (the physical sequence) and
**0cd40f0fda527b7d** (the actual weighted-current estimate). The predecessor
already pays for the actual canonical normalization, both signed glancing
contributions, original trace and complex square, and the precise tightness
interface. These are cited at their accepted scope.

The new conclusion is the all-p/all-real-w sign
C(p,w)>=3p^3 J(p)>0, its explicit radius-difference margin, and its complete
actual-pressure consequence wherever the accepted tightness interface holds.
Earlier author records f8d6d77049b0fad1 and a2406c6be6009e0e are preserved.
Their Section 6 is retained below, with the small-p negativity reference
corrected and accepted-input citations updated. The independent single-layer
normalization derivation remains in the preserved older author record; it
is not an additional prerequisite here.

## 1. Complete definitions, accepted interface, and the new theorem

Fix k>0 and d in the unit circle of R^2, and let e be its counterclockwise
quarter-turn. For real theta define the reference support functions and curves

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j in {+,-}.

Let B_j be the bounded open interiors of X_j, with j=+ denoting the outer
reference body and j=- the inner one. A prime denotes theta differentiation.
Choose once any exact balanced sequence from fact_id459d8bd60c5aab79.
For every sufficiently large integer m it consists of K=K_m,
L=K/k, N=K^(1/3), E=log(2+K)/K, and real s_K>0,phi_K,psi_K, with

    A_+=Ls_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-,
    |s_K-1|+|phi_K|+|psi_K|<=C_*E,
    |K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)).

Here R_omega is counterclockwise spatial rotation, and C_* is a fixed
constant. The sequence is fixed before all weights, cones, compact intervals
and truncations below. It has closure(A_-) contained in A_+ and the exact
identities P_+(0,a)=P_-(0,a) for every unit a, with P defined below.
In laboratory normal angle write

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    Y_j'=rho_(K,j) T, r_+=1+epsilon, r_-=1.

Let U_j=exp(ik d.x)+s_j solve (Delta+k^2)U_j=0 in the complete exterior
of A_j, with zero trace on the complete boundary and s_j satisfying
the outgoing two-dimensional Sommerfeld condition. These are the independently
solved fields for the same coefficient-one plane wave. Let nu_j point from
A_j into its exterior, so nu_j(LY_j(theta))=n(theta).
Put q_j=partial_(nu_j)U_j, w_j(theta)=q_j(LY_j(theta))/k, and let
Q(q)=(Re q,Im q)^T. The full signed matrix is

    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L), tau,sigma>=0, |a|=1.

No incident phases are changed. For fixed finite Z>=0 and t>0, |z|<=Z, set

    sigma=tN,
    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

The expression is used only for K large enough that tN>|z|.

Let Ai be the standard Airy function, normalized by
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as real x tends to +infinity,
and satisfying Ai''(z)=z Ai(z). Put A(zeta)=Ai(exp(2pi i/3)zeta), and
let a_1>0 be the smallest positive number with Ai(-a_1)=0. Define

    alpha_1=a_1 exp(i pi/3), beta=Im alpha_1=sqrt(3)a_1/2,
    a_0=4pi exp(-i pi/3),
    Psi(u)=exp(-iu^3/3) integral_c exp(-i zeta u)/A(zeta) dzeta,
    F(u)=Psi(u)/a_0, f(u)=|F(u)|^2,
    J(p)=integral_R exp(-2pu) f(u) du, 0<p<beta,
    b_r=(r/2)^(1/3), p_r(t)=t r/b_r=2^(1/3)t r^(2/3), r>0,
    t_c(r)=beta b_r/r=beta/(2^(1/3)r^(2/3)).

For the contour c choose any fixed theta_c in (0,pi/6), travel from infinity
to zero on arg(zeta)=pi-theta_c, then from zero to infinity on the positive
real ray. The integral converges absolutely and has the outgoing Fourier
distribution as its real-line boundary value. This is the DGS07(5.3) contour.
The following real scalar retains BOTH glancing points and their signs:

    H_r(t,z)=(4/b_r) cosh(2rz) J'(p_r(t))
                   +(8z/t) sinh(2rz) J(p_r(t)).                 (1)

It is defined for 0<t<t_c(r). It is not an unsigned Gram.

All matrix inequalities are inequalities of real quadratic forms; I_2 is
the real two by two identity. The following interface is quoted from the
accepted statement of fact_id 4a6b18fc73ef4082, part A. It is an input to
the new theorem, not a claim newly established here.

**A. Exact complete-source limit and its tightness interface.** Let I=[t_0,T] with
0<t_0<T<t_c(r_+). Define ell_j to be rescaled boundary arclength distance
to illumination {d.n<=0}, zero there and the shorter of the two shadow
distances to tangency on {d.n>0}. The following tightness condition is sufficient:

    lim_(R->infinity) limsup_(K->infinity) sup_(t in I, |z|<=Z)
       N^4 integral_(shadow, ell_j>R/N)
         exp(2tN a_(tN,z).Y_j)|a_(tN,z).n| |w_j|^2 ds_Y =0.    (T)

Here ds_Y=rho_(K,j)dtheta is rescaled arclength, and the condition is
required for both j. Under (T), uniformly on I x [-Z,Z],

    N^4 Pi_j(tN,a_(tN,z)) -> H_(r_j)(t,z) I_2,
    N^4 tr Pi_j -> 2H_(r_j), N^4 chi(Pi_j) ->0,                (2)
    chi(B)=B_11-B_22+2iB_12.

Conversely, uniform convergence of the complete traces to 2H_(r_j)
implies (T). Thus (T) is an exact missing source interface, not merely a
convenient sufficient assumption. The equivalence uses the actual algebraic
current expansion on the illuminated part and compact glancing charts.

An explicit sufficient replacement for (T) is the following hypothesis,
with constants gamma>0, 0<C<infinity and a finite real mu independent of K:

    integral_(boundary Y_j) exp(2gamma N ell_j)|w_j|^2 ds_Y
           <=C K^mu, j=+,-.                                  (W_gamma)

Under (W_gamma), (2) holds on every compact I contained in
(0,min(gamma,t_c(r_+))). Fact_id0cd40f0fda527b7d supplies (W_gamma),
with mu=7/3 and some gamma>0, for both actual rescaled bodies in this same
sequence: take the finite reference list B_+,B_- and the compact scale range
[1/2,2]. Consequently (2) holds unconditionally on each such compact I.
The conditional equivalence with (T) remains valid on every larger compact
interval below t_c(r_+). Both paths and their interference belong to the
complete current in these assertions.

**New theorem: full signed radius monotonicity and actual signed pressure.**
The following identities are accepted inputs from part C of
fact_id 4a6b18fc73ef4082. For every 0<p<beta,

    J(p)=(1/(8pi)) integral_R |A(x+ip)|^(-2) dx,              (5)
    J''(p)>0, (log J)''(p)>=2p.                              (6)

Writing w=rz, differentiation of (1) gives

    partial_r H_r(t,z)=4 cosh(2w)/(3r b_r p) times C(p,w),
    C(p,w)=2p^2 J''(p)+(10w tanh(2w)-1)pJ'(p)+12w^2 J(p),   (7)

where p=p_r(t). The new conclusion is the quantitative inequality

    C(p,w)>=3p^3 J(p)>0,   0<p<beta, w in R.                (7a)

In particular, for each fixed t>0 and z in R, H_r(t,z) is strictly
increasing throughout 0<r<(beta/(2^(1/3)t))^(3/2). This includes both
signed endpoint contributions in (1).

Here is an explicit uniform margin. Fix 0<r_0<r_1 and
0<t_0<T<t_c(r_1). Put

    p_lo=2^(1/3)t_0 r_0^(2/3),
    p_hi=2^(1/3)T r_1^(2/3), B=sqrt(1+p_hi^2),
    m_0=p_lo^2 exp(-2B-B^2)/(pi r_1 b_(r_1))>0.

Then for every t in [t_0,T] and every real z,

    H_(r_1)(t,z)-H_(r_0)(t,z)>=(r_1-r_0)m_0.              (7b)

For the physical radii r_0=1, r_1=1+epsilon, write m_0 for this
explicit constant. On any [t_0,T] where (T) holds, and every finite Z,
the SAME459d sequence satisfies, for all sufficiently large K,

    P_+(tN/L,a_(tN,z))-P_-(tN/L,a_(tN,z))
       >=(epsilon m_0/2) k^2 L N^(-4) I_2,
       t_0<=t<=T, |z|<=Z.                                (7c)

In particular (7c) holds unconditionally for this actual family when
T<min(gamma,t_c(r_+)), with gamma furnished by
fact_id 0cd40f0fda527b7d through part A of
fact_id 4a6b18fc73ef4082. For a larger compact subcritical interval it is
conditional on (T), or on another accepted source estimate implying (T).
The fixed selected sequence and the original physical currents are unchanged.

The universal z-quantifier in the scalar conclusions (7a)--(7b) is exact.
The actual statement (7c) fixes each finite Z before taking K to infinity.
There is no growing-Z or growing-z assertion. The sequence is selected
before t_0,T,Z and every later error tolerance.

The actual full-subcritical conclusion remains conditional on (T).
No sharp-action source estimate from an unverified candidate is used.
No comparison of two divergent individual matrices at or above their
thresholds, no all-weight or all-direction statement, and no original
single-plane-wave uniqueness conclusion is made.

## 2. Application of the accepted native predecessor

The definitions above are exactly those in fact_id 4a6b18fc73ef4082.
In particular its actual double-layer identity and two illuminated
coefficients have already identified the coefficient and curvature scale
of the actual local current. They are not inferred from a frozen model
in this proof. Its direct native predecessors are 459d8bd60c5aab79 and
0cd40f0fda527b7d; neither unverified W12 nor a sharp-action candidate is
a premise.

Here are the normalization and sign checks needed to apply its statement.
Writing the rescaled total field as u(Y)=U(LY), its normalized current is

    K^(-1) partial_(nu_Y)u(Y)=L q(LY)/K=q(LY)/k=w(Y).

Since ds_x=L ds_Y and Q(k w)=k Q(w), the normalized matrix Pi is
exactly the boundary integral of exp(2sigma a.Y)(a.n)Q(w)Q(w)^T ds_Y.
This verifies the factor k^2 L in (7c).

For a symmetric real matrix B define chi(B)=B_11-B_22+2i B_12.
The original integrands of the two complete normalized observables are

    tr Pi_j = integral exp(2tN a.Y_j)(a.n)|w_j|^2 ds_Y,
    chi(Pi_j) = integral exp(2tN a.Y_j)(a.n)w_j^2 ds_Y.

Writing w_j=exp(iK d.Y_j)V_j retains the original phase
exp(2iK d.Y_j) in the second formula. The predecessor gives
N^4 tr Pi_j -> 2H_(r_j) and N^4 chi(Pi_j) -> 0 under precisely (T).
The identity

    B=(1/2)[[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]]

therefore gives uniform convergence in operator norm to H_(r_j)I_2.
This is the complete signed matrix, not a limit of a positive Gram
obtained by changing the sign of a.n.

For clarity, the accepted proof's two tangency contributions use
theta=pi/2+u/N and theta=-pi/2-u/N, with u>0 on shadow in each.
Their signed normal factors have limits N(a.n)=u+z/t and u-z/t,
respectively; their transverse exponential factors are exp(2r_j z)
and exp(-2r_j z). The accepted actual envelope is

    A_r(u)=(-2i/b_r)F(-b_r u).

Consequently the combined trace density is

    r exp(2tr u)[(u+z/t)exp(2rz)+(u-z/t)exp(-2rz)]|A_r(u)|^2.

The substitution y=-b_r u yields
integral exp(2tr u)|A_r(u)|^2 du=4J(p)/b_r^3 and
integral u exp(2tr u)|A_r(u)|^2 du=2J'(p)/b_r^4.
Using b_r^3=r/2 gives the trace limit 2H_r in (1), with its displayed
coefficients 4/b_r and 8z/t after matrix reconstruction. These checks
explain why both signed endpoints and the original chi are present.

The uniform error used in Section 6.5 is supplied by part A of the
predecessor. For the unconditional interval, its application of
0cd40f0fda527b7d uses the two fixed analytic positive-curvature bodies,
scale range [1/2,2], rotations in SO(2), and zero translation.
The sequence eventually belongs to this family, since s_K tends to one.
It supplies one gamma>0 and the exponent 7/3 for both complete currents.
The restriction T<min(gamma,t_c(r_+)) is therefore explicit. The same
predecessor states the conditional equivalence with (T) on every compact
interval strictly below t_c(r_+); no larger actual interval is silently
substituted.

## 6. Proof: Airy moments, the complete integer certificate, and signed pressure

The section number and equation labels are retained from the earlier complete
W13 author records for certificate traceability. The Fourier identity (5),
curvature inequality (6), and radius derivative (7) are accepted conclusions
of fact_id 4a6b18fc73ef4082. The opening calculation recalls the precise
scalar mechanism already proved there; it is not a second physical-source
premise. The new proof starts with the quantitative norm and moment bounds
in Sections 6.1--6.4 and concludes with the actual-pressure consumer in 6.5.

Since all zeros of A are alpha_n=a_n exp(i pi/3), the horizontal line
Im zeta=p meets none for 0<p<beta. On this line A(zeta)^(-1) is
square integrable. At the negative end its modulus is a polynomial times
exp(-p sqrt(|x|)); at the positive end it decreases like
exp(-2x^(3/2)/3). These follow from the outgoing Airy asymptotics and
hold with derivatives on compact p subintervals.

The contour deformation and Fourier Parseval identity established in
fact_id 4a6b18fc73ef4082 (its proof Section 6, using the defined DGS(5.3)
contour) give

    exp(-pu) exp(iu^3/3)Psi(u)
       =integral_R exp(-ixu)/A(x+ip) dx,
    J(p)=(2pi/|a_0|^2) integral_R |A(x+ip)|^(-2)dx.

Since |a_0|=4pi this is(5). The cubic has modulus one on the real
u-axis, so it cannot be discarded before checking that fact. Decay at
both ends justifies the contour limits and Parseval by first truncating
and then using the weighted L2 limits.

For the differential identity write m(x,p)=A'(x+ip)/A(x+ip)=a+ib,
H(x,p)=|A(x+ip)|^(-2), and use brackets for expectation under the
probability density H/integral H. All following integrations by parts
have zero boundary terms by the preceding decay. Analyticity gives

    H_x=-2aH, H_p=2bH,
    J'/J=2<b>, J''/J=4<|m|^2>, <a>=0.                    (27)

For the second formula, if g=1/A, then
partial_p^2 integral|g|^2=4 integral|g'|^2; integrate the x derivative
twice and use holomorphicity. The Riccati equation m'=x+ip-m^2 gives
b_x=p-2ab. Integrating b_x H by parts also gives 2 integral abH.
Therefore

    <ab>=p/4.

Cauchy--Schwarz and the arithmetic-geometric mean yield

    <a^2>+<(b-<b>)^2> >=2|<a(b-<b>)>|=p/2.

Together with(27) this proves (logJ)''>=2p. It also proves J''>0.
No statistical or positivity assumption on a Fourier inverse was used.

Let q=pJ'/J and s=p^2J''/J. The identity implies

    s>=q^2+2p^3.                                        (28)

Two sufficient sign criteria follow without numerics:
if -12<=q<0 then C(p,w)>0 for every w; and if q>=1/2 the same holds.
For the first, use w tanh(2w)<=|w| and q<0, complete the square in |w|,
and obtain C/J>=2s-q-25q^2/12>=4p^3-q-q^2/12>0.
For the second use C/J>=2s-q>=2q^2-q, with strictness from(28).
If q>=0 and p>(1/32)^(1/3), (28) also gives
C/J>=2q^2-q+4p^3>=-1/8+4p^3>0.
The rest of this section establishes that the actual Airy norm avoids
the problematic parameter region. It does not make that inference for
an arbitrary positive bilateral Laplace measure.

### 6.1. The explicit Airy remainder input and its application

The only new external estimate is the first-omitted-term remainder bound
of G. Nemes, *Error bounds for the large-argument asymptotic expansions of
the Hankel and Bessel functions*, arXiv:1606.07961v2 (2 March 2017),
Acta Appl. Math.150 (2017),141--177, Theorem1.5(1.26) and
PropositionsB.1,B.3,B.4. The exact paper, including those proofs, was read in the preceding
rounds; the frozen source identifiers and applicability audit are retained.
The following is the particular Airy version used here; it is also recorded
in DLMF9.7.5--6 and9.7.17, with its corrected sector boundaries.

For |arg z|<pi, put zeta=(2/3)z^(3/2), with its continued argument
arg zeta=(3/2)arg z. Then

    Ai(z)=e^(-zeta)/(2sqrt(pi)z^(1/4)) [1+R_1(z)],
    Ai'(z)=-z^(1/4)e^(-zeta)/(2sqrt(pi)) [1+S_1(z)],
    Ai(z)=e^(-zeta)/(2sqrt(pi)z^(1/4))
                         [1-5/(72zeta)+R_2(z)],
    Ai'(z)=-z^(1/4)e^(-zeta)/(2sqrt(pi))
                         [1+7/(72zeta)+S_2(z)].             (6.1)

If pi/3<=|arg z|<=2pi/3, the respective remainder bounds are

    |R_1|<=B*5/(72|zeta|), |S_1|<=B*7/(72|zeta|),
    |R_2|<=B*385/(10368|zeta|^2),
    |S_2|<=B*455/(10368|zeta|^2),
    B=|csc(arg zeta)|.                                    (6.2)

For 2pi/3<=|arg z|<pi, R_1 and S_1 have their first-omitted-term
bounds multiplied, respectively, by

    sqrt(2pi a)/|cos(arg zeta)|^a+chi(a)+1,
    a=7/6 for R_1 and a=1 for S_1,
    chi(a)=sqrt(pi)Gamma(a/2+1)/Gamma(a/2+1/2).             (6.3)

This is a result about the standard entire Ai, not a different Airy
normalization. To check the translation from Nemes, use

    Ai(z)=pi^(-1)sqrt(z/3) K_(1/3)(zeta),
    Ai'(z)=-z/(pi sqrt(3)) K_(2/3)(zeta).

Their continued branches agree from z>0 by analytic continuation.
Nemes's Theorem1.5 bounds the K_nu remainder by its first omitted
coefficient times sup_(r>=1)|Lambda_(n+max(0,1/2-|nu|))(2r zeta)|.
Its hypotheses are an integer n>=0, real nu with |nu|<n+1/2, and
|arg zeta|<3pi/2. Here n=1,2 and nu=1/3,2/3 satisfy the order
condition. For Ai' we use K_(2/3) itself, not the distinct theorem
for derivatives of K_nu.
Here Lambda_a(w)=w^a e^w Gamma(1-a,w) is his basic terminant.
His AppendixB gives (6.2)--(6.3); the sector |arg zeta|<3pi/2 is
exactly |arg z|<pi. For orders 1/3 and2/3 the first two K coefficients
are, respectively, (-5/72,385/10368) and (7/72,-455/10368),
which explains all four constants. No asymptotic O-constant is used.

For x=-s<=-4, 0<=p<=1/2, one has

    z=exp(-i pi/3)(s-ip),
    arg zeta=-pi/2-(3/2)arctan(p/s).

Thus B<=2. Since |zeta|>=(2/3)s^(3/2), (6.1)--(6.2) imply

    |R_1|<=5/(24s^(3/2))<=5/192<1/32,
    |S_1|<=7/(24s^(3/2))<=7/192<1/16.                   (6.4)

For x>=4, 0<=p<=1/2, arg z=2pi/3+arctan(p/x). Put
delta=(3/2)arctan(p/x)<=3/16. Then |cos(arg zeta)|=cos delta
>=1-delta^2/2>31/32. Also chi(a)<=2 for 0<a<=2: the gamma
ratio defining chi is increasing by convexity of log Gamma, and chi(2)=2.
Convexity follows directly from Holder's inequality in the gamma integral.
Consequently each factor in (6.3) is <8. Therefore on this positive tail

    |R_1|<=5/(6x^(3/2))<=5/48<1/8,
    |S_1|<=7/(6x^(3/2))<=7/48<1/4.                     (6.5)

These estimates cover closed endpoints x=+/-4 and p=0,1/2.
They will be used both for uniform p estimates and for the finite certificate.

### 6.2. A finite rational certificate, including all error budgets

The certificate concerns precisely these two assertions:

    |A(x+ip)|>1/8,   -4<=x<=4, 0<=p<=1/2;              (6.6)
    221/100<J(1/2)<113/50,
    -1233/100<J'(1/2)<-1191/100.                        (6.7)

The complete integer implementation is
`computation/max_W13_airy_certificate.py` at project level, with its
output `computation/max_W13_airy_certificate.json`. It was run only by
default-tier `pharos compute`. The following specifies the certificate as
finite interval sums and analytic remainders; the code is a reproducible
implementation of these sums, not an unbounded numerical oracle.

**Arithmetic and initial constants.** Every interval endpoint is an integer
multiple of D^(-1), D=10^180. Addition is exact on endpoints; products and
reciprocals use floor for the lower endpoint and ceiling for the upper endpoint.
For nonnegative [l/D,h/D], the square-root enclosure has lower endpoint
floor(sqrt(lD))/D and upper endpoint ceil(sqrt(hD))/D, computed by integer
square roots. A square uses lower endpoint zero if its interval contains zero.
Complex intervals are rectangles; a disk error of radius e is included by
adding [-e,e] to both real and imaginary parts.

The gamma constants do not come from a floating special-function library.
For m=0,1 use the exact rational sum

    G_m=3 sum_(n=0)^400 (-1)^n 4^(3n+m+1)/[(3n+m+1)n!].

The identity Gamma((m+1)/3)=3 int_0^infinity v^m exp(-v^3)dv gives

    Gamma((m+1)/3) in
       [G_m-e_m,G_m+10^(-26)],
    e_m=3*4^(1204+m)/[(1204+m)401!]<10^(-100).           (6.8)

Indeed the integrated Taylor remainder on [0,4] is at most e_m. On
[4,infinity) the gamma tails are at most exp(-64)/16 and exp(-64)/4.
The rational inequality sum_(j=0)^100 64^j/j!>10^26 proves the stated
tail bound. The cube root of3 is bracketed by integer bisection on
[D,2D] against the integer 3D^3. The identities

    Ai(0)=1/[3^(2/3)Gamma(2/3)],
    Ai'(0)=-1/[3^(1/3)Gamma(1/3)]

then enclose the initial data. Pi is enclosed using
pi=16arctan(1/5)-4arctan(1/239), with the first100 alternating
series terms and the next-term remainder. They give, in particular,

    .35502805388781723926 < Ai(0) < .35502805388781723927,
   -.25881940379280679841 < Ai'(0) < -.25881940379280679840.

The displayed decimals are terminating rationals. Exponentials below use
monotonic endpoint evaluation, reduction to 0<=v<=1/8, and

    exp(v) in [sum_(j=0)^60 v^j/j!,
                sum_(j=0)^60 v^j/j!+10^(-100)].

The error follows from 2/(8^61*61!)<10^(-100). Repeated squaring
undoes the reduction; negative exponents use the interval reciprocal.

**Airy evaluation and complete rectangle coverage.** Set c_0=Ai(0),
c_1=exp(2pi i/3)Ai'(0), c_2=0, and

    c_(n+3)=c_n/[(n+3)(n+2)],
    P(z)=sum_(n=0)^119 c_n z^n.                           (6.9)

For |z|<=5, |A(z)-P(z)| and |A'(z)-P'(z)| are each <10^(-35).
To check this with rational arithmetic, let d_0=d_1=1,d_2=0 with the
same recurrence. The two tail bounds are

    2[d_120*5^120+d_121*5^121]<10^(-35),
    2[120d_120*5^119+121d_121*5^120]<10^(-35).

The nonzero subsequences beyond these first omitted terms have ratio <1/2,
also after differentiating. The initial moduli are <1 by (6.8).

At a center z_0 let Y and V enclose A(z_0),A'(z_0) from (6.9), with
the above disk remainders. For a disk |z-z_0|<=rho contained in |z|<=5,
the equation A''=zA and its twice-integrated form give

    M=(|Y|_upper+rho|V|_upper)/(1-5rho^2/2),
    |A(z)|<=M,
    |A(z)-A(z_0)|<=rho(|V|_upper+5rho M),
    |A'(z)-A'(z_0)|<=5rho M.                             (6.10)

For (6.6), use the4096 closed rectangles of side1/32 with centers

    z_0=-4+b+(2j+1)/64+i(2l+1)/64,
    b=0,...,7, j=0,...,31, l=0,...,15.

Every point of [-4,4]+i[0,1/2] is covered. Each rectangle lies in the
disk rho=1/32 about its center. For each center form the lower endpoint of

    |Y|-rho(|V|_upper+5rho M).                            (6.11)

The minima for the eight x blocks, rounded DOWN to six decimal places,
are the following exact rational lower bounds:

    x block       [-4,-3] [-3,-2] [-2,-1] [-1,0]
    lower bound   .191825 .206864 .229143 .267398
    x block       [0,1]   [1,2]   [2,3]   [3,4]
    lower bound   .350664 .598580 1.540195 6.535659

All exceed1/8. Equations(6.8)--(6.11), the indicated finite index sets,
and integer outward arithmetic specify every entry of this table.

**The integral at p=1/2.** On [-4,4] use1024 intervals of width1/128,
with centers x=-4+b+(2j+1)/256, b=0,...,7, j=0,...,127.
At z_0=x+i/2, set rho=1/256 and h=[-rho,rho]. Using (6.10), the
rectangular enclosures on the whole cell are

    A in Y+Vh+disk(5rho^2 M/2),
    A' in V+disk(5rho M).                                 (6.12)

Evaluate the two real interval integrands

    D_0=1/(8pi|A|^2), D_1=2 Im(A'/A)D_0,                 (6.13)

and multiply by1/128. All divisions exclude zero. The sums on each
unit x block are enclosed as follows; every displayed endpoint is rational.

    x interval     integral D_0               integral D_1
    [-4,-3]        [.142712,.145658]           [-.560088,-.517918]
    [-3,-2]        [.161555,.164181]           [-.533002,-.496143]
    [-2,-1]        [.179895,.181829]           [-.459599,-.430202]
    [-1,0]         [.186361,.188226]           [-.305772,-.278666]
    [0,1]          [.145956,.146642]           [-.073131,-.060274]
    [1,2]          [.050651,.051317]           [.014360,.019240]
    [2,3]          [.005487,.005607]           [.001914,.002611]
    [3,4]          [.000244,.000252]           [.000058,.000097]

For the negative tail write x=-y^2, 2<=y<=20. Use2304 closed
intervals of width1/128. The formulas for a whole y interval are

    s=y^2, p=1/2, R=sqrt(s^2+p^2),
    u=sqrt((R+s)/2), v=p/(2u), root=u-iv,
    zeta=-(2/3)(sv+pu)-(2i/3)(su-pv),
    e_A=2*385/(10368|zeta|^2), e_D=2*455/(10368|zeta|^2),
    S=1-5/(72zeta)+disk(e_A),
    T=1+7/(72zeta)+disk(e_D),
    D_0=sqrt(R)exp(2Re zeta)/(2|S|^2),
    m=-i root T/S.                                       (6.14)

Here |zeta|^2=4(s^2+p^2)R/9 is used to avoid an unnecessary interval
dependency. Equations(6.1)--(6.2) prove these enclosures, including the
complex derivative. In the y variable the two integrands are 2yD_0
and4y Im(m)D_0. Sum their interval values times1/128. The resulting
block enclosures are:

    y block    J contribution              J' contribution
    [2,3]      [.500675,.512404]            [-2.557139,-2.472951]
    [3,4]      [.366798,.373463]            [-2.591845,-2.537647]
    [4,5]      [.225010,.228785]            [-2.040075,-2.002546]
    [5,6]      [.124368,.126365]            [-1.377772,-1.353997]
    [6,7]      [.064165,.065166]            [-.840232,-.826325]
    [7,8]      [.031524,.032006]            [-.476459,-.468809]
    [8,9]      [.014931,.015156]            [-.255856,-.251843]
    [9,10]     [.006874,.006977]            [-.131702,-.129674]
    [10,11]    [.003094,.003140]            [-.065541,-.064547]
    [11,12]    [.001367,.001388]            [-.031727,-.031252]
    [12,13]    [.000594,.000604]            [-.015010,-.014787]
    [13,14]    [.000255,.000260]            [-.006964,-.006861]
    [14,15]    [.000108,.000111]            [-.003178,-.003131]
    [15,16]    [.000045,.000047]            [-.001430,-.001408]
    [16,17]    [.000019,.000020]            [-.000635,-.000625]
    [17,18]    [.000007,.000008]            [-.000279,-.000274]
    [18,19]    [.000003,.000004]            [-.000122,-.000119]
    [19,20]    [.000001,.000002]            [-.000053,-.000051]

**Infinite tails.** No numerical truncation is left unpaid. By (6.4),
when p=1/2 and y>=20, the J integrand in the y variable is <=2y^2e^(-y),
and |A'/A|<=2y. Hence the omitted contributions are bounded by

    0<=J_negative_tail<=884e^(-20)<1/100000,
    |J'_negative_tail|<=74608e^(-20)<1/1000.              (6.15)

For x>=4, (6.5) gives D_0<=sqrt(x)e^(-x^(3/2)) and
|A'/A|<=2sqrt(x). To see the exponential explicitly, write
zeta=-(2/3)(x+ip)^(3/2). The identity
Im sqrt(x+iv)<=v/(2sqrt(x)) implies

    Re(x+ip)^(3/2)>=x^(3/2)-3p^2/(8sqrt(x))
                          >=(3/4)x^(3/2).

Also |x+ip|^(1/2)<(33/32)sqrt(x). The prefactor in D_0 is
at most (1/2)(8/7)^2(33/32)=33/49<1. Therefore

    0<=J_positive_tail<=(2/3)e^(-8)<1/1000,
    |J'_positive_tail|<=24e^(-8)<1/100.                  (6.16)

For the derivative integral substitute t=x^(3/2) and use t^(1/3)<=t
for t>=8. The elementary inequalities e^8>2400 and e^20>10^8 follow
from the positive Taylor sums through orders15 and20, respectively.
They justify every last rational inequality in (6.15)--(6.16).

Adding the finite block tables, the nonnegative J tail interval
[0,101/100000], and the J' error interval [-11/1000,11/1000]
proves (6.7). In particular

    J'(1/2)<0,
    J'(1/2)+6J(1/2)>-1233/100+6*221/100=93/100>0.       (6.17)

The printed finer implementation enclosures are
J(1/2) in [2.212712,2.250613], J'(1/2) in
[-12.322264,-11.917113]; the coarser (6.7) already suffices.

### 6.3. Uniform norm comparison for all 0<p<=1/2

Return to x=-s<=-4 and allow every 0<p<=1/2. Put a=33/16. Direct
differentiation of (s-ip)^(3/2), with the principal square root, gives

    -(33/16)p sqrt(s)<=2Re zeta<=-2p sqrt(s),
    sqrt(s)<=|s-ip|^(1/2)<(33/32)sqrt(s).                 (6.18)

Indeed Re sqrt(s-iv) lies between sqrt(s) and(33/32)sqrt(s) for
0<=v<=p, because v/s<=1/8; integrate its real part in v.
By (6.4) the contribution of this negative tail to J is at least

    (32/33)^2 int_2^infinity y^2 exp(-ap y)dy
       =(32/33)^2 * 2/(a^3p^3)
                    exp(-2ap)[1+2ap+(2ap)^2/2].         (6.19)

The function exp(-v)(1+v+v^2/2) is decreasing for v>=0 and
2ap<=a. Further e^a<8: one has e^2<15/2 from its Taylor sum through
order8 with geometric remainder, and e^(1/16)<16/15 from the geometric
series. Thus (6.19) is strictly larger than

    p^(-3) * (2048*2657)/(1089*35937)>1/(8p^3).          (6.20)

For the upper bound extend the majorant on the negative tail to s>=0.
Equations(6.4),(6.18) give a contribution at most

    (1056/961) int_0^infinity y^2 e^(-2py)dy
                     =264/(961p^3)<3/(10p^3).           (6.21)

By the complete rectangle certificate (6.6), the contribution of [-4,4]
is <64/pi<64/3. The positive-tail proof (6.16) holds uniformly for
0<=p<=1/2 and bounds that contribution by1. Since p^3<=1/8,

    J(p)<3/(10p^3)+64/3+1<4/p^3.

Together with (6.20), this proves the uniform comparison

    1/(8p^3)<J(p)<4/p^3, 0<p<=1/2.                      (6.22)

This controls the whole interval accumulating at p=0, not a finite set
of p samples. The small-p singularity is handled analytically.

### 6.4. The moment bounds, all-p sign, and strict endpoints

The parameter1/2 lies below beta. For completeness Ai(-v)>0 on
0<=v<=1: in its two alternating entire series, the Ai(0) component is
at least1-v^3/6>0 and the Ai'(0) component is
-v[1-v^3/12+...]<=0. Their term magnitudes decrease, and Ai'(0)<0.
Thus a_1>1 and beta>sqrt(3)/2>1/2.

Let L=log J. Equation(27) proves L''>=2p>0. For 0<p<=1/2,
convexity and (6.22) imply

    q=pL'(p)>=2[L(p)-L(p/2)]>=-2log256=-16log2>-12.      (6.23)

Here log2<3/4 follows from e^(3/4)>1+3/4+(3/4)^2/2>2.
Since J''>0 and J'(1/2)<0 by (6.17), one also has q<0 on this
whole half interval, including p=1/2.

For 1/2<=p<beta, integrate L''>=2p and use L'(1/2)>-6:

    L'(p)>p^2-25/4,
    q>p(p^2-25/4)>=-125/(12sqrt(3))>-12.                 (6.24)

The cubic has its global minimum on p>=0 at p=5/(2sqrt(3));
its value is the displayed number. The last strict inequality follows
by squaring positive numbers. No approximate Airy-zero location is needed.

If q<0, the completed-square bound following (28) and q>=-12 give

    C/J>=4p^3-q-q^2/12>=4p^3.

If q>=0, the entire small-p negativity paragraph following (6.23),
using J''>0 and J'(1/2)<0 from (6.17), implies p>1/2.
The term 10w tanh(2w)q is nonnegative,
so completing the square in q gives

    C/J>=2q^2-q+4p^3>=4p^3-1/8>=3p^3.

This proves (7a) for every real w, including w=0, with strict
positivity because p>0 and J(p)>0. No conclusion at p=0 or p=beta
is included. The individual first-pole barrier is already part B of
fact_id 4a6b18fc73ef4082 and is not a new conclusion of this theorem.

### 6.5. Quantitative radius integration and physical consequence

For r_0<=r<=r_1 and t_0<=t<=T as in (7b), (7),(7a) imply

    partial_r H_r(t,z)>=4p_r(t)^2 J(p_r(t))cosh(2rz)/(r b_r).

It remains to supply a numerical-in-principle positive lower bound for J
on this compact p interval. The radial integral equation for A''=zA gives

    |A(z)|+|A'(z)| <= [|Ai(0)|+|Ai'(0)|]
                               exp(|z|+|z|^2/2)
                       <exp(|z|+|z|^2/2).                (6.25)

For example apply Gronwall on a straight radius to the sum of the two
absolute values: its upper derivative is <=(1+rho) times the sum.
The initial sum is <1 by (6.8). On -1<=x<=1 and p<=p_hi one has
|x+ip|<=B. Hence

    J(p)>=exp(-2B-B^2)/(4pi).

Use p>=p_lo, r b_r<=r_1 b_(r_1), and cosh(2rz)>=1, and integrate
in r. This is exactly (7b), with the stated explicit m_0. It is uniform
in all real z; the restriction |z|<=Z is needed only for actual-source
convergence. On an interval where (T) holds, (2) makes the error in each
scaled actual matrix <=epsilon m_0/4 for all large K. Subtract the two
matrices and apply (7b) with r_1-r_0=epsilon to obtain (7c).
Every K is from the one sequence selected before t,z; no new root is chosen.

## Certificate execution and frozen provenance

The mathematical certificate consists of the complete finite definitions,
all-cell enclosures, displayed block tables, and analytic infinite-tail
budgets in Section 6. The scripts implement that written certificate.
The replay is an execution/provenance check by the original author,
not an independent nonauthor certification and not a native verdict.

Replay directory, relative to the project root:

    computation/max_W13_replay_20261021T163416Z/

Before any output was overwritten, both original scripts, both original
JSON files, the original full manuscript, and its reference metadata were
copied there. The original hashes are in pre.sha256. The preserved older
manuscript has SHA256
a89674e1d22edabe14bd64bb7e852a8ca3e3d829fc97509827c5e3f542bad98d.
The main script is unchanged, with SHA256
3ad2675c4877ed333643c9ca47ac9c13143b6cd2bcfb3d3fa9a552c74200de83.
The original transcription script has SHA256
e21a21fda703592abac7d18fe60e49d8b4ea150c98cb706a8ed665a5416c6044.

Exactly these two existing absolute scripts are replayed sequentially
through DEFAULT pharos compute:

    /home/ddd/src/Pharos/runtime/projects/sff2d-connected/computation/max_W13_airy_certificate.py
    /home/ddd/src/Pharos/runtime/projects/sff2d-connected/computation/max_W13_certificate_audit.py

For the second run only its manuscript read path is changed, from the
mutable historical worker draft to the frozen copy of THIS exact text:

    computation/max_W13_replay_20261021T163416Z/frozen_theorem.md

This is the sole administrative script change. The original audit script
is preserved. The main arithmetic and all audit assertions are unchanged.
The resulting path-only diff, executed audit-script copy, exact input hash,
complete wrapper stdout/stderr, both exit statuses, replayed JSON files,
and post-execution hashes are retained in the replay directory. The
separate replay_readback.md reports the completed execution outcomes;
the frozen manuscript itself is not edited after the audit reads it.

This candidate contains no numerical sampling or changed bound. The eight
rectangle blocks, all 26 integral blocks, the three total intervals, and
the strict coarse inequalities are the finite targets of the replay.
Any discrepancy is to be recorded and investigated rather than repaired
by changing a claimed bound.

## External reference and scope

The new proof's direct external estimate is G. Nemes, *Error bounds for
the large-argument asymptotic expansions of the Hankel and Bessel
functions*, arXiv:1606.07961v2, Acta Appl. Math.150 (2017),141--177,
DOI 10.1007/s10440-017-0099-0. Its Theorem 1.5(1.26) and
Propositions B.1,B.3,B.4 are translated, with definitions, branches,
orders, coefficients, and sectors, in Section 6.1. The associated
structured metadata accompanies the full proof_attempt. The exact source
is literature/papers/1606.07961v2.pdf, with the existing text extraction
literature/papers/1606.07961v2.txt. The DGS contour and the ER/DGS actual
current normalization enter through fact_id 4a6b18fc73ef4082, not as
unpaid additional external physical hypotheses.

The static audit literature/notes/w13_integer_certificate_audit.md
supports the proof but is not a predecessor. This replay closes its
specified author-execution check. Only a later authorized fact_submit
can confer native acceptance. No fact_submit is called in this round.
