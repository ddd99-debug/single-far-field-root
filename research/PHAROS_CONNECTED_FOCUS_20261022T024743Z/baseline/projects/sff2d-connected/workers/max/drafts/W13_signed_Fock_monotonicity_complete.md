# Exact signed Fock radius monotonicity, source transfer, and the first-pole barrier

Author candidate, **UNVERIFIED**. No native verification turn is allocated.
This is a complete replacement for the unverified W12 candidate, not a proof
using W12 as a predecessor. It includes the canonical normalization, source
transfer and first-pole arguments and closes the full signed radius comparison.
The actual normalization is determined from two illuminated coefficients
of the exact complete-source equation, with the Fock coefficients computed
from its defining outgoing contour (Sections 2.1--2.2).
The new Airy moment argument uses explicit analytic tail estimates and a finite
integer interval certificate, whose coverage and remainder bounds are written
in Section 6. The earlier floating-point probe is not used.

Accepted source fact 0cd40f0fda527b7d is used only at its stated rate gamma.
Actual transfer beyond that rate remains conditional on the specified weighted
tail condition. Neither the all-weight assertion S_W nor the original
single-plane-wave uniqueness theorem is a conclusion.

## 1. Fixed physical setting and the proposed result

Fix the original k>0 and unit vector d, and let e be its counterclockwise
quarter-turn. Use exactly the reference bodies and one sequence from accepted
fact_id 459d8bd60c5aab79. For clarity those reference support functions are

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j in {+,-}.

Let B_j be the bounded interiors. The chosen sequence consists of K=K_m,
L=K/k, N=K^(1/3), E=log(2+K)/K, and real s_K>0,phi_K,psi_K, with

    A_+=Ls_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-,
    |s_K-1|+|phi_K|+|psi_K|<=C_*E,
    |K_m-pi m/(161epsilon/60)|<=C_*log(2+pi m/(161epsilon/60)).

Here R_omega is spatial rotation. The sequence is fixed before all weights
below; its exact zero-pressure balance and strict nesting are those of 459d.
In laboratory normal angle write

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    Y_j'=rho_(K,j) T, r_+=1+epsilon, r_-=1.

Let U_j be the independently solved sound-soft total field of A_j for the
same coefficient-one plane wave exp(ik d.x). Its scattered part is outgoing.
Put q_j=partial_(nu_j)U_j, w_j(theta)=q_j(LY_j(theta))/k, and let
Q(q)=(Re q,Im q)^T. The full signed matrix is

    P_j(tau,a)=integral_(boundary A_j)
         exp(2tau a.x)(a.nu_j) Q(q_j)Q(q_j)^T ds,
    Pi_j(sigma,a)=P_j(sigma/L,a)/(k^2 L).

No incident phases are changed. For fixed finite Z and t>0, |z|<=Z, set

    sigma=tN,
    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

The expression is used only for K large enough that tN>|z|.

Let Ai be the real Airy solution, put A(zeta)=Ai(exp(2pi i/3)zeta), and
let a_1>0 be the smallest positive number with Ai(-a_1)=0. Define

    alpha_1=a_1 exp(i pi/3), beta=Im alpha_1=sqrt(3)a_1/2,
    a_0=4pi exp(-i pi/3),
    Psi(u)=exp(-iu^3/3) integral_c exp(-i zeta u)/A(zeta) dzeta,
    F(u)=Psi(u)/a_0, f(u)=|F(u)|^2,
    J(p)=integral_R exp(-2pu) f(u) du, 0<p<beta,
    b_r=(r/2)^(1/3), p_r(t)=t r/b_r=2^(1/3)t r^(2/3),
    t_c(r)=beta b_r/r=beta/(2^(1/3)r^(2/3)).

The contour c is the outgoing contour of DGS07 (5.3), oriented from the
negative to the positive real end and deformed for absolute convergence.
Equivalently its real-line integral is the outgoing Fourier distribution.
The following real scalar retains BOTH glancing points and their signs:

    H_r(t,z)=(4/b_r) cosh(2rz) J'(p_r(t))
                   +(8z/t) sinh(2rz) J(p_r(t)).                 (1)

It is defined for 0<t<t_c(r). It is not an unsigned Gram.

Proposed conclusions, with the local normalization justified in Section 2:

