# Integrated author repair of the whole N37 physical response

Worker stage11a, continuation round 39. Execution backend: PHAROS.
AUTHOR_UNVERIFIED. No fact_submit is authorized or invoked in this round.
S.md preserves the original complete N37 statement byte for byte; its
historical stage11n header is retained as source provenance.

The former whole N37 gate, run20261022T051406Z_210ac2666700, returned
wrong / one critical error / zero listed gaps. It is preserved. This new
proof replaces sections 6 and 7 with the precise primary calculus inputs,
complete outgoing/incoming layer specialization, direct Fourier remainder,
and the full observation-kernel estimate. No historical review is being
used to discharge the rejected analytic step, and no acceptance is claimed.

The sole native predecessors remain 710f3a7e2925744b, parts B/E (an actual
legal original-plane body with transverse q zeros), and c9b870abbc056ca4
(the endpoint countertest only). A36/A37, moving-base/cost candidates,
and the inspected 9c6765dbbdd8695f proof are not added premises.

The original C127 candidate002, archive
821773b2f62ab669a6ceef19759acc3b1618e1f9, remains the credited response
strategy at its reviewed single-carrier scope. Its complete frozen proof
and dependency list remain immutable in the old gate packet. For this
new use, sections 6a–6b below supply its section 4 / dependency item 4
parametrix, composition, and DtN appeals; sections 6c–6e supply the
commutator and finite-phase uniform remainder; section 7 supplies its
section 5 complete-observer test transfer. The historical text itself is
neither edited nor retroactively re-reviewed. Sections 1–5 and 8–9 below
are the original full argument, retained in their original order.

## 1. An exact circulation of the actual conormal

All objects are those of the statement. Smooth boundary regularity for
the fixed actual problem makes q smooth. At its transverse zero the
ordinary real inverse function theorem supplies a smooth coordinate
z=(u,v)=(Re q,Im q), after restricting the wall disk. Take its image to
contain |z|≤R*, reducing R* when necessary. The positive area density in
these coordinates is a smooth function μ(u,v)>0:

    dS=μ(u,v)du dv=μ(R,θ)R dR dθ.                                 (1.1)

This uses a positive density, so either orientation of the original
transverse Jacobian is allowed. The coordinate θ is periodic, not a
single-valued real phase on the whole annulus. The metric dual of J is
exactly

    J^flat=u dv-v du=R²dθ.                                      (1.2)

This is an identity for the actual q, not its linear approximation.
The vector field ∂θ means the coordinate vector at fixed R on the wall.
Put

    b=μ^(-1)∂θ,
    P_J=I-J⊗J/|J|²,
    S0=(b⊗b)/(b·J)+P_J.                                         (1.3)

On closure(A), b·J=R²/μ>0 by (1.2). In particular J is nonzero there.
For a tangent vector v,

    v·S0v=(v·b)²/(b·J)+|P_Jv|².                                (1.4)

If this vanishes, v is parallel to J and orthogonal to b, forcing v=0.
Thus S0 is positive definite, smooth, and has a positive smallest
eigenvalue on any compact subannulus. Also S0J=b.

Choose a nonnegative smooth radial χ(R), supported compactly in (a,b)
and equal to one on a neighborhood of [a0,b0]. Define, with zero
extension to the rest of Γ,

    K0=χ² S0,                 w0=K0J=χ² μ^(-1)∂θ.                (1.5)

The surface divergence of a coordinate vector V is

    div_Γ V=(μR)^(-1)[∂R(μR V^R)+∂θ(μR V^θ)].                  (1.6)

Consequently div_Γw0=(μR)^(-1)∂θ(Rχ²)=0. Moreover
w0·J=χ²R²/μ, strictly positive on A0. All extensions are smooth because
χ vanishes in neighborhoods of both boundary circles of A. The zero
x* and a full wall neighborhood of it are disjoint from these supports.
No trajectory assertion about J is needed: w0 is explicitly constructed
and need not be parallel to J.

The annular topology has a concrete role. On a region admitting a
single-valued arg q=ψ, one has J=|q|²∇ψ. If a compactly supported K≥0
there obeys div(KJ)=0, testing against ψ gives

    0=-∫ (J·KJ)/|q|² dS.

The integrand is nonnegative, hence KJ=0; positive definiteness where
J≠0 is impossible. A cutoff extends ψ only on a neighborhood of that
support, which is sufficient for this test. In the present annulus the
winding of the q-coordinate makes ψ unavailable as such a single-valued
test. Formula (1.5) therefore does not contradict the local phase polar.

## 2. Compact divergence inversion and the exact compatible class

For r∈R_A define the periodic smooth function

    f(R,θ)=μ(R,θ)R r(R,θ),
    A_r(θ)=∫_(a0)^(b0) f(s,θ)ds.                                (2.1)

The notation A_r here denotes a scalar angular function, not the
annulus or a scattering operator. Its circle integral is ∫Γ r dS=0.
Choose a real η0∈C∞_c((a1,b1)) with ∫η0(s)ds=1 and put

    B_r(θ)=∫_0^θ A_r(t)dt,
    V_r^R=(μR)^(-1)∫_(a0)^R [f(s,θ)-η0(s)A_r(θ)]ds,
    V_r^θ=(μR)^(-1)η0(R)B_r(θ).                                (2.2)

B_r is a smooth periodic function: its values at 0 and 2π agree
because A_r has zero mean, and all its derivatives agree because A_r
is smooth periodic. Formula (1.6) gives

    div_Γ V_r=(μR)^(-1)[f-η0 A_r+η0 ∂θB_r]=r.                  (2.3)

For R<a1 both entries in (2.2) vanish. For R>b1 the radial integral
equals A_r-A_r=0 and η0=0. Since r is globally smooth with support in
A1, its jets at either edge vanish; the same formulas give a smooth
zero extension of V_r with support in A1. There is no boundary flux or
missing cut in θ. Integration and multiplication on these fixed compact
coordinates show for every integer m≥0 that

    ||V_r||_C^m≤C_m||r||_C^m.                                  (2.4)

No derivative gain is claimed. These estimates follow by differentiating
the integrals: θ derivatives pass under the integrals, R derivatives
either differentiate fixed smooth coefficients or evaluate the
integrand; B_r uses at most the derivatives already present on the
right. Coordinate and covariant C^m norms are equivalent on the fixed
compact annulus.

Define the symmetric tensor, extended by zero,

    L_r=(V_r⊗J+J⊗V_r)/|J|²
                         -(V_r·J)(J⊗J)/|J|⁴.                   (2.5)

