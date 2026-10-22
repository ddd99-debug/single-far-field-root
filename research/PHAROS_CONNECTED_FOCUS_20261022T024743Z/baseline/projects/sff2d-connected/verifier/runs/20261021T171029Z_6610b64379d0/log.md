started_at_utc: 2026-10-21T17:10:29.172775+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15f71-6862-72f1-a68d-f63150a1e9c3
--------
user
Run_id: 20261021T171029Z_6610b64379d0. Statement: Fix k>0 and d in the unit circle of R^2, and let e be its counterclockwise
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
explicit constant. For every fixed finite Z>=0, on any [t_0,T] where
(T) holds for both j with this Z, the SAME459d sequence satisfies,
for all sufficiently large K,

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

. Proof:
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
Propositions B.1, B.3, B.4. These precise results and their proofs are the
external remainder input, with the following definitions and hypotheses.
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

If pi/3<=|arg z|<2pi/3, the respective remainder bounds are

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

Here K_nu is the modified Bessel solution of
zeta^2 K''+zeta K'-(zeta^2+nu^2)K=0 normalized by
K_nu(x)~sqrt(pi/(2x)) exp(-x) for positive x tending to infinity.
The two identities are DLMF 9.6.2 and 9.6.3. Their continued branches
agree from z>0 by analytic continuation; z^(1/2), z^(1/4), and z^(3/2)
have arguments arg(z)/2, arg(z)/4, and 3arg(z)/2.
Nemes (1.9), (1.14) define the coefficients and remainder by

    a_n(nu)=product_(j=1)^n [4nu^2-(2j-1)^2]/(8^n n!),
    K_nu(zeta)=sqrt(pi/(2zeta)) exp(-zeta)
       [sum_(j=0)^(n-1) a_j(nu)/zeta^j+R_n^K(zeta,nu)],

with a_0(nu)=1. These coefficients are unrelated to the normalization
constant a_0 in the theorem's definition of F; here the argument nu
always distinguishes the Bessel coefficients.
Nemes's Theorem1.5 bounds the K_nu remainder by its first omitted
coefficient times sup_(r>=1)|Lambda_(n+max(0,1/2-|nu|))(2r zeta)|.
Its hypotheses are an integer n>=0, real nu with |nu|<n+1/2, and
|arg zeta|<3pi/2. Here n=1,2 and nu=1/3,2/3 satisfy the order
condition. For Ai' we use K_(2/3) itself, not the distinct theorem
for derivatives of K_nu.
Explicitly, Theorem 1.5 gives
|R_n^K(zeta,nu)|<=|a_n(nu)| |zeta|^(-n)
sup_(r>=1)|Lambda_(n+max(0,1/2-|nu|))(2r zeta)|
under the just-stated hypotheses.
Here Lambda_a(w)=w^a e^w Gamma(1-a,w) is his basic terminant:
Gamma(s,w) is the upper incomplete gamma function continued from positive
w, and Lambda is continued on the same argument sheet as w.
For a>0, Proposition B.1 gives |Lambda_a(w)|<=1 on |arg w|<=pi/2
and <=|csc(arg w)| on pi/2<|arg w|<pi.
Proposition B.3 gives <=1+chi(a) on pi/2<|arg w|<=pi.
On pi<+/-arg w<3pi/2, Proposition B.4 gives
|Lambda_a(w)|<=sqrt(2pi a)/|cos(arg w)|^a
                 +|Lambda_a(w exp(-/+2pi i))|.
The latter rotated term is bounded by B.3. Multiplication by 2r>0
does not change these arguments, so these bounds also control the
supremum in Theorem 1.5.
Thus Appendix B gives (6.2)--(6.3); the sector |arg zeta|<3pi/2 is
exactly |arg z|<pi. For orders 1/3 and2/3 the first two K coefficients
are, respectively, (-5/72,385/10368) and (7/72,-455/10368),
which explains all four constants. At |arg z|=2pi/3 use (6.3),
by B.3 or the limiting value of B.4; the csc display (6.2) is not
used at its singular endpoint. No asymptotic O-constant is used.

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

then enclose the initial data. These standard Airy initial-value
identities are DLMF 9.2.3--4 for the normalization fixed in the statement.
Gamma(s)=integral_0^infinity t^(s-1) exp(-t)dt for s>0.
Pi is enclosed using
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

The parameter1/2 lies below beta. For completeness write the Airy series as
Ai(-v)=Ai(0)U(v)-v Ai'(0)V(v), where the ODE recurrence gives
U(v)=1-v^3/6+... and V(v)=1-v^3/12+....
For 0<=v<=1, the alternating term magnitudes decrease in both series.
Consequently U(v)>=1-v^3/6>0 and V(v)>=1-v^3/12>0.
Since Ai(0)>0 and Ai'(0)<0, this proves Ai(-v)>0 on [0,1].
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

## Direct sources and certificate status

The direct published remainder result is G. Nemes, arXiv:1606.07961v2,
Theorem 1.5(1.26), with (1.9), (1.14), and Propositions B.1, B.3,
B.4. The standard Airy values and Airy--Bessel identities are DLMF
9.2.3--4 and 9.6.2--3; DLMF 9.7.5--6 and 9.7.17 also record the
specialized asymptotic remainder statements. These references supply
exact identities and bounds, not evaluated numerical special functions.
Their definitions, hypotheses, branches and applications are given in
Section 6.1 and the initial-constant paragraph of Section 6.2.
All actual-source input is through fact_id 4a6b18fc73ef4082.

The written certificate is Section 6.2's finite outward integer operations,
complete closed-cell coverage, all block tables and analytic exterior
budgets, together with the continuum estimates in Sections 6.3--6.5.
No script is a new predecessor. The author's sequential DEFAULT pharos
compute replay of the original integer certificate and its transcription
audit exited 0 twice; both output JSON files equal their preserved original
bytes. This independently adopted proof has checked their definitions and
provenance without claiming another execution. The exact frozen author
input has SHA256 cd96f20c3c5242682451f0a5bd53d8f77a2b61839ffdc1da1e4531ec9015cb82.
The execution readback is
computation/max_W13_replay_20261021T163416Z/replay_readback.md.
The static audit and the execution evidence are not correctness premises:
the finite certificate and analytic proof are presented above for verification.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json.
codex
I’ll use the required verification skills to check the proof in order, inspect the cited facts and external results, and write the verdict to the specified JSON file. I’ll use text-only reasoning and won’t run the certificate code.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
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
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat ../fact_graph/facts/4a6b18fc73ef4082.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc 'cat ../fact_graph/facts/459d8bd60c5aab79.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 4a6b18fc73ef4082
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 0cd40f0fda527b7d]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual coefficient-one planar Dirichlet current, incidence-explicit fixed-order Airy expansion, smooth coefficients and coordinate with simple tangency zeros, and uniform remainder. Its normalized exponent -1-min(2P/3,Q+1/3) is explicitly distinguished from the published rate.", "grounding": "Exact primary pp.3-5 read. A precise search_arxiv_theorems query returned unrelated statements; no arXiv identifier is fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); actual source (2.6)-(2.9)", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Actual normal-current boundary equation, outward normal and incident normalization, the published finite-order Airy remainder -1-min(2P/3,Q), and actual illuminated classical/shadow superalgebraic expansions. The direct equation is used as an identity satisfied by the actual current at all K; no invertibility at interior resonances is presumed.", "grounding": "Published primary pp.277-282 read; incidence-explicit provenance is ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; (2.4)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Planar actual total-field current and outgoing Hankel equation; exact reciprocal-Airy contour; differentiable illuminated and first-pole Fock expansions; arbitrary fixed algebraic remainder; coefficient matching equations. The adopted proof identifies the previously unspecified curvature coordinate from its own actual double-layer principal calculation and the first Airy correction, not by assuming a formal parabolic model is the actual source.", "grounding": "Published pp.474-476 and full pp.493-498 read. The exact source was not returned by the native theorem query. No DGS Theorem6.5, finite-source limit or AppendixA.2 theorem is used.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "primary_preprint_url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004", "theorem_id": "Section 2; Theorem 5.1, Remark 5.2, Corollary 5.3 and full matching proof (5.1)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF9", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy Functions: differential equation, initial values, asymptotic expansions and zeros", "year": 2026, "cited_for": "Complex-sector Airy expansion with coefficient -5/48 in the z^(-3/2) convention, Airy ODE and initial values for the Wronskian, and all zeros of Ai being negative real. The saddle coefficient, contour shift, Parseval and covariance identities are derived in the proof.", "grounding": "Exact current NIST primary formulas and zero statement read. This special-function reference has no claimed arXiv theorem.", "paper_id": "DLMF Chapter 9, accessed 2026-10-21 UTC", "theorem_id": "9.2.1, 9.2.3-9.2.4; 9.7.1-9.7.2, 9.7.5 and complex-sector remainders; 9.9(i)", "url": "https://dlmf.nist.gov/9.7", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.7", "https://dlmf.nist.gov/9.9"]}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: derivatives and asymptotic expansions for large argument", "year": 2026, "cited_for": "Hankel derivative H_0'=-H_1 and outgoing large-argument symbol bounds in the actual planar double-layer calculation. The exact tangential Fourier multiplier is derived directly from the transformed outgoing fundamental-solution ODE.", "grounding": "Exact current NIST primary derivative and asymptotic formulas read.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21 UTC", "theorem_id": "10.6.1-10.6.3; 10.17.5 and differentiated expansions", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.6", "https://dlmf.nist.gov/10.17"]}]
---

## statement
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

All matrix inequalities below are inequalities of real quadratic forms and
I_2 is the real two by two identity. The following conclusions hold.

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

**B. Actual first-pole barrier, independent of (W_gamma).** For j fixed,
every finite Z and the same459d sequence,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(t_c(r_j)N,a_(t_c(r_j)N,z))]
                    >=c_Z (log K)^2                          (3)

for all sufficiently large K, with c_Z>0. For each fixed t>t_c(r_j)
and each fixed A_*>0, for sufficiently large K,

    inf_(|z|<=Z) lambda_min[N^4 Pi_j(tN,a_(tN,z))]>=K^(A_*).    (4)

The threshold depends on A_*,t,Z. These are lower bounds for the complete
actual matrices, after bounding their entire negative signed portions.
They follow from actual logarithmic glancing strips, not a fixed-margin
creeping approximation. Consequently (2) cannot have a finite limit at or
above t_c(r_j). Also (W_gamma) is impossible with gamma>t_c(r_j), for
any fixed polynomial exponent mu. This gives a necessary ceiling on any
future improved actual-current estimate of that form.

**C. Exact scalar identities and rigorous sign scope.** For 0<p<beta,

    J(p)=(1/(8pi)) integral_R |A(x+ip)|^(-2) dx,              (5)
    J''(p)>0, (log J)''(p)>=2p.                              (6)

Writing w=rz, differentiation of (1) gives

    partial_r H_r(t,z)=4 cosh(2w)/(3r b_r p) times C(p,w),
    C(p,w)=2p^2 J''(p)+(10w tanh(2w)-1)pJ'(p)+12w^2 J(p),   (7)

where p=p_r(t). The all-r, all-z radius-monotonicity question is exactly
C(p,w)>0. It is NOT concluded here from J>0 or J''>0.

More precisely, put q(p)=pJ'(p)/J(p). For every real w, C(p,w)>0 if
-12<=q(p)<=0, or q(p)>=1/2, or if q(p)>=0 and p>32^(-1/3).
No assertion that these conditions cover every p in (0,beta) is made.

For every finite Z>=0 there are t_s(Z)>0 and c_s(Z)>0, independent of
epsilon when 1<=r<=2, such that

    partial_r[t^4 H_r(t,z)]>=c_s(Z),
    0<t<=t_s(Z), |z|<=Z, 1<=r<=2.                            (8)

In particular H_(1+epsilon)-H_1>=c_s(Z)epsilon t^(-4) there.
This follows by differentiating the exact profile and is separate from
an absolute two-body GO error bound. Quantitatively,

    t^4 H_r(t,z)=2F_r(z)+O_Z(t^3 log(2+1/t)),
    partial_r[t^4 H_r(t,z)]=2partial_r F_r(z)
                                   +O_Z(t^3 log(2+1/t)),       (9)
    F_r(z)=z sinh(2rz)/(2r^2)-3cosh(2rz)/(4r^3).

The estimates are uniform on 1<=r<=2. Near t_c(r_+) from below the
canonical difference H_(r_+)-H_1 is also uniformly positive for bounded z,
and tends to +infinity. This is a statement about the canonical profile;
it transfers to actual matrices only on intervals where (T) is established.

Neither positivity throughout 0<t<t_c(r_+), nor (T) throughout that
interval, is established. An earlier nonlocal shadow-action onset is not
excluded. The original fixed-plane-wave uniqueness problem remains open.

**D. Formal curvature action and a conditional consumer.** Put
lambda=beta/2^(1/3), R=1+epsilon. On either oriented shadow path of either
reference body, parametrize the normal angle from its starting tangency
toward the other tangency by v in [0,pi]. Let rho(v) be its curvature radius,
and define X_d(v)=integral_0^v rho(u)cos(u)du and
S(v)=integral_0^v rho(u)^(1/3)du. Then

    inf {lambda S(v)/X_d(v): both bodies, both paths,
                                 0<v<pi, X_d(v)>0}=t_c(R).

The infimum is approached at an outer tangency. For every fixed positive v
with X_d(v)>0, lambda S(v)>t_c(R)X_d(v). For the actual rescaled radii,
the corresponding ratio uses X_d(v)=d.[Y(v)-Y(0)] and its infimum is
t_c(R)+O(E), with no sequence reselection.

For each actual body and each shadow point let Gamma_(K,j) be lambda times
the smaller of the two integrals integral rho_(K,j)^(-2/3)ds_Y along the
shadow paths from the two actual tangencies to that point. Put Gamma_(K,j)=0
on illumination. Suppose, additionally, that for every fixed eta in (0,1)
there are C_eta and finite mu_eta, independent of K, such that

    integral exp(2(1-eta)N Gamma_(K,j)) |w_j|^2 ds_Y
                                      <=C_eta K^(mu_eta), j=+,-.   (W_action)

Then (T), and hence (2), hold on every compact I contained in (0,t_c(R)).
This paragraph is conditional on (W_action). The preceding action geometry
is not an asymptotic or an upper estimate for the actual currents, and
(W_action) is not asserted as an unconditional conclusion.

## proof
## 2. Actual source input and identification of its Airy coefficient

The predecessors are fact_id459d8bd60c5aab79, for the single selected
physical sequence and its quantitative glancing jets, and
fact_id0cd40f0fda527b7d, for the complete weighted source norm on its precise
finite-reference compact-similarity class. All further calculations below
are internal steps of this theorem. In particular we do not use an
unverified canonical-profile statement as a predecessor.

### 2.1. Exact published source input and its normalization

For a fixed smooth strictly convex planar body with positive curvature,
let u=exp(iK alpha.x)+s be its actual outgoing Dirichlet total field,
q=partial_nu u with the material-to-exterior normal, and
V=K^(-1)exp(-iK alpha.x)q. The exterior field exists for every K>0.
The source input, in this normalization, has the following content.

On fixed physical neighborhoods of the two tangencies,

    V=sum_(l,m) K^(-1/3-2l/3-m) b_lm(alpha,x)
                         Psi^(l)(N Zeta(alpha,x))+R, N=K^(1/3),
    |partial_s^a R|<=C_(M,a) K^(-M+a/3).                    (10)

For every prescribed M and finitely many a, a sufficiently long FINITE
sum has this bound. The coefficients and real Zeta are smooth in position
and incidence; Zeta is positive in illumination, negative in shadow, and
has simple zeros at tangency. There is a global extension with these
fixed-order bounds. On a compact illuminated subset the actual V has a
classical inverse-K expansion sum K^(-m)d_m with all fixed derivatives,
beginning with d_0=2i alpha.nu. On a compact shadow subset V and all its
fixed derivatives are O(K^(-M)) for every prescribed M. All constants
needed here are uniform over incidence on the two fixed reference bodies.
Similarities are reduced exactly to incidence and frequency on those
bodies; no general moving-shape theorem is used.

Sources, with definitions checked in their own conventions:

- Ecevit--Reitich, MPI-MiS137/2006 (ER06), Theorem2.1(2.12)-(2.13),
  with its incidence-explicit coefficients and actual-current definition
  (2.6)-(2.9). Its printed normalized remainder exponent is
  -1-min(2P/3,Q+1/3)+a/3.
- Their published article, Numer.Math.114(2009),271--354,
  DOI10.1007/s00211-009-0249-z (ER09), Theorem2.1, Corollary2.1,
  Remark2.1, pp277--282. Its actual-current setup(2.5) uses the same
  normal and unit-plane source. The normalized printed remainder exponent
  is -1-min(2P/3,Q)+a/3. We may use this weaker rate, since arbitrarily
  high fixed order is enough. The combined-field discussion(2.6) prevents
  any interior-resonance restriction on the physical current.
- Dominguez--Graham--Smyshlyaev, Numer.Math.106(2007),471--510,
  DOI10.1007/s00211-007-0071-4 (DGS07), Theorem5.1, Remark5.2,
  Corollary5.3, and the complete matching proof through(5.15), pp493--498.
  This is explicitly the planar actual normal current, with the factor K
  removed in(5.1). It specifies exactly the contour and Psi in the
  statement. Corollary5.3 gives the alternative normalized exponent
  -min(2(P+1)/3,Q+1)+a/3. None of these exponents is conflated.

DGS(5.4)-(5.5) gives differentiable asymptotic expansions

    Psi(y)=a_0 y+a_F y^(-2)+O(y^(-5)), y->+infinity,
    Psi(y)=c_0 exp(-iy^3/3-i alpha_1 y)
                       (1+O(exp(eta y))), y->-infinity,       (11)

where a_F denotes the second illuminated expansion coefficient (not the
Airy zero modulus a_1), eta>0 and c_0 is nonzero, with each fixed derivative interpreted
termwise. The second formula concerns Psi, not an actual-current error.
The coefficient and coordinate of the actual leading term are identified
next. A frozen parabolic model alone would not make that identification.

### 2.2. The next illuminated coefficient from the ACTUAL planar equation

We prove on the open illuminated boundary that

    d_1(x)=kappa(x)/(alpha.nu(x))^2,                         (12a)

where kappa>0 is curvature. Only then will we let x approach a tangency.
This order of limits does not require a GO remainder uniform to tangency.

Let Phi_K(x)=i H_0^(1)(K|x|)/4 and let D_K be the boundary integral
operator with kernel partial_(nu(x))Phi_K(x-y), using positive arclength.
Green representation and its exterior normal jump give the exact identity

    q+2D_K q=2 partial_nu exp(iK alpha.x).

It also follows from ER09(2.4) with G=-2Phi_K. The actual solution satisfies
this identity at every K, even where the simple integral equation is not
invertible. Define the incident-demodulated operator

    mathcalD_K a(x)=exp(-iK alpha.x)
                   D_K[exp(iK alpha.y)a(y)](x).

We claim, at each fixed illuminated x, with c=-alpha.nu(x)>0,

    mathcalD_K V(x)
       =-i kappa(x)d_0(x)/(4K c^3)+O_x(K^(-2)).              (12b)

Here is the local oscillatory calculation including the remote part.
Use oriented arclength t centered at x, a unit tangent T, and
Y(t)=x+tT-kappa t^2 nu/2+O(t^3). On a small fixed neighborhood set
h=sgn(t)|Y(t)-x|. Then h=t+O(t^3) is a smooth diffeomorphism,

    nu.(x-Y(t))/|x-Y(t)|=|h|g(h), g(0)=kappa/2,
    phi(h)=alpha.[Y(t(h))-x], phi'(0)=alpha.T=:a,

and |phi'|<1 with a fixed margin after shrinking this neighborhood.
The local integral, with a smooth cutoff, is exactly

    -i/4 integral K|h|H_1^(1)(K|h|) exp(iK phi(h)) B_K(h)dh,

where B_K contains g, dt/dh, the cutoff and V(Y(t(h))). Its derivatives
are uniformly bounded on this fixed illuminated chart, and
B_K(0)=(kappa/2)d_0(x)+O(K^(-1)) by the actual classical expansion.

