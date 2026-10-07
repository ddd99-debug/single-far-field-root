# Independent derivation of the native all-parameter example

Reviewer: azimuthal_audit, 2026-09-09. This checks the additional example in the
observed native `JET_TOPOLOGY_ATTACK.md`, SHA
`02bc8afeeec905ca96ffb0d9e24c772af38ee840b1e43605e1106dc926248896`.
It is a mathematical review, not a new native verification request or verdict.

## Exact claim checked

For each fixed k>0, select one real L2-normalized spherical harmonic Y_l of
degree l, for each l>=1. Define

    W_l(z) = (4 pi i^l)^(-1) integral_(S2) exp(i k z dot omega) Y_l(omega) dOmega,
    v(z)   = sum_(l>=1) exp(sqrt(l)) W_l(z),
    V(t,z) = sum_(l>=1) exp(sqrt(l)-l t^2) W_l(z),
    J(t,z) = t^2 V(t,z).

The dot product in the exponential is complex bilinear. The norm used for
complex compact sets is the ordinary Hermitian Euclidean norm. Distribution
pairings are complex linear. Then:

1. V and J are jointly holomorphic on all C x C^3 and solve the spatial
   Helmholtz equation (Delta_z+k^2)u=0.
2. Every real-parameter J(t,.) is distribution-Herglotz; for t!=0 its unique
   density is smooth. At t=0 it is zero.
3. J(0)=partial_t J(0)=0, partial_t^2 J(0)=2v, and v is not
   distribution-Herglotz.
4. On no real neighborhood of zero do the unnormalized representing
   distributions of J satisfy one common bound C ||phi||_(C^M), for any finite
   constants C and M.
5. For arbitrary fixed distribution-Herglotz U0=E_k mu0 and p=E_k mu_p, the
   entire path

       I_end(t,z)=(1-t)U0(z)+t p(z)+t^2(1-t)V(t,z)

   is distribution-Herglotz at every real t, has second coefficient v at zero,
   has exact endpoint I_end(1)=p, and still has no common finite-order bound for
   its unnormalized representing distributions near zero. Its correction is
   smooth-density for real t!=0. The full density need not be smooth when the
   chosen mu0 or mu_p is a distribution rather than a smooth function.

The quantifier in item 2 concerns real parameters only. No distribution-valued
holomorphy is assumed or concluded.

## 1. A whole-series estimate on every parameter compact

Orthogonality to polynomials of degree below l permits subtraction of the first
l exponential Taylor terms in the defining integral. Since ||Y_l||_L1<=sqrt(4pi),
for |z|<=R one has exactly

    |W_l(z)| <= (4pi)^(-1/2) sum_(n>=l) (kR)^n/n!
              <= (4pi)^(-1/2) exp(kR) (kR)^l/l!.

This uses no Bessel asymptotic and includes complex z. On |t|<=T,

    |exp(sqrt(l)-l t^2)| <= exp(sqrt(l)+l T^2)
                         <= exp((1+T^2)l),   l>=1.

Consequently the complete series is dominated by a constant times

    sum_(l>=1) (kR exp(1+T^2))^l/l!,

which converges for every finite R,T. Thus the sums converge normally on every
compact of C x C^3. Their holomorphic summands imply joint holomorphy; Cauchy
estimates on larger compact sets justify every fixed parameter and spatial
derivative. Each W_l solves Helmholtz by differentiation under its compact
sphere integral, so the sums solve it as well. The same argument proves
holomorphy into the compact-open space of entire spatial functions.

This estimate also verifies the native Lemma 4.1 for arbitrary subexponential
coefficients a_lm: its condition with eta=1 suffices for all complex compact
sets, and the extra multiplicity 2l+1 is harmless. For smooth density at a
specific nonzero real t, one instead uses that condition with eta=t^2/2.

## 2. Smooth real-parameter densities and harmonic control

For a degree-l spherical harmonic f, the addition formula yields

    ||f||_infinity <= sqrt((2l+1)/(4pi)) ||f||_2.

Let X_1,X_2,X_3 be rotation vector fields. They preserve degree l and satisfy
sum_j ||X_j f||_2^2=l(l+1)||f||_2^2. A word of q rotations therefore has L2
norm at most [l(l+1)]^(q/2)||f||_2. Applying the addition bound to that word and
using finitely many charts, where rotations span the tangent spaces, gives

    ||Y_l||_(C^M) <= C_M (1+l)^(M+1/2).

Thus any coefficient sequence decreasing faster than every power of l gives a
smooth sphere function by uniform convergence of all derivative series.

For real t!=0, the density

    rho_t = sum_(l>=1) exp(sqrt(l)-l t^2)/(4 pi i^l) Y_l

is smooth: once l>=4/t^4, its coefficient magnitude is at most
(4pi)^(-1)exp(-l t^2/2). Its integral against exp(i k z dot omega) is V(t,z),
by uniform convergence of the density series and the defining identity for W_l.
Hence the density of J is mu_t=t^2 rho_t for t!=0; mu_0=0 represents J(0).