Its action on J is exactly V_r. It is supported in A1 and has the
claimed real-linear C^m bounds, since |J| has a positive lower bound
on A1. Thus div(L_rJ)=r. Conversely the integral of any compactly
supported divergence is zero, by integration of (1.6) or the surface
divergence theorem. This proves both sufficiency and necessity of the
single stated compatibility condition for this supported class.

Let κ>0 be the minimum eigenvalue of S0 on A1 and C0 a constant in
||L_r||_C0≤C0||r||_C0. Choose δ>0 with C0δ<κ/4. Then K0±L_r is
positive definite on A1 when ||r||_C0<δ; outside A1 it equals K0.
Since χ=1 on a neighborhood of A1, write it globally as

    K0±L_r=χ²(S0±L_r).                                         (2.6)

This factorization will avoid nonsmooth square roots at the support
edge. For arbitrary r choose a finite λ≥1 such that ||r/λ||_C0<δ,
and define

    K_r^±=λ(K0±L_(r/λ))=λK0±L_r.                              (2.7)

The cone therefore contains every r in R_A and its negative. Its
bounded neighborhood statement uses fixed baseline K0; the larger
statement allows its magnitude to increase. Neither says that physical
shapes have bounded cost relative to response.

## 3. A fixed finite phase list with exact positive coefficients

We first work on the small C0 ball and then use (2.7). On the compact
support of χ the tensor S0 is smooth positive definite. At each point
x choose three noncollinear vectors t1,t2,t3 in an orthonormal tangent
frame with angles 0, 2π/3 and 4π/3 and length one. They obey
Σt_j⊗t_j=(3/2)I. Put v_j=S0(x)^(1/2)t_j. The three tensors v_j⊗v_j
are linearly independent in the three-dimensional real space of
symmetric tangent endomorphisms. Indeed the same property holds for
t_j⊗t_j by their entries, and invertible congruence preserves it.
Moreover S0(x)=(2/3)Σv_j⊗v_j with all coefficients positive.

For a nonzero local phase φ define

    Q(φ)=|∇φ|^(-1)(I-e_φ⊗e_φ),  e_φ=∇φ/|∇φ|.                 (3.1)

In dimension two this is a positive rank-one tensor in the line
perpendicular to ∇φ. Choose a constant covector ξ_j in the (u,v)
coordinate plane so that ∇(ξ_j·z)(x) is a quarter-turn of v_j. This
is possible because the differential of z is invertible. At x,
Q(ξ_j·z)=(v_j⊗v_j)/|v_j|³. Thus S0(x) is a strictly positive linear
combination of these three Q tensors.

On a sufficiently small coordinate neighborhood O_x the three Q
tensors remain a basis and the unique coefficients representing S0
remain strictly positive. All gradients are nonzero there. Smooth
matrix inversion of this basis makes the coefficients smooth in the
point and real-linear in the tensor being represented. Shrink O_x
once more so its closure lies in the same neighborhood. A finite set
of these neighborhoods covers supp χ. By reducing δ if necessary,
the same three coefficients for each S0±L_r stay uniformly positive
on the corresponding compact neighborhood for every ||r||_C0<δ.
This reduction only uses the already proved C0 bound for L_r.

Choose a finite real smooth squared partition ζ_l, with each ζ_l
compactly supported in its neighborhood and Σ_l ζ_l²=1 on a
neighborhood of supp χ. For example take smooth bumps b_l with their
squared sum positive there and set ζ_l=b_l/(Σ b_i²)^(1/2), with a
cutoff on a slightly larger covered set. Let c_(lj)^± be the positive
smooth coefficients solving

    S0±L_r=Σ_(j=1)^3 c_(lj)^± Q(ξ_(lj)·z)

on O_l. The amplitudes χζ_l sqrt(c_(lj)^±), extended by zero, then
give exactly K0±L_r when their squared Q tensors are summed. The
positive lower margin for c makes every square root smooth. The fixed
χ factor, not a square root of an arbitrary vanishing tensor, gives
smooth compact support. For general r multiply the amplitudes for
r/λ by sqrt(λ).

It remains to pay ALL cross-phase conditions. Enumerate the finite
covectors just obtained. On the fixed compact coordinate disk used for
all amplitude supports, each nonzero ξ_j·z has strictly positive
minimum gradient and finite maximum gradient. Choose fixed positive
numbers c_j successively so that

    min |∇(c_j ξ_j·z)| > 2 max_(i<j) max |∇(c_i ξ_i·z)|.          (3.2)

The first covector has any positive scaling. Set φ_j=c_j ξ_j·z.
Multiplication of each amplitude by sqrt(c_j) preserves its tensor,
because Q(c_jφ)=Q(φ)/c_j. For i≠j, the reverse triangle inequality
now gives a strictly positive lower bound for |∇(φ_i±φ_j)| on every
overlap; a minimum over the finitely many pairs is positive. Each
2φ_j is noncritical as well. These phases are defined on the original
q-coordinate disk; arbitrary smooth extensions beyond neighborhoods
of their amplitude supports play no role.

This proves the finite decomposition in the statement, with a fixed
number M and fixed phases for the small ball and, by scaling, for all
r∈R_A. All phase constants are selected before N. No limiting number
of carriers, changing wall, or generic noncollision assumption is used.
The coefficients retain all derivatives of the specified r; they are
not claimed uniformly bounded in C^m on a merely C0 bounded set.

## 4. Complete fixed-domain forward problem and observation norm

This section states the precise analytic input being carried from
C127 candidate002 P §§1–2, with its construction, to identify the
constants used below. Choose a fixed tube x=y+sν(y) of the whole Γ
and a smooth cutoff β(s) equal to one near zero and zero near its ends.
Extend a real small normal graph ρ by

    Ψ_ρ(y+sν(y))=y+[s+β(s)ρ(y)]ν(y),

and by the identity outside this tube. Its perturbation is bounded
from C¹(Γ) to W^(1,∞). For sufficiently small C¹ norm it is an
orientation-preserving ambient diffeomorphism; small C² norm also
retains a positive tube/reach margin. Choose the tube inside Γ' and
disjoint from the fixed observer collar. It is identity near a large
enclosing sphere Σ_Rout.

