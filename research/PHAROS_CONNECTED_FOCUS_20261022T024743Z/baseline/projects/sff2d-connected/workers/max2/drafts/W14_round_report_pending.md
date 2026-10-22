# max2 continuation report — native Airy sign gate in progress

This is a provisional local report. The final timestamped project report
will include the native verdict, complete accepted readback and explicit
RELEASE. The sole verification turn remains held.

## Work completed

The assigned complete frozen theorem GM a1bf3ea925f32434 has been independently
adopted and published before submission as GM 1e104d2af6f7d027. Its full
published evidence was read back and matched exactly. The adopted payload
was submitted once at 2026-10-21 17:10:26 UTC, with sole direct
predecessor 4a6b18fc73ef4082. The native call is in flight.

The proof retains C(p,w)>=3p^3J(p)>0 for all 0<p<beta and all real w,
the explicit all-real-z compact radius-difference margin, and the complete
actual signed-pressure consequence on the SAME459d sequence.

For fixed finite Z, on [t_0,T] where the exact accepted (T) holds,

    P_+(tN/L,a_(tN,z))-P_-(tN/L,a_(tN,z))
       >=(epsilon m_0/2) k^2 L N^(-4) I_2.

The unconditional physical range remains compact subsets of
(0,min(gamma,t_c(r_+))) from 0cd through 4a. No unverified source-action
premise is used. Larger compact subcritical intervals remain conditional
on (T). Original unit-plane coefficient, original phase, both signed
tangencies, full trace/chi and P=k^2L Pi are retained.

## Evidence and scope before the native result

Full independent audit appears below. The frozen author theorem hash is
cd96f20c3c5242682451f0a5bd53d8f77a2b61839ffdc1da1e4531ec9015cb82.
All finite interval definitions, 4096 closed rectangles, 1024 core cells,
2304 finite tail cells, eight modulus blocks, 26 integral blocks and
analytic infinite tails have been read and retained in the submitted proof.

Both existing scripts had already been replayed once by the original
author through DEFAULT pharos compute. Both exit statuses are 0 and both
JSONs match preserved originals. This round independently read the scripts,
written certificate, all output blocks, diffs and hash bindings, and ran
NO mathematical computation. It does not claim independent execution.

The native result is the sole correctness authority. The independent audit
found no decisive adoption gap; this does not prejudge the native verdict.

## Exact submitted statement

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



## Exact submitted proof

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


## Exact structured references

```json
[
  {
    "key": "Nemes17-explicit-Airy-remainders",
    "authors": [
      "Gergo Nemes"
    ],
    "title": "Error bounds for the large-argument asymptotic expansions of the Hankel and Bessel functions",
    "arxiv": "1606.07961v2",
    "year": 2017,
    "doi": "10.1007/s10440-017-0099-0",
    "url": "https://arxiv.org/abs/1606.07961v2",
    "paper_id": "arXiv:1606.07961v2",
    "theorem_id": "Theorem 1.5(1.26); Propositions B.1, B.3, B.4",
    "cited_for": "The complete specialized Airy and Ai-prime remainder bounds in Section 6.1: real orders 1/3 and 2/3, truncations n=1,2, Nemes (1.9), (1.14), Theorem 1.5(1.26), Propositions B.1/B.3/B.4. Complete definitions, sector and branch conditions and positive-tail continuation are stated and checked. Ai-prime uses K_(2/3), not the derivative theorem. The exact v2 theorem and relevant proofs were independently reread; arXiv version history checked. Earlier author Matlas retrieval of Theorem 1.8 is preserved; two current targeted Matlas searches did not retrieve Theorem 1.5, so the exact primary source was used.",
    "source_pdf": "literature/papers/1606.07961v2.pdf",
    "source_pdf_sha256": "a905ed2e7828d8d5be4005844705db93f3ed22d564ff5a64c8734f0762b5f8a2",
    "source_text": "literature/papers/1606.07961v2.txt",
    "source_text_sha256": "7144c2f1e66b6b6f0cf244899dd9fde46195f9e5c32e60e96fc8e1aa63aed082"
  },
  {
    "key": "DLMF9-standard-Airy-data",
    "authors": [
      "NIST Digital Library of Mathematical Functions"
    ],
    "title": "Chapter 9: Airy and Related Functions",
    "url": "https://dlmf.nist.gov/9",
    "paper_id": "DLMF Chapter 9",
    "theorem_id": "9.2.3--4; 9.6.2--3; 9.7.5--6; 9.7.17",
    "cited_for": "Standard Airy initial values Ai(0)=1/[3^(2/3)Gamma(2/3)], Ai'(0)=-1/[3^(1/3)Gamma(1/3)] and the exact Ai--K_(1/3), Ai-prime--K_(2/3) identities; current remainder-sector display corroborates the direct Nemes derivation. These exact identities are expanded in the proof. No numerical evaluation from DLMF is used.",
    "urls": [
      "https://dlmf.nist.gov/9.2#E3",
      "https://dlmf.nist.gov/9.2#E4",
      "https://dlmf.nist.gov/9.6#E2",
      "https://dlmf.nist.gov/9.6#E3",
      "https://dlmf.nist.gov/9.7#E17"
    ]
  }
]
```

