Run_id: 20260909T033651Z_c85af2b4cc28. Statement: # Normalized scoped candidate: physical backflow

Fix any prescribed real k>0 and d in S^2. There exist positive radii a, epsilon and a unit vector e perpendicular to d such that the two closed balls with centers 0 and a(e+d) and radii a and epsilon are disjoint.

For D=B_a(0) union B_epsilon(a(e+d)), the exact physical sound-soft total field U=exp(ik x·d)+u^s with coefficient-one incidence, wavenumber k, and outgoing scattered field u^s satisfies
Im(conj(U) grad U)·d<0
on a nonempty open subset of R^3 minus closure(D).

D is bounded and open, its boundary is real analytic, and its exterior is connected. The construction does not assume a connected obstacle or boundary. The proof uses exact boundary integral equations and controlled analytic operator remainders with sequentially chosen radii; its floating scans are not certificates and are not premises.

Complete proof: helpers/physical_flux_test.md, Lemmas 1--4 and Theorem 6. That file also contains a separate proof that real and imaginary parts of any physical total field are independent on every nonempty exterior open set.

This theorem refutes unconditional pointwise forward-current positivity. It does not construct a bounded exterior region with zero total-field boundary, does not refute positivity conditional on such extra geometry, and constructs no equal-far-field pair. The original inverse problem remains unresolved. This is an author candidate for the controller's fresh native verifier, not an already verified result.

. Proof:
# Physical backflow for two sound-soft balls: author candidate

Terminal verdict for the original inverse problem: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. Device A bounded helper; not final auditor. Requested
model/effort: gpt-6-astra/ultra; effective backend mapping UNVERIFIED. This is a
complete analytic candidate for a scoped counterexample to a proposed bridge,
pending the controller's fresh verifier. No verifier was invoked by this helper.

Allowed history read, in order: `data/relay001/continuation_011.md`; fresh native
memory initialization and initial judgment; `AGENTS.md`; local skills
`search-math-results`, `obtain-immediate-conclusions`, and
`construct-counterexamples`. No old proof or other lane output was read.

## Result and exact scope

For every prescribed k>0 and d in S^2, there is an admissible obstacle consisting
of two disjoint balls for which the exact coefficient-one plane-wave total field
has

\[
\operatorname{Im}(\overline U\nabla U)\cdot d<0
\]

at exterior points. The strict inequality holds on a nonempty open set by
continuity. Thus outgoingness does not force pointwise forward total current in
the physical class of the input.

The construction does **not** produce two obstacles with equal far fields, a
bounded zero-boundary region, or a counterexample to any proposed spectral
multiplicity lower bound greater than two on such a region. Those are distinct
claims. The background transverse current proved below is an intermediate step;
the final negative **incident-direction** current occurs after the second ball
is added.

The proof is an existence construction with sequential sufficiently-small
parameters, with controlled operator-norm remainders. It is not a floating-point
certificate. Explicit numerical radii are unnecessary to disprove a universal
sign implication.

## Notation and dependency boundary

Put

\[
\Phi_k(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},\qquad
J_W=\operatorname{Im}(\overline W\nabla W),\qquad
P_\omega=I-\omega\omega^T.
\]

All surface normals on balls point from the ball into the exterior. Surface
measure on the unit sphere is dS. Let

\[
Mf=\frac1{4\pi}\int_{S^2}f\,dS
\]

denote the constant function with the displayed value. We use integer Sobolev
spaces H^s(S^2), with s=6 sufficient throughout. Every O term involving these
spaces means a bound by a finite constant independent of the parameter tending
to zero. Constants may depend on previously fixed parameters. We never take
the two obstacle radii to zero simultaneously without first fixing the larger
one.

Substantive dependencies below are proved directly: elementary unit-sphere
single-layer harmonics; a Taylor estimate on the exact outgoing kernel; a
Neumann-series inverse; a Dirichlet boundary Taylor expansion. Standard
uniqueness/regularity facts used to identify the constructed physical solution
are stated with their precise application below. No retrieved research-paper
theorem is imported as a black box.

# Lemma 1: exact unit-sphere layer operators and controlled perturbations

## Statement

For real t near zero define

\[
\mathcal S_t f(x)=\int_{S^2}\frac{e^{it|x-\eta|}}{4\pi|x-\eta|}
 f(\eta)\,dS_\eta,\qquad |x|\geq1,
\]

