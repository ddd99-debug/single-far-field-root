# A01 consolidated result — scoped native pass; original unresolved

Original alternatives A and B: UNRESOLVED. The actual native candidate_001
verdict is wrong, with zero critical errors and one gap. Its rejected proof,
scoped statement, JSON and receipt remain unchanged in feedback/candidate_001.
The first statement receipt hashes LF-normalized text; the supplied file
uses CRLF. Normalizing only line endings exactly reproduces its receipt hash.

This current complete scoped bundle repairs the standalone L4 boundary
hypothesis and includes all later topology, incoming-data, auxiliary-kernel
and unitary-operator results. Actual native candidate_002 returned **correct**,
with **zero critical errors and zero gaps**, for the entire scoped bundle.
The exact scope and proof are SCOPED_STATEMENT.md and SCOPED_PROOF.md.
This scoped pass proves neither original A nor B. The frozen proof below is
byte-identical to the proof actually submitted; its submission-time wording
has been retained. The actual returned JSON is verification.json, with all
request/proof/response artifacts under verification/candidate_002/. The
first rejection and its repair are documented in VERIFICATION_HISTORY.md
and REPAIR_NOTES.md. No original blueprint_verified.md is produced.

中文概览：实际核验已完整通过 18 项限定主张及其依赖关系；首次拒绝原样
保留。修复明确区分 H¹₀ 与逐点边界值，并未给物理障碍物增加假设。
原问题 A、B 及真实几何与指定入射数据的兼容性环节仍未解决。形式化状态
为 DEFERRED_WITH_EXPLICIT_INTERFACES，无 Lean 或完整 PDE 形式化完成声明。
详见 OVERVIEW_ZH.md 和 FORMALIZATION_BOUNDARY.md。

The strongest physical necessary condition remains: every nonempty bounded
mismatch chamber of a hypothetical distinct equal-data pair has two
independent real Dirichlet eigenfunctions at k², and every nonzero-field
component has a closed curve with nonzero integer phase winding. L2 proves
pointwise boundary zero directly; the corrected L4 uses that explicit fact.

# Complete proof of the explicitly scoped A01 bundle

The scoped statement is reproduced as the last theorem below. Supporting
results and hypotheses precede it. Original A/B are not asserted. PROVED
labels identify this proof's claims and do not import an older verifier pass.

## Notation and standard analytic inputs

Fix the original k>0 and d in S² and write p(x)=exp(ik x·d). For j=1,2 put
G_j=R³\closure(D_j), U_j=p+u_j^s. Let Ω be the unbounded component of G_1∩G_2.

An admissible D is a bounded open set with C∞ boundary in the usual smooth
domain sense and connected exterior G_D. Neither D nor its boundary is
assumed connected. U_D solves (Δ+k²)U_D=0 in G_D, is zero on ∂D, and U_D−p
is outgoing. The incident coefficient is one and the same far-field
normalization is used for every obstacle. No geometric size, topology,
symmetry, analyticity, or spectral simplicity condition is added.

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
4. Variational Dirichlet spectrum: on a bounded open set C, the form
   ∫_C|∇v|² on H¹₀(C) defines a positive selfadjoint operator with compact
   resolvent. Its ordered eigenvalues, with multiplicities, satisfy the
   min-max principle. If C is connected, its first eigenspace is
   one-dimensional and has a strictly positive real eigenfunction. No
   regularity of ∂C is required. Here boundedness gives compactness through
   zero extension to a ball, and connectedness is supplied by taking a
   connected component of E_j.
5. Spherical harmonic facts: the degree-l harmonics are eigenspaces of
   −Δ_{S²} with eigenvalue l(l+1), dimension 2l+1, and together form a
   complete orthonormal basis of L²(S²). Their addition kernel is
   Σ_mY_lm(θ)conj(Y_lm(ω))=(2l+1)P_l(θ·ω)/(4π), with P_l(1)=1 and
   P_l(−1)=(−1)^l. These facts also fix the harmonic normalization in (IC).

These are standard PDE/scattering facts, with precise instantiations above;
the main reduction is also explicitly described in Ikehata's public paper,
arXiv:1912.05139, §1.1. That paper has been downloaded and its complete text,
including proofs, read in this workspace. No assertion from a withdrawn
general-uniqueness preprint is used.

# lemma L1 — local phase independence [PROVED]

## statement
For every admissible D and every nonempty open V⊂G_D, Re U_D and Im U_D are
linearly independent over R on V.

## proof
 If a Re U_D+b Im U_D=0 on V, real analyticity and connectedness of G_D
give the same equality everywhere in G_D. Along x=t d for sufficiently large t,
the outgoing asymptotic gives

    a cos(kt)+b sin(kt)=O(t^{-1}).