## Complete independent audit and reading ledger

# W14 independent adoption and scope audit — max2

Status before submission: complete candidate, UNVERIFIED. This is an
independent mathematical reading and source/provenance check, not a
verifier verdict or an independent execution of the certificate.

## Assigned unit and accepted interface

Source: complete frozen GM a1bf3ea925f32434. Sole direct predecessor:
4a6b18fc73ef4082. Its ancestors 459d8bd60c5aab79 and
0cd40f0fda527b7d retain their exact sequence and weighted-source scopes.
No unverified source-action candidate is a premise.

The whole adopted theorem is C(p,w)>=3p^3J(p)>0 for all 0<p<beta
and real w, its explicit compact all-real-z radius margin m_0, and its
complete signed actual-pressure consumer on the SAME459d sequence.
It is not a standalone arithmetic certificate or a duplicated W12 profile.

The full authoritative 4a statement and relevant proof were read.
Part A supplies full trace/chi convergence equivalent to the exact (T).
Its unconditional range is only below min(gamma,t_c(r_+)).
Part C supplies the canonical J, Fourier norm, J''>0, logarithmic
curvature and radius derivative. Parts B and D are not strengthened.

Rescaling u(Y)=U(LY) gives K^(-1)partial_nu u=q/k, ds_x=L ds_Y
and P=k^2 L Pi. Coefficient-one incidence and original phases are retained.
The trace uses |w_j|^2 and chi uses w_j^2, including exp(2iK d.Y_j).
Their accepted limits reconstruct H_r I_2.

At the two tangencies the signed factors are u+z/t and u-z/t; the
transverse weights are exp(2rz) and exp(-2rz). With the accepted
A_r(u)=(-2i/b_r)F(-b_r u), substitution y=-b_r u gives the integrals
4J/b_r^3 and 2J'/b_r^4. Since b_r^3=r/2, the trace is exactly 2H_r.
No unsigned Gram or one-endpoint argument replaces the signed matrix.

The sequence is chosen before all weights, compact intervals, Z and
error thresholds. Actual convergence fixes each finite Z first. There
is no growing-Z, all-direction or complete-far-field-equality assertion.

## Exact external result and branches

The search-math-results procedure was used after memory recall. Two
fresh Matlas queries did not return the exact Theorem 1.5: the first
returned unrelated results, and the second included a related
1905.07204 Lemma 7.1. None is substituted for the required theorem.
The original metadata's earlier Matlas retrieval of Nemes Theorem 1.8
is retained. The actual real-order Theorem 1.5 and relevant proofs were
read directly in the existing exact Nemes v2 text.

The primary arXiv record confirms v2, 2 March 2017, as the latest
version: Acta Applicandae Mathematicae 150 (2017), 141--177,
DOI 10.1007/s10440-017-0099-0. Current NIST formulas confirm the
standard Airy initial values, Airy--K identities and remainder sectors.
The do-not-cite list excludes none of these sources.

