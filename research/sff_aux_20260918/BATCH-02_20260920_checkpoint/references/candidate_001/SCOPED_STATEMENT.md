# Frozen scoped mathematical bundle: A01 candidate 001

This is a complete verification request for the explicitly scoped propositions below, not a claim to solve original alternative A or B. The task owner authorizes checking complete important scoped statements in this research task. Check all stated hypotheses, every proof, all imported facts and all implications in the supplied report. Unsupported references remain evidence gaps; failed retrieval alone does not prove a mathematical proposition false. Any unjustified item presented as proved must cause a wrong verdict. The report's CONJECTURAL/UNRESOLVED physical bridge and the original global alternatives are intentionally outside the proved bundle. Confirm that no auxiliary field, special geometry, finite mode list or unproved bridge is promoted to the original target. Do not review prior runs or generator memory.

The exact original target fixes the meanings of admissibility and physical data:

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.


# Exact scoped assertions to verify

## Lemma 1 — local phase independence [PROVED]

For every admissible D and every nonempty open V⊂G_D, Re U_D and Im U_D are
linearly independent over R on V.


## Lemma 2 — bounded mismatch chambers with no boundary regularity assumption [PROVED]

Suppose D_1≠D_2 and their full complex far fields agree. For some j,

    E_j=G_j\closure(Ω)

is nonempty. Every connected component C of a nonempty E_j is a bounded open
set, U_j extends continuously to closure(C), vanishes on ∂C, and
Re U_j|_C, Im U_j|_C belong to H¹₀(C).


## Lemma 3 — the spectral obstruction [PROVED]

Under Lemma 2, on every such component C the real Dirichlet eigenspace of
−Δ at k² has dimension at least two. In particular λ₂(C)≤k², where
eigenvalues are counted with multiplicity, and k² is not the simple first
eigenvalue of the connected set C.


## Hostile test 1 — phase and current do not close the spectral argument [PROVED auxiliary example]

Set

    j₁(t)=sin(t)/t²−cos(t)/t,
    q(r)=j₁(kr)/r,
    F(x)=q(|x|)(x₁+i x₂).

The power series j₁(t)=t/3+O(t³) extends F analytically across the origin.
The degree-one spherical harmonic equation gives (Δ+k²)F=0. If α>0 is a
zero of j₁, then F=0 on the sphere r=α/k, while its real and imaginary parts
are independent in the ball. Its conserved current is exactly

    J_F=Im(conj(F)∇F)=q(r)²(−x₂,x₁,0).

It has divergence zero, vanishes on that sphere, and is nonzero inside.
Thus both proposed bridges are REFUTED:

- a complex Dirichlet eigenfunction on a connected smooth domain has a
  constant phase;
- zero boundary current plus divergence-free current implies zero current.

Neither refutation is a counterexample to the physical problem. F=O(1/r)
at infinity, whereas p has modulus one, so F cannot equal p plus an outgoing
scattered field. Removing the exact incoming condition loses decisive data.



## Lemma 4 — phase winding in every nonzero chamber component [PROVED]

Let C be a bounded connected open set and let U∈H¹₀(C;C)∩C⁰(closure(C))
solve (Δ+k²)U=0, with independent real and imaginary parts. For each
connected component V of {x∈C:U(x)≠0}, there is a closed piecewise smooth
curve γ⊂V with

    ∮_γ Im(∇U/U)·dx = 2πm,     m∈Z\{0}.

In particular, V cannot be simply connected. This applies to every chamber
in Lemma 2, without an additional assumption on the chamber boundary.


## Lemma 5 — no constant-phase normal data on a physical boundary patch [PROVED]

For any nonempty relatively open smooth patch S⊂∂D, Re(∂νU_D) and
Im(∂νU_D) are independent over R as functions on S.


## Exact test 2 — two invisible balls for a different incident field

The positive zeros α_n of j₁ are well defined, with at least one in every
interval (nπ,(n+1)π), n≥1, because the endpoint values have opposite signs.
For any two distinct such zeros, set D_n=B_{α_n/k}(0). These balls have
analytic boundaries and connected exteriors. If the incident field were F
from Test 1, then U_n=F and u_n^s=0 solve both scattering problems exactly.
Their scattered far fields are therefore both zero.

This is explicitly an AUXILIARY example, not alternative B. The incident
field has changed. In fact F decays as O(1/r), and its radial factor j₁
contains both incoming and outgoing spherical waves. A coefficient-one
plane wave does not decay; no rotation, scaling, or constant multiplication
repairs this mismatch.