At t=2πn/k, passage to the limit gives a=0. At
t=(π/2+2πn)/k it gives b=0. The coefficient-one incident field is used exactly
here. This argument also excludes any constant-phase nonzero physical total
field on an open subset. ∎

# lemma L2 — bounded mismatch chambers with no boundary regularity assumption [PROVED]

## statement
Suppose D_1≠D_2 and their full complex far fields agree. For some j,

    E_j=G_j\closure(Ω)

is nonempty. Every connected component C of a nonempty E_j is a bounded open
set, U_j extends continuously to closure(C), vanishes on ∂C, and
Re U_j|_C, Im U_j|_C belong to H¹₀(C).

## proof
 Smooth domains are regular open: D_j=int(closure(D_j)). Thus equality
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

# lemma L3 — the spectral obstruction [PROVED]

## statement
Under Lemma 2, on every such component C the real Dirichlet eigenspace of
−Δ at k² has dimension at least two. In particular λ₂(C)≤k², where
eigenvalues are counted with multiplicity, and k² is not the simple first
eigenvalue of the connected set C.

## proof
 Each real part solves the Helmholtz equation weakly on C and belongs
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

## Hostile test 0 — the exact boundary-inference defect and its repair

This test expands the actual native candidate_001 finding. Choose a zero
ball B_R from Test 1 and an interior point x_* with F(x_*)≠0. Set
C=B_R\{x_*}. This is bounded, connected and open in R³. The restriction
of F is analytic on C, continuous on closure(C), and has independent real
and imaginary parts there. Its continuous boundary value at x_* is nonzero.

Here is a direct proof of H¹₀(C) membership, requiring no black-box capacity
theorem. On the smooth ball F∈H¹₀(B_R). Choose smooth η_ε with η_ε=0 on
B_ε(x_*), η_ε=1 outside B_{2ε}(x_*), 0≤η_ε≤1, and
|∇η_ε|≤c/ε, with B_{2ε}(x_*) compactly inside B_R. Since F and ∇F are
bounded on this ball, the product rule and its volume O(ε³) give

    ||Fη_ε−F||²_{L²(B_R)} ≤ C ε³,
    ||∇(Fη_ε−F)||²_{L²(B_R)} ≤ C(ε³+ε).

For fixed ε, multiply C_c^∞(B_R) approximants to F by η_ε. They are
compactly supported in C and converge in H¹ to Fη_ε. Hence
Fη_ε∈H¹₀(C). The displayed convergence shows F|_C∈H¹₀(C).
Independence follows, for example, by analytically continuing any putative
real linear relation from the nonempty open C into B_R and using Test 1.

Thus H¹₀(C) and continuity on closure(C) do not imply pointwise zero on
all of ∂C. This refutes the inference in the rejected proof, not its
winding conclusion. The repaired L4 explicitly assumes the missing
pointwise condition. L2 supplies it directly for every physical chamber,
so the L1–L4 physical consequence retains its original hypotheses. ∎

# lemma L4 — phase winding in every nonzero chamber component [PROVED]

## statement
Let C be a bounded connected open set and let U∈H¹₀(C;C)∩C⁰(closure(C))
solve (Δ+k²)U=0, with independent real and imaginary parts, and assume
**U=0 pointwise on every point of ∂C**. This is an explicit hypothesis,
not an inference from H¹₀ membership. For each
connected component V of {x∈C:U(x)≠0}, there is a closed piecewise smooth
curve γ⊂V with

    ∮_γ Im(∇U/U)·dx = 2πm,     m∈Z\{0}.

In particular, V cannot be simply connected. This applies to every chamber
in Lemma 2 because that lemma separately proves pointwise boundary
vanishing. No regularity assumption on the chamber boundary is added.

## proof
 Suppose instead all periods on a particular V were zero. The map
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

Hostile check: F from Test 1, on the ball at the first positive j₁ zero
or on a shell between consecutive positive j₁ zeros, has V equal to
that region with its axis removed. Along a circle
around the axis, its phase winds once. Thus the lift hypothesis is essential;
the lemma does not silently infer a lift from the reality of the operator.

# lemma L5 — no constant-phase normal data on a physical boundary patch [PROVED]

## statement
For any nonempty relatively open smooth patch S⊂∂D, Re(∂νU_D) and
Im(∂νU_D) are independent over R as functions on S.

## proof
 A real linear relation would produce a real Helmholtz solution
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

# lemma L6 — a plane wave cannot support two concentric zero spheres [PROVED scoped result]

## statement
Let 0<a<b. There is no Helmholtz solution U∈C²({r≥a}), locally up to
the boundary, which vanishes on both spheres r=a,b and
has U(x)=exp(ikx·d)+outgoing at infinity. Consequently concentric sound-soft
balls of different radii cannot give the original equal far fields, at any k.

