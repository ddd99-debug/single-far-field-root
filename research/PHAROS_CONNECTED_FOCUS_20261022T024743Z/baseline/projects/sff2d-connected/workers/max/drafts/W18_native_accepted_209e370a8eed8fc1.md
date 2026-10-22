---
fact_id: 209e370a8eed8fc1
problem_id: sff2d-connected
author: max
predecessors: [0cd40f0fda527b7d, 51d952a7eaff5c6e]
glossary_introduces: {}
external_refs: [{"key": "DLMF-Airy", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Airy and Related Functions", "year": 2026, "cited_for": "Ai''(x)=x Ai(x); the largest real zero is negative and Ai has no zero to its right; the positive-real-axis asymptotic fixes its sign. The complete imported statements and the internal ground-state proof of the Dirichlet Airy inequality are in manuscript section 1.3.", "grounding": "Baseline max3 provenance is preserved in GMde9202e8570e7519. Independent adopter max directly read DLMF 9.2.1, 9.9(i), 9.7.1 and 9.7.5 on 2026-10-21 UTC. DLMF's first Airy zero is negative; the theorem's a_1 is its positive magnitude. DLMF is not an arXiv paper; no arXiv identifier is inferred.", "paper_id": "DLMF Chapter 9", "theorem_id": "9.2.1; 9.9(i); 9.7.5", "urls": ["https://dlmf.nist.gov/9.2#E1", "https://dlmf.nist.gov/9.9#i", "https://dlmf.nist.gov/9.7#E5"]}, {"key": "DLMF-Hankel", "authors": ["NIST Digital Library of Mathematical Functions"], "title": "Bessel Functions: Asymptotic Expansions for Large Argument", "year": 2026, "cited_for": "Fixed-order outgoing H_0^(1) and its first derivative have leading terms (2/(pi z))^(1/2)exp(i(z-pi/4)) and i times that expression, with relative O(|z|^-1) remainder uniformly on 0<=arg z<=pi/3. The full formulas, branch, sector and application to every actual source point appear in manuscript section 5.", "grounding": "Baseline max3 recorded a targeted search_arxiv_theorems hit arXiv2207.04685 Lemma3.2, which is not imported. Independent adopter max directly read DLMF 10.17.2, 10.17.5, 10.17.7, 10.17.11 and 10.17.13--15 on 2026-10-21 UTC, including the correction effective with DLMF1.0.10 to the variation in the exponential in 10.17.14. The added Cauchy argument derives the first derivative bound from the same fixed-sector remainder; no new paper or spectral theorem is used.", "paper_id": "DLMF Chapter 10", "theorem_id": "10.17.2; 10.17.5; 10.17.7; 10.17.11; 10.17.13-15", "urls": ["https://dlmf.nist.gov/10.17#E5", "https://dlmf.nist.gov/10.17#E11", "https://dlmf.nist.gov/10.17#iv"]}]
---

## statement
Let B_1,...,B_J, J>=1, be a finite list of nonempty bounded strictly convex
open subsets of R^2 with complete real-analytic embedded Jordan boundaries
of everywhere positive curvature. Fix 0<s_0<=s_1<infinity and Z_0>=0. Set

    calC={a R B_j+v: 1<=j<=J, s_0<=a<=s_1,
                       R in SO(2), |v|<=Z_0}.

For B in calC, real K>0 and alpha in S^1, let L_B be its perimeter and
write X(s) for its boundary parametrized by arclength modulo L_B,
nu for its material-to-fluid unit normal, and
kappa>0 for curvature, with nu'=kappa X'. Let ds be positive arclength.
Let Ai be the real Airy function normalized by Ai''(x)=x Ai(x) and
Ai(x)~x^(-1/4)exp(-2x^(3/2)/3)/(2sqrt(pi)) as x tends to +infinity.
Let a_1>0 be the least number with Ai(-a_1)=0, and put

    c_0=sqrt(3)/2, lambda=2^(-1/3)c_0 a_1, N=K^(1/3).

Define I={X in boundary B:alpha.nu(X)<=0}. For x in shadow, namely the
complement of I, let S_1(x),S_2(x) be the integrals of kappa^(2/3)ds
along the two shadow paths from its two tangencies to x. Define

    Gamma(x)=lambda min(S_1(x),S_2(x)) in shadow,
    Gamma(x)=0 on I.

This uses the actual curvature and both actual tangencies of B at this
incidence. If kappa_j is reference-body curvature, fix the explicit bound

    Gamma_*=(lambda/2) s_1^(1/3)
                    max_j integral_(boundary B_j) kappa_j^(2/3) ds.

Then 0<=Gamma<=Gamma_* uniformly. Fix any A_0>0; A_0=1 is allowed.
There are constants c_b,C,K_0>0, depending only on this fixed family,
the fixed cutoffs used below and A_0, with the following properties.
For every K>=K_0 set

    eta_K=A_0 log(K)/N, b_K=c_b eta_K,
    omega=exp(i pi/3), C_b=(R/(L_B Z)) x (0,b) for b>0,
    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2) A^(-1) partial_t(A partial_t)
           -A^(-1) partial_s(A^(-1) partial_s)-K^2.

All bulk norms and integrals below use the real measure ds dt. Let
D_b be the periodic H^2(C_b) functions with zero Dirichlet trace at
both t=0 and t=b. Extend Gamma(s) constantly in t.

First, P_K:D_(b_K)->L^2(C_(b_K)) is a bijection. For every complex
r_K in L^2(C_(b_K)), its solution e_K=P_K^(-1)r_K satisfies

    || exp(N Gamma) K^(-1) omega^(-1) partial_t e_K(.,0) ||_L2(ds)
       <= C K^(A_0 Gamma_*-2/3)/log(K)
                           || exp(N Gamma) r_K ||_L2(ds dt).       (R)

Equivalently (R) holds for every e_K in D_(b_K), with r_K=P_K e_K.
There is no restriction on the forcing's tangential or normal frequencies.

Second, let U be the actual sound-soft total field on the complete exterior
of B for the coefficient-one incident wave exp(iK alpha.x):

    (Delta+K^2)U=0, U|_(boundary B)=0,
    U-exp(iK alpha.x) satisfies the outgoing 2D Sommerfeld condition.

Put w=K^(-1)partial_nu U. Uniformly over B in calC and alpha in S^1,

    integral_(boundary B) exp(2N Gamma)|w|^2 ds
         <= C K^(5/3+2A_0 Gamma_*)/[log(K)]^2
         <= C K^P,  P=5/3+2A_0 Gamma_*<infinity.                  (A)

In particular A_0=1 gives the explicit exponent P=5/3+2Gamma_*.
The original complex incident phase, complete outgoing layer and all
interference are retained. These are upper and absolute-error estimates;
they do not assert a creeping lower bound or a relative phase error.

## proof
## 1. Uniform geometry, exact conjugation and arbitrary forcing

On the stated family, perimeter, each required finite arclength derivative
of curvature, kappa, and 1/kappa have uniform bounds. Choose a preliminary
0<b_0<=1 small enough that kappa b_0 is uniformly small. Its further
reductions below use only those geometric bounds. All constants in this
section are independent of 0<b<=b_0, 0<eta<=1/2 and K above a fixed
preliminary threshold.

Set m=kappa^(2/3). Let Phi be any real smooth periodic function such that,
writing g=Phi',

    |g|<=(1-eta)lambda N m, |g'|<=C_0 N^2.                       (1)

Here C_0 is fixed, but will be kept explicit in the regularity estimate.
Put Q=e^Phi P_K e^(-Phi), f=Qu, F=||f||_2 for u in D_b. For every
real smooth multiplier psi(s,t), integration by parts gives

    integral A f psi conjugate(u)
      =integral omega^(-2)A[psi|u_t|^2+psi_t u_t conjugate(u)]
       +A^(-1){psi[|u_s|^2-g^2|u|^2+2i g j]
                   +psi_s(u_s-gu)conjugate(u)}
       -K^2 A psi |u|^2,
    j=Im(u_s conjugate(u)).                                      (2)

The tangential product before expansion is
(u_s-gu)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)]. Thus (2)
has the actual drift sign. The g' term in the strong expression has
been integrated into (2); it has not been discarded. The two normal
boundary terms vanish since u has zero trace at both ends. Smooth
approximation in the flat periodic Dirichlet domain proves (2) for H^2.

