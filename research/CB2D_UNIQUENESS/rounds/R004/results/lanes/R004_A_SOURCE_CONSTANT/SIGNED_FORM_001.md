# R004 A: the actual offset as a signed Hardy pairing

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. The original source and illumination
are fixed. This record derives consequences of the candidate actual-offset
identity; the independent loop reconstruction is recorded separately.

## Statement and dependencies

Let lambda_t=(ik/2)e^(-it), mu_t=(ik/2)e^(it), and e_t(X)=lambda_t z+mu_t w.
Let F be the full original far field. Define

    f_X(t)=F(t) exp(e_t(X)),
    g_X(t)=conjugate(F(t)) exp(-e_t(X)).

The normalized entire source primitive T0 has the removable-diagonal formula

    T0(X)=(1/(4pi^2)) integral integral F(t)conjugate(F(s))
             i cot((t-s)/2) [exp(e_t(X)-e_s(X))-1] dt ds.

Assume the actual loop computation gives

    K=T0-C(F),  C(F)=sum_(m != 0) sign(m)|F_m|^2.          (A1)

Then, with symmetric principal value only in the equivalent formula below,

    K(X)=(1/(4pi^2)) PV integral integral
               i cot((t-s)/2) f_X(t)g_X(s) dt ds
        =-sum_(m != 0) sign(m) (f_X)_m (g_X)_(-m).       (A2)

All series converge normally for X in compact complex field sets. This is
a consequence of the already fixed K, not a new freely chosen constant.

## Direct Fourier proof and signs

For integer m>0, the cosine part of cot(t/2)e^(imt) is odd over a symmetric
period, while

    (1/(2pi)) integral cot(t/2) sin(mt) dt=1.

One proof of the last equality uses
sin(mt)/sin(t/2)=2 sum_(j=1)^m cos((j-1/2)t), multiplies by cos(t/2), and
integrates: only j=1 supplies a nonzero mean, equal to one. For m<0 the
answer changes sign, and for m=0 the symmetric principal value is zero.
Consequently

    (1/(2pi)) PV integral i cot(t/2)e^(imt)dt=-sign(m).

For trigonometric polynomials f,g, integrate first in the relative angle
t-s. Orthogonality retains exactly indices m and -m, proving (A2).
For smooth f,g the Fourier coefficients decay faster than every power.
The symmetric principal value kernel is also controlled directly by
subtracting f(s): [f(t)-f(s)]cot((t-s)/2) is bounded by a constant times
the C1 norm. Thus trigonometric approximations in C1 justify the limit.
For X in a fixed compact subset of C2, every t derivative of f_X,g_X is
uniformly bounded, so the Fourier series and products converge normally.

At X=0 the signed pairing equals -C(F). Subtracting its value at zero
inside the integral yields precisely T0; therefore (A1) implies (A2).
The T0 formula itself is an ordinary integral: the displayed difference
vanishes to first order in t-s. No principal value is needed for T0.

## Coordinate covariance using the same original data

For a real physical point a, put z_a=a1+i a2 and w_a=conjugate(z_a).
Then e_t(a)=ik theta_t dot a is imaginary, so g_a=conjugate(f_a). Hence

    K(a)=-sum_(m != 0) sign(m) |(F exp(ik theta dot a))_m|^2.   (A3)

For arbitrary complex X the identity remains bilinear, not Hermitian.
The factors multiplying F are just the exact coordinate translation in
the original Herglotz formula; no new physical incidence is solved.

More generally the entire scalar on the right of (A2) has translation
covariance: replacing F(t),conjugate(F(t)) by the pair f_A(t),g_A(t)
and evaluating at X gives the original K(A+X). For real A these two new
angular functions are conjugates, and the origin offset is the signed
energy in (A3). For a rigid rotation the two Fourier sectors transform
diagonally and the pairing has scalar covariance.

## Exact common-component information and the unpaid step

H(X)=(f_X)_0 and H#(X)=(g_X)_0. Thus on a common component H=H#=0,
the zero Fourier coefficients vanish. The condition K=0 says exactly

    sum_(m>0) (f_X)_m(g_X)_(-m)
       =sum_(m<0) (f_X)_m(g_X)_(-m).                    (A4)

At a physical point this is equality of two nonnegative Fourier energies.
It is compatible algebraically with both energies being positive. At an
off-diagonal point even that positivity is absent. The actual source
conditions have not been shown to make either side strictly larger.

The equality dK=alpha(H,H#) proves constancy on each connected common
zero component, but (A2)-(A4) do not exclude value zero or establish
inaccessibility by the same actual S. The first unpaid implication is:
the original fixed-plane boundary/source relation and the actual S
prevent the signed balance (A4) on every reachable common component.
No independent source-specific argument for that implication is claimed.

## Scope and reproducibility

This formula neither bounds actual arrival integers nor treats positive
mass mixed ends. It does not prove corner-tail exclusion, N2, X2, or CB2D.
Reproduce the elementary cotangent Fourier coefficient, the removable
diagonal subtraction, and the physical conjugation in (A3); audit (A1)
against the original deck integral before treating the form as actual K.