The outgoing Fourier identity is, as an Abel boundary value,

    integral_R H_0^(1)(K|h|) exp(i xi h)dh
         =2(K^2-xi^2)^(-1/2), |xi|<K.

It follows directly by taking the tangential Fourier transform of the
two-dimensional outgoing fundamental solution: the transformed normal
ODE has outgoing solution i exp(i sqrt(K^2-xi^2)|n|)/(2sqrt(K^2-xi^2)),
whose normal derivative jump is -1. Differentiate at fixed xi to get

    integral_R K|h|H_1^(1)(K|h|) exp(iK xi_0 h)dh
         =2/[K(1-xi_0^2)^(3/2)], |xi_0|<1.                 (12c)

These identities may first be taken with Im K>0 and then with the
outgoing boundary value; hence conditional Fourier integrals are not
treated as absolutely convergent integrals.

For explicit error control in applying(12c), Fourier-invert its kernel
and use the double oscillatory integral with phase phi(h)+h xi_0.
Its critical point is h=0, xi_0=-a; its Hessian has determinant -1 and
signature zero. On a compact xi_0 neighborhood of -a the multiplier is
K^(-1) times a smooth function. The two-variable stationary-phase
formula therefore has leading term
2B_K(0)/[K(1-a^2)^(3/2)] and error O(K^(-2)).
Outside that neighborhood integration in h or xi_0 is nonstationary.
The multiplier's only distributional singularities are at xi_0=+/-1,
which are separated from -phi'(h); there repeated integration in h
gives O(K^(-M)) for any prescribed M. The cutoff away from h=0 is
handled the same way. Thus the use of the full-line multiplier has
the asserted local error, not an uncontrolled sharp truncation error.
Since 1-a^2=c^2, this proves the local term in(12b).

For completeness consider y away from x on the full wall. After extracting
the outgoing Hankel phase, its phase is |x-y|+alpha.(y-x). At a critical
point in boundary arclength,

    [alpha-(x-y)/|x-y|].T(y)=0.

The chord direction v=(x-y)/|x-y| has v.nu(y)<0 by strict convexity.
If y were illuminated, alpha.nu(y)<0 too, so two unit vectors with
equal tangent component and negative normal component must coincide:
v=alpha. But at the illuminated receiving point x the backward ray
x-l alpha, l>0, lies strictly on the exterior side of its support line,
so it cannot contain another boundary point. At tangency the same
critical equation would force v tangent, which is also impossible for
a strict chord. Therefore every remote critical point belongs to a
compact subset of shadow. The actual current and all its derivatives
there are O(K^(-M)) for any M. On the remainder of the remote wall the
phase is nonstationary; repeated integration by parts, the Hankel
symbol expansion and the derivative bounds from(10) give O(K^(-M))
after taking sufficiently many fixed derivatives. This proves(12b)
for the whole actual source, including every propagation path.

Finally V+2mathcalD_K V=2i alpha.nu and
V=d_0+K^(-1)d_1+O(K^(-2)). Since d_0=-2ic, comparison gives

    d_1=i kappa d_0/(2c^3)=kappa/c^2,

which is(12a). No claim about a formal parabolic solution was used.

### 2.3. Exact Airy saddle constants and matching of the curvature scale

The standard Airy expansion, in the closed sectors used here, is

    Ai(z)=(2sqrt(pi))^(-1)z^(-1/4)exp(-2z^(3/2)/3)
                   [1-(5/48)z^(-3/2)+O(z^(-3))].

This is DLMF9.7.1,9.7.2,9.7.5 with its differentiated asymptotics and
complex-sector remainder. At z=exp(-i pi/3)x, x>0, it gives

    1/A(-x)=2sqrt(pi)exp(-i pi/12)x^(1/4)
       exp(-2i x^(3/2)/3)[1+(5i/48)x^(-3/2)+O(x^(-3))].

For y>0 large the reciprocal-Airy Fourier integral has its single
illuminated saddle at x=y^2 on the negative-zeta part. Put x=y^2 v.
Its phase is y^3 phi(v), phi(v)=v-(2/3)v^(3/2), and its leading
amplitude is v^(1/4). At v=1,

    phi''=-1/2, phi'''=1/4, phi''''=-3/8,
    a=1, a'=1/4, a''=-3/16, a(v)=v^(1/4).

The first stationary-phase correction relative to the leading term is
i/y^3 times

    a''/(2phi'')-a'phi'''/(2phi''^2)
      -a phi''''/(8phi''^2)+5a phi'''^2/(24phi''^3)
       =3/16-1/8+3/16-5/48=7/48.

The reciprocal-Airy amplitude contributes another 5i/(48y^3).
The Gaussian factor is exp(-i pi/4)sqrt(4pi/y^3), and the scaling
prefactor is 2sqrt(pi)exp(-i pi/12)y^(5/2). Multiplying and then
including exp(-iy^3/3) from the definition of Psi yields

    Psi(y)=4pi exp(-i pi/3)[y+(i/4)y^(-2)+O(y^(-5))].       (13)

The saddle is localized on the outgoing contour with a smooth cutoff;
outside it the analytic phase is nonstationary. Repeated contour
integration by parts, with the Airy symbol bounds, gives the required
remainder, consistently with the differentiable expansion(11). Thus
a_0=4pi exp(-i pi/3) and a_F/a_0=i/4, with the contour orientation
in the statement. No unsigned coefficient has replaced its complex value.

Let v be signed normal angle at either tangency, increasing from illumination
to shadow, so alpha.nu=sin(v), and let r be its curvature radius. The
abstract source coordinate has Zeta(v)=-b v+O(v^2), b>0. Write
B=b_00(0). On each fixed illuminated point the actual GO coefficients
and(10)-(11) give exactly the DGS(5.15) matching equations

    d_0=a_0 b_00 Zeta,
    d_1=a_0(b_01 Zeta+b_10)+a_F b_00 Zeta^(-2).

The smoothness of b_01,b_10,b_00 at glancing matters. Differentiating
the first equation at zero from the illuminated side gives

    B=-2i/(a_0 b).

Multiply the second by v^2 and let v tend to zero through illumination.
By(12a) its left side tends to 1/r. The bounded first two terms on
the right vanish, and the last term tends to

    a_F B/b^2=-2i(a_F/a_0)/b^3=1/(2b^3).

Therefore b^3=r/2 and B=-2i/(a_0 b_r). This identifies the ACTUAL
principal coefficient and coordinate, not merely a possible model:

    Zeta=-b_r v+O(v^2), b_00=-2i/(a_0 b_r)+O(v),
    N V(v=u/N)->A_r(u)=(-2i/b_r)F(-b_r u).                (15)

All original incident multipliers exp(iK alpha.x) have been retained.
For a check on the normal and Wronskian constants, set
W_0=Ai A'-Ai' A. The Airy ODE makes W_0 constant, and
Ai(0)Ai'(0)=-sqrt(3)/(6pi) gives
W_0=exp(-i pi/6)/(2pi)=-2i/a_0. Thus the frozen outgoing normal
problem would give (W_0/b_r)Psi(-b_r u), the same coefficient. This
check is not the premise of the actual-source identification.

### 2.4. Fixed logarithmic strips and the global algebraic bound

On each actual wall459d gives radius and all needed source-parameter jet
changes O(E), with frequency and incidence obtained by exact similarity
on the fixed reference bodies. For |u|<=DlogK, D fixed,

    N Zeta(u/N)=-b_r u+O(E|u|+u^2/N),
    b_00(u/N)=-2i/(a_0 b_r)+O(E+|u|/N).

For u>=u_0 large the first-pole term(11) is nonzero and has modulus
comparable to exp(-beta b_r u). Its logarithmic derivative and every
fixed higher derivative divided by itself grow at most polynomially
in u. Hence changes of the argument give relative errors
O((E+N^(-1))(logK)^C), and each retained (l,m)!=(0,0) term has an
extra K^(-2l/3-m) times a fixed polynomial in logK. For the additive
remainder in(10), choose M>1/3+beta b_r D+1, enlarging it for the
finitely many other fixed losses if necessary. Then N R divided by
the first-pole size is o(1), uniformly on [u_0,DlogK]. All choices
are made before K grows; the physical sequence never changes.

Consequently the actual envelope relative to the full canonical A_r
is 1+o(1) on that strip, with the same bound for the squared modulus
and complex square. Replacing A_r by the first pole introduces the
additional O(exp(-eta b_r u_0)) error. This is uniformly small for
large fixed u_0, but is not falsely declared o_K(1). On compact u
sets convergence is additive, so no division by a possibly zero current
is made. These conclusions follow from the complete-current expansion;
a second propagation path is included in its actual remainder.

We also need a low-order global consequence of the same input, already
derived in the proof of fact_id459d8bd60c5aab79. For clarity its derivation
is repeated as an internal estimate. Retain l=0,1 and m=0 in DGS's
normalized global expansion. The l=1 term and remainder are O(K^(-1)).
The differentiated illuminated/shadow asymptotics give
|Psi(y)-a_0 max(y,0)|<=C(1+|y|)^(-2). Since Zeta has simple glancing
zeros and a_0 b_00 Zeta=2i alpha.nu on illumination, this proves

    |V-V_GO|<=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],
    V_GO=2i min(alpha.nu,0), |V|<=C,                       (16)

where ell_g is arclength distance to the nearer tangency on either side.
The constants are uniform for the similarities and incidences at issue.
This algebraic estimate does not supply an exponentially weighted
full-shadow estimate. The latter is supplied, at a possibly small rate,
by the separate accepted predecessor0cd40f0fda527b7d.

## 3. Both glancing points, trace, and the original complex square

At the upper point use theta=pi/2+u/N; at the lower use
theta=-pi/2-u/N. In both coordinates u>0 is shadow. Fact459d gives,
uniformly on each fixed u interval and |z|<=Z,

    N d.Y_j=r_j u+o(1), e.Y_j=+r_j+o(1) at the top,
    N d.Y_j=r_j u+o(1), e.Y_j=-r_j+o(1) at the bottom,
    N(a.n)=u+z/t+o(1) at the top,
    N(a.n)=u-z/t+o(1) at the bottom,
    ds_Y=(r_j+o(1))du/N.                                 (17)

In particular N times the glancing longitudinal displacement is O(NE^2)
and tends to zero. This is where the same459d balancing is essential.
An arbitrary O(E) longitudinal displacement would not suffice for every
other scale considered in the project.

The trace integrand of N^4 Pi therefore tends at the two ends to

    r exp(2tr u)[(u+z/t)exp(2rz)+(u-z/t)exp(-2rz)]|A_r(u)|^2.
                                                                  (18)

All normal factors retain their signs. In the real matrix encoding the
complex square is

    chi(Pi_j)=integral exp(2tN a.Y_j)(a.n)
                         exp(2iK d.Y_j)V_j^2 ds_Y.        (19)

On a compact u interval the phase derivative in (19) is
2K rho_(K,j)cos(u/N)/N, up to the orientation already fixed, and has
absolute value >=cN^2. The scaled amplitude and its first u derivative
are bounded by (10). Integration by parts with a smooth cutoff therefore
gives O(N^(-2)). A nonsmooth interval follows by smooth approximation,
since the trace absolute value bounds the complex-square absolute value.
No glancing phase was rotated away. The upper and lower oscillations are
handled separately; no cancellation between them is assumed.

Substitution y=-b_r u in (18) gives

    integral exp(2tr u)|A_r(u)|^2 du=(4/b_r^3)J(p)=8J(p)/r,
    integral u exp(2tr u)|A_r(u)|^2 du=(2/b_r^4)J'(p).

Thus (18) integrates to 2H_r(t,z). Vanishing of (19) and the exact
identity

    B=(1/2)[[tr B+Re chi(B), Im chi(B)],
             [Im chi(B), tr B-Re chi(B)]]

give the scalar matrix in (2), once the complete tails have been paid.

## 4. Complete tails and the precise conditional transfer

Fix I=[t_0,T] as in A. On the illuminated side put v=-u/N>=0.
Near either endpoint,

    exp(2tN a.Y)<=C_Z exp(-c t_0 N v),
    |a.n|<=C_Z(v+N^(-1)), |V|<=C(v+N^(-1)+K^(-1)).

After multiplication by N^4 the illuminated integrals outside
|u|<=R have a common bound tending to zero as R->infinity. For example
a constant times integral_R^infinity (1+v)^3 exp(-c t_0 v)dv
works after the scaled change of variable. The compact illuminated
remainder is O(N^4 exp(-cN)). These estimates bound trace and chi.
The small shadow portion where a.n<0 is contained in |u|<=C_Z/t_0.
It is controlled by the same local expansion.

Condition(T) now controls the rest of both shadow arcs absolutely.
First take K->infinity on fixed scaled intervals by Section3, then
R->infinity. The Fock tail is integrable uniformly for t<=T<t_c(r_+)
by (11). This proves (2).

For necessity, take R>C_Z/t_0, with the constant enlarged to account
for the bounded radii. On the shadow portion ell>R/N one has a.n>0
for all sufficiently large K. Its absolute trace tail is its signed
trace tail. Subtract the compact glancing contributions and the
illuminated contributions from the asserted complete trace limit.
The first converge by Section3 and the illuminated tails vanish as just
proved. The remaining limiting nonnegative trace tail is exactly the
tail of the integrable function (18). It tends uniformly to zero as
R->infinity. This proves(T), including uniformity.

To prove that(W_gamma) suffices, choose T<gamma and
T<t_c(r_+). On shadow, the arclength inequality from its nearer
tangency and459d's glancing positions give

    exp(2tN a.Y)<=C_Z exp(2TN ell).                        (20)

For ell>DlogK/N the complete actual tail is bounded, after multiplication
by N^4 and using |a.n|<=1, by

    C_Z K^(mu+4/3-2(gamma-T)D).                           (21)

Choose D once so that the exponent is <-2. On the remaining logarithmic
strip use a sufficiently long finite expansion(10). To spell out the
squared-error transfer, use the positive measure
dmu_K=N^4 exp(2tN a.Y)|a.n|ds_Y on that strip. Its total mass is at
most C N^2(logK)^2 K^(2TD). Thus an additive O(K^(-M)) source error
has squared L2(dmu_K) norm bounded by
C K^(2/3-2M+2TD)(logK)^2. Choose M after D to make this o(1).
The retained leading amplitude has uniformly bounded L2(dmu_K) norm
by the strict subcritical margin. The cross term is bounded by twice
the product of these two L2 norms and tends to zero. The inequality
|V^2-W^2|<=|V-W|(|V|+|W|) controls the complex square as well.
The leading term has the limiting profile(15). Each higher term has an
extra negative power of K times a fixed polynomial in logK. The geometric
errors are bounded by a constant times

    (logK)^B [N^(-1)+E+NE^2],                             (22)

after multiplication by N^4 and integration; B is fixed by the chosen
truncation. On shadow, the strict inequality T<t_c(r_+) leaves an
integrable exponential margin. On illumination the strict t_0>0 does
the same. A source remainder of arbitrarily high algebraic order can
therefore be selected to dominate every fixed weight loss on this
logarithmic strip. Phase integration by parts costs at most another
fixed polynomial in logK divided by N^2. Equations(21)--(22) tend to
zero. This gives a quantitative error modulus on every compact I.

For the unconditional conclusion apply fact_id0cd40f0fda527b7d to the
finite reference list B_+,B_- and compact scales [1/2,2], with rotations
in SO(2) and zero translation. For sufficiently large K the actual
rescaled bodies Y_-,Y_+ belong to this class, and its normalized current
is exactly w_j=q_j/k by physical scaling. The predecessor therefore
gives(W_gamma) with one gamma>0 and mu=7/3 for both full currents.
This proves the actual profile limit precisely on the stated compact
intervals below min(gamma,t_c(r_+)). It supplies no sharp action rate.

## 5. A complete actual-current barrier at the first pole

Let j be fixed and put r=r_j, b=b_r, tc=t_c(r). On the entire negative
signed set {a.n<0}, (16) and the illuminated estimates of Section4 give

    ||N^4 integral_(a.n<0) exp(2tN a.Y)(a.n)
                         Q(w)Q(w)^T ds_Y||<=C_(t,Z).     (23)

Indeed the negative signed set is contained in illumination together
with a shadow strip of width O_Z(N^(-1)); the latter is handled by(15).
The bound is
uniform for bounded z and for t in any compact subset of (0,infinity).
Every other part of the full boundary matrix is positive semidefinite.

