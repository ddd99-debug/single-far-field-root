Run_id: 20260909T052534Z_f52194a13078. Statement: # Distributional scattering kernels and an exact geometric countertest

RH_MODE=RETHLAS_ONLY. DEVICE=A. Required preset: gpt-6-astra / ultra;
effective backend UNVERIFIED. Author candidate, not native-verifier evidence.

Fix the original k>0. For each original admissible obstacle D let
f_D(theta,omega) be the physical sound-soft far field for the coefficient-one
plane wave exp(ik x dot omega), with the common normalization
u^s(r theta)=exp(ikr)f_D(theta,omega)/r+O(r^-2). Define

    F_D g(theta)=g_omega(f_D(theta,omega)),  g in distributions(S^2).

Distributions act complex-linearly; an integrable function acts by integration
without conjugation. In particular F_D delta_d is exactly the original data.
Using this operator as a mathematical device supplies no additional measured
incidences.

## Candidate theorem 1: the full-class reduction

For any two distinct original admissible D1,D2,

    K(D1,D2)=ker_distributions(F_D1-F_D2)

is finite-dimensional. After possibly interchanging the labels, let G_inf be
the unbounded component of G1 intersect G2 and

    E=G2 minus closure(G_inf).

Then E is nonempty, bounded and open. It need not have a regular boundary.
The map g -> U_D2^g restricted to E injects K(D1,D2) into

    {v in H_0^1(E): -Delta v=k^2 v weakly in E}.

This uses no connectivity of either obstacle or its boundary, no connectivity
of the common exterior, and no spectral multiplicity or geometric restriction.

## Candidate theorem 2: singular kernels occur for actual analytic obstacles

There exist two nested, distinct, bounded, real-analytic, star-shaped domains
O1,O2 with connected exteriors, at this same k, and a nonzero finite positive
antipodally symmetric atomic probability measure g on S^2, such that

    ker_distributions(F_O1-F_O2)=span_C{g},
    ker_L2(F_O1-F_O2)={0}.

The exact entire wave W(x)=g(exp(ik x dot omega)) has zero trace on both
complete boundaries, and its scattered field for either obstacle is zero.
Thus a one-dimensional geometric distributional kernel need not contain
only functions. An explicit finite formula for g, with N=10^8 and at most
2N^2 atoms, is given in PROOF.md; no numerical evaluation is needed.

For every unit direction d, however, delta_d is not in this kernel. Therefore
these very same two obstacles have distinct original fixed-plane far fields.
The construction refutes the attempted regularity bridge; it is not original
alternative B and its special geometries do not prove original alternative A.

## Dependencies, evidence and limitations

The complete arguments are in PROOF.md. Standard tools are explicitly stated
there. The public-source comparison is in PUBLIC_SOURCES.md. A separate
background Green-response calculation is in PHYSICAL_RESPONSE.md. The bounded
helper's complete NONPHYSICAL operator countermodel is in operator_countertest.

No complete original proof has been obtained. No native verifier has been
called on these scoped candidates, in accordance with the current input's
controller-owned verification boundary. No blueprint_verified.md is authorized.

The one first open implication for the selected original route is:

    distinct original admissible D1,D2
    => delta_d not in K(D1,D2).

All original unrestricted geometries and multiplicities remain in that arrow.
. Proof:
# Incoming distributions: full-class reduction and a geometric countertest

This is a complete author proof of the two scoped statements in STATEMENT.md.
It is not a proof of original A or B. The prescribed k is retained throughout.

## Definitions and standard dependencies

Write L=Delta+k^2. A distribution on the compact real sphere acts
complex-linearly on smooth test functions. Define

    v_g(x)=g_omega(exp(ik x dot omega)).

Every distribution on a compact manifold has finite order. Consequently this
formula and all its spatial derivatives exist, v_g extends holomorphically
in x to C^3, and Lv_g=0. It has at most polynomial growth for real x. The
coefficient-one original illumination is exactly v_delta_d=p_d.

The following classical statements are used with their indicated scope.