On O=B_Rout\closure(D), let X0 be H¹(O) with zero inner Γ trace.
The pulled total field solves the complete weak problem

    A(ρ)u=ℓ_p,
    A(ρ)[u,v]=∫O C_ρ∇u·∇conj(v)-k²∫O J_ρu conj(v)
                    -〈Λ_Rout Tr u,Tr conj(v)〉,
    J_ρ=det DΨ_ρ,   C_ρ=J_ρ(DΨ_ρ)^(-1)(DΨ_ρ)^(-T),
    ℓ_p(v)=〈(∂R-Λ_Rout)p,Tr conj(v)〉.                          (4.1)

Here Λ_Rout is the full outgoing sphere DtN and the pairings are
bilinear before the displayed conjugation. The right side is fixed
because Ψ_ρ is identity near that sphere. Both the metric and mass
coefficients remain. The zero inner trace is exact. This is the actual
same-p problem at every real graph, with no auxiliary physical source.

The fixed operator A(0):X0→X0* has a bounded inverse. To see the
Fredholm reduction, compare its form with the coercive form using
∫(|∇u|²+|u|²) and the exterior Laplace sphere map, whose multipliers
are -(l+1)/Rout in the complete spherical basis. The volume difference
is compact by H¹→L², and the difference of the two sphere maps has
order less than one, hence is compact H^(1/2)→H^(-1/2). The kernel is
zero: its elements extend using the complete outgoing sphere map,
the imaginary Green identity annihilates the far field, and Rellich
uniqueness and continuation in the connected own exterior force zero.
Index zero then gives a finite fixed inverse norm M0.

The determinant and inverse coefficient functions in (4.1) are analytic
on a small complex C¹ ball. The transpose is not conjugated in that
extension. With ||A(ρ)-A(0)||≤C_A||ρ||_C¹, the inverse is analytic and
bounded by 2M0 inside a ball of radius below (2M0 C_A)^(-1), also
inside the geometric chart radius. No uniformity over other bodies or
shrinking gaps is asserted.

For observation at K_η^C, a fixed complete outgoing representation on
Γ' is holomorphic and bounded by the H^(1/2) trace on Γ'. Indeed the
squared complex distance to its source points has positive real part
when the real clearance exceeds 2η; use the principal square root in
exp(ik sqrt((z-y)·(z-y)))/(4π sqrt((z-y)·(z-y))). All relevant compact
complex observation points thus share a fixed holomorphic neighborhood.
The far-field representation on the outer sphere is bounded on Q_σ
by the same trace norms, since exp(-ikζ·x) and every fixed derivative
are uniformly smooth there. Ψ_ρ is identity at these representation
surfaces, so their traces are bounded by the pulled H¹ solution.

Consequently the complete outgoing increment map O(ρ)=U_(D_ρ)-U_D
is analytic from this C¹ ball into X and obeys, for fixed constants,

    ||DO(0)ρ||_X≤B1||ρ||_C¹,
    ||D²O(0)[ρ,σ]||_X≤B2||ρ||_C¹||σ||_C¹,
    ||O(ρ)-DO(0)ρ-D²O(0)[ρ,ρ]/2||_X≤B3||ρ||_C¹³.               (4.2)

Every value in X here is an outgoing difference in the common fixed
fluid. Cauchy estimates on a slightly smaller observation tube give
all fixed spatial derivatives on ∂B, including its actual smooth
same-oriented normal derivative. This uses no analyticity of ∂B and
no inverse continuation from the far field.

## 5. Exact compensation for the total finite profile

For either sign write h=h_N=Σa_j cos(Nφ_j), suppressing the sign in
this section. Set

    g=Hh²+2h Re[Λ_D(qh)/q],
    W=DO(0)h=-E_D[qh],
    Z=DO(0)g+D²O(0)[h,h].                                      (5.1)

Each quotient is only evaluated on a fixed open nonzero-q
neighborhood of the compact support of h and multiplied by h. This
defines a smooth zero extension through all other zeros of q.

Differentiating the exact zero trace along ρ(t)=th+t²g/2 gives the
Eulerian derivatives' complete boundary data

    W|Γ=-hq,
    Z|Γ=-2h∂νW-h²∂ν²U_D-gq.

These are derivatives of (4.1), rather than evaluations of a physical
field through material. On Γ the tangential trace derivatives vanish
and the Helmholtz equation gives ∂ν²U_D=-Hq. Since ∂νW=-Λ_D(qh),

    Z|Γ=2hΛ_D(qh)+Hh²q-gq
        =2i h Im(conj(q)Λ_D(qh))/conj(q).                       (5.2)

This uses the compensator of the total h. In particular Hh²,
hΛ_D(qh), and Z all contain every pair of distinct carriers. The
proof never replaces g by a sum of single-carrier compensators.
The operator Λ_D in (5.2) is the full outgoing map, including its
radiative imaginary part.

## 6. Complete operator construction and a quantitative finite-phase calculation

This section replaces the unsupported calculus appeal in the rejected
N37 proof. It is part of this one AUTHOR_UNVERIFIED proof, not an accepted
intermediate fact. The body, its complete exterior, k, q, the annuli,
the coordinate disk, the cutoffs, and the finite phases are fixed here.
The only variable families in the estimate below are the finitely many
amplitudes and a test b in a bounded C8 set on this fixed surface.

### 6a. Primary inputs, conventions, and localization

We use the following precise classical calculus inputs. Let
Op(a)f(x)=(2π)^(-2)∫exp(ix·ξ)a(x,ξ) fhat(ξ)dξ, with
fhat(ξ)=∫exp(-ix·ξ)f(x)dx and D=-i∂. A symbol is in S^m_(1,0)
when every ∂x^α∂ξ^β a is bounded on compact x sets by a constant
times <ξ>^(m-|β|). Classical means an asymptotic expansion in
homogeneous terms of degrees m,m-1,... outside ξ=0. Smooth kernels
are included as remainders; equality modulo them never means equality
of the actual physical operators.

For properly supported symbols a∈S^m_(1,0), d∈S^n_(1,0), composition
has symbol

    a#d ∼ Σ_α (1/i)^|α| (∂ξ^α a)(∂x^α d)/α!,                 (6a.1)

with remainder in S^(m+n-J) after |α|<J. Classical symbols stay
classical. An elliptic scalar classical symbol of degree m has a
properly supported parametrix of degree -m modulo smooth kernels.
These are Gerd Grubb, *Distributions and Operators*, author chapter 7,
Theorem 7.13(1),(3), Theorem 7.18(1) and Corollary 7.19(1), printed
pp.178–181,184–187, https://web.math.ku.dk/~grubb/dist7n.pdf
(paper_id Grubb-dist7n; exact downloaded version in SOURCE_READINGS).
Their proofs use Taylor expansion with integral remainder, integration
by parts, and the asymptotic sum of successively lower order errors.
The Sobolev mapping H^s→H^(s-m) for compactly localized symbols is
Theorem 7.5, printed pp.169–171, of that same source.