and let S_t be its boundary trace. Let D_t be its exterior radial derivative
at |x|=1. For every fixed nonnegative integer s,

\[
S_t=S_0+itM+O_{H^s\to H^{s+1}}(t^2),\tag{1}
\]

\[
D_t=D_0+O_{H^s\to H^s}(t^2).\tag{2}
\]

On each spherical harmonic Y of degree l,

\[
S_0Y=\frac{Y}{2l+1},\qquad
D_0Y=-\frac{l+1}{2l+1}Y.\tag{3}
\]

Consequently S_0:H^s to H^{s+1} is an isomorphism and S_t is an isomorphism
for all sufficiently small |t|. Its inverse is uniformly bounded on such an
interval.

## Proof

The convergent generating function expansion, for r>1, is

\[
\frac1{|r\omega-\eta|}=\sum_{l=0}^\infty
 r^{-l-1}P_l(\omega\cdot\eta).
\]

The addition formula and orthogonality for spherical harmonics give

\[
\mathcal S_0Y(r\omega)=\frac{r^{-l-1}}{2l+1}Y(\omega).
\]

Taking the trace and exterior derivative proves (3), first for finite harmonic
sums. The multipliers in (3), together with the spectral definition of Sobolev
norms, extend these identities to the asserted spaces. They also prove the
isomorphism statement for S_0 and boundedness of D_0 without invoking a general
layer-potential theorem.

Write q=|omega-eta|. Taylor's formula with an integral remainder gives

\[
\frac{e^{itq}}{4\pi q}
=\frac1{4\pi q}+\frac{it}{4\pi}+t^2qF(tq),\tag{4}
\]

where F is an entire function and F and its first derivative are bounded on
every fixed compact set. The remainder kernel in (4), and its first weak
tangential derivative in omega, are bounded in absolute value by C t^2 for
|t|<=t_0 and 0<=q<=2. Indeed |gradient_omega q|<=1 almost everywhere. On the
compact sphere, Cauchy-Schwarz under the integral therefore bounds the
remainder as an operator L^2 to H^1 by C t^2.

The kernel depends only on omega dot eta. Its operator commutes with rotations,
and hence with each infinitesimal rotation on smooth functions. Derivatives
along the three rotation fields generate equivalent integer Sobolev norms.
Commuting up to s such derivatives from the output to the input upgrades the
bound to H^s to H^{s+1}. This proves (1).

For (2), subtract the Laplace kernel before taking the exterior derivative.
The constant it/(4pi) has zero spatial derivative. For r approaching 1 from
above the derivative of the last term of (4) is bounded by C t^2, since
|partial_r|r omega-eta||<=1. At r=1, off the diagonal,

\[
\left.\partial_r|r\omega-\eta|\right|_{r=1}
=\frac{1-\omega\cdot\eta}{|\omega-\eta|}
=\frac{|\omega-\eta|}{2}.
\]

Dominated convergence gives the boundary derivative of the remainder as a
bounded zonal integral kernel of size O(t^2). It has no singular jump. This
operator is O(t^2) on L^2 by Cauchy-Schwarz and on H^s by rotation commutation.
The Laplace part is exactly D_0 from (3), proving (2).

Finally, S_0^{-1}(S_t-S_0) has norm at most C|t| on H^s. Taking |t| small enough
that this norm is less than 1/2 gives the exact inverse by the norm-convergent
Neumann series. This also proves all inverse remainder claims used below.
\(\square\)

# Lemma 2: a small background ball has nonzero transverse physical current

## Statement

Choose a unit vector e perpendicular to the prescribed d. For the physical
sound-soft total field V_a of the ball B_a(0), let

\[
x_0=a(e+d),\qquad r_0=\sqrt2.
\]

As a tends to zero with k fixed,

\[
J_{V_a}(x_0)\cdot e
=-k\frac{(r_0-1)^2(r_0+2)}{r_0^6}+O(k^2a).\tag{5}
\]

In particular this transverse component is strictly negative for all
sufficiently small positive a.

## Proof

Set tau=ka, y=x/a, r=|y|, z=y dot d. In these coordinates the incident field
is exactly exp(i tau z). Solve the exact boundary equation

\[
S_\tau\mu_\tau=e^{i\tau(\omega\cdot d)}.
\]

By Lemma 1 and the Taylor expansion of the right side in H^{s+1},

