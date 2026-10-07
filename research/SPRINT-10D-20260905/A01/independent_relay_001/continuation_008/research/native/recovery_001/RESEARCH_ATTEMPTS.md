# Actual original-goal research in continuation008 and its authorized recovery

RH_MODE=RETHLAS_ONLY. History-aware native lead with one bounded,
sequentially reused history-aware helper, all requested gpt-6-astra/ultra.
This document records developed attempts and their exact stopping points.
It is not an original-target proof. Complete candidate statements and proofs
are preserved separately, and actual fresh verification is indexed in
VERIFICATION_INDEX.json when both submissions have completed.

## 1. Physical scattered-modulus exclusion, tested on the original incident

The proposed exclusion was: because |p_d|=1 and s=-p_d on a sound-soft
boundary, perhaps the outgoing scattered field satisfies |s|<=1 throughout
the exterior, preventing an additional complete zero boundary if the
inequality were strict away from the original obstacle. Helmholtz has no
usable maximum-modulus principle of that form; the proposal was tested on
the actual scattering solution for a ball, retaining the prescribed k,d and
coefficient-one incidence.

The first exploratory script attempted to import numpy and failed with the
preserved ModuleNotFoundError. No package was installed. A standard-library
diagnostic then suggested that the radius3/k ball has a positive derivative
of scattered intensity at its forward boundary. That floating-point result
was used only to select an exact calculation.

At dimensionless k=1 and radius3, let t be the cosine to d. Projection of the
actual boundary normal derivative gives the complete Legendre expansion

    q(t)=sum_(n>=0) [-i i^n(2n+1)/(9 h_n(3))] P_n(t).

The exact recurrence for spherical Bessel and Hankel functions and their
Wronskian is proved in the complete packet. With b_n=-y_n(3), the initial
values satisfy 0<b_2<b_3 and b_3>1/2. The recurrence gives

    b_n > (1/2)(2/3)^(n-3)(n-2)!, n>=3.

Every omitted term of q is therefore bounded explicitly, uniformly in t.
The entire tail beginning at n=12 has total absolute bound

    T=81/1146880.

The first12 terms are exact Gaussian rational quantities after removing
exp(3i). Taylor enclosures for sine and cosine use exact Fraction arithmetic
and explicit remainders. The complete proof encloses the *full*, infinite
physical derivative by

    368889621/10^9 <= (d/dr)|s(rd)|^2 at r=3+
                  <= 369172127/10^9.

In particular it is strictly greater than1/3. Exact scaling yields >k/3
at x=(3/k)d for the already fixed k,d. Continuity then yields
|s((3/k+rho)d)|^2>1+(k/6)rho for all sufficiently small positive rho.

This is an actual counterexample to the proposed universal modulus bound.
It is not an extra zero surface: |s|>1 alone does not give s=-p_d on a
closed hypersurface. Therefore the amplitude route does not itself produce
a pair or prove uniqueness. The research continued with complete Cauchy
matching and an exact actual-obstacle kernel construction.

The original sphere_exact.py comment contained incorrectly written b_2,b_3
formulas, while its executed arithmetic was correct. The corrected-comment
sphere_exact_v2.py and both real output files are frozen. The recovery
assembled the full proof without rerunning their arithmetic. Its
amplitude_complete_v1 was retained before submission; v2 clarifies that the
derivative interval comes from the unrounded rational enclosures rather than
rounded display endpoints. V1 was never submitted. The actual fresh native
verification of v2 returned correct, with zero critical errors and zero gaps,
and reports its own independent rational replay.

## 2. Complete source reproduction and the missing normalization

For an actual obstacle D_j with q_j=partial_nu U_j and the outgoing
fundamental solution Phi_k=exp(ik|x-y|)/(4pi|x-y|), the complete layer
representation is

    S_(Gamma_j) q_j = p_d inside D_j,
    s_j = -S_(Gamma_j) q_j in its exterior.

Indeed, extend U_j by zero into D_j. Its distributional Helmholtz source is
q_j delta_(Gamma_j), and the outgoing correction to the entire p_d is
-S q_j. The full interior reproduction and the exterior physical condition
must both hold. Equality of far fields gives cancellation of the on-shell
Fourier transform of q_1 delta_(Gamma_1)-q_2 delta_(Gamma_2).

Trying to reverse just the relative nonradiating-source condition does not
recover either separate interior reproduction equation. The exact elementary
countertest q_1=q_2=0 on arbitrary distinct surfaces satisfies relative
radiation cancellation, but S_j q_j=0 differs from the everywhere nonzero
p_d. This is a countertest to the weakened source condition, not an admissible
physical pair or a counterexample to the original theorem. No conclusion
about uniqueness follows from relative radiation cancellation alone.

The unsupported step of this route is the simultaneous coefficient-one
interior reproduction for two complete boundaries. It remains explicitly
unproved, rather than silently replaced by arbitrary common incidence.

## 3. Test of incident-density regularization using exact physical obstacles

One possible exclusion would upgrade an angular point mass in the relative
far-field kernel to an L2 density by obstacle/PDE regularity. A related
source theorem begins with L2 input; it cannot supply this upgrade. An exact
construction was made to test the broader regularity claim on actual
obstacles, not an abstract analytic operator.

