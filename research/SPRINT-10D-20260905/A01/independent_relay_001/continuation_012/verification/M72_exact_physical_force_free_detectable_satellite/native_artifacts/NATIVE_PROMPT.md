Run_id: 20260909T055544Z_8eeec7a37aa0. Statement: # Scoped statement submitted for later root review

Fix the original k>0, d in S^2, and coefficient-one incident wave exp(ikx·d). For a component C of a smooth sound-soft configuration with physical total field U and normal nu directed into the exterior, define

F_C=-(1/2)integral_boundary(C)|partial_nu U|^2 nu,

Tau_C,o=-(1/2)integral_boundary(C)(x-o) cross nu |partial_nu U|^2.

There is a fixed radius a>0 such that D=B_a(0) has the following property. Beyond every prescribed distance there is a compact upstream interval [t_-,t_+] and constants epsilon_*,c,C>0 such that for every 0<epsilon<epsilon_* there is t_epsilon in (t_-,t_+) with:

- D_epsilon=D union B_epsilon(-t_epsilon d) has two separated analytic spherical components and connected exterior.
- The exact original physical field for D_epsilon has F_satellite=0 and Tau_satellite,o=0 for every o.
- With one common far-field normalization, c epsilon <= ||f_(D_epsilon)-f_D||_(L^2(S^2)) <= C epsilon.

All parameters and small-radius thresholds are selected in the order k,d; a; a fixed remote interval; epsilon; an exact zero t_epsilon. No uniform threshold over intervals tending to infinity is asserted.

Supporting complete result: for every nonempty original admissible D, including multiple components, its total normalized force satisfies F_D=k^2 integral_(S^2)(d-theta)|f_D(theta)|^2 and F_D·d>0. This sign does not hold separately on each component. See momentum_identity/PROOF.md for its full independent author derivation.

The satellite theorem is a counterexample to a proposed physical component-force obstruction. It is not an equal-data counterexample and is not the original uniqueness theorem. The exact original target appears in full at the end of blueprint.md. No native verification or original completion is asserted.
. Proof:
# Exact physical force-free satellites with strictly unequal full data

RH_MODE=RETHLAS_ONLY. History visibility: the same supported lead, its own frozen first pass, and the explicitly supplied complete retained comparisons. Required model/effort: gpt-6-astra / ultra; effective backend UNVERIFIED. This is a complete author derivation of a scoped physical countertest, not a native verification or a solution of the original A/B alternatives.

Throughout, the original real k>0 and real unit vector d are fixed. Every incident field in the construction is exactly p(x)=exp(ik x·d), with coefficient one. We use s(r theta)=exp(ikr)f(theta)/r+O(r^-2) for all obstacles. Multiplying every far field by any other common nonzero normalization factor preserves all equality and inequality claims here.

## Definitions and dependencies

For a complex Helmholtz field V define the real symmetric tensor

T_ij[V]=Re(partial_i V conjugate(partial_j V))
        -(1/2)(|grad V|^2-k^2|V|^2)delta_ij.

If C is one smooth component of an obstacle and nu points from C into the physical exterior, define its normalized radiation-force vector and torque by

F_C[V]=-integral_boundary(C) T[V]nu
      =-(1/2)integral_boundary(C)|partial_nu V|^2 nu,

Tau_C,o[V]=-integral_boundary(C)(x-o) cross (T[V]nu).

The second force expression uses the homogeneous Dirichlet condition. These definitions fix all signs; multiplying both by a fixed physical normalization does not affect their zeros. The field used for a component is the total field of the complete obstacle configuration, including all multiple scattering.

We use these classical facts in their stated scope:

