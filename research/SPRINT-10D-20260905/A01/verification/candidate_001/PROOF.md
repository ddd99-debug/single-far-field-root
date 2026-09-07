# A01 live research derivation

Status: ACTIVE, original alternatives A and B unresolved. VERIFIER_NOT_RUN.

This file records fresh work in this lane. The original input is preserved verbatim
in `STATEMENT.md`. Labels PROVED below mean an author derivation, not independent
certification. No complete candidate for the original alternatives exists yet.

## Notation and standard analytic inputs

Fix the original k>0 and d in S² and write p(x)=exp(ik x·d). For j=1,2 put
G_j=R³\closure(D_j), U_j=p+u_j^s. Let Ω be the unbounded component of G_1∩G_2.

The following standard facts are used with their indicated hypotheses.

1. Interior analyticity: a distributional solution of (Δ+k²)v=0 on an open
   subset of R³ is real analytic there. On a connected such set, vanishing on
   a nonempty open subset forces vanishing everywhere. The real and imaginary
   parts separately satisfy this real-coefficient equation.
2. Smooth Dirichlet regularity: the exterior solution for a compact C∞
   boundary and smooth Dirichlet data is smooth up to that boundary on each
   bounded part of the closed exterior. In particular U_j and its first
   derivatives are bounded on those bounded parts.
3. Outgoing asymptotics and Rellich: an outgoing Helmholtz solution outside
   a ball in R³ has expansion v(rθ)=e^{ikr}(A(θ)/r+O(r^{-2})) uniformly in θ.
   If A=0, it vanishes outside the ball. One proof expands on that ball into
   spherical harmonics: the radiation condition leaves only h_l^(1)(kr),
   and their nonzero leading outgoing coefficients determine all harmonic
   coefficients of A. Interior analyticity then propagates zero through a
   connected exterior. Applied to u_1^s-u_2^s, this yields U_1=U_2 on Ω.

These are standard PDE/scattering facts, with precise instantiations above;
the main reduction is also explicitly described in Ikehata's public paper,
arXiv:1912.05139, §1.1. That paper has been downloaded and its complete text,
including proofs, read in this workspace. No assertion from a withdrawn
general-uniqueness preprint is used.

## Lemma 1 — local phase independence [PROVED]

For every admissible D and every nonempty open V⊂G_D, Re U_D and Im U_D are
linearly independent over R on V.

Proof. If a Re U_D+b Im U_D=0 on V, real analyticity and connectedness of G_D
give the same equality everywhere in G_D. Along x=t d for sufficiently large t,
the outgoing asymptotic gives

    a cos(kt)+b sin(kt)=O(t^{-1}).

At t=2πn/k, passage to the limit gives a=0. At
t=(π/2+2πn)/k it gives b=0. The coefficient-one incident field is used exactly
here. This argument also excludes any constant-phase nonzero physical total
field on an open subset. ∎

## Lemma 2 — bounded mismatch chambers with no boundary regularity assumption [PROVED]

Suppose D_1≠D_2 and their full complex far fields agree. For some j,

    E_j=G_j\closure(Ω)

is nonempty. Every connected component C of a nonempty E_j is a bounded open
set, U_j extends continuously to closure(C), vanishes on ∂C, and
Re U_j|_C, Im U_j|_C belong to H¹₀(C).

Proof. Smooth domains are regular open: D_j=int(closure(D_j)). Thus equality
of their closures implies equality of the domains. If neither
D_1\closure(D_2) nor D_2\closure(D_1) were nonempty, the closures would be
equal. After choosing j, a nonempty one of these open differences lies in
E_j, because the interior of the other obstacle cannot meet closure(Ω).
Outside a ball containing both obstacles, every point belongs to Ω. Hence
E_j and its components are bounded.

For x∈∂E_j∩G_j one has x∈∂Ω. If such x were also in the other exterior,
a small ball about x would lie in G_1∩G_2 and meet Ω; it would therefore lie
in Ω, a contradiction. Nor can x lie in the interior of the other obstacle,
since x is in closure(Ω). Consequently x lies on the other obstacle's
boundary. Along Ω, U_j equals the other total field; continuity up to that
boundary gives U_j(x)=0. On ∂D_j the value is zero by the physical boundary
condition. A component of an open set has its boundary in the boundary of
that open set, so these observations apply to ∂C.