The proof expands K_nu, its remainder and coefficients, Lambda_a and
the continued incomplete gamma. For n=1,2 and nu=1/3,2/3 the order
condition |nu|<n+1/2 holds. Ai' uses K_(2/3) itself, not the separate
K derivative theorem. Nemes's |arg zeta|<3pi/2 becomes |arg z|<pi.
B.1 supplies the negative-tail csc estimate. B.4 plus B.3 supplies the
positive-tail bound with continued argument pi+(3/2)atan(p/x).
No principal-argument reset is made. At |arg z|=2pi/3 the finite
bound comes from B.3/(6.3), not the singular csc expression.
These bounds also control the supremum over positive radial dilations.

## Complete certificate: independent static checks

Both preserved scripts and the whole written certificate were read.
The interval primitives use exact rational inputs, integer endpoints
on D=10^180, outward products and reciprocals, integer square roots,
and complex rectangles. Reciprocal intervals containing zero are rejected.
No floating-point Airy/gamma or sampled minimum is used.

Gamma constants come from the exact integrated order-400 Taylor sum,
its signed next remainder, and explicit gamma tails. Machin's formula
and the reduced exponential Taylor series have exact error budgets.
The Airy ODE recurrence supplies the degree-119 polynomial; two
geometric tail bounds pay separately for value and derivative.

All 4096 CLOSED rectangles cover [-4,4]+i[0,1/2]. Their half diagonals
fit inside rho=1/32, and all disks lie in |z|<5. The twice-integrated
ODE bounds hold on each complete disk. All eight printed lower bounds
exceed 1/8. The second endpoint of strip_A_lower is not a true maximum.

The core uses all 1024 cells of width 1/128; the value and derivative
remainders are 5rho^2 M/2 and 5rho M with rho=1/256.
The finite negative tail uses all 2304 y cells on [2,20]. For x=-y^2,
the rotation gives A'/A=-i sqrt(s-ip)T/S; the two y integrands are
2yD_0 and 4y Im(m)D_0. Both the rotation and Jacobian are correct.

The analytic exterior pieces begin exactly at x=4 and y=20.
Negative-tail integration of 2y^2e^(-y), 8y^3e^(-y) yields
884e^(-20), 74608e^(-20); positive-tail integration yields
(2/3)e^(-8), 24e^(-8). Positive Taylor sums prove their rational bounds.
Thus the total omitted J interval is [0,101/100000] and the total
J' error interval is [-11/1000,11/1000].

All 26 finite block rows and their finite definitions remain in the
adopted proof. Their sums yield
221/100<J(1/2)<113/50 and -1233/100<J'(1/2)<-1191/100.
Hence J'(1/2)<0 and J'(1/2)+6J(1/2)>93/100.
The manuscript table sums are slightly wider than the raw JSON totals;
the distinction is retained and both support the coarse inequalities.

## Continuum and compact margin

For the WHOLE interval 0<p<=1/2 the negative-tail estimates are uniform.
Their elementary envelopes, the core rectangle bound and positive tail
give 1/(8p^3)<J(p)<4/p^3. Only the elementary upper envelope is extended
to y=0, not an Airy asymptotic formula.

For L=log J, accepted curvature gives
q=pL'(p)>=2[L(p)-L(p/2)]>-16log2>-12.
Accepted J''>0 and J'(1/2)<0 give q<0 for every 0<p<=1/2.
For p>=1/2, L'(1/2)>-6 gives
q>p(p^2-25/4)>=-125/(12sqrt(3))>-12.
The alternating Airy series gives beta>1/2 without a numerical zero.

With s=p^2J''/J>=q^2+2p^3, if q<0 square completion in |w| gives
C/J>=4p^3-q-q^2/12>=4p^3. If q>=0, the WHOLE small-p negativity
paragraph forces p>1/2. The w term is nonnegative and square completion
in q gives C/J>=4p^3-1/8>=3p^3. This covers all real w, q=0 and p=1/2.

The straight-radius Airy ODE bound is
|A|+|A'|<exp(|z|+|z|^2/2), since the initial norm is less than one.
On -1<=x<=1, p<=p_hi it gives
J(p)>=exp(-2B-B^2)/(4pi). Substitution in the accepted radius derivative
gives exactly m_0; cosh(2rz)>=1 makes it uniform for every real z.
Integration over r gives (7b). For the physical radii, each actual
matrix error is chosen <=epsilon m_0/4 under (T), leaving
epsilon m_0/2 after subtraction. No root or sequence is reselected.