\[
\mu_\tau=1+i\tau\bigl(3\omega\cdot d-1\bigr)
             +O_{H^s}(\tau^2).\tag{6}
\]

For example, substituting the displayed first two terms into (1) gives
1+i tau omega dot d+O(tau^2), and applying the uniformly bounded inverse
proves (6).

The exact total field is

\[
V_a(ay)=e^{i\tau z}-\mathcal S_\tau\mu_\tau(y),\quad r>1.
\tag{7}
\]

It solves the Helmholtz equation, vanishes on the ball, and its scattered part
is a compact outgoing single layer; thus it has exactly the required plane
incidence with coefficient one. No incident field is being replaced.

On any compact subset K of r>1, the integral kernel and its y derivatives
are smooth, uniformly for small tau. Combining (4), (6), and the degree-zero
and degree-one harmonic formulas in Lemma 1 therefore gives the controlled
expansion

\[
V_a(ay)=A(y)+i\tau\bigl(B(y)-A(y)\bigr)
                +O_{C^1(K)}(\tau^2),\tag{8}
\]

where

\[
A=1-r^{-1},\qquad B=z(1-r^{-3}).
\]

More explicitly, the constant layer has exterior potential 1/r; the density
3 eta dot d has exterior potential z/r^3; and the first kernel correction
integrates to i tau. These facts give exactly B-A in (8).

Choose K to contain y_0=e+d in its interior. The physical gradient is
a^{-1} times the y gradient. Since A and B are real,

\[
J_{V_a}(ay_0)=k\bigl(A\nabla_yB-B\nabla_yA\bigr)(y_0)
                   +O(k\tau).\tag{9}
\]

The phase contribution -A in (8) cancels from this current. Write
xi=y dot e. Direct differentiation gives

\[
\bigl(A\nabla B-B\nabla A\bigr)\cdot e
=\xi z\left(-r^{-3}+3r^{-5}-2r^{-6}\right)
=-\xi z\frac{(r-1)^2(r+2)}{r^6}.\tag{10}
\]

At y_0, xi=z=1 and r=r_0, proving (5).

For explicit existence quantifiers, let
c_0=(r_0-1)^2(r_0+2)/r_0^6>0. The proved remainder supplies finite constants
C_0 and tau_0>0 for which the absolute error in (5) is at most C_0 k tau
when 0<tau<tau_0. Choose tau with
0<tau<tau_0 and C_0 tau<c_0/2; then set a=tau/k. This fixes an actual
positive radius and gives J_{V_a}(x_0) dot e < -k c_0/2.
\(\square\)

## Distinction from the rejected single-sphere test

For the same leading expansion, putting c=z/r gives

\[
\bigl(A\nabla B-B\nabla A\bigr)\cdot d
=(1-r^{-1})(1-r^{-3})
 +c^2(-r^{-1}+3r^{-3}-2r^{-4}).
\]

For r>1 its minimum over c in [-1,1] occurs at c^2=1 and equals
(r-1)^3(r+1)/r^4>0. Thus the leading small-single-sphere calculation does
not itself prove incident-direction backflow. Formula (5) instead gives the
transverse component needed for the next step.

# Lemma 3: adding a small ball transfers the background current to boundary phase

## Statement

Fix the background ball from Lemma 2, its exact total field V, and x_0 outside
its closure. Let G(x,y)=Phi_k(x,y)+H(x,y) be its outgoing Dirichlet Green
function. H is smooth for x,y in a sufficiently small ball about x_0.

For small epsilon>0 add the disjoint ball B_epsilon(x_0), and denote the
physical total field for the union by U_epsilon. On the small ball set

\[
q_\varepsilon(\omega)=\partial_\nu U_\varepsilon(x_0+\varepsilon\omega),
\quad V_0=V(x_0),\quad g=\nabla V(x_0),
\quad \beta=ik+4\pi H(x_0,x_0).
\]

Then

\[
q_\varepsilon(\omega)
=\frac{V_0}{\varepsilon}+3g\cdot\omega-\beta V_0
       +O_{H^s(S^2)}(\varepsilon),\tag{11}
\]

and hence also with an O(epsilon) remainder in C^1(S^2). In particular