The smooth boundary regularity of the original obstacle, not of C, gives
bounded U_j and ∇U_j on C. Thus each real component v belongs to H¹(C) and
is continuous on closure(C), with zero boundary value. For ε>0 define

    v_ε=sign(v)(|v|−ε)_+.

Continuity and compactness of closure(C) make its support compactly contained
in C. The Sobolev chain rule gives v_ε∈H¹(C), so interior mollification shows
v_ε∈H¹₀(C). Also v_ε→v in H¹(C): its gradient is
1_{|v|>ε}∇v, and ∇v=0 almost everywhere on {v=0}. Equivalently here, a
nonzero analytic v has a zero set of measure zero. This proves v∈H¹₀(C).
No trace theorem for ∂C was assumed. ∎

## Lemma 3 — the spectral obstruction [PROVED]

Under Lemma 2, on every such component C the real Dirichlet eigenspace of
−Δ at k² has dimension at least two. In particular λ₂(C)≤k², where
eigenvalues are counted with multiplicity, and k² is not the simple first
eigenvalue of the connected set C.

Proof. Each real part solves the Helmholtz equation weakly on C and belongs
to H¹₀(C). Its weak equation extends from compactly supported smooth tests
to H¹₀(C) by density. Lemma 1 gives independence on C. For a bounded open
set, H¹₀(C) has compact embedding into L²(C), by zero extension and the
compact embedding on a containing ball. The min-max principle therefore
applies. The first eigenspace on a connected open set is one-dimensional
and has a strictly positive eigenfunction. These facts give the assertions. ∎

This mechanism is not claimed new: Ikehata §1.1 attributes the independence
of U and its conjugate and the second-eigenvalue improvement to Gintides
(2005). It does not settle the target because no bound on λ₂(C) or on
eigenvalue multiplicity is among the target assumptions.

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

Proof. Suppose instead all periods on a particular V were zero. The map
U/|U|:V→S¹ then has a smooth real phase lift φ:V→R: fix a base point and
integrate the locally exact one-form Im(∇U/U) along paths. Vanishing periods
make this path-independent. Thus U=ρe^{iφ}, ρ=|U|>0 on V. The real equation
implies

    J=Im(conj(U)∇U)=ρ²∇φ,
    div J=0,
    ρ²|∇φ|²≤|∇U|²,
    |∇ρ|²≤|∇U|².

Both energy quantities are integrable on V. Choose a smooth function
χ_ε(s) which is zero for s≤ε, one for s≥2ε, lies in [0,1], and satisfies
|χ_ε'|≤c/ε. The function χ_ε(ρ) arctan(φ) has compact support in V.
Indeed, ρ is continuous, is zero on ∂C and on the internal zero set, and
C is bounded. A limit of points of V with ρ≥ε can neither hit those zero
sets nor another nonzero component. Compact support also ensures this test
has finite derivatives even if φ is unbounded near the omitted zero set.

Testing div J=0 gives

    ∫_V χ_ε(ρ) ρ²|∇φ|²/(1+φ²)
      = −∫_V arctan(φ) ρ² χ_ε'(ρ) ∇φ·∇ρ.

On the support of χ_ε', one has ε<ρ<2ε, hence ρ|χ_ε'|≤2c. The absolute
value of the right side is at most

    πc [∫_{0<ρ<2ε} ρ²|∇φ|²]^{1/2} [∫_V |∇ρ|²]^{1/2}.

It tends to zero by absolute continuity of the integral. Dominated
convergence on the left therefore gives ∇φ=0 throughout V. Then U has
constant phase on a nonempty open subset of C, so real analyticity forces
that phase relation throughout connected C. This contradicts independence.

The winding number of U composed with any closed curve is an integer, and
the integral displayed in the statement is 2π times that integer. If all
such integers were zero, the lift just excluded would exist. ∎