## proof
 Let P_l be the degree-l Legendre polynomial. Project U onto the zonal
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

For a genuine C² Helmholtz solution V on the full closed region r≥R,
locally smooth up to that sphere, expand its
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
Dirichlet problem with boundary data V−p on r=R. Such an outgoing
solution W exists for every smooth datum on a sphere: its coefficients
are f^W_lm h_l(kr)/h_l(kR). The denominator is nonzero for real kR>0,
because j_l and y_l have nonzero Wronskian and cannot vanish together.
The usual smooth exterior Dirichlet construction, or its convergent
spherical series, supplies W. Since the incoming coefficient of V−p
is zero in every mode, the displayed Wronskian formula forces its
normal coefficient to equal k h_l'(kR)f^W_lm/h_l(kR). Thus W and
V−p have matching normal data in every mode, hence as smooth functions. The difference has zero Cauchy data on that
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

## Exact test 4 — analytic obstacles can have a disconnected common exterior

Write z=x₃ and define

    D_+={x:(|x|²−4)²+(z−2)²<9},
    D_-={x:(|x|²−4)²+(z+2)²<9}.

These are bounded open sets with real-analytic regular boundaries. To check
regularity for D_+, set F=(|x|²−4)²+(z−2)². A critical point must either
have |x|²=4 and z=2, or lie on the z-axis. The first case is the point
(0,0,2). On the axis,

    q(z)=(z²−4)²+(z−2)²=z⁴−7z²−4z+20,
    q'(z)=2(z−2)(2z²+4z+1).

The three critical values are 0 and 71/4±2√2. None is 9. Therefore ∇F≠0
on F=9, giving an analytic boundary and closure(D_+)={F≤9}.

Its exterior {F>9} is connected. At a fixed z, use s=x₁²+x₂²≥0. The
function F=(s+z²−4)²+(z−2)² is a quadratic with a single minimum in s.
From a point where F>9, either increasing s all the way to infinity stays
in {F>9}, or decreasing s to zero does so. In the latter case the reached
axis point has q(z)>9. The critical values just computed show that {q<9}
is one bounded interval about z=2: the other local minimum has value
71/4−2√2>9. Each component of {q>9} therefore extends to one end of the
axis. The point can escape to infinity without crossing the obstacle.
Outside a sufficiently large ball all such escape paths join. Reflection
in z=0 proves the same assertions for D_-.

On |x|=2, D_+ contains every point with z>−1, and D_- every point with
z<1. Their union contains the whole sphere. The origin is in both
exteriors, since both defining expressions equal 20 there. Every path from
the origin to infinity crosses the sphere, so the common exterior has a
bounded component. This is an exact REFUTATION of connectedness of the
common exterior inferred only from connectedness of each exterior.

No far-field equality is asserted for this pair. It is a geometry test in
the original admissible class, not alternative B.

## What the continuation mechanism does prove

If closure(D₁) and closure(D₂) are disjoint, at least one obstacle is
nonempty, and G₁∩G₂ is connected, equal
far fields would give U₁=U₂ throughout the overlap. The fields would glue
on G₁∪G₂=R³. Their common scattered part would be an entire outgoing
Helmholtz solution. Green's identity on a ball gives zero imaginary
outward flux; the outgoing asymptotics identify its limiting flux with
k∫|A|², hence A=0. Rellich and continuation make the scattered part zero,
contradicting the nonvanishing plane wave on a nonempty boundary.
At a boundary point of that obstacle, disjointness of the closures
puts a neighborhood in the other exterior, so the glued entire field
indeed takes the limiting zero Dirichlet value there.

This gluing proof fails in the general geometry at two distinct points:
equality in bounded overlap components is not supplied by the far field,
and the union of the exteriors omits closure(D₁)∩closure(D₂). Even a field
which successfully continues there need not be entire if that intersection
is nonempty.

## Auxiliary kernel X5 — a missing incident column

Reciprocity does not remove the missing data. The auxiliary kernel

    H(θ,d')=(1+θ·d)(1−d'·d)

is nonzero and real analytic, satisfies H(θ,d')=H(−d',−θ), and has
H(θ,d)=0 for every θ. Thus analyticity and the reciprocity identity alone
do not determine every incident column from one. H is not asserted to be
a difference of physical obstacle far fields.

## Exact test 5 — smooth Cauchy data need not give a smooth incoming density