1. Exterior Dirichlet uniqueness: an outgoing solution of (Delta+k^2)v=0 on a connected exterior of a bounded smooth obstacle, with zero Dirichlet trace on the complete boundary, is zero. More generally, zero far field makes an outgoing solution zero outside an enclosing ball (Rellich), and interior unique continuation makes it zero on any connected homogeneous continuation domain. This imposes no interior-eigenvalue exclusion. Green's imaginary flux identity proves the zero-far-field step for homogeneous Dirichlet data.
2. Solutions of the constant-coefficient Helmholtz equation are real analytic on their open domains. Smooth boundary data on a smooth boundary give local smoothness up to that original boundary. No extension through an obstacle is asserted.
3. Outgoing exterior solutions have smooth far fields. Along a fixed radial ray their expansion s(r theta)=e^(ikr)f(theta)/r+R(r,theta) has R=O(r^-2) and partial_r R=O(r^-2). On fixed angular charts the corresponding finite derivative estimates hold. These follow, for example, by taking the far-field expansion of the exact outgoing Green representation on a fixed enclosing sphere.
4. For Phi_k(x,y)=e^(ik|x-y|)/(4pi|x-y|) and a compact smooth boundary Gamma with normal from the interior, the single and double potentials have traces gamma^± S=S and gamma^± D=±I/2+K. The normal derivatives satisfy partial_nu^± S=mp I/2+K', and the double-layer normal derivative is continuous across Gamma. On such a boundary S and K map H^s to H^(s+1) for nonnegative integer s and are compact on C(Gamma). Off-diagonal kernels between separated boundary components are smooth.

For dependency 4 the checked primary source is Pedro Serranho, A Hybrid Method for Inverse Obstacle Scattering Problems, Göttingen dissertation (2007), paper_id=Serranho-2007-dissertation, theorem_id=Theorems 2.9--2.13 and Remark 2.14, arXiv id=not identified, https://d-nb.info/988952734/34. The source's local layer definitions, statements, and the proofs present on printed pp.16 and 21--25 were read; some jump proofs there refer to earlier literature and are not represented as reconstructed in that source. The local classical facts just stated are the imported dependencies. Its connected-boundary setting suffices for the background sphere eventually used below; the componentwise argument in Lemma 2 also supplies the stated wider solvability. Local copies are in the new reference root's public_sources directory.

The complete retained M66_PROOF.md, Lemmas 2--5, was read before adapting its exact small-ball construction. All parts needed for the new force theorem, including uniformity as the center moves on a fixed compact set, are reproduced below. Neither the retained verdict nor any pending check is a premise.

The separate complete momentum_identity packet derives the whole-obstacle identity

F_D[U_D]=k^2 integral_(S^2)(d-theta)|f_D(theta)|^2 dS_theta,

and hence F_D·d>0 for nonempty D. This identity motivates the attempted route but is not needed to prove the satellite theorem below. In particular, it is not assumed for individual components with their multiply scattered local illumination.

# Lemma 1. What a closed physical zero boundary actually implies

## statement

For every smooth Helmholtz field V, div T[V]=0. If a bounded smooth open set E has its whole closure in a source-free domain of V and V=0 on boundary(E), then

integral_boundary(E)|partial_nu V|^2 nu=0,

integral_boundary(E)(x-o) cross nu |partial_nu V|^2=0

for every o in R^3. This requires the whole enclosed solid to be source free.

## proof

Differentiate the definition. The Hessian-gradient terms in partial_j T_ij cancel the derivative of |grad V|^2/2, leaving

partial_j T_ij=Re(partial_i V conjugate(Delta V+k^2 V))=0.

Because T is symmetric, div((x-o) cross T)=0 as well: differentiating x-o contributes a contraction of an antisymmetric tensor with T, which is zero. Apply the divergence theorem on E. Its smooth zero trace implies every tangential derivative is zero, so grad V=(partial_nu V)nu and Tnu=(1/2)|partial_nu V|^2 nu. This proves both identities.

A surface lying in the physical exterior while enclosing an original obstacle does not satisfy the hypothesis about the whole solid. An enclosing sphere then carries the nonzero total force flux. No extension of this lemma to such a surface is used.

