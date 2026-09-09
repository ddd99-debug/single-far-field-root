# Analytic parameter dependence does not close the Herglotz jet escape

Author: root, Device A, GPT-6 Astra / ultra as configured. This is a new
exploratory candidate, not an accepted original-target solution. It was
developed while the native second pass independently investigated the
global problem and incident topology. No verdict is a mathematical premise.

## 1. Complete statement

Fix k>0. Let Y_lm be an orthonormal complex spherical-harmonic basis and
Phi_lm(z) the entire extension of j_l(k|x|)Y_lm(x/|x|). Suppose

    v(z)=sum_(l>=0) sum_(m=-l)^l c_lm Phi_lm(z),
    |c_lm| <= C B^l

for fixed finite C,B>0. Let U0 and p be any two distribution-Herglotz
fields E_k mu, with the plus-sign, complex-linear convention

    E_k mu(z)=<mu(omega),exp(i k z dot omega)>.

There is a jointly holomorphic function I(epsilon,z) on

    {epsilon in C: |Im epsilon|<1} x C^3

which solves the spatial Helmholtz equation and has all these properties:

1. For every real epsilon, I(epsilon,.) is distribution-Herglotz.
   For epsilon != 0 its correction to (1-epsilon)U0+epsilon p has a
   smooth real-sphere density. At epsilon=0 this correction is zero.
2. I(0)=U0, partial_epsilon I(0)=p-U0,
   partial_epsilon^2 I(0)=2v, and I(1)=p exactly.
3. In every fixed spatial C^m norm on every fixed real compact,

    I(epsilon)=(1-epsilon)U0+epsilon p
                 +epsilon^2(1-epsilon)v + O(epsilon^4).

   The map into the space of entire functions with its compact-open
   topology is holomorphic; its restriction to real parameters is thus
   real analytic in the local smooth field topology, not merely C-infinity.
4. If v is not distribution-Herglotz, there is no representing density
   curve twice differentiable at zero in strong D'(S^2), and no uniform
   fixed finite-order bound for the densities of the normalized second
   correction. Analytic field dependence does not imply either condition.

For example v(x)=exp(i sqrt(2) x_1-x_3), k=1, satisfies the coefficient
hypothesis and is not distribution-Herglotz. The choices U0=0 and
p=exp(i x_3) therefore give an unconditional counterexample to the proposed
analytic-parameter repair of that implication. This is a counterexample
about incident-field topology, not two physical sound-soft obstacles.

At the supplied M47 auxiliary two-sphere base, replace its endpoint-
preserving polynomial incident by the above I with its exact entire v2.
On exactly the same real polynomial radial graphs, the actual full complex
far-field difference is still O(epsilon^3) in every fixed C^m observation
norm for sufficiently small real epsilon. Each such incident is
distribution-Herglotz, the incident path is analytic, and I(1)=p. This does
not establish that the graph path remains admissible at one, or that its
far-field difference vanishes exactly at any nonzero parameter.

## 2. Explicit construction and whole-series convergence

Put lambda_l=l log(l+1), including lambda_0=0, and set

    V(epsilon,z)=sum_lm exp(-epsilon^2 lambda_l)c_lm Phi_lm(z),
    I(epsilon,z)=(1-epsilon)U0(z)+epsilon p(z)
                    +epsilon^2(1-epsilon)V(epsilon,z).             (1)

The exact regular Bessel series and solid-harmonic integral formula, proved
in full in the supplied M51 packet, give on |z|<=R

    |Phi_lm(z)| <= (kR)^l / (sqrt(4pi) l!)
                      * exp(k^2 R^2/[2(2l+3)]).                   (2)

For completeness, writing H_lm(z)=r^lY_lm(z/r), those identities are

    H_lm(z)=(2l+1)!!/(4pi l!)
                 * integral_(S2) (z dot omega)^l Y_lm(omega)dOmega,
    j_l(kr)/r^l = k^l/(2l+1)!!
       * sum_(q>=0) (-k^2 z dot z/2)^q /
               [q! product_(s=1)^q(2l+2s+1)].

Cauchy-Schwarz bounds the integral by sqrt(4pi)R^l; the remaining
absolutely convergent scalar series proves (2), including the origin.

On a compact parameter set in |Im epsilon|<1, choose rho<1 bounding
|Im epsilon|. Since -Re(epsilon^2)=(Im epsilon)^2-(Re epsilon)^2,

    |exp(-epsilon^2 lambda_l)| <= exp(rho^2 l log(l+1)).            (3)

There are 2l+1 harmonics of degree l. Combining (2)-(3), the degree-l
sum is bounded by a fixed constant times

    (2l+1) (BkR)^l exp(rho^2 l log(l+1))/l!.

Stirling's lower bound, or the integral bound
log(l!)>=l log l-l+1, makes its logarithm at most

    -(1-rho^2)l log l + O(l)+O(log(l+1)).

This is summable. Thus the complete series converges normally on every
compact subset of the displayed product domain. Every summand is jointly
holomorphic. Cauchy estimates on a slightly larger compact justify all
fixed parameter and spatial derivatives, without interchanging a divergent
series. The sum is jointly holomorphic and solves Helmholtz term by term.
The same compact estimates prove holomorphy in the compact-open entire-
function topology and analyticity in each fixed local smooth seminorm.