## Frozen source and author execution

The complete GM statement/proof occur exactly in the frozen audit input.
Its independently checked SHA256 is
cd96f20c3c5242682451f0a5bd53d8f77a2b61839ffdc1da1e4531ec9015cb82.
The frozen reference metadata equals the GM metadata.

The complete current static audit (360 lines), author consolidation report
(247 lines), replay readback (126 lines), preserved main script (235 lines),
executed audit (53 lines), wrapper outputs, exit statuses, pre/post hashes,
byte comparison and both specified diffs were read.
The source audit's historical scalar scope is preserved.
The Section 6 diff contains only the advertised accepted-input references,
Nemes order hypotheses and corrected small-p citation.
The audit-script diff changes exactly its manuscript input path.

Both exit files contain 0. Full stdout contains every modulus and integral
block. Original and replay JSON hashes coincide. Independent hash checks:
- Main script: 3ad2675c4877ed333643c9ca47ac9c13143b6cd2bcfb3d3fa9a552c74200de83.
- Executed audit: 1b66c12b30eb1591fadd6a9819bf73a955641a69fd06c504d5dfbfa554be625f.
- Main stdout: 6e92553e32de1c3220ace4dcb83c85177e683738edc2e153dd786ab5d1d4af3f.
- Both main JSONs: d770bf8729eca485173db0f4c56ed0782664ab1c8dffe610b28a7f683e5c4df8.
- Both audit JSONs and audit stdout: dad0c536aff23afcfcbf0642270370cffa147c4c252b0dc0810f796c8f8cdd32.
- Nemes PDF: a905ed2e7828d8d5be4005844705db93f3ed22d564ff5a64c8734f0762b5f8a2.
- Nemes text: 7144c2f1e66b6b6f0cf244899dd9fde46195f9e5c32e60e96fc8e1aa63aed082.

This round performed NO mathematical computation. The prior replay remains
original-author execution evidence. Independent static reading and hashes
do not themselves confer native mathematical acceptance.

## Adopted changes

The theorem and every certificate value, cell, tail, sign estimate,
explicit margin, physical sequence and conditional interval are unchanged.
The adopted statement makes fixed finite Z explicit in the (T) quantifier.
The proof expands source definitions and sector endpoints, clarifies the
two Airy alternating-series components, and gives already-used standard
Airy identities explicit DLMF metadata. The administrative author
no-submission-this-round paragraphs are replaced with accurate provenance.
There is one substantive Nemes estimate plus a supplemental standard-data
DLMF entry, and only 4a as a native direct predecessor.

## Reading ledger and decision

Actually read in this round:
- TASK twice; full PROBLEM and current GUIDANCE; own notes/events.
- Targeted GM recall, including verification/dead ends; full GM a1bf3e.
- Complete authoritative 4a statement; full proof fetched, relevant
  normalization, signed endpoints, tightness and scalar parts reread
  (Sections 2.3--4 and 6). Its physical theorem was not re-proved.
- Whole frozen mathematical body, exact string binding to the frozen
  input and its status preface; full references.
- All audit/replay/report/scripts/stdout/exit/hash/diff materials above.
- Nemes existing text (1.9), (1.14), (1.26), its relevant proof,
  basic terminant definitions and B.1/B.3/B.4 with their relevant proofs.
- Current primary arXiv version history and DLMF 9.2.3--4,
  9.6.2--3, 9.7 expansions/remainder sectors.
- Full adopted-versus-frozen statement and proof diff.

Worth continuing: YES, for the single assigned complete theorem and
necessary same-candidate repairs. No decisive adoption gap was found.
The first unpaid arrow for a larger actual subcritical interval is (T)
beyond gamma. The unverified sharp-action candidate does not pay it.
All-weight, all-direction and original uniqueness conclusions remain open.