\[
\operatorname{Im}\left(\overline {q_\varepsilon}
       \nabla_{\partial B_\varepsilon}q_\varepsilon\right)
=\frac3{\varepsilon^2}P_\omega J_V(x_0)
       +O_{C^0}(\varepsilon^{-1}).\tag{12}
\]

## Proof: existence and local smoothness of the background Green function

This can be constructed without a general Green-function theorem in the
present ball setting. Fix a closed neighborhood N of x_0 disjoint from the
background ball. For each y in N, solve on the unit sphere

\[
S_{ka}\sigma_y(\omega)=\Phi_k(a\omega,y).
\]

The inverse exists by the choice of a in Lemma 2. Define

\[
H(x,y)=-a\int_{S^2}\Phi_k(x,a\eta)\sigma_y(\eta)\,dS_\eta.
\tag{13}
\]

At x=a omega this is -S_{ka}sigma_y, as required. The inverse is a fixed
bounded operator, and the right side of its equation is smooth in y in all
finite Sobolev norms, since N is separated from the sphere. Thus sigma_y is
smooth in y. In (13) the kernel is smooth in x in N and the source sphere is
separated from N, so H is smooth jointly on N times N. It is outgoing and
solves the homogeneous Helmholtz equation in x outside the background ball.
This establishes all properties of G used here; reciprocity of G is not needed.

## Proof: exact boundary equation and its expansion

Choose epsilon small enough that the closed small ball lies in N. Seek

\[
U_\varepsilon(x)=V(x)-\varepsilon\int_{S^2}
 G(x,x_0+\varepsilon\eta)\mu_\varepsilon(\eta)\,dS_\eta.
\tag{14}
\]

This ansatz already vanishes on the main sphere. It has exactly the original
plane incidence because its difference from V is outgoing. On the new sphere
the exact boundary equation is

\[
T_\varepsilon\mu_\varepsilon=f_\varepsilon,\qquad
f_\varepsilon(\omega)=V(x_0+\varepsilon\omega),\tag{15}
\]

where

\[
T_\varepsilon=S_{k\varepsilon}+\varepsilon R_\varepsilon,
\quad
R_\varepsilon f(\omega)=\int_{S^2}
 H(x_0+\varepsilon\omega,x_0+\varepsilon\eta)f(\eta)\,dS_\eta.
\]

Lemma 1 and the smooth Taylor expansion of H give

\[
T_\varepsilon=S_0+\varepsilon\beta M
                   +O_{H^s\to H^{s+1}}(\varepsilon^2).\tag{16}
\]

The H contribution to the remainder is O(epsilon^2) in every fixed finite
kernel derivative norm, so it has the claimed smoothing bound. The right side
is

\[
f_\varepsilon=V_0+\varepsilon g\cdot\omega
                   +O_{H^{s+1}}(\varepsilon^2).
\]

The same Neumann-series argument as in Lemma 1 makes T_epsilon invertible for
all sufficiently small epsilon and gives

\[
\mu_\varepsilon=V_0+
 \varepsilon\left(3g\cdot\omega-\beta V_0\right)
             +O_{H^s}(\varepsilon^2).\tag{17}
\]

This follows either by expanding the inverse or by substitution, using
S_0(1)=1, S_0(g dot omega)=(g dot omega)/3, and M(V_0)=V_0.
Equation (14) with this exact solution of (15) is therefore a physical
Dirichlet solution for the union, not a truncated multiple-scattering ansatz.

## Proof: normal derivative, including its C^1 control

On the small sphere the normal derivative of (14) is exactly

\[
q_\varepsilon(\omega)
=\omega\cdot\nabla V(x_0+\varepsilon\omega)
 -\varepsilon^{-1}D_{k\varepsilon}\mu_\varepsilon(\omega)
 -\varepsilon N_\varepsilon\mu_\varepsilon(\omega),\tag{18}
\]

where N_epsilon is the smooth-kernel operator obtained by applying
omega dot gradient_x to H in R_epsilon. Its H^s to H^s norm is bounded as
epsilon tends to zero. The scaling epsilon^{-1} in the free term is necessary:
the free single-layer potential in (14), in coordinates
x=x_0+epsilon rho omega, is exactly the unit-sphere layer at frequency
k epsilon, and partial_nu=epsilon^{-1}partial_rho.