In the Herglotz convention p_g(x)=∫_{S²}e^{ikx·ω}g(ω)dω, the specified
plane wave corresponds to the point mass g=δ_d. This correspondence is
unique among distributions: angular projection of p_g on a sphere
gives 4πi^l j_l(kr) times the harmonic coefficient of g. If p_g=p for
all x, choose, for each fixed l, a radius where j_l(kr)≠0. Every harmonic
coefficient of g then equals that of δ_d. Completeness on smooth tests,
whose harmonic series converge with every derivative, determines the
distribution. A nonzero L² function cannot be supported on the one-point
set {d}; hence δ_d is not represented by an L² density. Its Dirichlet and Neumann
data on every finite sphere are analytic, while δ_d is not an L² density.
This directly refutes the inference that analytic Cauchy traces make the
incoming density smooth. In (IC), inversion amplifies high degrees; the
rapid decay of finite-radius plane-wave coefficients is compatible with
the incoming vector (PW), whose squared degree-l norm is
(4π)²Σ_m|Y_lm(d)|²=4π(2l+1), and therefore is not square summable.

## Exact test 6 — even finite kernel, positivity, reciprocity and unitarity are insufficient angular constraints

The following is an AUXILIARY operator construction; it does not realize
an obstacle or change the original physical conclusion.

On S² fix t>0 and let T=e^{tΔ_{S²}}. Its harmonic multipliers are
e^{-t l(l+1)}>0, so it is injective on distributions. Its kernel is

    H_t(θ,ω)=Σ_{l≥0}(2l+1)/(4π)e^{-t l(l+1)}P_l(θ·ω).

The Gaussian decay in l makes this a real-analytic kernel: in a bounded
complex neighborhood of S²×S² the polynomial P_l(z·w) is bounded by
C_0 C_1^l (the elementary Legendre recurrence gives such an exponential
bound). The factor e^{-t l(l+1)} dominates it. Thus the series converges
normally in that neighborhood, defining a holomorphic extension.
A distribution has polynomially bounded harmonic coefficients; the
positive heat multipliers make its image smooth and determine all its
coefficients injectively. Completeness for smooth test functions then
proves the asserted injectivity on distributions. Let p₁=d,
p₂=−d, let Φc=c₁δ_{p₁}+c₂δ_{p₂}, and set

    G_ij=H_t(p_i,p_j),
    A=T−(TΦ)G^{-1}(Φ* T).

Here Φ* acts by evaluation on a smooth function. Kernels act on
distributions by the complex-linear distribution pairing in the input
variable; on functions this is the usual surface integral. The adjoint
identity used below is on L², where the heat kernel is real symmetric.
G is positive definite:
for c≠0, c*Gc=||T^{1/2}Φc||²>0, using injectivity of T^{1/2} on
distributions and independence of the two point masses. Thus A is well
defined with a real symmetric analytic kernel. It commutes with the
antipodal map Jf(θ)=f(−θ), because T does and the two-point set is invariant.

Let P be the L² orthogonal projection onto the span of
T^{1/2}δ_{p₁}, T^{1/2}δ_{p₂}. Then, on L²,

    A=T^{1/2}(I−P)T^{1/2},     0≤A≤T,     ||A||≤1.

On distributions Au=0 is equivalent to

    T[u−ΦG^{-1}(Φ*Tu)]=0.