# Lemma 2. Exact background Green function and its nonzero far field

## statement

Let D be any original admissible obstacle. On its connected exterior G there is an outgoing Dirichlet Green function

G_D(x,y)=Phi_k(x,y)+H_D(x,y).

For any compact set K contained in G, H_D is jointly smooth on a neighborhood of K×K. The far field G_D^infinity(theta,y) is jointly smooth for theta in S^2 and y near K, and is not identically zero in theta for any y in G.

## proof

For nonempty D let Gamma be its boundary, fix eta>0, and set B=I/2+K_k-i eta S_k on C(Gamma). The compact mapping facts make B Fredholm of index zero. If B phi=0, the smoothing identity successively puts phi in every Sobolev space, so phi is smooth. The outgoing combined potential v=(D_k-i eta S_k)phi has zero exterior Dirichlet trace and hence is zero on G. The jump relations give

v^-=-phi,  partial_nu v^-=-i eta phi.

Green's identity summed over the components of D gives

i eta integral_Gamma |phi|^2
 = integral_D (|grad v^-|^2-k^2|v^-|^2).

Its imaginary part forces phi=0. A compact smooth manifold has finitely many components (take a finite cover by connected coordinate neighborhoods), so this summation needs no unstated boundary connectedness. Therefore B has a bounded inverse.

Define phi_y=B^(-1)[-Phi_k(.,y)|Gamma] and H_D(.,y)=(D_k-i eta S_k)phi_y. This solves the boundary problem exactly. For y in a compact exterior neighborhood, the boundary data and all their y derivatives are uniformly smooth and bounded. The bounded inverse, followed by the smoothing identity if needed, gives uniform bounds for the density. The observation kernels and their x derivatives are smooth off Gamma. Differentiating the representation proves joint smoothness of H_D on a slightly enlarged K×K, without requiring K to be a ball. The far-field kernels are smooth in theta and y, which proves the asserted joint smoothness of G_D^infinity.

If its far field were zero for some y, Rellich and unique continuation would make G_D(.,y) zero on G minus {y}. This domain is connected: any path in G can be detoured around a sufficiently small ball about y lying in G. But near y,

G_D(x,y)=1/(4pi|x-y|)+O(1),

contradicting zero. For empty D all statements follow directly from Phi_k. This empty-background case is used only to estimate the scattering of one small nonempty sphere in Lemma 5.

# Lemma 3. Uniform exact small-ball expansion

## statement

Fix an admissible background D, its physical field U, and a compact K contained in G_D. For all sufficiently small epsilon>0, uniformly for centers z in K, the added-ball configuration

D_(epsilon,z)=D union B_epsilon(z)

is admissible and has its exact original physical field represented by

U_(epsilon,z)(x)=U(x)-epsilon integral_(S^2)
 G_D(x,z+epsilon eta) mu_(epsilon,z)(eta) dS_eta.

Writing U0=U(z), g=grad U(z), beta=ik+4pi H_D(z,z), one has

mu_(epsilon,z)=U0+epsilon(3g·omega-beta U0)+O_(H^s)(epsilon^2)

for any fixed sufficiently large integer s. On every fixed compact set of scaled points |y|>1,

U_(epsilon,z)(z+epsilon y)
 = U0 A(y)+epsilon[(g·y)C(y)-beta U0 A(y)]
   +O_(C^1_y)(epsilon^2),                         (1)

where A=1-|y|^-1 and C=1-|y|^-3. All remainders are uniform for z in K. The exact solution and the scaled field are continuous in z for fixed sufficiently small epsilon.

The full far-field change is

f_(epsilon,z)-f_D
 =-4pi epsilon U(z)G_D^infinity(.,z)+O_(C^m)(epsilon^2)        (2)

uniformly on K for every fixed nonnegative integer m. If U has no zeros on K, there are uniform c,C>0 such that