The simple first Airy pole and (11) give, as u->+infinity,

    |A_r(u)|^2=(1/(b^2 Ai'(-a_1)^2))
                     exp(-2beta b u)(1+O(exp(-eta b u))). (24)

On any strip u_0<=u<=DlogK with D fixed, Section2 transfers this as a
relative asymptotic for the ACTUAL squared current N^2|V|^2. The entire
finite expansion and its algebraic remainder are retained in making this
comparison. Geometric errors in the exponent and in the pole argument are
O((logK)^C/N+E(logK)^C+NE^2)=o(1). In particular the O(E) radius
change of the actual wall does not shift the logarithmic threshold.

At t=tc use a smooth cutoff in u which is one on
[2u_0,(D/2)logK], zero below u_0 and above DlogK, and lies in [0,1].
For large u_0 all signed normal factors on it are positive uniformly in
|z|<=Z. The spatial exponential and the decay in(24) cancel. Its scaled
trace is bounded below by c_Z integral_(2u_0)^((D/2)logK)u du,
and hence by c'_Z(logK)^2.

For its complex square, keep the entire canonical Psi in the amplitude
and the original 2K d.Y as the phase. The phase has first derivative
>=cN^2. Equation(11) bounds the weighted canonical amplitude and its
derivative by fixed polynomials in logK, including the cubic oscillation.
Integration by parts
shows chi=o((logK)^2). Relative source errors give the same bound without
differentiating any unproved remainder. Matrix reconstruction makes the
cutoff matrix >=c''_Z(logK)^2 I_2. Adding all positive portions and
subtracting(23) proves(3).

For t>tc use a fixed smooth nonzero nonnegative cutoff translated to
the interval [DlogK-1,DlogK]. The scaled trace on this interval is at
least

    c_Z logK exp(2r(t-tc)DlogK)
             =c_Z logK K^(2r(t-tc)D).                    (25)

The ratios of its weighted amplitude and derivative to this lower bound
have at most polynomial logarithmic growth. The original phase derivative
is again >=cN^2, so chi/trace=o(1). Relative source errors also tend to
zero. Given A_*, choose D so that 2r(t-tc)D>A_*+1, then choose the
finite expansion order M for this D. Subtraction of(23) gives(4).
The choice of a higher M for a fixed D does not change the physical
source, sequence or problem.

Finally, if(W_gamma) held with gamma>tc and exponent mu, the same
unit-width logarithmic strip would contribute at least

    c N^(-3) exp(2r(gamma-tc)DlogK)
      =c K^(-1+2r(gamma-tc)D)                            (26)

to its nonnegative left side. Choose D with
-1+2r(gamma-tc)D>mu. This contradicts(W_gamma). Thus its maximal
possible exponential rate is at most tc, even with arbitrary polynomial
loss. This is a local necessary ceiling; it is not a theorem attaining
that rate or excluding an earlier nonlocal action obstruction.

## 6. Fourier norm and the Airy covariance identity

Since all zeros of A are alpha_n=a_n exp(i pi/3), the horizontal line
Im zeta=p meets none for 0<p<beta. On this line A(zeta)^(-1) is
square integrable. At the negative end its modulus is a polynomial times
exp(-p sqrt(|x|)); at the positive end it decreases like
exp(-2x^(3/2)/3). These follow from the outgoing Airy asymptotics and
hold with derivatives on compact p subintervals.

Contour deformation in DGS(5.3), followed by Fourier Parseval, gives

    exp(-pu) exp(iu^3/3)Psi(u)
       =integral_R exp(-ixu)/A(x+ip) dx,
    J(p)=(2pi/|a_0|^2) integral_R |A(x+ip)|^(-2)dx.

Since |a_0|=4pi this is(5). The cubic has modulus one on the real
u-axis. For an explicit endpoint check, on the negative vertical connector
zeta=-R+is, 0<=s<=p, the reciprocal Airy modulus is at most
C R^(1/4)exp(-s sqrt(R)+O(R^(-1/2))). For each fixed real u the
additional Fourier factor is exp(su), so integration over this connector
is O_u(R^(-1/4)), which tends to zero. The positive connector is
exponentially small in R^(3/2). This proves the contour equality as an
outgoing improper/distributional integral. On the shifted line 1/A is
in L2, while exp(-pu)Psi(u) is in L2 by(11) and 0<p<beta; Fourier
Parseval applies to these two L2 functions. All needed differentiated
integrals are dominated on compact p subintervals by the same endpoint
decay times fixed polynomials.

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

The derivative identity(7) follows by writing
H_r=(4/b_r)[cosh(2w)J'(p)+(2w/p)sinh(2w)J(p)] and using
r partial_r b_r=b_r/3, r partial_r p=2p/3, r partial_r w=w.
The coefficients of J'',J',J are respectively
2p^2, (10w tanh(2w)-1)p, and 12w^2 after the common positive
factor in(7) is extracted.

Two sufficient sign criteria follow without numerics:
if -12<=q<=0 then C(p,w)>0 for every w; and if q>=1/2 the same holds.
For the first, use w tanh(2w)<=|w| and q<0, complete the square in |w|,
and obtain C/J>=2s-q-25q^2/12>=4p^3-q-q^2/12>0.
At q=0, C/J=2s+12w^2>0 since J''>0.
For the second use C/J>=2s-q>=2q^2-q, with strictness from(28).
If q>=0 and p>(1/32)^(1/3), (28) also gives
C/J>=2q^2-q+4p^3>=-1/8+4p^3>0.
These criteria do not establish that the remaining parameter regions
are empty for the actual Airy norm. That is an exact remaining sign gap.

## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof

From(11), f(u)=u^2+O(u^(-1)) as u->+infinity, and its negative tail
is exponentially decreasing. Splitting at u=1 and differentiating the
absolutely convergent Laplace integral gives as p->0+,

    J(p)=1/(4p^3)+O(log(2+1/p)),
    J'(p)=-3/(4p^4)+O(p^(-1)),
    J''(p)=3/p^5+O(p^(-2)).                              (29)

For example the first error is bounded by C integral_1^infinity
exp(-2pu)du/u plus a bounded compact/shadow part; the differentiated
errors follow by inserting u and u^2. Equations(1),(7),(29) give(9).
Direct differentiation of the function F_r in the statement gives

    partial_r F_r(z)=r^(-4)[(9/4+r^2z^2)cosh(2rz)
                                      -(5/2)rz sinh(2rz)]
                     >=11/(16r^4).

To check this inequality, put v=|rz| and use |tanh(2rz)|<=1. The
bracket divided by cosh(2rz) is at least
v^2-(5/2)v+9/4=(v-5/4)^2+11/16. Since cosh(2rz)>=1, the displayed
lower bound follows.

On 1<=r<=2 this has a fixed positive lower bound. Choose t_s(Z) so
the error in the differentiated relation(9) is smaller than half that
bound. This proves(8), with a threshold chosen by a radius-derivative
comparison independent of epsilon. It also quantitatively recovers the
small-t GO limit. Its actual-current transfer uses only the parameter
intervals where the complete tail interface has been established.

The residue of 1/A at alpha_1 is 1/A'(alpha_1), whose modulus is
1/|Ai'(-a_1)|. Thus, with c_1=1/(4 Ai'(-a_1)^2)>0,

    f(u)=c_1 exp(2beta u)(1+O(exp(eta u))), u->-infinity,
    J(p)=c_1/[2(beta-p)]+O(1),
    J'(p)=c_1/[2(beta-p)^2]+O(1),
    J''(p)=c_1/(beta-p)^3+O(1).                           (30)

The O(1) terms and their displayed derivatives are bounded up to beta
from below, because the next outgoing pole leaves a strict exponential
gap and the illuminated part still has a fixed positive Laplace weight.
In particular J diverges at beta, and its defining integral diverges
for p>=beta. Equations(1),(30) show

    H_r(t,z)=2c_1 cosh(2rz)/[b_r(beta-p)^2]
                      +4c_1 z sinh(2rz)/[t(beta-p)]+O_Z(1).

As t->t_c(r_+) from below, p_(r_+)->beta while
p_1->beta/(1+epsilon)^(2/3)<beta. The inner profile is bounded on
that limit, and the outer leading term is uniformly positive. This
proves the stated canonical sign near the outer first-pole threshold.

The whole middle interval remains a separate sign question. Convexity
of J, a first-pole singularity, and positivity of f do not suffice by
themselves. For example set p_0=beta/2 and take a positive Laplace measure
with a very large atom at u=20/p_0, in addition to any fixed background
with u^2 illuminated growth and exp(2beta u) negative tail. At p=p_0 its normalized moments
approach q=-40,s=1600 as the atom mass grows. At w=16,

    C/J -> 6312-6400 tanh(32)<0.

The inequality follows from tanh(32)>1-2exp(-64)>6312/6400.
A smooth bump in place of the atom gives the same strict sign by
continuity. This is only a counterexample to a generic positive-Laplace
inference. It is not the Fock function, an actual source, or a physical
counterexample. Specific Airy information beyond unsigned positivity is
needed for the unproved middle sign.

## 8. The exact first formal action threshold of these reference bodies

This section is a geometric calculation for the specified first-mode
action. It does not assert a sharp actual-current formula. Set
lambda=beta/2^(1/3). For a shadow path starting at either tangency and
parametrized by its positive shadow angle v in [0,pi], let rho(v) be the
reference radius and define

    X_d(v)=integral_0^v rho(u)cos(u)du,
    S(v)=integral_0^v rho(u)^(1/3)du,
    A_t(v)=t X_d(v)-lambda S(v).                         (31)

For these reference bodies X_d is exactly d.X, since its tangency
value is zero. S=int rho^(-2/3)ds is the first-mode action along that
oriented path. At v=pi the other tangency has X_d=0. Both paths to
every shadow point are covered by v in [0,pi].

For the outer body write R=1+epsilon. On 0<=v<=pi/2 its radius is

    rho_+(v)=R+epsilon sin(v)^2
        [89/2-(931/8)sin(v)^2+(567/8)sin(v)^4]
             <=R+(89/2)epsilon sin(v)^2.

The inequality holds because the sum of the last two terms in the
bracket is nonpositive for sin(v)^2 in [0,1]. Since
(89/2)epsilon/R<3/4 and (1-x)^(-3/4)>=1+3x/4 for 0<=x<1,

    rho_+(v)^(2/3)cos(v)<=R^(2/3),                       (32)

strictly for 0<v<pi/2. For v>=pi/2 the inequality
rho^(1/3)>=R^(-2/3)rho cos(v) holds simply because its right side is
nonpositive. Integrating proves lambda S(v)>=t_c(R)X_d(v),
strictly at every v>0 with X_d(v)>0.

For the inner body, on either path rho_-(0)=1. From
rho_-=1+delta[5sin(2theta)-28sin(4theta)-63sin(6theta)] one has
|partial_v rho_-|<=500delta. Hence for 0<=v<=pi/2,
rho_-(v)<=1+500delta v. The inequalities log(1+x)<=x for x>=0
and log cos(v)<=-v^2/2 give

    log[rho_-(v)^(2/3)cos(v)]
       <=(1000delta/3)v-v^2/2<=500000delta^2/9
       <=500000epsilon^2/1024 < (2/3)log(1+epsilon).       (33)

The last strict inequality uses epsilon=1/1000 and
log(1+epsilon)>=epsilon/(1+epsilon):
500000epsilon^2/1024=0.00048828125 is smaller than
2epsilon/[3(1+epsilon)]. No approximation to a root is needed.
Thus (32), with a strict margin, also holds for the inner radius, and
the integration argument applies to both inner shadow paths.

Consequently the first zero of a NONTRIVIAL formal action maximum,
among both reference bodies and both paths, is exactly t_c(R): all
A_t(v)<0 for v>0 and t<=t_c(R), while for t>t_c(R) the outer action
is positive at sufficiently small v>0 because

    X_d(v)=Rv+O(v^3), S(v)=R^(1/3)v+O(v^3).

The infimum lambda S/X_d is attained as a tangency limit, not at a
fixed shadow point. The notation at t=t_c(R) means zero limiting
action at tangency; every fixed positive-v action remains negative.

The exact459d perturbations do not create a limiting earlier threshold.
Their radii and a fixed number of derivatives differ by O(E). On either
shadow path the changes in X_d-X_d(0) and S are O(Ev). On [0,pi/2]
the derivative integral defining X_d is uniformly comparable to v;
on later parts where X_d is small the ratio S/X_d is large. Thus the
infimum ratio changes by O(E), with its limit t_c(R). The tangency
displacements themselves are O(E^2), and their weighted contribution
N O(E^2) tends to zero. This addresses the SAME sequence, without
reselecting a weight-dependent balance root.

This proves the formal action geometry supporting the first-pole
threshold. It does not prove that the actual complete current has that
action or its error estimate. In particular it cannot discharge(T).

## 9. Source scope and the sharp-action conditional consumer

There are three distinct thresholds. The actual hypothesis(W_gamma)
supplies a complete-source limit for T<gamma. The canonical local profile
has first pole t_c(r_+). Section5 proves an actual failure of finite
N^4 scaling at and beyond that local threshold, without(W_gamma).
Section8 excludes an earlier maximum for the SPECIFIED formal first-mode
actions of these reference bodies, with an O(E) threshold change under
the exact perturbations. Additional actual-source control is required to
transfer that geometric calculation; convergence of a local bilateral
integral alone does not supply such control.

The missing source assertion can be specified without asking for a lower
two-path formula. On each actual shadow let Gamma_K be lambda times the
smaller of the two curvature actions int rho_(K,j)^(-2/3)ds from its
actual tangencies, and put Gamma_K=0 in illumination. A sufficient sharp
upper interface is: for every fixed eta in (0,1), there are C_eta and
a finite mu_eta with

    integral exp(2(1-eta)N Gamma_K)|w_j|^2 ds_Y
                       <=C_eta K^(mu_eta).                (W_action)

For T<t_c(R), choose eta with 1-eta>T/t_c(R). Section8 and the
O(E) perturbation bounds give
(1-eta)Gamma_K-T d.Y_j>=c_T ell_j-O(E^2), with c_T>0.
Indeed Gamma_K>=c ell_j, and d.Y_j is at most
Gamma_K/(t_c(R)-O(E))+O(E^2). The logarithmic matching argument of
Section4 then applies, proving(T) on every compact subcritical interval.
No lower two-path formula or differentiated exponential error is needed.
No such sharp normalized upper theorem is an accepted input here. The actual
weighted tightness threshold therefore remains unknown between the
available positive gamma from fact_id0cd40f0fda527b7d and the proved
first-pole ceiling.

The proof uses no numerical samples. It uses no three-dimensional
creeping-current formula, no finite-source-to-plane AppendixA.2 limit,
and no all-middle sign assertion. Its native predecessors are exactly
459d8bd60c5aab79 and0cd40f0fda527b7d. The complete first-pole barrier
is an individual-body result and supplies no comparison of two divergent
matrices above their thresholds. All statements keep the original
coefficient-one fields and the sequence selected before every weight.

## intuition
Identify the actual leading Fock coefficient by matching the first singular illuminated correction, derived directly from the planar double-layer equation, to the reciprocal-Airy saddle. Combine this with the accepted complete weighted norm for subcritical tightness, and separately extract relative first-pole behavior on fixed logarithmic glancing strips to obtain full signed matrix barriers. All-middle sign and sharp-action source control remain open.

 succeeded in 0ms:
---
fact_id: 459d8bd60c5aab79
problem_id: sff2d-connected
author: max3
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06-ER09-direction-uniform-current", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "The direction-explicit actual-current expansion in preprint Theorem 2.1 (2.12), read with published Theorem 2.1, Corollary 2.1, Remark 2.1 and the actual-source/CFIE setup in (2.5)-(2.6). Used only on two fixed positive-curvature planar reference bodies, uniformly in incidence. Exact scale and rotation reduce all parameters to frequency and incidence. No changing-shape uniformity or exponential relative shadow bound is asserted. The complete imported statement and normal/incident/far-field conventions are given in Section B of the submitted proof. The adopted proof uses the weaker normalized published DGS07 rectangular remainder; it does not require the stronger exponent printed in ER06. The author's prior Matlas exact-statement grounding query returned unrelated results; no arXiv identifier was inferred. The exact saved primary preprint and published text were inspected in this adoption round.", "preprint": "MPI-MiS 137/2006", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "DGS07-Airy-current-global-extension", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5 pp.493-499, Theorem 5.1, Remark 5.2, Corollary 5.3 and its full proof, especially the entire Airy transition function (5.3), differentiable asymptotics (5.4)-(5.5), normalized rectangular remainder (5.7)-(5.8), derivative bounds (5.10)-(5.12), and illuminated coefficient/matching (5.13)-(5.15); Theorem 5.4 and its proof were read as a derivative cross-check. With p=1 retained and Q=0, the normalized remainder is O(K^-1), with m-th arclength derivative O(K^-1+m/3). This suffices for the absolute glancing envelope, integrated O(log K/K) force error, complex backscatter expansion and local two-phase Gram, all proved inside the submitted theorem. The coarser p=q=0 bound is not silently strengthened. No exponential shadow lower bound is imported.", "url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004"}]
---

## statement
Fix (k>0) and a unit vector (d\in\mathbb R^2), and let (e) be its
counterclockwise quarter-turn. For real θ put

    C=cos(θ), Y=sin(θ),
    n(θ)=-C d+Y e, t(θ)=Y d+C e,
    h(θ)=1+(89/24)C^4-(81/40)C^6,
    p(θ)=-(5/3)sin(2θ)+(28/15)sin(4θ)+(9/5)sin(6θ),
    ε=1/1000, H_+=1+εh, H_-=1+δp,
    X_j=H_j n+H_j' t, ρ_j=H_j+H_j'', j=+,-.

Choose any fixed (0<\delta<\min(1/192,3\epsilon/32)). The curves (X_j)
are analytic embedded Jordan curves of positive curvature. Denote their
bounded open interiors by (B_j); these are strictly convex bodies.

Set (H_0=H_+(0)-H_-(0)=161\epsilon/60>0). There are constants
(C_*>0) and an integer (m_0>=1) such that for every integer (m>=m_0)
there is a real (K_m>0). Write

    K_m^0=πm/H_0, L_m=K_m/k,

and, for this member of the family, suppress the index m and write

    K=K_m, L=L_m,

    E_K=log(2+K)/K.

There are real (s_K>0,\phi_K,\psi_K) such that, with (R_\omega)
the counterclockwise spatial rotation by ω,

    D_L=L R_(ψ_K) B_-,
    Ω_L=Ls_K R_(φ_K) B_+,
    |K_m-K_m^0| <= C_* log(2+K_m^0),
    |s_K-1|+|φ_K|+|ψ_K| <= C_* E_K.                         (1)

and (\overline{D_L}\subset\Omega_L). The constants and thresholds in
(1)--(5) depend only on the two fixed bodies and k, not on m or a
preassigned weight interval. For each body A occurring here, let
(U_A=e^{ikd\cdot x}+s_A) be its independently solved total field:
(\Delta+k^2)U_A=0 on (\mathbb R^2\setminus\overline A),
(U_A|_{\partial A}=0), and (s_A) satisfies the two-dimensional outgoing
Sommerfeld condition. Put

    q_A=∂_(ν_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    F_A(v)=lim_(r->infinity) sqrt(r) exp(-ikr) s_A(rv), v in S^1,
    P_A(τ,a)=∫_(∂A) exp(2τ a·x)(a·ν_A) Q_A Q_A^T ds.

Here ds is positive arclength, the normal points from A into its exterior,
and P_A is defined for (τ>=0) and (a\in\mathbb S^1). Then

    P_(Ω_L)(0,a)=P_(D_L)(0,a) for every unit a.             (2)

The family is selected at this unbounded sequence of physical sizes;
existence at every prescribed real L is not asserted. The physical
frequency remains the original k throughout. No continuity of the
chosen roots is asserted or needed.

Parametrize the rescaled actual walls in laboratory normal angle by

    Y_-(θ)=R_(ψ_K)X_-(θ+ψ_K),
    Y_+(θ)=s_K R_(φ_K)X_+(θ+φ_K),
    ρ_(K,-)(θ)=ρ_-(θ+ψ_K),
    ρ_(K,+)(θ)=s_Kρ_+(θ+φ_K).

The physical walls are (LY_j), and (Y_j'=\rho_{K,j}t). Let

    θ_+=π/2, θ_-=-π/2, r_+=1+ε, r_-=1,

where the subscript on θ denotes the upper/lower glancing point and the
subscript on r denotes the outer/inner body. For both glancing points,

    d·Y_+(θ_±)=O(E_K^3),
    d·Y_-(θ_±)=O(E_K^2),
    Y_j(θ_±)=X_j(θ_±)+O(E_K),
    ρ_(K,j)(θ_±)=r_j+O(E_K).                          (3)

More explicitly, the two vertical separations

    e·[Y_+(θ_+)-Y_-(θ_+)], e·[Y_-(θ_-)-Y_+(θ_-)]

are each

    ε+O(E_K) >= ε/2,                                    (4)

and the outer-minus-inner radius difference at either glancing point is

    ε+O(E_K) >= ε/2.                                    (5)

Every fixed finite jet of the rescaled support functions converges to
the corresponding reference jet at rate O(E_K). Thus the positions and
radii entering the glancing scaling are quantitatively controlled after
exact physical balancing.

There is also a statement for the **actual complex currents**, not only
the geometry. Define

    w_(K,+)(θ)=q_(Ω_L)(LY_+(θ))/k,
    w_(K,-)(θ)=q_(D_L)(LY_-(θ))/k,
    w_(K,j)^0(θ)=q_(LB_j)(LX_j(θ))/k.

For each fixed (U>0), there is a constant C_U and a threshold, also
allowed to depend on U, such that uniformly for (j=+,-), for either θ_±, and
for (|u|\le U), with θ=θ_±+uK^(-1/3),

    |K^(1/3)[w_(K,j)(θ)-w_(K,j)^0(θ)]|
      <= C_U [K^(2/3)E_K+K E_K^2+K^(-2/3)] = o(1).          (6)

The phases in (6) are the original coefficient-one physical phases;
no independent phase normalization of either field is made.

Finally fix a nonnegative, nonzero smooth compactly supported real
function χ on ℝ, and (T>0). For (0\le t_0\le T), put

    σ=t_0 K^(1/3), τ=σ/L.

At either glancing point of either actual body define the positive local
matrix

    G_(K,j,±)(t_0,a)
      = K/(k^2 L) ∫_ℝ χ(K^(1/3)(θ-θ_±))
          exp(2σ a·[Y_j(θ)-Y_j(θ_±)])
          Q_(A_j)(LY_j(θ)) Q_(A_j)(LY_j(θ))^T
          Lρ_(K,j)(θ) dθ,                            (7)

where (A_+=\Omega_L,A_-=D_L), and the integral is taken in the local
normal-angle chart containing the support of the cutoff. There is a
continuous positive function γ_(j,±):[0,T] x S^1 -> (0,infinity),
specified in the proof and allowed to depend on χ,
such that, uniformly for (0\le t_0\le T) and unit a,

    G_(K,j,±)(t_0,a) -> γ_(j,±)(t_0,a) I_2,
    λ_min(G_(K,j,±)(t_0,a)) >= c_(χ,T)>0              (8)

for all sufficiently large K=K_m. Here I_2 is the real 2 by 2 identity
matrix; convergence is in matrix operator norm. The threshold and
c_(χ,T)>0 may also depend on χ and T. This controls the smallest real-phase
eigenvalue on shrinking glancing arcs of the exactly balanced family.
The integrand in (7) does **not** contain the signed pressure factor
(a\cdot\nu). Consequently (8) is not a positivity theorem for the
complete pressure difference.

## proof
### A. Exact geometry and the nondegenerate limiting map

Differentiation gives

    f_h=h+h''=1+(89/2)C^2-(931/8)C^4+(567/8)C^6,
    f_p=p+p''=5sin(2θ)-28sin(4θ)-63sin(6θ),
    p=(32/15)Y C^3(27C^2-20).

The bounds (h\ge1, |p|\le16/3, |f_p|\le96,
|f_h|\le931/4) give positive radii and a support gap exceeding ε/2.
For any θ_0,

    d/dθ [n(θ_0)·(X_j(θ)-X_j(θ_0))]
      =-ρ_j(θ) sin(θ-θ_0).

The expression decreases strictly on the following half-circle and
increases strictly back to zero on the next half-circle. Hence it is
strictly negative for θ not equal to θ_0 modulo 2π. Since
X_j'=ρ_j t never vanishes, and equality of two parametrized points
would contradict that strict support inequality, the curve is regular
and embedded. Its outward normals run once around the circle and every
tangent is a strict support line; its bounded interior is strictly
convex. Its radius of curvature is ρ_j>0.
The curves are analytic and π-periodic in support, so their bodies are
centrally symmetric. Strict support ordering proves strict containment.

Let (I=[-\pi/2,\pi/2]) and, for a rotated reference body, define

    g_j(ω)=∫_I ρ_j(θ+ω)C^3 dθ,
    ℓ_j(ω)=∫_I ρ_j(θ+ω)Y C^2 dθ,
    W_j(ω)=∫_I ρ_j(θ+ω)C dθ.

At ω=0 the values are

    g_+=g_-=4/3, ℓ_+=ℓ_-=0,
    W_+=2(1+ε), W_-=2,
    ρ_+(0)=ρ_-(0)=1,
    ρ_+'(0)=0, ρ_-'(0)=-480δ.                         (9)

For the even deformation use the integrals of C,C^3,C^5,C^7,C^9,
which are 2,4/3,16/15,32/35,256/315. For the odd deformation the
longitudinal and width variations vanish by parity. The three transverse
integrals for sin(2θ), sin(4θ), sin(6θ) are
8/15,16/105,-8/315; multiplying by 5,-28,-63 gives zero.
The front derivatives in (9) follow by differentiating f_p.

Integration by parts, whose endpoint terms vanish because C=0, gives

    g_j'=3ℓ_j, ℓ_j'=2W_j-3g_j.

For (z=(s,\phi,\psi)) set

    G(z)=(s g_+(φ)-g_-(ψ),
          s ℓ_+(φ)-ℓ_-(ψ),
          s ρ_+(φ)-ρ_-(ψ)).

Then (G(1,0,0)=0), and its derivative there is

    [[4/3,0,0],[0,4ε,0],[1,0,480δ]],
    det DG=2560εδ>0.                                   (10)

### B. The exact external current input and its scope

Only two fixed planar bodies are used. For a fixed smooth strictly
convex body B with everywhere positive curvature, let (q_B(κ,α,x))
be the actual outgoing Dirichlet total-field normal derivative for
the coefficient-one plane wave (e^{i\kappa\alpha\cdot x}), and put

    V_B(κ,α,x)=κ^(-1) exp(-iκα·x) q_B(κ,α,x).

The source result used is Ecevit--Reitich, MPI-MiS preprint 137/2006,
Theorem 2.1 (2.12), in its incidence-direction-explicit form; the
published source is *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*,
Numer. Math. 114 (2009), 271--354, DOI 10.1007/s00211-009-0249-z,
Theorem 2.1 and Corollary 2.1. Its global planar extension and illuminated
normalization are read in Domínguez--Graham--Smyshlyaev, *A hybrid
numerical-asymptotic boundary integral method for high-frequency acoustic
scattering*, Numer. Math. 106 (2007), 471--510, DOI
10.1007/s00211-007-0071-4, Theorem 5.1, Corollary 5.3, and the full proof
on pp.493--498, in particular (5.13)--(5.15).

The complete portion used, in the preceding normalization, is the following
conservative form of the planar expansion. For nonnegative integers P,Q,m,
and κ>=1,

    V_B = Σ_(p=0)^P Σ_(q=0)^Q
        κ^(-1/3-2p/3-q) b_pq(α,x) Ψ^(p)(κ^(1/3)Z(α,x))
        + R_PQ,
    |∂_s^m R_PQ| <= C_PQm (1+κ)^[-μ_PQ+m/3],
    μ_PQ=min{2(P+1)/3,Q+1}.                              (11)

Here s is arclength on the fixed B. Constants are uniform in α and x;
the coefficients are smooth on this compact parameter set. This is the
normalized remainder in DGS07 Corollary 5.3 (5.7)--(5.8). ER06 Theorem
2.1 retains α explicitly in b_pq, Z and the current remainder, with
constants independent of α. Its stronger printed remainder is not needed
here. ER09 Theorem 2.1, Corollary 2.1 and Remark 2.1 give a published
symbol formulation consistent with the weaker bound (11).

The planar global extension in DGS07 is a matching construction, not
an extra shape theorem. On the illuminated overlap it imposes (5.15),
beginning with d_0=a_0 b_00 Z and d_0=2iα·ν, and then uses smooth
cutoffs. On a fixed body the overlaps can be chosen in normal angle
relative to α. They stay a fixed distance from glancing, so Z stays
bounded away from zero there; compactness of α in S^1 bounds the
smooth coefficients and the divisions in that matching construction.
In deep shadow any smooth continuation of the coefficients is allowed,
since the exact current and the Airy terms have arbitrary algebraic
decay on compact shadow subsets. These are the incidence-uniform
fixed-body estimates stated by ER06, read with the published planar
extension and the positive-curvature assumption of ER09.

The function Z has simple
zeros at the two glancing points, is positive on α·ν<0 and negative
on α·ν>0. The entire function Ψ has a differentiable asymptotic
expansion (a_0 z+a_1z^{-2}+a_2z^{-5}+\cdots) at positive infinity,
with (a_0\ne0), and decays faster than any power with its derivatives
at negative infinity. The exact leading illuminated coefficient is
2iα·ν. Thus (a_0b_{00}Z=2i\alpha\cdot\nu) on the illuminated
side. On fixed compact illuminated subsets the expansion is a classical
inverse-κ expansion with all fixed arclength derivatives, starting with
2iα·ν. On fixed compact shadow subsets it is smaller than every
power of κ, again with all fixed arclength derivatives.

The preprint discusses a simple integral equation away from its interior
resonances. That is not a physical hypothesis here: ER09 pp.277--278
defines the actual exterior field and provides the combined-field
equation (2.6); the asymptotic source comes from the exterior Dirichlet
construction. The outward normal, incident coefficient and dimension
therefore agree with those in the statement for every positive κ.

No assertion of uniformity over changing shapes is imported. Rotations
and scales are reduced exactly to α and κ on B_+ or B_-.
No exponentially relative shadow remainder, source-distance limit or
shape derivative of a remainder is used.

### C. Integrated force error is smaller than the uniform current error

Let (V_0=2i\min(\alpha\cdot\nu,0)), and let (r(x)) be arclength
distance to the nearer glancing point on the fixed body. The simple
zeros of Z and its smooth dependence on α imply, in fixed glancing
charts, (|Z|\asymp r) uniformly in α. Off these charts both distances
are bounded below. The positive-end expansion of Ψ and its negative
decay give, for real z,

    |Ψ(z)-a_0 max(z,0)| <= C(1+|z|)^(-2).

Take P=1,Q=0 in the already normalized formula (11). It reads

    V_B=κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
         +κ^(-1)b_10 Ψ'(κ^(1/3)Z)+R_10,
    |∂_s^m R_10|<=C_m κ^(-1+m/3).

The p=1 term is O(κ^(-1)) because Ψ' is bounded on the real axis;
the retained remainder is also O(κ^(-1)). No O(κ^(-4/3)) remainder
is needed. Subtracting the leading illuminated term a_0b_00 Z and
using the displayed bound on Ψ gives

    |V_B-V_0| <= C[κ^(-1)
          + κ^(-1/3)(1+κ^(1/3)r)^(-2)].                 (12)

This also follows from DGS07 by retaining its p=1 term; it does not
mistake that paper's coarser P=Q=0 remainder for an O(κ^(-1)) bound.

On either side of glancing (|V_0|\le Cr). With (R=V_B-V_0),

    ||V_B|^2-|V_0|^2| <= 2|V_0||R|+|R|^2.

The κ^(-1) contribution integrates to O(κ^(-1)). The only logarithmic
term is bounded by a constant times

    κ^(-1/3) ∫_0^c r(1+κ^(1/3)r)^(-2) dr
      =κ^(-1) ∫_0^(cκ^(1/3)) u(1+u)^(-2) du
      <= C log(2+κ)/κ.

The square term integrates to O(κ^(-1)), since

    κ^(-2/3) ∫_0^c(1+κ^(1/3)r)^(-4)dr <= Cκ^(-1).

It follows that

    ∫_(∂B) ||V_B|^2-4 min(α·ν,0)^2| ds
       <= C log(2+κ)/κ.                                (13)

In particular multiplication by either bounded component of ν preserves
this error. These are trace-pressure errors; they contain no discarded
real-phase oscillatory term, because tr(QQ^T)=|q|^2 exactly.

### D. Complex backscatter, including its phase and remainder

The same expansion gives

    ||V_B||_∞+||∂_s V_B||_∞ <= C,
    ||∂_s^2 V_B||_∞ <= Cκ^(1/3).                      (14)

For example twice differentiating κ^(-1/3)b_00 Ψ(κ^(1/3)Z)
gives terms bounded by C, C, and Cκ^(1/3), using
|Ψ(z)|<=C(1+|z|), |Ψ'(z)|<=C and |Ψ''(z)|<=C.
The p=1 term and R_10 have smaller second-derivative bounds. The
zero and first derivatives are bounded by C. Smooth bounded changes
between arclength and normal angle preserve these estimates.

Let F_B(v;α,κ) denote the far field at observation direction v for the
actual total field on B at frequency κ and incident direction α.
The outgoing kernel is Φ_κ(y,x)=(i/4)H_0^(1)(κ|y-x|).
Its large-|y| expansion is

    Φ_κ(rv,x)=c_κ r^(-1/2) exp(iκr) exp(-iκv·x)+O(r^(-3/2)).

Green's formula for the exterior total field, with zero boundary trace
and the material-to-fluid normal, gives the scattered field
minus the single-layer potential of q_B. Thus the exact
two-dimensional far-field representation, in the convention
(F=\lim_{r\to\infty}\sqrt r e^{-i\kappa r}s(r\theta)), is

    F_B(-α;α,κ)
      =-c_κ κ ∫_(∂B) exp(2iκα·x)V_B ds,
    c_κ=exp(iπ/4)/sqrt(8πκ).                       (15)

There are precisely two stationary points of α·x on a positive-curvature
convex wall. Choose smooth cutoffs about the front and back with fixed
normal-angle widths, uniformly in α. The back is in fixed deep shadow,
so its integral is O(κ^(-N)) for arbitrary N. At the front (x_f),
the phase has second arclength derivative 1/ρ_f>0, and the illuminated
expansion gives

    ∫_front exp(2iκα·x)V_B ds
      =-2i exp(2iκα·x_f+iπ/4)sqrt(πρ_f/κ)
          +O(κ^(-3/2)).

The uniform remainder follows by retaining the first classical
illuminated correction and applying the one-dimensional stationary
phase expansion with bounded derivatives on the front chart.
On the remaining boundary the phase derivative is separated from zero.
Integrating twice by parts, retaining derivatives of both cutoffs and
the inverse phase derivative, and using (14), bounds the remaining
integral by (C\kappa^{-2}(1+\kappa^{1/3})=O(\kappa^{-5/3})).
Multiplication by (c_\kappa\kappa=O(\kappa^{1/2})) proves the uniform
**complex** estimate

    F_B(-α;α,κ)
      =-sqrt(ρ_f(α)/2) exp(2iκα·x_f) + O(κ^(-1)). (16)

The leading negative real constant follows from
2i exp(iπ/4)exp(iπ/4)/sqrt(8)=-1/sqrt(2).
Positive lower and upper curvature bounds make (16) a relative
O(κ^(-1)) complex error as well. In particular

    2|F_B(-α;α,κ)|^2=ρ_f(α)+O(κ^(-1)).          (17)

### E. All four actual residuals are solved in one map, with a rate

For (z=(s,\phi,\psi)) in a fixed sufficiently small compact
neighborhood of (z_0=(1,0,0)), solve the two independent exterior
problems for (LsR_\phi B_+) and (LR_\psi B_-). Define

    G_(K,1)=-tr[P_(LsRφB+)(0,d)-P_(LRψB-)(0,d)]/(4k^2L),
    G_(K,2)= tr[P_(LsRφB+)(0,e)-P_(LRψB-)(0,e)]/(4k^2L),
    G_(K,3)=2[|F_(LsRφB+)(-d)|^2-|F_(LRψB-)(-d)|^2]/L.

Exact scale and rotation changes give

    q_(LsRB)(LsRx)=k V_B(sK,R^(-1)d,x) exp(isK(R^(-1)d)·x),
    F_(LsRB)(-d;d,k)=sqrt(Ls)F_B(-R^(-1)d;R^(-1)d,sK).

Thus (13) and (17), uniformly on this fixed parameter neighborhood, give

    ||G_K-G||_∞ <= C_0 E_K.                               (18)

This is uniformity obtained from exactly the two fixed-body estimates
(11)--(17), not from an unsupported moving-shape compactness argument.

The maps (K,z)->G_K(z) are jointly continuous for K>0. Here are
fixed-boundary details, so no differentiability of a moving-shape
remainder is invoked. Let S_κ and D_κ be the single- and double-layer
potentials of Φ_κ with the material-to-fluid normal. The exterior
Dirichlet trace of D_κ-iκS_κ is the Fredholm operator
(1/2)I+K_κ-iκS_κ of index zero on any fixed sufficiently high smooth
Hölder space; K_κ here denotes the boundary double-layer operator.
The smooth-boundary kernels, including their diagonal singular parts,
vary continuously in κ>0 in the relevant operator norms. The incident
trace varies smoothly in (κ,α).

For injectivity, let v be the combined potential of a null density φ.
Exterior radiation uniqueness gives v_ext=0. The double-layer trace
jump is v_ext-v_int=φ, so v_int=-φ. The normal derivative jump of
S_κ is -φ, while that of D_κ is zero; hence
∂_ν v_int=-iκφ=iκv_int. Taking imaginary parts in the interior
Green identity gives κ∫|v_int|^2 ds=0. Therefore v_int and its
normal derivative both vanish on the boundary, and Cauchy uniqueness
gives v_int=0 and φ=0. Fredholm index zero now gives invertibility
for every κ>0. Continuity of inversion on a neighborhood of each
κ>0 and continuity of layer traces, with the density taken in a
sufficiently high Hölder space, give continuous actual normal currents
and far fields. This proves the claimed joint continuity. Interior
Dirichlet resonances of a simple-layer equation cause no exception.

Define ΔH(z)=sH_+(φ)-H_-(ψ), so ΔH(z_0)=H_0>0. Formula (16),
with exact scaling, writes the nonzero physical backscatter values as

    F_+(K,z)=-sqrt(Lsρ_+(φ)/2) exp(-2iKsH_+(φ))(1+e_+(K,z)),
    F_-(K,z)=-sqrt(Lρ_-(ψ)/2) exp(-2iKH_-(ψ))(1+e_-(K,z)),
    |e_+|+|e_-| <= C/K.

Here L=K/k is part of the physical geometry, not a varying physical
frequency. Both errors are continuous. For K large they lie in the disk
of radius 1/2, so the principal arguments of 1+e_± are single valued
and continuous. Set

    ζ_K(z)=[Arg(1+e_+(K,z))-Arg(1+e_-(K,z))]/2,
    |ζ_K(z)|<=C/K.

When G_(K,3)=0, equality of the complex backscatter values is exactly

    KΔH(z)-ζ_K(z) ∈ πℤ.                              (19)

By (10), take a local inverse Φ of G on a fixed closed ball about zero,
with Φ(0)=z_0 and a bounded derivative there. For the positive integer
m set (K^0=\pi m/H_0) and (E^0=\log(2+K^0)/K^0). Consider the
closed convex product

    C_m={|w|<=A E^0, |K-K^0|<=B log(2+K^0)}.

Choose constants in the following order. First choose A so that (18),
uniformly for K in [K^0/2,2K^0], bounds ‖G_K-G‖ by (A/2)E^0.
The inverse Φ and smooth ΔH give

    |ΔH(Φ(w))-H_0|<=C_1 A E^0.

Choose (B>4C_1A/H_0+1), enlarging it if needed to absorb the bound for
ζ. For all sufficiently large m the K interval in C_m lies in
[K^0/2,2K^0] and its w ball lies in the inverse chart. The continuous
map from C_m to itself is

    w_new=w-G_K(Φ(w)),
    K_new=K^0-[K(ΔH(Φ(w))-H_0)-ζ_K(Φ(w))]/H_0.

Indeed the first component has norm at most (A/2)E^0. The second
differs from K^0 by at most

    [2K^0 C_1 A E^0+C/K]/H_0 < B log(2+K^0).

Brouwer's theorem supplies a joint fixed point (w_m,K_m). Its first
equation gives G_(K_m)(Φ(w_m))=0. Its second gives

    K_mΔH(Φ(w_m))-ζ_(K_m)(Φ(w_m))=K^0H_0=πm.

Thus the two exact force components, the exact backscatter modulus,
and the exact backscatter phase all match for these same physical
parameters. The fixed point also gives (1), since K_m/K_m^0->1.
No differentiated source remainder, monotonicity of the actual phase,
or continuous selection of a three-component root has been assumed.

Apply
`fact_id f6548348a72fbee7`, whose exact identities are

    tr P_A(0,a)=-2k^2 a·M_A,
    chi(P_A(0,a))=-2ik(a·d)F_A(-d)/c_k,
    M_A=∫_(S^1)(d-θ)|F_A(θ)|^2 dθ,
    chi(B)=B_11-B_22+2iB_12.

They show that the two trace conditions and the complex backscatter
condition give (2). This uses all four real zero-row observables.
The fixed positive support gap and z_K->z_0 imply strict
nesting for all sufficiently large L. Both bodies have one connected
analytic boundary, and their complete exteriors are connected.

### F. The glancing positions, jets and actual complex current

Near the upper endpoint, put (u=\theta-\pi/2). The explicit formulas
give

    h=1+(89/24)u^4+O(u^6),
    p=(128/3)u^3+O(u^5),
    h'=O(u^3), p'=128u^2+O(u^4).

The lower expansions follow by π-periodicity. In laboratory support
coordinates (d\cdot X=-H C+H'Y). At the upper endpoint this is H',
and at the lower endpoint it is -H'. Equations (1) give (3).
The vertical coordinates at the endpoints are respectively ±H.
Consequently their separations are ε+O(E_K), proving (4).
At either endpoint ρ_+=1+ε and ρ_-=1. Smoothness and (1) give (5)
and the stated finite-jet convergence.

For completeness, use only the p=0 leading term of (11) and absorb its
p=1 term into an O(κ^(-1)) remainder. If ω is a small rotation, the
functions

    btilde_j(ω,θ)=b_(00,j)(R_(-ω)d,X_j(θ+ω)),
    Z_j(ω,θ)=Z_j(R_(-ω)d,X_j(θ+ω))

are smooth. The use of Z_j on the left is a pulled-back notation for
the source function on the right. At the fixed laboratory endpoints,

    Z_j(ω,θ_±)=0 for every small ω.

Bounded mixed derivatives imply

    |Z_j(ω,θ)-Z_j(0,θ)| <= C|ω||θ-θ_±|,
    |btilde_j(ω,θ)-btilde_j(0,θ)| <= C|ω|.             (20)

For θ=θ_±+uK^(-1/3), |u|<=U, the arguments of Ψ stay in a
fixed compact real interval. Formula (20), s_K=1+O(E_K), and (11) give

    |K^(1/3)[V_(actual pulled back)-V_(reference at K)]|
       <= C_U(E_K+K^(-2/3)).                               (21)

For the inner body the actual frequency is K; for the outer body it is
s_KK. The factor (s_KK)^(-1/3) is included in (21).

Let Δx_j(θ)=d·[Y_j(θ)-X_j(θ)].
At either endpoint Δx_j=O(E_K^2) by (3). The first derivative on a
fixed neighborhood is O(E_K), because all supports have that C^2
distance. Therefore

    K|Δx_j(θ_±+uK^(-1/3))|
       <= C_U(K E_K^2+K^(2/3)E_K).                         (22)

Use the exact scale/rotation source formula in Section E,
(21), (22), and (|e^{it}-1|\le|t|). The reference envelope on the
glancing chart is O(K^(-1/3)), by (11). This proves (6) for the actual
complex currents, in the original coefficient-one phase and without
division by a possibly vanishing current.

### G. Both real phases on the glancing scale

Write

    b_(j,±)=b_(00,j)(d,X_j(θ_±)),
    z_(j,±)=d/dθ [Z_j(d,X_j(θ))] at θ=θ_±,
    A_(j,±)(u)=b_(j,±)Ψ(z_(j,±)u).

The coefficient z_(j,±) is nonzero. Differentiate
(a_0b_{00}Z=2i d\cdot n) from the illuminated side at glancing.
The right derivative is ±2i. Thus b_(j,±) is nonzero as well.

In the u variable, the demodulated actual amplitude

    A_K(u)=K^(1/3)V_(actual pulled back)(θ_±+uK^(-1/3))

converges on the support of χ to A_(j,±)(u). It and its first u
derivative are uniformly bounded. This follows directly from (11),
(14), the smooth coefficients, and s_K->1,φ_K,ψ_K->0; no derivative
of the unknown roots is taken. Taylor expansion of the geometry gives

    K^(1/3)[Y_j(θ_±+uK^(-1/3))-Y_j(θ_±)]
       -> r_j t(θ_±)u,
    ρ_(K,j)(θ_±+uK^(-1/3)) -> r_j.                 (23)

These convergences and their needed first u derivatives are uniform.

For a complex number w, the real matrix made from (Re w,Im w) has
trace |w|^2 and chi=w^2. After changing variables in (7), its trace
therefore tends to

    m_(j,±)(t_0,a)=r_j ∫_ℝ χ(u)
        exp(2t_0 r_j[a·t(θ_±)]u)|A_(j,±)(u)|^2 du.   (24)

For chi there is the additional phase

    exp(2iK d·Y_j(θ_±+uK^(-1/3))).

Its phase derivative is

    2K^(2/3) ρ_(K,j)(θ) [d·t(θ)]
      =2K^(2/3) ρ_(K,j)(θ)sin(θ),

whose modulus is at least cK^(2/3) on the fixed u support for large K.
Its second u derivative is O(K^(1/3)). The other factors have uniformly
bounded C^1 norms for (0\le t_0\le T, |a|=1). One integration by
parts, with the compact support of χ, bounds chi by O(K^(-2/3)).
Thus γ_(j,±)=m_(j,±)/2 is the limit in (8).

The entire Ψ is not identically zero because its positive-end leading
coefficient a_0 is nonzero. Since b and z are nonzero, A_(j,±) cannot
vanish on an interval. A nonnegative smooth nonzero χ is positive on
some interval, so the integral (24) is strictly positive. The exponential
weight is uniformly bounded above and below on the fixed support for
the compact (t_0,a) parameter set. It follows that m has a positive
minimum. The eigenvalues are exactly (tr G ± |chi G|)/2. This proves
the uniform smallest-eigenvalue lower bound in (8), completing the proof.

## intuition
The fourth control is the common physical size, so one joint Brouwer map can match the full complex backscatter and both real force components without translating either wall. The integrated Airy error is O(log K/K); the resulting rotations and scale preserve glancing locations strongly enough that the actual complex currents remain stable and their rapidly oscillating local real-phase Gram becomes scalar.

exec
/bin/bash -lc 'cat ../fact_graph/facts/0cd40f0fda527b7d.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 0cd40f0fda527b7d
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual unit-plane normal-current source convention, fixed-body Airy expansion with incidence explicitly parameterized, smooth coefficients and simple glancing zeros, and direction-uniform fixed finite-order remainder. The adopted proof weakens its normalized exponent to the published rate. No arbitrary shape-family theorem is used.", "grounding": "Native search_arxiv_theorems returned unrelated statements. Exact institutional preprint pp.3-5 read; no arXiv identifier fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); source representation (2.6)-(2.9)", "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Published positive-curvature and actual-current definitions, finite algebraic Airy remainder with normalized exponent -1-min(2P/3,Q), and its planar global extension. Displays suppress incidence; direction-explicit provenance is ER06. No interior nonresonance condition is imposed on the physical problem.", "grounding": "Published primary pp.277-282 read. Publisher version metadata checked. Same source lineage as ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; physical setup (2.5)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Normalized actual Dirichlet current, fixed physical tangency charts, Fock-function derivative asymptotics including exponential negative-side decay, and low-order global algebraic remainder/leading GO coefficient matching. The actual shadow exponential theorem 6.5 and Remark6.6 are not used. No normalized remote-source theorem or lower bound is imported.", "grounding": "Exact published §2 and §5 through the full Corollary5.3 proof read. Native theorem query did not locate the exact older source; primary publisher version checked.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "theorem_id": "Theorem 5.1, Remark 5.2, Corollary 5.3 and its proof, (5.3)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: Definitions, Power Series, and Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Outgoing H_0^(1) large-complex-argument asymptotics in the first quadrant with differentiated expansions, and the local analytic-plus-logarithmic kernel decomposition from the convergent J_0 and Y_0 series.", "grounding": "Exact NIST primary formula pages read. This is a special-function reference rather than an arXiv theorem.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21", "theorem_id": "10.2.2, 10.8.2, 10.17.2, 10.17.5, 10.17.11", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.2", "https://dlmf.nist.gov/10.8", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Let J be a positive integer and let B_1,...,B_J be nonempty bounded strictly
convex open subsets of R^2 whose complete boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix real constants
0<s_0<=s_1<infinity and Z_0>=0. Let calC consist of the bodies
B=s R B_j+v, where 1<=j<=J, s_0<=s<=s_1, R belongs to SO(2), and |v|<=Z_0.
For B in calC, K>0 and alpha in S^1, let
u_(B,K,alpha)(x)=exp(iK alpha.x)+s_(B,K,alpha)(x) be the actual total
sound-soft field: (Delta+K^2)u=0 in R^2\closure(B), its trace on the
complete boundary is zero, and s satisfies the outgoing two-dimensional
Sommerfeld radiation condition. Let nu_B point from B into its exterior and set

    w_(B,K,alpha)=K^(-1) partial_(nu_B) u_(B,K,alpha),
    I_(B,alpha)={x in boundary(B):alpha.nu_B(x)<=0},
    ell_(B,alpha)(x)=dist_(boundary(B))(x,I_(B,alpha)).

Here dist_(boundary(B)) is intrinsic arclength distance on the complete closed
curve, so ell is zero in illumination and in shadow is the distance to the
nearer of its two tangencies. There are constants gamma,C,K_0>0, depending
only on the finite reference list, s_0,s_1,Z_0, such that uniformly in B and alpha,

    integral_boundary(B) exp(2gamma K^(1/3)ell_(B,alpha)(x))
                          |w_(B,K,alpha)(x)|^2 ds(x)
        <= C K^(7/3),  K>=K_0.                                  (S)

The current in (S) is the complete actual current, including both directions
of propagation on shadow. No lower bound or asymptotic formula is asserted
by (S).

For the signed-pressure consequence, fix k>0 and d in S^1, and let e be the
counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32),
and a prime denotes differentiation in theta. Let B_+,B_- be the bounded
open interiors of these support curves; these are analytic strictly convex
bodies with positive curvature. Set r_+=1+epsilon, r_-=1 and
H_0=161epsilon/60. The notation B_+,B_- in this part specifies two bodies;
the finite-list estimate (S) applies to their compact similarities.

Choose once any exact-balanced sequence supplied by fact_id 459d8bd60c5aab79
for these fixed data. Explicitly, for every sufficiently large integer m,
write K=K_m>0, L=K/k, E_K=log(2+K)/K; the sequence has real parameters
s_K>0, phi_K, psi_K and a fixed constant C_*>0 with

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K,
    D_L=L R_(psi_K) B_-,
    Omega_L=L s_K R_(phi_K) B_+,
    closure(D_L) contained in Omega_L,

where R_omega is counterclockwise spatial rotation through omega.
For A=D_L or Omega_L let U_A(x)=exp(ik d.x)+s_A(x) be its independently
solved total field, with (Delta+k^2)U_A=0 in the complete exterior,
zero trace on the complete boundary and outgoing s_A. Every incident
coefficient is exactly one. Let nu_A be the material-to-fluid unit normal
and put

    q_A=partial_(nu_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    P_A(tau,a)=integral_boundary(A)
                    exp(2tau a.x)(a.nu_A) Q_A Q_A^T ds,

for tau>=0 and a in S^1, where ds is positive arclength. This same sequence
has the exact identities P_(Omega_L)(0,a)=P_(D_L)(0,a) for every a.
Its selection is independent of all weight and cone parameters below.

For every fixed finite Z>=0 there exist constants t_*>0, S_*>=2Z+1 and
K_*>0, depending on the fixed data and Z but independent of m, sigma and z,
such that for every member of the sequence with K>=K_*, every
S_*<=sigma<=t_*K^(1/3) and every real z with |z|<=Z, setting

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4,

one has

    P_(Omega_L)(sigma/L,a_(sigma,z))
       -P_(D_L)(sigma/L,a_(sigma,z))
        >=c_epsilon k^2 L sigma^(-4) I_2.                         (T)

Here I_2 is the real two by two identity and matrix inequalities mean
inequalities of real quadratic forms. The positive t_* is fixed before K
tends to infinity. This is the complete signed pressure of the actual
unit-plane currents on the same selected sequence. It asserts neither a
sign for every fixed positive sigma/K^(1/3) nor a sign in all directions,
and it does not assert equality of the full far fields.

## proof
## 1. Exact normal-coordinate energy estimate in two dimensions

Work first on one reference boundary parametrized by positive arclength
s modulo its length. Choose its tangent orientation so that the outward
normal satisfies nu'=kappa T, where T=X', kappa(s)>0. Then
X(s)+r nu(s) has metric dr^2+(1+kappa(s)r)^2 ds^2.
All constants below can be uniform over the indicated compact
similarities: kappa has a positive lower bound, and every fixed finite
geometric derivative and the boundary length have uniform bounds.

Put omega=exp(i*pi/3), fix a small b>0, and consider the cylinder
C_b=(R/length Z) x (0,b). Its normal coordinate is r=omega t. Write

    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1)partial_t(A partial_t)
        -A^(-1)partial_s(A^(-1)partial_s)-K^2.             (1)

This is the exact pullback of -Delta-K^2 to the complex-normal contour.
Require Dirichlet data at t=0,b and periodicity in s. Norms in this
section use the real measure ds dt. For u smooth with these boundary
conditions, integration by parts gives the EXACT identity

    B_K(u,u):=integral A(P_Ku) conjugate(u)
      =integral[omega^(-2)A |u_t|^2
                +A^(-1)|u_s|^2-K^2 A|u|^2].             (2)

No kappa' term is lost: both differential terms in (1) are in the
divergence form needed for (2). Taking the imaginary part yields

    -Im B_K(u,u)=(sqrt(3)/2) integral[
        (1+kappa t)|u_t|^2
        +(kappa t/|A|^2)|u_s|^2
        +K^2 kappa t |u|^2].                            (3)

In particular, EVERY term on the right is nonnegative. The positive
K^2 kappa t term is essential; this is an identity for the full
Helmholtz operator with the complex density A, not just its principal
normal part.

Here is an elementary Airy-scale inequality sufficient for our purpose.
If v(0)=0, a>0, and a^(-1/3)<b, split its L2 norm at h=a^(-1/3).
The fundamental theorem of calculus and Cauchy-Schwarz give

    integral_0^h |v|^2 <=(h^2/2) integral_0^h |v'|^2,
    integral_h^b |v|^2 <=h^(-1) integral_h^b t|v|^2.

Consequently

    integral_0^b (|v'|^2+a t|v|^2)
        >=a^(2/3) integral_0^b |v|^2.                   (4)

Use a=K^2 kappa_min in (4), integrate over s, and apply (3). Since A
and its inverse are uniformly bounded, Cauchy-Schwarz in (2) gives

    ||u||_2<=C K^(-4/3)||P_Ku||_2,
    ||u_t||_2<=C K^(-2/3)||P_Ku||_2.                    (5)

Also Re(A^(-1))=(1+kappa t/2)/|A|^2 is bounded below by a positive
constant, while Re(omega^(-2)A)=(-1+kappa t)/2. Taking real parts of
(2), moving the other two terms to the right, and using (5) gives

    ||u_s||_2<=C K^(-1/3)||P_Ku||_2.                    (6)

The Dirichlet inverse exists, not only the a priori estimate. For
completeness, set eta=c K^(-2/3) with c>0 sufficiently small. The real
part of (i+eta)B_K is the positive form (3) plus eta Re B_K. The only
negative terms of the latter are bounded by

    C eta ||u_t||_2^2+C eta K^2||u||_2^2.

Absorb the first into (3), and the second into (3)-(4) by choosing c
small. The remaining tangential term is at least c'eta||u_s||_2^2.
Thus this rotated form is coercive on the periodic H1 space with zero
traces at t=0,b. The variational Dirichlet solution exists uniquely.
For clarity, Lax--Milgram is applied to the sesquilinear form
(i+eta)B_K(u,v), with right-hand side (i+eta) integral A f conjugate(v).
The coercivity constant may depend on K; it is positive for each fixed K.
This constructs the weak solution and rules out a surjectivity gap.

The differential operator A(P_K+K^2) is in divergence form with
coefficients omega^(-2)A and A^(-1). Multiplication by exp(i*pi/3)
makes both coefficients have real part bounded below by a fixed
positive constant, for small fixed b. The coefficients and their
needed derivatives are bounded independently of K. Tangential
difference quotients in the periodic coordinate, with boundary
Dirichlet data at each cylinder end, control the tangential and
mixed second derivatives; the equation then controls u_tt because
omega^(-2)A is bounded away from zero. Lower-order terms are absorbed
with the interpolation bound for the H1 norm. This gives the
Dirichlet estimate, with constants independent of K after moving
K^2u to the right,

    ||u||_(H2)<=C(||P_Ku||_2+(1+K^2)||u||_2).

This argument applies in periodic charts and at each flat cylinder end;
the same estimates follow by a partition in s. With (5), it proves

    ||P_K^(-1)f||_(H2)<=C K^(2/3)||f||_2.               (7)

These estimates use no field asymptotics, no incidence, and no curvature
analyticity. The strict positive curvature in (3)-(4) is indispensable.

## 2. An exponential tangential weight with a uniform inverse

The boundary distance ell to illumination is nonnegative, periodic and
1-Lipschitz. Smooth it by a fixed nonnegative periodic mollifier at
scale N^(-1), where N=K^(1/3), and call the result ell_N. Then

    |ell_N-ell|<=C/N, |ell_N'|<=1, |ell_N''|<=C N.         (8)

Put Phi=gamma N ell_N. The exact conjugation formula is

    exp(Phi)P_K exp(-Phi)=P_K+B_Phi,
    B_Phi=2 A^(-2)Phi' partial_s
        +A^(-1)partial_s(A^(-1)Phi')-A^(-2)(Phi')^2.     (9)

By (5)-(6),(8),

    ||B_Phi P_K^(-1)||_(L2->L2)
       <=C gamma+C(gamma+gamma^2)K^(-2/3).               (10)

Choose ONCE 0<gamma<=1 sufficiently small, and then K_0 large, so
that the right side is at most 1/2. A Neumann inverse gives

    (P_K+B_Phi)^(-1)
       =P_K^(-1)(I+B_Phi P_K^(-1))^(-1).                (11)

In particular, for P_Ku=f with zero traces at both cylinder ends,

    ||exp(Phi)u||_(H2)<=C K^(2/3)||exp(Phi)f||_2.        (12)

The H2 bound here follows directly from (7),(11); it does not assume
second derivatives of ell_N are uniformly bounded independent of K.
Their explicit O(N) size has already been included in (10).

The weight covers the full boundary and both glancing points. No
one-way propagation selection has occurred. The small gamma obtained
from (10) is a proved positive exponential-decay threshold, not the
optimal first creeping-wave attenuation constant.

## 3. Place the ACTUAL unit-plane solution on this cylinder

Let u=p+s_ext, p(x)=exp(iK alpha.x), be the actual total field. Set
q=partial_nu u and w=q/K. By fact_id 51d952a7eaff5c6e,

    ||q||_(L2(boundary B))<=C K.                         (13)

The actual outgoing Green representation, with
G_K(x,y)=(i/4)H_0^(1)(K|x-y|), is

    s_ext(x)=-integral_boundary(B) G_K(x,y)q(y) ds_y.    (14)

For complex x=X(s)+omega t nu(s), t>0, use the square root with positive
imaginary part in (14). This defines the continuation s_c. To check the
branch, write v=X(s)-y. The supporting-plane property gives v.nu>=0,
and

    Im[(v+omega t nu).(v+omega t nu)]
       =sqrt(3)(t v.nu+t^2/2)>0.                        (15)

Thus the radicand has no zero on the contour. On every fixed closed
normal interval 0<b_0<=t<=b, its square root has an imaginary part
bounded below by a positive constant, uniformly in s,y and the allowed
similarities. The large-argument Hankel formula in this closed sector is
H_0^(1)(z)=(2/(pi z))^(1/2)exp(i(z-pi/4))(1+O(|z|^(-1))),
uniformly on closed subsectors of -pi<arg z<2pi as |z| tends to infinity.
Its derivative expansion has the same exponential and polynomial
order. These are NIST DLMF (10.17.5), (10.17.2), Section 10.17(ii);
here arg z lies in (0,pi/2) and |z| is bounded below by cK.
These formulas therefore give, for each fixed finite
derivative order a,

    sup_(b_0<=t<=b)|partial_(s,t)^a s_c|
        <=C_a K^(M_a)exp(-cK).                          (16)

Only the L2 bound (13) is used in this estimate. This is where outgoing
normalization and the COMPLETE actual source enter the construction.

The continuation satisfies P_K s_c=0: differentiate the holomorphic
kernel for t>0, and use the normal-coordinate metric to pull back its
Helmholtz equation. We justify both its exterior traces and the domain
membership needed below. Everything in this paragraph is qualitative
at a fixed K; no frequency-uniform derivative bound for q is used.
The physical solution on a smooth boundary with smooth incident data
has q smooth, by local boundary elliptic regularity.

Use arclength y=X(s+v) in a small chart. Write
D(s,v,r)=(X(s)+r nu(s)-X(s+v)).(X(s)+r nu(s)-X(s+v)).
At r=omega t its leading part is v^2+omega^2 t^2, and

    |v^2+omega^2 t^2|^2=v^4-v^2t^2+t^4
        >=(v^2+t^2)^2/4.

Taylor expansion gives D=v^2+r^2+O(|v|^3+|r|v^2);
the same lower separation holds after reducing this fixed chart.
There is also an explicit factorization that controls derivatives.
Analytic arclength coordinates exist for an analytic regular curve.
Set X_+(s)=X_1(s)+iX_2(s), X_-(s)=X_1(s)-iX_2(s)
and define nu_+,nu_- in the same way, extending these real-analytic
functions holomorphically locally. Each derivative X_+' and X_-'
is nonzero near the real chart. The analytic inverse function theorem
therefore gives two roots in v,

    v_+(s,r)= i r+O(r^2), v_-(s,r)=-i r+O(r^2),

after labelling them according to the tangent orientation, and

    D(s,v,r)=(v-v_+(s,r))(v-v_-(s,r)) c(s,v,r),

where c is analytic and nonzero near (v,r)=(0,0).
For r=omega t, the two roots approach the real v axis from opposite
half-planes and non-tangentially: their imaginary parts are
+/- t/2+O(t^2). The same half-plane labels hold for positive real r.
For each fixed K the local Hankel kernel has the form
a_K(D) log D+b_K(D), with a_K,b_K analytic at D=0 and
a_K(0)=-1/(4pi). This follows from the convergent J_0,Y_0 series
(DLMF10.2.2 and10.8.2). Factor log D into the two logarithms
log(v-v_+) and log(v-v_-) and the smooth log c, with branches
continued from real exterior r>0.

For completeness, these logarithmic integrals against smooth
compactly supported v amplitudes have smooth one-sided parameter
limits. After one differentiation their only singular pieces are
Cauchy integrals integral f(v)/(v-z) dv, with z=v_+ or v_-.
Higher z derivatives are moved to f by integration by parts in v.
To bound a Cauchy integral and take its limit, put x=Re z,
subtract f(x) times a cutoff equal to one near x, and use
|f(v)-f(x)|<=C|v-x|. The subtracted numerator gives an integrable
quotient and a limit; the constant-cutoff integral has the explicit
logarithmic endpoint limit in each half-plane. Apply the same
argument to the derivatives of f. The two boundary values are
therefore smooth, depend only on the half-plane of approach, and
are the real-exterior values. Amplitudes depending smoothly on s,r
are handled by the product rule. This argument applies to derivatives
through order two (indeed to every fixed order). The remainder of
the layer, away from v=0, is smooth by direct differentiation.
Consequently s_c belongs to H2 on the closed finite cylinder for
each fixed K and has exactly the physical exterior trace and
r-derivative. The flat singular normal kernel r/(v^2+r^2) has
integral pi for Re r>0; it gives the same jump as on real r>0.
The change r=omega t multiplies the normal derivative by omega.
Since the physical Dirichlet trace of p+s_ext is zero, we obtain

    (p_c+s_c)|_(t=0)=0,
    partial_t(p_c+s_c)|_(t=0)=omega q,                  (17)

where p_c=exp(iK alpha.(X+omega t nu)). In particular,

    |p_c|=exp[-(sqrt(3)/2)K t(alpha.nu)].                (18)

No remote source is introduced and no plane-wave limit is taken.

Choose smooth normal cutoffs zeta and eta_1 equal to one near t=0 and
zero near t=b, with their derivatives supported a fixed positive
distance from both ends. Let eta_0(t)=eta_base(Kt), where eta_base is
one near zero and zero for its argument>=2. Choose a smooth chi_N(s)
which is zero on illumination and on shadow ell<=1/N, one on shadow
ell>=2/N, and satisfies |chi_N^(a)|<=C_a N^a for a<=2.
It is smooth because its transition lies only in the two monotone
tangency charts; it is constant near the midpoint cusp of ell.

Set

    eta(s,t)=(1-chi_N(s))eta_0(t)+chi_N(s)eta_1(t),
    U_c=zeta(t)s_c+eta(s,t)p_c.                          (19)

For each fixed K this construction gives U_c in H2 with zero
Dirichlet traces at both ends. Its derivative at zero is omega q.
All normal cutoffs equal one in a neighborhood of zero, so their
normal derivatives vanish there; the two coefficients of p_c sum
to one there. Its exact equation is

    P_K U_c=f_K=[P_K,zeta]s_c+[P_K,eta]p_c.              (20)

The full commutator for any scalar cutoff beta is

    [P_K,beta]v =
      -omega^(-2)[2 beta_t v_t+(beta_tt+A^(-1)A_t beta_t)v]
      -2 A^(-2) beta_s v_s
      -A^(-1)partial_s(A^(-1)beta_s)v.

There is no mixed s,t second derivative in P_K. For beta=eta,
eta_s=chi_N'(eta_1-eta_0) and
eta_ss=chi_N''(eta_1-eta_0); the normal derivatives of eta are
(1-chi_N) times those of eta_0 plus chi_N times those of eta_1.
Thus the following four classes exhaust the exact residual,
including all coefficient derivatives and cutoff products.

* The first term has weighted L2 norm smaller than every inverse power
  of K by (16), since sup Phi=O(N).
* The eta_0 normal-cutoff terms have t-support O(1/K). Wherever
  1-chi_N is nonzero, ell<=2/N or the point is illuminated. The
  exponential weight is bounded there by (8). Formula (18) is bounded
  for t<=2/K, and derivatives of p_c of order a cost at most C_a K^a.
  The resulting L2 bound is C K^2 K^(-1/2)=C K^(3/2).
* Terms with s-derivatives of chi_N have ell in [1/N,2/N], where the
  weight is bounded and alpha.nu>=0, so |p_c|<=1. Their pointwise
  bound is C(NK+N^2), and their s-support has length O(1/N).
  Their L2 norm is at most C K^(7/6).
* Normal derivatives of eta_1 are supported at fixed positive t and
  in shadow. Uniform convexity gives alpha.nu>=c ell throughout
  shadow: in normal angle this is sin v>=2min(v,pi-v)/pi, and
  arclength and angle are uniformly comparable. Thus (18), even after
  multiplication by exp(Phi), is at most
  C exp[-(cK-gamma N)ell]. Since chi_N is supported at ell>=1/N,
  these terms are exponentially small in K^(2/3), times a polynomial.

These four bounds prove

    ||exp(Phi)f_K||_2<=C K^(3/2).                        (21)

Equations (12),(17),(19),(21) and the H2 normal-trace estimate give

    ||exp(Phi)q||_(L2(boundary B))
        <=C ||exp(Phi)U_c||_(H2)
        <=C K^(13/6).

Divide by K and use (8) to replace ell_N by ell. This proves (S).
The proof uses only the original coefficient-one wave, the actual
source (14), and exact PDE correction. All constants above are uniform
in alpha: tangency cutoffs use the normal angle, the reference
contours form a finite fixed list, and the compact similarities have uniform metric
and derivative bounds. There is no hidden source-location constant.

## 4. Actual Airy input, with its precise use

The high-frequency input is used with the following exact source
conventions and scopes. ER06 is Fatih Ecevit--Fernando Reitich,
Analysis of Multiple Scattering Iterations for High-frequency Scattering
Problems I: The Two-dimensional Case, MPI-MiS Preprint137/2006,
Theorem2.1, (2.12)-(2.13). It explicitly keeps incidence alpha.
ER09 is the published article with the same authors/title, Numerische
Mathematik114 (2009),271-354, DOI10.1007/s00211-009-0249-z,
Theorem2.1, Corollary2.1 and Remark2.1. Its displayed theorem suppresses
alpha, and its printed remainder exponent differs from the preprint.
We keep that distinction. Both concern the actual total-field normal
current on a fixed positive-curvature convex obstacle, not an
arbitrarily chosen density. ER09(2.5) defines that current with the
material-to-fluid normal and (2.6) explains how to avoid any reliance
on invertibility of the uncombined boundary integral equation at
interior resonances. Only fixed-body incidence and frequency vary here.

In the normalization

    q_B(K,alpha,x)=K exp(iK alpha.x)V_B(K,alpha,x),

their expansion near both tangencies has the form

    V_B=sum_(p=0)^P sum_(q=0)^Q
          K^(-1/3-2p/3-q)b_pq(alpha,x)Psi^(p)(N Z(alpha,x))
          +R_PQ.                                       (22)

For every prescribed M>0, finite P,Q can be chosen with
|R_PQ|<=C_M K^(-M), uniformly on fixed tangency charts and the fixed
incidence set. The coefficients and Z are smooth there, Z has simple
zeros, and Z is positive in illumination and negative in shadow.
The global absolute envelope needed below follows from the global
extension of this expansion. The source is the actual total-field
normal derivative for the unit plane wave, not a freely chosen density.
More explicitly, ER06 gives the normalized exponent
-1-min(2P/3,Q+1/3)+|a|/3 for partial_x^a R_PQ.
ER09 Theorem2.1 gives the weaker normalized exponent
-1-min(2P/3,Q)+|a|/3 (and the additional -2n/3 for n frequency
derivatives). Use this weaker exponent here. For any prescribed M,
choose fixed P,Q with 1+min(2P/3,Q)>=M. The direction parameter and
constants are supplied by ER06's explicit parameterized formulation;
we only weaken its error to the published rate. No estimate of the
growth of constants in P,Q is used. Only a=0 is needed for the
logarithmic matching. Smooth incidence-dependent coefficients, simple
zeros and the stated direction-uniform remainder yield uniform
constants on the compact incidence set.

The accompanying Fock function bounds used here are stated and explained
in Victor Dominguez--Ivan G. Graham--Valery P. Smyshlyaev,
A hybrid numerical-asymptotic boundary integral method for high-frequency
acoustic scattering, Numerische Mathematik106 (2007),471-510,
DOI10.1007/s00211-007-0071-4 (DGS07), Section5, Theorem5.1,
Remark 5.2, Corollary 5.3 and its proof, especially (5.3)-(5.15):

    Psi(u)=a_0 u+O(u^(-2)) as u->+infinity, a_0 nonzero,
    Psi^(p)(u)=O_p((1+|u|)^(2p)exp(-b|u|)) as u->-infinity,
    a_0 b_00 Z=2i alpha.nu on illumination.             (23)

Here b>0 can be chosen independent of any FIXED finite list of p,
by decreasing the first-root exponent in DGS (5.5). Formula (5.5)
retains the highly oscillatory cubic phase; only its modulus is used
on shadow in this proof. Its sign convention has alpha_1 equal to
exp(-2pi i/3) times the rightmost negative Ai zero, giving positive
Im alpha_1 and therefore decay for negative u.

For the low-order estimate, DGS07 Corollary5.3 and its proof give
the global normalized remainder exponent
-min{2(P+1)/3,Q+1}, with a further +n/3 for n boundary derivatives.
Choose P=1,Q=0: the remainder is O(K^(-1)).
The p=1 term is K^(-1)b_10 Psi', also O(K^(-1)).
On illumination, the p=0 term differs from a_0 b_00 Z by
O(N^(-1)(1+N ell_g)^(-2)); this follows from the positive-side
expansion in (23), smoothness on a bounded argument interval, and
the simple zeros of Z. The identity a_0 b_00 Z=2i alpha.nu is
DGS07(5.15)'s leading coefficient identity, obtained by matching its
illuminated expansion (5.13). Consequently, with
V_0=2i min(alpha.nu,0),

    |V_B-V_0|<=C[K^(-1)
           +N^(-1)(1+N ell_g)^(-2)],                    (24)

where ell_g is distance to the nearer tangency on either side.
We use (24) in illumination, not as a weighted shadow estimate.

The exact transformation under similarities is

    q_(LsRB)(LsRx)/k
       =exp(i sK (R^(-1)d).x)V_B(sK,R^(-1)d,x).          (25)

Thus only frequency and incidence on the same two reference bodies
vary. The asymptotic constants required in (22)-(24) have precisely
the explicit incidence scope in ER; no variable-shape asymptotic
theorem or DGS Remark 6.6 interpretation is used.

## 5. Quantitative logarithmic matching in the full-current norm

Apply (S) directly to the rescaled actual bodies
Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
Y_+(theta)=s_KR_(phi_K)X_+(theta+phi_K), at frequency K and incidence d.
Write w_j(theta)=q_(A_j)(LY_j(theta))/k. Define ell on each shadow
as its arclength distance to the nearer tangency. In what follows it
is this RESCALED arclength, not physical arclength.

For a suitable lambda>0, uniformly on the fixed shadow tangency
charts, (22)-(23) imply that any one sufficiently high finite
truncation A_(K,M) in (22) satisfies

    |A_(K,M)(x)|<=C_M N^(-1)exp(-lambda N ell(x)),
    |V_K(x)-A_(K,M)(x)|<=C_M K^(-M).                    (26)

The harmless finite polynomial powers in (23) have been absorbed by
decreasing lambda. The finite list of coefficients is bounded. We
choose lambda once from the simple zeros of Z and the positive Fock
decay rate, then use finite truncations; no uniformity in truncation
order is asserted.

Fix

    0<T<=min(1,gamma/4,lambda/4).

Choose fixed D>0 and M>0 so that

    2(gamma-T)D>=8, M>TD+3, and set ell_0=D log K/N.     (27)

For large K this lies inside the fixed tangency charts. On shadow
define the explicitly truncated current

    w_app=exp(iK d.Y) A_(K,M) for ell<=ell_0,
    w_app=0 for ell>ell_0.                              (28)

No PDE boundary condition is asserted for this approximation; its
purpose is a weighted current comparison. The current w itself
remains the complete actual current everywhere.

The geometry supplied by fact_id 459d8bd60c5aab79 gives
max_glancing |d.Y|=O(E_K^2). On shadow, |d.Y-d.Y_glancing|<=ell
along the nearer path. For sigma<=TN and a=a_(sigma,z), |z|<=Z,
the transverse part of sigma a.Y is bounded by C_Z, the difference
between the d coefficient and one contributes at most C_Z/sigma,
and sigma E_K^2=o(1). Thus

    exp(2sigma a.Y)<=C_Z exp(2sigma ell).                (29)

Using (S) and (27), the actual complete tail satisfies

    integral_(shadow,ell>ell_0) exp(2sigma a.Y)|w|^2 ds
       <=C_Z K^(7/3-2(gamma-T)D)
       <=C_Z K^(-17/3).                                (30)

On ell<=ell_0, (26),(29) bound the squared remainder integral by
C_Z K^(-2M+2TD). Since |a.nu|<=1, (27)-(30) give the promised
explicit weighted error

    integral_shadow exp(2sigma a.Y)|a.nu|
                    |w-w_app|^2 ds <=C_Z K^(-5),        (31)

uniformly for 2Z+1<=sigma<=TN, |z|<=Z. This is an actual full-current squared-error estimate. It is
not itself a linear pressure error of order K^(-5). For the positive
measure dmu=exp(2sigma a.Y)|a.nu|ds and r=w-w_app,
Cauchy--Schwarz gives, for either square encoding,

    integral ||w|^2-|w_app|^2| dmu,
    integral |w^2-w_app^2| dmu
       <= ||r||_(L2(dmu)) [2||w_app||_(L2(dmu))+||r||_(L2(dmu))].

Below we use an even simpler absolute bound on the complete shadow
current, which retains these factors and does not require linear
transfer of the K^(-5) exponent.

Moreover |a.nu|<=C_Z(ell+sigma^(-1)) near either tangency. Equations
(26),(29) and T<=lambda/4 therefore give

    integral_shadow exp(2sigma a.Y)|a.nu| |w|^2 ds
        <=C_Z[N^(-4)+N^(-3)/sigma]+C_Z K^(-5).           (32)

Indeed the two integrals of ell exp(-cNell) and exp(-cNell)/sigma
are O(N^(-2)) and O((N sigma)^(-1)), respectively, before the
N^(-2) current factor. The residual is controlled using
|w|^2<=2|w_app|^2+2|w-w_app|^2.

For the real rank-one matrix Q(w)Q(w)^T, trace is |w|^2 and
chi:=M_11-M_22+2iM_12 is w^2. Absolute values of BOTH are bounded by
|w|^2. Thus (30)-(32) bound the signed shadow contributions without
discarding their signs or any phase. Two-path competition elsewhere
on shadow is included in w in (30). We do not conclude that its chi
averages to zero; we prove its complete weighted contribution is small
in this restricted range. This distinction is necessary because the
two-path product in chi can be nonoscillatory.

## 6. Illuminated pressure error, with both encodings retained

Set Pi_j=P_(A_j)/(k^2L), with tau=sigma/L. On each rescaled wall
write w=exp(iK d.Y)V and V_0=2i min(d.nu,0). In either illuminated
endpoint chart use v>=0 for inward angular distance from tangency.
The accepted geometry, positive curvature, and bounded transverse
weight give

    exp(2sigma a.Y)<=C_Z exp(-c sigma v),
    |a.nu|<=C_Z(v+sigma^(-1)), |V_0|<=C v.               (33)

The compact illuminated remainder is exponentially suppressed in sigma.
Arclength and angular distance are uniformly comparable. By (24),

    ||V|^2-|V_0|^2|, |V^2-V_0^2|
      <=C[vK^(-1)+vN^(-1)(1+Nv)^(-2)
             +K^(-2)+N^(-2)(1+Nv)^(-4)].                (34)

Multiplication by (33) and integration give, for 1<=sigma<=N,

    E_ill<=C_Z[K^(-1)sigma^(-1)log(2+N/sigma)
                         +N^(-4)+K^(-2)sigma^(-2)].     (35)

For clarity, the potentially largest term comes from

    N^(-1)integral_0^infinity
       exp(-c sigma v)(v+sigma^(-1))v(1+Nv)^(-2)dv.

Putting u=Nv, its v^2 piece is O((K sigma)^(-1)); its
v/sigma piece is O(log(2+N/sigma)/(K sigma)), by splitting u at
1 and N/sigma. The square term has integrable u(1+u)^(-4) and
(1+u)^(-4), yielding O(N^(-4)+(K sigma)^(-1)). The remaining
constant cross term and square term are O(K^(-1)sigma^(-3)) and
O(K^(-2)sigma^(-2)); these are covered by (35).

Define the geometric illuminated scalar

    J_j=integral_(-pi/2)^(pi/2)
       exp(2sigma a.Y_j)(a.n)cos(theta)^2 rho_(K,j)dtheta.

Combining (32),(35), with t=sigma/N, controls both the actual
trace error relative to 4J_j and the actual chi error relative to
the geometrical complex-square integral:

    sigma^4 E_source
       <=C_Z[t^3 log(2+1/t)+t^4]+o_K(1).                (36)

The o_K(1) is uniform for S<=sigma<=TN and any fixed S>=2Z+1.
The shadow term sigma^3/K=t^3 is absorbed by the logarithm in (36).
The K^(-5) term in (32) and K^(-2)sigma^2 in (35) tend uniformly
to zero after the stated scaling. No differentiation of an actual
remainder was needed.

## 7. Complete signed geometric margin and the remaining chi

The following signed endpoint calculation is proved here. No W10 result is a predecessor.
The accepted glancing jets imply, at theta_top=pi/2 and theta_bottom=-pi/2,

    d.Y_j(theta_top/bottom)=O(E_K^2),
    e.Y_j(theta_top)=r_j+O(E_K),
    e.Y_j(theta_bottom)=-r_j+O(E_K),
    rho_(K,j)(theta_top/bottom)=r_j+O(E_K),              (37)

with uniform finite derivative bounds. For sigma<=TN,
sigma E_K^2=o(1). At the top set theta=pi/2-u/sigma. Then

    sigma d.Y=-r_j u+o(1), e.Y=r_j+o(1),
    sigma(a.n)=z-u+o(1), sigma^2 cos(theta)^2=u^2+o(1),
    rho_(K,j)=r_j+o(1).

The upper contribution to sigma^4 J_j tends to

    exp(2r_j z)[z/(4r_j^2)-3/(8r_j^3)].

At the lower endpoint z is replaced by -z. Thus define

    F_r(z)=z sinh(2rz)/(2r^2)-3 cosh(2rz)/(4r^3).         (38)

Here is also a two-parameter bound for the endpoint limit.
Let v be inward angle and v=u/sigma. Taylor's theorem with the
uniform geometric jets in (37) gives, for 0<=u<=v_0 sigma,

    sigma d.Y = -r_j u
      +O(sigma E_K^2+E_K u+u^2/sigma),
    e.Y = +/- r_j+O(E_K+u/sigma),
    sigma(a.n)=+/- z-u+O_Z(u^2/sigma+u/sigma^2),
    sigma^2 cos(theta)^2=u^2+O(u^4/sigma^2),
    rho_(K,j)=r_j+O(E_K+u/sigma).

The constants depend only on the fixed chart and Z.
The coefficient sqrt(1-z^2/sigma^2) of d differs from one by
O_Z(sigma^(-2)). Use the negative linear bound (33) for both
interpolated endpoint exponents, reducing v_0 if necessary.
Integration against (1+u)^m exp(-cu), plus the exponentially small
complement of the fixed endpoint charts, bounds the geometric error
by C_Z[sigma^(-1)+E_K+sigma E_K^2]
+C_Z sigma^4 exp(-c sigma). Since sigma<=TN,
E_K+sigma E_K^2 tends to zero uniformly. Thus a decreasing bound
omega_Z(S) tending to zero can be chosen so that

    sup_(S<=sigma<=TN,|z|<=Z)|sigma^4 J_j-F_(r_j)(z)|
         <=omega_Z(S)+o_K(1).                           (39)

The leading chi integral is

    -4 integral_illumination exp(2sigma a.Y)(a.n)
            cos(theta)^2 rho_(K,j) exp(2iK d.Y)dtheta.   (40)

After the same endpoint substitution, its scaled amplitude and its
u derivative have integrable bounds C_Z(1+u)^m exp(-cu). The phase
derivative has modulus at least cK/sigma in fixed endpoint charts,
because d.Y'=rho sin(theta); its second u derivative is O(K/sigma^2).
Integration by parts with a fixed angular cutoff bounds the scaled
endpoint integrals by C_Z sigma/K. The u=0 boundary term vanishes
because cos(theta)^2 does, and the other cutoff boundary term vanishes.
The middle illuminated arc has the absolute exponentially small bound.
Therefore the scaled (40) is at most omega_Z(S)+o_K(1) in (39)'s range.
This averaging is applied ONLY to the explicit illuminated GO current.

For a real symmetric 2 by 2 matrix, its eigenvalues are
(trace +/- |chi|)/2. Equations (36),(39),(40) consequently give

    ||sigma^4 Pi_j-2F_(r_j)(z)I_2||
      <=C_Z[t^3 log(2+1/t)+t^4]+omega_Z(S)+o_K(1).       (41)

This is a quantitative comparison, not a claim that the exact Airy
limit equals the GO limit at fixed positive t.

Differentiate (38), put w=rz, and use |sinh(2w)|<=cosh(2w):

    partial_r F_r(z)
      =r^(-4)[(9/4+w^2)cosh(2w)-(5/2)w sinh(2w)]
      >=r^(-4)cosh(2w)[w^2-(5/2)|w|+9/4]
      >=(11/16)r^(-4).

The last quadratic has minimum 11/16. Hence, for every real z,

    F_(1+epsilon)(z)-F_1(z)>=c_epsilon.                 (42)

## 8. Fixed positive t interval, quantitative overlap, and scope

Fix the constants gamma,lambda,T,D,M above and the resulting C_Z in
(41). The function

    b(t)=t^3 log(2+1/t)+t^4

is increasing for t>0 and tends to zero as t decreases to zero.
Choose a FIXED t_* with

    0<t_*<=T, 2C_Z b(t_*)<=c_epsilon/3.                 (43)

Choose S_*>=2Z+1 so that 2omega_Z(S_*)<=c_epsilon/3,
then K_* so the sum of the two uniform o_K(1) errors is at most
c_epsilon/3. Subtract (41) for the two walls and apply (42).
The limiting signed margin is at least 2c_epsilon I_2, and the
combined error is at most c_epsilon. This proves (T).

This includes a genuine nonzero fixed interval of Airy-scale parameters:
for every fixed 0<t<=t_*, sigma=tK^(1/3) eventually satisfies the
theorem. The threshold in (43) may be small and depends on Z and the
geometric gap. It is not a claimed optimal action threshold.

For every fixed 0<eta<1/3, the earlier power-loss upper endpoint obeys

    K^(1/3-eta)<=t_*K^(1/3) whenever K>=t_*^(-1/eta).

Thus the new band contains the old S<=sigma<=K^(1/3-eta) range after
the explicit threshold above and an increase of the fixed lower cutoff.
Their overlap is nonempty once K^(1/3-eta) exceeds that lower cutoff.
This is one and the same exact-balanced sequence; no roots, shapes or
physical k,d have been reselected as a function of eta or t.

The first remaining forward-cone range is t>t_*: even below T, (41)
need not keep an error smaller than the outer-minus-inner margin.
A signed Fock-profile comparison or a sharper actual argument is then
needed. Above the proved decay thresholds a remote shadow action can
compete with glancing, and both creeping paths and the nonoscillatory
cross term in chi must be retained. This proof makes no sign claim
there. The accepted all-direction tail from 51d952a7eaff5c6e still
begins at sigma>=A K, and general directions outside the stated forward
cone remain outside (T). Neither S_W nor the original single-wave
uniqueness problem is settled.

## intuition
An exact two-dimensional complex-normal collar estimate is attached to the complete actual outgoing source and a cut-off copy of the same coefficient-one plane wave. It gives a polynomial-loss exponential current norm at glancing. Fixed-order Airy matching on a logarithmic strip and the actual weighted tail control both signed pressure encodings, allowing the geometric two-endpoint margin to survive for one small fixed positive sigma/K^(1/3).

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/459d8bd60c5aab79.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 459d8bd60c5aab79
problem_id: sff2d-connected
author: max3
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06-ER09-direction-uniform-current", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "The direction-explicit actual-current expansion in preprint Theorem 2.1 (2.12), read with published Theorem 2.1, Corollary 2.1, Remark 2.1 and the actual-source/CFIE setup in (2.5)-(2.6). Used only on two fixed positive-curvature planar reference bodies, uniformly in incidence. Exact scale and rotation reduce all parameters to frequency and incidence. No changing-shape uniformity or exponential relative shadow bound is asserted. The complete imported statement and normal/incident/far-field conventions are given in Section B of the submitted proof. The adopted proof uses the weaker normalized published DGS07 rectangular remainder; it does not require the stronger exponent printed in ER06. The author's prior Matlas exact-statement grounding query returned unrelated results; no arXiv identifier was inferred. The exact saved primary preprint and published text were inspected in this adoption round.", "preprint": "MPI-MiS 137/2006", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "DGS07-Airy-current-global-extension", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Section 5 pp.493-499, Theorem 5.1, Remark 5.2, Corollary 5.3 and its full proof, especially the entire Airy transition function (5.3), differentiable asymptotics (5.4)-(5.5), normalized rectangular remainder (5.7)-(5.8), derivative bounds (5.10)-(5.12), and illuminated coefficient/matching (5.13)-(5.15); Theorem 5.4 and its proof were read as a derivative cross-check. With p=1 retained and Q=0, the normalized remainder is O(K^-1), with m-th arclength derivative O(K^-1+m/3). This suffices for the absolute glancing envelope, integrated O(log K/K) force error, complex backscatter expansion and local two-phase Gram, all proved inside the submitted theorem. The coarser p=q=0 bound is not silently strengthened. No exponential shadow lower bound is imported.", "url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004"}]
---

## statement
Fix (k>0) and a unit vector (d\in\mathbb R^2), and let (e) be its
counterclockwise quarter-turn. For real θ put

    C=cos(θ), Y=sin(θ),
    n(θ)=-C d+Y e, t(θ)=Y d+C e,
    h(θ)=1+(89/24)C^4-(81/40)C^6,
    p(θ)=-(5/3)sin(2θ)+(28/15)sin(4θ)+(9/5)sin(6θ),
    ε=1/1000, H_+=1+εh, H_-=1+δp,
    X_j=H_j n+H_j' t, ρ_j=H_j+H_j'', j=+,-.

Choose any fixed (0<\delta<\min(1/192,3\epsilon/32)). The curves (X_j)
are analytic embedded Jordan curves of positive curvature. Denote their
bounded open interiors by (B_j); these are strictly convex bodies.

Set (H_0=H_+(0)-H_-(0)=161\epsilon/60>0). There are constants
(C_*>0) and an integer (m_0>=1) such that for every integer (m>=m_0)
there is a real (K_m>0). Write

    K_m^0=πm/H_0, L_m=K_m/k,

and, for this member of the family, suppress the index m and write

    K=K_m, L=L_m,

    E_K=log(2+K)/K.

There are real (s_K>0,\phi_K,\psi_K) such that, with (R_\omega)
the counterclockwise spatial rotation by ω,

    D_L=L R_(ψ_K) B_-,
    Ω_L=Ls_K R_(φ_K) B_+,
    |K_m-K_m^0| <= C_* log(2+K_m^0),
    |s_K-1|+|φ_K|+|ψ_K| <= C_* E_K.                         (1)

and (\overline{D_L}\subset\Omega_L). The constants and thresholds in
(1)--(5) depend only on the two fixed bodies and k, not on m or a
preassigned weight interval. For each body A occurring here, let
(U_A=e^{ikd\cdot x}+s_A) be its independently solved total field:
(\Delta+k^2)U_A=0 on (\mathbb R^2\setminus\overline A),
(U_A|_{\partial A}=0), and (s_A) satisfies the two-dimensional outgoing
Sommerfeld condition. Put

    q_A=∂_(ν_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    F_A(v)=lim_(r->infinity) sqrt(r) exp(-ikr) s_A(rv), v in S^1,
    P_A(τ,a)=∫_(∂A) exp(2τ a·x)(a·ν_A) Q_A Q_A^T ds.

Here ds is positive arclength, the normal points from A into its exterior,
and P_A is defined for (τ>=0) and (a\in\mathbb S^1). Then

    P_(Ω_L)(0,a)=P_(D_L)(0,a) for every unit a.             (2)

The family is selected at this unbounded sequence of physical sizes;
existence at every prescribed real L is not asserted. The physical
frequency remains the original k throughout. No continuity of the
chosen roots is asserted or needed.

Parametrize the rescaled actual walls in laboratory normal angle by

    Y_-(θ)=R_(ψ_K)X_-(θ+ψ_K),
    Y_+(θ)=s_K R_(φ_K)X_+(θ+φ_K),
    ρ_(K,-)(θ)=ρ_-(θ+ψ_K),
    ρ_(K,+)(θ)=s_Kρ_+(θ+φ_K).

The physical walls are (LY_j), and (Y_j'=\rho_{K,j}t). Let

    θ_+=π/2, θ_-=-π/2, r_+=1+ε, r_-=1,

where the subscript on θ denotes the upper/lower glancing point and the
subscript on r denotes the outer/inner body. For both glancing points,

    d·Y_+(θ_±)=O(E_K^3),
    d·Y_-(θ_±)=O(E_K^2),
    Y_j(θ_±)=X_j(θ_±)+O(E_K),
    ρ_(K,j)(θ_±)=r_j+O(E_K).                          (3)

More explicitly, the two vertical separations

    e·[Y_+(θ_+)-Y_-(θ_+)], e·[Y_-(θ_-)-Y_+(θ_-)]

are each

    ε+O(E_K) >= ε/2,                                    (4)

and the outer-minus-inner radius difference at either glancing point is

    ε+O(E_K) >= ε/2.                                    (5)

Every fixed finite jet of the rescaled support functions converges to
the corresponding reference jet at rate O(E_K). Thus the positions and
radii entering the glancing scaling are quantitatively controlled after
exact physical balancing.

There is also a statement for the **actual complex currents**, not only
the geometry. Define

    w_(K,+)(θ)=q_(Ω_L)(LY_+(θ))/k,
    w_(K,-)(θ)=q_(D_L)(LY_-(θ))/k,
    w_(K,j)^0(θ)=q_(LB_j)(LX_j(θ))/k.

For each fixed (U>0), there is a constant C_U and a threshold, also
allowed to depend on U, such that uniformly for (j=+,-), for either θ_±, and
for (|u|\le U), with θ=θ_±+uK^(-1/3),

    |K^(1/3)[w_(K,j)(θ)-w_(K,j)^0(θ)]|
      <= C_U [K^(2/3)E_K+K E_K^2+K^(-2/3)] = o(1).          (6)

The phases in (6) are the original coefficient-one physical phases;
no independent phase normalization of either field is made.

Finally fix a nonnegative, nonzero smooth compactly supported real
function χ on ℝ, and (T>0). For (0\le t_0\le T), put

    σ=t_0 K^(1/3), τ=σ/L.

At either glancing point of either actual body define the positive local
matrix

    G_(K,j,±)(t_0,a)
      = K/(k^2 L) ∫_ℝ χ(K^(1/3)(θ-θ_±))
          exp(2σ a·[Y_j(θ)-Y_j(θ_±)])
          Q_(A_j)(LY_j(θ)) Q_(A_j)(LY_j(θ))^T
          Lρ_(K,j)(θ) dθ,                            (7)

where (A_+=\Omega_L,A_-=D_L), and the integral is taken in the local
normal-angle chart containing the support of the cutoff. There is a
continuous positive function γ_(j,±):[0,T] x S^1 -> (0,infinity),
specified in the proof and allowed to depend on χ,
such that, uniformly for (0\le t_0\le T) and unit a,

    G_(K,j,±)(t_0,a) -> γ_(j,±)(t_0,a) I_2,
    λ_min(G_(K,j,±)(t_0,a)) >= c_(χ,T)>0              (8)

for all sufficiently large K=K_m. Here I_2 is the real 2 by 2 identity
matrix; convergence is in matrix operator norm. The threshold and
c_(χ,T)>0 may also depend on χ and T. This controls the smallest real-phase
eigenvalue on shrinking glancing arcs of the exactly balanced family.
The integrand in (7) does **not** contain the signed pressure factor
(a\cdot\nu). Consequently (8) is not a positivity theorem for the
complete pressure difference.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/0cd40f0fda527b7d.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 0cd40f0fda527b7d
problem_id: sff2d-connected
author: max2
predecessors: [459d8bd60c5aab79, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual unit-plane normal-current source convention, fixed-body Airy expansion with incidence explicitly parameterized, smooth coefficients and simple glancing zeros, and direction-uniform fixed finite-order remainder. The adopted proof weakens its normalized exponent to the published rate. No arbitrary shape-family theorem is used.", "grounding": "Native search_arxiv_theorems returned unrelated statements. Exact institutional preprint pp.3-5 read; no arXiv identifier fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); source representation (2.6)-(2.9)", "url": "https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Published positive-curvature and actual-current definitions, finite algebraic Airy remainder with normalized exponent -1-min(2P/3,Q), and its planar global extension. Displays suppress incidence; direction-explicit provenance is ER06. No interior nonresonance condition is imposed on the physical problem.", "grounding": "Published primary pp.277-282 read. Publisher version metadata checked. Same source lineage as ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; physical setup (2.5)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Normalized actual Dirichlet current, fixed physical tangency charts, Fock-function derivative asymptotics including exponential negative-side decay, and low-order global algebraic remainder/leading GO coefficient matching. The actual shadow exponential theorem 6.5 and Remark6.6 are not used. No normalized remote-source theorem or lower bound is imported.", "grounding": "Exact published §2 and §5 through the full Corollary5.3 proof read. Native theorem query did not locate the exact older source; primary publisher version checked.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "theorem_id": "Theorem 5.1, Remark 5.2, Corollary 5.3 and its proof, (5.3)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: Definitions, Power Series, and Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Outgoing H_0^(1) large-complex-argument asymptotics in the first quadrant with differentiated expansions, and the local analytic-plus-logarithmic kernel decomposition from the convergent J_0 and Y_0 series.", "grounding": "Exact NIST primary formula pages read. This is a special-function reference rather than an arXiv theorem.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21", "theorem_id": "10.2.2, 10.8.2, 10.17.2, 10.17.5, 10.17.11", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.2", "https://dlmf.nist.gov/10.8", "https://dlmf.nist.gov/10.17"]}]
---

## statement
Let J be a positive integer and let B_1,...,B_J be nonempty bounded strictly
convex open subsets of R^2 whose complete boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix real constants
0<s_0<=s_1<infinity and Z_0>=0. Let calC consist of the bodies
B=s R B_j+v, where 1<=j<=J, s_0<=s<=s_1, R belongs to SO(2), and |v|<=Z_0.
For B in calC, K>0 and alpha in S^1, let
u_(B,K,alpha)(x)=exp(iK alpha.x)+s_(B,K,alpha)(x) be the actual total
sound-soft field: (Delta+K^2)u=0 in R^2\closure(B), its trace on the
complete boundary is zero, and s satisfies the outgoing two-dimensional
Sommerfeld radiation condition. Let nu_B point from B into its exterior and set

    w_(B,K,alpha)=K^(-1) partial_(nu_B) u_(B,K,alpha),
    I_(B,alpha)={x in boundary(B):alpha.nu_B(x)<=0},
    ell_(B,alpha)(x)=dist_(boundary(B))(x,I_(B,alpha)).

Here dist_(boundary(B)) is intrinsic arclength distance on the complete closed
curve, so ell is zero in illumination and in shadow is the distance to the
nearer of its two tangencies. There are constants gamma,C,K_0>0, depending
only on the finite reference list, s_0,s_1,Z_0, such that uniformly in B and alpha,

    integral_boundary(B) exp(2gamma K^(1/3)ell_(B,alpha)(x))
                          |w_(B,K,alpha)(x)|^2 ds(x)
        <= C K^(7/3),  K>=K_0.                                  (S)

The current in (S) is the complete actual current, including both directions
of propagation on shadow. No lower bound or asymptotic formula is asserted
by (S).

For the signed-pressure consequence, fix k>0 and d in S^1, and let e be the
counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000,
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32),
and a prime denotes differentiation in theta. Let B_+,B_- be the bounded
open interiors of these support curves; these are analytic strictly convex
bodies with positive curvature. Set r_+=1+epsilon, r_-=1 and
H_0=161epsilon/60. The notation B_+,B_- in this part specifies two bodies;
the finite-list estimate (S) applies to their compact similarities.

Choose once any exact-balanced sequence supplied by fact_id 459d8bd60c5aab79
for these fixed data. Explicitly, for every sufficiently large integer m,
write K=K_m>0, L=K/k, E_K=log(2+K)/K; the sequence has real parameters
s_K>0, phi_K, psi_K and a fixed constant C_*>0 with

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_K-1|+|phi_K|+|psi_K|<=C_*E_K,
    D_L=L R_(psi_K) B_-,
    Omega_L=L s_K R_(phi_K) B_+,
    closure(D_L) contained in Omega_L,

where R_omega is counterclockwise spatial rotation through omega.
For A=D_L or Omega_L let U_A(x)=exp(ik d.x)+s_A(x) be its independently
solved total field, with (Delta+k^2)U_A=0 in the complete exterior,
zero trace on the complete boundary and outgoing s_A. Every incident
coefficient is exactly one. Let nu_A be the material-to-fluid unit normal
and put

    q_A=partial_(nu_A)U_A, Q_A=(Re q_A,Im q_A)^T,
    P_A(tau,a)=integral_boundary(A)
                    exp(2tau a.x)(a.nu_A) Q_A Q_A^T ds,

for tau>=0 and a in S^1, where ds is positive arclength. This same sequence
has the exact identities P_(Omega_L)(0,a)=P_(D_L)(0,a) for every a.
Its selection is independent of all weight and cone parameters below.

For every fixed finite Z>=0 there exist constants t_*>0, S_*>=2Z+1 and
K_*>0, depending on the fixed data and Z but independent of m, sigma and z,
such that for every member of the sequence with K>=K_*, every
S_*<=sigma<=t_*K^(1/3) and every real z with |z|<=Z, setting

    a_(sigma,z)=sqrt(1-z^2/sigma^2)d+(z/sigma)e,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4,

one has

    P_(Omega_L)(sigma/L,a_(sigma,z))
       -P_(D_L)(sigma/L,a_(sigma,z))
        >=c_epsilon k^2 L sigma^(-4) I_2.                         (T)

Here I_2 is the real two by two identity and matrix inequalities mean
inequalities of real quadratic forms. The positive t_* is fixed before K
tends to infinity. This is the complete signed pressure of the actual
unit-plane currents on the same selected sequence. It asserts neither a
sign for every fixed positive sigma/K^(1/3) nor a sign in all directions,
and it does not assert equality of the full far fields.

## proof

exec
/bin/bash -lc "rg -n '"'^## |''^### |'"\\(27\\)|Parseval|Riccat|contour' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
7:external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of Multiple Scattering Iterations for High-frequency Scattering Problems. I: The Two-dimensional Case", "year": 2006, "cited_for": "Actual coefficient-one planar Dirichlet current, incidence-explicit fixed-order Airy expansion, smooth coefficients and coordinate with simple tangency zeros, and uniform remainder. Its normalized exponent -1-min(2P/3,Q+1/3) is explicitly distinguished from the published rate.", "grounding": "Exact primary pp.3-5 read. A precise search_arxiv_theorems query returned unrelated statements; no arXiv identifier is fabricated.", "paper_id": "MPI-MiS Preprint 137/2006", "theorem_id": "Theorem 2.1, (2.12)-(2.13); actual source (2.6)-(2.9)", "url": "https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: the two-dimensional case", "year": 2009, "doi": "10.1007/s00211-009-0249-z", "cited_for": "Actual normal-current boundary equation, outward normal and incident normalization, the published finite-order Airy remainder -1-min(2P/3,Q), and actual illuminated classical/shadow superalgebraic expansions. The direct equation is used as an identity satisfied by the actual current at all K; no invertibility at interior resonances is presumed.", "grounding": "Published primary pp.277-282 read; incidence-explicit provenance is ER06.", "paper_id": "DOI:10.1007/s00211-009-0249-z", "theorem_id": "Theorem 2.1, Corollary 2.1, Remark 2.1; (2.4)-(2.6)", "url": "https://link.springer.com/article/10.1007/s00211-009-0249-z"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "doi": "10.1007/s00211-007-0071-4", "cited_for": "Planar actual total-field current and outgoing Hankel equation; exact reciprocal-Airy contour; differentiable illuminated and first-pole Fock expansions; arbitrary fixed algebraic remainder; coefficient matching equations. The adopted proof identifies the previously unspecified curvature coordinate from its own actual double-layer principal calculation and the first Airy correction, not by assuming a formal parabolic model is the actual source.", "grounding": "Published pp.474-476 and full pp.493-498 read. The exact source was not returned by the native theorem query. No DGS Theorem6.5, finite-source limit or AppendixA.2 theorem is used.", "paper_id": "DOI:10.1007/s00211-007-0071-4", "primary_preprint_url": "https://api.newton.ac.uk/website/v0/events/preprints/NI07004", "theorem_id": "Section 2; Theorem 5.1, Remark 5.2, Corollary 5.3 and full matching proof (5.1)-(5.15)", "url": "https://link.springer.com/article/10.1007/s00211-007-0071-4"}, {"key": "DLMF9", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy Functions: differential equation, initial values, asymptotic expansions and zeros", "year": 2026, "cited_for": "Complex-sector Airy expansion with coefficient -5/48 in the z^(-3/2) convention, Airy ODE and initial values for the Wronskian, and all zeros of Ai being negative real. The saddle coefficient, contour shift, Parseval and covariance identities are derived in the proof.", "grounding": "Exact current NIST primary formulas and zero statement read. This special-function reference has no claimed arXiv theorem.", "paper_id": "DLMF Chapter 9, accessed 2026-10-21 UTC", "theorem_id": "9.2.1, 9.2.3-9.2.4; 9.7.1-9.7.2, 9.7.5 and complex-sector remainders; 9.9(i)", "url": "https://dlmf.nist.gov/9.7", "urls": ["https://dlmf.nist.gov/9.2", "https://dlmf.nist.gov/9.7", "https://dlmf.nist.gov/9.9"]}, {"key": "DLMF10", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel and Hankel Functions: derivatives and asymptotic expansions for large argument", "year": 2026, "cited_for": "Hankel derivative H_0'=-H_1 and outgoing large-argument symbol bounds in the actual planar double-layer calculation. The exact tangential Fourier multiplier is derived directly from the transformed outgoing fundamental-solution ODE.", "grounding": "Exact current NIST primary derivative and asymptotic formulas read.", "paper_id": "DLMF Chapter 10, accessed 2026-10-21 UTC", "theorem_id": "10.6.1-10.6.3; 10.17.5 and differentiated expansions", "url": "https://dlmf.nist.gov/10.17", "urls": ["https://dlmf.nist.gov/10.6", "https://dlmf.nist.gov/10.17"]}]
10:## statement
74:For the contour c choose any fixed theta_c in (0,pi/6), travel from infinity
77:distribution as its real-line boundary value. This is the DGS07(5.3) contour.
213:## proof
214:## 2. Actual source input and identification of its Airy coefficient
223:### 2.1. Exact published source input and its normalization
266:  removed in(5.1). It specifies exactly the contour and Psi in the
282:### 2.2. The next illuminated coefficient from the ACTUAL planar equation
386:### 2.3. Exact Airy saddle constants and matching of the curvature scale
421:The saddle is localized on the outgoing contour with a smooth cutoff;
422:outside it the analytic phase is nonstationary. Repeated contour
425:a_0=4pi exp(-i pi/3) and a_F/a_0=i/4, with the contour orientation
462:### 2.4. Fixed logarithmic strips and the global algebraic bound
508:## 3. Both glancing points, trace, and the original complex square
558:## 4. Complete tails and the precise conditional transfer
635:## 5. A complete actual-current barrier at the first pole
705:## 6. Fourier norm and the Airy covariance identity
714:Contour deformation in DGS(5.3), followed by Fourier Parseval, gives
726:exponentially small in R^(3/2). This proves the contour equality as an
729:Parseval applies to these two L2 functions. All needed differentiated
739:    J'/J=2<b>, J''/J=4<|m|^2>, <a>=0.                    (27)
743:twice and use holomorphicity. The Riccati equation m'=x+ip-m^2 gives
753:Together with(27) this proves (logJ)''>=2p. It also proves J''>0.
778:## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof
847:## 8. The exact first formal action threshold of these reference bodies
923:## 9. Source scope and the sharp-action conditional consumer
965:## intuition

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The three cited facts match the sequence, current normalization, and tightness assumptions used here. The scaling and signed endpoint calculation in Section 2 also check out. I’m now checking the Airy remainder bounds and the finite certificate, which supplies the new moment estimates.
web search: 
web search: Nemes 1606.07961v2 Proposition B.1 B.4 Lambda p terminant csc cos sqrt 2 pi p ...
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
exec
/bin/bash -lc "rg -n '"'^## |''^### '"' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
10:## statement
213:## proof
214:## 2. Actual source input and identification of its Airy coefficient
223:### 2.1. Exact published source input and its normalization
282:### 2.2. The next illuminated coefficient from the ACTUAL planar equation
386:### 2.3. Exact Airy saddle constants and matching of the curvature scale
462:### 2.4. Fixed logarithmic strips and the global algebraic bound
508:## 3. Both glancing points, trace, and the original complex square
558:## 4. Complete tails and the precise conditional transfer
635:## 5. A complete actual-current barrier at the first pole
705:## 6. Fourier norm and the Airy covariance identity
778:## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof
847:## 8. The exact first formal action threshold of these reference bodies
923:## 9. Source scope and the sharp-action conditional consumer
965:## intuition

web search: 
web search: 
exec
/bin/bash -lc "sed -n '705,778p' ../fact_graph/facts/4a6b18fc73ef4082.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
## 6. Fourier norm and the Airy covariance identity

Since all zeros of A are alpha_n=a_n exp(i pi/3), the horizontal line
Im zeta=p meets none for 0<p<beta. On this line A(zeta)^(-1) is
square integrable. At the negative end its modulus is a polynomial times
exp(-p sqrt(|x|)); at the positive end it decreases like
exp(-2x^(3/2)/3). These follow from the outgoing Airy asymptotics and
hold with derivatives on compact p subintervals.

Contour deformation in DGS(5.3), followed by Fourier Parseval, gives

    exp(-pu) exp(iu^3/3)Psi(u)
       =integral_R exp(-ixu)/A(x+ip) dx,
    J(p)=(2pi/|a_0|^2) integral_R |A(x+ip)|^(-2)dx.

Since |a_0|=4pi this is(5). The cubic has modulus one on the real
u-axis. For an explicit endpoint check, on the negative vertical connector
zeta=-R+is, 0<=s<=p, the reciprocal Airy modulus is at most
C R^(1/4)exp(-s sqrt(R)+O(R^(-1/2))). For each fixed real u the
additional Fourier factor is exp(su), so integration over this connector
is O_u(R^(-1/4)), which tends to zero. The positive connector is
exponentially small in R^(3/2). This proves the contour equality as an
outgoing improper/distributional integral. On the shifted line 1/A is
in L2, while exp(-pu)Psi(u) is in L2 by(11) and 0<p<beta; Fourier
Parseval applies to these two L2 functions. All needed differentiated
integrals are dominated on compact p subintervals by the same endpoint
decay times fixed polynomials.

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

The derivative identity(7) follows by writing
H_r=(4/b_r)[cosh(2w)J'(p)+(2w/p)sinh(2w)J(p)] and using
r partial_r b_r=b_r/3, r partial_r p=2p/3, r partial_r w=w.
The coefficients of J'',J',J are respectively
2p^2, (10w tanh(2w)-1)p, and 12w^2 after the common positive
factor in(7) is extracted.

Two sufficient sign criteria follow without numerics:
if -12<=q<=0 then C(p,w)>0 for every w; and if q>=1/2 the same holds.
For the first, use w tanh(2w)<=|w| and q<0, complete the square in |w|,
and obtain C/J>=2s-q-25q^2/12>=4p^3-q-q^2/12>0.
At q=0, C/J=2s+12w^2>0 since J''>0.
For the second use C/J>=2s-q>=2q^2-q, with strictness from(28).
If q>=0 and p>(1/32)^(1/3), (28) also gives
C/J>=2q^2-q+4p^3>=-1/8+4p^3>0.
These criteria do not establish that the remaining parameter regions
are empty for the actual Airy norm. That is an exact remaining sign gap.

## 7. Small-t connection, first-pole asymptotics, and limits of the sign proof

web search: site:dlmf.nist.gov/9.2 "9.2.3" "9.2.4" Airy Gamma ...
web search: 'Proposition B.1.'
codex
The cited Nemes theorem and DLMF formulas support the stated remainder bounds, including the branches and sector endpoints. The moment bounds lead to the claimed scalar inequality, and the radius integration gives the stated pressure margin. I’m finishing the certificate’s coverage and error-budget checks.
web search: 
web search: https://dlmf.nist.gov/9.7
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: "A hybrid numerical-asymptotic" "5.3" Airy contour
web search: 
web search: '(5.3)'
codex
The cell ranges cover the stated rectangle and integration intervals. The displayed block bounds and tail budgets give the bounds used for \(J(1/2)\) and \(J'(1/2)\). The final physical conclusion also preserves the required fixed finite \(Z\) and the condition (T) on larger intervals. I’m writing the report now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..28e5d93ff26daa6c513174dff8051f2b95be4305
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification. The statements of facts 459d8bd60c5aab79, 0cd40f0fda527b7d and 4a6b18fc73ef4082 supply exactly the selected sequence, complete-current estimate and conditional signed-matrix limit used here; no inherited unproven narrowing was found. Section 2 correctly preserves both signed tangencies, the original complex phase and the normalization k^2 L. The remainder estimate matches [Nemes, arXiv:1606.07961v2, Theorem 1.5 and Propositions B.1, B.3, B.4](https://arxiv.org/pdf/1606.07961v2), with valid orders, branches and sector endpoints. The Airy identities and specialized bounds agree with [DLMF 9.2](https://dlmf.nist.gov/9.2), [DLMF 9.6](https://dlmf.nist.gov/9.6) and [DLMF 9.7](https://dlmf.nist.gov/9.7). The contour normalization agrees with [DGS equation (5.3)](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The written rational certificate includes complete cell coverage, outward enclosures and analytic truncation budgets; its displayed block bounds imply (6.6), (6.7) and (6.17). The continuum estimates then establish q>-12 throughout 0<p<beta and q<0 for p<=1/2. Together with s>=q^2+2p^3, the two sign cases prove C(p,w)>=3p^3 J(p) for every real w. Radius integration gives the stated m_0, and uniform operator-norm convergence gives (7c) with the claimed factor epsilon m_0/2. The larger physical interval remains conditional on (T), and actual convergence fixes finite Z before K tends to infinity. No certificate code or mathematical computation tool was executed, and execution-status claims were not used as correctness premises.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..28e5d93ff26daa6c513174dff8051f2b95be4305
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification. The statements of facts 459d8bd60c5aab79, 0cd40f0fda527b7d and 4a6b18fc73ef4082 supply exactly the selected sequence, complete-current estimate and conditional signed-matrix limit used here; no inherited unproven narrowing was found. Section 2 correctly preserves both signed tangencies, the original complex phase and the normalization k^2 L. The remainder estimate matches [Nemes, arXiv:1606.07961v2, Theorem 1.5 and Propositions B.1, B.3, B.4](https://arxiv.org/pdf/1606.07961v2), with valid orders, branches and sector endpoints. The Airy identities and specialized bounds agree with [DLMF 9.2](https://dlmf.nist.gov/9.2), [DLMF 9.6](https://dlmf.nist.gov/9.6) and [DLMF 9.7](https://dlmf.nist.gov/9.7). The contour normalization agrees with [DGS equation (5.3)](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The written rational certificate includes complete cell coverage, outward enclosures and analytic truncation budgets; its displayed block bounds imply (6.6), (6.7) and (6.17). The continuum estimates then establish q>-12 throughout 0<p<beta and q<0 for p<=1/2. Together with s>=q^2+2p^3, the two sign cases prove C(p,w)>=3p^3 J(p) for every real w. Radius integration gives the stated m_0, and uniform operator-norm convergence gives (7c) with the claimed factor epsilon m_0/2. The larger physical interval remains conditional on (T), and actual convergence fixes finite Z before K tends to infinity. No certificate code or mathematical computation tool was executed, and execution-status claims were not used as correctness premises.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof passes sequential verification. The statements of facts 459d8bd60c5aab79, 0cd40f0fda527b7d and 4a6b18fc73ef4082 supply exactly the selected sequence, complete-current estimate and conditional signed-matrix limit used here; no inherited unproven narrowing was found. Section 2 correctly preserves both signed tangencies, the original complex phase and the normalization k^2 L. The remainder estimate matches [Nemes, arXiv:1606.07961v2, Theorem 1.5 and Propositions B.1, B.3, B.4](https://arxiv.org/pdf/1606.07961v2), with valid orders, branches and sector endpoints. The Airy identities and specialized bounds agree with [DLMF 9.2](https://dlmf.nist.gov/9.2), [DLMF 9.6](https://dlmf.nist.gov/9.6) and [DLMF 9.7](https://dlmf.nist.gov/9.7). The contour normalization agrees with [DGS equation (5.3)](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The written rational certificate includes complete cell coverage, outward enclosures and analytic truncation budgets; its displayed block bounds imply (6.6), (6.7) and (6.17). The continuum estimates then establish q>-12 throughout 0<p<beta and q<0 for p<=1/2. Together with s>=q^2+2p^3, the two sign cases prove C(p,w)>=3p^3 J(p) for every real w. Radius integration gives the stated m_0, and uniform operator-norm convergence gives (7c) with the claimed factor epsilon m_0/2. The larger physical interval remains conditional on (T), and actual convergence fixes finite Z before K tends to infinity. No certificate code or mathematical computation tool was executed, and execution-status claims were not used as correctness premises.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..28e5d93ff26daa6c513174dff8051f2b95be4305
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification. The statements of facts 459d8bd60c5aab79, 0cd40f0fda527b7d and 4a6b18fc73ef4082 supply exactly the selected sequence, complete-current estimate and conditional signed-matrix limit used here; no inherited unproven narrowing was found. Section 2 correctly preserves both signed tangencies, the original complex phase and the normalization k^2 L. The remainder estimate matches [Nemes, arXiv:1606.07961v2, Theorem 1.5 and Propositions B.1, B.3, B.4](https://arxiv.org/pdf/1606.07961v2), with valid orders, branches and sector endpoints. The Airy identities and specialized bounds agree with [DLMF 9.2](https://dlmf.nist.gov/9.2), [DLMF 9.6](https://dlmf.nist.gov/9.6) and [DLMF 9.7](https://dlmf.nist.gov/9.7). The contour normalization agrees with [DGS equation (5.3)](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The written rational certificate includes complete cell coverage, outward enclosures and analytic truncation budgets; its displayed block bounds imply (6.6), (6.7) and (6.17). The continuum estimates then establish q>-12 throughout 0<p<beta and q<0 for p<=1/2. Together with s>=q^2+2p^3, the two sign cases prove C(p,w)>=3p^3 J(p) for every real w. Radius integration gives the stated m_0, and uniform operator-norm convergence gives (7c) with the claimed factor epsilon m_0/2. The larger physical interval remains conditional on (T), and actual convergence fixes finite Z before K tends to infinity. No certificate code or mathematical computation tool was executed, and execution-status claims were not used as correctness premises.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof passes sequential verification. The statements of facts 459d8bd60c5aab79, 0cd40f0fda527b7d and 4a6b18fc73ef4082 supply exactly the selected sequence, complete-current estimate and conditional signed-matrix limit used here; no inherited unproven narrowing was found. Section 2 correctly preserves both signed tangencies, the original complex phase and the normalization k^2 L. The remainder estimate matches [Nemes, arXiv:1606.07961v2, Theorem 1.5 and Propositions B.1, B.3, B.4](https://arxiv.org/pdf/1606.07961v2), with valid orders, branches and sector endpoints. The Airy identities and specialized bounds agree with [DLMF 9.2](https://dlmf.nist.gov/9.2), [DLMF 9.6](https://dlmf.nist.gov/9.6) and [DLMF 9.7](https://dlmf.nist.gov/9.7). The contour normalization agrees with [DGS equation (5.3)](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The written rational certificate includes complete cell coverage, outward enclosures and analytic truncation budgets; its displayed block bounds imply (6.6), (6.7) and (6.17). The continuum estimates then establish q>-12 throughout 0<p<beta and q<0 for p<=1/2. Together with s>=q^2+2p^3, the two sign cases prove C(p,w)>=3p^3 J(p) for every real w. Radius integration gives the stated m_0, and uniform operator-norm convergence gives (7c) with the claimed factor epsilon m_0/2. The larger physical interval remains conditional on (T), and actual convergence fixes finite Z before K tends to infinity. No certificate code or mathematical computation tool was executed, and execution-status claims were not used as correctness premises.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..28e5d93ff26daa6c513174dff8051f2b95be4305
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T171029Z_6610b64379d0/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification. The statements of facts 459d8bd60c5aab79, 0cd40f0fda527b7d and 4a6b18fc73ef4082 supply exactly the selected sequence, complete-current estimate and conditional signed-matrix limit used here; no inherited unproven narrowing was found. Section 2 correctly preserves both signed tangencies, the original complex phase and the normalization k^2 L. The remainder estimate matches [Nemes, arXiv:1606.07961v2, Theorem 1.5 and Propositions B.1, B.3, B.4](https://arxiv.org/pdf/1606.07961v2), with valid orders, branches and sector endpoints. The Airy identities and specialized bounds agree with [DLMF 9.2](https://dlmf.nist.gov/9.2), [DLMF 9.6](https://dlmf.nist.gov/9.6) and [DLMF 9.7](https://dlmf.nist.gov/9.7). The contour normalization agrees with [DGS equation (5.3)](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The written rational certificate includes complete cell coverage, outward enclosures and analytic truncation budgets; its displayed block bounds imply (6.6), (6.7) and (6.17). The continuum estimates then establish q>-12 throughout 0<p<beta and q<0 for p<=1/2. Together with s>=q^2+2p^3, the two sign cases prove C(p,w)>=3p^3 J(p) for every real w. Radius integration gives the stated m_0, and uniform operator-norm convergence gives (7c) with the claimed factor epsilon m_0/2. The larger physical interval remains conditional on (T), and actual convergence fixes finite Z before K tends to infinity. No certificate code or mathematical computation tool was executed, and execution-status claims were not used as correctness premises.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
137,535
{
  "verification_report": {
    "summary": "The proof passes sequential verification. The statements of facts 459d8bd60c5aab79, 0cd40f0fda527b7d and 4a6b18fc73ef4082 supply exactly the selected sequence, complete-current estimate and conditional signed-matrix limit used here; no inherited unproven narrowing was found. Section 2 correctly preserves both signed tangencies, the original complex phase and the normalization k^2 L. The remainder estimate matches [Nemes, arXiv:1606.07961v2, Theorem 1.5 and Propositions B.1, B.3, B.4](https://arxiv.org/pdf/1606.07961v2), with valid orders, branches and sector endpoints. The Airy identities and specialized bounds agree with [DLMF 9.2](https://dlmf.nist.gov/9.2), [DLMF 9.6](https://dlmf.nist.gov/9.6) and [DLMF 9.7](https://dlmf.nist.gov/9.7). The contour normalization agrees with [DGS equation (5.3)](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The written rational certificate includes complete cell coverage, outward enclosures and analytic truncation budgets; its displayed block bounds imply (6.6), (6.7) and (6.17). The continuum estimates then establish q>-12 throughout 0<p<beta and q<0 for p<=1/2. Together with s>=q^2+2p^3, the two sign cases prove C(p,w)>=3p^3 J(p) for every real w. Radius integration gives the stated m_0, and uniform operator-norm convergence gives (7c) with the claimed factor epsilon m_0/2. The larger physical interval remains conditional on (T), and actual convergence fixes finite Z before K tends to infinity. No certificate code or mathematical computation tool was executed, and execution-status claims were not used as correctness premises.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