Use these internal energy quantities:

    H=integral m|u|^2, D=integral m|u_s|^2, T=integral |u_t|^2,
    V=integral kappa t|u|^2, S=integral kappa t|u_s|^2,
    R_f=F sqrt(H), E=T+S+K^2V.

H is uniformly equivalent to ||u||_2^2. Exact coefficient identities give

    Re A=1+kappa t/2,
    Re(A^(-1))=(1+kappa t/2)/|A|^2, |A|^2=1+kappa t+(kappa t)^2,
    -Im(A^(-1))=c_0 kappa t/|A|^2,
    Re(omega^(-2)A)=(-1+kappa t)/2<0.

In particular 1-Cb<=Re(A^(-1))<=1, |A|^(-2)>=1-Cb,
and |Im(A^(-1))|<=Ct.

### 1.1 Coarse estimates without assuming an inverse

Take psi=m and real parts in (2). Move the negative normal and mass
terms to the right. The g^2 term costs CN^2H. The real drift has the
additional factor Im(A^(-1)), so costs CbN sqrt(DH). The m_s term
costs C sqrt(DH)+CNH. Consequently

    (1-Cb)D <= (1+Cb)K^2H+CT+CN^2H
                       +C(1+bN)sqrt(DH)+CR_f.                   (3)

Young's inequality absorbs a fixed small fraction of D, with a companion
C(1+bN)^2H<=CN^2H. Reducing b_0 once gives

    D<=C(K^2H+T+R_f).                                            (4)

The negative imaginary part of (2) with psi=1 is exactly

    -Im integral A f conjugate(u)
      =c_0 integral[(1+kappa t)|u_t|^2
          +(kappa t/|A|^2)(|u_s|^2-g^2|u|^2)
          +K^2 kappa t|u|^2]
        -2 integral Re(A^(-1))g j.                               (5)

The g^2 term is bounded by CN^2V and is absorbed in a fixed fraction
of K^2V for a frequency threshold independent of b and eta. Writing
G=(1-eta)lambda, the drift is bounded in modulus by 2GN sqrt(DH).
Thus

    E<=CN sqrt(DH)+CR_f.                                         (6)

By (4), N sqrt(DH)<=CK^(4/3)H+CN sqrt(TH)+CN sqrt(R_f H).
In (6) the second term is bounded by T/2+CN^2H, with its fixed
coefficient chosen for absorption, and the third by CR_f+CN^2H.
Since T<=E, this proves, for arbitrary forcing,

    E<=C(K^(4/3)H+R_f), D<=C(K^2H+R_f).                          (7)

No tangential characteristic localization was assumed in this argument.

### 1.2 Recover the sharp leading constant by two real tests

Return to (3). From (7), T<=CK^(4/3)H+CR_f and
sqrt(DH)<=CKH+C sqrt(R_f H). Use
(1+bN)KH<=CK^(4/3)H and
(1+bN)sqrt(R_f H)<=CR_f+C(1+bN)^2H. This gives

    D<=(1+Cb)K^2H+CK^(4/3)H+CR_f.                               (8)