c epsilon <= ||f_(epsilon,z)-f_D||_(L^2(S^2)) <= C epsilon.   (3)

## proof

On the unit sphere, let S_t be the boundary integral operator with kernel e^(it|omega-eta|)/(4pi|omega-eta|), and M mu=(4pi)^(-1)integral mu. The Newton kernel's spherical harmonic expansion gives

S_0 Y_l=Y_l/(2l+1),

mathcal S_0 Y_l(r omega)=r^(-l-1)Y_l(omega)/(2l+1), r>1.

Thus S_0:H^s(S^2) to H^(s+1)(S^2) is an isomorphism for the usual spectral Sobolev norms.

Taylor's formula, with q=|omega-eta|, gives

e^(itq)/(4pi q)=1/(4pi q)+it/(4pi)+t^2 q F(tq)

with F entire and bounded with its derivatives on the compact ranges used. The remainder kernel and its first weak tangential derivative in omega are O(t^2), since |grad_omega q|<=1 almost everywhere. Hence its operator is O(t^2) from L^2 to H^1. The kernel is zonal, so the operator commutes with rotations. Commute each product of rotation derivatives onto the input; the equivalent rotation-field Sobolev norms give

S_t=S_0+itM+O_(H^s to H^(s+1))(t^2).              (4)

This is an operator norm estimate for the full operator, not a truncation.

Choose a compact neighborhood K' of K with positive distance from the original boundary. Lemma 2 bounds every needed derivative of H_D on K'×K'. The exact zero-boundary equation on the added sphere is

(S_(k epsilon)+epsilon R_(epsilon,z))mu_(epsilon,z)
 = U(z+epsilon omega),

R_(epsilon,z)mu(omega)
 =integral H_D(z+epsilon omega,z+epsilon eta)mu(eta)dS_eta.

For fixed s>=6, uniform Taylor estimates and (4) give

S_(k epsilon)+epsilon R_(epsilon,z)
 =S_0+epsilon beta M+O_(H^s to H^(s+1))(epsilon^2),

U(z+epsilon omega)=U0+epsilon g·omega+O_(H^(s+1))(epsilon^2).

The first perturbation has norm O(epsilon), uniformly in z. A norm-convergent Neumann series after multiplication by S_0^(-1) gives an exact inverse for all sufficiently small epsilon, uniformly on K. Substituting the claimed density expansion, using S_0 1=1 and S_0(g·omega)=(g·omega)/3, leaves an O(epsilon^2) residual; the bounded inverse gives the stated density remainder. Kernel continuity and inverse continuity also prove dependence on z.

The representation has zero trace on the original boundary, solves Helmholtz outside both obstacles, is exactly zero on the new boundary by its exact operator equation, and has only outgoing scattered additions. Exterior Dirichlet uniqueness identifies it with the physical field. The extra sphere is smooth and separated from D. Its sufficiently small closed ball lies in G_D; removing it leaves the exterior connected by detouring paths on a slightly larger concentric sphere still in G_D. These assertions hold uniformly for centers in K.

For fixed scaled |y|>1, the free layer with the displayed density is

U0/r+epsilon(g·y)/r^3-epsilon beta U0/r+ik epsilon U0
 +O_(C^1_y)(epsilon^2).

All observation kernels and first y derivatives are uniformly smooth at a fixed positive scaled distance from the sphere. The regular Green contribution is

4pi epsilon H_D(z,z)U0+O_(C^1_y)(epsilon^2).

Subtract these terms from U(z+epsilon y)=U0+epsilon g·y+O_(C^1_y)(epsilon^2) to obtain (1). This derivation deliberately does not require a boundary-normal derivative remainder on a shrinking, high-curvature boundary.

Taking the far field of the exact representation, and using the smooth source dependence in Lemma 2, gives (2). If U has no zero on compact K, |U(z)| has a positive minimum. By Lemma 2 the continuous function z -> ||G_D^infinity(.,z)||_(L^2) is positive everywhere on K, hence has a positive minimum. The leading coefficient in (2) thus has a uniform positive lower bound. Triangle and reverse-triangle inequalities prove (3), after reducing epsilon. The constants are not uniform over changing K, approaching-boundary centers, or varying backgrounds.