Apply (2), (3), and (17) to (18). The incident derivative contributes
g dot omega+O(epsilon). The constant-density part contributes
V_0/epsilon-beta V_0; the degree-one part contributes 2 g dot omega.
All remaining terms are O(epsilon) in H^s. This proves (11). Since s=6>2,
Sobolev embedding on the two-dimensional sphere gives C^1 control.

In angular coordinates, differentiation of (11) gives

\[
\nabla_{S^2}q_\varepsilon=3P_\omega g+O_{C^0}(\varepsilon).
\]

The physical surface gradient is epsilon^{-1} times this angular gradient.
Multiplying by the conjugate of (11), taking imaginary parts, and using
J_V(x_0)=Im(conj(V_0)g) proves (12), including its O(epsilon^{-1}) error.
The constant beta may be complex; it does not affect the leading tangential
term because it is independent of omega. \(\square\)

# Lemma 4: negative boundary phase current implies negative nearby total current

## Statement

Let a C^3 Helmholtz field U vanish on a smooth boundary patch, and let its
exterior-side normal derivative be q. At a fixed point b of the patch,
suppose

\[
\operatorname{Im}(\overline q\nabla_\Gamma q)(b)\cdot d<0.
\tag{19}
\]

Then J_U(b+delta nu(b)) dot d<0 for every sufficiently small delta>0 on the
exterior normal segment.

## Proof

In boundary normal coordinates write

\[
U=\delta q+\tfrac12\delta^2 r+O(\delta^3),
\quad r=\partial_\nu^2U\big|_\Gamma.
\]

The boundary restriction of the Helmholtz equation is
r+h q=0, where h is the real mean-curvature coefficient in the normal-coordinate
Laplacian. Both the tangential Laplacian of the zero trace and k^2 times the
trace vanish. For a radius-epsilon ball, h=2/epsilon. Therefore
Im(conj(q)r)=0.

The normal component of the current has its first possible nonzero term at
order delta^3: the potential order-delta^2 coefficient is
one half of Im(conj(q)r), which vanishes. The tangential component is

\[
\delta^2\operatorname{Im}(\overline q\nabla_\Gamma q)
 +O(\delta^3).
\]

The metric correction to the tangential gradient in normal coordinates changes
only the order-delta^3 term. Consequently

\[
J_U(b+\delta\nu(b))\cdot d
=\delta^2\operatorname{Im}(\overline q\nabla_\Gamma q)(b)\cdot d
 +O(\delta^3),
\]

which proves the assertion. For the fields constructed above the required
smoothness holds by the sphere layer expansions with smooth boundary data;
all the relevant Sobolev orders may be increased in Lemma 1. \(\square\)

# Proposition 5: physical plane incidence implies real-imaginary rank two

## Statement

For any admissible obstacle with connected exterior and its exact total field
U=exp(ikx dot d)+u^s, the restrictions of Re U and Im U to every nonempty
open subset of the exterior are linearly independent over R.

If a nonempty bounded Lipschitz open set Omega in that exterior satisfies
Re U, Im U in H_0^1(Omega), then k^2 is a Dirichlet eigenvalue on Omega of
multiplicity at least two.

## Proof and precise limitation

A real linear dependence on an open set would say that Im(e^{-i theta}U)=0
there for some fixed theta. Solutions of the constant-coefficient Helmholtz
equation are real analytic in the open domain; hence the identity extends to
the connected exterior. One way to obtain this standard local regularity and
identity property is the locally convergent regular spherical-harmonic
Helmholtz expansion in every contained ball, followed by overlapping balls.

An outgoing exterior Helmholtz field in three dimensions has u^s(x)=O(|x|^-1)
uniformly in direction as |x| tends to infinity. This is the usual far-field
expansion, obtainable from an outgoing spherical-harmonic expansion outside a
ball containing the obstacle. At points x=r_n d with
kr_n-theta=pi/2+2pi n, we would have

\[
\operatorname{Im}(e^{-i\theta}U(r_nd))=1+O(r_n^{-1}),
\]

a contradiction. Thus the two real functions are independent. Their
Helmholtz equations and zero H_0^1 traces make them two independent real
Dirichlet eigenfunctions on Omega.

This does not imply multiplicity at least three. The span of the two real
components has dimension exactly two. A higher lower bound would require a
new argument producing further eigenfunctions or another obstruction. No
physical example realizing a bounded such Omega with multiplicity exactly two
is claimed here, so a higher-bound assertion has not been refuted.
\(\square\)