**A. Exact conditional complete-source limit.** Let I=[t_0,T] with
0<t_0<T<t_c(r_+). Define ell_j to be rescaled boundary arclength distance
to illumination, zero in illumination and the shorter of the two shadow
distances to tangency. The following tightness condition is sufficient:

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
with constants gamma>0, C<infinity and a finite real mu independent of K:

    integral_(boundary Y_j) exp(2gamma N ell_j)|w_j|^2 ds_Y
           <=C K^mu, j=+,-.                                  (W_gamma)

Under (W_gamma), (2) holds on every compact I contained in
(0,min(gamma,t_c(r_+))). Accepted fact 0cd40f0fda527b7d supplies (W_gamma)
with mu=7/3 and some gamma>0 for the actual family here. Section 4 proves
the logarithmic matching and exact profile limit; these are not conclusions
silently attributed to that predecessor. No two-path relative error theorem
or deep-shadow lower formula is assumed.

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

**C. Full signed radius monotonicity and a compact-parameter margin.**
For every 0<p<beta,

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
T<min(gamma,t_c(r_+)), with gamma furnished by accepted
0cd40f0fda527b7d. For a larger compact subcritical interval it is
conditional on (T), or on another accepted source estimate implying (T).
The fixed selected sequence and the original physical currents are unchanged.

For every finite Z there are t_s(Z)>0 and c_s(Z)>0, independent of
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

Canonical positivity holds throughout 0<t<t_c(r_+) by (7a)--(7b).
Condition (T) throughout that interval is not established. An earlier
nonlocal actual shadow-action onset is not excluded by the canonical sign.
The original fixed-plane-wave uniqueness problem remains open.

## 2. Actual Airy input and the normalization at a tangency

The external input is the actual unit-plane Dirichlet-current expansion
of Ecevit--Reitich, MPI-MiS preprint 137/2006, Theorem 2.1 (2.12),
and its published version in Numer. Math.114 (2009),271--354,
DOI10.1007/s00211-009-0249-z, Theorem2.1/Corollary2.1. The planar
normalization and contour are Dominguez--Graham--Smyshlyaev,
Numer. Math.106 (2007),471--510, DOI10.1007/s00211-007-0071-4,
Theorem5.1, Remark5.2, Corollary5.3, equations(5.1)--(5.15).
These papers concern the actual total-field normal derivative, with
material-to-exterior normal and incident coefficient one. They require a
fixed smooth positive-curvature planar contour. Their direction-uniform
scope suffices here: rotations/scales reduce exactly to incidence and
frequency on the two fixed reference bodies, as in accepted459d.

In the normalized envelope w=exp(iK d.Y)V, their local expansion is

    V=sum_(l,m) K^(-1/3-2l/3-m) b_lm Psi^(l)(N Zeta)+R,
    |partial_s^a R|<=C_(M,a) K^(-M+a/3)                     (10)

after retaining sufficiently many terms for each prescribed M. The
coefficients and real Zeta are smooth, uniformly in the fixed incidence
set; Zeta is positive in illumination and has simple zeros at tangency.
DGS(5.4)--(5.5) supplies differentiable asymptotics

    F(u)=u+O(u^(-2)), u->+infinity,
    Psi(u)=c_0 exp(-iu^3/3-i alpha_1 u)
                         (1+O(exp(eta u))), u->-infinity,    (11)

where eta>0 and c_0 is nonzero. Any fixed derivative obeys the
differentiated expansion, including its polynomial factors.

The curvature factor in Zeta must be fixed; matching the illuminated
coefficient alone fixes only the product b_00 Zeta. Here is the canonical
normalization calculation. At either tangency orient arclength s from
illumination toward shadow, with s=0 at tangency and tangent d there.
Let n be outward normal distance and let r>0 be the tangency radius.
The leading metric is dn^2+(1+n/r)^2 ds^2. Set

    alpha=(2/r)^(1/3), c=(1/(2r^2))^(1/3),
    eta=alpha K^(2/3)n, xi=c N s.

After extracting exp(iKs), the leading glancing operator is

    partial_eta^2+eta+i partial_xi.                         (12)

Indeed the normal derivative term has coefficient alpha^2 K^(4/3),
the tangential cross term is 2ic K^(4/3)partial_xi, and the metric
correction is (2/(r alpha))K^(4/3)eta. These coefficients agree because
2c=alpha^2=2/(r alpha). Geometric higher terms have one further factor
N^(-1) on compact scaled charts. The incident field in these variables is

    exp(i(xi eta-xi^3/3)).                                 (13)

