# High-tail analysis and exact cancellation audit

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY; required gpt-6-astra/ultra, backend identity UNVERIFIED. This is the same bounded support lane. The statements below concern a necessary second-order compatibility test for the complex-dipole continuation, not the original physical inverse obstacle theorem.

## Hypotheses and dependencies

Use the definitions and full equations in RESULT.md: a,b are adjacent positive roots of j1, s=sqrt(1-mu^2), gamma_R=j1'(R), A(R)=f_R=s^2g_R and B(R)=conjugate(f_R). A is the m=0 incident-plus-outgoing component and B exp(2i phi) the m=2 outgoing component. Both solve the appropriate spherical Helmholtz equations. All first-order fields here are the exact full fields; the finite polynomials used by SECOND_ORDER_PROBE.py are diagnostics only.

The parent reports a complete first-order range certificate and an all-azimuth homogeneous-kernel certificate. Those artifacts have not been independently read or audited in this support lane. Conditional on that certificate, only the real radial selfmode described in RESULT.md survives, and that mode changes no higher self-phase row. This is a precisely identified external lane dependency, not a conclusion from the finite computations here.

## 1. An exact product identity for the forcing

Define

Z(r,mu)=Im[A(r,mu) B(r,mu)]/(1-mu^2).

Here Im means the real-valued imaginary part on real mu, extended by its real Taylor coefficients when discussing analytic continuation. Because B=s^2 times a smooth axisymmetric amplitude, Z is smooth up to both poles. At each wall AB=f_R conjugate(f_R) is real, hence

Z(a,mu)=Z(b,mu)=0,

and direct differentiation gives

Z_r(R,mu)=Im[conjugate(f_R) A'_R+f_R B'_R]/s^2.

Consequently the exact self-phase forcing in RESULT.md is

h_R(mu)=(2s/gamma_R) Z_r(R,mu).

Equivalently, set M=B-conjugate(A), with conjugation taken on real r,mu. The wall conditions imply M(a)=M(b)=0, and

h_R=(2s/gamma_R) Im[g_R M'_R],
C_R=(2s conjugate(g_R)/gamma_R) M'_R.

The first identity follows because Im[conjugate(g)A'+g conjugate(A')]=0. Thus the same normal derivative M'_R generates both the self-phase and paired forcing.

Writing L0=partial_r^2+(2/r)partial_r+r^-2 partial_mu[(1-mu^2)partial_mu]+1, the separated equations give

L0 M=4 B/[r^2(1-mu^2)].