1. **Exterior Dirichlet solvability.** On the connected exterior of a bounded
   smooth obstacle, every smooth boundary datum has a unique outgoing
   Helmholtz solution, smooth up to the original boundary. The solution
   depends continuously and linearly on the datum on fixed compact sets.
   The obstacle and its boundary may have finitely many components; no
   interior nonresonance is required. A compact smooth boundary has finitely
   many components because a finite cover by connected coordinate patches
   meets every component. The usual combined-layer Fredholm proof extends
   componentwise: for eta>0, a null density of 1/2+K-i eta S produces zero
   exterior field; its interior traces are -phi and -i eta phi. Summing
   Green's identity over the components gives
   i eta integral |phi|^2=integral_D(|grad v|^2-k^2|v|^2), hence phi=0.
   This is the actual Dirichlet argument read in Serranho-2007-dissertation,
   Theorem 2.13, pp.24-25, https://d-nb.info/988952734/34, arXiv id not
   identified. His setup has connected boundary; the just-given summed
   argument is the extension used here. Standard jump/compactness facts
   are classical inputs; his Theorems 2.9-2.11 refer their proofs onward.
2. **Far-field uniqueness and continuation.** An outgoing Helmholtz solution
   outside a ball with zero full far field is zero there (Rellich). A
   Helmholtz solution on a connected open set that is zero on a nonempty
   open subset is zero throughout. Such solutions are real analytic in
   their domains. An entire outgoing Helmholtz solution is zero: the
   imaginary part of Green's identity on balls gives zero outward flux;
   the outgoing expansion gives k times the squared far-field norm, so
   Rellich and continuation apply. These statements concern the original
   smooth domains or open interiors, not regularity of a common boundary.
3. **Compactness and regularity.** H_0^1(B) embeds compactly into L^2(B) for
   a bounded ball B. Zero extension sends H_0^1(E) into H_0^1(B) for any
   open E contained in B. Weak Dirichlet eigenfunctions on a smooth bounded
   domain are smooth up to its boundary. No regularity of E is assumed
   when the zero-extension compactness argument is used.
4. **Fourier uniqueness.** The Fourier transform is injective on compactly
   supported distributions. The pushforward of g under omega -> k omega
   is compactly supported, and its Fourier transform, up to the harmless
   sign convention, is v_g. Thus v_g=0 implies g=0, since k>0 and the
   embedding of the sphere is injective.
5. **Analytic implicit function theorem.** A real-analytic equation
   H(t,theta)=0 with nonzero t derivative has a locally real-analytic
   solution t(theta). Uniqueness lets these local solutions agree on
   overlapping sphere charts.

The new arguments below use these standard tools, rather than an imported
single-wave uniqueness assertion. Public-source retrieval and proof access
are reported separately in PUBLIC_SOURCES.md; no search hit is a premise.

# Lemma 1. The physical scattering map extends to angular distributions

## statement

For every original admissible D and every g in distributions(S^2), there is
a unique total field U_D^g=v_g+u_D^{s,g} with zero trace on the complete
boundary of D and outgoing scattered part. Its far field is F_D g. The
map g -> U_D^g is injective even after restriction to any nonempty exterior
open subset.

## proof

The boundary trace of v_g is smooth. Apply exterior Dirichlet solvability
to datum -v_g. Smooth angular dependence of exp(ik x dot omega), followed
by the continuous linear solution map, permits applying a finite-order
distribution in omega. This constructs the same outgoing solution by
uniqueness. Taking its far field gives the stated kernel action F_D g.
One can equivalently differentiate the usual combined-layer formula in
omega before applying g; its fixed bounded inverse commutes with this
linear operation. The far-field kernel is smooth in both angular variables.

If U_D^g is zero on a nonempty exterior open set, continuation on connected
G_D gives U_D^g=0 everywhere in G_D. Then v_g=-u_D^{s,g} outside D, so
the entire solution v_g is outgoing outside a ball. By standard fact 2 it
is zero. Fourier uniqueness, fact 4, gives g=0. In particular the original
plane wave is never silently replaced by a different incident field in
this injectivity assertion.

# Lemma 2. The difference-domain restriction has zero Sobolev boundary data

## statement

For distinct original admissible D1,D2, let G_inf be the unbounded component
of G1 intersect G2. After interchanging the labels if necessary,

    E=G2 minus closure(G_inf)

is nonempty, bounded and open. If g is in K=ker(F_D1-F_D2), then
U_D2^g restricted to E belongs to H_0^1(E) and is a weak eigenfunction
at eigenvalue k^2. This remains true if E has infinitely many components
or a nonsmooth boundary.

## proof

Smooth one-sided domains are regular open: D=int(closure D). If both
D1 subset closure D2 and D2 subset closure D1 held, regular openness
would give equality. Thus, after swapping, D1 minus closure D2 contains
a nonempty open subset. That subset lies in E, because the interior of
D1 is disjoint from closure(G_inf). This proves nonemptiness. A large
ball contains both obstacles, and its outside belongs to G_inf, so E
is bounded; its definition makes it open.