R017 complete source/stress bookkeeping and C093--C095 same-plane
response/closure mechanisms remain the historical basis of the actual
balanced-family architecture at their original scopes. No historical
corpus reproof, new actor, autonomous successor, physical counterexample
construction, model/account/Goal change or outward publication occurred.


## Original author's complete replay readback

# W13 integer certificate: completed author replay

Status: both sequential DEFAULT pharos compute invocations exited 0.
This is a replay by max, the original author. It is execution/provenance
evidence, not an independent nonauthor certification or a native verdict.

All paths below are relative to the project root unless explicitly absolute.
The frozen new theorem is workers/max/drafts/W14_Airy_sign_native_pressure_frozen.md;
its exact audit input is computation/max_W13_replay_20261021T163416Z/frozen_theorem.md.
Both have SHA256 cd96f20c3c5242682451f0a5bd53d8f77a2b61839ffdc1da1e4531ec9015cb82.
Its reference metadata has SHA256
4330661a9e19b596615e3784cb1871b34bad5c76ab1c6c4d48c3023881eeccc1.

## Execution

1. pharos compute /home/ddd/src/Pharos/runtime/projects/sff2d-connected/computation/max_W13_airy_certificate.py
   started 2026-10-21T16:34:36Z, ended 2026-10-21T16:34:57Z, exit status 0.
   The main script was unchanged. Its complete stdout/stderr is
   airy.wrapper.stdout.txt, SHA256
   6e92553e32de1c3220ace4dcb83c85177e683738edc2e153dd786ab5d1d4af3f.
2. pharos compute /home/ddd/src/Pharos/runtime/projects/sff2d-connected/computation/max_W13_certificate_audit.py
   started and ended 2026-10-21T16:38:02Z, exit status 0.
   Its complete stdout/stderr is audit.wrapper.stdout.txt, SHA256
   dad0c536aff23afcfcbf0642270370cffa147c4c252b0dc0810f796c8f8cdd32.

There were exactly two invocations in this round. They ran sequentially,
with no --heavy, no bare Python, no sampling, and no changed mathematical
assertion. All scripts, wrapper outputs, backups, and execution artifacts
are within computation/.

Before the first invocation, original_airy_certificate.py,
original_certificate_audit.py, both original JSON files, original_manuscript.md,
and original_external_refs.json were preserved. pre.sha256 binds the
original inputs. After the first invocation, replayed_airy_certificate.json
was archived; after the second, replayed_certificate_audit.json was archived.
Both replay JSON files compare byte for byte equal to the respective
original JSON files. byte_comparison.txt records all successful comparisons.

The audit's only script change is one input path line:
from workers/max/drafts/W13_signed_Fock_monotonicity_complete.md
to computation/max_W13_replay_20261021T163416Z/frozen_theorem.md.
audit_path_only.diff records it; the arithmetic and all assertions are
unchanged. executed_certificate_audit.py preserves the exact executed script.
The historical manuscript was never overwritten. The frozen input was
copied and hashed before the audit and compared byte for byte afterward.

## Exact readback

The primary script's 4096 closed rectangles cover [-4,4]+i[0,1/2].
All eight x-block lower bounds are exact terminating rationals:

| x block | lower bound for the modulus |
|---|---:|
| [-4,-3] | 0.191825 |
| [-3,-2] | 0.206864 |
| [-2,-1] | 0.229143 |
| [-1,0] | 0.267398 |
| [0,1] | 0.350664 |
| [1,2] | 0.598580 |
| [2,3] | 1.540195 |
| [3,4] | 6.535659 |

Every cell passed the strict modulus >1/8 assertion. The lower endpoint of
each recorded strip_A_lower pair is used; the second endpoint is not an
upper bound for the true strip minimum.

The full wrapper output contains all eight core blocks (1024 closed
x-cells, width 1/128) and all eighteen negative-tail blocks (2304 closed
y-cells, width 1/128). Thus all 26 integral blocks were executed and retained.
The transcription script checked both endpoints of both integrals for every
one of the 26 printed rows against the regenerated JSON, and checked the
sum with the analytic infinite-tail budgets. It reported table_rows=26 and
all_named_elementary_bounds=true. No row was selected or sampled.