In particular V is even in epsilon, V(0)=v, V'(0)=0, and
V(epsilon)-v=O(epsilon^2) in every such seminorm. Formula (1) proves
items 2 and 3, including the exact endpoint I(1)=p. The number one is
inside the strip, not an analytic boundary point.

## 3. Pointwise smooth densities and failure of derivative control

For each fixed nonzero real epsilon, define

    rho_epsilon(omega)=(4pi)^(-1) sum_lm i^(-l)
                exp(-epsilon^2 lambda_l)c_lm Y_lm(omega).          (4)

For each fixed derivative order q, spherical-harmonic addition and the
rotation vector fields bound each C^q norm by a fixed polynomial in l.
The exponent -epsilon^2 l log(l+1)+l log B dominates every polynomial
factor. Hence (4) and all its derivatives converge uniformly: it is a
smooth density. The plus-sign Funk-Hecke identity

    integral exp(i k z dot omega)Y_lm(omega)dOmega
                  =4pi i^l Phi_lm(z)

and compact convergence give E_k rho_epsilon=V(epsilon). Therefore
the representing distribution for I is

    (1-epsilon)mu0+epsilon mu_p
                    +epsilon^2(1-epsilon)rho_epsilon

when epsilon is real and nonzero; at zero it is mu0. This proves item 1.
No pointwise Herglotz claim is made for non-real parameters in the strip.

The full M51 Fourier proof establishes that E_k is injective, that its
image equals the tempered global Helmholtz fields, and that it is continuous
from strong D' to C-infinity_loc. If a representing distribution curve for
I were twice differentiable at zero, differentiating this continuous linear
map would represent 2v, contradicting v outside that image.

For the uniform-bound statement, near zero divide the correction by
epsilon^2(1-epsilon), giving V(epsilon). If its densities obeyed one bound
|<rho_epsilon,phi>|<=C||phi||_(C^M), the weak-star subsequence argument in
the full M51 proof gives a distribution rho representing lim V(epsilon)=v.
This is the same contradiction. Replacing the normalization by epsilon^2
only inserts a bounded factor converging to one. Thus item 4 holds.

## 4. Unconditional explicit example

Take zeta=(sqrt(2),0,i), so zeta dot zeta=1 and v(x)=exp(i zeta dot x)
solves (Delta+1)v=0. The complete Legendre expansion is

    v(x)=sum_(l>=0) (2l+1)i^l j_l(r)P_l(zeta dot theta),
    r=|x|, theta=x/r.

The Legendre differential equation, valid for the complex direction with
bilinear square one, makes r^l P_l(zeta dot x/r) a homogeneous harmonic
polynomial. Thus P_l(zeta dot theta) has only degree-l spherical harmonics.
The explicit finite Legendre polynomial formula bounds its supremum on
the real sphere by A^l for some fixed A. Its orthonormal coefficients are
bounded by sqrt(4pi)A^l, by Cauchy-Schwarz. The additional 2l+1 is absorbed
in a larger geometric constant. This verifies the hypothesis on c_lm.
The normal convergence above, or the full explicit M51 proof, justifies
the expansion on each compact.

On the negative x_3 axis, |v(0,0,-t)|=exp(t). The proved distribution
Herglotz growth bound is polynomial on real space, so this v cannot be in
that class. The example and all conclusions are therefore unconditional;
no assumption about the actual M47 v2 is used here.

## 5. Actual scattering application and its exact boundary

The complete supplied M47 proof supplies geometric regular coefficients
for v2, the actual real graph coefficients f_R,g_R, and the physical bound
for its endpoint-preserving incident

    J(epsilon)=(1-epsilon)U0+epsilon p+epsilon^2(1-epsilon)v2.

Its two outgoing far fields differ by O(epsilon^3) in every fixed C^m.
Our construction gives I-J=epsilon^2(1-epsilon)(V-v2)=O(epsilon^4) in
the C^1 norm on one fixed ball containing all the small-parameter graphs.
For each graph, the complete fixed-sphere DtN argument in M47 gives the
uniform physical estimate

    ||farfield[I]-farfield[J]||_(C^m(S2))
                          <= C_m ||I-J||_(C^1(B)).

Linearity in the incident and that estimate change each actual far field
by O(epsilon^4). The old difference is therefore still O(epsilon^3).
There is no use of a uniform density bound, which is exactly what can fail.

This is only a local auxiliary construction under varying incidence. Its
analyticity and exact incident endpoint alone say nothing about existence
of smooth graph solutions or exact equality of data up to epsilon=1. No
proof or counterexample for the original fixed-plane problem is claimed.

## 6. Mathematical source and verification boundary

The full M51 statement/proof packet is a carrying dependency for its
Fourier theorem, explicit Legendre example and complete M47 physical
argument, including the endpoint-preserving cubic incident. It must be
included with this candidate for fresh review. Its verdict is not needed
as a premise. Neither M50's physical-ray theorem nor any claim that the
actual M47 v2 is non-tempered is a premise of the statement above.

The new step is the l log(l+1) damping, whose real smoothing and complex
parameter growth remain strictly below the spatial factorial convergence
threshold. Gaussian l^2 damping would not give this normal holomorphic
convergence near imaginary epsilon; no such invalid inference is used.