# Theorem 6: exact physical counterexample to universal forward current

## Statement

For every k>0 and d in S^2 there are positive a and epsilon and a unit vector
e perpendicular to d such that

\[
D=B_a(0)\;\cup\;B_\varepsilon\bigl(a(e+d)\bigr)
\]

is an admissible obstacle, and its unique physical sound-soft total field for
the exact coefficient-one incident wave exp(ikx dot d) has J_U dot d<0 in a
nonempty open subset of its exterior.

## Proof

First choose a by Lemma 2 and fix it. Set x_0=a(e+d), V=V_a, and
J=J_V(x_0). Formula (5) gives J dot e<0, so

\[
J_T=J-(J\cdot d)d\ne0.
\]

Write b=|J_T|>0, L=J dot d, and e_T=J_T/b. Choose any t>0 small enough that
tL<b; for example, the particular positive choice

\[
t=\min\left\{\frac12,\frac{b}{2(|L|+b)}\right\}
\]

satisfies tL<=b/2. Define

\[
\omega_* =\frac{d+t e_T}{\sqrt{1+t^2}}.
\]

A direct calculation gives

\[
d\cdot P_{\omega_*}J
=\frac{t^2L-tb}{1+t^2}<0.\tag{20}
\]

Let m be the negative of this quantity, so m>0. Lemma 3 supplies constants
C_1<infinity and epsilon_0>0 such that the dot-d remainder in (12) has
absolute value at most C_1/epsilon for 0<epsilon<epsilon_0. Choose epsilon
small enough that

\[
0<\varepsilon<\varepsilon_0,\qquad
\varepsilon<\frac{a(\sqrt2-1)}4,\qquad
C_1\varepsilon<\frac{3m}{2}.
\tag{21}
\]

The last requirement is automatic if C_1=0. Conditions (20)-(21) and (12) give

\[
\operatorname{Im}\left(\overline{q_\varepsilon}
 \nabla_{\partial B_\varepsilon}q_\varepsilon\right)(\omega_*)\cdot d
\le -\frac{3m}{2\varepsilon^2}<0.\tag{22}
\]

Apply Lemma 4 at b_*=x_0+epsilon omega_*. For sufficiently small positive
delta the exterior point b_*+delta omega_* has J_{U_epsilon} dot d<0.
The strict inequality persists in an open neighborhood of that point.

All admissibility and physical checks are explicit:

1. The center separation is a sqrt(2), and (21) gives a+epsilon<a sqrt(2).
   The two closed balls are disjoint.
2. Their union is bounded and open and has a C-infinity, indeed real-analytic,
   boundary. Disconnectedness of the obstacle and its boundary is allowed by
   the input.
3. The complement of two disjoint closed balls in R^3 is connected. For
   example, any path to a sufficiently large surrounding sphere can be
   perturbed around each encountered ball along its sphere; disjointness
   keeps those detours in the complement.
4. Equation (14) solves the Helmholtz equation outside both balls and vanishes
   exactly on both boundary components because (15) was solved exactly.
5. Equation (7) has incident term exactly exp(ikx dot d) after x=ay,
   tau=ka. Equation (14) only adds outgoing Green layers. Thus the final
   scattered field is outgoing and the incident amplitude remains exactly
   one at the prescribed k,d.
6. The constructed solution is the unique physical one. The standard exterior
   Dirichlet uniqueness statement needed here is: an outgoing homogeneous
   Helmholtz field outside finitely many disjoint smooth bounded obstacles
   with zero boundary trace vanishes when their common exterior is connected.
   Green's identity gives zero imaginary flux through a large enclosing
   sphere; the outgoing spherical-harmonic expansion makes this flux a
   positive sum of squares of outgoing coefficients, so every coefficient
   vanishes. The field is zero outside that sphere and then everywhere in
   the connected exterior by Helmholtz unique continuation. This proof does
   not require connected obstacle boundary or an interior nonresonance
   hypothesis.

No scaling of the incident coefficient or of prescribed physical k was made:
scaling was used only to compute the field near a ball whose radius we were
free to choose. The construction proves the stated physical sign failure.
\(\square\)

## Source audit and reproduction

Native `search_arxiv_theorems` was actually called for the current-sign claim,
the small-added-ball Neumann expansion, and the real-imaginary independence
claim. Raw returned objects are in the helper native `events.jsonl`. Returned
papers concerned different operators/geometries, weak or integrated identities,
or shape perturbations with different hypotheses. None supplied the precise
needed expansion; none is used as a theorem dependency. Missing search support
was not treated as a falsity proof.

