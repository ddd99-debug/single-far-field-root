# Whole-row inversion and a derivative-free complete first-row identity

Status: UNVERIFIED author derivation, round10. The only verified input is
native fact 9186596065d1c965, read with its complete proof this round.
The fixed-shift and background advice in the operator/MAIN_10 notes was
seen before this derivation. This is not a fresh nonauthor reconstruction.
All coefficients below are ORDINARY Taylor coefficients. No factorial
rescaling, actual-germ existence or physical source realization is used.

## 1. Definitions and the exact finite row

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha)>0, D=a_2-eta a_1<0 and b=-8D/(kappa^3 zeta)>0.
Let theta=kappa s, L=kappa^2(partial_theta^2+1/4),
mu(x)^2=1/4+b(x+1)(x+2), T_j=kappa^2(partial_theta^2+mu(j)^2).
Fix a true leading resonance n in 3N, m=mu(n) in N, and write
A=A_+ exp(im theta)+A_- exp(-im theta), with independent complex A_+,A_-.
Set lambda=-kappa^2 b(n+1)(n+2), J_n=k^2+lambda,
g=g_2-g_1, Delta_d=d_2-d_1 and Q_n=(n+4)(n+5).
Primes in this section mean s derivatives. The accepted full row is

  T_(n+3) B=F_0 A+C_n[g'' A+2g'A'-4J_n gA/(n+1)],
  C_n=2n(n+4)/(kappa eta zeta(n+3)).                    (R1)

The accepted background is

  t_1=-kappa lambda n(3n+5)/(8(n+1)(n+2)),
  Z=kappa^2 lambda n[-6k^2+2kappa^2(n^2+6n-7)-3lambda(n+7)]
      /(128(n+1)(n+2)Q_n),
  R_0=-n Delta_d+(a_1+eta a_2/2)t_1-eta zeta Z
       +3kappa lambda n a_1(3n+13)/(16Q_n),
  F_0=-8Q_n R_0/(eta kappa zeta(n+3)).

All quartic and seventh coefficients remain. The sixth coefficients
make no contribution because their sole possible term multiplies
V_(n+1)=0, as proved in the predecessor.

## 2. Fixed ORDER shift, entire Fourier row, and finite exceptions

An order shift R is distinct from an angular Fourier shift q. For
sigma in {+1,-1}, the exact eigenvalue identity is

  T_(n+R)|_(sigma m+q)/kappa^2
    =bR(2n+R+3)-2sigma m q-q^2.                         (R2)

Assume here that true leading resonance orders tend to infinity. If
sqrt(b)=a/c in lowest positive integer terms, then

  (2cm-a(2n+3))(2cm+a(2n+3))=c^2-a^2.

For a!=c the fixed nonzero integer has only finitely many factor pairs,
giving finitely many n. For a=c, lowest terms give a=c=1 and the
identity would force 2m=2n+3, impossible. Thus sqrt(b) is irrational.
This elementary argument is already part of the old resonance mechanism;
no novelty or unconditional irrationality is asserted.

Fix R!=0 and delta_R=dist(R sqrt(b),Z)>0. For sufficiently large
true resonant n, with n+R>=0,

  mu(n+R)-m=bR(2n+R+3)/(mu(n+R)+m) -> R sqrt(b).

It follows that dist(mu(n+R),Z)>=delta_R/2 and
mu(n+R)>=sqrt(b)n/2. For EVERY ell in Z,

  |mu(n+R)^2-ell^2|
   =|mu(n+R)-|ell|| (mu(n+R)+|ell|)
   >=delta_R sqrt(b)n/4.

Therefore the entire row is invertible and

  ||T_(n+R)^(-1)||<=4/(kappa^2 delta_R sqrt(b)n).         (R3)

This holds in L2(T,dtheta/(2pi)), every identical Fourier Sobolev
space, and every identical weighted Fourier l1 or l2 norm, because
the multiplier is diagonal. No finite-support assumption is involved.