Hostile check: F from Test 1, on a ball or on a shell between consecutive
j₁ zeros, has V equal to that region with its axis removed. Along a circle
around the axis, its phase winds once. Thus the lift hypothesis is essential;
the lemma does not silently infer a lift from the reality of the operator.

## Lemma 5 — no constant-phase normal data on a physical boundary patch [PROVED]

For any nonempty relatively open smooth patch S⊂∂D, Re(∂νU_D) and
Im(∂νU_D) are independent over R as functions on S.

Proof. A real linear relation would produce a real Helmholtz solution
w=a Re U_D+b Im U_D with w=∂νw=0 on S. In a sufficiently small boundary
chart extend w by zero to the obstacle side. Integration by parts shows the
extension solves the same PDE distributionally: both possible boundary
terms vanish. Interior analyticity in the full chart makes the extension
zero there. Unique continuation in connected G_D, followed by Lemma 1,
forces a=b=0. This uses smooth charts, not analyticity of ∂D. ∎

This is a further constraint on a proposed free-boundary construction. It
does not force the two obstacle boundaries to coincide. Test 1 has varying
normal phase, so it does not violate this necessary local condition.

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

Proof. Let P_l be the degree-l Legendre polynomial. Project U onto the zonal
spherical harmonic with axis d:

    f_l(r)=(2l+1)/(4π) ∫_{S²} U(rθ)P_l(d·θ) dθ,
    w_l(r)=r f_l(r).

Using Δ_{S²}P_l(d·θ)=−l(l+1)P_l(d·θ) and integration by parts on S² gives

    −w_l''+[l(l+1)/r²]w_l=k² w_l,
    w_l(a)=w_l(b)=0.