This follows from d.Y(s)=d.Y(0)+s-s^3/(6r^2)+O(s^4) and
d.nu(s)=s/r+O(s^2); the original multiplier exp(iK d.Y(0)) is retained.

For completeness the outgoing Dirichlet canonical problem (12)--(13)
can be solved directly. With the Fourier convention
integral Ai(zeta)exp(i xi zeta)dzeta=exp(-i xi^3/3), its scattered
solution is

    -integral Ai(zeta) A(zeta-eta)/A(zeta)
                                  exp(i xi zeta) dzeta.

The rotated Airy function gives outgoing normal behavior; the same
contour prescription is used as in DGS(5.3). Its total normal derivative
at eta=0 is

    integral [Ai(zeta)A'(zeta)-Ai'(zeta)A(zeta)]
                  exp(i xi zeta)/A(zeta) dzeta
      =W_0 integral exp(i xi zeta)/A(zeta) dzeta,
    W_0=exp(-i pi/6)/(2pi).                               (14)

To get the first line, integrate Ai' exp(i xi zeta) by parts for the
incident derivative. The numerator is constant since Ai and A satisfy
y''=zeta y. Its value follows from
Ai(0)Ai'(0)=-sqrt(3)/(6pi) and A'(0)=exp(2pi i/3)Ai'(0).
Using the defining cubic factor in Psi and alpha b_r=1 gives the
leading ACTUAL envelope in signed shadow angle v=s/r+O(s^2):

    N V(theta_g(v)) -> A_r(u):=(W_0/b_r)Psi(-b_r u)
                              =(-2i/b_r)F(-b_r u),
    u=Nv.                                                  (15)

The illuminated match is A_r(u)~2iu as u->-infinity, so
a_0=-2i/W_0=4pi exp(-i pi/3), as stated. Thus the local normal-form
jets in (10) are Zeta=-b_r v+O(v^2), b_00=W_0/b_r+O(v).
The principal parabolic calculation is consistent with (15). To identify
these jets for the ACTUAL ER/DGS current without assuming that a formal
scaling limit selects the local outgoing problem, we next determine them
independently by matching two illuminated coefficients. This also checks
the absolute multiplier and the first correction of the defining Fock
integral. The argument uses the exact complete-source equation; no local
model is substituted for the actual current.

### 2.1. Exact-source determination of the two leading illuminated coefficients

Work first on either one of the fixed strictly convex reference curves,
parametrized by positive arclength s. Write X(s) for its position, T(s)
for its unit tangent, nu(s) for its material-to-exterior normal, and
kappa(s)>0 for curvature. Choose the orientation so that

    T'=-kappa nu, nu'=kappa T,
    delta=d.nu, xi=d.T, delta'=kappa xi, xi'=-kappa delta.

Reversing the boundary orientation changes the signs of xi and the
arclength derivatives together and leaves the formulas below unchanged.
Let V_K be the envelope of the actual current, q_K=K exp(iK d.X)V_K.
For every fixed compact subarc of {delta<0}, the actual illuminated
expansion in DGS07 (5.13)--(5.14) is

    V_K=d_0+K^(-1)d_1+O(K^(-2)),                         (15a)

in every fixed arclength derivative. The full assertion being used is:
for any integers M,a>=0, truncation through d_M leaves a remainder with
a-th arclength derivative O(K^(-M-1)) on that compact illuminated arc.
On a fixed closed subarc of {delta>0}, the actual envelope and every
fixed derivative are O(K^(-M)) for every M. Near tangency its a-th
derivative is O(K^(a/3)), which follows from (10) and the differentiated
Fock bounds. These are statements about the physical current of the
coefficient-one incident plane wave on a fixed positive-curvature planar
curve, exactly the setting of DGS07 Section 5; a compact set of incidence
directions is allowed by the smooth incidence dependence in ER06 (2.12).
The numerical integral-equation nonresonance convention in the ER06
introduction is not imposed here: DGS concerns the unique exterior
physical current and its combined-field representation at every K>0.

Green's representation for this actual Dirichlet solution gives the
complete-boundary identity

    S_K q_K=exp(iK d.X),
    (S_K q)(X)=int_Gamma (i/4)H_0^(1)(K|X-Y|)q(Y)ds_Y.   (15b)