This is an exact inhomogeneous shell equation with zero Dirichlet boundary values. It does not imply a sign for Im(g M'), since neither B nor g has a prescribed real sign or fixed complex phase. The product Z also has zero Dirichlet data; it is not a homogeneous Helmholtz solution.

## 2. The high-order denominator and a necessary analytic class

Let t_l=h_l^(1)(b)/h_l^(1)(a)=r_l+i I_l, l>=1. Algebra gives

I_l=[y_l(b)j_l(a)-j_l(b)y_l(a)]/[j_l(a)^2+y_l(a)^2].

For fixed positive a<b, the elementary fixed-argument spherical-Bessel expansions yield, as l tends to infinity,

j_l(R)=R^l/(2l+1)!! [1+O_R(1/l)],
y_l(R)=-(2l-1)!!/R^(l+1) [1+O_R(1/l)].

They follow by taking the first term of the convergent power series (for j) and of the fixed-argument expansion or exact finite Hankel polynomial (for y); the remainder is uniform for R in the fixed two-point set {a,b}. In particular,

I_l =
a^(2l+2)/[(2l-1)!!(2l+1)!!]
 [b^l/a^(l+1)-a^l/b^(l+1)] [1+O_{a,b}(1/l)]

and therefore

I_l = a (ab)^l/[(2l-1)!!(2l+1)!!] [1+O_{a,b}(1/l)].

The exponentially smaller second term can be absorbed in the error. This asymptotic is positive for all sufficiently large l; it is not a substitute for the parent's finite-mode nonresonance argument.

The exact self rows are I_l x_l=R_l=h_b,l-r_l h_a,l. If x_l are the coefficients of a smooth m=1 trace, they decay faster than every inverse power. A necessary consequence is that

E(mu):=sum_(l>=1) R_l P_l^1(mu)/s
      =-sum_(l>=1) R_l P_l'(mu)

extends to an entire function of order at most 1/2. Here “order at most 1/2” includes polynomial or zero functions. Indeed, for each fixed complex mu a standard coefficient bound from the explicit Legendre polynomial yields |P_l'(mu)|<=C l^C [C(1+|mu|)]^l; double-factorial denominator growth is proportional, up to polynomial factors, to 4^l(l!)^2. The series is then bounded by a polynomial factor times sum K^l(1+|mu|)^l/(l!)^2, hence by exp(C sqrt(1+|mu|)) with an immaterial polynomial prefactor. The same bound holds after differentiation on compact sets. Rapid decay of x_l is more than is needed for this necessary entire-function conclusion.

Thus a positive exponential-type/order-one lower bound for the actual exact E, or an infinite subsequence with |R_l/I_l| failing rapid decay, would rigorously exclude the required smooth second variation. Neither lower bound is proved here. The entire-function criterion concerns E=R/s, not h_a/s or h_b/s separately.

## 3. Why first-order type by itself is insufficient

The parent reports the formal/estimated first-order scale

G_l approximately C(-i)^l L^l/(2l-3)!!, L=b^2/a>b,

and a proved upper envelope H_l<=C16^l/l!. Even an exact scalar asymptotic for G_l would not alone prove that the quadratic expression E above has positive exponential type. Complex conjugate factors and the two radial-wall terms can cancel.

A concrete hostile algebra test is

g(mu)=exp(i L mu), f=s^2g,
A'=lambda f, B'=lambda conjugate(f), lambda real.

Then Im[conjugate(g)A'+gB']=0 identically, although g has nonzero exponential type and neither factor vanishes. These chosen normal derivatives are an algebraic test, not claimed to solve the actual radial Helmholtz equations or the two-wall outgoing problem. They refute only the inference “individual nonzero type or a selected low/high product forces a nonzero type for the complete imaginary quadratic expression.”

Likewise exp(i L mu)exp(-i L mu)=1. Selecting one low/high convolution term while ignoring the rest is insufficient for a lower bound. A valid argument must exploit the actual outgoing Dirichlet-to-Neumann symbols and first-order range relation, retain the full product, and control cancellation between the two walls.

The product identity in Section 1 suggests examining the exact normal derivatives of M or Z before splitting into Legendre convolutions. It does not yet provide a coercive sign or a lower bound.

## 4. Independent all-order raising identity

For integer m>=0 define K_m(s^m h)=s^(m+2)h''. With P_l^m=(-1)^m s^m d^mP_l/dmu^m,

K_m P_l^m=P_l^(m+2)

(with both sides zero at l=m,m+1). When both sides are expanded in the fixed m basis, one obtains

K_m P_l^m=-(l-m)(l-m-1)P_l^m
 +2(m+1) sum_(m<=j<=l-2, l-j even)(2j+1)P_j^m.

A proof for every m follows by induction from the m=0 identity. Write d=m and differentiate the fixed-order polynomial identity after dividing by (-1)^m s^m. The derivative relation

mu (d^(m+1)P_l)= (l-m)d^mP_l
 +sum_(m<=j<=l-2, l-j even)(2j+1)d^mP_j

follows by taking m derivatives of mu P_l'=l P_l+sum(2j+1)P_j. Differentiating once more expresses the extra 2mu d^(m+2)P_l term and changes the diagonal from -(l-m)(l-m-1) to -(l-m-1)(l-m-2), while the lower coefficient increases from 2(m+1) to 2(m+2). This proves the induction. One can also differentiate the m=0 identity m times and collect the product derivatives directly.

For the homogeneous azimuthal pair centered at phase exp(i phi), the lower signed sector is -m and the upper is m+2. Use the positive-order angular convention P_l^m exp(-i m phi) for the lower sector. Conjugation then has no hidden factorial factor. The normalized row coefficient is

c_(j,m)=(j-m)(j-m-1)/[(m+1)(2j+1)].

The integration kernel span(s^m,s^m mu) creates no upper field; those two coefficients are representation freedom, not additional physical homogeneous directions. None of these algebraic identities, by itself, establishes invertibility of the infinite homogeneous system: that remains the parent's separate finite-core plus tail certificate.

## Actual diagnostics

OUTPUT.json contains actual N=20,32,48 Decimal runs. OUTPUT_EXTENDED.json contains actual N=64,80 runs. The extended required real coefficients agree at the printed precision through l=48, with x_48 about -9.1594e52. The actual l=1 defect tends to zero as expected from the exact shell flux identity.

These are finite-section computations, with an artificial zero first-order tail and a truncated incident expansion in the reconstructed test field. No rigorous bound for the omitted nonlinear tail is supplied by these outputs. The growth is not promoted to an exact obstruction.

## First missing implication

For the exact first-order representative, after the separate homogeneous-kernel classification, prove that the exact self forcing has R_l/I_l not rapidly decaying along an infinite sequence (equivalently, prove a sufficiently strong necessary-class violation such as order greater than 1/2 for E).

This is the first unsupported arrow in the suggested high-tail obstruction route. A finite large coefficient, a first-order upper bound, or a formal type scale does not fill it.

## Reproducibility and sources

RESULT.md gives complete primary DLMF statements and links. SEARCH_OUTPUTS.json preserves the actual theorem searches and primary-page output. The analytic identities above are direct calculations, not imported paper conclusions. EXACT_IDENTITIES.py performs finite rational checks for m=1; the all-m argument above is algebraic and does not rely on those finite checks. The exact diagnostic code and raw stdout are in this owned directory.