Multiplication by conj(w_l), integration, and taking real parts give

    ∫_a^b (|w_l'|²+[l(l+1)/r²−k²]|w_l|²)dr=0.

For every l with l(l+1)>k²b² the integrand is nonnegative, with a strictly
positive coefficient of |w_l|². Thus w_l=0 on (a,b), and uniqueness of the
radial ODE makes f_l=0 for all r>a.

But the plane-wave contribution to this projection is

    p_l(r)=(2l+1)/2 ∫_{−1}^1 exp(ikr t) P_l(t)dt.

Integration by parts twice, using the polynomial P_l and P_l(±1)=(±1)^l,
gives, for each fixed l,

    p_l(r)=(2l+1)/(2ik r)
             [e^{ikr}−(−1)^l e^{−ikr}]+O(r^{-2}).

The projected outgoing remainder has form A_l e^{ikr}/r+O(r^{-2}).
The coefficient of e^{−ikr}/r in p_l is nonzero. The identity f_l=0 is
therefore impossible: after multiplication by r e^{−ikr}, it would require
a constant plus a nonzero constant times e^{−2ikr} to tend to zero. Take
two sequences of r with the latter exponential equal to 1 and −1. This
proves the assertion. For concentric balls, equality of far fields gives
the common total field outside the larger ball; continuity and continuation
of the smaller-ball solution give the two zero spheres required above. ∎

This is an exact all-mode argument, not finite-mode matching. The arbitrarily
large degrees of the incident plane wave are the decisive feature. The
extension to a general chamber is unproved: general boundaries do not
preserve spherical harmonic subspaces. A finite-dimensional Dirichlet
eigenspace is not the same thing as a space of fields with finite angular
support about a fixed origin.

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

## Three mechanisms under investigation

P1, selected: spectral chambers and conserved current. Lemmas 1–5 are
established. The current-only bridge failed the exact hostile test; the
replacement derives a necessary nonzero winding period in every nonzero
component of a chamber. The physical incoming condition has not yet been
shown to exclude these bounded circulation regions.

P2: construct two compact zero surfaces of one field and enforce incoming
part p. The exact shell model succeeds for a different incident field.
Test 3 refutes automatic persistence under approximation, and Lemma 6
rules out transferring the concentric-sphere geometry to plane incidence.
The unresolved exact system is (IC)=(PW) together with two zero boundaries.

P3: continue/glue the fields and locate their singularities. Equality on Ω
does not automatically give equality on bounded components of G_1∩G_2.
Even successful continuation can leave singularities in the intersection
of the obstacles, so an entire-outgoing contradiction needs additional work.

## Public sources read so far

- Masaru Ikehata, *On uniqueness in the inverse obstacle problem via the
  positive supersolutions of the Helmholtz equation*, Inverse Problems
  28 (2012), 035007; paper_id `Ikehata-2012`, arXiv `1912.05139`.
  Local files: `downloads/A01_fresh_20260908/1912.05139.pdf` and `.txt`.
  Lemma 2.1: if a real positive C² function v on an open Ω satisfies
  Δv+k₀²v≤0, U is a bounded connected open set with closure(U)⊂Ω, and
  0<k≤k₀, then any u∈C²(U)∩C⁰(closure(U)) with (Δ+k²)u=0 and u|∂U=0
  is zero. Its proof uses div(v²∇(u/v))=vΔu−uΔv and the maximum principle.
  Proposition 1.1 identifies existence of a positive supersolution on a
  bounded connected Ω with k²≤λ₁(Ω). Thus its additional hypothesis
  cannot be supplied for arbitrary target obstacles merely by choosing v.
- Genqian Liu, arXiv `1610.03237v8`, primary abstract/history page checked.
  The author withdrew it and reports a gap in the main proof. It supplies
  no proof dependency here. The first PDF retrieval failed because the
  current version has no PDF; retrieval failure alone was not treated as
  evidence of a mathematical error.

## Current first unresolved implication

CONJECTURAL: the exact physical incoming condition U=p+outgoing prevents
all bounded mismatch chambers arising in Lemma 2, even when their Dirichlet
eigenspace at k² has dimension at least two and each nonzero component has
the nontrivial phase winding required by Lemma 4.

This is an obligation, not a proved theorem. The exact next action is to
analyze (IC)=(PW) for the Cauchy traces of a two-boundary Dirichlet chamber
without spherical symmetry: either prove a range obstruction that excludes
the specified coefficient vector or construct an exact chamber and physical
exterior continuation realizing it. A local Helmholtz approximation, a
spectral multiplicity count, or a finite list of matched modes will not
discharge that action.

## Dependency map at this checkpoint

| ID | Content | Status | Depends on |
|---|---|---|---|
| S1 | Smooth boundary regularity, interior analyticity | CITED_WITH_VERIFIED_HYPOTHESES (standard PDE) | Original smooth exterior |
| S2 | Outgoing asymptotics and zero-far-field Rellich implication | PROVED by standard spherical expansion, details to be expanded if terminal | Original outgoing condition |
| L1 | Phase independence on every exterior open set | PROVED | S1, S2, coefficient-one plane wave |
| L2 | Arbitrary-boundary mismatch chamber, H¹₀ membership | PROVED | S1, S2, equal far fields |
| L3 | Multiplicity at least two | PROVED | L1, L2, variational spectral facts |
| L4 | Nonzero phase period in every nonzero chamber component | PROVED | L3 independence, compact phase test |
| L5 | Boundary normal trace independence | PROVED | S1, L1, zero extension of zero Cauchy data |
| L6 | No two concentric zero spheres for plane incidence | PROVED, scoped | Angular ODE, positivity at high degree, incoming asymptotic |
| X1 | Nonconstant-phase circulating ball eigenfunction | PROVED auxiliary | Explicit j₁ computation |
| X2 | Two invisible balls for the changed incident field F | PROVED auxiliary | X1, two exact j₁ zeros |
| X3 | Small Helmholtz perturbation destroys common zero surfaces | PROVED auxiliary | Explicit j₁,y₁ Wronskian |
| F1 | Selfadjointness/current-only uniqueness bridge | REFUTED | X1 |
| F2 | Approximation preserves the required zero hypersurfaces | REFUTED | X3 |
| IC | Exact incoming Cauchy coefficients | PROVED equivalence under full exterior existence | Radial ODE, Wronskian, exterior uniqueness |
| B1 | Exact physical incoming condition excludes every mismatch chamber | CONJECTURAL | No proof |
| A/B | Original complete alternatives | UNRESOLVED | B1 or a full physical construction |

Verification status: VERIFIER_NOT_RUN. No `blueprint_verified.md` exists.