Indeed the scattered field is -S_K q_K in the complete exterior; the
single-layer potential has continuous Dirichlet trace, so the zero total
boundary value gives (15b). All densities in this equation are the same
actual q_K. In particular its use introduces no extra incident field.

Here is the needed local expansion of the operator in (15b). Fix a target
s_0 in a compact illuminated arc, put phi(s)=d.X(s), and set
eta=-delta(s_0)=sqrt(1-xi(s_0)^2)>0. For a smooth amplitude v supported
near s_0,

    exp(-iK phi(s_0)) K S_K[exp(iK phi)v](X(s_0))
      =Q(xi)v+(1/(iK))[Q'(xi)v'+(phi''/2)Q''(xi)v]
           +O(K^(-2)),
    Q(xi)=i/[2sqrt(1-xi^2)].                             (15c)

The expansion and remainder are uniform when s_0 stays in that compact
arc and v stays in a bounded set of sufficiently many smooth seminorms.
For completeness, a direct way to obtain it is to write h=s-s_0 and
change variables to t=sgn(h)|X(s_0+h)-X(s_0)|. Since s is arclength,

    |X(s_0+h)-X(s_0)|^2=h^2+O(h^4),
    t=h+O(h^3), h=t+O(t^3), dh/dt=1+O(t^2).

This change is a smooth local diffeomorphism. It makes the kernel exactly
(iK/4)H_0^(1)(K|t|), while leaving the amplitude's value and first
derivative equal to v and v', and the phase's first two derivatives equal
to xi and phi''. In particular there is no geometric term of order K^-1
in this operator symbol.

The flat-kernel Fourier multiplier is Q: partial Fourier transformation
of (Delta+K^2)Phi_K=-delta_0, with outgoing normal behavior and derivative
jump -1, gives i exp(i sqrt(K^2-zeta^2)|n|)/(2sqrt(K^2-zeta^2)).
At n=0 and zeta=K xi this is Q(xi)/K. The square root is positive for
|xi|<1 and has positive imaginary part for |xi|>1. Thus the oscillatory
moments of the flattened kernel against exp(iK xi t) are Q(xi),
Q'(xi)/(iK), and -Q''(xi)/K^2 at orders t^0,t^1,t^2. Combining the
linear amplitude term and the quadratic phase term yields (15c).

The remainder statement can be seen without truncating these moments
as absolutely convergent integrals. Introduce a smooth Fourier cutoff
near xi in the flat multiplier, using the even multiplier's kernel
representation (K/(2pi))int exp(-iK t zeta)Q(zeta)dzeta. If psi(t)
is the flattened phase minus its value at zero, set
R(t)=psi(t)/t, continued smoothly at t=0. The change
zeta=zeta_new+R(t) makes the phase exactly -t zeta_new. Here
R(0)=xi and R'(0)=phi''/2. The first correction for this quadratic
Fourier integral is (1/(iK)) times the mixed derivative of
Q(zeta_new+R(t)) times its amplitude at (0,0); this gives precisely
the bracket in (15c). Taylor expansion with integral remainder gives
a remainder bounded by K^-2 times finitely many local phase/amplitude
seminorms. The complementary Fourier integral has no critical point.
Integration by parts in t makes it O(K^-M) for any prescribed M; the
multiplier's square-root singularities at +/-1 are locally integrable
and separated from the compact range |xi|<1, and its O(1/|xi|) tail
is made integrable by those same integrations. This justifies the
oscillatory moments and the claimed error in (15c).

We must also account for the rest of the complete source in (15b).
For Y=X(s) distinct from the target X(s_0), put
ell=(X(s_0)-Y)/|X(s_0)-Y|. The derivative of the off-diagonal phase
|X(s_0)-Y|+d.Y is (d-ell).T(s). If it vanishes, the equal tangential
components of the two unit vectors imply either ell=d or
ell=d-2(d.nu(s))nu(s). Strict convexity gives ell.nu(s)<0. In the
first case the target is downstream along d from another boundary
point; this is impossible when d.nu(s_0)<0, since the upstream ray
X(s_0)-lambda d, lambda>0, lies strictly outside the supporting half-plane.
In the second case d.nu(s)>0. Moreover such a stationary source point
stays a positive distance from tangency when the target stays in its
fixed compact illuminated arc and the diagonal is cut off. The complete
actual current is superalgebraically small on that stationary shadow
set by (15a)'s stated shadow counterpart. On the rest of the boundary
the phase derivative is bounded away from zero. The large-argument
Hankel expansion and repeated integration by parts then give O(K^-M)
for any M, since each differentiated envelope costs at most K^(1/3).
Thus no omitted nonlocal term contributes to d_0 or d_1 in (15c).