Michael Taylor, *Short Course on Pseudodifferential Operators*, author
version matched to the project's 20220620 copy, Chapter I §8,
equations (8.1)–(8.2), supplies invariance of this (1,0) calculus and
the cotangent principal symbol under smooth charts. Chapter I §1,
(1.21)–(1.24), gives smoothness of the kernel off the diagonal.
URL: https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf
(paper_id Taylor-psidolect). Only smooth compact surfaces are used.

Here is the global specialization of the parametrix input, to make
the localization explicit. Cover Γ by finitely many precompact charts,
choose Σχ_j=1, and put a cutoff ψ_j=1 on a neighborhood of supp χ_j
inside the jth chart. Local parametrices for an elliptic operator S
give an operator E0 with principal symbol σ(S)^(-1). The finite sum
Σχ_j E_j ψ_j has this symbol: terms involving 1-ψ_j have separated
supports and smooth kernels. Composition (6a.1) gives E0 S=I-R1,
R1∈Ψ^-1. The asymptotic sum E∼Σ_(l≥0) R1^l E0 has ES=I+R∞,
R∞ smoothing. For each finite J the error is of order -J, by the
finite geometric-series identity and (6a.1); asymptotic summation
gives one operator with all these remainders. This construction divides
only by the nonzero principal symbol, and assumes no inverse of S.
All atlas and cutoff choices remain fixed. The same construction on
scalar functions uses the coordinate area density in the input kernel.

The two suggested Evans–Zworski results have also been checked in
*Lectures on Semiclassical Analysis*, version 0.2, printed pp.41,53–54,
https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf. Theorem 3.15
is compact-amplitude stationary phase with one nondegenerate critical
point. Theorem 4.8 is standard-quantization composition for Schwartz
symbols, with its expansion in the Schwartz topology. Neither statement
alone is a boundary DtN theorem. We do not invoke either as a carrying
input: the finite-frequency estimate needed here is proved in 6d–6e
in the actual q chart. In particular no unstated semiclassical symbol
rescaling or derivative conversion is being imported.

### 6b. The actual outgoing DtN, including all lower-order terms

Write Φ_±(X)=exp(±ik|X|)/(4π|X|), so (Δ+k²)Φ_±=-δ. On Γ set

    S_± f(x)=∫Γ Φ_±(x-y)f(y)dS_y,
    C_± f(x)=∫Γ ∂ν_y Φ_±(x-y)f(y)dS_y.                        (6b.1)

C_± here denotes the locally integrable boundary double-layer kernel,
not the commutator C defined later. All integrals use physical area.

Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*, current
112-page author PDF, §2.2, equations (2.2.1)–(2.2.9), printed pp.12–13,
https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf
(paper_id Taylor-dton), gives the smooth Laplace layer construction:
single and double layers have order -1, the single layer is elliptic,
and the boundary representation plus its parametrix gives the DtN
principal symbol. Its fundamental solution has the opposite sign,
and its solution region is a bounded interior. The following local
calculation supplies the signs, Helmholtz correction, and complete
exterior specialization here; no positive interior DtN is substituted.

In a chart κ(x), let g=(Dκ)^T Dκ, μ=sqrt(det g), and w=x-y.
The leading coordinate kernel of S_± is

    μ(x)/(4π sqrt(w^T g(x)w)).                                  (6b.2)

The two-dimensional Fourier transform of 1/(4π|w|) is 1/(2|ξ|).
For example, use |w|^(-1)=π^(-1/2)∫_0^∞ t^(-1/2)exp(-t|w|²)dt,
the Gaussian transform πt^(-1)exp(-|ξ|²/(4t)), and then the change
t=|ξ|²/(4s). The identity is distributional at ξ=0 and pointwise
away from zero. A linear change by g^(1/2) in (6b.2) cancels μ and
therefore gives

    σ_-1(S_±)(x,ξ)=1/(2|ξ|_g).                                 (6b.3)

The full local classification can be seen without an exterior model.
For w=rθ, the chord length is r times a positive smooth function
of (x,r,θ). Expanding the embedding, density, normal and exp(±ikr)
to each finite order gives homogeneous kernel terms of degrees
-1,0,1,... . The double-layer numerator
ν(κ(x-w))·(κ(x)-κ(x-w)) is O(r²), while the radial gradient factor
starts with r^-3; hence its expansion also starts at degree -1.
Fourier transforms of the homogeneous terms have degrees -1,-2,...
off ξ=0; polynomial terms contribute only distributions at ξ=0 and
smooth localized kernels. To control a remainder of size r^M with
|∂x^α∂w^β R_M|≤C_(α,β) r^(M-|β|), split it into r≈2^-l pieces.
Integration by parts in w gives for each piece

 |∂x^α∂ξ^β Rhat_(M,l)(x,ξ)|
    ≤C_(α,β,L) 2^[-l(M+2+|β|)](1+2^-l|ξ|)^(-L).               (6b.4)

Choose L>M+2+|β| and sum on the two sides of 2^-l|ξ|=1. The result
is C<ξ>^(-M-2-|β|). Cutoffs away from w=0 have arbitrary Fourier
decay. This proves S_±,C_±∈Ψ^-1_cl, the complete symbol bounds and
(6b.3). It also shows directly that the Helmholtz terms do not alter
the leading symbol. This is the smooth-boundary input of Taylor §2.2
specialized to the actual fixed surface, not a flat physical field.

Let Λ_± be the complete outgoing/incoming Dirichlet maps. The fixed
inverse in §4 gives Λ_+:C∞→C∞ continuously; complex conjugation
gives the incoming map. Smoothness and continuity up to Γ follow by
flattening its fixed charts, taking tangential difference quotients
in the Dirichlet equation, and recovering the second normal derivative
from its nonzero normal principal coefficient; iteration controls
every finite collar Sobolev norm by the boundary data and the fixed
H1 solution. These estimates concern this one smooth body.

For smooth f,g, bilinear Green's formula for their two outgoing
solutions on G∩B_R gives

    ∫Γ f Λ_+g dS = ∫Γ g Λ_+f dS.                               (6b.5)