# Lemma 4. Force transfer to a small physical sphere

## statement

Under Lemma 3, the normalized force on the added component, in the exact total field of D_(epsilon,z), is

F_(epsilon,z)=-4pi epsilon Re(conjugate(U(z))grad U(z))+O(epsilon^2)
             =-2pi epsilon grad |U(z)|^2+O(epsilon^2),       (5)

uniformly for z in K. This exact force is continuous in z. The torque about z is exactly zero at every center and radius; if the force is zero, the torque is zero about every origin.

## proof

Fix any r>1, for example r=2. Lemma 1 applied to the physical annulus between the added boundary and the sphere |x-z|=epsilon r gives

F_(epsilon,z)=-integral_(|x-z|=epsilon r) T[U_(epsilon,z)]omega dS_x.

There is no original obstacle in this annulus once epsilon is sufficiently small. In (1), put

P=grad_y A=omega/r^2,

Q=grad_y[(g·y)C]=(1-r^-3)g+3r^-3(g·omega)omega.

The physical gradient is

grad_x U_(epsilon,z)=epsilon^-1 U0 P+Q-beta U0 P+O(epsilon),

uniformly on this sphere. The leading gradient stress is of order epsilon^-2 and rotationally radial, with angle-independent coefficient, so its vector flux integrates to zero. The order epsilon^-1 cross term involving -beta U0 P is also radial with angle-independent coefficient and has zero vector integral.

Let a=Re(conjugate(U0)g). For the remaining order epsilon^-1 cross term, write Q_a=(1-r^-3)a+3r^-3(a·omega)omega. Its stress matrix is

P tensor Q_a+Q_a tensor P-(P·Q_a)I.

Since P=omega/r^2, contraction with omega cancels the first and third terms, leaving Q_a/r^2. Multiplication by area epsilon^2 r^2 dS_omega and the force sign therefore gives the order epsilon force

-epsilon integral_(S^2) Q_a dS_omega
=-epsilon[4pi(1-r^-3)a+3r^-3(4pi/3)a]
=-4pi epsilon a.

Here integral omega_i omega_j=(4pi/3)delta_ij. The k^2|U|^2 part of the tensor is O(1) before area scaling and contributes O(epsilon^2). The O(epsilon) physical gradient remainder multiplied by the leading O(epsilon^-1) gradient contributes O(1) to the tensor and hence O(epsilon^2) to its integrated flux. All remaining products have the same or smaller bound. This proves (5) and its uniformity. The smooth-surface flux formula and Lemma 3 give continuity in z without needing a boundary trace limit.

On the actual sound-soft sphere, Tnu=(1/2)|partial_nu U|^2 nu and x-z=epsilon nu. Their cross product is pointwise zero. Thus Tau_z=0 exactly, not merely to leading order. Since Tau_o=Tau_z+(z-o) cross F, it vanishes for every o whenever F=0.

# Lemma 5. A physical background with alternating upstream intensity gradients

## statement

For each original fixed k,d there is a radius a>0 such that the background D=B_a(0) has b=f_D(-d) nonzero. For this fixed background, the function

I(t)=|U_D(-td)|^2

has derivative of strictly opposite signs at the endpoints of arbitrarily remote compact intervals [t_-,t_+]. On all sufficiently remote such intervals, |U_D(-td)|>=1/2.

## proof

Apply the exact sphere operator construction with empty background, center zero, and radius a. Here U=p, H=0 and mu_a=1+O_(H^s)(a). Taking its far field directly gives

f_(B_a)(theta)=-(a/(4pi)) integral_(S^2)
 e^(-ik a theta·eta)mu_a(eta)dS_eta=-a+O_(C^0)(a^2).