Apply (15c) to (15a) inside (15b). Since Q=i/(2eta), its constant
term yields d_0=1/Q=-2i eta=2i delta. At the next order,

    Q d_1+(1/i)[Q'd_0'+(phi''/2)Q''d_0]=0.

Use d_0'=2i kappa xi, phi''=kappa eta,
Q'=i xi/(2eta^3), and Q''=i(1+2xi^2)/(2eta^5). The bracket after
multiplication by 1/i is -i kappa/(2eta^3). Therefore

    d_1=kappa/eta^2=kappa/(d.nu)^2.                      (15d)

This identity holds on every fixed illuminated compact arc. It is not
an estimate uniform through tangency, and no such estimate is needed
when its coefficient is matched below.

### 2.2. The first two Fock coefficients and the actual glancing jets

The exact contour in the definition of Psi also determines its first two
illuminated coefficients, rather than only their existence. At zeta=-s,
s>0, the outgoing Airy expansion used on the negative ray is

    1/A(-s)=2sqrt(pi)exp(-i pi/12)s^(1/4)
        exp(-2i s^(3/2)/3)[1+5i/(48s^(3/2))+O(s^(-3))].

It follows from (6.1) on arg(exp(2pi i/3)(-s))=-pi/3; the continued
Airy phase there is -(2i/3)s^(3/2). Differentiated versions hold on
a fixed sector about that ray. For u>0, the Fourier phase su-2s^(3/2)/3
has its sole stationary point at s=u^2. Set s=u^2 v and lambda=u^3.
Its rescaled phase and amplitude are

    f(v)=v-(2/3)v^(3/2), g(v)=v^(1/4),
    f(1)=1/3, f''(1)=-1/2, f'''(1)=1/4, f''''(1)=-3/8,
    g(1)=1, g'(1)=1/4, g''(1)=-3/16.

Local stationary phase gives the relative correction 7i/(48lambda)
from f,g. One can check the coefficient directly: after v=1+y/sqrt(lambda),
the even terms at order lambda^-1 multiplying exp(-iy^2/4) are

    -3y^2/32 -iy^4/192 -y^6/1152.

The Gaussian moment ratios at powers 2,4,6 are respectively -2i,-12,120i;
their contributions sum to 7i/48. Adding the reciprocal-Airy correction
5i/(48lambda) gives i/(4lambda). The leading Gaussian factor is
2sqrt(pi)exp(-i pi/4)lambda^-1/2. The original prefactor
2sqrt(pi)exp(-i pi/12)u^(5/2) therefore gives

    Psi(u)=4pi exp(-i pi/3)[u+i/(4u^2)+O(u^(-5))],
    a_0=4pi exp(-i pi/3), a_F=a_0 i/4,                   (15e)

where a_F names the coefficient of u^-2, distinct from the already
defined Airy-zero parameter a_1. Here are explicit controls of the
nonstationary pieces in this coefficient calculation. A fixed smooth
cutoff removes a bounded interval in s, whose Fourier transform is
O(u^-M) for every M; the positive-zeta end has the same property by
its exponential decay. On the remaining negative ray partition at
fixed multiples of u^2, with a saddle cutoff supported in
u^2/2<s<2u^2 and equal to one near u^2. Below u^2/2 the phase
derivative has modulus at least (1-1/sqrt(2))u; above 2u^2 it has
modulus at least (1-1/sqrt(2))sqrt(s). Repeated integration by parts
there, using the differentiable Airy symbol expansion, is O(u^-M)
for arbitrary M on the lower piece, and O(u^(5/2-3M)) after M
integrations on the upper piece. The cutoffs' derivatives have their
corresponding u^-2 factors. There are no finite endpoint terms because
the partition is smooth; at infinity the first boundary term already
vanishes as s^-1/4. On the saddle piece, the first omitted Airy term
has relative size O(u^-6), and the next stationary-phase term also
has relative size O(lambda^-2)=O(u^-6). Both give O(u^-5) after
the leading factor u. These estimates justify (15e) for the exact
outgoing contour and agree with the differentiated expansion already
supplied by DGS07 (5.4). No pole or extra incident phase is inserted.