Taking square roots, multiplying by 2GN sqrt(H), and using
N sqrt(R_f H)<=R_f+CN^2H yields

    2GN sqrt(DH)
        <=2G(1+Cb)K^(4/3)H+CKH+CR_f.                            (9)

In particular the error CKH has not been treated as zero.

Next take psi=kappa t and real parts in (2). The normal-square and
negative g^2 terms are nonpositive. Moving them to the right gives
nonnegative terms which can be omitted when obtaining a lower bound
on S. The mass coefficient is at least one and the tangential-square
coefficient at most one. All remaining terms give

    S>=K^2V-C sqrt(TH)-C(1+bN)sqrt(SV)-CNV-CbR_f.                (10)

Here psi_t=kappa produces C sqrt(TH), psi_s=kappa't produces
C sqrt(SV)+CNV, and the real drift contributes CbN sqrt(SV).
The last term is the full forcing contribution. These estimates include
the curvature derivative; they do not replace it by a constant-curvature
operator. By (7),

    sqrt(TH)<=CK^(2/3)H+CR_f,
    sqrt(SV)<=(S+K^2V)/(2K)<=E/(2K),
    (1+bN)sqrt(SV)<=CK^(2/3)H+CR_f,
    NV<=CK^(-1/3)H+CK^(-5/3)R_f.

Therefore

    S>=K^2V-CK^(2/3)H-CR_f.                                    (11)

Keep both S and the full K^2V in (5). From (7),
N^2V<=CH+CK^(-4/3)R_f. Inserting (11) and then (9) in (5)
proves that there are fixed C_*,C_err,C_R>0 such that

    c_0(1-C_*b)(T+2K^2V)
      <=2(1-eta)lambda(1+C_*b)K^(4/3)H
                                    +C_err KH+C_R R_f.         (12)

All constants in (7)--(12) are independent of the width and of C_0.
Only bounded geometric coefficients and algebraic inequalities have
been used; no thin-domain regularity or Poincare constant entered.
Reduce b_0 further so 1-C_*b_0 is positive.

### 1.3 The Airy inequality and a quantified positive margin