Take the explicit antipodally symmetric midpoint grid with N=128 and
exactly 2N^2=32768 distinct positive atoms. Precisely, use
theta_a=(a+1/2)pi/N, phi_b=(b+1/2)pi/N and weights
pi sin(theta_a)/(4N^2). The complete packet gives every node and index.
Its entire real field V is within1/100 of j(r)=sin(r)/r, together with its
radial derivative, uniformly in every direction and every0<=r<=7. These
are proved deterministic quadrature inequalities, not sampled residuals.

For c=0 and c=1/100 define

    lambda_c=mu+(ic/(4pi))dS,
    v_c=V(kx)+ic sin(k|x|)/(k|x|),
    s_c=-c exp(ik|x|)/(k|x|),
    v_c+s_c=W_c(kx)=V(kx)-c cos(k|x|)/(k|x|).

The unique exact radial roots in (pi-1/4,pi+1/4) and
(2pi-1/4,2pi+1/4) define distinct strictly nested, one-sided analytic
obstacles with connected exteriors. The total field is zero on both whole
boundaries. The only singularity of s_c is the excluded origin, and its
outgoing condition holds exactly. Its common full complex far field is
exactly -c/k. Thus c=1/100 also defeats the repair that regularity might
follow after excluding zero common scattering.

The Fourier-extension injectivity proof uses derivatives at zero,
polynomial moments, Stone-Weierstrass, and uniqueness of finite measures.
It proves that the incident cannot even locally have an L2 angular density.
All construction proofs are embedded in kernel_complete_v1, with no prior
accepted result used as a premise. The many-atom incident is an explicit
scope change for a diagnostic theorem, never a substitute for p_d.

## 4. Stronger attack: characterize every ambiguity of the constructed pair

The construction was then subjected to the stronger question: could these
same actual obstacles secretly match a single plane, or admit another
incident null direction besides the constructed one? The answer follows
from an exact full PDE kernel calculation, with no angular-space growth
assumption.

On the entire shell Omega_c between the two boundaries, W_c is negative.
Near the roots this follows from uniform radial monotonicity. On the whole
middle interval it follows from

    j(r)<-95/2688,
    |W_c-j|<3/220,
    95/2688-3/220=3209/147840>0.

The middle estimate is derived directly from the original ball-wide bound;
it is not an unjustified use of the later root-interval-only statement.
The shell is diffeomorphic to S2 times an interval, and
psi=-W_c(kx)>0 has simple zeros on its entire boundary.

For any matching total field u, the quotient w=u/psi extends smoothly to
the two boundaries. In local coordinates t=psi,

    u(z,t)=t integral_0^1 partial_t u(z,st) ds.

This justifies the boundary division. The exact identity

    div(psi^2 grad w)=0

integrated against conjugate(w) gives integral psi^2|grad w|^2=0 with no
boundary term. Hence w is constant on the connected shell. Unique
continuation then fixes the total field on the whole smaller-obstacle
exterior. Subtracting its corresponding constructed incident leaves an
entire outgoing Helmholtz solution; the full-ball flux identity and Rellich
make that solution zero.

Consequently, on the space E_k of *all* globally smooth Helmholtz solutions,

    ker(F_(1,c)-F_(2,c)) = C v_c.

On all finite angular measures this is precisely C lambda_c. The relative
map is injective on all L1 densities (therefore L2 and smooth densities).
Every coefficient-one plane wave, in every direction at this same k,
distinguishes these exact obstacles. For c=1/100 the kernel contains no
nonzero purely singular measure, so every nonzero finite plane sum also
distinguishes that pair. Nonetheless its unique mixed null measure has
nonzero atoms and nonzero common far field.

This proves exactly where the actual construction stops and why both broad
regularity and finite-dimensional-kernel arguments fail to settle the
single-plane problem. It is stronger than merely producing one auxiliary
matching vector or observing spectral simplicity: it computes the entire
relative kernel for explicit physical obstacle pairs.

The complete42,972-character candidate and request are in
kernel_complete_v1. The independent author-side shell/quotient/kernel
derivation is in positive_shell_audit_001. Actual native verification,
not that author-side review, controls the scoped acceptance status.

## 5. Supplementary exact antipodal-balance obstruction

The additional full derivation in atomic_phase_proof.md concerns any finite
plane sum plus an arbitrary L1 Herglotz correction and an outgoing field.
If the total field has constant phase alpha on an exterior open set, then
its atomic coefficients must satisfy

    a(-e)=exp(2i alpha) conjugate(a(e)).

The proof establishes uniform decay of L1-density Herglotz fields by
polynomial approximation, recovers finite exponential coefficients by an
exact raywise Cesaro mean-square calculation, and applies analytic
continuation to the phase equation. Thus no regular incident correction
and outgoing field can turn one unmatched atom into a constant-phase
total field. The constructed antipodally balanced grid passes this test.

This supplementary statement was not submitted independently and has no
native acceptance label. It does not resolve the original complex-field
case, and is not presented as new unrestricted uniqueness or as a repeat
of the initial phase/spectral deduction solving the goal.

## Current original-target boundary

No original distinct physical pair was found and no global exclusion was
proved. The exact original class is unchanged, including possible boundary
disconnectedness, crossings and contacts. Strict nesting and a positive
shell are verified features of the constructed auxiliary examples, not
assumptions imposed on the original target. The complementary endpoint
algebra and abstract scattering-operator examples were not duplicated.

First open arrow: exclude, or exactly realize, an isolated distinct
admissible same-data pair for the already prescribed coefficient-one
single plane wave.