| total | main replay enclosure, exact rationals |
|---|---|
| J(1/2) | [276589/125000,2250613/1000000] = [2.212712,2.250613] |
| J'(1/2) | [-1540283/125000,-11917113/1000000] = [-12.322264,-11.917113] |
| J'(1/2)+6J(1/2) | [238503/250000,396641/250000] = [0.954012,1.586564] |

Using the printed manuscript tables, the audit obtains the slightly wider
exact intervals

    J(1/2) in [2212699/1000000,562657/250000],
    J'(1/2) in [-12322279/1000000,-5958551/500000].

It checks the strict coarse inequalities

    221/100 < J(1/2) < 113/50,
    -1233/100 < J'(1/2) < -1191/100,
    J'(1/2)+6J(1/2) > -1233/100+6*221/100=93/100>0.

The analytic exterior budgets remain J-tail [0,101/100000] and
J'-tail [-11/1000,11/1000]. Their derivations and all Nemes branch/sector
conditions are retained in the frozen proof. This replay does not replace
those written arguments.

## Hashes and retained text

| artifact | SHA256 |
|---|---|
| original and executed main script | 3ad2675c4877ed333643c9ca47ac9c13143b6cd2bcfb3d3fa9a552c74200de83 |
| original audit script | e21a21fda703592abac7d18fe60e49d8b4ea150c98cb706a8ed665a5416c6044 |
| executed audit script, path only changed | 1b66c12b30eb1591fadd6a9819bf73a955641a69fd06c504d5dfbfa554be625f |
| original and replayed main JSON | d770bf8729eca485173db0f4c56ed0782664ab1c8dffe610b28a7f683e5c4df8 |
| original and replayed audit JSON | dad0c536aff23afcfcbf0642270370cffa147c4c252b0dc0810f796c8f8cdd32 |
| historical manuscript, unchanged | a89674e1d22edabe14bd64bb7e852a8ca3e3d829fc97509827c5e3f542bad98d |
| historical reference metadata, unchanged | aa97c2ce917e37b5081c123adad4073dc026a841871be4aef96373206b29eee1 |
| frozen new theorem and exact audit input | cd96f20c3c5242682451f0a5bd53d8f77a2b61839ffdc1da1e4531ec9015cb82 |
| frozen new direct-reference metadata | 4330661a9e19b596615e3784cb1871b34bad5c76ab1c6c4d48c3023881eeccc1 |

post.sha256 binds scripts, JSON, historical files, new theorem, frozen input,
references, and complete wrapper logs. The separate *.exit_status.txt,
*.started.txt, and *.finished.txt files preserve each process outcome.

original_section6.md and frozen_section6.md retain the complete old and new
scalar proof; section6_reuse.diff records only its new header and accepted
input citations, explicit Nemes order hypotheses, the corrected reference
to the whole small-p negativity paragraph, and the first-pole scope citation.
The interval algorithm, finite tables, infinite-tail estimates, continuum
sign argument, and quantitative margin are unchanged.

No mismatch occurred. This closes exactly the execution/provenance check
identified in literature/notes/w13_integer_certificate_audit.md. The
mathematical claim remains UNVERIFIED until a later authorized native gate.


## Native submission metadata

```json
{
  "source_id": "1e104d2af6f7d027",
  "predecessors": [
    "4a6b18fc73ef4082"
  ],
  "glossary_introduces": {},
  "launch_time": "2026-10-21 17:10:26 UTC",
  "submissions": 1,
  "repairs": 0
}
```

## Route assessment and next step

Worth continuing: yes for the assigned single complete theorem and any
genuine same-candidate repairs. The all-p scalar argument and its exact
physical consumer form a substantial reusable unit. The first unpaid
arrow beyond the current unconditional physical range is full tightness
(T) beyond gamma. Source-action work is owned elsewhere and is not an
assumed premise here. All-direction/all-weight pressure and original
unrestricted fixed-plane uniqueness remain unproved.

After the native verdict, write the final timestamped report with full
return, verifier report, exact fact readback and evidence; publish explicit
RELEASE and end naturally as required by the active TASK. No successor,
new actor, physical counterexample construction, Goal/model/account change
or outward publication is authorized or performed.