The precise external Airy inputs are Ai''(x)=x Ai(x), that its largest
real zero is -a_1<0 and there are no zeros to its right, and
Ai(x)~exp(-2x^(3/2)/3)/(2sqrt(pi)x^(1/4)) for positive x tending
to infinity. These are NIST DLMF, Chapter 9, (9.2.1), section 9.9(i),
and (9.7.5), respectively, in the standard real-axis normalization.
They imply Ai(x)>0 for x>-a_1. The primary pages were checked this
round: [equation](https://dlmf.nist.gov/9.2#E1),
[zeros](https://dlmf.nist.gov/9.9#i),
[asymptotic](https://dlmf.nist.gov/9.7#E5).

For a>0, set e(t)=Ai(a^(1/3)t-a_1). Then e>0 on t>0 and
-e''+at e=a_1 a^(2/3)e. Direct integration for compactly supported
v in (0,b) gives

    integral_0^b [|v'|^2+(at-a_1 a^(2/3))|v|^2]
                  =integral_0^b e^2 |(v/e)'|^2>=0.

Approximation in H^1_0(0,b) proves for every b>0, also for complex v,

    integral_0^b (|v'|^2+at|v|^2)
                        >=a_1 a^(2/3) integral_0^b |v|^2.       (13)

Apply (13) at each s with a=2kappa(s)K^2. It follows that

    c_0(T+2K^2V)>=2lambda K^(4/3)H.                              (14)

Combining (12) and (14) gives the exact remaining gap

    2lambda[eta-C_*b(2-eta)]K^(4/3)H
                           <=C_err KH+C_R F sqrt(H).            (15)

The following regime is sufficient:

    0<eta<=1/2, 0<b<=b_0, C_*b<=eta/4,
    eta N>=2C_err/lambda.                                       (16)

Indeed the square bracket in (15) is at least eta/2, and its
CKH error is at most half the resulting left side. Dividing by
sqrt(H) when H>0, and treating H=0 directly, proves

    ||u||_2<=C eta^(-1)K^(-4/3)F,
    ||u_t||_2<=C eta^(-1)K^(-2/3)F,
    ||u_s||_2<=C eta^(-1)K^(-1/3)F.                              (17)

For the derivative bounds substitute the first into (7):
E<=C(eta^(-2)+eta^(-1))K^(-4/3)F^2 and
D<=C(eta^(-2)K^(-2/3)+eta^(-1)K^(-4/3))F^2. Thus (17)
does not discard any forcing term by presuming it is small relative to H.

## 2. Differential H^2 regularity uniformly as the cylinder shrinks

This section proves the width dependence before making b frequency
dependent. Put h=(P_K+K^2)u, tau=t/b, v(s,tau)=u(s,b tau), and
tilde h(s,tau)=h(s,b tau). Write

    A_b=1+omega kappa b tau, a_b=omega^(-2)A_b, d_b=A_b^(-1).

The exact rescaled equation, with zero traces at tau=0,1, is

    -b^(-2)partial_tau(a_b v_tau)-partial_s(d_b v_s)
                                          =A_b tilde h.         (18)

Its coefficients satisfy

    Re(omega a_b)=1/2+kappa b tau,
    Re(omega d_b)=(1/2+kappa b tau)/|A_b|^2>=c>0,
    (a_b)_s=omega^(-1)kappa' b tau,
    (d_b)_s=-omega kappa' b tau A_b^(-2),
    (a_b)_tau=omega^(-1)kappa b.                                 (19)

Thus the first two s derivatives in (19) are O(b), with constants
from the stated family. All norms until (22) are on the fixed cylinder
(R/L_B Z)x(0,1). Define

    X_b^2=||v_s||_2^2+b^(-2)||v_tau||_2^2,
    Y_b^2=||v_ss||_2^2+b^(-2)||v_stau||_2^2.

Test (18) against conjugate(v), multiply by omega, and take real
parts. By (19),

    X_b^2<=C||tilde h||_2 ||v||_2.                               (20)

Test instead against -conjugate(v_ss). Integrating in s gives the
positive terms controlling Y_b^2 and exactly these two coefficient
terms:

    integral b^(-2)(a_b)_s v_tau conjugate(v_stau)
                   +(d_b)_s v_s conjugate(v_ss).

Their modulus is at most Cb X_b Y_b. Pair the right side directly
with v_ss, without differentiating h. This proves

    Y_b<=C(||tilde h||_2+X_b).                                   (21)

For smooth Dirichlet v all its tangential derivatives vanish on both
flat ends, so no end term was omitted. Here is the weak-solution step
explicitly. For a nonzero tangential increment epsilon define
delta_epsilon v(s,tau)=[v(s+epsilon,tau)-v(s,tau)]/epsilon, with s understood periodically.
Use the H^1 test -delta_(-epsilon)delta_epsilon v; it has zero end traces.
Discrete integration by parts gives the principal terms
a_b(s+epsilon)|delta_epsilon v_tau|^2/b^2 and
d_b(s+epsilon)|delta_epsilon v_s|^2. The two coefficient errors are
(delta_epsilon a_b)v_tau conjugate(delta_epsilon v_tau)/b^2 and
(delta_epsilon d_b)v_s conjugate(delta_epsilon v_s). Put
Y_(b,epsilon)^2=||delta_epsilon v_s||_2^2+b^(-2)||delta_epsilon v_tau||_2^2.
Since ||delta_epsilon a_b||_infinity+||delta_epsilon d_b||_infinity<=Cb,
their total modulus is at most Cb X_b Y_(b,epsilon).
The right side is paired without integration by parts, using

    ||delta_(-epsilon)delta_epsilon v||_2
       <=||partial_s(delta_epsilon v)||_2
        =||delta_epsilon v_s||_2<=Y_(b,epsilon).

After multiplying by omega and taking real parts, (19) gives
Y_(b,epsilon)<=C(||tilde h||_2+b X_b), uniformly as epsilon tends to zero.
Weak L^2 compactness and the distributional limit of difference
quotients give v_ss,v_stau in L^2 and (21). This uses no derivative
of A_b tilde h or of the forcing. The periodic seam creates no
boundary term.

Solving (18) for b^(-2)v_tautau gives

    b^(-2)||v_tautau||_2
               <=C(||tilde h||_2+X_b+Y_b).                      (22)

The normal coefficient derivative contributes
b^(-2)(a_b)_tau v_tau=O(1)b^(-1)v_tau, which is controlled by X_b.
The other terms are bounded by (19) and (21). Since (20) implies
X_b<=C(||tilde h||_2+||v||_2), restoring the common factor b^(1/2)
in every physical-coordinate L^2 norm proves

    ||u||_(H^2(C_b))
       <=C(||P_Ku||_2+(1+K^2)||u||_2), 0<b<=b_0.                (23)

This constant is independent of b and K. In particular no isotropic
elliptic estimate with an untracked b^(-2) ellipticity ratio was used.

For Q, the complete strong conjugation is

    Q=P_K+2A^(-2)g partial_s+A^(-2)g'
                         -A^(-3)A_s g-A^(-2)g^2,
    A_s=omega kappa't.                                          (24)

By (1), (17), and A_s=O(b),

    ||P_Ku||_2
       <=F+C eta^(-1)F+C(1+C_0)eta^(-1)K^(-2/3)F.

Combining with (23) gives the explicit estimate

    ||u||_(H^2)
       <=C eta^(-1)[K^(2/3)+1+(1+C_0)K^(-2/3)]F.                (25)

Only in this regularity step does C_0 enter. It cannot be replaced
silently by a frequency-dependent constant.

There is also no surjectivity gap. Here is a direct variational argument
for the unweighted P_K. Its exact form is

    B(u,v)=integral omega^(-2)A u_t conjugate(v_t)
                 +A^(-1)u_s conjugate(v_s)-K^2 A u conjugate(v).

For v=u, -Im B is the right side of (5) with g=0. It controls
T+S+K^2V. Formula (13), now with a=kappa_min K^2, shows that
T+K^2V>=c K^(4/3)||u||_2^2 for every b>0. The negative terms
of Re B are at most C T+C K^2||u||_2^2, while its tangential
term controls ||u_s||_2^2. Choose a fixed sufficiently small c_L>0
and put epsilon_L=c_L K^(-2/3). Then

    Re[(i+epsilon_L)B(u,u)]
       >=c(T+K^2V)+c epsilon_L||u_s||_2^2.

The mass and negative normal terms have been absorbed using the preceding
Airy inequality. This form is coercive on periodic H^1 functions with
zero end traces, for each fixed K. Lax--Milgram with right side
(i+epsilon_L) integral A f conjugate(v) gives a unique weak solution.
The difference-quotient proof of (23), applied to h=f+K^2u, places
it in D_b. Thus P_K is bijective. For each finite K, multiplication
by the smooth e^Phi is an isomorphism of D_b, so Q is bijective too.
The norm of that multiplier is not used in (17) or (25).

## 3. Explicit Hilbert-valued normal trace

Apply the fundamental theorem of calculus to the squared L^2(ds) norm
of u_t, and average over t in (0,b). Cauchy--Schwarz gives

    ||u_t(.,0)||_2^2
       <=b^(-1)||u_t||_2^2+2||u_t||_2||u_tt||_2.                 (26)

This holds for u in H^2 by one-dimensional Hilbert-valued approximation.
Inserting (17) and (25) into (26) yields, for (16),

    ||u_t(.,0)||_2^2
       <=C eta^(-2)[1+(b^(-1)+1+C_0)K^(-4/3)]F^2.              (27)

The additional product term K^(-2/3) is bounded by one. Even a generic
H^2 trace would cost at most Cb^(-1/2), but (27) uses the separate
normal derivative estimate and avoids that unnecessary loss.

## 4. A smooth two-ended action weight and the parameter choice

Use the action coordinate x, defined by dx/ds=m(s), on a circle of
length L_a=integral m ds. The image of I is a closed connected arc.
Let d_I(x) be distance to it in that circle. It is nonnegative and
1-Lipschitz, and equals min(S_1,S_2) in shadow. Choose once a
nonnegative smooth unit-mass mollifier supported in (-1,1), periodize
it at width N^(-1), and convolve d_I to obtain d_(I,N). For all
sufficiently large K, uniformly in the action period and incidence,

    |d_(I,N)-d_I|<=C/N,
    |partial_x d_(I,N)|<=1, |partial_x^2 d_(I,N)|<=CN.

The last inequality follows by differentiating the mollifier once
against the bounded weak first derivative of d_I. Define

    Phi=(1-eta)lambda N d_(I,N)(x(s)).

The chain rule, including m_s, gives

    |Phi-(1-eta)N Gamma|<=C,
    |Phi'|<=(1-eta)lambda N m, |Phi''|<=C_0 N^2,                 (28)

with a single fixed C_0. This treats both tangencies and the point where
the actions agree without decreasing the slope allowance in (1).
For ell=dist_(boundary B)(.,I), Gamma<=lambda m_max ell. Hence
e^Phi is bounded on illumination and on ell<=2/N, and everywhere

    e^Phi<=C exp(N Gamma_*).                                    (29)

Under similarity, integral kappa^(2/3)ds scales by a^(1/3). The
minimum of the two shadow actions is at most half their sum, which
is no greater than the entire action period. This proves the claimed
explicit bound Gamma_*.

Choose once

    0<c_b<=min(b_0,1,[8(1+C_*)]^(-1)),
    eta=eta_K=A_0 log(K)/N, b=b_K=c_b eta_K.                     (30)

For any fixed A_0>0, choose K_0 large so eta_K<=1/2 and
A_0 log(K)>=2C_err/lambda. These conditions then hold for all
K>=K_0 after increasing K_0 past the decreasing regime of log(K)/N.
We have C_*b<=eta/8, and (16) follows. Thus the retained CKH
term is smaller than the leading gap by O(1/log(K)). In addition,

    b^(-1)K^(-4/3)=O(K^(-1)/log(K)).

With the fixed C_0 from (28), (27) therefore gives

    ||u_t(.,0)||_2<=C eta_K^(-1)||Qu||_2.                        (31)

All constants were made width-uniform before (30) was substituted.

## 5. Complete outgoing layer at shrinking positive depth

Let q=partial_nu U. Native fact_id 51d952a7eaff5c6e, conclusion (2),
applies to exactly calC and all incidences, and gives

    ||q||_L2(boundary B)<=CK, ||q||_L1(boundary B)<=CK.            (32)

The second bound uses the uniform perimeter. Native fact_id
0cd40f0fda527b7d, proof section 3, supplies the actual outgoing
representation and its sectorial physical traces, with exactly this
normal convention:

    s_out(x)=-integral_(boundary B) (i/4)H_0^(1)(K|x-y|)q(y)ds_y.

We now quantify the complete layer at variable depth, rather than use
that fact's fixed-depth exponential constant.

For X=X(s), y anywhere on the entire source boundary, put

    r=|X-y|, h=(X-y).nu(X),
    D=r^2+2omega t h+omega^2t^2, z=sqrt(D).

Use the branch continued from positive real exterior normal distance.
Uniform strict convexity gives

    c_h r^2<=h<=C_h r^2, 0<=h<=r.                               (33)

To prove the first pair globally, h/r^2 extends continuously across
the diagonal to kappa(s)/2 by the arclength Taylor expansion. Off the
diagonal it is positive because a strictly convex supporting line
has only one contact point. Compactness of each full boundary and the
finite compact similarity family gives both constants. Thus (33)
includes every remote source point.

Exactly,

    Re D=r^2+t h-t^2/2,
    Im D=sqrt(3)(t h+t^2/2)>0.                                 (34)

For r>=t the real part is at least r^2/2, and for r<t the imaginary
part is at least sqrt(3)t^2/2. Also |D|<=(r+t)^2. The three terms
of D have arguments 0,pi/3,2pi/3 with nonnegative coefficients.
Consequently

    c(r+t)<=|z|<=r+t, 0<arg z<=pi/3, Re z>=|z|/2.               (35)

For continuation through normal arguments 0<=theta<=pi/3, replace
omega by exp(i theta); for 0<theta<=pi/3 the radicand has positive
imaginary part, and at theta=0 it is positive real. This verifies the
same exterior branch, including at y=X where z=omega t.

Divide Im D by 2Re z and use (33)--(35). Uniformly for all s,y,

    Im z is comparable to t(h+t)/(r+t),
         hence to t(r^2+t)/(r+t).                               (36)

For 0<t<=b_0<=1, split into r<=sqrt(t) and r>=sqrt(t). In the
first region r+t<=2sqrt(t) and the numerator is at least t^2.
In the second, r+t<=2r and the numerator is at least tr^2.
Thus

    Im z>=c t^(3/2) for every source point.                     (37)

The exponent is sharp as a geometric minimum. For a fixed a>0 choose
y=X(s+a sqrt(t)) in a uniform arclength chart. Then r~a sqrt(t),
h~kappa(s)a^2t/2, and direct expansion in (34) gives

    Im z=(sqrt(3)/4)(kappa(s)a+a^(-1))t^(3/2)+o(t^(3/2)),

uniformly in s and the family for fixed a. In particular
inf_y Im z is comparable to t^(3/2). At y=X alone it is c_0t,
which cannot represent the minimum over the complete source.

For the kernel derivatives actually used below,

    z_t=(omega h+omega^2t)/z,
    z_s=A (X-y).X'/z,
    |z_t|+|z_s|<=C.                                             (38)

The numerator bounds follow from h<=r, bounded A and (35).

The external Hankel input is the following precise fixed-order statement.
Uniformly on 0<=arg zeta<=pi/3 as |zeta| tends to infinity,

    H_0^(1)(zeta)=(2/(pi zeta))^(1/2)
                          exp(i(zeta-pi/4))(1+O(|zeta|^(-1))),
    (H_0^(1))'(zeta)=i(2/(pi zeta))^(1/2)
                          exp(i(zeta-pi/4))(1+O(|zeta|^(-1))).

These are DLMF 10.17.5, 10.17.11, with phase 10.17.2 and the branch
10.17.7. The published sector
-pi+delta<=arg zeta<=2pi-delta contains the required closed sector
with fixed positive delta. The current primary formulas, including
the correction to 10.17.14, were checked for this adoption.
[DLMF section 10.17](https://dlmf.nist.gov/10.17).

For clarity about the derivative remainder, write
H_0^(1)(zeta)=(2/(pi zeta))^(1/2)exp(i(zeta-pi/4))(1+R(zeta)).
At order zero, 10.17.13--15 with truncation index one give
|R(zeta)|<=exp(1/(4|zeta|))/(4|zeta|) on 0<=arg zeta<=pi/3.
They also give R=O(|zeta|^(-1)) on a slightly wider fixed sector,
for example -pi/12<=arg zeta<=5pi/12. Cauchy's derivative estimate
on disks of radius c|zeta| within that wider sector gives
R'=O(|zeta|^(-2)) on the required sector. Differentiating the
displayed exact prefactor therefore yields the stated derivative
bound, consistently with 10.17.11. Thus neither an unproved derivative
of an asymptotic error nor an angular constant approaching the edge of the
allowed asymptotic sector enters (39).

Define the complete continued layer

    s_c(s,t)=-integral_(boundary B)(i/4)H_0^(1)(Kz(s,y,t))q(y)ds_y.

For t in [theta b,(1-theta)b], with any fixed 0<theta<1/2,
K|z|>=cKb by (35). Once Kb is sufficiently large, (32), (37),
(38) and the stated Hankel bounds give

    |s_c|<=CK^(1/2)b^(-1/2)exp(-cKb^(3/2)),
    |partial_t s_c|<=CK^(3/2)b^(-1/2)exp(-cKb^(3/2)).             (39)

The integral contains the whole actual q, with its original complex phase.
No derivative bound on q, restricted-source norm or one-path selection
enters (39).

For clarity, the qualitative endpoint assertion imported from native0cd
has exactly the following scope. For each fixed K the above sectorial
layer is H^2 up to t=0 on a fixed small cylinder, satisfies P_Ks_c=0,
and has the real exterior traces. Its proof factors the local squared
distance in source arclength v as

    D(s,v,r_c)=(v-v_+(s,r_c))(v-v_-(s,r_c))c(s,v,r_c),
    v_+=i r_c+O(r_c^2), v_-=-i r_c+O(r_c^2),

where c is nonzero analytic. At r_c=omega t the roots remain in
opposite half-planes with imaginary parts +/-t/2+O(t^2), the same
labels as at real r_c>0. The logarithmic Hankel singularity reduces
to Cauchy integrals against smooth fixed-K q; differentiating these
integrals transfers derivatives to q by source integration by parts.
They have the same smooth one-sided limits for the two approaches.
This is a fixed-K smooth-density argument, not a uniform holomorphic
extension of q. Restriction to 0<t<b_K preserves its domain assertion.

With p_c=exp(iK alpha.[X+omega t nu]), this accepted trace assertion is

    (p_c+s_c)|_0=0, partial_t(p_c+s_c)|_0=omega q,
    |p_c|=exp[-c_0Kt(alpha.nu)].                                 (40)

All quantitative bounds used in the shrinking-depth construction are
(32) and (39), whose constants have been quantified independently.

## 6. Every cutoff defect on the shrinking collar

Choose fixed smooth normal base functions zeta_*,eta_(1,*) equal to
one near 0, zero near 1, with derivatives supported in
[theta,1-theta], where theta in (0,1/2) is fixed. Set

    zeta_b(t)=zeta_*(t/b), eta_(1,b)(t)=eta_(1,*)(t/b),
    eta_(0,K)(t)=eta_base(Kt),

where eta_base is one near zero and zero for its argument>=2.
The first two have derivative costs b^(-1),b^(-2), and the third
has costs K,K^2. Let chi_N be zero on illumination and on shadow
ell<=1/N, one on shadow ell>=2/N, with derivatives of orders 1,2
bounded by CN,CN^2. It can be formed as chi_base(N ell). Since
chi_base is constant on each side of its transition, it is smooth
at tangency and the midpoint of the distance function. Its transition
is the union of two arclength intervals of total length O(1/N).

For sufficiently large K, 2/K<theta b_K. The base cutoffs are all
one near the lower end, and every normal cutoff vanishes near the
upper end. Define

    eta_cut=(1-chi_N)eta_(0,K)+chi_N eta_(1,b),
    U_c=zeta_b s_c+eta_cut p_c.

By (40), U_c belongs to D_b and partial_t U_c|_0=omega q.
Both s_c and p_c solve P_Kv=0 where t>0. Its exact residual is

    f_K=P_KU_c=[P_K,zeta_b]s_c+[P_K,eta_cut]p_c.                  (41)

For every scalar cutoff h the complete commutator is

    [P_K,h]v=-omega^(-2)[2h_t v_t+(h_tt+A^(-1)A_t h_t)v]
                  -2A^(-2)h_s v_s-A^(-2)h_ss v
                  +A^(-3)A_s h_s v,
    A_t=omega kappa, A_s=omega kappa't.                          (42)

There is no mixed second derivative in P_K. Consequently no term
chi_N' eta_(1,b)' is missing. The tangential derivatives of eta_cut
are chi_N'(eta_(1,b)-eta_(0,K)) and chi_N'' times that difference;
the normal derivatives are (1-chi_N)eta_(0,K)^(a)+chi_N eta_(1,b)^(a).
The following four classes therefore exhaust (41).

**Layer cutoff.** Its normal support has length O(b), and (39) with
(29), the b^(-1),b^(-2) derivatives, and a volume factor b^(1/2) gives

    ||e^Phi[P_K,zeta_b]s_c||_2
       <=C(K^(3/2)b^(-1)+K^(1/2)b^(-2))
                                  exp[-cKb^(3/2)+Gamma_*N].    (43)

The A_t h_t term costs no more since b<=1.

**Illuminated/tangency normal cutoff.** Normal derivatives of eta_(0,K)
have support of length O(K^(-1)). Where 1-chi_N is nonzero, the point
is illuminated or ell<=2/N, and e^Phi is uniformly bounded by (28).
For Kt<=2, (40) bounds |p_c| even in illumination. Exactly
partial_t p_c=iK omega(alpha.nu)p_c and
partial_s p_c=iK A(alpha.X')p_c, so the necessary first derivatives
cost at most CK. All terms in this class are pointwise O(K^2).
Their weighted L^2 norm is at most

    CK^(3/2).                                                   (44)

**Tangential glancing cutoffs.** Both strips lie in shadow with
1/N<=ell<=2/N, where |p_c|<=1 and e^Phi<=C. The complete pointwise
cost in (42) is C(NK+N^2+bN); the last is the curvature-derivative
term. The supporting volume is O(b/N). Thus this class is bounded by

    Cb^(1/2)(K N^(1/2)+N^(3/2)).                                (45)

**Shadow normal cutoff.** Its derivative support has t>=theta b
and chi_N is supported where ell>=1/N. To quantify the incident
decay, let v in [0,pi] be normal angle measured from one tangency.
Then alpha.nu=sin v. Since ds=dv/kappa,
ell<=kappa_min^(-1)min(v,pi-v), and
sin v>=(2/pi)min(v,pi-v). Hence alpha.nu>=c ell on all shadow.
Together with Gamma<=lambda m_max ell, (28) and (40) give

    e^Phi|p_c|<=C exp[-(cKb-CN)ell].

Once cKb>=2CN this is at most C exp(-c'Kb/N) on the support.
The pointwise derivative cost is C(Kb^(-1)+b^(-2)), including A_t,
and the volume contributes b^(1/2). The resulting bound is

    C(Kb^(-1/2)+b^(-3/2))exp(-c'Kb/N).                           (46)

Substitute (30) only now. The relevant scales are

    Kb^(3/2)=(c_b A_0)^(3/2)K^(1/2)[log(K)]^(3/2),
    Kb/N=c_b A_0 K^(1/3)log(K),
    Kb=c_b A_0 K^(2/3)log(K).                                    (47)

The first exceeds Gamma_*N plus any fixed multiple of log(K),
and the second exceeds any fixed multiple of log(K). All b^(-1)
and b^(-2) factors in (43),(46) are polynomially bounded in K.
Those two residual classes therefore decay faster than any prescribed
negative power of K. Formula (45) is O(K sqrt(log(K))) and is
bounded by CK^(3/2) for large K. The largest remaining estimate is
(44). Thus

    F_K=||e^Phi f_K||_2<=CK^(3/2).                               (48)

This is the actual complete residual, with both tangencies, all sources,
all scalar cutoff derivatives and the original incident coefficient one.

## 7. The exact-action conclusions

First let e in D_(b_K) and r=P_Ke be arbitrary. Put u=e^Phi e,
so Qu=e^Phi r. Since Phi has no t dependence, (31) gives

    ||e^Phi partial_t e|_0||_2<=C eta_K^(-1)||e^Phi r||_2.

From (28) and 0<=Gamma<=Gamma_* we have the two distinct comparisons

    e^Phi<=C e^(N Gamma),
    e^(N Gamma-Phi)<=C e^(eta_K N Gamma)
                                      <=C K^(A_0 Gamma_*).      (49)

Use the first only on the bulk residual and the second on the
boundary trace. Division by K and
eta_K^(-1)/K=K^(-2/3)/(A_0 log(K)) give exactly (R).
The factor omega^(-1) has modulus one. Bijectivity was proved in
section 2, so this also proves the existence assertion for every r.

Next apply (31) to u=e^Phi U_c in (41). Its derivative at zero
is e^Phi omega q. By (48),

    ||e^Phi q||_2^2<=C eta_K^(-2)K^3,
    integral e^(2(1-eta_K)N Gamma)|w|^2 ds
                                      <=C eta_K^(-2)K.          (50)

The bounded smoothing error in (28) was used in the second line.
Multiply by at most K^(2A_0 Gamma_*) to change to the full action.
Since eta_K^(-2)=K^(2/3)/(A_0^2[log(K)]^2), this proves (A).

All constants and the threshold depend only on the stated compact family,
the fixed cutoff/mollifier choices and A_0. Tangencies were handled
through arclength and normal angle with uniform curvature bounds.
Rotations, translations and all incidences preserve those bounds;
translations change the physical incident phase but none of its moduli.
The proof never renormalized that phase or the outgoing solution.

## 8. Parameter ledger, exact consumer and limits of the result

The order is fixed family, then geometric constants and fixed cutoffs,
then c_b and A_0, and finally a single sufficiently large K_0. The
fixed mollifier and geometric bounds determine C_0 before K_0 is chosen.
All assertions hold for every K>=K_0. The following table records the
limiting checks.

| Requirement | Quantified check |
| --- | --- |
| Positive action margin | eta_K=A_0 log(K)/N, 0<eta_K<=1/2 |
| Geometric loss in (12) | C_*b_K<=eta_K/8 by the fixed c_b |
| Retained C_err KH | eta_K N=A_0 log(K)>=2C_err/lambda |
| Weight regularity | (28) with one fixed C_0, independent of width |
| Differential H^2 constant | (18)--(23), uniform for 0<b<=b_0 |
| Trace correction | b_K^(-1)K^(-4/3)=O(K^(-1)/log(K)) |
| Illumination support inside collar | Kb_K tends to infinity |
| Hankel large argument | K|z|>=cKb_K on cutoff support |
| Complete-layer decay over action | Kb_K^(3/2)/N tends to infinity |
| Shadow normal-cutoff decay | Kb_K/N=c_bA_0N log(K) |
| Final weight conversion | exp(eta_K N Gamma)<=K^(A_0 Gamma_*) |

The named downstream interface is precisely this one: a future
complete-source construction must produce an error e_K in the
two-ended Dirichlet domain on this same collar and bound the full bulk
defect in the norm

    [integral_0^(b_K) integral_(boundary B)
          exp(2N Gamma(s))|P_Ke_K(s,t)|^2 ds dt]^(1/2).           (51)

If (51)<=C_M K^(-M), the full-action normalized-current error is at most

    C_M K^(-M-2/3+A_0 Gamma_*)/log(K).                           (52)

A nonzero boundary mismatch must first be lifted: if v_K has the same
two end traces as the error, apply (R) to e_K-v_K and include
P_Kv_K in the residual, together with v_K's current trace. No lifting
estimate or missing weighted defect is asserted here. All physical
cutoff and interface defects must be part of (51).

An unweighted algebraic remainder does not imply (51) on a fixed
positive-action arc: its multiplier exp(N Gamma) is exponential.
Even (52) is an absolute L^2 error. To infer a norm-relative estimate
requires a lower bound for the weighted leading norm on the set in
question; to infer a minimum real-phase Gram bound requires lower
control in every real phase direction. None is obtained by (A) or (R).

The endpoint being reached is the prescribed curvature action. There
is no eta=0 coercive inverse assertion: every energy estimate here uses
the positive eta_K and compares weights only afterward. Accepted
fact_id4a6b18fc73ef4082 B gives a lower bound c_Z(log K)^2 for
the least eigenvalue of the complete N^4-scaled pressure at the critical
parameter, and superpolynomial lower bounds at fixed supercritical
parameters. These are compatibility checks only, not proof premises.
In particular the critical assertion is not a matching logarithmic
upper bound. A polynomial upper bound at the curvature action is
consistent with these statements. Near a tangency Gamma/ell tends to lambda kappa_g^(2/3),
so this theorem does not increase the first-pole slope. No endpoint
finite profile, shadow lower bound, signed supercritical comparison,
all-weight positivity or fixed-single-plane-wave uniqueness follows.

## 9. References, grounding and evidence status

- Native0cd40f0fda527b7d: only the exact complete outgoing representation,
  fixed-K sectorial H^2 membership and physical traces in proof section 3
  are imported. Its small-gamma estimate and fixed-width constants do
  not prove the new theorem.
- Native51d952a7eaff5c6e: only conclusion (2), the uniform actual normalized
  current L^2 bound, is imported. Its cap lower bound is unused.
- NIST DLMF Chapter 9, equations 9.2.1 and 9.7.5 and section 9.9(i):
  exact imported statements appear in section 1.3; the Dirichlet Airy
  inequality itself is proved there by the ground-state identity.
- NIST DLMF Chapter 10, equations 10.17.2, 10.17.5, 10.17.7,
  10.17.11 and 10.17.13--15: exact fixed-order asymptotic and derivative
  statements, sector, branch and uniform remainder use appear in section 5.
  The current primary pages, including the displayed correction to the
  complex remainder formula, were read this round.

The source author's recorded targeted search_arxiv_theorems query for
the complex-sector Hankel bound returned 2207.04685 Lemma 3.2 and less
direct hits. None is a proof input here. This adoption rechecked the
exact cited DLMF pages directly; no broad search or mathematical
computation was repeated. DLMF has no arXiv identifier. Structured
references record both the source provenance and this primary-source
check, without manufacturing an arXiv citation.

This entire new theorem remains an author proof attempt pending an
authorized native gate. No fact has been written and no theorem of
general planar uniqueness is claimed. The first unpaid downstream
mathematical input is an actual complete-source construction satisfying
(51), followed by the separate lower/phase estimates needed by its
intended consumer. The present assignment ends at this bounded result.

## intuition
Approach the first Airy action slope with eta=A_0 log(K)/K^(1/3) and collar width proportional to eta. A width-uniform arbitrary-forcing energy, differential H^2 and normal-trace argument yields the inverse-to-current estimate; the complete actual outgoing layer and every cutoff defect yield the actual coefficient-one-plane upper bound. Exact-action weight conversion costs only a fixed polynomial.