## Exact test 3 — the common zero surfaces are unstable

Define y₁(t)=−cos(t)/t²−sin(t)/t and, away from the origin,

    F_ε(x)=[j₁(kr)+iε y₁(kr)](x₁+i x₂)/r,     ε∈R\{0}.

Direct differentiation gives j₁y₁'−j₁'y₁=1/t²; in particular j₁ and y₁
have no common positive zero. Thus the radial factor of F_ε never vanishes
for r>0. Its entire zero set there is the axis x₁=x₂=0. Each F_ε solves the
Helmholtz equation exactly and converges to F in every C^m norm on any fixed
compact spherical collar excluding the origin as ε→0. Nevertheless every
compact zero sphere has disappeared.

The conclusion that small local Helmholtz errors preserve two complex zero
hypersurfaces is REFUTED. A Runge approximation theorem alone would not
complete the physical construction; an exact coupled constraint is needed.



## Lemma 6 — a plane wave cannot support two concentric zero spheres [PROVED scoped result]

Let 0<a<b. There is no smooth Helmholtz solution U on r>a, continuous with
its needed derivatives up to r=a, which vanishes on both spheres r=a,b and
has U(x)=exp(ikx·d)+outgoing at infinity. Consequently concentric sound-soft
balls of different radii cannot give the original equal far fields, at any k.


## Exact incoming Cauchy constraint for the construction route

For a candidate V solving Helmholtz on the full region r≥R, expand its
Dirichlet and radial Neumann data in an orthonormal spherical harmonic
basis Y_lm as f_lm and g_lm. With j_l,y_l the spherical Bessel functions
and h_l=j_l+i y_l, the exterior radial solutions have the form

    V_lm(r)=a_lm j_l(kr)+b_lm h_l(kr).

The Wronskian j_l y_l'−j_l' y_l=1/z², obtainable from the radial ODE and
the leading sine/cosine asymptotics, yields the exact coefficient formula

    a_lm=i k R² [h_l(kR) g_lm−k h_l'(kR) f_lm].             (IC)

For the coefficient-one plane wave the required values are

    a_lm=4π i^l conj(Y_lm(d))      for every l,m.           (PW)

The formula for the plane wave follows by angular projection (or the
Legendre integral in Lemma 6 and the addition formula). In particular at
each degree l at least one required coefficient is nonzero, since
Σ_m|Y_lm(d)|²=(2l+1)/(4π).

Under the stated full-exterior existence hypothesis, (IC)=(PW) for every
mode is equivalent to V−p being outgoing. Necessity follows from the
radial decomposition. For sufficiency, solve the outgoing exterior
Dirichlet problem with boundary data V−p on r=R. The coefficient identities
give matching normal data. The difference has zero Cauchy data on that
sphere, hence vanishes by local zero extension and unique continuation.
This argument also avoids inferring convergence of an arbitrary formal
mode list without a genuine full-exterior solution.

These infinitely many identities have not been solved simultaneously with
two admissible zero boundaries. Finite-mode examples have zero a_lm for all
large l, so they fail (PW) exactly.



## Coordinate changes and a rejected translation ambiguity [PROVED]

Suppose a construction at k₀,d₀ is available with coefficient-one incidence,
and fix Q∈SO(3) with Qd₀=d, λ=k₀/k, and a∈R³. Its exact image is

    D'=a+λ QD,
    U'(x)=e^{ik a·d} U(Qᵀ(x−a)/λ).

The incident part is exactly exp(ikx·d). The PDE follows by the chain rule;
smoothness, boundedness, and connected exterior are preserved by this
diffeomorphism. For the standard expansion u^s=e^{ik₀r}A/r+O(r^{-2}),
the new far field is

    A'(θ)=λ e^{ik(d−θ)·a} A(Qᵀθ).

This follows from |x−a|=r−θ·a+O(r^{-1}). Thus equal original far fields
remain equal after the common transform, with the amplitude accounted for.
No auxiliary example above has the required original incident part, so this
normalization does not convert it into a target counterexample.

In particular a nonzero translation alone cannot preserve a nonempty
obstacle's full complex far field. Its far field is not identically zero:
otherwise Rellich would give u^s=0, contradicting p≠0 on ∂D. On an open
patch where A≠0, translation equality would imply
e^{ik(d−θ)·a}=1. A continuous linear function θ·a cannot take only values
in a discrete set on an open sphere patch unless a=0. This argument uses
the complex data, not just their modulus.