For all sufficiently small positive a the error is smaller than a/2, so in particular b=f_(B_a)(-d) is nonzero. Fix such an a once and for all; there is no limiting zero obstacle in the final construction.

Along x=-td, the original incident field is e^(-ikt), and the radial outgoing expansion is

U_D(-td)=e^(-ikt)+b e^(ikt)/t+O(t^-2).

The remainder has first t derivative O(t^-2). Thus

I(t)=1+(2/t)Re(b e^(2ikt))+O(t^-2),

I'(t)=-(4k/t)Im(b e^(2ikt))+O(t^-2).                (6)

Write b=|b|e^(i phi). Choose

t_-=(pi/2-phi+2pi n)/(2k),
t_+=(3pi/2-phi+2pi n)/(2k).

For sufficiently large positive integers n these lie beyond the background and any prescribed distance. At t_- the leading derivative is -4k|b|/t_-, and at t_+ it is +4k|b|/t_+. The O(t^-2) remainders cannot change their signs once n is sufficiently large. The outgoing field tends to zero uniformly along this tail, so |U_D(-td)|>=1/2 on the whole selected interval. Fix the interval before selecting any satellite radius.

## Failure diagnosis and attempted repair

The original route under test was: a whole source-free closed zero boundary has zero force by Lemma 1; perhaps every nonempty component under the prescribed physical plane wave must instead have nonzero force, as the complete obstacle does. The theorem below gives actual admissible physical configurations falsifying that component assertion. Its field is not an alternate standing-wave illumination. The partial standing-wave interference in (6) is produced by exact outgoing scattering of the original plane wave.

Adding all three torque equations does not repair the proposed obstruction: the same exact countertest has all torques zero. This does not say that all local stress moments vanish, or that the full boundary Cauchy data agree.

A dilation identity also supplies no immediate contradiction. If a nonzero Helmholtz field V is regular on a bounded smooth E and vanishes on its boundary, then

(1/2)integral_boundary(E)((x-o)·nu)|partial_nu V|^2
 = integral_E trace(T[V])
 = k^2 integral_E |V|^2 > 0.                         (7)

Indeed div(T[V](x-o))=trace(T[V]) and trace(T)=-(1/2)|grad V|^2+(3/2)k^2|V|^2; the interior Dirichlet Green identity gives integral|grad V|^2=k^2 integral|V|^2. Thus dilation contributes a positive interior energy, not another zero resultant. This is compatible with the putative bounded nodal solid and does not impose the original plane-wave condition. No star-shapedness is silently added to turn it into a contradiction.

The first false implication in this force route is therefore the claim that a physical component must have nonzero force (even with torque appended). The still-open first arrow for the additive-component subcase remains: for every admissible D and nonempty smooth E with closure(E) contained in G_D and D union E admissible, must U_D|boundary(E)=0 be impossible? No answer to that arrow is inferred from force balance. This is an explicitly limited subcase of the full original pair problem; arbitrary unequal pairs have not been reduced to it. The general difference region may be irregular, disconnected, nonnested and have arbitrary spectral multiplicity.

# Theorem. Exact force-free, torque-free, detectable components for the original plane wave

## statement

Fix the original k>0 and d in S^2. There exists a fixed nonempty sound-soft ball D=B_a(0) such that the following holds. Beyond every prescribed distance one can choose a compact interval [t_-,t_+] on the upstream axis and constants epsilon_*,c,C>0 for which, for every 0<epsilon<epsilon_*, there is t_epsilon in (t_-,t_+) such that:

1. D_epsilon=D union B_epsilon(-t_epsilon d) is an admissible obstacle with two separated analytic spherical boundary components and connected exterior.
2. Its exact coefficient-one p_d physical solution has zero normalized force on the satellite, F_satellite[U_(D_epsilon)]=0, and zero satellite torque about every origin.
3. Its full complex far field differs from that of D, with

   c epsilon <= ||f_(D_epsilon)-f_D||_(L^2(S^2)) <= C epsilon.

