# MAIN16 — the radial phase covariance on the actual Dirichlet wall

2026-10-14. Main AUTHOR_UNVERIFIED. This is a direct comparison for the
existing N03 source calculation, not a new assignment, accepted fact,
or general N estimate. It keeps the original field and physical wall.
The cubic wall-current expansion already occurs in accepted
ccec61f8b1a236b2, proof Section7 (reopened lines1197--1248); it is not
claimed as new. The calculation below uses it to identify the precise
coefficient in N03's radial covariance and the limit of a proposed
uniform-coefficient shortcut.

## 1. Actual finite wall expansion

Use distance n into the original fluid on either wall, and its actual
parallel surface metric. Write L=partial_n^2+H(n)partial_n+Delta_n+k²,
where H=partial_n log J, and U=n Q. On a compact wall patch where the
fluid-normal conormal q0 is nonzero, put q0=A exp(i alpha), A>0. For
the outer shell wall q0=-r; for the inner shell wall q0=q. All statements
are one-sided in the actual fluid. No continuation through material is
being made.

The constant and linear powers of n in LU=0 give

 Q=q0-(H0/2)n q0
   +(n²/6)[(H0²-H1-k²)q0-Delta_Gamma q0]+O(n³).       (1)

The O(n³) remainder is a finite smooth Taylor remainder, uniformly with
the required tangential derivatives on a smaller compact patch. The
normal derivative of Delta_n applied to the zero wall trace contributes
zero to this order. All H0,H1,k² terms are real multiples of q0.

Let rho=|U|, theta=arg U on n>0, beta=grad theta, and
j0=Im(conj(q0)grad_Gamma q0)=A² grad_Gamma alpha. Taking the imaginary
part of the logarithm in (1) yields

 theta=alpha-(n²/6) Im(Delta_Gamma q0/q0)+O(n³),
 beta_n=-(n/3) Im(Delta_Gamma q0/q0)+O(n²)
       =-n div_Gamma(j0)/(3A²)+O(n²),                 (2)
 beta_T=grad_Gamma alpha+O(n),
 rho=n A-(H0/2)n² A+O(n³).                           (3)

In particular beta_n is O(n), rather than an arbitrary nonzero wall
constant. The curvature affects (1) and (3) but cancels from the leading
imaginary coefficient (2). Multiplying (2) by rho² recovers exactly the
already accepted current law J_n=-n³ div_Gamma(j0)/3+O(n⁴).

## 2. The coefficient entering the whole radial covariance

N03 uses a=rho|beta|² and the weak whole-shell radial pushforward of
c=beta.grad rho. On this patch c is an ordinary smooth expression for
n>0. Directly from (2)--(3), with the actual parallel-surface metric,

 c=n[-div_Gamma(j0)/(3A)+grad_Gamma alpha.grad_Gamma A]+O(n²)
  =(n A/3)[grad_Gamma log A.grad_Gamma alpha
                                  -Delta_Gamma alpha]+O(n²).    (4)

On a compact patch with |grad_Gamma alpha| bounded away from zero,

 a=n A|grad_Gamma alpha|²+O(n²),
 c/a -> [grad_Gamma log A.grad_Gamma alpha-Delta_Gamma alpha]
                                      /(3|grad_Gamma alpha|²).  (5)

The convergence is uniform on that patch. This is the actual coefficient
V(log rho), V=beta/|beta|², not an arbitrary free coupling. In particular
the apparent 1/n normal singularity cancels there. The full expression
has no fixed sign: the surface Laplacian and tangential amplitude
derivative are both retained. No integration over the entire wall may
be inferred by dividing through a critical q0 or critical phase gradient.

For comparison, on a regular phase band where every expression is
integrable, the covariance in the author's notation is

 D_v=theta_*[(v-h(theta))c dx],  h=P_a v.              (6)

Equation(5) provides a bounded multiplier on the stated compact patches.
It does not bound D_v for the full actual shell. In particular the
author's weak definition of D_v remains necessary at excluded critical
loci unless a separate integrability/exhaustion argument pays them.

## 3. A precise critical-phase test of uniform absorption

Suppose an ACTUAL nonzero-conormal wall point satisfies
grad_Gamma alpha=0 and Delta_Gamma alpha !=0. This is a conditional
test of an estimate, not an assertion that such a point exists for the
hypothetical pair. Along its inward normal, (1) gives beta_T=O(n²),
while beta_n=-n Delta_Gamma alpha/3+O(n²). Thus

 a=(A/9)(Delta_Gamma alpha)² n³+O(n⁴),
 c=-(A/3)Delta_Gamma alpha n+O(n²),
 c/a=-3/[Delta_Gamma alpha n²]+O(n^-1),
 c²/a=A/n+O(1).                                      (7)

Consequently a uniform bound on c/a does not follow merely from smooth
Dirichlet data and q0!=0. One would have to exclude/pay these phase
critical points. The normal-ray asymptotic is NOT a proof that c²/a
is nonintegrable in a three-dimensional neighborhood: tangential
integration can remove this apparent divergence. No global divergence
claim or physical counterpair is made.

This identifies a concrete remaining calculation: use the actual
critical phase geometry to estimate the full covariance, including
its tangential averaging and wall/nodal terms. Simply bounding the
normal coefficient on regular patches cannot supply the strict
whole-source absorption needed in N03(6.3). Accepted nonconstant
conormal phase excludes constant open patches; it does not provide
a lower bound on its tangential gradient at every point.

## 4. Source and scope accounting

The full current law used in (1)--(3) is already paid by ccec Section7;
the original source/conditional projections and forced-response identity
in N03 are still author manuscripts. Equations(4)--(7) are main advice
to be checked, not predecessors. No source was changed to the bounded
mu-weighted source, no shell mode was removed, and no outer trace or
radial term was set to zero. All critical q0 zeros, interior sheets and
the rest of both walls stay outside this LOCAL calculation and remain
in the whole equations. General N/X/CB/SC stay OPEN.