The outer bilinear Wronskian tends to zero: the leading ik products
of two outgoing fields cancel, and the remaining surface integral is
O(R^-1). The incoming identity is the conjugate statement. Thus the
bilinear transpose relative to dS is Λ_±^t=Λ_±; the Hermitian
adjoint of Λ_+ is Λ_-, since Λ_-f=overline(Λ_+ overline f).
These are distinct notions of adjoint and are used accordingly below.

The complete exterior representation is

    E_±[f]=D_± f-S_±^pot Λ_± f in the whole own exterior,
    S_±Λ_±=-I/2+C_± on Γ.                                     (6b.6)

For the trace sign, flatten at a point with fluid t>0 and normal
+∂t. The leading kernel ∂ν_y(4π|x-y|)^(-1), integrated on the
tangent plane, has limit +1/2 from t>0. The curvature correction is
the integrable C_± kernel; the continuous single-layer trace and the
identity E_±[f]|Γ=f give (6b.6). Outgoing/incoming Green representation
follows by retaining the exterior sphere and taking its corresponding
radiation limit. Thus these formulas have the material normal of S.md.

Use the global left parametrix E of S_+ from 6a. Then

    Λ_+=E(-I/2+C_+)-R∞Λ_+,
    σ_1(Λ_+)=-|ξ|_g.                                          (6b.7)

The last term has a smooth kernel, with no assumption of nonresonance.
Indeed (6b.5) moves Λ_+ onto the second variable of the smooth kernel
of R∞. Continuity C∞→C∞ implies joint smoothness: derivatives in
the first variable are passed through this continuous map, and each
requested output seminorm is bounded by finitely many input seminorms.
Thus Λ_+∈Ψ^1_cl, with the complete global exterior correction retained.

Both S_+-S_- and C_+-C_- are smoothing: their free kernels come from
sin(k|x-y|)/|x-y|, a convergent smooth function of |x-y|², and its
normal derivative. Subtracting (6b.6) gives

 S_+(Λ_+-Λ_-)=(C_+-C_-)-(S_+-S_-)Λ_-.                         (6b.8)

The right side is smoothing by the same transpose argument. Apply E;
the additional R∞(Λ_+-Λ_-) term is smoothing as well. Consequently,
with entrywise conjugation understood,

    Λ_D=Λ_+=L+iK,
    L=(Λ_++Λ_-)/2∈Ψ^1_cl,   σ_1(L)=-|ξ|_g,
    K=(Λ_+-Λ_-)/(2i)∈Ψ^-∞.                                   (6b.9)

L and K are real operators, symmetric under the bilinear dS transpose.
They are also formally Hermitian on complex L2 because they are real.
No assertion that Λ_D itself is real or Hermitian is made. In particular
all radiative terms remain in K. Grubb Theorem 7.5 and the finite atlas
now give the H^(m+3)→H^(m+2) map used in §8.

### 6c. Exact double commutator in the single actual q chart

Write q=u+iv, set J=u∇v-v∇u, and for real h define

    A_q h=Im(conj(q)Λ_D(qh))=(C+R_op)h,
    C=M_u L M_v-M_v L M_u,
    R_op=M_u K M_u+M_v K M_v.                                 (6.1)

These are exact complete-operator identities. C^t=-C and R_op is
smoothing. For a real smooth b the bilinear identity is therefore

    ∫Γ b h C h dS=(1/2)∫Γ h P_b h dS,  P_b=[M_b,C].             (6.2)

This identity is valid for complex b by complex linearity as well.
It does not use a conjugated L2 quadratic form.

All amplitude supports are in one fixed compact set K0' contained
in the original q-coordinate disk. Here K0' is a set, not the tensor
K0 of the statement. In coordinates x=(u,v), choose nested relatively
compact open sets K0'⊂V0⊂closure(V0)⊂V1⊂closure(V1)⊂V2 inside
that disk and a cutoff θ2=1 near closure(V1), supported in V2. The
scalar operator θ2 L θ2 in these coordinates has an exact full symbol
ell(x,ξ); absorb its compact smooth kernel into the symbol. On V1,

    ell(x,ξ)=-vartheta(ξ)|ξ|_g+ell0(x,ξ),  ell0∈S^0_(1,0),       (6c.1)

where vartheta is zero near 0 and one for |ξ|≥2. Every density
correction is included in ell0. The coordinate kernel represents
integration against dy, i.e. already contains μ(y).

For the localized operator use u=x1,v=x2, extended as affine
functions on R². If j=(-x2,x1), then
u(x)v(y)-v(x)u(y)=-j(x)·(x-y). Fourier integration by parts gives the
EXACT local symbol

    c(x,ξ)=-i j(x)·∂ξ ell(x,ξ)=c0(x,ξ)+c_-1(x,ξ),
    c0(x,ξ)=i J(x)·ξ/|ξ|_g,  c_-1∈S^-1_(1,0)                 (6c.2)

on |ξ|≥2, with smooth cutoffs at low ξ. On inputs supported in K0'
and outputs in V1 this is the actual C. Here J has contravariant
coordinate components g^(-1)j. Derivatives of a lower term ell0
in (6c.1) have order -1 in (6c.2); none has been suppressed.

Extend b to a compactly supported coordinate function btilde agreeing
with it near closure(V2), using one fixed cutoff in a slightly larger
chart. Its C8 norm is at most C||b||_C8(Γ). The exact symbol of the
localized [b,C] on V1 is

 p_b(x,ξ)=-(2π)^(-2)∫exp(ix·η)
                     [c(x,ξ+η)-c(x,ξ)] bhat_tilde(η)dη.         (6c.3)

This absolutely converges, since c is of order zero and btilde is
smooth with fixed compact support. Its leading term is

 p_(b,-1)(x,ξ)=i ∂ξ c0(x,ξ)·∂x b
      =-|ξ|_g^(-1) ∇b·(I-ξhat⊗ξhat)J,                        (6.3)

where ξhat=ξ^sharp/|ξ|_g. This is even in ξ. The last equality follows
by differentiating (J·ξ)/|ξ|_g; the metric is fixed when ξ is
differentiated. The sign also follows directly from the two factors
i in i∂ξ c0. This pays the actual-area convention without treating
the scalar chart operator as symmetric for Lebesgue measure.

Here is a quantitative remainder estimate in (6c.3), including its
dependence on b. For a compactly supported smooth f in R² put

    I_j(f)=∫(1+|η|)^j |fhat(η)|dη.