Injectivity of T gives

    ker_{D'} A=span{δ_d,δ_{−d}}.

Conversely those point masses lie in the kernel by the definition of G.
Consequently A is injective on L² and its distributional kernel has exactly
dimension two. Positivity and analytic smoothing have not excluded a
singular plane-wave incoming density.

There is also a unitary version. Put S₁=I and S₂=e^{iA} on L². They are
distinct unitary operators. Indeed A is nonzero, positive and compact with
norm at most one, so it has positive eigenvalues in (0,1], on which
e^{iA} differs from I. The difference K=S₂−I has an analytic kernel and thereby acts on every
distribution. The extensions of S₁,S₂ to distributions mean I and I+K.
They are asserted unitary only on L². To
see analyticity without merely asserting it, extend the analytic kernel
of A to a fixed complex neighborhood of the real spheres. For n≥2 the
kernel of A^n is bounded there by a constant times ||A||^{n−2}, by pairing
the two extended outside kernels in L² with A^{n−2} between them. More explicitly, if the L² norms of A(z,·) and A(·,w) are bounded
by C there, Cauchy–Schwarz bounds the bilinear pairing by
C²||A||^{n−2}. The exponential series therefore converges normally
on that neighborhood, including all derivatives on smaller ones.
This also justifies its action and the power-series identities on
distributions of any fixed finite order.

All powers of A have symmetric kernels and commute with J, so

    K(θ,ω)=K(ω,θ)=K(−ω,−θ).

The latter is the acoustic reciprocity symmetry. Moreover Kδ_{±d}=0.
Its distributional kernel is still exactly the two-dimensional space
above: write K=Q(A)A, where Q(s)=(e^{is}−1)/s and Q(0)=i. If Ku=0,
then Au is smooth and Q(A)Au=0 in L². The continuous function Q has
no zero on [0,1] (including Q(0)=i); its modulus has a positive minimum
there. The spectral theorem makes Q(A) boundedly invertible on L²,
so Au=0. Conversely Aδ_{±d}=0 forces Kδ_{±d}=0 term by term.

Thus even nontrivial unitary operators with analytic reciprocal difference
kernels and a finite-dimensional distributional nullspace can agree on
the exact point-mass incoming columns. This REFUTES a proposed proof
bridge based only on those angular properties. The missing condition is
realization by the physical sound-soft exterior problem and its common
Dirichlet chamber. No such realization has been constructed here.

## Public sources and applicability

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
- Plamen Stefanov and Gunther Uhlmann, *Local uniqueness for the fixed
  energy fixed angle inverse problem in obstacle scattering*, Proc. Amer.
  Math. Soc. 132 (2004), 1351–1354, DOI `10.1090/S0002-9939-03-07363-5`;
  paper_id `Stefanov-Uhlmann-2004`, theorem_id `Theorem 1`, arXiv id not
  supplied by the read source. Public author PDF:
  `https://www.math.purdue.edu/~stefanov/publications/obst.pdf`.
  Downloaded as `downloads/A01_fresh_20260908/stefanov_uhlmann_2004.pdf`,
  with its entire extracted `.txt` read, including all proofs.
  Complete statement used for comparison: fix k₀>0 and θ₀∈S^{n−1}, n≥2.
  Let O₋⊂O₊ be compact C² obstacles with connected complements and
  Vol(O₊\O₋)<ω_n k₀^{-n}, where ω_n is the unit-ball volume. If compact
  C² obstacles O₋⊂O_j⊂O₊, j=1,2, with connected complements have equal
  scattering amplitudes at k₀,θ₀ for all observation directions, then
  O₁=O₂. In the current notation O_j=closure(D_j). Their proof uses a
  lower volume estimate on a mismatch chamber and checks that even hidden
  bounded pockets lie inside the fixed outer envelope. The target supplies
  no envelopes with a small volume difference. This is a local uniqueness
  result, not a black-box resolution of alternative A.

## Complete scoped dependency map

PROVED below means asserted by the supplied derivation and submitted for
fresh independent checking; it does not import a pass from candidate_001.
Standard theorem interfaces are CITED_WITH_VERIFIED_HYPOTHESES in the
mathematical applicability sense, not claims of Lean/kernel verification.

| ID | Claim | Status | Dependencies |
|---|---|---|---|
| S1 | Interior analyticity/UCP and smooth exterior boundary regularity | CITED_WITH_VERIFIED_HYPOTHESES | Constant-coefficient Helmholtz; original smooth boundary |
| S2 | Outgoing asymptotics, Rellich, outgoing sphere Dirichlet existence | CITED_WITH_VERIFIED_HYPOTHESES | k>0, genuine exterior solution, harmonic expansion |
| S3 | Dirichlet form spectrum, simple first eigenvalue | CITED_WITH_VERIFIED_HYPOTHESES | Bounded connected open C, H¹₀ form |
| S4 | Sphere harmonics, Sobolev chain rule, Hilbert spectral theorem | CITED_WITH_VERIFIED_HYPOTHESES | Explicit domains and operators below |
| L1 | Physical local phase independence | PROVED | S1,S2, coefficient-one plane wave |
| L2 | Chambers, pointwise zero boundary, H¹₀ membership | PROVED | S1,S2, regular-open obstacles, equality of far fields |
| L3 | Dirichlet multiplicity at least two | PROVED | L1,L2,S3 |
| X1 | Circulating complex ball eigenfunction | PROVED auxiliary | Explicit j₁, degree-one harmonic ODE |
| X0 | H¹₀ does not force pointwise boundary zero | PROVED auxiliary | X1, explicit puncture cutoff estimate |
| L4 | Nonzero phase period with explicit pointwise zero boundary | PROVED, repaired scope | Analyticity, finite energy, compact phase test; physical application uses L1 and L2 pointwise boundary property |
| L5 | Boundary normal phase independence | PROVED | L1,S1, zero Cauchy extension |
| X2 | Changed-incident invisible balls | PROVED auxiliary | X1, distinct j₁ zeros |
| X3 | Destruction of complex zero spheres | PROVED auxiliary | Explicit j₁,y₁ Wronskian |
| L6 | No two concentric physical zero spheres | PROVED scoped | S4, radial energy, nonzero high-degree incoming modes |
| IC | All-mode incoming equivalence | PROVED under full exterior existence | Radial Wronskian, harmonic completeness, S1,S2 |
| TR | Exact transforms and no translation ambiguity | PROVED | Chain rule, S2, nonempty obstacle for last part |
| X4 | Disconnected common exterior in admissible geometry | PROVED geometry-only | Explicit critical values and escape paths |
| GL | Disjoint-closure/connected-overlap exclusion | PROVED scoped | S1,S2, entire gluing, flux identity |
| X5 | Reciprocal analytic kernel with zero column | PROVED auxiliary | Explicit polynomial identity |
| X6 | Analytic traces with singular incoming density | PROVED auxiliary | Plane wave, harmonic completeness and measure-zero support |
| X7 | Positive analytic operator with exact point-mass kernel | PROVED auxiliary | Heat harmonic series, Gram positivity, finite-rank projection |
| X8 | Distinct unitary pair with exact point-mass difference kernel | PROVED auxiliary | X7, spectral theorem, normally convergent exponential kernel |
| F0 | H¹₀ plus continuity implies all pointwise boundary values zero | REFUTED | X0 |
| F1 | Selfadjointness/current alone forces constant phase/zero current | REFUTED | X1 |
| F2 | Local approximation preserves complex zero surfaces | REFUTED | X3 |
| F3 | Individual exterior connectedness implies common connectedness | REFUTED | X4 |
| F4 | Angular analyticity/reciprocity recover other incidences | REFUTED | X5 |
| F5 | Analytic traces force smooth incoming density | REFUTED | X6 |
| F6 | Positivity, finite distribution kernel, analytic reciprocal unitarity exclude δ_d | REFUTED | X7,X8 |
| B1 | Physical compatibility excludes all realized mismatch chambers | CONJECTURAL, outside scoped theorem | No proof |
| A/B | Original alternatives | UNRESOLVED, outside scoped theorem | B1 or an exact physical construction still needed |

# theorem SCOPED — complete repaired bundle

## statement
# Complete scoped statement: A01 repair bundle

Scope: the assertions L1–L6, IC, TR, GL and X0–X8 below, including their
stated consequences. This is not either original alternative A or B.
The complete original problem is separately preserved verbatim in STATEMENT.md.
All auxiliary examples remain auxiliary; no physical realization is asserted
for X1–X3 or X5–X8. X4 asserts admissible geometry only, without equal data.

## Definitions

Fix k>0 and d∈S². An admissible obstacle D⊂R³ is a bounded open set with
C∞ boundary in the usual smooth-domain sense and connected exterior
G_D=R³\closure(D). D and ∂D need not be connected. Write
p(x)=exp(ikx·d), U_D=p+u_D^s for its physical sound-soft Helmholtz solution,
with U_D=0 on ∂D and u_D^s outgoing. The incident coefficient is one.
Use u_D^s(rθ)=e^{ikr}A_D(θ)/r+O(r^{-2}) for the fixed far-field normalization.
For two obstacles write G_j=G_{D_j}, U_j=U_{D_j}, let Ω be the unbounded
component of G_1∩G_2, and set E_j=G_j\closure(Ω).

H¹₀(C) is the H¹ closure of C_c^∞(C). Eigenvalues of the real Dirichlet
form on H¹₀(C) are ordered with multiplicity. A pointwise boundary value
of a continuous function means its actual continuous representative,
not merely a Sobolev trace. Distributions on S² are complex distributions;
δ_p is evaluation at p. Harmonics Y_lm are orthonormal for surface measure
with total area 4π, with eigenvalue l(l+1) and −l≤m≤l.

## Physical necessary conditions and scoped exclusions

**L1.** For every admissible D, Re U_D and Im U_D are linearly independent
over R on every nonempty open subset of G_D.

**L2.** If D_1≠D_2 and A_{D_1}=A_{D_2} on S², some E_j is nonempty.
Every connected component C of every nonempty E_j is bounded and open.
U_j|_C extends continuously to closure(C), is zero pointwise on all of ∂C,
and belongs to H¹₀(C;C). No regularity of ∂C is required.

**L3.** Under L2, the real Dirichlet eigenspace on each C at k² has
dimension at least two. Thus λ₂(C)≤k², and k² is not the first eigenvalue
of this connected set.

**L4 (repaired scope).** Let C⊂R³ be bounded, connected and open. Suppose
U∈H¹₀(C;C)∩C⁰(closure(C)) solves (Δ+k²)U=0 distributionally, has independent
real and imaginary parts, and **U=0 pointwise on every point of ∂C**.
For every connected component V of {x∈C:U(x)≠0}, there is a closed
piecewise smooth curve γ⊂V such that

    ∮_γ Im(∇U/U)·dx=2πm,  m∈Z\{0}.

Consequently V is not simply connected. L2 supplies the explicit pointwise
condition for every physical chamber, so this application adds no assumption
to the original obstacle class. The weaker standalone boundary hypothesis
from the first rejected candidate is not asserted here.

**L5.** On every nonempty relatively open smooth patch S⊂∂D,
Re(∂νU_D) and Im(∂νU_D) are linearly independent over R.

**L6.** If 0<a<b, there is no U∈C²({|x|≥a}) (locally up to the boundary)
solving Helmholtz for |x|>a, zero on both spheres |x|=a,b, with U−p
outgoing. In particular concentric sound-soft balls of different radii
cannot have equal full complex far fields for this plane wave.

**IC.** Let R>0 and let V be a genuine C² Helmholtz solution on the full
closed exterior |x|≥R, locally smooth there. Let f_lm,g_lm be its
Dirichlet and radial Neumann harmonic coefficients on |x|=R. Set
h_l=j_l+i y_l, the outgoing spherical Hankel function. For r≥R its radial
coefficient is uniquely a_lm j_l(kr)+b_lm h_l(kr), where

    a_lm=i k R²[h_l(kR)g_lm−k h_l'(kR)f_lm].

V−p is outgoing if and only if

    a_lm=4π i^l conj(Y_lm(d)) for every l,m.

At every degree l at least one required coefficient is nonzero. This
equivalence assumes an actual solution on the full exterior, not a formal
list of modes or arbitrary Cauchy data.

**TR.** For an admissible solution at k₀,d₀, let Q∈SO(3), Qd₀=d,
λ=k₀/k and a∈R³. Then D'=a+λQD and
U'(x)=e^{ik a·d}U(Qᵀ(x−a)/λ) are admissible at k,d, with coefficient-one
incidence and far field A'(θ)=λe^{ik(d−θ)·a}A(Qᵀθ). Common transforms
preserve equality of far fields. A nonempty obstacle's full complex far
field cannot be invariant under a nonzero translation of that obstacle.

**GL.** If two admissible obstacles have disjoint closures, at least one
is nonempty, and G_1∩G_2 is connected, their full complex far fields cannot
be equal for the specified plane wave.

## Exact auxiliary tests

**X1.** Define j₁(t)=sin(t)/t²−cos(t)/t, q(r)=j₁(kr)/r and
F(x)=q(|x|)(x₁+i x₂), with its analytic extension at 0. It is an entire
Helmholtz field. In a ball B_R with j₁(kR)=0, it has independent real and
imaginary parts, zero boundary values and nonzero conserved current
J_F=q(r)²(−x₂,x₁,0). This current is divergence-free and zero on the
boundary. F=O(1/r) at infinity, hence is not p plus an outgoing field.
This refutes the implications from selfadjointness to constant phase and
from divergence-free, zero-boundary current to identically zero current.

**X0 (boundary inference attack).** Choose such a zero ball B_R and an
interior x_* with F(x_*)≠0. On C=B_R\{x_*}, F is a continuous Helmholtz
solution in H¹₀(C;C), with independent real and imaginary parts, but its
continuous value at the boundary point x_* is nonzero. Thus H¹₀ membership
and continuity on closure(C) alone do not imply pointwise zero boundary
values. This refutes that inference, not the winding conclusion of L4.

**X2.** j₁ has a positive root in every (nπ,(n+1)π), n≥1. Balls at any
two distinct such root radii have identical zero scattered far fields
when the incident field is F and the total field is F. This uses a changed
incident field and is not original alternative B.

**X3.** For real ε≠0 let

    y₁(t)=−cos(t)/t²−sin(t)/t,
    F_ε(x)=[j₁(kr)+iε y₁(kr)](x₁+i x₂)/r,  r>0.

Then (Δ+k²)F_ε=0, its zero set for r>0 is exactly the axis x₁=x₂=0,
and F_ε→F in C^m on every compact spherical collar away from 0, for every
finite m. Thus exact local Helmholtz approximation alone does not preserve
the compact common zero spheres of the real and imaginary parts.

**X4.** The sets D_±={x:(|x|²−4)²+(x₃∓2)²<9} are bounded open sets with
real-analytic regular boundaries and connected individual exteriors. Their
common exterior has a bounded component containing 0. No equality of their
far fields is asserted. Connected individual exteriors therefore do not
imply connected common exterior.

**X5.** H(θ,ω)=(1+θ·d)(1−ω·d) is a nonzero real-analytic kernel on
S²×S² satisfying H(θ,ω)=H(−ω,−θ), with H(θ,d)=0 for every θ.
Thus analyticity and reciprocity alone do not determine all incident
columns from one. No physical obstacle realization is asserted.

**X6.** In the distributional Herglotz convention
p_g(x)=⟨g(ω),e^{ikx·ω}⟩, the plane wave p corresponds uniquely to g=δ_d.
Its Cauchy traces on every finite sphere are analytic, but δ_d is not an
L² density. Analytic traces alone do not force a smooth incoming density.

**X7.** Fix any t>0. Let T=e^{tΔ_{S²}}, p₁=d,p₂=−d,
Φc=c₁δ_{p₁}+c₂δ_{p₂}, and let Φ* evaluate smooth functions at these points.
Let H_t be the kernel of T, G_ij=H_t(p_i,p_j), and

    A=T−(TΦ)G^{-1}(Φ*T).

G is positive definite. A has a real symmetric analytic kernel, commutes
with the antipodal map Jf(θ)=f(−θ), and on L² is compact, selfadjoint,
nonzero, injective and satisfies 0≤A≤T, ||A||≤1. Its full distributional
kernel is exactly span_C{δ_d,δ_{−d}}.

**X8.** For A in X7, S₁=I and S₂=e^{iA} are distinct unitary operators
on L²(S²). K=S₂−I has an analytic kernel with
K(θ,ω)=K(ω,θ)=K(−ω,−θ), and its full distributional kernel is exactly
span_C{δ_d,δ_{−d}}. Extending S₂ as I+K to distributions, S₁ and S₂
agree on both point masses. These auxiliary examples show that positivity
of A, analytic smoothing, a finite distributional kernel, and the stated
unitarity/reciprocity conditions do not by themselves exclude δ_d from
the nullspace of a difference kernel. They assert no realization by
sound-soft obstacles and do not settle the physical compatibility problem.

## Explicitly excluded conclusion

No claim is made that the exact incoming vector in IC is impossible for
all geometrically realized physical mismatch chambers, or that such a pair
has been constructed. That physical compatibility question and original
alternatives A and B remain unresolved.

## proof
L1–L6, IC, TR, GL and X0–X8 are proved above, with all dependencies
shown in the map. The physical application of L4 uses the pointwise zero
boundary conclusion of L2 and the independence of L1. No chamber boundary
regularity is assumed. Each hostile test refutes only the stated implication.
None realizes the unproved physical bridge B1. These arguments establish
exactly this complete scoped statement, and neither original alternative. ∎

## Final assessment of the three mechanisms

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

## First unproved implication and exact next action

CONJECTURAL: the exact physical incoming condition U=p+outgoing prevents
all bounded mismatch chambers arising in Lemma 2, even when their Dirichlet
eigenspace at k² has dimension at least two and each nonzero component has
the nontrivial phase winding required by Lemma 4.

This is an obligation, not a proved theorem. The exact next action is to
analyze (IC)=(PW) for the Cauchy traces of a chamber cut out by the two obstacles
without spherical symmetry: either prove a range obstruction that excludes
the specified coefficient vector or construct an exact chamber and physical
exterior continuation realizing it. A local Helmholtz approximation, a
spectral multiplicity count, or a finite list of matched modes will not
discharge that action.

More explicitly, the unproved implication is:

    H: U_j is the original coefficient-one physical plane-wave field, and
       C is a bounded mismatch component from a purported equal-data pair,
       with its exact zero boundary and full exterior continuation.
    ⇒
    Conclusion: Such a nonempty component cannot exist.

Lemmas 1–4 give necessary conditions under H; none proves the stated impossibility. Excluding every
bounded zero chamber for every physical field would be an even stronger
sufficient route and has not been proved equivalent to the full original
problem in arbitrary topologies. The next action must retain the actual
geometric realization rather than only the abstract operator properties
refuted in Test 6.

## Formalization boundary

DEFERRED_WITH_EXPLICIT_INTERFACES. No Lean/kernel proof or full PDE
formalization is claimed. Independent scoped verification is the prerequisite
to prioritizing any formalization work. An optional kernel could cover the
finite-rank Gram/projection algebra and the scalar nonvanishing of Q on [0,1].
It would assume, not prove, the sphere heat operator on distributions,
analytic-kernel regularity and the relevant Hilbert spectral theorem.
Formalizing L1–L6/IC would additionally require Sobolev spaces on arbitrary
open sets, boundary regularity, unique continuation, Rellich/radiation and
trace/exterior-existence interfaces. The physical geometric trace-range
bridge B1 is neither an assumption of a claimed original theorem nor a
proved/formalized result. Routine algebra cannot discharge it.

## Execution boundary

Single discovery lead, same independent lane. Requested model policy:
GPT-6 Astra/local ultra; backend route is not independently certified here.
Only own saved work, immutable input, public native instructions/tools,
primary literature and authorized actual verifier feedback were read.
No recursive discovery, publication, credential changes, model downgrade,
paid fallback, installation, upgrade or restart daemon was used.
Native memory remains local and append-only. The original statement remains
verbatim in STATEMENT.md and in the final target section of blueprint.md.
No blueprint_verified.md is created for a scoped verification result.