Equality F_D1 g=F_D2 g gives U1=U2 on G_inf by Rellich and continuation.
At any a in boundary(E) belonging to boundary(D2), U2 tends to zero by
the original Dirichlet condition. Any other a in boundary(E) lies in G2
and boundary(G_inf). It cannot lie in G1: a small ball in G1 intersect G2
would meet G_inf and hence lie in that component, making a interior.
It also cannot lie in the interior of D1, which has a neighborhood
disjoint from G_inf. Therefore a lies on boundary(D1). Approach a from
G_inf and use U1=U2 and the smooth original boundary trace of U1. This
gives U2(a)=0. No equality on a hidden common-exterior component was used.

Set Psi=U2 on E and Psi=0 outside E, in a large containing ball B. It is
continuous and zero on boundary(E). Original smooth-boundary regularity
bounds |grad U2| by a finite constant L on the bounded part of closure(G2)
in question. The zero extension Psi is Lipschitz with constant at most L.
Indeed, if a line segment between two points stays in E, integrate the
gradient along it. If it exits E, bound the value at each endpoint in E
by L times the distance to its first exit, or last entry respectively.
The two segment lengths sum to at most the total segment length. Endpoints
outside E have value zero. This proves the Lipschitz bound without requiring
regularity or a finite number of intersections of the segment with E.

To prove the stronger H_0^1 assertion rather than just H^1 regularity, take
a smooth scalar cutoff eta that is zero on [0,1] and one on [2,infinity),
and put Psi_eps=eta(|Psi|/eps)Psi. Its support is a compact subset of E:
Psi is continuous and zero on boundary(E), and E is bounded. Hence it
can be approximated in H^1 by smooth functions compactly supported in E.
Also Psi_eps -> Psi in H^1. For the gradients, the error is bounded by
C|grad Psi| on {0<|Psi|<2eps}; the gradient is zero almost everywhere on
{Psi=0}. Dominated convergence proves the claim. Consequently Psi|E is
in H_0^1(E). Testing LU2=0 against compactly supported smooth functions
in E and then taking their H_0^1 closure proves the weak eigen-equation.

# Lemma 3. Finite-dimensionality in the full distribution space

## statement

For every distinct original admissible pair, K(D1,D2) is finite-dimensional,
and its dimension is at most the k^2 Dirichlet eigenspace dimension in E
from Lemma 2.

## proof

The restriction map of Lemma 2 is linear. If its value is zero, Lemma 1
applied on the nonempty open E gives g=0. Thus it is injective.

For clarity, spectral finiteness does not need regularity of E. If the
weak eigenspace were infinite-dimensional, choose infinitely many
L^2(E)-orthonormal eigenfunctions. Testing the equation with each function
gives squared H^1 norm 1+k^2. Their zero extensions are bounded in H_0^1(B),
so compact embedding gives an L^2(B)-convergent subsequence. Orthonormality
makes this impossible. The eigenspace, and therefore K, is finite-dimensional.
There is no conclusion here that the distributions in K are smooth.

# Lemma 4. An explicit finite standing wave with two whole analytic zero surfaces

## statement

At the fixed original k choose N=10^8 and, for 0<=j,l<N, put

    z_j=-1+(2j+1)/N,       phi_l=2pi(l+1/2)/N,
    omega_jl=(sqrt(1-z_j^2)cos(phi_l),
              sqrt(1-z_j^2)sin(phi_l), z_j),
    g=(1/(2N^2)) sum_j,l (delta_omega_jl+delta_-omega_jl),
    W(x)=v_g(x)=(1/N^2)sum_j,l cos(k x dot omega_jl).

There exist unique functions t_1,t_2:S^2 -> R with

    |t_m(theta)-m pi|<1/4,    W((t_m(theta)/k)theta)=0,

for m=1,2. These functions are real analytic. Their radial graphs bound
nested analytic domains O1,O2 with connected exteriors. W is strictly
negative throughout the open annulus E_*=O2 minus closure(O1).

## proof

Let J(t)=sin(t)/t, with J(0)=1. Directly integrating over the sphere with
polar axis x gives

    (1/(4pi)) integral_S2 cos(k x dot omega) d sigma=J(k|x|).

Use equal-area cells z in [-1+2j/N,-1+2(j+1)/N] and phi in
[2pi l/N,2pi(l+1)/N]. Their representative is omega_jl. The area of
each cell is 4pi/N^2. The Euclidean distance from any point of a cell
to its representative is at most

    sqrt(2/N)+(pi+1)/N < 2/sqrt(N)+5/N < 1/4000.             (4.1)