The constants are chosen for the fixed background and fixed interval. There is no claim of a single uniform radius bound valid as the interval tends to infinity. This theorem gives neither original alternative A nor original alternative B.

## proof

Choose and fix the background and any sufficiently remote interval from Lemma 5. Put K={-td:t in [t_-,t_+]}, a compact subset of G_D on which |U_D|>=1/2. Lemmas 3 and 4 apply uniformly there.

Every rotation R in SO(3) with Rd=d preserves both the background ball and each coaxial satellite ball, and p_d(Rx)=p_d(x). Exterior uniqueness consequently gives U_(epsilon,-td)(Rx)=U_(epsilon,-td)(x). The stress transforms as T(Rx)=R T(x)R^T, and changing variables on the satellite boundary shows that its exact force is fixed by every such R. The only vectors fixed by all rotations about d are scalar multiples of d. Therefore

F_(epsilon,-td)=h_epsilon(t)d

exactly, with h_epsilon continuous by Lemma 4.

The chain rule gives d·grad |U_D|^2(-td)=-I'(t). Formula (5) thus yields

h_epsilon(t)=2pi epsilon I'(t)+O(epsilon^2)

uniformly on the selected interval. Its endpoint leading coefficients are nonzero and have opposite signs by Lemma 5. After reducing epsilon_*, the uniformly bounded remainder is smaller than half the smaller of the absolute endpoint leading values, for every 0<epsilon<epsilon_*. Hence h_epsilon(t_-)<0 and h_epsilon(t_+)>0. The intermediate value theorem gives a point t_epsilon in the open interval with h_epsilon(t_epsilon)=0. Axial symmetry upgrades this scalar zero to the full vector zero. No zero of an approximate force is substituted for the exact force.

Lemma 3 proves all physical boundary, radiation and admissibility conditions uniformly along K. Lemma 4 gives all-origin torque zero at this center. Finally |U_D|>=1/2 on K and the nonzero Green far field in Lemma 2 give the uniform two-sided estimate (3), which holds at the selected center as well. Thus the exact force-free satellite is still detected by the exact full complex data. This completes the scoped proof.

## Reproduction and verification boundary

The central existence proof is analytic: uniform inversion of an exact infinite-dimensional boundary operator, a signed first-order force estimate with a controlled remainder, symmetry, and the intermediate value theorem. It is not a finite-mode or floating-point certificate. The accompanying Fraction script checks the spherical polynomial stress integration used in Lemma 4; it does not certify the PDE estimates or the original theorem.

No native proof verifier is invoked here. The current input reserves fresh verification to root and prohibits duplicating M69/M70/M71. The author has not identified a gap within this scoped derivation, but that is not independent certification. There is no complete proof or counterexample for the original A/B alternatives and no blueprint_verified.md.


# Complete accompanying file: check_force_algebra.py