Integration by parts with (1-Δ)^4 gives
I_j(f)≤C||f||_C8 for 0≤j≤5, because
|fhat(η)|≤C||f||_C8<η>^-8 and the support is fixed. For |ξ|≥4
split (6c.3) into |η|≤|ξ|/2 and its complement. In the first part,
Taylor's formula gives

 |c(x,ξ+η)-c(x,ξ)-∂ξ c(x,ξ)·η|
            ≤C |ξ|^-2 |η|².

In the second part the same expression is bounded by C(1+|η|);
since |ξ|²≤4|η|² there, its integral is bounded by
C|ξ|^-2 I_3(btilde). The subprincipal difference
∂ξ(c-c0)·∂b is of order -2. At bounded ξ all terms are bounded
by I_1(btilde). Thus, using a fixed cutoff on the homogeneous symbol,

 sup_(x∈V1,ξ) <ξ>²
     |p_b(x,ξ)-vartheta(ξ)p_(b,-1)(x,ξ)| ≤C_*||b||_C8,
 sup_(x∈V1,ξ) |p_b(x,ξ)| ≤C_*||b||_C8.                       (6c.4)

The ordinary composition input also gives p_b∈S^-1_cl, but it is
the displayed direct bound, not an unspecified continuity assertion,
that supplies uniformity over our test family. In (6c.4), C_* uses
only: the coordinate compact sets and cutoffs; the metric and inverse
metric through finitely many fixed derivatives; sup norms of
∂x^α∂ξ^β ell with weight <ξ>^(-1+|β|), |α|≤1, |β|≤3;
the corresponding ell0 norms with weight <ξ>^|β|, |α|≤1, |β|≤2;
and the first x derivative of the homogeneous metric expression in
(6.3). All are finite for this fixed L. Enlarging this list by the
cutoff and density C8 norms gives one explicit sufficient list.

### 6d. The oscillatory remainder, with no rescaling assumption

By §3 every phase is exactly φ_j(x)=κ_j·x on this chart, for a fixed
nonzero κ_j∈R². These are not linear phases in physical three-space:
x=(Re q,Im q) is the actual curved-wall chart. Set

 κmin=min_j |κ_j|>0,
 κmix=min{|2κ_j|,|εκ_i+δκ_j|:i≠j, ε,δ∈{1,-1}}>0.             (6d.1)

Equation (3.2), applied on its fixed compact disk, implies these
strict inequalities. The metric's uniformly positive eigenvalues
convert them to the noncritical intrinsic bounds in S.md. The list
is finite; neither the covectors nor this metric depends on N or b.

For a supported amplitude a, the exact translation formula is

 exp(-iNκ·x) Op(p_b)(a exp(iNκ·x))
     =(2π)^(-2)∫exp(ix·η)p_b(x,Nκ+η) ahat(η)dη.                (6d.2)

On |η|≤N|κ|/2, (6c.4), homogeneity, and one ξ derivative of
p_(b,-1) give, for N large,

 |p_b(x,Nκ+η)-N^-1 p_(b,-1)(x,κ)|
             ≤C_*||b||_C8 N^-2(1+|η|).                        (6d.3)

The segment Nκ+tη stays at distance at least N|κ|/2 from zero.
On the complement use the second bound in (6c.4) and
1_(|η|>N|κ|/2)≤C_κ N^-2(1+|η|)². The resulting tail is at most
C_*||b||_C8 N^-2 I_2(a). Formula (6d.2) and I_2(a)≤C||a||_C8
therefore give the uniform pointwise error on V1, and hence L2 error,

 ||P_b(a exp(±iNφ_j))
    -N^-1 exp(±iNφ_j)p_(b,-1)(x,±dφ_j)a||_L2(Γ)
       ≤C_*||b||_C8 ||a||_C8 N^-2.                             (6.4)

To justify the global norm in this formula, choose an output cutoff
equal to one near closure(V0) and supported in V1. On its complement
the input support K0' is separated from the output. The exact kernel
of P_b is

 (b(x)-b(y))(u(x)v(y)-v(x)u(y)) L(x,y)

with the physical-area convention. It is smooth there. Integrate twice
in the supported input y using (κ·∂y)/(iN|κ|²), including the area
density and all cutoffs in the amplitude. There is no boundary term.
The C² input-kernel norms on this separated compact set and
||b||_C²||a||_C² bound that contribution by C N^-2, uniformly over
the whole output surface. Its finite area gives the asserted L2 bound.
This also proves arbitrary O(N^-L) for smooth kernels with L input
derivatives and the corresponding amplitude derivatives.

Thus C_* in (6.4) additionally uses those separated-kernel derivatives
through input order two, the fixed metric/density/cutoff derivatives,
and κmin^-1. No norm of b above C8, no N-dependent amplitude seminorm,
and no seminorm uniform over moving bodies is hidden in (6.4). For
the arbitrary-decay statements below a different finite list is used
for each L; no bound uniform in L is asserted.

This direct estimate supplies precisely the oscillatory passage needed
by the original C127 §4 analytic appeal in this NEW N37 use. The
phases were already chosen linear in the q chart in the original
§3. Using that choice changes neither the allowed r class nor any
conclusion or quantifier of S.md. The explicit C8 bound here is for
this fixed finite list. No additional varying-phase assertion or
retroactive acceptance of the whole historical C127 proof is made.

### 6e. Every mixed phase, the exact coefficient, and the test budget

Write h_j=a_j cos(Nφ_j) and h=Σ_j h_j for either sign. Smooth
kernels applied to these inputs satisfy

    ||R_op h_j||_L2≤C_L N^-L ||a_j||_C^L                       (6e.1)

after including fixed density/cutoff derivatives, by the integration
by parts just described. This retains the entire K term in (6b.9).

Using (6.4) on the two exponential components of h_j and the even
symbol in (6.3), the diagonal pair gives

    ∫Γ h_j P_b h_j dS
      =(1/(2N))∫Γ a_j² p_(b,-1)(x,dφ_j)dS+E_(jj),
    |E_(jj)|≤C_*||b||_C8 ||a_j||_C8² N^-2.                    (6.5)

In fact the remaining leading integrand has the phase 2Nκ_j·x.
For any compactly supported amplitude F and nonzero constant λ,

 |∫ exp(iNλ·x)F(x)dx|
       ≤(N|λ|)^(-1) ||∇F||_L1.                               (6e.2)

Apply this with F=μ a_j² p_(b,-1); its first derivative uses at most
two derivatives of b and one of a_j, and fixed metric derivatives.
It pays the extra inverse power in (6.5).