Primary fallback sources read were the NIST DLMF pages
[spherical definitions](https://dlmf.nist.gov/10.47),
[explicit formulas](https://dlmf.nist.gov/10.49),
[Wronskians](https://dlmf.nist.gov/10.50),
[power series](https://dlmf.nist.gov/10.53), and
[spherical sums](https://dlmf.nist.gov/10.60). These supported only the discarded
single-sphere formula reconnaissance: n is a nonnegative integer,
j_n is the regular spherical Bessel function, h_n^(1)=j_n+i y_n is the
outgoing spherical Hankel function for the e^{ikr}/r convention, and
P_n is the degree-n Legendre polynomial. The final two-ball proof replaces a
large-order Hankel estimate by the exact kernel argument of Lemma 1.
Source identifiers are NIST DLMF chapter 10, sections 10.47--10.60;
paper_id and arXiv id are not applicable. No research paper was relied on,
so there is no unexamined imported paper proof or unrecorded paper hypothesis.

Two exploratory float scripts and their actual logs are preserved under
`memory/relay001/continuation_011/physical_flux_test/`:

- `scan_sphere.py`, `scan_sphere.log.json`: single-ball boundary phase scan.
- `scan_sphere_bulk.py`, `scan_sphere_bulk.log.json`: single-ball bulk current scan.

They use only Python's standard library. Their samples found no negative
single-sphere current in the sampled ranges and prove no positivity theorem.
They are not interval certificates and play no role in Theorem 6. The first
attempted SciPy import failed with `ModuleNotFoundError`; no environment change
was made. To reproduce these heuristic logs, run either script with the
authorized installed interpreter
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`.

To reproduce the analytic argument, verify the multiplier identities (3),
kernel bounds (4), the exact operator equations (7), (15), and (18), the two
finite derivative calculations (10) and (20), and the boundary Taylor
coefficient in Lemma 4. Choose a first, then omega_*, then epsilon as in
(21), then delta. Every small parameter is selected only after its error
constant has been fixed. No computation is needed to establish the existence
quantifiers.

## First unresolved arrow and RESUME

The completed local candidate is Theorem 6; it is pending author-side native
verification by the controller. It must not be described as final certification.

The one first open mathematical arrow for this helper's original-problem
application is:

\[
\boxed{\text{exact common physical plane-wave field with a putative bounded
zero-boundary region}
\ \Longrightarrow\ \text{a contradiction beyond real-imaginary rank two}.}
\]

Pointwise positivity of J dot d cannot supply that arrow unconditionally,
because Theorem 6 violates it with an actual admissible physical obstacle.
The construction itself does not satisfy the extra antecedent that such a
bounded zero-boundary region exists. Consequently it refutes the general
coercivity assertion, not a positivity assertion conditional on that additional
geometry, and it settles neither original alternative A nor B.

RESUME: submit this complete scoped analytic packet to the fresh native
verifier; retain all reports and repairs. The most review-sensitive steps are
the H^s to H^{s+1} remainder bound in Lemma 1, the physical-gradient scaling
in (18), and the vanishing order of the normal current in Lemma 4. No global
claim or canonical control state has been edited.


# Fresh complete verification boundary

Verify the entire normalized two-disjoint-balls physical backflow theorem and every carrying lemma in the supplied complete proof. Check H^s to H^{s+1} kernel Taylor remainder and derivative bounds, rotation commutation, exact inverses, both layer equations and scaling, smooth background outgoing Dirichlet Green construction, epsilon normal derivative including tangential C1 control, cancellation of the leading normal current by real curvature, and all sequential parameter choices. Preserve the original fixed k,d and coefficient-one plane wave; both sphere boundaries must vanish exactly, with globally outgoing remainder on the connected exterior. This is a strengthened explicit geometry for physical current sign failure, which was already known in our retained smooth-cup construction; do not call general physical backflow new solely because this proof is independent. It gives neither an equal-data obstacle pair nor a bounded region whose whole boundary is a zero set. No numerical scan is a proof premise. The extra real-imaginary rank-two proposition is included and may be checked, but it does not replace verification of Theorem6.


Use AGENTS.md to verify the above proof for the statement.