Now use signed normal angle v from illumination toward shadow at either
tangency. Thus d.nu=sin v, v<0 on illumination, and kappa(0)=1/r.
Write the actual smooth jet in (10) as

    Zeta(v)=-c v+O(v^2), c>0, b_00(v)=b_00(0)+O(v).

For each fixed v<0, substitute (15e) into (10) and compare the
coefficient of K^0 and then K^-1 with (15a). Smoothness of all b_lm
and uniqueness of an asymptotic expansion give exactly DGS07 (5.15):

    d_0=a_0 b_00 Zeta,
    d_1=a_F b_00 Zeta^(-2)+a_0(b_10+b_01 Zeta).         (15f)

Only the first summand in d_1 can have a second-order pole at v=0.
The equality for d_0=2i sin v gives b_00(0)=-2i/(a_0 c).
Multiply the second equality by sin^2 v and let v tend to zero from
illumination. Formula (15d) gives limit 1/r on its left, while (15e)
and (15f) give on the right

    a_F b_00(0)/c^2=(-2i)(i/4)/c^3=1/(2c^3).

Consequently c^3=r/2, c=b_r, and

    Zeta(v)=-b_r v+O(v^2),
    b_00(0)=-2i/(a_0 b_r)=W_0/b_r.                     (15g)

These are the ACTUAL jets of the quoted current expansion. Matching is
performed first at fixed illuminated v, where both asymptotic expansions
are valid, and only then on their smooth coefficient functions as v->0.
There is no exchange of a nonuniform K-limit with a tangency limit.
It proves (15) and the stated normalization independently of the formal
parabolic-model selection. Both tangencies and both fixed bodies obey
the same calculation, with their own positive curvature radius r.

The actual perturbations from459d change r and these coefficient jets by
O(E). On |u|<=D logK for fixed D, the change in the argument is
O(E|u|+u^2/N). For the first pole exponential this gives a relative
1+O(E(logK)^C+N^(-1)(logK)^C) factor, for a fixed C. Every retained
higher term in (10) has relative size bounded by K^(-2/3)(logK)^C
or K^(-1)(logK)^C there. The additive remainder becomes relative-small
after M is chosen larger than the fixed decay power on that strip.
Consequently (15) holds not just on compact u sets: on
u_0<=u<=DlogK, with u_0 large fixed, the actual-to-canonical envelope
comparison and its squared-modulus comparison have uniform relative o(1)
errors. Replacing the canonical envelope in turn by its first pole has
the additional O(exp(-eta b_r u_0)) error, which is small but need not
tend to zero with K. The complex-square comparison has the same bounds.
No exponentially
accurate estimate on a fixed shadow arc follows from this argument.

We also use the conservative global consequence already derived inside
accepted459d and a857c2f17dbf9392:

    |V-V_GO|<=C[K^(-1)+N^(-1)(1+N ell_g)^(-2)],
    V_GO=2i min(d.nu,0), |V|<=C,                           (16)

where ell_g is distance to the nearer tangency on either side. This is
an algebraic bound and is not used as a full weighted shadow bound.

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
strip use a sufficiently long finite expansion(10). Its additive
remainder in the weighted squared-current norm is made o(N^(-4))
by choosing M after D; cross errors are bounded by Cauchy--Schwarz.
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

Apply accepted 0cd40f0fda527b7d to the rescaled walls Y_j at frequency K
and incidence d. Its normalized current is exactly w_j=q_j/k, and its
intrinsic distance is exactly ell_j; no curvature factor or changed rate
is introduced. It proves (W_gamma) with mu=7/3. Thus this section proves
the actual limit on compact t<min(gamma,t_c(r_+)). The abstract implication
from (W_gamma) remains useful for any later improved accepted rate.
Accepted a857c2f17dbf9392 supplies a sub-Airy band; that fact alone does
not imply fixed-positive-t tightness.

## 5. A complete actual-current barrier at the first pole

Let j be fixed and put r=r_j, b=b_r, tc=t_c(r). On the entire negative
signed set {a.n<0}, (16) and the illuminated estimates of Section4 give

    ||N^4 integral_(a.n<0) exp(2tN a.Y)(a.n)
                         Q(w)Q(w)^T ds_Y||<=C_(t,Z).     (23)