At R=0 the kernel is exactly span{exp(im theta),exp(-im theta)}.
If Pi_n is its orthogonal Fourier projection and G_n the reduced
inverse, compatibility is Pi_n F=0, the solution is G_n F+Pi_n B,
and ||G_n||=1/(kappa^2(2m-1)). For every finite exceptional target row,
use its ACTUAL kernel and nonzero multiplier minimum. There are no
zero-mode divisions. In the finite-resonance case all rows are finite
exceptions; no infinite asymptotic is invoked. Constants in (R3)
depend on fixed R,b,kappa. Growing R and their true kernels are not
controlled by the fixed-R constant.

## 3. Exact cancellation of the apparent quadratic background

Write K=(k/kappa)^2. Direct substitution and polynomial division give

  t_1=kappa^3 b(3n^2+5n)/8,
  Z=-kappa^6 b/128 [3bn^2+(3b+2)n-18b-6
                  +((144b-6K)n+360b+120)/Q_n],
  3kappa lambda n a_1(3n+13)/(16Q_n)
    =-3kappa^3 b a_1/16
          [3n^2-5n+30-(144n+600)/Q_n].                  (R4)

For a check without a computation, multiplying the second bracket by
Q_n produces
3bn^4+(30b+2)n^3+(69b+12)n^2+(42b-14-6K)n;
the last bracket produces 3n^4+22n^3+45n^2+26n. These are exactly
the substituted numerators. Since
a_1+eta a_2/2=3a_1/2-eta kappa^3 zeta b/16, the a_1 quadratic
terms cancel pairwise, and the remaining b^2 quadratic terms cancel
between that product and -eta zeta Z. The exact result is

  R_0=n R_1+R_c+R_rem(n),
  R_1=-Delta_d+15kappa^3 b a_1/8
                    +eta zeta kappa^6 b(1-b)/64,
  R_c=-45kappa^3 b a_1/8
                    -3eta zeta kappa^6 b(3b+1)/64,
  R_rem(n)=[3kappa^3 b a_1(144n+600)/16
        +eta zeta kappa^6 b((144b-6K)n+360b+120)/128]/Q_n. (R5)

In particular R_0=O(n), F_0=O(n^2). At the two input frequencies,
T_(n+3) has eigenvalue 6kappa^2 b(n+3), so define

  beta_n=F_0/[6kappa^2 b(n+3)]
        =-4Q_n R_0/[3eta kappa^3 zeta b(n+3)^2].

Then beta_n/n tends to

  beta=4Delta_d/(3eta kappa^3 zeta b)
                  -5a_1/(2eta zeta)-kappa^3(1-b)/48.     (R6)

The diagonal term need not be nonzero and must be added to the mean
part of the g forcing. For the exact round9 walls Delta_d=0 and
g=epsilon cos(r theta); their mean g_0 is zero. No wall is dropped.

## 4. The full g term is a multiplier plus a resolvent correction

The differentiated g terms in (R1) can be combined BEFORE estimating.
Using LA=lambda A, multiplication and the Leibniz rule give

  T_(n+3)(gA)=g''A+2g'A'+6kappa^2 b(n+3)gA.

Consequently, with the positive scalar

  Omega_n=2kappa^2 b(n+5)+4k^2/(n+1)>0,

one has the exact identity

  g''A+2g'A'-4J_n gA/(n+1)=T_(n+3)(gA)-Omega_n gA.      (R7)

This is an identity for the complete product gA, including both input
phases and all Fourier coefficients. Let Pi be the full periodic-kernel
projection of T_(n+3), and G its reduced inverse. Since Pi A=0,
applying Pi to (R1) proves the EXACT compatibility condition

                         Pi(gA)=0.                     (R8)

Indeed C_n and Omega_n are nonzero. When (R8) holds, ALL solutions
of the first row are

  B=beta_n A+C_n[gA-Omega_n G(gA)]+B_ker,
  B_ker in ker T_(n+3).                                 (R9)

Without assuming compatibility in advance, replace gA in the first
term of the bracket by (I-Pi)gA, impose (R8) separately, and keep
B_ker. This retains every finite exception and every zero denominator.
Later equations may constrain B_ker; (R9) does not make it free in a
full formal or actual solution. Formula (R9) concerns the actual B
in V_(n+3)=A P_3+B H_(n+3) with the predecessor's fixed convention.

For the large true resonance rows of section 2 with fixed R=3, Pi=0.
Since Omega_n=O(n), (R3) yields

  ||B||_2 <= C n(1+||g||_infinity)||A||_2,
  ||B||_(A_tau) <= C n(1+G_0(tau))||A||_(A_tau),         (R10)