These bounds are for each fixed nonzero real t. They contain no uniform
distribution-seminorm bound as t approaches zero, nor is one needed for joint
holomorphy in the much weaker local field topology.

## 3. Exact coefficient recovery rules out a distribution at the second jet

Let H_l be the homogeneous harmonic polynomial whose restriction to S2 is Y_l.
For a sphere distribution mu, continuity and differentiation of the smooth test
function give

    H_l(partial_z) E_k mu(0) = (ik)^l <mu,Y_l>.

For W_n, direct differentiation of its defining integral instead gives

    H_l(partial_z) W_n(0)
      = (ik)^l/(4pi i^n) integral_(S2) Y_l Y_n
      = (ik)^l/(4pi i^l) delta_ln.

The real basis is relevant here: no conjugation ambiguity is hidden in the
orthogonality relation. Normal convergence and Cauchy estimates from Section 1
permit this derivative on the complete series for v. If v=E_k mu, k>0 then gives

    <mu,Y_l> = exp(sqrt(l))/(4pi i^l).

Every distribution on the compact sphere has a bound C||phi||_(C^M) for some
finite M. Section 2 would imply |<mu,Y_l>|<=C C_M(1+l)^(M+1/2), contradicting
the displayed superpolynomial sequence. Therefore v and 2v are not
distribution-Herglotz. No estimate on growth of v along a particular real-space
ray is needed.

The same recovery applies to every harmonic in a real orthonormal basis, not
only the selected Y_l. If two distributions have the same field, all their
harmonic coefficients vanish after subtraction. Smooth functions have rapidly
decaying harmonic coefficients, by iterated integration by parts with the
spherical Laplacian; their harmonic expansions converge in C-infinity by the
bound in Section 2. Continuity then implies that the difference distribution is
zero. This proves uniqueness of the representing density used below.

Evenness and joint holomorphy give V(t)=v+O(t^2) in every local spatial seminorm.
Consequently J=t^2v+O(t^4), with the jets asserted in item 3. This remainder is
not called flat.

## 4. Failure of a bound for the unnormalized family

Take t_l=l^(-1/2). For all sufficiently large l it belongs to any specified
neighborhood of zero. The unique density satisfies the exact equality

    |<mu_(t_l),Y_l>| = exp(sqrt(l))/(4 pi e l).

This grows faster than C C_M(1+l)^(M+1/2), for every fixed C,M. Thus no common
finite-order distribution bound exists, even before normalization by t^2.
The test functions are allowed to vary with l when refuting a uniform norm
inequality; there is no quantifier error in this use.

As a separate direct diagnostic, this failure can even be seen with one fixed
smooth complex test function

    phi = sum_(l>=1) i^l exp(-sqrt(l)/2) Y_l.

Section 2 proves phi is smooth. For each nonzero real t, absolute convergence
justifies

    <mu_t,phi> = t^2/(4pi) sum_(l>=1) exp(sqrt(l)/2-l t^2).

All summands are positive real numbers. At t=t_l the lth summand alone is
exp(sqrt(l)/2)/(4pi e l), which diverges. This independently explains why local
analytic field dependence cannot be interpreted as weak distribution
continuity of this density family. This diagnostic is not needed to establish
the native common-bound claim and is not attributed to the M53 request.

## 5. Affine superposition and the exact coefficient-one endpoint

The endpoint-preserving formula is jointly entire because U0 and p are entire
extensions of compactly supported distributions on the real sphere. The
finite-order distribution estimate bounds them on each complex compact, and
also justifies all spatial derivatives.

For real t the representing distribution of I_end is

    (1-t)mu0+t mu_p+t^2(1-t)rho_t,

with the correction zero at t=0. The formula directly gives I_end(0)=U0,
I_end'(0)=p-U0, I_end''(0)=2v, and I_end(1)=p. Since V-v=O(t^2), its difference
from (1-t)U0+t p+t^2(1-t)v is O(t^4).

The affine density family has a fixed finite-order bound on each compact real
parameter interval: take the larger of the two finite orders for mu0 and mu_p.
If the density family of I_end had such a bound near zero, subtraction would
give one for (1-t)mu_t. At t=t_l the exact coefficient from Section 4 is
multiplied by 1-t_l, which is at least 1/2 for large l, giving the same
contradiction. The argument for the non-endpoint affine variant is identical.

Choosing p(x)=exp(i k d dot x) with density delta_d gives exactly the fixed
coefficient-one plane endpoint for every prescribed k>0 and d in S2. It gives
no obstacles, no exact scattering equality, and no continuation of a shape
solution. In particular, the actual M47 coefficient estimate is geometric,
not the subexponential hypothesis needed here to use exp(-l t^2) for smoothing
at every nonzero real parameter. The all-parameter example is not automatically
an all-parameter version of the actual M47 construction.