For i≠j apply (6.4) first to h_j. Every leading product with h_i
has one of the four phases N(εκ_i+δκ_j)·x. By (6d.1) and (6e.2)
its integral is bounded by
C_*||b||_C8||a_i||_C8||a_j||_C8 N^-2, including its exterior 1/N.
Pairing the L2 error in (6.4) with h_i gives the same bound. This
covers disjoint and overlapping supports, all finite cutoffs, and
both signs of every real cosine. The smoothing term (6e.1) with
L=2 is sufficient for the following quantitative estimate.
Enlarge C_* to include the input derivatives through order two of
the fixed R_op kernel and the fixed q, density and cutoff factors,
as well as κmix^-1. This is still a finite fixed list of seminorms.

For A8=Σ_j||a_j||_C8 and K_r^s=Σ_j a_j²Q(φ_j), s=±1, one obtains

 |N∫Γ b h_N^s A_q h_N^s dS
              +(1/4)∫Γ ∇b·K_r^s J dS|
                   ≤C_* A8²||b||_C8/N.

The symmetric identity contributes one half and the cosine average
the other. Since div(K_r^s J)=s r and the tensor is compactly
supported, the divergence theorem gives

    N∫Γ b h_N^s A_q h_N^s dS
       =(s/4)∫Γ b r dS+O(C_* A8²||b||_C8/N).                  (6.6)

This holds for complex b as well. One can take C_* common to the
two finite amplitude lists, with the bound depending on their A8
norms. The amplitudes of §3 are smooth functions of the specified r;
their fixed C8 bounds are finite. On a merely C0 bounded class of r,
their C8 bounds need not be bounded, and we do not assert they are.

## 7. Complete observation kernels and the positive common scale

We now supply explicitly the whole test family used in (6.6), including
its smooth seminorms and its transpose convention. Let z range over
the fixed complex collar K_η^C. Its real base points lie outside the
enclosing offset Γ': a collar meeting ∂B cannot cross Γ' because the
two compact sets are separated. Any segment from such a real point
to Γ crosses Γ', so dist(K,Γ)≥dist(K,Γ')>2η. Consequently
(z-y)·(z-y) has positive real part for y∈Γ. Put

    f_z(y)=exp(ik sqrt((z-y)·(z-y)))/(4π sqrt((z-y)·(z-y))),
    k_z(y)=∂ν_y f_z(y)-Λ_D[f_z](y).                            (7a.1)

Use the principal square root. For ζ∈Q_σ put

    e_ζ(y)=exp(-ikζ·y),
    k_ζ^∞(y)=∂ν_y e_ζ(y)-Λ_D[e_ζ](y).                         (7a.2)

By (6b.5) and the complete representation (6b.6), first for real z
in the actual exterior and then by holomorphic continuation,

    E_D[f](z)=∫Γ k_z(y)f(y)dS_y,
    T_D[f](ζ)=∫Γ k_ζ^∞(y)f(y)dS_y.                            (7a.3)

There is no conjugation in these formulas. In particular the operator
in (7a.1)–(7a.2) is the outgoing bilinear transpose Λ_D itself, not
the incoming Hermitian adjoint. These are mathematical test kernels;
they do not change the physical incident field of any graph.

Both compact observation sets have a fixed holomorphic neighborhood
for these kernels. For Q_σ, write ζ=a+ib; then a·b=0 and
|a|²=1+|b|²≤1+σ², so this set is compact. The explicit source
functions f_z,e_ζ and their normal derivatives form bounded sets in
every fixed source C^j norm. The fixed mapping Λ_D:H^(j+3)→H^(j+2)
from 6b and H^(j+2)(Γ)→C^j(Γ) show, for every fixed j,

    sup_z||k_z||_C^j+sup_ζ||k_ζ^∞||_C^j≤M_j<∞.                (7a.4)

For example j=8 needs only the source C11 norms, the fixed
H11→H10 DtN norm, the Sobolev embedding constant, and the fixed
normal/chart norms. Continuous complex-linear application of Λ_D
also preserves holomorphic dependence in these Banach norms. This
proves uniformity of the full continuum of observation tests, not only
pointwise smoothness or a finite angular-mode assertion.

Choose a fixed real cutoff ω=1 near K0', supported in a slightly
larger annulus in {q≠0}, and take as tests

    b_z=ω k_z/conj(q),       b_ζ^∞=ω k_ζ^∞/conj(q).             (7a.5)

The cutoffs and ||1/q||_C8 are finite fixed constants, so these are
a bounded C8 family by (7a.4). Every amplitude is supported where
ω=1, as is r. Thus ω drops out of both sides of (6.6), without an
unsupported division at a conormal zero. Equations (5.2), (7a.3)
and (6.6) give the two suprema defining the exact X norm, with
one common constant:

    ||NZ_N^s-s(i/2)E_D[r/conj(q)]||_X≤C_r/N.                    (7.1)

Every arbitrary-decay estimate used to choose the scale follows from
the same complete kernels. In the q chart,
∫ μ k q a_j exp(±iNκ_j·x)dx is integrated L times by the constant
vector field κ_j·∂x/(±iN|κ_j|²). Formula (7a.4) with j=L bounds
all differentiated source factors, uniformly over z and ζ. Hence

    ||W_N^s||_X≤C_(L,r)N^-L for every fixed L.                 (7.2)

This controls all complex near-field and far-field points at once.
Cauchy estimates on a smaller real collar then give every fixed C^m
value and physical same-normal derivative on ∂B. The latter uses the
fixed smooth normal of B, not an adjoint boundary normal. No inverse
continuation from small far-field data is involved.

The finite profiles cannot vanish identically for large N. Expanding
their L2 norm with physical density μ and applying (6e.2) to every
mixed phase yields

    ||h_N^s||_L2²→(1/2)Σ_j∫Γ(a_j^s)²dS>0.                    (7.3)

The strict inequality follows because K_r^s is positive definite on
the nonempty A0 after the construction of §§2–3. Since q is nonzero
on every support, qh_N^s is nonzero for large N. If W_N^s had zero
far field, outgoing uniqueness and continuation in the complete
connected G would make W_N^s zero and contradict its boundary trace.
Its X norm is therefore strictly positive. Define

    m_N=max(||W_N^+||_X,||W_N^-||_X),
    t_N=sqrt(Nm_N),       ε_N=m_N=t_N²/N.                       (7.4)

Both scales decrease faster than every fixed inverse power, without
any monotonicity or lower decay assertion. For either sign,

    ||t_N W_N^s||_X/ε_N≤t_N.                                   (7.5)