```python
"""Exact sphere-moment checks for PROOF.md Lemma 4, using stdlib only.

This checks a finite polynomial calculation, not the PDE remainder,
force-free existence theorem, or original inverse problem.
Run from the isolated generation workspace with the permitted interpreter.
"""
from fractions import Fraction as F
import json

ZERO = (0, 0, 0)

def const(c):
    return {ZERO: F(c)} if c else {}

def add(*terms):
    ans = {}
    for term in terms:
        for power, value in term.items():
            ans[power] = ans.get(power, F(0)) + value
    return {p: c for p, c in ans.items() if c}

def scale(c, term):
    return {p: F(c) * v for p, v in term.items() if c * v}

def mul(a, b):
    ans = {}
    for p, c in a.items():
        for q, e in b.items():
            power = tuple(x + y for x, y in zip(p, q))
            ans[power] = ans.get(power, F(0)) + c * e
    return {p: c for p, c in ans.items() if c}

def dot(a, b):
    return add(*(mul(x, y) for x, y in zip(a, b)))

def double_factorial(n):
    ans = 1
    while n > 0:
        ans *= n
        n -= 2
    return ans

def mean(poly):
    """Integral over S^2 divided by 4*pi, using exact monomial moments."""
    ans = F(0)
    for power, coefficient in poly.items():
        if any(p % 2 for p in power):
            continue
        numerator = 1
        for p in power:
            numerator *= double_factorial(p - 1)
        ans += coefficient * F(numerator, double_factorial(sum(power) + 1))
    return ans

omega = [{tuple(1 if i == j else 0 for i in range(3)): F(1)} for j in range(3)]

def cross_stress_flux(P, Q):
    pn, qn, pq = dot(P, omega), dot(Q, omega), dot(P, Q)
    return [add(mul(P[i], qn), mul(Q[i], pn), scale(-1, mul(pq, omega[i])))
            for i in range(3)]

records = []
for r in [F(5, 4), F(3, 2), F(2), F(3), F(7, 2)]:
    P = [scale(1 / r**2, w) for w in omega]
    # Leading and beta cross terms are multiples of this radial tensor.
    radial = cross_stress_flux(P, P)
    assert [mean(x) for x in radial] == [F(0)] * 3
    for axis in range(3):
        a = [const(1 if i == axis else 0) for i in range(3)]
        an = dot(a, omega)
        Q = [add(scale(1 - 1 / r**3, a[i]),
                 scale(3 / r**3, mul(an, omega[i]))) for i in range(3)]
        flux = cross_stress_flux(P, Q)
        normalized = [r**2 * mean(x) for x in flux]
        expected = [F(1 if i == axis else 0) for i in range(3)]
        assert normalized == expected
        # Minus area scaling gives force/(4*pi*epsilon) = -a.
        force_coefficient = [-v for v in normalized]
        assert force_coefficient == [-v for v in expected]
        records.append({"r": str(r), "axis": axis,
                        "force_over_4pi_epsilon": list(map(str, force_coefficient))})

# Boundary torque of any scalar radial traction is identically zero.
for i, j in [(0, 1), (1, 2), (2, 0)]:
    assert add(mul(omega[i], omega[j]), scale(-1, mul(omega[j], omega[i]))) == {}

print(json.dumps({"status": "PASS", "arithmetic": "fractions.Fraction",
                  "force_checks": len(records), "radial_flux_checks": 5,
                  "torque_checks": 3, "records": records,
                  "scope": "Exact spherical polynomial algebra only; no PDE or original-goal certificate."},
                 indent=2))

```


# Fresh complete verification boundary

Verify the ENTIRE supplied statement and complete proof independently. Check exact coefficient-one fixed k,d plane-wave radiation and all-boundary conditions; combined-layer inverse with no forbidden eigenfrequency exclusion; full untruncated sphere-operator estimates and center-uniform inverse on a fixed compact set; scaled C1 remainder and exact stress transfer; force sign and coefficient; nonzero backscatter; endpoint phases; exact-force continuity and axial symmetry yielding an exact zero of ALL THREE vector components for each sufficiently small fixed epsilon; torque about every origin; and the strictly positive uniform L2 far-field lower bound at the moving selected center. Reconstruct the supplied classical source dependencies as needed. The complete-obstacle momentum identity in the motivation is not a premise of the force-free satellite theorem. No prior author review, M66 verdict, M69/M70/M71 verdict, arithmetic PASS or subprocess exit is a premise. The full proof reproduces the required exact M66 operator construction. This is an exact actual-obstacle countertest to a proposed nonzero individual-component force bridge, NOT an original same-far-field counterpair and NOT unrestricted uniqueness. Preserve the dependence of constants on the FIXED background and FIXED compact interval; no remote-interval uniformity or arbitrary-background zero full vector is claimed.


Use AGENTS.md to verify the above proof for the statement.