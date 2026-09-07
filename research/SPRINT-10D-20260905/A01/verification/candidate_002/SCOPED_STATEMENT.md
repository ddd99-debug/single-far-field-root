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