All estimates needed in §§8–9 thus retain their original powers of
N. In particular C8 in the weak testing argument is a fixed finite
derivative budget, not a change to the C^m geometry exponent or to
the nonlinear Taylor scale.

## 8. Full nonlinear remainder and the actual two signs

The phases and amplitudes are fixed for the chosen r, with a finite
number M. Differentiation gives ||h_N^s||_C^m≤C_(m,r)N^m. The
complete fixed Λ_D has order one. For example its bounded map
H^(m+3)→H^(m+2), followed by the surface embedding H^(m+2)→C^m
and Leibniz differentiation at each order, gives the convenient bound

    ||g_N^s||_C^m≤C_(m,r)N^(m+3).                              (8.1)

To check the stated power, a term with j derivatives on h and m-j
on Λ_D(qh) is bounded by N^j N^(m-j+3)=N^(m+3).
Derivatives of the fixed q,1/q,H and cutoffs have no N dependence.
In particular ||h_N^s||_C¹≤C_rN and ||g_N^s||_C¹≤C_rN⁴.

Use the SINGLE normal graph ρ=th_N^s+t²g_N^s/2 in (4.2). The exact
terms through order two in t are tW_N^s+t²Z_N^s/2. The mixed Hessian
terms and the entire Taylor remainder have the bound

    ||Rem(N,t)||_X
       ≤C_r[|t|³N⁵+|t|⁴N⁸+(|t|N+|t|²N⁴)³].                   (8.2)

Specifically the mixed term is t³D²O(0)[h,g]/2 and the pure-g term
is t⁴D²O(0)[g,g]/8. For |t|N³≤1, within the fixed graph ball,
(8.2) is at most C'_r|t|³N⁵. The original source and all higher
physical response are included by (4.1) and (4.2); this is not a
formal second-jet approximation with an unspecified N-dependent error.

At t=t_N from (7.4) these hypotheses hold for large N, and

    ||Rem(N,t_N)||_X/ε_N≤C_r t_NN⁶→0.                          (8.3)

Since t_N²/(2ε_N)=N/2, (7.1), (7.5) and (8.3) give

    ||(U_(D_N^s)-U_D)/ε_N-s(i/4)E_D[r/conj(q)]||_X
                  ≤C_r/N+t_N+C_r t_NN⁶→0.                     (8.4)

This is (S1)–(S2) for each separately constructed physical field
relative to the SAME original U_D. No difference of two separate
physical responses was used to generate a negative direction.

The geometry bounds follow directly from (8.1):

    ||ρ_N^s||_C^m≤C_(m,r)(t_NN^m+t_N²N^(m+3))→0.               (8.5)

Thus for all sufficiently large finite N the graph extension in §4
is a smooth ambient diffeomorphism, identity off the chosen collar and
on a neighborhood of every wall point outside A. It carries the whole
material, whole boundary and whole own exterior diffeomorphically to
the new ones; all three connectedness conditions, one-sidedness and
topology are retained. Its displacement is eventually less than half
the fixed original D-to-B gap. Choosing the extension to be identity
near B also preserves the connected shell as an ambient image.
The physical loading remains p with coefficient one in (4.1).

The actual base zero is not divided out or replaced by a new source.
The wall is unchanged on a neighborhood of x*. On a smaller such
neighborhood the difference of actual fields has zero Dirichlet data
on a common fixed smooth wall and tends to zero in local H¹ by (4.1).
Boundary elliptic estimates give convergence of its conormal in C¹.
The transverse zero persists near x* by the inverse-function/degree
argument: on a small coordinate circle q is bounded away from zero,
the maps and their first derivatives converge, their degree remains
one in q coordinates, and their Jacobians stay invertible on the
enclosed disk. The perturbed zero need not sit at exactly x*.

If r≠0, the limiting datum r/conj(q) is smooth, supported and nonzero.
Its outgoing field and far field cannot vanish by the same injectivity
argument as §7. Its entire observer value trace cannot vanish either:
outgoing uniqueness in G_B would first force the field to vanish
outside B, then continuation through the connected G_D would force
its nonzero boundary datum to vanish. Hence the full Cauchy pair is
nonzero, and its convergence is controlled by X as asserted.

## 9. Costs, response range, and the precise endpoint boundary

Equation (7.3) gives ||h_N^s||_L²≥c_r>0 for all large N. From (8.1),
||g_N^s||_L²≤C_rN³. Therefore

    ||ρ_N^s||_L²≥t_N c_r-(t_N²/2)C_rN³≥(c_r/2)t_N,
    ||ρ_N^s||_L²/ε_N≥(c_r/2)N/t_N→∞.                          (9.1)

This is a lower bound on the actual constructed graphs, not an
inference from a divergent upper bound. The C^m upper costs can also
be written C_(m,r)[sqrt(ε_N)N^(m+1/2)+ε_NN^(m+4)]. No lower bound
on ε_N, inverse law N(ε), monotonicity, or uniform rate as the annulus
approaches the vortex is given. All annuli, the fixed body's forward
inverse, its supported q and J lower bounds, the finite phase list,
observer gap/complex width and the chosen r remain fixed before N.

The class r∈R_A is infinite dimensional and two-sided. Its image
(i/4)E_D[r/conj(q)] is nevertheless a specified real functional class
of outgoing fields; no arbitrary outgoing target, image closure, or
actual mismatch membership has been proved. For a nonzero r it is
outside the exact real smooth first-derivative image: equality with
-E_D[qh], h real, would by injectivity give
-|q|²h=i r/4 on its support, equating a real quantity to a nonzero
purely imaginary one. This repeats the exact-image test of C127 and
says nothing about closure.

If B moves as well, the first derivative of the pulled observer value
includes h_B(q_B+Λ_B f), where f=U_D|∂B and q_B is B's own actual
conormal for the same p. The fixed-B theorem does not remove this
term. The divergence inversion in §2 is a bounded tensor construction,
whereas (9.1) forbids identifying these particular physical sequences
with a shape correction of size O(ε_N).

In particular the statement cannot imply an automatic second zero
wall. One may choose a fixed enclosing observer from the strong
analytic near-sphere class in accepted fact_id c9b870abbc056ca4.
The present construction still provides the two signs there, but a
distinct legal separated exact partner at that observer is excluded
by that accepted fact. Thus response attainability and exact-wall
closure are logically separate. This proof supplies the former at the
stated author level, with the costs above, and leaves the latter open.