Here |sqrt(1-z^2)-sqrt(1-z_j^2)|<=sqrt(2|z-z_j|),
|z-z_j|<=1/N, and the azimuthal distance is <=pi/N. Coordinate issues
at the poles have area zero and also obey these distance bounds.

For |x|<=R=(2pi+1)/k we have kR<9. The integrand cos(k x dot omega)
is Lipschitz in omega with constant kR. Its spatial gradient is
-k omega sin(k x dot omega), with Lipschitz constant at most
k(1+kR). Subtract the cell average from its representative value and
sum the positive area weights. Thus, uniformly in this ball,

    |W(x)-J(k|x|)| < 9/4000 < 1/160,
    k^-1 |grad W(x)-grad J(k|x|)| < 10/4000 < 1/40.         (4.2)

These are exact estimates for the finite formula W, not a limit identified
with W. No floating-point calculation or evaluation of its many terms is
required.

For m=1,2 and t=m pi+s, |s|<=1/4,

    J'(t)=(-1)^m [t cos(s)-sin(s)]/t^2.

Using 3<pi<4, cos(s)>=31/32 and |sin(s)|<=1/4 shows that the bracket
is positive. A lower bound for |J'| is 309/2312 for m=1 and 681/8712
for m=2, and each is greater than 1/20. In particular J' has constant
sign (-1)^m on the indicated interval. Since J(m pi)=0, the endpoint
values have opposite signs and absolute value greater than 1/80.

For fixed theta apply (4.2) to x=t theta/k. The t derivative of W(t theta/k)
differs from J'(t) by less than 1/40. The endpoint values keep their signs,
and this derivative keeps sign (-1)^m with magnitude greater than 1/40.
The intermediate value theorem and strict monotonicity give exactly one
root t_m(theta) in each interval. The analytic implicit function theorem
and uniqueness give globally well-defined analytic t_m on S^2.

The surfaces x=t_m(theta)theta/k are embedded analytic spheres; their
radii are positive and their radial intervals are disjoint. Define Om as
their enclosed radial domains, including the origin. These are bounded
open sets with precisely those complete boundaries. They are star-shaped;
their exteriors are connected by moving radially to a sufficiently large
sphere and then along that sphere. The two domains are distinct and nested.
These are admissibility checks for the diagnostic examples, not restrictions
on the original class.

W is negative between its two roots on each ray. Within either root collar
this follows from the derivative signs just proved. In the middle interval
[pi+1/4,2pi-1/4], sin(t)<0 and

    |J(t)| >= sin(1/4)/(2pi) > 1/40,

using sin(1/4)>=1/4-(1/4)^3/6>1/5 and 2pi<8. The first estimate in
(4.2) then also gives W<0 in this middle interval. Combining these regions
proves strict negativity throughout E_*.

# Lemma 5. The annulus eigenspace is exactly one-dimensional

## statement

The k^2 Dirichlet eigenspace in the connected smooth annulus E_* is
span_C{W|E_*}.

## proof

Put w=-W, so w>0 in E_*, w=0 on its boundary and Lw=0. The radial
derivative estimate at each root shows that grad w is nonzero everywhere
on the boundary. Thus w is a smooth local defining function there.

Let phi be any weak Dirichlet eigenfunction at k^2. Smooth elliptic
regularity on this smooth annulus gives phi smooth up to the boundary.
Since phi also vanishes there, division by the defining function w shows
that h=phi/w extends smoothly up to each boundary. This division follows
in a chart from phi(y,t)=t integral_0^1 partial_t phi(y,st) ds, with t=w.

Subtract h times Lw=0 from L(wh)=0 to obtain

    div(w^2 grad h)=0.

Multiply by conjugate h and integrate over E_*. The boundary term is zero
because w=0 there and h is smooth. Taking real parts gives
integral_E* w^2 |grad h|^2=0. Connectedness and w>0 imply that h is constant.
This proves the stated eigenspace dimension without a spectral simplicity
assumption. It is derived for this explicit diagnostic annulus only.

# Theorem. Actual geometric kernels can be singular and one-dimensional

## statement

The pair O1,O2 of Lemma 4 has

    ker_distributions(F_O1-F_O2)=span_C{g},
    ker_L2(F_O1-F_O2)={0}.

Every original coefficient-one plane wave distinguishes this pair at the
same fixed k, although the finite standing superposition v_g has zero
scattered field for both obstacles.

## proof