where ||f||_(A_tau)^2=sum exp(2tau|ell|)|f_hat(ell)|^2 and
G_0(tau)=sum_q exp(tau|q|)|g_hat(q)|. The weighted estimate follows
from the triangle inequality |ell|<=|ell-q|+|q| and convolution;
the L2 estimate follows directly from bounded multiplication by g.
No G_1 or G_2 angular derivative norm is needed. Original smooth g
justifies (R7) classically; (R9) also defines its distributional extension
when only the stated multiplication norms are finite. For finite
exceptional rows the bound applies to B-B_ker with its actual reduced
inverse and with (R8) imposed.

## 5. A full demodulated-profile limit, including the background

For the single input A=exp(i sigma m theta), sigma=+1 or -1, and large
true resonant n, write B/n=exp(i sigma m theta) b_(n,sigma)(theta).
This is an algebraic re-expression of ordinary B, not a new Taylor norm.
The exact multiplier on g_hat(q) in this profile is

  a_(n,sigma)(q)=2(n+4)/(kappa eta zeta(n+3))
       [1-(2b(n+5)+4K/(n+1))
                    /(6b(n+3)-2sigma m q-q^2)].          (R11)

The denominator is the entire-row eigenvalue divided by kappa^2.
(R3) makes a_(n,sigma)(q) uniformly bounded in BOTH n and q for all
large true resonance rows: its numerator outside 1 is O(n), while
the denominator's absolute value is >=c n. This improves the separate
derivative-term estimate. For each fixed q,

  a_(n,sigma)(q) -> a_sigma(q)
   =2/(kappa eta zeta)*(4b-2sigma q sqrt(b))
                           /(6b-2sigma q sqrt(b)).       (R12)

Neither denominator nor numerator vanishes because sqrt(b) is irrational.
For every tau>=0 with G_0(tau)<infinity, bounded convergence of the
absolutely summable Fourier series now gives

  b_(n,sigma) -> beta+sum_q a_sigma(q)g_hat(q)exp(iq theta)

in weighted Fourier l1 of width tau, and hence uniformly on every
smaller closed theta strip. The same assertion holds in weighted l2
if g belongs to that space, by dominated summation of squares. No rate
uniform in arbitrary g is asserted. The constant Fourier coefficient
in the limit is beta+4g_hat(0)/(3kappa eta zeta); it may cancel.
Every nonzero fixed Fourier coefficient of g remains nonzero in this
single-input limiting profile.

For a full A_+ exp(im theta)+A_- exp(-im theta), use the sum of these
two exact response profiles. Coincident actual output frequencies are
added by that formula. No reality condition on A_+,A_- and no
independent physical realizability of either channel is assumed.

## 6. What this pays in the synthesis problem

The complete first resonant row, including its background, has a
derivative-free O(n) transfer estimate and an explicit limiting profile.
The zero-kernel compatibility is the simple multiplication constraint
(R8). These are stronger first-row controls than estimating g'',g'
separately. They do not bound the growing ORDER shifts in subsequent
rows, or replace the correlated polynomial recurrence by independent
loads. The actual contribution is rho^(n+3)B sin((n+3)phi), so its
bound relative to the leading rho^n coefficient still costs n rho^3.
Neither compactness nor actual divergence follows from this upper bound.
The remaining complement/kernel elimination is treated separately with
the full flattened PDE. This calculation is not added to the frozen
round9 formal theorem submitted, if released, in this round.

There is also a direct interface with the exact finite-support walls,
without assuming arithmetic infinitude. If g=epsilon cos(r theta) and
mu'(x)>=r/3+delta for x>=n, then on the full support of gA and A,
|ell|<=m+r<mu(n+3), and

  kappa^2(mu(n+3)^2-ell^2)>=3kappa^2 delta mu(n+3).

Thus (R8) holds automatically and (R9), with every outside-support
kernel retained, gives the same derivative-free O(n) bound on B-B_ker.
For a normalized cone seed B_ker=0 is the stated normalization after
zero forcing has been checked. This restricted-support estimate is
uniform in all allowed n for fixed delta and geometry; it makes no
unconditional whole-row assertion for finite resonance families.