Indeed the negative signed set consists of illumination and a shadow
strip of width O_Z(N^(-1)); the latter is handled by (15). The bound is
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
PropositionsB.1,B.3,B.4. The exact paper, including those proofs, was read.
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

If q>=0, (6.23) implies p>1/2. The term10w tanh(2w)q is nonnegative,
so completing the square in q gives

    C/J>=2q^2-q+4p^3>=4p^3-1/8>=3p^3.

This proves (7a) for every real w, including w=0, with strict
positivity because p>0 and J(p)>0. No conclusion at p=0 or p=beta
is included; their separate limiting behaviors are given in Section7.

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

## 7. Small-t connection, first-pole asymptotics, and scope of the sign theorem

From(11), f(u)=u^2+O(u^(-1)) as u->+infinity, and its negative tail
is exponentially decreasing. Splitting at u=1 and differentiating the
absolutely convergent Laplace integral gives as p->0+,

    J(p)=1/(4p^3)+O(log(2+1/p)),
    J'(p)=-3/(4p^4)+O(p^(-1)),
    J''(p)=3/p^5+O(p^(-2)).                              (29)

For example the first error is bounded by C integral_1^infinity
exp(-2pu)du/u plus a bounded compact/shadow part; the differentiated
errors follow by inserting u and u^2. Equations(1),(7),(29) give(9).
The elementary geometric derivative from accepted a857c2f17dbf9392 is

    partial_r F_r(z)=r^(-4)[(9/4+r^2z^2)cosh(2rz)
                                      -(5/2)rz sinh(2rz)]
                     >=11/(16r^4).

On 1<=r<=2 this has a fixed positive lower bound. Choose t_s(Z) so
the error in the differentiated relation(9) is smaller than half that
bound. This proves(8), with a threshold chosen by a radius-derivative
comparison independent of epsilon. It also quantitatively recovers the
small-t GO limit and the already claimed small-t band where its separate
actual-source hypothesis is available.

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

The Airy-specific bounds in Section6 are essential to this proof.
Convexity of J, a first-pole singularity, and positivity of f do not
suffice by themselves. For example set p_0=beta/2 and take a positive Laplace measure
with a very large atom at u=20/p_0, in addition to any fixed background
with u^2 illuminated growth and exp(2beta u) negative tail. At p=p_0 its normalized moments
approach q=-40,s=1600 as the atom mass grows. At w=16,

    C/J -> 6312-6400 tanh(32)<0.

The inequality follows from tanh(32)>1-2exp(-64)>6312/6400.
A smooth bump in place of the atom gives the same strict sign by
continuity. This is only a counterexample to a generic positive-Laplace
inference. It is not the Fock function, an actual source, or a physical
counterexample. The full sign for the canonical Airy function is proved
using (6.22)--(6.24), which are not properties of this arbitrary measure.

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

## 9. Source scope and verification status

There are three distinct thresholds. Accepted source fact
0cd40f0fda527b7d supplies (W_gamma) and therefore a complete-source limit
for T<min(gamma,t_c(r_+)). The canonical local profile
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
accepted gamma and the proved-in-this-candidate first-pole ceiling.

Native dependencies actually used:459d8bd60c5aab79 for the sequence,
geometry and algebraic source consequences; a857c2f17dbf9392 for the
accepted sub-Airy statement and geometric comparison; and
0cd40f0fda527b7d for the actual full-current (W_gamma), mu=7/3.
All three authoritative fact statements have been retrieved, with
the relevant proofs of the first two. W12 GM952f6762fe407e30 is awareness
only; every argument used from that candidate is included here. No new
fact was submitted, and this entire replacement candidate is UNVERIFIED.

Points requiring full native review are the exact-source two-coefficient
normalization in Sections2.1--2.2, the finite rational certificate and its exact
Nemes-sector application in Section6, the logarithmic-strip extraction
from the finite-order actual expansion, and the complete signed-set
bound(23). The conditional tail transfer retains its exact uniform
quantifiers. The all-p sign (7a), explicit compact margin (7b), and
same-sequence consequence (7c) are now claimed with the proof above.
The proof does not depend on the earlier fourteen-point floating probe
or on a generic positive-Laplace inference. No claim of native acceptance,
all actual t, growing transverse cone, all directions, S_W, or uniqueness
is made.