The field W is an exact entire Helmholtz solution and vanishes on both
whole boundaries. For incidence v_g=W, the scattered field identically
zero therefore solves each direct problem and is the unique outgoing
solution. Thus F_O1 g=F_O2 g=0.

For this nested pair the difference domain from Lemma 2 is E_*, using
the inner-obstacle field in the restriction. Lemmas 3 and 5 bound its
distributional kernel dimension by one. It contains the nonzero g,
since g has total mass one. Therefore it is exactly span_C{g}.

The measure g is finite, positive and antipodally symmetric. It has atoms
and at least two distinct support points: each unit vector differs from
its antipode. A nonzero finite atomic measure cannot be an L^2 function;
testing at an atom with bounded smooth cutoffs supported on shrinking
neighborhoods proves this by Cauchy-Schwarz. Hence the L^2 kernel is zero.

For any fixed d, delta_d is not a multiple of g: a nonzero multiple would
retain the antipodal support of g. Thus (F_O1-F_O2)delta_d is not zero.
By definition this is inequality of the complete original far-field
functions for the same coefficient-one plane wave, not merely of a
selected mode or intensity. In particular this construction is expressly
not an original equal-data counterpair.

## Original-target scope and reproducibility

The initial regularity proposal is false even for actual obstacle operators.
The construction contains an exact finite angular sum as a countertest of
that proposal; it is not substituted for the prescribed single incidence.
The general finite-dimensional reduction retains the full original obstacle
class, including hidden common-exterior components and arbitrary multiplicity.

Reproduce the argument from the formulas for the finite measure and the
cell diameter, the sign estimates, the zero-extension H_0^1 proof, and the
ground-state quotient identity. `check_exact_bounds.py` checks the elementary
rational inequalities with Fraction arithmetic; it does not evaluate the
wave sum or certify a numerical scattering solution. Its raw output is in
the current lane logs. No native proof verification or Lean build is claimed.

The remaining original arrow is the exclusion of the particular single atom
delta_d from the geometric difference kernel of every distinct admissible
pair. Finite dimension, regularity, and abstract conservation laws have not
proved that arrow. The original theorem is stated last in blueprint.md.


# Complete accompanying file: check_exact_bounds.py

```python
"""Exact arithmetic checks for PROOF.md; no scattering/nodal computation."""
from fractions import Fraction as F
import json

N = 10**8
# sqrt(N)=10**4 exactly; pi<4 and sqrt(2)<2 were used analytically.
checks = {
    "cell_bound": 2 * F(1, 10**4) + F(5, N) < F(1, 4000),
    "field_error": F(9, 4000) < F(1, 160),
    "gradient_error": F(10, 4000) < F(1, 40),
    "root_1_derivative": F(309, 2312) > F(1, 20),
    "root_2_derivative": F(681, 8712) > F(1, 20),
    "sine_quarter_lower_bound": F(1, 4) - F(1, 4)**3 / 6 > F(1, 5),
    "middle_annulus_margin": F(1, 40) > F(9, 4000),
    "endpoint_margin": F(1, 80) > F(1, 160),
}
assert all(checks.values())
print(json.dumps({
    "kind": "exact rational arithmetic only",
    "N": N,
    "quadrature_terms_not_enumerated": N**2,
    "checks": checks,
    "claims_not_tested": [
        "PDE lemmas", "far-field equality", "full theorem", "native verification"
    ]
}, indent=2))

```


# Fresh complete verification boundary

Independently audit the TWO ENTIRE supplied scoped theorems and all proofs. Check arbitrary original admissible pair geometry, possible irregular or infinitely disconnected bounded difference set E, actual zero trace and H_0^1 zero-extension argument, distributional angular incident mapping and injectivity, spectral finite dimensionality; then the exact finite atomic measure, polar cells, uniform estimates over the WHOLE ball, whole analytic boundaries, whole annulus sign, complex eigenspace simplicity and exact geometric distribution kernel. Verify that EVERY individual coefficient-one plane wave distinguishes this constructed pair at the fixed k. The incident finite superposition is used solely for a genuine physical-operator countertest to kernel regularity; it is NOT an original single-plane equal-data pair. Do not infer single-atom exclusion for all pairs from finite dimensionality. Standard smooth-domain PDE facts are identified as explicit dependencies, and a regular common boundary must not be added. The appended complete Fraction script checks only rational bounds; no finite numerical sum or approximate scattering claim is evidence. Original Goal remains unresolved. No author review or earlier verifier verdict is a premise.


Use AGENTS.md to verify the above proof for the statement.