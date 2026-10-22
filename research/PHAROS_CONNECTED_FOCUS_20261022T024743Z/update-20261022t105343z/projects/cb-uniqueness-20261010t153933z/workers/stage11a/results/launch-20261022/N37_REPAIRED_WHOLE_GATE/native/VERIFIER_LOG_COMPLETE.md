started_at_utc: 2026-10-22T06:13:16.915383+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a1623e-1429-7312-a620-f4922ab7c5f9
--------
user
Run_id: 20261022T061316Z_210ac2666700. Statement: # Annular phase-vortex control by one actual compensated wall

Worker stage11n, round N37. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED; no native gate is assigned or invoked.
The statement below is one complete candidate, not an accepted fact.

Fix arbitrary k>0 and d in S² before choosing geometry, and keep
p(x)=exp(ik d·x) with coefficient exactly one. A legal CB material D is a
nonempty bounded path-connected open subset of R³ whose entire boundary
Γ is compact, connected, C∞, embedded and one-sided, and whose own
exterior G=R³\closure(D) is connected. Its actual sound-soft total field
U_D=p+s_D has zero trace on all Γ, solves (Δ+k²)U_D=0 throughout G, and
has outgoing s_D. Write q=∂νU_D, with ν directed from material into G,
and H=div_Γν. All surface metrics, gradients, tensors and integrals below
are for the actual induced metric and area dS on Γ.

Let E_D denote the complete outgoing exterior Dirichlet solution map,
Λ_D its material-normal derivative, and T_D its FF4 map:
E_D[z](Rω)=exp(ikR)T_D[z](ω)/(4πR)+O(R^(-2)). These operators are on the
entire actual wall and own exterior. No angular or wall-mode truncation
is used. Let x* be an actual transverse zero of q: q(x*)=0 and the real
differential of (Re q,Im q):Γ→R² has rank two at x*. Such a fixed actual
body and zero exist for every preassigned k,d by accepted
fact_id 710f3a7e2925744b, part B/E. No free density is substituted for q.

Choose a small wall disk on which z=q=u+iv is a smooth coordinate,
mapping onto a Euclidean disk |z|<R*. Set R=|z| and θ=arg z on the
punctured disk, with θ interpreted periodically. Fix numbers
0<a<a0<a1<b1<b0<b<R*. Define the open annulus A={a<R<b}, the open
intermediate annulus A0={a0<R<b0}, and the closed annulus
A1={a1≤R≤b1}. Their preimages in Γ are intended throughout. In
particular q and J=Im(conj(q)∇_Γq) are nonzero on closure(A).

Define the real Fréchet space

    R_A={r∈C∞(Γ;R): supp r⊂A1, ∫Γ r dS=0},

with the C^m seminorms given by suprema of covariant derivatives through
order m. The integral condition is part of the allowed class. Tensor
positivity below means nonnegative self-adjointness for the induced
metric. For vectors v,w, (v⊗w)ξ=v(w·ξ).

Fix also any legal CB observer B with closure(D) compactly contained in
B and connected shell B\closure(D). It is held fixed. Choose a compact
real collar K of the entire ∂B in G, an outward offset Γ' of Γ lying
strictly inside B, and η>0 small enough that
dist(K,Γ')>2η and K_η^C={x+iy:x∈K, |y|≤η} has a complex neighborhood disjoint from the
source singularities on Γ'. Choose σ>0 and put
Q_σ={ζ∈C³:ζ·ζ=1, |Im ζ|≤σ}, using the bilinear dot product in this
constraint. For an outgoing field with its holomorphic extensions set

    ||v||_X=sup_(Q_σ)|F_v|+sup_(K_η^C)|v|,

where F_v is its FF4 far field. Shrink the real collar slightly when
taking Cauchy derivative estimates. This X controls every fixed C^m
seminorm of both the whole ∂B value and the same-normal derivative.

The candidate conclusion is as follows.

1. There is K0∈C∞_c(A;Sym² TΓ), positive semidefinite everywhere and
positive definite on A0, such that div_Γ(K0J)=0. Its associated
circulation w0=K0J is divergence-free and w0·J>0 on A0. There is a
continuous real-linear map r↦L_r from R_A into smooth symmetric tensors
supported in A1 such that

    div_Γ(L_rJ)=r,    ||L_r||_C^m≤C_m||r||_C^m.

Consequently K0±L_r are positive semidefinite for all ||r||_C0<δ,
where δ>0 is fixed. The cone {div_Γ(KJ):K≥0, K∈C∞_c(A;Sym² TΓ)} thus
contains this real neighborhood of zero in R_A. In fact every r∈R_A
and its negative lie in the cone after replacing K0 by λ(r)K0 with a
sufficiently large finite positive λ(r). There is no additional moment
or angular-period condition on this fixed annular class.

2. One finite list of real smooth local phases φ_1,…,φ_M can be chosen
from the fixed base data. They have nonzero gradients on the supports
used below, and all mixed gradients ∇(φ_i±φ_j), i≠j, are bounded away
from zero wherever the corresponding supports overlap. For every fixed
r∈R_A there are real smooth compactly supported amplitudes a_j^± in A
such that

    K_r^±=λ(r)K0±L_r
          =Σ_(j=1)^M (a_j^±)² |∇φ_j|^(-1)(I-e_j⊗e_j),
    e_j=∇φ_j/|∇φ_j|,       div_Γ(K_r^±J)=±r.

For the small C0 ball one may take λ(r)=1. This is a finite number of
carriers with smooth functional envelopes, not a finite-dimensional
response space. Constants in higher derivative estimates may depend on
the corresponding derivatives of the fixed r.

3. For each sign form the SINGLE real profile and its COMPLETE real
compensator

    h_N^±=Σ_j a_j^± cos(Nφ_j),
    g_N^±=H(h_N^±)²+2h_N^± Re[Λ_D(qh_N^±)/q],
    W_N^±=-E_D[qh_N^±].

All supported quotients are extended by zero; no division occurs at x*
or at any other zero of q. For all sufficiently large integers N set

    m_N=max(||W_N^+||_X,||W_N^-||_X)>0,
    t_N=sqrt(Nm_N),    ε_N=m_N=t_N²/N,
    ρ_N^±=t_Nh_N^±+(t_N²/2)g_N^±.

There are actual lawful materials D_N^± whose complete boundaries are
the normal graphs ρ_N^± of the SINGLE original wall Γ, preserving all
three connectedness conditions and its topology. They use precisely p
with coefficient one. The graph is identically zero off A, including a
whole neighborhood of x*. The fixed B remains separated and unchanged.
For every fixed m, ||ρ_N^±||_C^m→0, and

    (U_(D_N^±)-U_D)/ε_N → ±(i/4)E_D[r/conj(q)]    in X.             (S1)

Both signs are realized separately relative to U_D, not by subtracting
two physical responses to define a direction. For r≠0 the displayed
outgoing limit and its complete observer value/Cauchy pair are nonzero.
The actual perturbed conormal retains a nearby transverse zero; its
location need not equal x*. The original zero point and its neighboring
wall geometry are fixed, not an artificially prescribed conormal value.

For the fixed r the quantitative bounds furnished by the construction
are

    m_N=O_L(N^(-L)) for every fixed L,
    ||ρ_N^±||_C^m≤C_(m,r)[t_NN^m+t_N²N^(m+3)],
    ||(U_(D_N^±)-U_D)/ε_N ∓(i/4)E_D[r/conj(q)]||_X
          ≤C_r/N+t_N+C_r t_NN^6.                                  (S2)

The constants are fixed for this body, observer, annuli, finite phase
list and r; no lower decay rate or monotonicity of m_N is claimed.
Moreover ||ρ_N^±||_L²(Γ)/ε_N≥c_rN/t_N for all sufficiently large N,
so this normalized geometric cost diverges.

This is a two-sided functional class of actual normalized increments
at one fixed body and fixed observation wall. It does not put an actual
two-wall mismatch in that class, supply a bounded physical shape
inverse, allow a same-scale moving observer without its additional
transport term, or provide cumulative costs for an iteration. It gives
no second entire zero wall, equal-FF4 pair, or general CB uniqueness
claim. The native status is AUTHOR_UNVERIFIED pending any separately
authorized whole-object verification.
. Proof:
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


---

# Source-access appendix for the complete repaired N37 submission

The entire preceding revised P.md is unchanged, SHA256 1a2358b76649b3ec03dec79220d1bd8a85db3b6830ae1e405523b1b469f46054. The entire submitted statement is unchanged, SHA256 210ac2666700d1304573f2e87b34b368a1ed3d5a5d4d5ca503257df0a6350fee. This appendix adds source access and version metadata only; it is not a proof revision or a substitute for sections 6a-6e and 7. The old rejection remains wrong/one critical/zero listed gaps for its previous proof object. Frozen author-status headers document the source versions; the actual native terminal alone will determine this submission's status.

The unpublished original C127 source is not accessible at a public URL and is explicitly cited in the integrated proof. Its exact complete statement, proof and dependency text are therefore reproduced below. The integrated proof already identifies the historical analytic appeals newly supplied for this N37 use. Their unchanged reproduction is not a reliance on those old unsourced appeals, a new assertion of C127's generic-phase theorem, or an acceptance of a fragment. No original review is a correctness premise for the new theorem.

## Exact structured source metadata

[
   {
      "arxiv" : null,
      "authors" : [
         "Gerd Grubb"
      ],
      "cited_for" : "Theorem 7.5; Theorem 7.13(1),(3); Theorem 7.18(1); Corollary 7.19(1): compactly localized Sobolev mapping, classical (1,0) composition with order remainder, and elliptic parametrices. Proofs read. Actual global surface and finite-family derivative bounds supplied in P sections 6a-6d.",
      "key" : "Grubb-dist7n",
      "paper_id" : "Grubb-dist7n",
      "title" : "Distributions and Operators, Chapter 7: Pseudodifferential operators on open sets",
      "url" : "https://web.math.ku.dk/~grubb/dist7n.pdf",
      "version_sha256" : "f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8",
      "year" : 2009
   },
   {
      "arxiv" : null,
      "authors" : [
         "Michael Taylor"
      ],
      "cited_for" : "Section 2.2, equations (2.2.1)-(2.2.9), printed pp.12-13: smooth Laplace layers and local DtN construction. The distinct exterior normal, fundamental-solution sign, Helmholtz correction, resonant single layer, and smoothing global exterior term are derived in P section 6b.",
      "key" : "Taylor-dton",
      "paper_id" : "Taylor-dton",
      "title" : "The Dirichlet-to-Neumann Map and Fractal Variants",
      "url" : "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf",
      "version" : "112-page current author PDF retrieved 2026-10-22; URL path is not a revision date",
      "version_sha256" : "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144"
   },
   {
      "arxiv" : null,
      "authors" : [
         "Michael Taylor"
      ],
      "cited_for" : "Chapter I section 8 equations (8.1)-(8.2), smooth coordinate and cotangent principal-symbol invariance; section 1 equations (1.21)-(1.24), off-diagonal smoothness. Supplementary composition/parametrix discussion read, with numbered carrying inputs from Grubb.",
      "key" : "Taylor-psidolect",
      "paper_id" : "Taylor-psidolect",
      "title" : "Short Course on Pseudodifferential Operators",
      "url" : "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf",
      "version" : "Current author download exactly matches shared project copy named 20220620",
      "version_sha256" : "2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475"
   },
   {
      "authors" : [
         "Rethlas project, continuation_127 / CB_NEXT_05 / topology_T032"
      ],
      "cited_for" : "Original candidate002 PROOF sections 1-3 and 7-9: fixed actual original-plane forward inverse, complete X observation and Taylor ball, exact compensation, nonlinear costs, exact-image and moving-observer scope. The response strategy is historical. For this N37 use the new integrated P sections 6a-6e and 7 supply all former section 4/dependency item 4 calculus and uniform remainder appeals and section 5 full-observer transfer. The original generic-phase theorem is not separately asserted or promoted.",
      "commit" : "821773b2f62ab669a6ceef19759acc3b1618e1f9",
      "key" : "local-C127-candidate002",
      "proof_git_blob" : "18f326cfaa658d1f9a440cbe4699fc4ec1fae317",
      "proof_path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/PROOF.md",
      "proof_sha256" : "d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074",
      "repository" : "materials/rethlas-history-20261021/repository.git",
      "review_scope" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/REVIEW_COVERAGE.md at the same commit; candidate002 separately bound R1/R2 addenda, service NOT_SUBMITTED, NOT_FORMALIZED. No original review accepts N37's new claims.",
      "source_type" : "Unpublished historical mathematical manuscript, exact original source appended",
      "statement_git_blob" : "ae1c02d21f836ab620811dbd27de411315c11718",
      "statement_path" : "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/STATEMENT.md",
      "statement_sha256" : "a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7",
      "title" : "Complete compensated response of one actual sound-soft wall",
      "year" : 2026
   }
]

## Original C127 candidate002/STATEMENT.md

SHA256 a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7. Exact commit, source path and review scope are recorded in the structured metadata.

<!-- BEGIN EXACT C127 STATEMENT -->
# Complete compensated response of one actual sound-soft wall

This is a proposed scoped nonlinear response statement. It does not assert an equal-data pair, a matching inverse, a near-root, new uniqueness coverage, or CB/SC completion.

Fix k>0, d in S2, and the coefficient-one incident p(x)=exp(ik d.x). Let D be a nonempty bounded one-sided C-infinity material in R3 such that D, its ENTIRE boundary Gamma=partial D, and its WHOLE own exterior G=R3\closure(D) are EACH connected. Let U_D=p+s_D be its actual sound-soft total field, with only s_D outgoing. Write q=partial_nu U_D, where nu points from material into fluid, H=div_Gamma nu, and Lambda_D for the COMPLETE outgoing exterior Dirichlet-to-normal operator. Let E_D be the complete outgoing Dirichlet solution operator. Far fields use

    E_D[z](r theta)=exp(ikr) T_D[z](theta)/(4pi r)+O(r^-2).

For sigma>0 put K_sigma={zeta in C3:zeta.zeta=1, |Im zeta|<=sigma}, and use the supremum norm Y_sigma on this compact set for the holomorphic extension of a far field. No boundary analyticity is assumed.

There are a relatively compact nonzero-q wall patch, real a in C_c-infinity of that patch, and a real smooth phi with |grad_Gamma phi|>0 on its support, such that

    J=Im(bar(q) grad_Gamma q), e=grad phi/|grad phi|,
    r=div_Gamma[a^2 |grad phi|^-1 (I-e tensor e)J]

is not identically zero. Division by q below occurs only on this supported patch; all other normal zeros remain. Define real profiles

    h_N=a cos(N phi),
    g_N=H h_N^2+2h_N Re(Lambda_D(q h_N)/q),
    W_N=-E_D[q h_N].

For each positive integer N, m_N=||W_N^infinity||_Ysigma is positive and satisfies m_N=O(N^-L) for every fixed L, with no monotonicity assertion. Set

    t_N=sqrt(N m_N), epsilon_N=t_N^2/N=m_N,
    rho_N=t_N h_N+(t_N^2/2)g_N.

For all sufficiently large N the SINGLE real normal graph x -> x+rho_N(x)nu(x) bounds a lawful material D_N, related to D by a smooth ambient diffeomorphism equal to the identity outside a fixed collar. Its topology and all three connectedness conditions are preserved. Moreover rho_N tends to zero in every fixed C^m seminorm. Its ACTUAL same-p scattered far field satisfies

    (F_D_N-F_D)/epsilon_N -> G_D=(i/4)T_D[r/bar(q)] !=0

in Y_sigma. In particular every angular mode is included. Epsilon normalizes the response increment; it never changes the incident coefficient.

The limiting G_D is not in the EXACT single-wall real first-derivative image

    { -T_D[q h]: h in C-infinity(Gamma;R) }.

No assertion about the closure of this image or a bounded inverse is made.

There is also a complete fixed-observation version. Let A and B each satisfy these material, whole-boundary and whole-exterior hypotheses, and let closure(A) be strictly inside B, with positive gap and connected shell. Apply the construction to D=A while keeping the entire B fixed. Use the observation norm X defined in the proof, containing Y_sigma and a small complex neighborhood of a fixed real collar of the ENTIRE B wall. Define m_N, t_N and epsilon_N with THIS X norm of W_N. Then the same actual graph construction satisfies

    (U_A_N-U_A)/epsilon_N -> V=(i/4)E_A[r/bar(q_A)]

in X, hence its complete B value and same-oriented normal traces converge in every fixed C^m norm. The limiting Cauchy pair is nonzero. The original positive separation, the two materials' topology and all CB conditions remain. SC is preserved if present at the base.

Thus the actual fixed-B mismatch has an expansion by that specific generated Cauchy pair. The target mismatch is not shown to be its negative or in a controllable cone. This fixed-B assertion does not extend to the same-scale joint moving-wall residual: that residual contains h_B(q_B+Lambda_B f), with f=U_A|B, already at first order. No cumulative matching iteration, protected matched range, or distinct equal-data endpoint is asserted.

<!-- END EXACT C127 STATEMENT -->

## Original C127 candidate002/PROOF.md

SHA256 d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074. Exact commit, source path and review scope are recorded in the structured metadata.

<!-- BEGIN EXACT C127 PROOF -->
# Proof of the scoped response statement

All physical fields are used only in their own fluids. Complex observation points below refer to holomorphic extensions of explicit outgoing representations, not to another obstacle's physical field in solid. All operators are complete; there is no spherical or wall-mode truncation.

## 1. Fixed actual forward problem and a lawful common chart

Choose a smooth tubular collar of the whole compact Gamma and an enclosing sphere Sigma_R. With x=y+s nu(y), extend a scalar normal graph rho by

    Psi_rho(y+s nu(y))=y+[s+eta(s)rho(y)]nu(y),

where eta=1 near zero, is zero near the collar ends, and is fixed. Outside the collar use the identity. The extension is linear and bounded from C1(Gamma) to W1,infinity. If its derivative differs from the identity by less than a fixed number below one, it is a global orientation-preserving diffeomorphism; for smooth rho it is smooth. It is identity near Sigma_R. A small C2 ball also retains a positive tubular/reach margin at this fixed compact embedded surface. Supported graphs retain every other wall point. For a nested pair choose disjoint collars narrower than a fixed fraction of its positive gap.

Let O=B_R minus closure(D), and X0={u in H1(O):Tr_Gamma u=0}. The exact pulled total field solves A(rho)u=l_p, where

    A(rho)[u,v]=int_O C_rho grad u . grad bar(v)
       -k^2 int_O J_rho u bar(v)
       -<Lambda_R Tr_Sigma u,Tr_Sigma v>,
    J_rho=det DPsi_rho,
    C_rho=J_rho DPsi_rho^-1 DPsi_rho^-T,
    l_p(v)=<(partial_r-Lambda_R)p,Tr_Sigma v>.

Here Lambda_R is the FULL outgoing sphere DtN. The nonzero original-plane right side is fixed because the deformation is identity on a neighborhood of Sigma_R. Metric AND mass are retained. The inner homogeneous Dirichlet trace is exactly zero, so no missing inner surface forcing is replaced by a source model.

For completeness the fixed inverse acts on X0 to X0*. Compare A(0) with the coercive form int(|grad u|^2+|u|^2)-<Lambda_R,0 u,u>, where Lambda_R,0 is the exterior Laplace sphere map with multipliers -(ell+1)/R. The volume difference is compact by H1 to L2 compactness; Lambda_R-Lambda_R,0 is lower order than one and therefore compact H1/2 to H-1/2. These full sphere maps have the standard complete separated outgoing spherical-Hankel construction; no finite rows are removed. A(0) is Fredholm of index zero. A kernel element extends to an outgoing homogeneous exterior field with zero whole Gamma trace. The imaginary Green identity forces its complete far field to vanish. Rellich and continuation in connected G force the field to vanish. Thus A(0) is an isomorphism, with finite norm M.

The coefficient maps J_rho,C_rho are analytic in D(Psi_rho) in Linfinity on a small complexified C1 ball; transpose, not complex conjugate transpose, is used in this analytic extension. On REAL rho this is precisely the physical change of variables. There is a fixed constant C_A such that ||A(rho)-A(0)||<=C_A||rho||C1. In a ball of radius less than 1/(2M C_A), Neumann inversion is analytic and bounded by 2M. This is a fixed physical FORWARD inverse, not a real shape-control inverse or an inverse uniform over unrelated geometries. It supplies a third-order Taylor bound in the C1 graph norm for the pulled weak solution. All source changes are included in A(rho)^-1 l_p.

## 2. Complete observation norms

On the fixed sphere let f be the scattered Dirichlet trace. For zeta.zeta=1 its outgoing far field is

    F(zeta)=int_Sigma [ f partial_n exp(-ik zeta.x)
                           -exp(-ik zeta.x) Lambda_R f ].

The bilinear DtN pairing is interpreted in H1/2,H-1/2. The exponential and its derivatives form a bounded smooth family on compact K_sigma. The displayed map is therefore bounded from H1/2(Sigma) into Y_sigma. Together with the H1 trace theorem, section 1 gives an analytic shape-to-far-field map on the fixed C1 ball. In particular for fixed constants B_j,

    ||D F(0)rho|| <= B_1||rho||C1,
    ||D2 F(0)[rho1,rho2]|| <= B_2||rho1||C1||rho2||C1,
    ||F(rho)-F(0)-DF(0)rho-D2F(0)[rho,rho]/2||
          <= B_3||rho||C1^3.                         (2.1)

Norms here may be Y_sigma. They are all-mode bounds. The compact complex characteristic manifold contains neighborhoods of the real sphere; Cauchy inequalities also give each fixed real angular C^m bound, with constants depending on m and sigma.

For the fixed-B assertion choose a compact real collar K of Gamma_B strictly in G_A, with positive distance from closure(A). Choose a smaller smooth outward offset Gamma_A' of A inside B, and support the normal extension strictly inside Gamma_A'. Choose eta>0 so the real clearance of K from Gamma_A' exceeds 2eta, and put K_eta^C={x+i y:x in K, |y|<=eta}. The squared complex distance to every source point on Gamma_A' has positive real part. The principal square-root branch in exp(ik sqrt((z-y0).(z-y0)))/(4pi sqrt((z-y0).(z-y0))) is therefore holomorphic on a neighborhood of this compact set.

The fixed complete outgoing representation on Gamma_A', using its true DtN, bounds the holomorphic field on K_eta^C by its H1/2 trace on Gamma_A'. The graph extension is identity there, so that trace is bounded by the same pulled H1 solution. Define for an outgoing variation

    ||v||_X=||v^infinity||_Ysigma+sup_(K_eta^C)|v|.

Thus (2.1) holds in X too. Reducing the real collar slightly, Cauchy estimates control every real spatial derivative on Gamma_B. Its fixed smooth charts and normal then give both complete value and normal C^m seminorms. No inverse continuation estimate from a small far field is used. No analyticity of Gamma_B is required.

## 3. Exact real compensated boundary jets

On a fixed compact nonzero-q patch choose real a,phi as in the statement. Their existence with nonzero limiting r is proved in section 6. Put h=h_N and g=g_N. For the graph x -> x+(t h+t^2 g/2)nu(x), denote Eulerian first and second total-field derivatives by W,Z. Only these derivatives are outgoing. Differentiating the entire zero-wall trace gives

    W|Gamma=-h q,
    Z|Gamma=-2h partial_nu W-h^2 partial_nu^2 U-gq.

These identities follow from the exact fixed-domain change of variables, so no actual unknown field is evaluated on an inadmissible solid segment. The boundary PDE and zero whole trace give partial_nu^2 U=-Hq, while W=E_D[-hq] gives partial_nu W=-Lambda_D(hq). Hence

    Z|Gamma=2h Lambda_D(qh)+H h^2q-gq
           =2i h Im(bar(q)Lambda_D(qh))/bar(q).        (3.1)

The real g in the statement cancels ONLY the source-parallel part. It includes the complete outgoing imaginary DtN, not just its principal symbol. Since h has compact support inside the nonzero-q patch, g and (3.1) extend smoothly by zero; division elsewhere is unnecessary. Normal rotation and area factors are accounted for by the exact moved-wall trace and the pulled metric/mass; none is an independent incident load.

## 4. Complete fixed-geometry operator calculation

We use the standard smooth-surface classical pseudodifferential calculus, including elliptic parametrices, the principal commutator rule, and the localized noncritical oscillatory expansion stated below. Its applicability to the present complete exterior is as follows. Write Lambda=L+iK entrywise. Bilinear outgoing reciprocity makes L,K real symmetric operators. With Phi+=exp(ik|x-y|)/(4pi|x-y|), (Delta+k^2) Phi+=-delta, the complete exterior representation gives

    S+ Lambda+=-I/2+K0+.

The single-layer trace S+ has principal symbol 1/(2|xi|_Gamma); the smooth-surface double-layer trace K0+ is order -1. An elliptic PARAMETRIX, not an assumed genuine single-layer inverse, proves Lambda+ is classical order one with principal symbol -|xi|_Gamma. Internal Dirichlet resonances do not obstruct this parametrix. Repeating the identity for incoming Phi- and subtracting, both S+-S- and K0+-K0- are smoothing because sin(k|x-y|)/|x-y| and all the needed derivatives are smooth across the diagonal. Another parametrix yields Lambda+-Lambda- smoothing. Real coefficients give Lambda-=bar(Lambda+), so K is smoothing. Every lower-order term of the true exterior operator remains in these conclusions.

Write q=u+i v, with u,v real, and define on real functions

    C=M_u L M_v-M_v L M_u,
    R=M_u K M_u+M_v K M_v,
    A_q h=Im(bar(q)Lambda(qh))=(C+R)h.

Here C is skew-adjoint for real L2(dS), R smoothing. With Fourier convention D=-i partial, cancellation of the order-one terms gives the order-zero principal symbol

    c_0(x,xi)=i hat(xi).J,  J=u grad v-v grad u.

For every real smooth test b, exact transposition gives

    int b h C h=(1/2)int h [M_b,C]h.                   (4.1)

The commutator is order minus one with principal symbol

    -|xi|^-1 grad b . (I-hat(xi) tensor hat(xi))J.      (4.2)

All gradients, norms and area are for the actual induced metric. Lower symbols of C contribute only order minus two after this commutator, including surface-density corrections. One may equivalently use half-density coordinates.

Precisely the standard oscillatory rule used is: if P is classical of order minus one with principal p_-1, a is supported in a smooth coordinate patch and dphi never vanishes there, then

    P(a exp(plus/minus iNphi))
      =N^-1 exp(plus/minus iNphi)p_-1(x,plus/minus dphi)a
                  +O_L2(N^-2).

The remainder uses finitely many fixed symbol/amplitude/phase seminorms and is uniform for bounded test families. This follows by the usual local oscillatory kernel expansion around plus/minus N dphi; integration by parts treats the part off the diagonal. It is the classical smooth calculus, not an analytic-boundary or high-energy scattering approximation.

Apply this rule to (4.1). The symbol (4.2) is even in xi. Both signs of the REAL cosine are kept; the cross terms with phase 2Nphi are nonstationary and rapidly decreasing. The cosine average and transposition each contribute one-half. The smoothing R term also decreases faster than every power after testing. Thus

    N int b h_N A_q h_N
       =-(1/4)int grad b . [a^2|grad phi|^-1 P_perp J]+O_b(N^-1)
       =(1/4)int b r+O_b(N^-1).                        (4.3)

The same holds for complex b by linearity. This is a weak statement on the wall; high-frequency wall sidebands have not been declared absent.

## 5. Uniform all-output limit

The complete outgoing map T_D has a kernel P_infinity(zeta,y), smooth in y and holomorphic in zeta, uniformly bounded in every fixed y seminorm on K_sigma. For example use the mixed-reciprocity kernel given by the actual normal response to exp(-ik zeta.x); its compact-boundary data are holomorphic in zeta, the fixed forward inverse is bounded, and smooth boundary regularity gives the stated seminorms. These are mathematical test incidences, not extra physical loading of D_N.

Apply (4.3) to the uniformly smooth tests P_infinity(zeta,y)/bar(q(y)), cut off to a slightly larger nonzero-q patch. From (3.1) one obtains

    ||N Z_N^infinity-(i/2)T_D[r/bar(q)]||_Ysigma<=C/N. (5.1)

Direct repeated integration by parts against the same smooth kernel gives

    ||W_N^infinity||_Ysigma<=C_L N^-L for every fixed L. (5.2)

In the fixed-B version, the outgoing Poisson kernel at K_eta^C is also holomorphic in the observation and smooth in the wall variable, uniformly on that compact set. The same argument proves (5.1)–(5.2) in X with the corresponding complete outgoing fields. It directly pays all fixed-B Cauchy derivatives, not by continuation from the far field. These are estimates of complete kernels and include all angular and spatial tails.

## 6. Actual original-plane nonvanishing

The actual q cannot vanish on an open wall patch. Nor can it have a constant phase on a nonzero-q open patch. For either assertion, the relevant complex field or a constant-phase-rotated real component of U has zero value and normal Cauchy data on that patch. Its local zero extension across that smooth wall solves the constant-coefficient Helmholtz equation distributionally: both jumps vanish. Elliptic regularity/analytic continuation makes it zero in a neighborhood, then in the connected own exterior. In the constant-phase case this would make U real up to one constant phase. Both conclusions contradict U=exp(ik d.x)+O(1/|x|) along an unbounded sequence on the d ray. This argument uses an auxiliary Cauchy-zero extension, not a physical field through material.

It follows that there is a patch with q nonzero and J nonzero at some point. Choose dphi there not parallel to J and shrink the patch so dphi stays nonzero. The vector V0=|grad phi|^-1 P_perp J is nonzero at that point. Choose a real compact bump with a=1 there and directional derivative V0.grad a different from -div(V0)/2. Then r=div(a^2 V0) is not identically zero. The datum r/bar(q) is smooth, supported and nonzero. Its complete outgoing far field is nonzero by Rellich and own-exterior continuation. This proves the nonvanishing in the statement without a quantitative normal lower bound outside the chosen patch.

## 7. Polynomial remainder and source-based amplitude

For every fixed m, ||h_N||Cm<=C_m N^m. Fixed-domain boundary elliptic regularity gives Lambda:H^(m+3)->H^(m+2). Surface dimension two and Sobolev embedding H^(m+2)->Cm, together with Leibniz on each derivative and the supported division, give

    ||g_N||Cm<=C_m N^(m+3).

In particular ||h_N||C1<=CN and ||g_N||C1<=CN^4. Insert rho=t h_N+t^2 g_N/2 in (2.1). The exact terms through order two are t W_N+t^2 Z_N/2. The remaining terms, including both mixed Hessian terms, obey

    ||Rem(N,t)||<=C[|t|^3 N^5+|t|^4 N^8
                                  +( |t|N+|t|^2N^4 )^3]. (7.1)

If |t|N^3<=1 this is at most C' |t|^3N^5. Constants come from the SAME fixed physical inverse, chart and observation norm and do not depend on N,t. No actual source derivative or high-frequency normal factor is silently frozen.

For the far-field statement m_N=||W_N^infinity||Ysigma>0. For the fixed-B statement use m_N=||W_N||X>0 instead; a far-field-only amplitude does not control near-field observations. Positivity follows because qh_N is nonzero and the full outgoing map is injective. Equations (5.2) imply t_N=sqrt(Nm_N) tends to zero faster than every fixed inverse power. With epsilon_N=t_N^2/N=m_N,

    ||t_N W_N||/epsilon_N<=t_N ->0,
    ||Rem(N,t_N)||/epsilon_N<=C t_N N^6 ->0.

Using (5.1) and the Taylor factor one-half now proves the claimed limit with factor i/4. Further,

    ||rho_N||Cm<=C_m[t_N N^m+t_N^2 N^(m+3)] ->0

for EVERY fixed m. Thus all sufficiently large finite graphs are lawful smooth ambient images and preserve topology, entire boundaries and own exteriors. For the nested version their displacement is eventually less than half the old gap. No diagonal collapse is used. This is a sequence of small physical responses at the fixed base, not an iteration towards matching.

## 8. Exact single-wall range distinction and fixed-B identification

If the nonzero limit G_D equaled -T_D[q h] for a smooth REAL h, complete far-field uniqueness would give -qh=i r/(4bar(q)) on the whole wall. On the supported patch multiplication by bar(q) equates a real quantity to a nonzero purely imaginary quantity, impossible. This says nothing about the closure of the derivative image or the combined two-wall derivative.

For fixed B all real observation points are in G_A for large N. With f=U_A|B, the actual own-exterior relation is partial_nuB U_A=q_B+Lambda_B f. The X convergence therefore gives the complete actual expansion

    (U_A_N|B, partial_nuB U_A_N-q_B)
      =(f,Lambda_B f)+epsilon_N(V|B,partial_nuB V)+o(epsilon_N)

in every fixed C^m norm. B and its actual q_B are fixed because its material does not change. The limiting value trace cannot be zero: outgoing uniqueness on B would then annihilate V outside B and continuation in connected G_A would contradict its nonzero A trace. Both fields keep exactly the original p; only their difference and V are outgoing.

## 9. Limit of the conclusion

The generated r is a supported divergence from a nonnegative squared real amplitude. Its sign cannot be freely chosen by negating the oscillation. Pairing the two-wall directions with the actual residual reproduces a positive-cone condition; no span-surjectivity or target-alignment assertion appears in this theorem. For a moving B the actual pulled value U_A,N(X_B,N) has first derivative -Tr_B E_A(q_A h_A)+h_B(q_B+Lambda_B f). Thus the fixed-B assertion is not a same-scale moving-wall assertion. The present proof supplies no equality of the two complete far fields, protected matching neighborhood, cumulative continuation, or CB/SC terminal result.

<!-- END EXACT C127 PROOF -->

## Original C127 candidate002/DEPENDENCIES.md

SHA256 c50c559ccbc872ec23e02c9d9bb80cdfffdd851989e4938af553a7cdc8a6cc7e. Exact commit, source path and review scope are recorded in the structured metadata.

<!-- BEGIN EXACT C127 DEPENDENCIES -->
# Exact dependency and comparison boundary

The declared validation object is STATEMENT.md and its complete PROOF.md, together with the present dependency boundary and the mathematical prior extracts listed below. It is a fixed-geometry nonlinear response result, not a solution of the original equal-data problem. No author, service, peer, ROOT or historical verdict is a premise.

## Analytic facts and their precise uses

1. For a bounded smooth obstacle with connected own exterior, the outgoing exterior Helmholtz Dirichlet problem at a real k>0 has a unique solution for every H^(1/2) boundary trace; its normal trace is in H^(-1/2). On smooth data all local boundary derivatives are smooth. No interior nonresonance is assumed. PROOF sections 1 and 4 reconstruct the fixed weak inverse, its exact outgoing sphere condition, and the layer parametrix used here. The norm of this fixed inverse is finite but is not uniform over a new class of domains.
2. Rellich uniqueness, distributional Cauchy-zero extension, and unique continuation are used in a connected actual exterior. A zero value and normal jump permit a local auxiliary extension of zero across a smooth wall. No unknown physical field is continued through an opponent's solid. Section 6 explains the source-specific plane-at-infinity contradiction.
3. Fixed smooth-domain trace/elliptic regularity, Rellich compact embedding and Sobolev embedding are used in the spaces and derivative orders printed in sections 1, 2 and 7. The exterior DtN is order one. The proof does not assume it is a real shape-control inverse.
4. The ordinary classical smooth pseudodifferential calculus supplies an elliptic parametrix, the leading commutator symbol, and the localized noncritical oscillatory expansion stated explicitly in section 4. The complete exterior sign and smoothing imaginary part are derived there using outgoing and incoming layer kernels. A parametrix is sufficient; no invertible single-layer trace at resonance is assumed. The full second jet and exact skew-adjoint identity precede the symbol estimate. No one-sided angular truncation occurs.
5. Bounded holomorphic observation follows from the fixed outgoing representation and compact complex observation sets. The shape-to-observation map is analytic on a fixed small complex C1 parameter ball by the weak-operator Neumann series. This is ordinary forward differentiability, not an analytic matching section. The separate fixed-B amplitude is defined using X, not Y_sigma alone.

These are standard analytic tools. The packet is not a claim to reprove general elliptic theory. Their complete specialized hypotheses, signs, domains and application are given in the proof; the historical mathematical extracts supply the closest full local derivations used for comparison.

## Exact local predecessor extracts

The extracts retain complete mathematical sections and omit prior report headers and verdict sections to protect the reviewers' initial reconstruction. Extraction intervals and original SHA256 are bound in PRIOR_SOURCE_BINDING.json. No original file is changed.

- C067 HOSTILE_SECOND_JET_CHECK, original blob 05a74726c324b48bd6c4acbcc0a181e692e2d246: complete mathematical sections 1–6, lines 7–195. This already derives full second jets, exterior DtN singular structure and smoothing incoming/outgoing difference, nonconstant-phase use, and real linear-span density. It expressly does not supply physical cone attainability or a quantitative nonlinear correction.
- C067 SIGN_CHECK, original blob fa80badd3b2dffd5b9884e19b3e90e5e833b0c58: complete mathematical sections 1–6, lines 7–274. This already derives the stationary residual Hessian, exact symmetrization, order-minus-one phase-gradient symbol, real oscillatory controls, and conditional descent when a sign is available. The variable monotone phase condition remains outside that conclusion. These formulas and the conditional sign test are REUSE, not a current novelty claim.
- C099 CORRUGATION_MODEL_TEST, original blob e0a62c300a1834590b994ee9830fef1fd667a4d5: entire 37-line note. This is an exact flat auxiliary calibration, not an actual bounded obstacle theorem. Its final unpaid arrow is curved whole-response phase transfer with nonlinear/strong costs. It is a comparison, not a premise about a physical candidate.

## Difference being put to independent scrutiny

The proposed additional statement is the complete output limit for a specifically compensated actual-wall corrugation, followed by a source-based amplitude choice that pays the nonlinear remainder in every fixed smooth geometry seminorm. It includes a separate full fixed-B Cauchy version in a stronger observation norm. It uses the SAME actual original-plane normal q and complete outgoing operator throughout.

The elementary phase nonvanishing, second-shape formulas, commutator calculus, fixed forward analytic inverse, optical law and the surviving cone condition are old/standard. None is separately submitted as a new result. Whether the assembled scoped statement is beyond these precisely read prior assertions is for separate assessment; worldwide and whole-corpus novelty are UNKNOWN.

## Excluded applications

No stationary pair, matched pair, decreasing residual, target-aligned cone, bounded inverse, cumulative matching path, new uniqueness region or original CB/SC terminal theorem is established. The fixed-B expansion is not a joint moving-wall expansion at the same scale. A far-field-only amplitude does not pay fixed-B near-field data. A real linear span is not a physical cone, and an exact-image distinction is not a closure or controllability theorem. Strong geometry cost divided by response scale diverges for this sequence. No C095/C105 inverse, auxiliary illumination or hidden acceptance is imported.

<!-- END EXACT C127 DEPENDENCIES -->

## Original author source-version and reading record

The following frozen record is supplied to resolve the integrated proof's SOURCE_READINGS reference. Its statements about authorization refer to the earlier author-repair round, not the current one-gate TASK.

<!-- BEGIN EXACT SOURCE_READINGS -->
# Primary-source and reading record for the whole N37 repair

Reader: stage11a, round 39, 2026-10-22 UTC. Execution backend: PHAROS.
This is a source record, not a correctness verdict. No gate was invoked.

## Frozen object and actual rejection

The actual terminal JSON in the preceding N37_WHOLE_PHYSICAL_RESPONSE_GATE
packet was read completely, including its repair hints. The actual verdict is
wrong / 1 critical / 0 listed gaps, run20261022T051406Z_210ac2666700. Its
P5 defect is the unsourced calculus and unproved uniform oscillatory remainder
in N37 section 6/(6.4), repeated in the C127 appendix. The terminal report
explicitly distinguishes a rejected proof from a refuted conclusion.

The complete original N37 proof was read in bounded sections, including the
annular construction, supported divergence lift, finite tensor decomposition,
full fixed-load problem, compensation, both signs, nonlinear error and cost.
The complete C127 candidate002 proof and dependency list were read directly
from their preserved source copies. No original artifact or verdict was
edited. S.md is byte-identical to original N37 S. SOURCE_BINDING.json records
the exact original and revised hashes; PROOF.diff is the complete textual diff.

The current TASK was read first. The current operational direction and the
Do not cite / superseded section of expert_guidance/GUIDANCE.md were read.
Indexed gm_search recalled the original author object, the actual rejection,
and the main synthesis. fact_search preceded the new derivation. Native
710f3a7e2925744b and c9b870abbc056ca4 statements were retrieved; their uses
remain exactly the actual finite-body/transverse-zero input and the endpoint
countertest. Native 9c6765dbbdd8695f's proof was inspected for its precise
Taylor source and layer construction. It is NOT a new predecessor. The
revised proof supplies its own specialized construction and cites the primary
source. No A36/A37 or uniform moving-base candidate is a premise.

## Primary sources actually read

1. Gerd Grubb, *Distributions and Operators*, chapter 7 author PDF
   [dist7n.pdf](https://web.math.ku.dk/~grubb/dist7n.pdf), printed pp.163–194.
   Current author download was compared with the existing project copy
   Grubb_Distributions_Operators_ch7_author_2008.pdf and is byte-identical.
   The book's publication year is 2009; the old local filename is not used
   to infer a revision date. Exact version is identified by the hash below.
   Definitions 7.1–7.2 were read, Theorem 7.5 and its full Fourier/Sobolev
   proof were read, Theorem 7.13 and its complete proof were read, and
   Theorem 7.18 plus Corollary 7.19 and their proofs were read. Printed p.178
   was additionally rendered and inspected: the overlined D denotes +i∂,
   while unbarred D in the composition formula is -i∂. This avoids the
   ambiguous plain-text extraction. Only scalar (1,0), classical, properly
   localized versions are used. The partition/parametrix globalization is
   written in P §6a, and the actual finite seminorm bound is derived in
   §§6c–6d rather than inferred from a qualitative source statement.

2. Michael Taylor, *The Dirichlet-to-Neumann Map and Fractal Variants*,
   [current author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf),
   112 PDF pages, downloaded 2026-10-22. The URL's 2018 path is not a
   claim about the revision date; this PDF includes later bibliography.
   §2.2, equations (2.2.1)–(2.2.14), printed pp.12–13, was read in full,
   together with its definitions of the fundamental solution, regions,
   normals and layer traces. Only (2.2.1)–(2.2.9) is used for the local
   construction. Taylor uses a kernel for Δ rather than our -δ fundamental
   solution, and a bounded interior DtN. P §6b computes our positive
   single-layer symbol, exterior +1/2 double-layer trace, negative DtN
   principal symbol, Helmholtz corrections, complete exterior correction,
   and smoothing incoming/outgoing difference. No Markov, positivity,
   fractal, or interior invertibility conclusion is imported.

3. Michael Taylor, *Short Course on Pseudodifferential Operators*,
   [current author PDF](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf).
   Current download is byte-identical to the project's file named
   Taylor_Short_Course_Pseudodifferential_Operators_20220620.pdf. Read
   Chapter I §1 definitions and kernel estimates, §2 composition and
   commutators, §3 the L2/Sobolev statements used here, §4 the parametrix
   construction, and §8 the complete coordinate-invariance discussion.
   The carrying uses are the smooth-chart/cotangent rule (8.1)–(8.2)
   and off-diagonal smoothness (1.21)–(1.24). Grubb supplies the numbered
   composition/parametrix results and the longer proofs. No rough-symbol,
   rough-boundary or noncompact bounded-geometry result is used.

4. Lawrence C. Evans and Maciej Zworski, *Lectures on Semiclassical
   Analysis*, version 0.2, [MIT-hosted author notes](https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf),
   231 PDF pages. Read Theorem 3.15 and proof (printed p.41), Theorem 4.8
   and proof (pp.53–54), and the §4.2 definition that its symbols are in
   Schwartz space. Also read the adjacent special bilinear-phase formula
   3.16. These are checked leads from the repair hints, not adopted inputs.
   3.15 concerns a compact amplitude and an isolated nondegenerate critical
   point; 4.8 starts with Schwartz symbols. They do not by themselves
   construct the exterior DtN or give our required finite-family bound.
   The actual N37 phases are all linear in one q chart; P §6d proves the
   Fourier-shift remainder directly, avoiding any unverified passage to a
   different symbol class or h-dependent amplitude family.

The sources above are all official author-hosted primary texts. The theorem
search tool was queried for the smooth-boundary Helmholtz DtN statement.
It returned Laplace/interior statements (including arXiv:1406.0934,
Theorem 3.2), not the complete outgoing construction needed here. None of
those search hits is a carrying citation and no unexamined arXiv theorem
was adopted. Targeted primary retrieval was used thereafter. No broad
library reproving, public upload, private-draft external query, or new actor
was used. The search-math-results and direct-proving procedures were applied
to this bounded repair; all intermediate calculations stay inside one proof.

## Exact source versions

Files are in this worker's downloads/n37-calculus/. Grubb and Taylor short
course text files were reused from the shared project copies after exact
PDF matching; the other two PDFs were extracted once in this round.

| File | SHA256 |
|---|---|
| Grubb_ch7_current.pdf | f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8 |
| Grubb_ch7_current.txt | a3c86b4ac07003d91faabd1328362f67e971c18a82c6c8108df4bcca338a1649 |
| Taylor_DtN_20261022.pdf | 925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144 |
| Taylor_DtN_20261022.txt | 59174a5bd1bbff7c9f8d2c49caa4a9faa0b066a167003f358714c41949b43d72 |
| Taylor_ShortCourse_current.pdf | 2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475 |
| Taylor_ShortCourse_current.txt | 88622d0335cd45a1d6b96ec80a9fd58fab9ab3c156c90f08839e50b45c0defab |
| Evans_Zworski_v02.pdf | 7267b3f19915ee537a63b3fba59bbb8b7e95a9aab5d6f4f6b191b5d7c18af6fb |
| Evans_Zworski_v02.txt | 37c6d1435a27d8f0040c9cc4a32914b325c112373e07841f64cac26aee299e13 |

The old frozen source S/P and rejected terminal JSON are copied into sources/
for access and hash comparison. They remain historical artifacts. No review
body from another worker was counted as a new personal read, and no previous
no-gap opinion is treated as acceptance of this repair.

<!-- END EXACT SOURCE_READINGS -->


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json.
codex
I’ll use the sequential verification, reference-checking, and report-synthesis skills in that order. I’ll check the proof and cited facts, then write the verdict JSON to the requested path.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat ../fact_graph/facts/c9b870abbc056ca4.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c9b870abbc056ca4
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [f0504a2b98a31670]
glossary_introduces: {}
external_refs: [{"key": "C043-phase031-B", "title": "Actual whole-wall H1 gap and small-capacity reference uniqueness", "year": 2026, "cited_for": "Theorem B; complete original proof and review, commit 5afeef3da02a27edf671e3b35f90083fd504ec03; exact prefix and hashes in SOURCE_SCOPE.md", "source_type": "reviewed historical project manuscript"}, {"key": "C137-packet002", "title": "C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family", "year": 2026, "cited_for": "Lemma 2 and Lemma 6 original-load/gluing only; commit 99e34bc1c748dda09f0130ed9220dc87be4813da", "source_type": "reviewed historical project manuscript"}, {"key": "C139-P1-P2", "title": "C139 — B_all: full physical closure and explicit predecessor interface", "year": 2026, "cited_for": "Exact P1/P2 and PROOF §§2.1–2.6, all positive starting radii; commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df", "source_type": "reviewed historical project manuscript"}, {"key": "Demailly2012", "authors": ["Jean-Pierre Demailly"], "title": "Complex Analytic and Differential Geometry", "year": 2012, "cited_for": "Chapter II Theorem 5.9, Lemma 8.1(a), proof of Proposition 8.2; exact saved 2012-06-21 primary text read", "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf"}, {"key": "Denkowski2014", "authors": ["Maciej P. Denkowski"], "title": "A c-holomorphic effective Nullstellensatz with parameter", "arxiv": "1406.5310v1", "year": 2014, "cited_for": "Lemma 2.1 integral method only, directly reproduced; no use of Theorem 1.1 or infinite-dimensional parameter specialization", "grounding": "sources/consumer_author/SEARCH_RECORD.json", "theorem_id": "Lemma 2.1"}]
---

## statement
# A strong analytic neighborhood of every fixed sphere has a singleton full CB fiber

execution_backend: PHAROS. Author: stage11a, continuation round22.
Status: AUTHOR_UNVERIFIED, one complete integration proof; no fact_submit.
The two new source modules are reproduced internally in P.md and are not
asserted to be accepted predecessors. The direct native predecessor is
f0504a2b98a31670, used only at its accepted parts 2 and 5.
The frozen status prose in its saved statement predates its acceptance.

## Physical class and analytic norm

Fix \(k>0\), \(d\in\mathbb S^2\), \(a>0\), and \(c\in\mathbb R^3\).
The original incident field is \(p(x)=e^{ikd\cdot x}\), with coefficient
exactly one. A legal CB obstacle \(C\) is a nonempty bounded open
subset of \(\mathbb R^3\) with path-connected material, complete compact
connected embedded one-sided \(C^\infty\) boundary, and connected complete
exterior \(G_C=\mathbb R^3\setminus\overline C\). Handles are allowed.

Its actual sound-soft total field \(U_C=p+s_C\) solves
\[
 (\Delta+k^2)U_C=0\ \text{on all of }G_C,\qquad
 U_C|_{\partial C}=0,
\]
where \(s_C\) is outgoing. The complete complex FF4 convention is
\[
 s_C(R\theta)=\frac{e^{ikR}}{4\pi R}F_C(\theta;d,k)+O(R^{-2}).
\]
Define its full same-experiment fiber by
\[
 \mathcal F_{k,d}(C)=
 \{B:B\text{ is any legal CB obstacle},\
       F_B(\theta;d,k)=F_C(\theta;d,k)\ 
                         \text{for every }\theta\in\mathbb S^2\}.
\]
No a priori geometric, analytic, spectral, size, response, or proximity
condition is imposed on \(B\) beyond this original class.

On complex vectors the dot product is bilinear and the norm is Hermitian.
For \(\sigma>0\) put
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\}.
\]
For \(f\) holomorphic on an open neighborhood in \(Q\) of
\(\overline{Q_\sigma}\), real on the real sphere, put
\[
 \|f\|_\sigma=\sup_{\overline{Q_\sigma}}|f|,\qquad
 D_f=\{c+r\omega:\omega\in\mathbb S^2,\ 0\le r<a+f(\omega)\}.
\]
The positive radial function includes a neighborhood of \(c\) in this
material. The closure of \(Q_\sigma\) is compact: if \(\omega=u+iv\in Q\),
then \(u\cdot v=0\) and \(|u|^2=1+|v|^2\).

For any fixed \(0<\rho<a/4\) and \(L_{\rm ann}>a\), write
\[
 K_{\rho,L_{\rm ann}}=\{x\in\mathbb R^3:\rho\le|x-c|\le L_{\rm ann}\},
 \quad
 T_\tau=\{z\in\mathbb C^3:\operatorname{dist}(z,K_{\rho,L_{\rm ann}})<\tau\}.
\]

## Scoped external results and accepted native input

The following historical results are used as explicit external results,
with their original proofs, exact immutable bindings, and actual original
reviews preserved in sources/ and SOURCE_ACCESS.md. Their original
correct returns do not verify this new integration. They are not new
hypotheses on \(f\) or on a competitor.

**C043 phase031(B), absolute capacity uniqueness.**
For compact \(K\subset\mathbb R^3\), define
\[
 \operatorname{cap}_N(K)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \eta\ge1\ {\rm near}\ K}}\int_{\mathbb R^3}|\nabla\eta|^2.
\]
For every \(k,R>0\) there is \(\epsilon_{043}(k,R)>0\), uniform in
the center and the real unit incident direction, such that any bounded
open one-sided smooth reference \(C\), with connected complete exterior,
\(\overline C\subset B_R(c)\), and
\(\operatorname{cap}_N(\overline C)<\epsilon_{043}(k,R)\), is uniquely
determined among all obstacles of that admissible class by the complete
complex far field for the same coefficient-one plane. That historical
class also allows multiple material components and the empty obstacle;
only its legal-CB subcase is needed here. The competitor has no
containment, capacity, or nesting premise.
Source: local-C043-phase031, theorem B, commit
5afeef3da02a27edf671e3b35f90083fd504ec03. The complete S/P and actual
review are saved. This is absolute capacity, not the capacity of a
symmetric difference.

**C137, fixed complete outgoing inverse and physical load.**
For the fixed real annulus \(\mathcal A=\{x:a<|x|<b\}\), \(b>a\),
let \(V=\{v\in H^1(\mathcal A;\mathbb C):\operatorname{Tr}_{|x|=a}v=0\}\)
with its full \(H^1\) norm and anti-dual \(V'\). The full outgoing
DtN \(\Lambda_b\), whose degree-\(\ell\) multiplier is
\(k(h_\ell^{(1)})'(kb)/h_\ell^{(1)}(kb)\), is bounded
\(H^{1/2}(S_b)\to H^{-1/2}(S_b)\), with norm at most \(1+1/b+k\)
in the area-normalized spectral sphere norms. The operator
\[
 \langle B_0w,v\rangle
 =\int_{\mathcal A}(\nabla w\cdot\nabla\bar v-k^2w\bar v)
       -\langle\Lambda_b\operatorname{Tr}_bw,\operatorname{Tr}_bv\rangle
\]
has a finite inverse \(V'\to V\) for every \(k>0\).
All outgoing angular modes are retained; the complete radial extension
of trace \(g=\sum g_{\ell m}Y_{\ell m}\) is
\(\sum g_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}/h_\ell^{(1)}(kb)\).
The actual total-field load is
\(\langle(\partial_r-\Lambda_b)p,\operatorname{Tr}_bv\rangle\).
Source: local-C137-packet002, Lemma 2 and Lemma 6 equation (6.1)
and its gluing proof, commit 99e34bc1c748dda09f0130ed9220dc87be4813da.
Only this fixed inverse, full radial representation, and original-load
scope is used. The new complex coefficients and their holomorphic
inverse family are proved internally.

**C139, complete sphere continuation and positive-radius common-germ law.**
Put \(A=ka\), \(h_\ell^{(1)}=j_\ell+i y_\ell\), where \(j_\ell,y_\ell\)
are the spherical Bessel functions, and let \(P_\ell\) be the Legendre
polynomial with \(P_\ell(1)=1\). The complete series is
\[
 W_A(t,\mu)=\sum_{\ell=0}^\infty(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell^{(1)}(A)}
                     h_\ell^{(1)}(t)\right]P_\ell(\mu).
\]
P1 gives its holomorphic realization on \(\mathbb C^*\times\mathbb C\),
full finite-derivative convergence on compact punctured real sets, and
the actual homogeneous sphere continuation
\[
 \widetilde U_0(x)=e^{ikd\cdot c}
 W_A\left(k|x-c|,\frac{(x-c)\cdot d}{|x-c|}\right),\quad x\ne c.
\]
It solves Helmholtz, equals the actual ball field outside \(B_a(c)\),
is invariant under rotations about \(c+\mathbb Rd\), and equals
\(p+O(|x-c|^{-1})\) uniformly at real infinity.
Set \(W_A^\sharp(t,\mu)=\overline{W_A(\bar t,\bar\mu)}\).
P2 says that every nonconstant holomorphic disk germ \(\gamma\)
into \(\mathbb C^*\times\mathbb C\) with
\(W_A\circ\gamma=W_A^\sharp\circ\gamma=0\) and positive real
initial radial coordinate \(b>0\) has \(b=A\).
This includes ramified germs and all positive radii. It assumes
no obstacle, center position, simple zero, or unramified projection.
Source: local-C139, PROOF P1/P2 and §§2.1–2.6, commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df.
Those sections reconstruct both inputs in the stated range, including
the full outgoing tail and arbitrary center ends; the original review
explicitly checks them. Thus the spherical application below does not
silently erase a conditional premise of the native fact.

**Native reduction, fact_id f0504a2b98a31670, parts 2 and 5.**
For \(A_0=B_a(c)\), the preceding P1/P2 certify condition (W):
every connected component of
\(G_{A_0}\setminus\{U_{A_0}=0\}\) is unbounded.
For any fixed origin-centered \(0<R_{\rm amb}<S_{\rm amb}<L_{\rm amb}\)
with \(\overline{A_0}\subset B_{R_{\rm amb}}(0)\), there is
\(\delta_{\rm red}>0\), depending only on these fixed data and \(k,d\),
such that every smooth ambient diffeomorphism \(\Psi\), equal to the
identity outside \(B_{S_{\rm amb}}(0)\), with
\[
 t(\Psi):=\sup_{\mathbb R^3}|\Psi-I|
            +\sup_{\mathbb R^3}\|D\Psi-I\|_{\rm op}<\delta_{\rm red},
\]
has legal \(D=\Psi(A_0)\), closure inside \(B_{R_{\rm amb}}(0)\),
and every distinct \(B\in\mathcal F_{k,d}(D)\) satisfies
\(\overline B\Subset D\). In its full conclusion,
\(O_D=G_D\setminus\overline{E(D,B)}=\varnothing\), where \(E(D,B)\)
is the unbounded common exterior. All hidden fluid was included in
\(O_D\) before that conclusion. No initial ball or topology bound
is imposed on \(B\). We do not replace this accepted reduction by
a statement about the difference of two fields in hidden fluid.

## Complete theorem

For EVERY fixed \(k>0\), \(d\in\mathbb S^2\), \(a>0\), and
\(c\in\mathbb R^3\), there are finite \(\sigma>0\) and
\(\varepsilon>0\), chosen before \(f\) and \(B\), such that every
\(f\) holomorphic near \(\overline{Q_\sigma}\), real on \(\mathbb S^2\),
and satisfying \(\|f\|_\sigma<\varepsilon\), defines a legal \(D_f\)
and obeys
\[
                  \mathcal F_{k,d}(D_f)=\{D_f\}.
\]
The competitor ranges over ALL original legal CB obstacles, without
closeness, analyticity, radial form, size, topology, norm, capacity,
or spectral premises beyond the original class.

A choice of the constants is supplied in P.md: first choose
\(\rho\) from the C043 absolute-capacity threshold at \(R=a\);
then take \(L_{\rm ann}=2a\) and the FC values
\(\tau_+=\rho/16\), \(b=(a+L_{\rm ann})/2\), and finite \(\sigma\).
The final \(\varepsilon\) is one positive minimum paying the FC
construction, the consumer's strict tolerances, legality, and the
native global \(C^1\) reduction. It contains no \(B\)-dependent quantity.

This is a fixed strong analytic neighborhood about each fixed sphere.
It does not claim every \(C^1\)-small analytic wall, a radius uniform in
frequency, arbitrary known-body topology, or general CB/SC uniqueness.
C029 already gives a particular \(C^3\) near-\(B_{4/k}\) class against
arbitrary competitors. The present scope overlaps it and proposes a
different, stronger analytic norm neighborhood for every fixed sphere;
no worldwide novelty claim is made.

## proof
# One complete strong-analytic full-fiber proof

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
The source modules below are internal parts of this one proof, not native
predecessors. Their original source/status prose is retained verbatim for
provenance. A statement there that FC or the consumer has a limited scope
describes that frozen module, not the final integration in Part E.

The direct native citation is fact_id f0504a2b98a31670, parts 2 and 5,
at the exact scope stated in S.md. The complete accepted statement is
saved in sources/native/. C043, C137 and C139 are explicit reviewed
historical results with source-access text in SOURCE_ACCESS.md; none has
been assigned an invented fact_id. The historical premises are discharged
at their original reviewed scope, not merely by their status labels.

Every symbol in a frozen block is local to that block. In particular its
\(L\) is the annulus radius \(L_{\rm ann}\), not the origin-centered
\(L_{\rm amb}\) used in Part C. Its FC \(A\in SO(3)\), dimensionless
\(A=ka\), and reference \(A_0\) have different locally declared meanings.
In the final application both blocks use the SAME
\(k,d,a,c,\rho,L_{\rm ann},\sigma,\tau_+=\rho/16\), the SAME original
\(p\), and the SAME exact sphere continuation.

The four frozen source blocks are reproduced in full, including the
entire 642-line FC argument and the entire 569-line consumer argument.
The few escaped closing dollar signs in the FC source are unchanged
source typography; the formulas retain their displayed meanings.
The new mathematics connecting the modules and the native reduction is
in Parts C–E. No mathematical step in either source block is omitted.

# Part A. Full internal fixed-analytic continuation construction

<!-- BEGIN EXACT FC S.md -->
# Fixed analytic known-side inner extension

execution_backend: PHAROS. Author: stage11a, continuation round 21.
Status: AUTHOR_UNVERIFIED; complete affirmative candidate for the assigned FC
question. No fact_submit is authorized or made. Historical inputs retain
their exact original scopes; their reviews do not verify this new argument.

Fix $k>0$, $d\in\mathbb S^2$, $a>0$, $c\in\mathbb R^3$, $L>a$, and
$0<\rho<a/2$, all before the shapes. Retain the one original incident field

\[
 p(x)=e^{ikd\cdot x}
\]

with coefficient exactly one. The dot product on complex vectors is
bilinear; vector norms and distances are Hermitian Euclidean norms. Set

\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\},
\]
\[
 K_{\rho,L}=\{x\in\mathbb R^3:\rho\le |x-c|\le L\},\qquad
 T_\tau=\{z\in\mathbb C^3:\operatorname{dist}(z,K_{\rho,L})<\tau\}.
\]

For a function $f$ holomorphic on a neighborhood in $Q$ of
$\overline{Q_\sigma}$, real on the real sphere, write

\[
 \|f\|_\sigma=\sup_{\overline{Q_\sigma}}|f|,\qquad
 D_f=\{c+r\omega:\omega\in\mathbb S^2, 0\le r<a+f(\omega)\}.
\]

Let $U_f=p+s_f$ be the actual complete sound-soft total field of $D_f$:
it solves $(\Delta+k^2)U_f=0$ on
$G_f=\mathbb R^3\setminus\overline{D_f}$, has zero trace on the whole
wall, and $s_f$ is outgoing. The far field, when named, has the unchanged
FF4 convention $s_f(r\theta)=e^{ikr}F_f(\theta)/(4\pi r)+O(r^{-2})$.
Let $U_0$ be the field of $B_a(c)$.

The exact C139 sphere continuation is denoted $\widetilde U_0$. More
explicitly, let $j_\ell,y_\ell$ be spherical Bessel functions,
$h_\ell^{(1)}=j_\ell+i y_\ell$, and $P_\ell(1)=1$ the Legendre
polynomial. With $A=ka$, C139 P1 supplies the full holomorphic realization
on $\mathbb C^*\times\mathbb C$ of

\[
 W_A(t,\mu)=\sum_{\ell=0}^\infty(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell^{(1)}(A)}
 h_\ell^{(1)}(t)\right]P_\ell(\mu).
\]

On the branch specified below,

\[
 \widetilde U_0(z)=e^{ikd\cdot c}
 W_A\left(kr(z),d\cdot\frac{z-c}{r(z)}\right),\qquad
 r(z)=\sqrt{(z-c)\cdot(z-c)}.
\]

This uses only C139 P1. Its P2 common-zero law and its competitor theorem
are not premises of the present argument.

**Affirmative FC theorem, author candidate.** There are finite
$\sigma>0$, $0<\tau<\rho/4$, $\varepsilon_0>0$, and $C<\infty$,
depending only on the fixed data and the fixed choices made from them,
such that every $f$ above with $\|f\|_\sigma<\varepsilon_0$ defines a
smooth legal CB body and has a single-valued function

\[
 H_f\in\mathcal O(T_\tau),\qquad
 (\Delta_z+k^2)H_f=0,
\]

which agrees with the actual $U_f$ on the entire real exterior portion
$T_\tau\cap\mathbb R^3\cap G_f$, and satisfies

\[
 \|H_f-\widetilde U_0\|_{L^\infty(T_\tau)}
       \le C\|f\|_\sigma.                                      \tag{FC+}
\]

Thus the requested modulus can be chosen as $\varpi(t)=Ct$.
No existence or unknown norm of $H_f$ is a premise.

Here is the complete coefficient interface used to construct it. Choose

\[
 b=(a+L)/2,\quad \tau=\rho/16,\quad r_*=\rho/2,\quad M=L+\tau,
 \quad \Gamma=\sqrt2 M/r_*,
\]
\[
 T=\log(b\Gamma/r_*)+2,\qquad \sigma=e^{T+2}.                    \tag{1}
\]

For any area-orthonormal complex spherical-harmonic basis
$Y_{\ell m}$, $-\ell\le m\le\ell$, on $\mathbb S^2$, let

\[
 g(\omega)=U_f(c+b\omega)-U_0(c+b\omega),\quad
 g_{\ell m}=\int_{\mathbb S^2}g\overline{Y_{\ell m}}\,d\omega,
 \quad g_\ell=\sum_{m=-\ell}^{\ell}g_{\ell m}Y_{\ell m}.
\]

There is a fixed finite $C_b$ such that, for every degree,

\[
 \|g_\ell\|_{L^2(\mathbb S^2)}
 \le C_b\sqrt{2\ell+1}\,e^{-\ell T}\|f\|_\sigma,\qquad \ell\ge0. \tag{2}
\]

The constructed continuation is the full series

\[
 H_f(z)=\widetilde U_0(z)+
 \sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}
 g_{\ell m}\frac{h_\ell^{(1)}(kr(z))}{h_\ell^{(1)}(kb)}
 Y_{\ell m}\left(\frac{z-c}{r(z)}\right).                       \tag{3}
\]

The series is absolutely and uniformly convergent on $T_\tau$, locally
with all holomorphic derivatives. The square root is the principal one;
its argument has positive real part throughout this fixed tube.
The proof gives $C_b,\varepsilon_0,C$ using a fixed complete outgoing
inverse and explicit finite bounds, with no shape-dependent constants.

The role of complex rotations in the proof is to analytically continue
the same coordinate pullback $p(c+Rx)$ of the one prescribed plane.
For real rotations, the computed solution is exactly the same physical
$U_f$ in rotated coordinates. No response for an additional incidence
on the original body is supplied, assumed, measured, or substituted.

This is a known-side theorem for a deliberately strong, fixed analytic
neighborhood of the sphere. It contains no competitor, matching-data
hypothesis, free wall density, field normalization, spectral exclusion,
or finite-mode truncation. It does not assert the later common-zero
hypersurface stability, an accessible-inner-wall comparison, a full-fiber
neighborhood theorem, or general CB/SC uniqueness.

<!-- END EXACT FC S.md -->

<!-- BEGIN EXACT FC P.md -->
# Proof of the fixed analytic inner-extension candidate

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This is one whole proof,
not a sequence of separately accepted lemmas. Its historical inputs are
the scoped C137 fixed outgoing inverse/full radial representation and
C139 P1. Exact source identities and original review scopes are recorded
in SOURCE_SCOPE.md. No part of a20 is used or reproduced.

## 1. Fixed domains, branch, and parameters

Use all definitions in S.md. Put

\[
 b=(a+L)/2,\quad \tau=\rho/16,\quad r_*=\rho/2,\quad
 M=L+\tau,\quad \Gamma=\sqrt2 M/r_*,
\]
\[
 T=\log(b\Gamma/r_*)+2,\qquad \sigma=e^{T+2}.                  \tag{1.1}
\]

These numbers precede every $f$. In particular $T>0$, and

\[
 q:=e^{-T}b\Gamma/r_*=e^{-2}<1.                              \tag{1.2}
\]

For $z\in T_\tau$, choose $x_0\in K_{\rho,L}$ with
$|z-x_0|<\tau$, and write $z-c=x+iy$ with $x,y$ real. Then

\[
 |x|\ge\rho-\tau,\qquad |y|<\tau,\qquad |z-c|<M,
\]
\[
 \operatorname{Re}((z-c)\cdot(z-c))
   =|x|^2-|y|^2>\rho^2-2\rho\tau>0.                         \tag{1.3}
\]

Consequently the principal square root (r(z)) is single-valued and
holomorphic, and

\[
 r_*<|r(z)|<M,\qquad
 \omega(z):=(z-c)/r(z)\in Q,\qquad |\omega(z)|<M/r_* .         \tag{1.4}
\]

C139 P1, with $t=kr(z)$ and $\mu=d\cdot\omega(z)$, therefore
defines the specified $\widetilde U_0$ on this entire tube, using the
same branch as on the real annulus. Its homogeneous Helmholtz equation
there follows from its real equation and holomorphic uniqueness.
The tube is connected: it is the union of open balls of radius $\tau$
with centers in the connected real annulus $K_{\rho,L}$.
No sphere zero-set assertion is used.

Choose once and for all a real $\chi\in C^\infty([a,b])$, equal to
one near $a$, zero near $b$, and with $0\le\chi\le1$. Define

\[
 D_\chi=\|\chi'\|_\infty+7\|\chi\|_\infty/a.                 \tag{1.5}
\]

The reference real annulus is
$\mathcal A=\{x\in\mathbb R^3:a<|x|<b\}$, and

\[
 V=\{v\in H^1(\mathcal A;\mathbb C):\operatorname{Tr}_{|x|=a}v=0\}
\]

has its ordinary full $H^1$ norm. Its anti-dual is denoted (V').

## 2. The fixed complete outgoing inverse being reused

Let $\Lambda_b:H^{1/2}(S_b)\to H^{-1/2}(S_b)$ be the complete
outgoing Helmholtz DtN on $S_b=\{|x|=b\}$. On degree $\ell$ its
eigenvalue is

\[
 \lambda_\ell=k\frac{(h_\ell^{(1)})'(kb)}{h_\ell^{(1)}(kb)}.
\]

The spectral sphere norms include surface area: if
$v(b\omega)=\sum v_{\ell m}Y_{\ell m}(\omega)$, their squared
norms are $b^2\sum_{\ell,m}(1+\ell(\ell+1)/b^2)^s|v_{\ell m}|^2$.
Fix

\[
 C_\Lambda=1+1/b+k,\qquad
 C_S=\|\operatorname{Tr}_b\|_{V\to H^{1/2}(S_b)}<\infty.
\]

Define the reference form, linear in $w$, conjugate-linear in $v$,

\[
 \langle B_0w,v\rangle=
 \int_{\mathcal A}(\nabla w\cdot\nabla\bar v-k^2w\bar v)
 -\langle\Lambda_b\operatorname{Tr}_b w,\operatorname{Tr}_b v\rangle.
                                                                  \tag{2.1}
\]

The precise C137 Lemma 2 input is that $B_0:V\to V'$ is invertible
for this fixed smooth annulus and every $k>0$, with

\[
 M_0=\|B_0^{-1}\|_{V'\to V}<\infty.                            \tag{2.2}
\]

Its proof uses the full outgoing DtN, a coercive shift, compact mass
form, and zero imaginary flux implying zero *entire* outer trace. It
requires no material or shell nonresonance. The original fixed-domain
argument applies to the sphere as inner body. C137 Lemma 6 also gives
the total-field load $(\partial_r-\Lambda_b)p$ and the physical
identification by gluing its full outgoing extension. We use these
already established fixed-domain inputs, not a new ordinary forward
continuity claim from a20.

The exact complete outgoing representation in this input is: if an
outgoing field has trace $v(b\omega)=\sum v_{\ell m}Y_{\ell m}$,
then, for $r>b$, it equals

\[
 \sum_{\ell,m}v_{\ell m}
 \frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kb)}Y_{\ell m}(\omega).
                                                                  \tag{2.3}
\]

The whole-series trace, local $H^1$ convergence, smooth convergence
off $S_b$, and radiation of (2.3) are part of C137 Lemma 2. No
pointwise-in-degree asymptotic is substituted for that full statement.

## 3. Complex angular pullbacks with a uniform first-derivative bound

Let $R_z(t)$ be the usual rotation about the third coordinate axis,
with entries $\cos t,\sin t$, for complex $t$. It satisfies

\[
 R_z(t)^TR_z(t)=I,\quad \det R_z(t)=1,\quad
 \|R_z(t)\|_{\rm op}=e^{|\operatorname{Im}t|}.
\]

For $A\in SO(3;\mathbb R)$ and $|\operatorname{Im}t|<T+1$, put

\[
 R=A R_z(t),\qquad h_R(\theta)=f(R\theta),\quad\theta\in\mathbb S^2.
                                                                  \tag{3.1}
\]

Write $\epsilon=\|f\|_\sigma$. Each $R\theta\$ lies in
$Q_\sigma$. If $R_j(s)$ denotes rotation about the $j$-th real
coordinate axis, then for $|s|\le1/2$,

\[
 \|R R_j(s)\|_{\rm op}
 \le e^{T+1+|\operatorname{Im}s|}
 \le e^{T+3/2}<\sigma.
\]

Its image of a real unit vector remains in $Q$ and has imaginary part
of norm smaller than $\sigma$. Cauchy's estimate, on the circle
$|s|=1/2$, therefore gives

\[
 |h_R|\le\epsilon,\qquad |X_jh_R|\le2\epsilon,\quad j=1,2,3, \tag{3.2}
\]

where $X_j\$ is the real rotation vector field
$(e_j\times\theta)\cdot\nabla_{\mathbb S^2}$. The identity
$\sum_j(e_j\times\theta)\otimes(e_j\times\theta)=I-\theta\otimes\theta$
implies $|\nabla_{\mathbb S^2}h_R|\le\sum_j|X_jh_R|\le6\epsilon$.
These bounds hold uniformly in all $A,t$ in the stated set.

For each fixed $A$, $t\mapsto h_R$ is holomorphic with values in
$C^1(\mathbb S^2)$. Indeed the compositions and their first rotational
derivatives are holomorphic in $t$; the displayed extra margin in
$Q_\sigma$ gives uniform Cauchy estimates on every closed smaller
strip, so the difference quotients converge in that Banach norm.

For any of these complex functions define, on the *real* annulus,

\[
 \Phi_h(x)=x+\chi(r)h(\theta)\theta,\qquad r=|x|,\quad\theta=x/r.
                                                                  \tag{3.3}
\]

No complex spatial value of the smooth cutoff $\chi$ is needed. This
map is a coefficient prescription on a real domain when $h$ is
complex; a geometric image domain is not asserted. For a complex vector
$v=v_r\theta+v_T$, the complex-linear extension of the derivative gives

\[
 (D\Phi_h-I)v=\chi' h v_r\theta
  +\frac\chi r\big[(\nabla_{\mathbb S^2}h\cdot v_T)\theta+h v_T\big].
\]

Thus, with $D_h=D\Phi_h$,

\[
 \|D_h-I\|_{L^\infty({\mathcal A}),\rm op}
   \le D_\chi\epsilon=:\delta.                              \tag{3.4}
\]

## 4. Holomorphic complex-coefficient inversion and the original load

If $\delta<1/2$, set

\[
 J_h=\det D_h,\qquad A_h=J_hD_h^{-1}D_h^{-T}.
\]

The inverse transpose is essential: no Hermitian adjoint or complex
conjugate of the shape occurs. These coefficients agree with the real
change-of-variables formula and are its holomorphic continuation.
The matrix Neumann series and determinant expansion give

\[
 \|D_h^{-1}\|\le2,\quad
 \|D_h^{-1}-I\|\le2\delta,\quad
 |J_h-1|\le3\delta+3\delta^2+\delta^3\le5\delta,
\]
\[
 \|D_h^{-1}D_h^{-T}-I\|\le6\delta,\qquad
 \|A_h-I\|\le26\delta.                                    \tag{4.1}
\]

These are complex matrix inequalities. Their proofs do not use an
ordering or positivity of $J_h$. For example the last bound is
$5\delta\cdot4+6\delta$.

On the same $V$, define

\[
 \langle B_hw,v\rangle=
 \int_{\mathcal A}(A_h\nabla w\cdot\nabla\bar v-k^2J_hw\bar v)
 -\langle\Lambda_b\operatorname{Tr}_b w,\operatorname{Tr}_b v\rangle.
\]

The outer operator stays fixed because $\chi=0$ near $b$. With
$C_E=26+5k^2$, (4.1) gives

\[
 \|B_h-B_0\|_{V\to V'}\le C_E D_\chi\epsilon.                \tag{4.2}
\]

Choose once and for all

\[
 \varepsilon_0=\min\left\{
 \frac a4,\frac{b-a}{4},\frac1{4D_\chi},
 \frac1{4M_0C_E D_\chi}\right\}>0.                         \tag{4.3}
\]

For $\epsilon<\varepsilon_0$, (3.4) has $\delta<1/4$, and
$\|B_0^{-1}(B_h-B_0)\|<1/4$. The norm-convergent inverse series
therefore defines $B_h^{-1}$ on all of (V') and gives the safe bound

\[
 \|B_h^{-1}\|_{V'\to V}\le2M_0.                            \tag{4.4}
\]

For fixed $A$ it is holomorphic in $t$, since the coefficients,
the multiplication operators and their convergent inverse series are
holomorphic in the indicated Banach norms.

The load is not freely chosen. It is the fixed original plane evaluated
in the same rotating coordinate system:

\[
 P_R(x)=p(c+Rx)=e^{ikd\cdot c}e^{ikd\cdot Rx},\qquad
 \ell_R(v)=\langle(\partial_r-\Lambda_b)P_R,
                         \operatorname{Tr}_b v\rangle.      \tag{4.5}
\]

The equality $R^TR=I$ implies $(\Delta_x+k^2)P_R=0$.
Put $K_T=e^{T+1}$ and $E_T=e^{kbK_T}$. On $S_b$,

\[
 |P_R|\le E_T,\quad |\partial_rP_R|\le kK_TE_T,\quad
 |\nabla_{S_b}P_R|\le kK_TE_T.
\]

Since $H^{1/2}\$ is bounded by $H^1$ and $H^{-1/2}\$ by $L^2$
in the specified spectral norms,

\[
 \|\ell_R\|_{V'}\le L_T:=C_S\sqrt{4\pi b^2}\,E_T
       \left[kK_T+C_\Lambda\sqrt{1+k^2K_T^2}\right]<\infty. \tag{4.6}
\]

This may be large, but it depends only on the preselected data. There
is no unknown response norm and no renormalization of the plane.

Define two exact weak solutions on the fixed annulus,

\[
 w^f_{A,t}=B_{h_R}^{-1}\ell_R,\qquad
 w^0_{A,t}=B_0^{-1}\ell_R.                                  \tag{4.7}
\]

Their difference obeys the resolvent identity

\[
 w^f_{A,t}-w^0_{A,t}
    =B_{h_R}^{-1}(B_0-B_{h_R})B_0^{-1}\ell_R.
\]

Consequently

\[
 \|w^f_{A,t}-w^0_{A,t}\|_V
      \le2M_0^2 C_E D_\chi L_T\epsilon.                    \tag{4.8}
\]

Their trace difference, now measured on the unit sphere, is

\[
 G_A(t)(\theta)=
 (\operatorname{Tr}_b(w^f_{A,t}-w^0_{A,t}))(b\theta).
\]

It is a holomorphic $L^2(\mathbb S^2)$-valued function of $t$ in
the entire strip $|\operatorname{Im}t|<T+1$, with

\[
 \|G_A(t)\|_2\le C_b\epsilon,\qquad
 C_b=\frac{C_S}{b}\,2M_0^2 C_E D_\chi L_T.                 \tag{4.9}
\]

The factor (1/b) converts the surface-area $L^2(S_b)$ norm to the
unit-sphere norm. The same bound holds for every real $A\in SO(3)$.

## 5. Exact identification for real rotations; no new incidence data

If $t$ is real, $R=A R_z(t)$ is real, and $h_R=f(R\theta)$ is
real. The function $r\mapsto r+\chi(r)h_R(\theta)$ is strictly
increasing, since its derivative is at least $1-\delta>0$.
Its endpoint values are $a+h_R(\theta)$ and $b$. Therefore (3.3)
is a smooth diffeomorphism from the reference annulus to

\[
 \{r\theta:a+f(R\theta)<r<b\}.
\]

After $y=c+Rx$, this is exactly $G_f\cap B_b(c)$. On the inner
wall the pullback of the actual $U_f$ has zero trace. Near the outer
sphere the pullback is $U_f(c+Rx)$. Its outgoing part is the
pullback of the *same* $s_f$, and thus its total-field boundary load
is exactly (4.5). Real changes of coordinates give the weak form
$B_{h_R}$; uniqueness (4.4), or the C137 physical gluing argument,
now identifies

\[
 w^f_{A,t}(x)=U_f(c+R\Phi_{h_R}(x)),\qquad
 w^0_{A,t}(x)=U_0(c+Rx),\quad t\in\mathbb R.                \tag{5.1}
\]

In particular, if $g(\theta)=U_f(c+b\theta)-U_0(c+b\theta)$,

\[
 G_A(t)(\theta)=g(A R_z(t)\theta),\qquad t\in\mathbb R.     \tag{5.2}
\]

Equation (5.1) fixes the physical meaning before any complex
continuation is used. Although the coordinate expression of the plane
changes with $R$, it is always the explicit $p(c+Rx)$ from one
unchanged $p$. Both the body and the coordinates change together.
There is no assumed response at a second incident direction on the
original $D_f$, and no measured multi-incidence operator. For complex
$t$, (4.7) is solely the holomorphic continuation of this coordinate
problem, not a new physical experiment.

## 6. Every angular degree is exponentially controlled

Choose the usual complex spherical harmonics with

\[
 Y_{\ell m}(R_z(t)\theta)=e^{imt}Y_{\ell m}(\theta)
\]

for real $t$. Write

\[
 c_{\ell m}(A)=\int_{\mathbb S^2}g(A\theta)
                              \overline{Y_{\ell m}(\theta)}\,d\theta.
\]

For real $t$, (5.2) and rotation invariance of surface area show

\[
 \int G_A(t)\overline{Y_{\ell m}}=e^{imt}c_{\ell m}(A).
\]

The left side is holomorphic in $t$ by (4.9); the right side is
entire. The one-variable identity theorem extends this equality to the
strip. Evaluate at $t=iT$ and take $m=-\ell$. Cauchy--Schwarz and
(4.9) give, for every $A\in SO(3)$,

\[
 |c_{\ell,-\ell}(A)|\le C_b\epsilon e^{-\ell T}.            \tag{6.1}
\]

Here is the complete finite-dimensional averaging step, so no
holomorphic extension of $g$ on the complex sphere is assumed. Let
$\mathcal H_\ell$ be the degree-$\ell$ harmonic space, of complex
dimension $2\ell+1$, with its unitary real rotation action. Here is an
algebraic verification of irreducibility. Put $J_j=-iX_j$ and
$J_\pm=J_1\pm iJ_2$. Direct differentiation of the rotation vector fields
gives $[J_1,J_2]=iJ_3$ and its cyclic companions,
$[J_3,J_\pm]=\pm J_\pm$, and
$J_-J_+=J_1^2+J_2^2+J_3^2-J_3^2-J_3$. On this harmonic space,
$J_1^2+J_2^2+J_3^2=-\Delta_{\mathbb S^2}=\ell(\ell+1)I$.
The $J_3$ weights are $-\ell,\ldots,\ell$, each of multiplicity one.
For example, count the degree-$\ell$ monomials of weight $m$ in
$x+iy,x-iy,z$ and subtract the degree-$(\ell-2)$ count using the harmonic
decomposition of homogeneous polynomials: the difference is one for
$|m|\le\ell$ and zero otherwise. The operators $J_j$ are self-adjoint
on this finite-dimensional space, because the real rotation vector
fields are skew-adjoint in surface area. Hence a unit weight vector
$v_m$ satisfies
\[
 \|J_+v_m\|^2=(\ell-m)(\ell+m+1),\qquad
 \|J_-v_m\|^2=(\ell+m)(\ell-m+1).
\]
Thus each adjacent weight is reached with a nonzero factor whenever
that target weight exists.
An invariant subspace is invariant under the weight projections and
these derivatives. A nonzero weight vector in it therefore generates
all the weight vectors. This proves irreducibility, including the
one-dimensional case $\ell=0$.

Let $P_-$ be orthogonal projection onto the unit vector
$Y_{\ell,-\ell}$. Average its conjugates by rotations against
normalized Haar measure. The resulting positive operator commutes
with every rotation. Each of its eigenspaces is invariant, so
irreducibility makes it a scalar multiple of the identity. Its trace
is one, whence the scalar is $1/(2\ell+1)$. Applied to $g_\ell$,
this says exactly

\[
 \int_{SO(3)}|c_{\ell,-\ell}(A)|^2\,dA
       =\frac{\|g_\ell\|_2^2}{2\ell+1}.                    \tag{6.2}
\]

Integrating (6.1) and using (6.2) proves

\[
 \|g_\ell\|_2\le C_b\epsilon\sqrt{2\ell+1}\,e^{-\ell T}
                    \quad\hbox{for all }\ell\ge0.         \tag{6.3}
\]

This is the new all-mode estimate on the actual trace. The harmonic
analysis principle is classical (complex rotations and compact-group
orthogonality, as in Laurent/Gutzmer theory). The single-weight proof
above has been supplied because our only initial continuation is the
$L^2$-valued family $G_A(t)$, not a previously constructed function
on an invariant domain in the complex sphere.

## 7. Uniform inward radial and complex angular bounds

Write $h_\ell=h_\ell^{(1)}$. The exact finite formula, valid for
every integer $\ell\ge0$ and $w\ne0$, is

\[
 h_\ell(w)=(-i)^{\ell+1}\frac{e^{iw}}w
 \sum_{j=0}^{\ell}\frac{(\ell+j)!}{j!(\ell-j)!}
                         \left(\frac{i}{2w}\right)^j.     \tag{7.1}
\]

It is the formula used in C137 Lemma 2 and agrees with DLMF 10.49.6
and 10.49.1. Let $A_\ell=(2\ell-1)!!$, with $A_0=1$.
Compare its $j=\ell-q$ term to the absolute top term
$A_\ell|w|^{-\ell}$. The ratio is

\[
 \frac{|w|^q}{q!}
 \prod_{j=0}^{q-1}\frac{2(\ell-j)}{2\ell-j}
 \le\frac{|w|^q}{q!},\qquad 0\le q\le\ell.                \tag{7.2}
\]

The empty product is one. Thus, for complex $w\ne0$,

\[
 |h_\ell(w)|\le A_\ell|w|^{-\ell-1}e^{2|w|}.              \tag{7.3}
\]

For real $u>0$, the exact positive square identity is

\[
 |h_\ell(u)|^2=
 \sum_{j=0}^{\ell}
 \frac{(2j)!(\ell+j)!}{2^{2j}(j!)^2(\ell-j)!}\,u^{-2j-2}.
                                                                  \tag{7.4}
\]

C137 P(2.2) proves it directly from the radial equation: for
$S=|u h_\ell(u)|^2=\sum c_j u^{-2j}$, the constant term is one,
and its differentiated equation gives
$c_{j+1}=(2j+1)(\ell-j)(\ell+j+1)c_j/[2(j+1)]$, which gives exactly
the positive coefficients in (7.4). The last term of (7.4) is
$A_\ell^2u^{-2\ell-2}$. In particular there is no zero denominator,
and (7.3)--(7.4), with (1.4), give the all-degree bound

\[
 \left|\frac{h_\ell(kr(z))}{h_\ell(kb)}\right|
 \le e^{2kM}\left(\frac b{|r(z)|}\right)^{\ell+1}
 \le e^{2kM}(b/r_*)^{\ell+1}.                              \tag{7.5}
\]

No limiting estimate in degree, omitted low modes, or mode-dependent
constant occurs here.

Each $Y_{\ell m}$ is the restriction of its homogeneous harmonic
polynomial, which defines its holomorphic value on $Q$. On the real
sphere the kernel $\sum_mY_{\ell m}(\theta)\overline{Y_{\ell m}(\eta)}$
is rotation invariant and is a degree-$\ell$ zonal harmonic in its first
variable. Its zonal equation is the Legendre equation, so it is a
constant times $P_\ell(\theta\cdot\eta)$. Its diagonal is constant;
integrating the diagonal gives the rank $2\ell+1$, so that constant is
$(2\ell+1)/(4\pi)$. Polynomial holomorphic continuation in the two
independent arguments then gives

\[
 \sum_{m=-\ell}^{\ell}|Y_{\ell m}(\omega)|^2
 =\frac{2\ell+1}{4\pi}P_\ell(\omega\cdot\bar\omega)
 =\frac{2\ell+1}{4\pi}P_\ell(|\omega|^2),\quad\omega\in Q. \tag{7.6}
\]

For $\omega=u+iv\in Q$, $u\perp v$ and $|u|^2-|v|^2=1$,
so $|\omega|^2\ge1$. For a real $s\ge1$,

\[
 P_\ell(s)=\frac1\pi\int_0^\pi
         (s+\sqrt{s^2-1}\cos\phi)^\ell\,d\phi
 \le(s+\sqrt{s^2-1})^\ell\le(2s)^\ell.                    \tag{7.7}
\]

The integral formula follows, for example, by integrating its
geometric generating series and obtaining
$(1-2su+u^2)^{-1/2}$, the Legendre generating function, near $u=0$.
The integrand base is positive for $s\ge1$. Therefore (1.4),
(7.6), and (7.7) imply

\[
 \left(\sum_m|Y_{\ell m}(\omega(z))|^2\right)^{1/2}
 \le\sqrt{\frac{2\ell+1}{4\pi}}\,\Gamma^\ell.             \tag{7.8}
\]

## 8. Construction, fixed norm estimate, and Helmholtz equation

Define $E_f$ by the double sum in S(3), so $H_f=\widetilde U_0+E_f$.
For each degree, Cauchy--Schwarz in $m$, (6.3), (7.5), and (7.8)
bound the sum of the absolute values of its terms on all $T_\tau$ by

\[
 \frac{C_b\epsilon}{\sqrt{4\pi}}\,e^{2kM}\frac b{r_*}
 (2\ell+1)\left(e^{-T}\frac{b\Gamma}{r_*}\right)^\ell
 =\frac{C_b\epsilon}{\sqrt{4\pi}}\,e^{2kM}\frac b{r_*}
 (2\ell+1)q^\ell.                                          \tag{8.1}
\]

As $q=e^{-2}<1$, this proves absolute uniform convergence on the
whole prescribed tube. It also proves

\[
 \|E_f\|_{L^\infty(T_\tau)}\le C\epsilon,\qquad
 C=\frac{C_b e^{2kM}}{\sqrt{4\pi}}\frac b{r_*}
                     \frac{1+q}{(1-q)^2}<\infty.          \tag{8.2}
\]

Each term is single-valued and holomorphic there: the angular factor
is a polynomial evaluated at $\omega(z)$, (7.1) is an exponential
times a rational function away from zero, and (r(z)) has the fixed
branch from (1.3). Normal convergence proves holomorphy of the sum and
convergence of all holomorphic derivatives on compact subsets.
The polar Laplacian identity and the radial equation for $h_\ell$
give $(\Delta_z+k^2)[h_\ell(kr)Y_{\ell m}(\omega)]=0$.
The identity can either be computed in the complex polar charts or
continued from its real identity. Passing derivatives through the
locally normally convergent sum proves the same equation for $E_f$,
and hence for $H_f$.

This is the first point where a spatial continuation of the perturbed
physical field has been defined. Earlier sections solved only weak
problems on a real annulus with a complex parameter. They did not
assume the desired spatial domain or a norm of its continued field.

## 9. Agreement with the entire actual exterior portion

By (4.3), $a+f<b$ on the real sphere. The physical difference
$U_f-U_0=s_f-s_0$ is outgoing for $r>b$, with trace $g$ at $b$.
The full physical representation (2.3) identifies it with $E_f$
for $b<r<L$. There is a nonempty open such annulus because $b<L$.
C139 P1 identifies $\widetilde U_0$ with $U_0$ there, so

\[
 H_f=U_f\quad\hbox{on }\{x:b<|x-c|<L\}.                   \tag{9.1}
\]

The real part of $T_\tau$ is
$\{x:\rho-\tau<|x-c|<L+\tau\}$. By $\rho<a/2$ and
$\epsilon<a/4$, its intersection with $G_f$ is exactly

\[
 \{c+r\theta:\theta\in\mathbb S^2,\quad
                   a+f(\theta)<r<L+\tau\}.               \tag{9.2}
\]

It is connected: every point joins radially to a common sphere of
radius in $(b,L)$, and that sphere is connected. Both $H_f$ and
the actual $U_f$ solve the real homogeneous Helmholtz equation on
(9.2). Real analyticity/unique continuation propagates (9.1) to its
whole connected domain. This proves exactly the exterior agreement
in FC, including exterior points that might lie inside the reference
ball when $f<0$.

For completeness, $a+f>3a/4$ makes the radial graph a compact smooth
embedded one-sided surface diffeomorphic to a sphere. Its bounded
material is path connected, and its exterior is radially connected
to infinity. Thus every admitted $D_f$ is a legal CB body. The
definition of its material includes the center in the usual radial
description; the positive radius gives a whole ball about it.

Equations (8.2) and (9.2) finish FC+ with $\varpi(t)=Ct$. All
domains and constants were selected before $f$. The continuation
inside material solves a homogeneous equation and is not the zero
extension of the physical field.

## 10. Scope of the conclusion

Only one known-side technical question has been answered at author
level. There is no competitor $B$, no equality-of-data premise, no
unknown interior response norm, no extra incidence data, and no
normalization of the actual field. All angular degrees and the
complete outgoing weak inverse occur. The reference may have any
fixed $ka>0$; no uniformity in frequency, ρ tending to zero, or
σ tending to infinity is claimed. The analytic norm required in
this proof becomes stronger when the target inner radius is smaller.

The argument supplies neither stability of common complex zero
hypersurfaces after division by the known wall nor the independent
geometric comparison with arbitrary accessible inner walls. It does
not imply a general uniqueness neighborhood or remove the existing
C142 global complex-domain obstruction. The latter concerns a much
larger domain; the present construction is confined to one fixed
finite tube.

<!-- END EXACT FC P.md -->

# Part B. Full internal fixed-tube strict-inner consumer

The following conditional statement is proved here by its entire source
argument. Its continuation premise will be supplied by Part A, using
the same tube and constants in Part D. It is not invoked as an
unverified black box.

<!-- BEGIN EXACT CONSUMER STATEMENT.md -->
# Fixed complex tube implies conditional strict-inner exclusion

Worker stage11r2b. execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED, one complete conditional consumer.
No native fact submission is authorized or made. The historical reviews below
do not verify this new theorem.

Fix $k>0$, $d\in\mathbb S^2$, $a>0$, and $c\in\mathbb R^3$, with
the original incident plane $p(x)=e^{ikd\cdot x}$, coefficient exactly one.
A legal CB obstacle is a nonempty bounded open set with path-connected
material, complete compact connected embedded one-sided $C^\infty$
boundary, and connected own exterior $G_D=\mathbb R^3\setminus\overline D$.
Its actual total field is $U_D=p+s_D$, with
\[
 (\Delta+k^2)U_D=0\quad\hbox{on }G_D,\qquad
 U_D|_{\partial D}=0,
\]
and $s_D$ outgoing. The complete complex FF4 data are defined by
\[
 s_D(R\theta)=\frac{e^{ikR}}{4\pi R}F_D(\theta;d,k)+O(R^{-2}).
\]
No additional incidence or measurement is introduced.

The following two historical inputs are retained at their exact reviewed
scopes, with their original proof and actual review identities in
SOURCE_SCOPE.md. Neither is assigned an invented native fact identifier.

**Sphere input C139 P1/P2.** Set $A=ka$. Let $j_\ell,y_\ell$ be the
spherical Bessel functions, $h_\ell=j_\ell+i y_\ell$, and let $P_\ell$
be the Legendre polynomial normalized by $P_\ell(1)=1$. Retain the entire
series
\[
 W_A(t,\mu)=\sum_{\ell\geq0}(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell(A)}h_\ell(t)\right]P_\ell(\mu).
 \tag{1}
\]
P1 supplies its holomorphic realization on
$\mathbb C^*\times\mathbb C$, full derivative convergence on compact
punctured real sets, and the real-analytic homogeneous continuation
\[
 \widetilde U_0(x)=e^{ikd\cdot c}
 W_A\left(k|x-c|,\frac{(x-c)\cdot d}{|x-c|}\right),\quad x\ne c,
 \tag{2}
\]
of the actual ball field. It solves Helmholtz away from $c$, equals the
actual $U_{B_a(c)}$ outside the ball, and has its complete outgoing
response. The accompanying full holomorphic realization and convergence
are those reconstructed in C139 PROOF §§1–2.1, not a truncated series.
Put
\[
 W_A^\sharp(t,\mu)=\overline{W_A(\overline t,\overline\mu)}.
\]
P2 says that every nonconstant holomorphic common-zero curve germ of
$W_A,W_A^\sharp$ starting at a positive real radial coordinate $b>0$
has $b=A$. The germ may be ramified or critical; every positive radius
and every complex angular coordinate is included. No wall assumption
occurs in P2.

**Absolute-capacity input C043 phase031(B).** Define
\[
 \operatorname{cap}_N(K)=\inf\left\{\int_{\mathbb R^3}|\nabla\eta|^2:
 \eta\in C_c^\infty(\mathbb R^3;\mathbb R),\quad
 \eta\geq1\text{ on a neighborhood of }K\right\}.
 \tag{3}
\]
For every $k,R>0$, there is $\epsilon_{043}(k,R)>0$ such that,
for every center and real unit direction, any bounded open one-sided
smooth reference with connected full exterior, closure in $B_R(c)$,
and absolute capacity below this threshold is uniquely determined among
all obstacles of that admissible class by its complete complex far field
for the same coefficient-one plane. The historical admissible class
allows multiple material components and the empty obstacle. Its unknown
competitor has no given size, curvature, capacity, or nesting restriction.
Only its subcase containing legal CB obstacles is used here.

Choose once a real $\chi\in C_c^\infty(\mathbb R^3)$ equal to one near
$\overline{B_1(0)}$, and write
$J_\chi=\int|\nabla\chi|^2>0$. Choose and fix
\[
 0<\rho<\min\left\{\frac a4,
                  \frac{\epsilon_{043}(k,a)}{2J_\chi}\right\}.
 \tag{4}
\]
This choice precedes every perturbed known body and every competitor.

Now fix any $L>a$, any finite $\sigma>0$, and any
$0<\tau_+<\rho/8$. The consumer works in particular with the sufficiently
large finite $\sigma$ and a sufficiently thin tube chosen by an
independent FC theorem, if such a theorem is eventually supplied. Set
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\},
\]
\[
 K_{\rho,L}=\{x\in\mathbb R^3:\rho\leq|x-c|\leq L\},\qquad
 T_\tau=\{z\in\mathbb C^3:
                 \operatorname{dist}_{\mathrm H}(z,K_{\rho,L})<\tau\}.
 \tag{5}
\]
The dot product is complex bilinear; distances and absolute vector norms
are Hermitian Euclidean norms. On $T_{\tau_+}$ use the unique branch
\[
 r(z)=\sqrt{(z-c)\cdot(z-c)}
\]
that is positive on the real annulus, and
$\omega(z)=(z-c)/r(z)$. Formula (2), with these holomorphic coordinates,
defines the fixed sphere continuation $H_0$ on this tube.

**Conditional strict-inner exclusion.** There exist constants
$\epsilon_*>0$, $\delta_*>0$, and $0<\tau_-<\tau_+$, all depending
only on the fixed data and chosen domains above, such that the following
holds. Let $f$ be holomorphic on a neighborhood of
$\overline{Q_\sigma}$, real on $\mathbb S^2$, and satisfy
\[
 \|f\|_\sigma:=\sup_{\overline{Q_\sigma}}|f|<\epsilon_*.
\]
Define the actual known body
\[
 D_f=\{c+r\omega:\omega\in\mathbb S^2, 0\leq r<a+f(\omega)\}.
 \tag{6}
\]
The thresholds guarantee that this is a smooth legal CB obstacle with
$\overline{D_f}\subset B_L(c)$.

Assume that an independently supplied **single-valued** function
$H_f\in\mathcal O(T_{\tau_+})$ satisfies
\[
 (\Delta_z+k^2)H_f=0,\qquad
 H_f=U_{D_f}\quad\text{on }T_{\tau_+}\cap G_{D_f}\cap\mathbb R^3,
 \qquad
 \|H_f-H_0\|_{L^\infty(T_{\tau_+})}<\delta_*.
 \tag{7}
\]
Existence and this bound are conditional inputs, containing no competitor,
matching hypothesis, unknown-wall norm, or unknown-wall geometry bound.
Then there is **no** legal CB obstacle $B$ such that
\[
 \overline B\Subset D_f,\qquad
 F_B(\theta;d,k)=F_{D_f}(\theta;d,k)\quad
                         \text{for every }\theta\in\mathbb S^2.
 \tag{8}
\]
Here $\overline B\Subset D_f$ means compact containment with positive
distance from the complete known wall.

The proof establishes, internally, the fixed-annulus assertion that the
common-zero set of the two known-wall quotients of $H_f,H_f^\sharp$ has
complex dimension at most one on the smaller full tube $T_{\tau_-}$,
where $H_f^\sharp(z)=\overline{H_f(\bar z)}$. An accessible actual inner
wall there would give a complex hypersurface and is excluded. The other
branch, $\overline B\subset\overline{B_\rho(c)}$, is excluded by the
actual C043 theorem with $B$ as its small reference and $D_f$ as its
arbitrary competitor.

All domains, side-boundary margins, and thresholds are fixed before
$f,H_f,B$. Local comparison patches may depend on $B$, but their size
does not occur in any threshold. There is no normal-derivative lower
bound on $B$, no removal of critical or multiple zeros, no spectrum
restriction, and no frequency-uniform neighborhood radius.

This is only the conditional consumer of (7). It proves neither FC nor
the reduction of arbitrary matching competitors to (8), and it does not
establish general N, X, CB, or SC uniqueness.

<!-- END EXACT CONSUMER STATEMENT.md -->

<!-- BEGIN EXACT CONSUMER PROOF.md -->
# Complete author proof of the fixed-tube strict-inner consumer

AUTHOR_UNVERIFIED. All steps below belong to the one theorem in
STATEMENT.md; none is represented as a separately accepted lemma.
The proof consumes the exact historical C139 P1/P2 and C043 phase031(B)
identified there. No new fact graph verdict is claimed.

## 1. Fix the center radius and the domains before any shape

Use C043 phase031(B) with the fixed containing-ball radius $R=a$, and
choose $\rho$ by (4) of the statement. This fixes the center branch
before $f$ and $B$; it does not assume either one's capacity is small.
The cutoff in (4) will be used only after deriving a containment for $B$.

Fix $L,\sigma,\tau_+$ as in the statement. Write $z=c+u+iv$, with
$u,v\in\mathbb R^3$. If $z\in T_{\tau_+}$, comparison with a point of
$K_{\rho,L}$ gives $ |u|>\rho-\tau_+$ and $ |v|<\tau_+$. Consequently
\[
 \operatorname{Re}((z-c)\cdot(z-c))
       =|u|^2-|v|^2>\rho^2-2\rho\tau_+>0.
 \tag{9}
\]
The principal square root is therefore a single-valued holomorphic
function (r(z)), never zero, positive on the real annulus, and obeying
$r(\bar z)=\overline{r(z)}$. The same conjugation relation holds for
$\omega(z)=(z-c)/r(z)$. P1 gives the asserted $H_0$ on this tube.
Its Helmholtz equation on the real annulus extends holomorphically;
the tube is connected, being the union of intersecting balls along the
connected real annulus. No continuation through $c$ is used.

We next specify a bounded polar product inside the supplied larger tube.
For $b>0$, let
\[
 \mathcal R_b=\{r\in\mathbb C:
                    \operatorname{dist}(r,[\rho,L])<b\}.
\]
It is a convex open stadium. Choose fixed $s,t>0$ so small that
\[
 4s<\rho/4,\quad 4t<\sigma,\quad
 4s\sqrt{1+32t^2}+L(4t+8t^2)<\tau_+/2.
 \tag{10}
\]
Such choices exist. Define
\[
 \Phi(r,\omega)=c+r\omega,\qquad
 \Omega_j=\Phi(\mathcal R_{js}\times Q_{jt}),\quad j=2,3,4.
 \tag{11}
\]
For $\omega=u+iv\in Q_{4t}$, the bilinear equation gives
$u\cdot v=0$, $|u|^2=1+|v|^2$, and
$|\omega|^2=1+2|v|^2$. Put $e=u/|u|\in\mathbb S^2$. Then
\[
 |\omega|\leq\sqrt{1+32t^2},\qquad
 |\omega-e|\leq4t+8t^2.
\]
For $r\in\mathcal R_{4s}$, choose $r_0\in[\rho,L]$ with
$|r-r_0|<4s$. The last inequality in (10) bounds
$|r\omega-r_0e|<\tau_+/2$. The corresponding non-strict estimates
hold on the closures. Thus
\[
 \overline{\Omega_4}\Subset T_{\tau_+}.
 \tag{12}
\]
These closures are compact: $r$ is bounded and the displayed formula
for $|\omega|^2$ bounds every $Q_{jt}$.

The map $\Phi$ is biholomorphic on each displayed product. Indeed
$\operatorname{Re}r>3\rho/4$, $|\operatorname{Im}r|<\rho/4$, so
the principal square root of $r^2$ is $r$. Its inverse is precisely
$z\mapsto(r(z),\omega(z))$. The differential is invertible: dotting
$\delta r\,\omega+r\,\delta\omega=0$ with $\omega$, using
$\omega\cdot\delta\omega=0$, first gives $\delta r=0$ and then
$\delta\omega=0$. In particular $\Omega_j$ are open neighborhoods
of the entire real compact annulus, with
$\overline{\Omega_2}\Subset\Omega_3$ and
$\overline{\Omega_3}\Subset\Omega_4$.

All these domains are invariant under conjugation. Each $Q_b$ is
connected: the path
\[
 \lambda\longmapsto
 \sqrt{1+\lambda^2|v|^2}\,e+i\lambda v,\quad 0\leq\lambda\leq1,
\]
joins $u+iv$ to $e\in\mathbb S^2$ inside $Q_b$, and the real sphere
is connected. No full unbounded complex quadric domain is asserted for
the perturbed field: (11) is a fixed **bounded** product inside (12).

## 2. The exact sphere quotient has no common hypersurface

By P1 and the complete zero trace at $t=A$, both $W_A(A,\mu)$ and
$W_A^\sharp(A,\mu)$ vanish for all complex $\mu$. One may first
use the full series on the real interval and then the one-variable
identity theorem. Therefore
\[
 R_A(t,\mu)=\frac{W_A(t,\mu)}{t-A},\qquad
 R_A^\sharp(t,\mu)=\frac{W_A^\sharp(t,\mu)}{t-A}
 \tag{13}
\]
extend holomorphically across $t=A$ on $\mathbb C^*\times\mathbb C$.

We must check the multiplicity along this divisor. The full radial
Wronskian supplied with P1 is
$j_\ell y_\ell'-j_\ell'y_\ell=A^{-2}$; it also gives
$h_\ell(A)\ne0$. Direct differentiation, for every degree, gives
\[
 \left.\frac d{dt}
 \left(j_\ell(t)-\frac{j_\ell(A)}{h_\ell(A)}h_\ell(t)\right)
 \right|_{t=A}=-\frac{i}{A^2h_\ell(A)}.
 \tag{14}
\]
Full derivative convergence from P1 permits integration of the complete
Legendre expansion over $\mu\in[-1,1]$. Orthogonality gives
\[
 \frac12\int_{-1}^1 R_A(A,\mu)\,d\mu
   =\frac12\int_{-1}^1\partial_tW_A(A,\mu)\,d\mu
   =-\frac{i}{A^2h_0(A)}\ne0.
 \tag{15}
\]
Thus $R_A(A,\cdot)$ is not identically zero. The same assertion follows
for its sharp. This is generic multiplicity one along the wall divisor,
not a pointwise nonzero-gradient statement.

For every $b>0$ and $\eta\in\mathbb C$, the common-zero germ of the
two functions in (13) at $(b,\eta)$ is empty or zero dimensional.
Here is the full use of P2. A nonisolated common zero in two complex
variables supplies a nonconstant holomorphic common-zero curve germ,
allowing a finite power reparametrization. The local construction is
the one explicitly recorded in the reviewed C139 PROOF §2.2: prepare a
nonzero defining function as a finite monic polynomial in one variable,
separate its finitely many local branches after a power substitution,
and restrict the other defining function to each disk. On each disk
that restriction either vanishes identically or has an isolated zero.
Finitely many isolated restrictions cannot account for a nonisolated
common zero. A defining function here is not identically zero, by (15)
and holomorphic identity. This argument retains singular and multiple
branches.

Such a curve is also a common-zero curve of $W_A,W_A^\sharp$.
If $b\ne A$, P2 excludes it. If $b=A$ and its $t$-coordinate is
nonconstant, the open mapping theorem applied to that holomorphic
coordinate shows that its image contains a positive real
$b'\ne A$ close to $A$. At a preimage of $b'$, the same curve,
restricted and recentered, is a nonconstant common-zero germ prohibited
by P2. A nonconstant analytic map cannot be constant on a neighborhood
of this new point. If instead $t\equiv A$, its angular coordinate
is nonconstant. Then $R_A(A,\mu)$ vanishes on an open angular set,
contradicting (15) by identity. This proves the assertion at every
positive $b$, including $b=A$.

Let $g_0(z)=r(z)-a$. The quotients
\[
 P_0=H_0/g_0=e^{ikd\cdot c}k R_A(kr,\omega\cdot d),
 \qquad
 Q_0=H_0^\sharp/g_0=e^{-ikd\cdot c}k R_A^\sharp(kr,\omega\cdot d)
 \tag{16}
\]
are holomorphic on $\Omega_4$, with removable values at the known wall.
At a real point $x\in K_{\rho,L}$, put
$(b,\eta)=(k|x-c|,(x-c)\cdot d/|x-c|)$.
If the meridional pair is nonzero there, its pullback has empty zero germ.
Otherwise its zero is isolated in a complex two-variable neighborhood
by the preceding paragraph. Shrink a spatial neighborhood so its
coordinate image remains there. The common-zero set in that spatial
neighborhood is then contained in the single fiber $(kr,\omega\cdot d)
=(b,\eta)$.

To check the dimension of that fiber, translate by $c$ and make a real
orthogonal change taking $d$ to the third coordinate vector. With
the new spatial coordinates denoted $z_1,z_2,z_3$, it is given by
\[
 z_3=b\eta/k,\qquad
 z_1^2+z_2^2=(b/k)^2(1-\eta^2).
 \tag{17}
\]
This is a plane conic of complex dimension one, not a surface: its
second polynomial is nonconstant in its two remaining coordinates.
When $\eta=1$ or $-1$, it is the union of the lines
$z_1+i z_2=0$ and $z_1-i z_2=0$ in that plane. Both branches at the
axis are retained. Since $b\ne0$, no exceptional center fiber occurs.
It follows that
\[
 \dim_{\mathbb C}(\{P_0=Q_0=0\},x)\leq1
              \quad(x\in K_{\rho,L}).
 \tag{18}
\]
This is a three-variable absence of common hypersurfaces. It does not
assert absence of common complex curves.

## 3. Fixed side-boundary margins preserve (18)

We give the needed stability argument, rather than invoking a
parameter-family theorem with unverified parameter hypotheses.
Its primary source is Demailly, *Complex Analytic and Differential
Geometry*, version 2012-06-21, Chapter II, the proof of Proposition 8.2
and Lemma 8.1(a), pp.116–117, using Theorem 5.9 on p.104.
In that source an analytic set is locally a common holomorphic zero set,
a finite holomorphic map means a proper map with finite fibers, and
dimension is complex analytic dimension, including at singular points.
The source results used are: a compact analytic subset of a complex
space whose holomorphic functions separate points is finite; and a
finite holomorphic map $X\to Y$ has $\dim X\leq\dim Y$.
The proof of Proposition 8.2 constructs the side boundary below by
linear slicing. We apply that proof to a perturbed pair of functions,
not merely its statement about the fibers of one fixed map.

At a point $x\in K_{\rho,L}$ where the pair $P_0,Q_0$ is nonzero,
choose a sufficiently small ball with compact closure in $\Omega_2$
on which its joint modulus has positive minimum. A perturbation smaller
than half that minimum has no common zero there.

At a common zero $x$, use (18). There are finitely many irreducible
germ components. Choose a complex linear form $w$, centered at $x$,
which is not identically zero on any one-dimensional component.
The slicing argument in Demailly II-8.2 then gives an isolated
intersection with $w=0$; if the germ is zero dimensional this holds
for any suitable coordinate. Complete $w$ to coordinates
$(w,\zeta)\in\mathbb C\times\mathbb C^2$. Choose a fiber ball
$B_\beta\subset\mathbb C^2$ so small that the baseline zero set on
$\{0\}\times\overline{B_\beta}$ consists only of the central point,
and that a neighborhood of this closed fiber is in $\Omega_2$.
Continuity on its compact boundary permits a disk $\Delta_\alpha$
with
\[
 \overline{\Delta_\alpha}\times\overline{B_\beta}\Subset\Omega_2,
 \qquad
 m_x:=\min_{\overline{\Delta_\alpha}\times\partial B_\beta}
                  (|P_0|^2+|Q_0|^2)^{1/2}>0.
 \tag{19}
\]
The coordinate transformations in (19) are understood; all are fixed
baseline choices. The slice may be singular and $d(P_0,Q_0)$ may have
any rank.

Suppose $P,Q$ are holomorphic on $\Omega_2$ and
$\sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<m_x/2$.
Their joint zero set $Z$ misses the fixed side boundary in (19).
The projection
\[
 Z\cap(\Delta_\alpha\times B_\beta)\longrightarrow\Delta_\alpha
 \tag{20}
\]
is proper. For a compact subset $C\Subset\Delta_\alpha$, its inverse
image is closed in $C\times\overline{B_\beta}$, compact there, and
disjoint from the fiber boundary, which proves properness in the open
product. Each fiber is a compact analytic subset of $B_\beta$.
Coordinate functions separate its points, so Demailly II-5.9 makes
the fiber finite. Lemma II-8.1(a) gives complex dimension at most one
for the whole zero set in this product. Equivalently, at a regular
point of any component of dimension at least two, maximal rank of
the projection is at most one, and the constant-rank theorem would
give a positive-dimensional fiber, contradicting finiteness. This
explains why critical and multiple zeros do not invalidate the step.

Choose smaller open chart neighborhoods of the respective center
points with closures in the products or balls just used. Finitely many
cover the compact $K_{\rho,L}$. Their union is an open set $V$ with
$K_{\rho,L}\subset V\Subset\Omega_2$. Taking the minimum of the
finitely many positive boundary tolerances produces a fixed
$\eta_*>0$ such that
\[
 \sup_{\Omega_2}(|P-P_0|+|Q-Q_0|)<\eta_*
 \quad\Longrightarrow\quad
 \dim_{\mathbb C}(\{P=Q=0\},z)\leq1\quad(z\in V).
 \tag{21}
\]
There is a fixed $\tau_->0$, smaller than $\tau_+$, with
$\overline{T_{\tau_-}}\subset V$, by compactness and positive
distance of $K_{\rho,L}$ from the closed complement of $V$.
This preserves the entire real annulus, not a shape-dependent collar.

## 4. Exact known-wall division and the uniform quotient estimate

Write $\epsilon=\|f\|_\sigma$ and
$\delta=\|H_f-H_0\|_{L^\infty(T_{\tau_+})}$, and initially require
\[
 \epsilon<\min\{s/2,a/4,(L-a)/4\}.
 \tag{22}
\]
Since $f$ is real analytic on the real sphere and $a+f>3a/4$,
its positive radial graph is embedded and smooth: its derivative on
a tangent vector $v$ is $(a+f)v+(df(v))\omega$, whose tangential
component vanishes only for $v=0$. The resulting body is open and
star shaped, with connected material and boundary. Its exterior is
connected by radial paths to a sufficiently large sphere. Its maximum
radius is at most $a+\epsilon<L$. Thus it is legal CB.

Reality of $f$ extends to $f(\bar\omega)=\overline{f(\omega)}$
on $Q_\sigma$. To justify this identity, the difference of these two
holomorphic functions vanishes on the real sphere. Around any real
point, a real orthogonal chart is
$(y_1,y_2)\mapsto(y_1,y_2,\sqrt{1-y_1^2-y_2^2})$, with its specified
local square-root branch. A holomorphic function vanishing for real
$(y_1,y_2)$ in a rectangle vanishes in a complex polydisk, by applying
the one-variable identity theorem successively. It vanishes throughout
the connected $Q_\sigma$. This also proves every maximally real
identity step used below, without an additional uniqueness assumption.

On the fixed polar product for $\Omega_4$, put
\[
 h_f(r,\omega)=H_f(c+r\omega),\qquad
 h_0(r,\omega)=H_0(c+r\omega).
\]
The function $\omega\mapsto h_f(a+f(\omega),\omega)$ is holomorphic
on $Q_{4t}$: by (22) its radial argument lies in
$\mathcal R_s$, and (12) supplies the required domain for $H_f$.
For real $\omega$, approach the actual known wall from
$r>a+f(\omega)$. The assumed agreement (7), the actual zero
Dirichlet trace, and continuity of $H_f$ give
\[
 h_f(a+f(\omega),\omega)=0\quad(\omega\in\mathbb S^2).
\]
The chart identity just proved and connectedness of $Q_{4t}$ give
this equality on the whole $Q_{4t}$. The identical argument gives
it for $H_f^\sharp$, since on real points this is the conjugate
of the same actual zero field, not an independent illumination.

Define on $\Omega_4$
\[
 g_f(z)=r(z)-a-f(\omega(z)).
 \tag{23}
\]
It is real under sharp, and in the product coordinates its radial
derivative is one. Thus its zero set is a smooth complex wall. On
$\mathcal R_{2s}\times Q_{2t}$, the following **exact** division
formula holds:
\[
 \begin{split}
 P_f(\Phi(r,\omega))
 &=\int_0^1\partial_r h_f\bigl(a+f(\omega)
              +u(r-a-f(\omega)),\omega\bigr)\,du,\\
 H_f&=g_fP_f.
 \end{split}
 \tag{24}
\]
Convexity of the radial stadium keeps every integration segment in
$\mathcal R_{2s}$. Differentiating under this finite integral on
compact subdomains shows it defines a holomorphic quotient, including
where $g_f=0$. The same formula defines a holomorphic $Q_f$ with
$H_f^\sharp=g_fQ_f$; its sphere version is (16).
This is the elementary Hadamard division method, also recorded in
Denkowski, *A c-holomorphic effective Nullstellensatz with parameter*,
arXiv:1406.5310v1, Lemma 2.1, p.5. We have written the proof and bounds
for the present fixed domains, and do not apply that paper's
parameter-space theorem. In local angular charts (24) is exactly
division by the moving graph $r-a-f(y)$. Transition functions of
other wall defining factors are holomorphic units; neither these nor
zeros of the physical normal derivative affect the common-zero claim.

Here is a quantitative estimate before any unknown $B$ is chosen.
The supremum of $|h_f-h_0|$ on the product for $\Omega_4$ is at
most $\delta$, by (12). At every radial point of
$\mathcal R_{2s}$, a disk of radius $s$ remains inside
$\mathcal R_{3s}$. Cauchy's derivative estimate therefore gives
\[
 |\partial_r(h_f-h_0)|\leq\delta/s
                  \quad\hbox{on }\mathcal R_{2s}\times Q_{2t}.
\]
Let
\[
 M_2=\sup_{\overline{\mathcal R_{3s}}\times\overline{Q_{2t}}}
                       |\partial_r^2h_0|<\infty.
\]
Finiteness follows from compact containment in the holomorphic product
for $\Omega_4$. Subtract (24) from its sphere version. The first
derivative error is at most $\delta/s$. The two baseline integration
points differ by $(1-u)f(\omega)$; their connecting segment lies in
the same convex stadium. Integrating the second derivative estimate
over $u\in[0,1]$ gives
\[
 \sup_{\Omega_2}|P_f-P_0|
       \leq\delta/s+(M_2/2)\epsilon.
 \tag{25}
\]
All domains are conjugation symmetric, so the identical bound holds
for $Q_f-Q_0$. No lower bound for $|g_f|$ or for a physical normal
derivative was used, even on the known wall.

For example, now choose the fixed thresholds
\[
 \epsilon_*=
 \min\left\{s/2,a/4,(L-a)/4,
                     \frac{\eta_*}{4(M_2+1)}\right\},
 \qquad \delta_*=\eta_*s/8.
 \tag{26}
\]
If the strict bounds in the statement hold, the sum of the two bounds
in (25) is less than $\eta_*$. Apply (21) to obtain
\[
 \dim_{\mathbb C}(\{P_f=Q_f=0\},z)\leq1
                      \quad(z\in T_{\tau_-}).
 \tag{27}
\]
This proves the entire fixed-domain stability and division portion.

## 5. Actual field equality and the accessible farthest wall patch

Suppose, toward contradiction, that a legal $B$ satisfies (8).
Set $R_B=\max_{x\in\overline B}|x-c|$, which exists by compactness
and is positive because $B$ is nonempty and open. Since
$\overline B\Subset D_f$, we have $R_B<a+\epsilon<L$.
Strict containment gives $G_{D_f}\subset G_B$, so their unbounded
common exterior is exactly the connected $G_{D_f}$.

Equal complete FF4 data give equality of the actual fields on
$G_{D_f}$. More explicitly, outside a common enclosing ball the
outgoing difference has zero far field. In the complete spherical
harmonic expansion each outgoing radial coefficient is a nonzero
fixed multiple of its far-field coefficient, hence all vanish.
The difference is zero there, and interior real analyticity of
Helmholtz solutions continues this equality through connected
$G_{D_f}$. This is the Rellich/unique-continuation mechanism recorded
in the exact C043 foundation F and C139 PROOF §3; no equality in an
unexamined bounded common-fluid component is being asserted.

The supplied $H_f$ also glues to actual $U_{D_f}$ on
\[
 \mathcal E=G_{D_f}\cup(T_{\tau_+}\cap\mathbb R^3):
\]
on the intersection the two functions agree by (7). Thus this union
carries one real-analytic homogeneous Helmholtz continuation, equal
to the actual outgoing total field outside the tube. This gluing
does not declare the physical zero extension across material to be
homogeneous. We use the glued continuation only on actual $B$-fluid
patches reached next.

Assume first $R_B>\rho$. Choose $x_*\in\overline B$ attaining
the maximum. It lies on the complete boundary: if it were in the open
material, a sufficiently short outward radial displacement would still
belong to $B$ and increase the radius. The connected spherical shell
\[
 S_B=\{x:R_B<|x-c|<L\}
 \tag{28}
\]
is contained in $G_B\cap T_{\tau_+}\cap\mathbb R^3$. Both $U_B$
and $H_f$ solve Helmholtz there. The subannulus
$\max\{R_B,a+\epsilon\}<|x-c|<L$ is nonempty and belongs to
$G_{D_f}$, where their equality is already established. Unique
continuation in (28) yields $U_B=H_f$ throughout (28).

Choose a sufficiently small original smooth boundary coordinate box
$C$ about $x_*$ whose closure lies in
\[
 D_f\cap\{\rho<|x-c|<L\}\cap V\cap\mathbb R^3.
\]
In this box the actual one-sided boundary is a smooth graph separating
material from its connected fluid side $C_+$. We can shrink such
a graph box while preserving these properties. The short ray
$x_*+u(x_*-c)/R_B$, $u>0$, lies outside the closed ball of radius
$R_B$ and hence outside $\overline B$. Its initial segment lies
in $C_+\cap S_B$, which contains an open subset of the fluid box.
Unique continuation on the connected $C_+$ gives
\[
 H_f=U_B\quad\hbox{on }C_+.
 \tag{29}
\]
The full one-sided smooth trace of $U_B$ is zero. Taking its value
and first derivative limits in (29) gives, on the relatively open
wall patch $M=\partial B\cap C$,
\[
 H_f=0,\qquad \nabla H_f=q_B\nu_B,\qquad
             q_B=\partial_{\nu_B}U_B.
 \tag{30}
\]
Here $\nu_B$ points out of the material. The tangential derivatives
vanish because the actual Dirichlet trace is identically zero.
All regularity in this paragraph concerns the single original smooth
obstacle $B$; no uniform chart, reach, or norm is inferred. In
particular no connectivity of $G_B\setminus\overline{B_\rho(c)}$
has been assumed.

## 6. A genuine Cauchy point supplies a common complex hypersurface

The actual $q_B$ cannot vanish identically on $M$. If it did,
extend $U_B$ by zero to the material side in a smaller box. The zero
Dirichlet trace makes this an $H^1$ function. Green's formula
against a compactly supported smooth test shows that its distributional
$(\Delta+k^2)$ is zero: both possible interface terms are the zero
Dirichlet and zero normal traces. If the extension is denoted $w$,
then $e^{kv}w(x)$, with one extra real variable $v$, is distributionally
harmonic. The local Weyl lemma and harmonic analyticity make $w$
real analytic. Since $w$ is zero on a nonempty open material side,
it vanishes in a whole smaller neighborhood. Continuation in connected
$G_B$ would force $U_B\equiv0$. This contradicts
$U_B=e^{ikd\cdot x}+O(|x|^{-1})$ at infinity. This is the complete
local Cauchy argument, as in reviewed C139 PROOF §4, with the actual
one-sided field retained.

Thus choose $y\in M$ with $q_B(y)\ne0$. A fixed unit complex
number $\alpha$ can be chosen so that
$\operatorname{Re}(\alpha q_B(y))\ne0$. Define the real-analytic
function $h(x)=\operatorname{Re}(\alpha H_f(x))$. By (30),
\[
 \nabla h(y)=\operatorname{Re}(\alpha q_B(y))\nu_B(y)\ne0.
\]
The real analytic implicit function theorem represents $\{h=0\}$
near $y$ as an analytic graph over its tangent plane. The actual
smooth wall lies in this graph and has the same tangent plane there.
Projection of the smooth wall onto that plane is a local diffeomorphism,
so the wall is also a graph on an open real set. Uniqueness in the
implicit-function representation makes these two graphs coincide
after shrinking. We have obtained a genuine real-analytic patch of
the original $B$-wall, rather than assuming its analyticity.

Its complexification can be exhibited directly. The holomorphic
function
\[
 A_h(z)=\frac{\alpha H_f(z)+\overline\alpha H_f^\sharp(z)}2
\]
has nonzero differential at $y$, and is real under sharp. A real
orthogonal coordinate change followed by the holomorphic implicit
function theorem gives a smooth complex hypersurface
$\mathcal H=\{A_h=0\}$ near $y$, written as a holomorphic graph
of one coordinate over the other two. Its defining graph is real on
the real two-dimensional open base, by uniqueness and conjugation.
That real graph is exactly the actual wall patch just obtained.
Both $H_f$ and $H_f^\sharp$ vanish on that real patch by (30).
Restricting them to the graph and applying the successive
one-variable identity theorem in the two base coordinates makes
both vanish identically on $\mathcal H$ near $y$.

Finally the known-wall factor is nonzero at $y$. Indeed $y\in D_f$,
$r(y)>\rho>0$, and the defining radial inequality says exactly
\[
 g_f(y)=|y-c|-a-f((y-c)/|y-c|)<0.
\]
It stays nonzero in a complex neighborhood of $y$. Dividing the
last two vanishing identities there by $g_f$ puts the complex
hypersurface $\mathcal H$ inside $\{P_f=Q_f=0\}$.
But $y\in K_{\rho,L}\subset T_{\tau_-}$, so (27) forbids a
two-dimensional complex zero germ at $y$. This contradiction
excludes the entire branch $R_B>\rho$.

The selected regular point and all boxes in §§5–6 can become arbitrarily
small as $B$ varies. They are used only to exhibit one prohibited
germ at a point of the already fixed tube. None contributes to
$\rho,s,t,\tau_-,\eta_*,\epsilon_*,\delta_*$.

## 7. The actual small-center branch

Only $R_B\leq\rho$ remains. This implies
$\overline B\subset\overline{B_\rho(c)}\subset B_a(c)$.
The scaled real cutoff
$\chi_\rho(x)=\chi((x-c)/\rho)$ equals one on a neighborhood of
$\overline{B_\rho(c)}$, and a change of variables gives
\[
 \int_{\mathbb R^3}|\nabla\chi_\rho|^2
       =\rho J_\chi<\epsilon_{043}(k,a).
\]
By the definition (3), or by capacity monotonicity followed by this
test,
\[
 \operatorname{cap}_N(\overline B)<\epsilon_{043}(k,a).
 \tag{31}
\]
Apply the exact historical C043 phase031(B) with **reference $B$**,
fixed containing radius $a$, center $c$, original $k,d,p$, and
arbitrary competitor $D_f$. Both are legal CB and hence in the
historical admissible class. Equality in (8) is precisely its
complete complex same-plane far-field premise; FF4 is a common
nonzero normalization and leaves equality unchanged. C043 gives
$B=D_f$, contradicting strict compact containment. No estimate
for the unknown inner response, and no new small-body theorem, is
inserted here.

Both possibilities for $R_B$ have been excluded. This completes
the stated conditional strict-inner consumer. All constants were
chosen in §§1–4 before $f,H_f,B$. The source of the continuation
and norm in (7) remains the separate FC problem; its existence has
not been proved, inspected, or inferred in this argument.

<!-- END EXACT CONSUMER PROOF.md -->

# Part C. A global ambient diffeomorphism from the prescribed analytic norm

We supply the connection needed by accepted f0504 part 2; the FC map on
a truncated annulus is not itself that global ambient map.

Fix a real \(\psi\in C_c^\infty((a/2,3a/2))\), \(0\le\psi\le1\),
equal to one on a neighborhood of \(a\). Extend it by zero to
\([0,\infty)\), and set
\[
 C_{\rm amb}=1+\|\psi'\|_\infty+14/a,\qquad
 R_{\rm amb}=|c|+2a,\quad S_{\rm amb}=|c|+3a,\quad
 L_{\rm amb}=|c|+4a.                                      \tag{C1}
\]
These are fixed independently of any shape or competitor. In particular
\(0<R_{\rm amb}<S_{\rm amb}<L_{\rm amb}\) and
\(\overline{B_a(c)}\subset B_{R_{\rm amb}}(0)\).
They are origin-centered radii; they need not equal \(L_{\rm ann}\).

The FC choice of \(\sigma\) below satisfies \(\sigma>e^{1/2}\).
For \(\omega\in\mathbb S^2\), let \(R_j(z)\) be the complex rotation
about the \(j\)-th real coordinate axis. For \(|z|\le1/2\),
\(\|R_j(z)\|_{\rm op}\le e^{1/2}<\sigma\), so
\(R_j(z)\omega\in Q_\sigma\).
Cauchy's integral estimate applied to
\(z\mapsto f(R_j(z)\omega)\), with \(e=\|f\|_\sigma\), gives
\[
 |X_j f(\omega)|\le2e,\qquad
 |\nabla_{\mathbb S^2}f(\omega)|\le6e.                      \tag{C2}
\]
For the second inequality use
\(\sum_j(e_j\times\omega)\otimes(e_j\times\omega)=I-\omega\otimes\omega\).
This is an estimate inside the preassigned input domain, not an
unpaid change of analytic width.

Define for \(r=|x-c|>0\), \(\omega=(x-c)/r\),
\[
 \Psi_f(x)=c+\bigl(r+\psi(r)f(\omega)\bigr)\omega,\qquad
 \Psi_f(c)=c.                                             \tag{C3}
\]
It equals the identity in a whole ball about \(c\), so the angular
expression extends smoothly there. Holomorphy of \(f\) near the real
sphere gives its \(C^\infty\) real restriction. Thus (C3) is a smooth
map on all of \(\mathbb R^3\), also across both ends of the cutoff.
It equals the identity for \(|x-c|\ge3a/2\), hence in particular
outside the single origin-centered ball \(B_{S_{\rm amb}}(0)\).

Suppose
\[
 e< a/4,\qquad
 e<\bigl(2(\|\psi'\|_\infty+1)\bigr)^{-1}.                  \tag{C4}
\]
For each fixed \(\omega\) the radial map
\(\phi_\omega(r)=r+\psi(r)f(\omega)\) has
\(\phi_\omega'(r)=1+\psi'(r)f(\omega)>1/2\).
It equals \(r\) near zero and for \(r\ge3a/2\).
It is therefore a bijection of \([0,\infty)\) onto itself, taking
positive radii to positive radii. Two noncentral points with the same
image must have the same direction and then the same radius.
The center has no other preimage. This proves global injectivity and
surjectivity without appealing only to a local Jacobian estimate.

In polar coordinates the map is
\((r,\omega)\mapsto(\phi_\omega(r),\omega)\).
Its derivative is invertible because \(\partial_r\phi_\omega>0\).
Equivalently the Cartesian determinant is
\((\phi_\omega(r)/r)^2\partial_r\phi_\omega(r)>0\).
The smooth inverse theorem gives a smooth inverse off \(c\);
near \(c\) the inverse is the identity. The displacement is bounded
by \(e\), so \(|\Psi_f(x)|\ge|x|-e\); preimages of compact sets are
closed and bounded. This also verifies properness explicitly.
Consequently \(\Psi_f\) is a global smooth ambient diffeomorphism.

Since \(\psi(a)=1\) and each radial map is strictly increasing,
it carries \(0\le r<a\) exactly onto \(0\le r<a+f(\omega)\).
Thus
\[
                  \Psi_f(B_a(c))=D_f.                    \tag{C5}
\]
This proves legality, including path-connected material, the complete
one-sided smooth connected wall, and connected complete exterior.
Moreover \(a+f<5a/4\), so
\(\overline{D_f}\subset B_{|c|+5a/4}(0)\subset B_{R_{\rm amb}}(0)\).

For a unit vector \(v=v_r\omega+v_T\) at \(x\ne c\), differentiation gives
\[
 (D\Psi_f-I)v
 =\psi'(r)f(\omega)v_r\omega+
  \frac{\psi(r)}r\bigl[(\nabla_{\mathbb S^2}f\cdot v_T)\omega
                                      +f(\omega)v_T\bigr].
\]
Where the second term is nonzero \(r>a/2\). Thus (C2) gives
\[
 \sup|\Psi_f-I|\le e,\qquad
 \sup\|D\Psi_f-I\|_{\rm op}
       \le(\|\psi'\|_\infty+14/a)e,\qquad
 t(\Psi_f)\le C_{\rm amb}e.                               \tag{C6}
\]
This is the required \(C_\sigma\|f\|_\sigma\) estimate; the chosen
\(C_\sigma=C_{\rm amb}\) is even independent of further increases of
\(\sigma\) once the displayed margin holds. No uniform higher derivative
bound is used by the native reduction.

# Part D. Compatible branches, full domains, and the order of constants

All choices in this part precede \(f\) and \(B\).

1. Use the historical C043 phase031(B) threshold
\(\epsilon_{043}(k,a)>0\). Fix a real
\(\chi_{\rm cap}\in C_c^\infty(\mathbb R^3)\) equal to one near
\(\overline{B_1(0)}\), and set
\(J_{\rm cap}=\int|\nabla\chi_{\rm cap}|^2>0\). For definiteness take
\[
 \rho=\frac12\min\{a/4,\epsilon_{043}(k,a)/(2J_{\rm cap})\}>0.
                                                               \tag{D1}
\]
This satisfies every strict central-radius requirement in Part B.
The \(\chi_{\rm cap}\) here is its capacity cutoff, not the annular
FC cutoff or the global \(\psi\).

2. Set \(L_{\rm ann}=2a\). Use exactly the choices of Part A:
\[
 b=(a+L_{\rm ann})/2,\quad\tau_+=\rho/16,\quad
 r_*=\rho/2,\quad M=L_{\rm ann}+\tau_+,\quad
 \Gamma=\sqrt2 M/r_*,
\]
\[
 T=\log(b\Gamma/r_*)+2,\qquad \sigma=e^{T+2}.                \tag{D2}
\]
They are finite; \(\tau_+<\rho/8\), \(a<b<L_{\rm ann}\), and
\(\sigma>e^{1/2}\). Part A supplies the fixed
\(\varepsilon_{\rm FC}>0\) in its (4.3) and \(C_{\rm FC}<\infty\)
in its (8.2). Its fixed annular cutoff and full inverse determine
these constants without any \(f\)- or \(B\)-dependent norm.

3. Apply the internal proof of Part B with these very values of
\(\rho,L_{\rm ann},\sigma,\tau_+\). It chooses \(s,t>0\) by (10),
then \(\Omega_2,\Omega_3,\Omega_4\), the finite projection charts,
the positive joint-modulus margin \(\eta_*\), the smaller
\(\tau_->0\), and the fixed baseline derivative bound \(M_2\).
Its (26) supplies \(\varepsilon_{\rm con}>0\) and
\(\delta_{\rm con}>0\). No choice of these quantities uses \(f,H_f,B\).
In particular the radial stadiums and the angular widths fit in
\(Q_\sigma\), with the full \(\overline{\Omega_4}\) compactly inside
\(T_{\tau_+}\), before any field is divided by its known-wall factor.

There is no reference-field discrepancy between Parts A and B:
for \(z=c+u+iv\in T_{\tau_+}\),
\[
 \operatorname{Re}((z-c)\cdot(z-c))
       >\rho^2-2\rho\tau_+>0.
\]
Both use the same principal \(r(z)\), positive at real positive radii,
and the same \(\omega(z)=(z-c)/r(z)\).
Their reference is exactly
\(H_0=\widetilde U_0=e^{ikd\cdot c}W_{ka}(kr(z),d\cdot\omega(z))\).
Both use the full reflection \(H^\sharp(z)=\overline{H(\bar z)}\).
The tube and all bounded products are invariant under conjugation.
No phase, radial sheet, or incidence is changed.

Part A constructs \(H_f\) on the entire OPEN \(T_{\tau_+}\), with a
supremum estimate there, not only on the closed real annulus.
The real part of that tube is
\(\rho-\tau_+<|x-c|<L_{\rm ann}+\tau_+\).
Its entire physical exterior portion is connected as proved in Part A
§9, and \(H_f\) equals the actual \(U_{D_f}\) on it. Thus the inner
and outer margins, including exterior points with radius below \(a\)
when \(f<0\), meet precisely Part B(7). Part B's Cauchy bounds use
compact subdomains of this tube and require no boundary extension of
\(H_f\).

4. With the global cutoff and origin-centered radii (C1), use accepted
f0504a2b98a31670 part 5 and part 2. The exact C139 P1/P2 are the
sphere inputs in its statement; the original C139 proof and review
supply them for every fixed \(ka>0\), as recorded in S.md and
SOURCE_ACCESS.md. They therefore certify (W) for this reference.
Let \(\delta_{\rm red}>0\) be the resulting ambient-map threshold.
It depends only on the fixed reference and fixed radii, not on a
prospective competitor. This invocation uses no NA-point assumption,
no second eigenvalue bound, and no capacity-difference premise.

5. Define the single final threshold
\[
 \varepsilon=\frac12\min\left\{
 \varepsilon_{\rm FC},\ \varepsilon_{\rm con},\
 \frac{\delta_{\rm con}}{C_{\rm FC}+1},\
 \frac a4,\ \frac1{2(\|\psi'\|_\infty+1)},\
 \frac{\delta_{\rm red}}{C_{\rm amb}+1}
                         \right\}>0.                    \tag{D3}
\]
Every member is a positive fixed-data number. This includes strict
slack for the FC existence radius, consumer shape and field tolerances,
global invertibility and legality, and native reduction. Its possible
smallness, or the possible largeness of \(\sigma,C_{\rm FC}\), does
not change the quantifier order. No unknown supremum, corridor,
conormal, inner inverse, or competitor-dependent continuation radius
appears in (D3).

# Part E. The full fiber conclusion

Take any \(f\) in S.md with \(e=\|f\|_\sigma<\varepsilon\).
By Part C the global map \(\Psi_f\) is a smooth ambient diffeomorphism
in the exact class \(\mathfrak D_{S_{\rm amb}}\) of f0504,
maps the reference ball onto \(D_f\), and
\[
 \overline{D_f}\subset B_{R_{\rm amb}}(0),\qquad
 t(\Psi_f)\le C_{\rm amb}e<\delta_{\rm red}.
\]
By accepted fact_id f0504a2b98a31670, parts 5 and 2, every legal CB
\(B\) with the same full original-p FF4 data is either \(D_f\) or
satisfies \(\overline B\Subset D_f\).
This step applies to the complete original pair with full own exteriors.
It includes the hidden-fluid definition of \(O_{D_f}\) in the accepted
result; it does not assume equality in an unexamined bounded common
fluid component. We infer no extra bound or shape for \(B\).

Suppose a distinct matching \(B\) existed. Part A, now with
\(e<\varepsilon_{\rm FC}\), constructs a single-valued homogeneous
continuation of the actual same-\(p\) known field satisfying
\[
 H_f\in\mathcal O(T_{\tau_+}),\quad
 (\Delta_z+k^2)H_f=0,\quad
 H_f=U_{D_f}\ \text{on }T_{\tau_+}\cap G_{D_f}\cap\mathbb R^3,
\]
\[
 \|H_f-H_0\|_{L^\infty(T_{\tau_+})}
       \le C_{\rm FC}e<\delta_{\rm con}.                   \tag{E1}
\]
Also \(e<\varepsilon_{\rm con}\). These are exactly the hypotheses
proved sufficient in the complete internal Part B, with no unknown
field assumption.

For clarity its two physical exits concern the entire original \(B\).
If \(R_B=\max_{\overline B}|x-c|>\rho\), the actual obstacle-free
shell \(R_B<|x-c|<L_{\rm ann}\) identifies \(H_f\) with \(U_B\)
at a genuine local exterior side of a farthest wall point.
The actual Cauchy argument gives a nonzero conormal point, hence
a complex hypersurface common to \(H_f,H_f^\sharp\).
Strict containment makes the known factor
\(g_f=r-a-f(\omega)\) a holomorphic unit at that point.
The hypersurface therefore survives in the quotient common-zero
set, contradicting Part B's fixed-tube dimension bound.
That proof covers critical and multiple reference zeros and both
axis fibers; no uniform size of the unknown wall germ is required.

If \(R_B\le\rho\), the ENTIRE closed material lies in
\(\overline{B_\rho(c)}\subset B_a(c)\). The fixed scaled test gives
\[
 \operatorname{cap}_N(\overline B)
       \le \rho J_{\rm cap}<\epsilon_{043}(k,a).
\]
C043 phase031(B) applies with this actual \(B\) as reference and
\(D_f\) as its arbitrary competitor, for the SAME original plane
and full complex data. It gives \(B=D_f\), contradicting strict
containment. The capacity estimate was derived in this branch,
not imposed in the fiber definition.

Both cases contradict a distinct fiber member. Since \(D_f\) itself
is legal and has its own data, the full fiber is exactly \(\{D_f\}\).
This proves the theorem in S.md within the declared external-source
and native-input scope. It is one author proof awaiting any later
whole gate selected by main, not a new accepted fact.

# Part F. What this integration adds and what it reuses

C043 owns the absolute-capacity theorem, its actual unnormalized mass
gap, whole nonzero-component mask, full-gradient quotient mechanism,
and confinement of arbitrary competitors. C137 owns the complete
fixed outgoing inverse and original nonhomogeneous load. C139 owns
the exact full sphere continuation and all-positive-radius
common-germ classification. Fact f0504 owns the known-response and
ordinary \(C^1\) arbitrary-competitor reduction. None is renamed here
as new mathematics.

Stage11a21 supplies Part A's strong analytic input-to-fixed-inner-tube
construction. Stage11r2b23 supplies Part B's complete stable-quotient
and actual-second-wall consumer, including the small-center branch.
The new connection is the same-domain parameter choice, the GLOBAL
ambient realization in Part C, and the single threshold that produces
the full fiber theorem with no remaining continuation premise.

C029 already contains a \(C^3\) near-\(B_{4/k}\) all-competitor class.
At that reference, eligible strong analytic perturbations sufficiently
small in both descriptions overlap the old class. The present scope
is not a claim of the first local uniqueness theorem: its addition is
a deliberately strong analytic neighborhood for EACH fixed radius and
frequency, using a different inner-wall exit without a spectral premise.
It does not imply that every analytic wall small only in \(C^1\) has
the fixed complex-norm budget, or that any radius is frequency-uniform.

The C093–C095 full-source constructions remain counterpressure against
a universal source obstruction: arbitrary prescribed analytic
illumination and omitted common remote materials cannot replace the
actual fixed-plane field. Here FC starts from the actual complete
outgoing solver of the known \(D_f\); both coordinate rotations pull
back this very problem, and the consumer compares the actual \(U_B\)
only on accessible fluid. No new physical construction, free density,
additional incident column, or arbitrary-known-wall closure has entered.



# Gate identity and verbatim source provision

execution_backend: PHAROS. Whole-gate worker: stage11b, continuation round13.
Candidate global-memory source: bc7021a966c5320b, author stage11a round22.
The frozen author statement and proof are preserved without mathematical edits.
Their archived AUTHOR_UNVERIFIED/no-fact_submit prose records their author-stage
status. Only the actual terminal native return and graph write determine the
status of this whole submission.

Author statement SHA256:
0e0e770428e0df0d055ecf8d6a3246f2621854953ab7fa3dfe5115c1ce1a6dd2
Author proof SHA256:
64d18c2c77ae2b896887ea82a7542822d33fb15c6acf7eba2280f38ef479658a
Verbatim SOURCE_ACCESS.md SHA256:
b5145382e630883f729a7a6392fe282f0ebe044f264fa3375cef6967c4af5e76
Frozen 64-entry author manifest SHA256:
01f893b29148956af2aefacb854a4ed4fd8089b294e81c7644cffe88aedb03b5

The sole direct native predecessor is f0504a2b98a31670, consumed at parts
2 and 5 only. Its complete statement was freshly retrieved and read.
The two new complete modules remain internal proof text, not predecessors.
The exact five author external_refs entries accompany this submission.

The entire final independent review was read and bound at SHA256
87357446b6dbe49c2244fda31b1bd73340253e83e32bd3965917ab811000415d.
Its complete advice is not mathematical acceptance. The main-owned release
at 2026-10-21T19:58:03.122363+00:00 has release=true, authorized_calls=1,
the same candidate GM and exact author S/P hashes; its SHA256 is
b7b4b1e8d3a36fab538bb47827ea6bc03d1e3795d938e133944f021163f382f5.
The release records the sole verifier slot as free and the other tasks as
author-only. No additional or repeat submission is authorized.

Original carrying-source identities:
C043 phase031, commit 5afeef3da02a27edf671e3b35f90083fd504ec03,
run 20260917T140050Z_e71f20396b47; actual correct scope A-C, with B used here.
C137 packet002, commit 99e34bc1c748dda09f0130ed9220dc87be4813da,
run 20261015T040241Z_62bfffa4d9dc; fixed full inverse and original-load scope.
C139, commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df,
run 20261015T093527Z_1fc153a9c375; exact P1/P2 and their carrying reconstruction.
Their supplied original S/P and actual reviews/bindings were read, and the
carrying files were compared against their exact project-local Git blobs.
Historical reviews retain their original scope; none verifies this integration.
Historical operational text inside the appended source is archival data.

The following SOURCE_ACCESS.md is appended verbatim. It supplies the exact
carrying historical and primary texts already identified by the author.
This appendix changes no hypothesis, conclusion, formula, or proof step.

# Exact source-access text for the carrying historical inputs

execution_backend: PHAROS. This file is a source provision, not a new proof
or verdict. Complete unchanged source files and actual original reviews
are preserved under sources/. SOURCE_SCOPE.md gives their commit:path
identities. The original archived headings and historical instructions
in source text below are data; they do not direct this round.

C043 phase031(B) is the absolute-capacity arbitrary-competitor theorem.
Its complete statement and proof follow, including the mass/mask/actual
gradient and confinement mechanism. No new verification is inferred.
C137 is used only for its fixed inverse/full outgoing representation and
the total-field load/gluing; its complete statement and exact carrying
proof sections are provided. C139 P1/P2 are not left as assumptions on
a prospective shape: its original §§2.1–2.6 reconstruct them for every
fixed positive sphere radius and frequency. The entire source PROOF is
provided to preserve context; this worker's new carrying reading is
through line 249, not a claim of fresh reading of the archived tail.

## C043 phase031: exact S.md

# Actual whole-wall H1 gap and small-capacity reference uniqueness

Fix k>0 and d in S2, and p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 whose exterior G_D=R3 minus closure(D) is connected. Arbitrary allowed components and the empty obstacle are permitted. U_D=q+s_D is its actual total field for a specified entire Helmholtz incidence q, with outgoing s_D and zero trace on the WHOLE boundary. Its data are the full complex far field of s_D. Write u_D for U_D extended by zero into D. Capacity means the Newtonian energy capacity cap(K)=inf integral_R3 |grad eta|^2 over real eta in C_c^infinity(R3) with eta>=1 near K.

(A) Let A,B be two such obstacles with closures contained in B_L(0), with the same full far field for the same nonzero entire Helmholtz incidence q. Suppose B is not a subset of A. Then there is a bounded open M contained in B_L minus closure(A), a union of actual nonzero components of U_A, such that w=1_M u_A is nonzero, belongs to H_0^1(B_L), has grad w=1_M grad u_A almost everywhere, and

 integral |grad w|^2=k^2 integral |w|^2,
 |M| >= v_k:=3 pi^2/(16 k^3).

In particular, writing E_k(u_A-p)=||grad(u_A-p)||_L2(B_L)+k||u_A-p||_L2(B_L), one has the ACTUAL unnormalized gap

 E_k(u_A-p) >= sqrt(v_k)/(2L/pi+1/k).

No equality of fields in disconnected bounded common-exterior components, regularity of nodal boundaries, or nonvanishing normal derivative is assumed.

(B) For every k>0 and R>0 there is epsilon(k,R)>0 such that, for every c in R3 and every d in S2, an admissible reference D with closure(D) contained in B_R(c) and cap(closure(D))<epsilon(k,R) is uniquely determined among ALL admissible competitors by its full complex far field for the SAME coefficient-one plane exp(ik x dot d). No size bound on the competitor, curvature bound, component-count bound, connected-boundary condition or nesting assumption is imposed. The assertion includes the empty reference. The threshold is existential, not an explicitly evaluated numerical constant.

(C) There cannot be a sequence of distinct admissible pairs (A_n,B_n), having equal full far fields for the same entire Helmholtz incidence q_n at each n, such that both closures are contained in one fixed ball, cap(closure(A_n))->0, and q_n->p in C1 on every real compact set. The same exclusion holds with only A_n in a fixed ball if additionally sup_R3 |q_n-p|->0. Compact convergence alone is NOT asserted to control an unbounded competitor. In particular these clauses apply to their stated ACTUAL plane-approaching pair sequences, not to separately constructed one-wall fields.

This is a scoped theorem. It does not prove full-class original uniqueness, construct a counterpair, exclude positive-capacity degenerations, give an endpoint sequence, or supply the collar/chord bounds of a conditional continuation theorem.

## C043 phase031: exact complete P.md

# Complete carrying proof

The proof uses actual outgoing fields and the unbounded common exterior only. All Sobolev spaces are complex unless otherwise specified. Surface harmonic coefficients below use an L2-orthonormal basis on the actual sphere. Forms are linear in the first argument. No fixed small-frequency, smooth-family or analytic-wall assumption enters the new estimates.

## Dependency and source boundary

Section F below is the complete exact radial/variational foundation extracted from phase030/P section2. Its alternative Wronskian proof of nonvanishing is supplied there, so its optional forward reference to the old section5 is not used. We use only its fixed real-frequency outgoing operator, Fredholm argument, ordinary fixed-obstacle regularity and Rellich implication. No frequency-pairing theorem or old certificate is a premise. The capacity argument and actual-pair restriction are proved fully below, including the cutoff construction originally used in phase008. No phase009 finiteness conclusion is used.

The primary source Chandler-Wilde, Hewett, Moiola and Besson, 'Boundary element methods for acoustic scattering by fractal screens', Numerische Mathematik147(2021),785-837, DOI10.1007/s00211-021-01182-y, Lemma2.5, was downloaded as L.pdf, extracted as L.txt and its full proof read. Its Hilbert-space setting has closed subspaces W_j Mosco-converging to W: strong recovery for every element of W and membership in W of weak limits from W_j. For a bounded sesquilinear form equal to a coercive form plus a compact operator and invertible on W, its restrictions are eventually uniformly invertible, and fixed-load solutions converge strongly. This is the relevant antecedent, not a new general theorem here. We prove the needed W=H specialization directly, and separately establish that the ACTUAL Dirichlet spaces satisfy recovery. The paper's screen geometries and fractional boundary-source spaces are not substituted for our volume spaces. paper_id=DOI:10.1007/s00211-021-01182-y; theorem_id=Lemma2.5; arXiv_id=not used.

## F. Full outgoing foundations (exact carrying extraction)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.


## 1. Capacity cutoffs on a fixed ball

For compact K contained in B_R choose an energy competitor eta with integral|grad eta|^2<=2 cap(K) when cap(K)>0. Truncating eta to [0,1] gives a compact H1 function equal to1 near K with no larger gradient energy. Let rho be a fixed smooth cutoff equal to1 on a neighborhood of closure(B_R), supported in B_L, L>R. Replacing eta by rho eta gives 0<=eta<=1, eta=1 near K, compact support in B_L, and

 ||eta||_H1(R3) <= C(R,L) sqrt(cap(K)).                         (1)

Here no boundary constant of K is hidden. Indeed in R3 Hardy's inequality integral |f|^2/|x|^2 <=4 integral|grad f|^2 follows by integrating div(x/|x|^2)=1/|x|^2 against |f|^2, integrating by parts, and applying Cauchy--Schwarz. The sphere boundary term at radius delta tends to zero for smooth f; density proves the H1 version. It implies ||f||_L2(B_L)<=2L||grad f||_L2(R3). The product rule with rho proves(1). Capacity is monotone by inclusion directly from its test definition. A nonempty open K-interior has positive capacity, since applying the same Hardy bound on a containing ball to a test >=1 on a fixed interior ball gives a positive energy lower bound. Thus cap(closure(D))=0 for an admissible D is possible only for D empty. For the empty set take eta=0.

Set H=H1(B_L), and V_D={v in H:v=0 almost everywhere on D}. This is a closed subspace. For smooth one-sided D with closure inside B_R, it is exactly the space of zero-extended exterior H1 functions whose trace on the whole inner boundary is zero. The identification follows in a flattened boundary chart by the one-dimensional H1 trace theorem: a jump across the boundary is incompatible with an H1 weak derivative; a zero-trace function extended by zero has no jump. Reflection, local mollification and a finite partition of unity give both implications. No uniform moving chart bound is required for this identification.

If cap(closure(D_n))->0, every smooth f on closure(B_L) has f_n=(1-eta_n)f in V_Dn with f_n->f in H by(1). Smooth density in H (reflection across the fixed spherical boundary and mollification) and a diagonal choice give strong recovery for every f in H. The weak-limit condition is automatic since the limiting space is all H. Notice that the eta_n may cover widely dispersed components. No Hausdorff convergence of the obstacles or diameter collapse is asserted.

## 2. Uniform ACTUAL resolvent and field convergence

On H use the fixed real-k form

 a(v,w)=integral_BL(grad v dot grad conjugate(w)-k^2 v conjugate(w))
          -<T_k gamma v,gamma w>.

The full outgoing T_k and the form a_0 of F are now on the FIXED outer sphere S_L. Thus a=a_0+K_0, with a_0 coercive on H and K_0 compact H->H*. Compactness is a property of this fixed ambient ball: the volume H1->L2 embedding and the all-mode compact difference T_k-T_0 prove it. This is not a claim that any moving-boundary resolvent is uniformly controlled by its chart norms. The restriction of a to V_D is the actual exterior form after zero extension, because both functions and their gradients vanish almost everywhere in D. F proves that this restriction is invertible for each admissible D, including the empty one.

There exist delta>0 and C<infinity, depending only on k,R,L, such that the inverse on V_D has norm<=C for every cap(closure(D))<delta. Otherwise choose D_n with capacity->0 and v_n in V_Dn of H norm1 with restricted residual norm tending0. Passing to a weak subsequence gives v_n weakly convergent to v in H. For each w in H take strong recovery w_n in V_Dn from section1. Boundedness of a and the vanishing residual give a(v,w)=lim a(v_n,w_n)=0. The free-space case of F gives v=0. Compactness of K_0 gives K_0(v_n,v_n)->0; testing the residual with v_n gives a(v_n,v_n)->0. Therefore a_0(v_n,v_n)->0, contradicting coercivity and ||v_n||_H=1. This proves the claimed uniform bound.

For any entire Helmholtz q the actual zero-extended total field is the solution in V_D of

 a(u_D,w)=f_q(w):=<partial_r q-T_k q,gamma w>.                 (2)

No zero extension has been declared globally source-free: (2) is tested only in V_D. The surface distribution on the actual obstacle remains present for unrestricted tests. The free entire plane p solves a(p,w)=f_p(w) for all w in H, by integration by parts on the ball. Using p_D=(1-eta)p as a comparison in V_D, boundedness of a, the uniform inverse and (1) yield

 ||u_D-p||_H1(B_L) <= C(k,R,L) sqrt(cap(closure(D)))           (3)

for the ORIGINAL coefficient-one plane, with constants uniform in d because |p|=1 and |grad p|=k. More generally if q_n->p in C1 near S_L and cap(closure(D_n))->0, then f_qn->f_p in H* and the same comparison proves

 ||u_Dn-p||_H1(B_L)->0.                                      (4)

This holds on every fixed ball larger than the fixed obstacle ball; its constants may depend on that radius, and no exchange of radius/parameter quantifiers is used. For arbitrary nonempty D the H1 difference inside D is part of the norm: u_D=0 there. It is not removed by a normalization.

We also need a uniform actual scattered-field bound away from the obstacle ball. Choose fixed R<r_1<r_2<L. On a collar of S_r2 contained outside B_R, s_D=u_D-p solves Helmholtz, and (3) plus fixed interior elliptic estimates bounds its Cauchy data on S_r2 by C sqrt(cap). The estimates can be obtained by cutoff difference quotients, the equation, iteration, and Sobolev embedding on this FIXED collar, as described in F. For q_n as in(4), the same Cauchy data of s_n=U_Dn-q_n tend to zero since q_n->p there in C1 (interior elliptic estimates also give all fixed higher orders on smaller collars). The outgoing Green representation on S_r2, with kernel exp(ik|x-y|)/(4pi|x-y|), implies for every fixed M>r_2

 sup_{|x|>=M} |s_D(x)| <= C(k,R,L,M) sqrt(cap),               (5)

and the analogous supremum tends0 in the sequence case. To check uniformity to infinity, |G_k(x,y)|<=C/(1+|x|) and |partial_ny G_k(x,y)|<=C/(1+|x|) for y on S_r2 and |x|>=M; compact intermediate radii have the positive separation M-r_2. The Green integral is controlled by the Cauchy norms. All harmonics, including the low modes, are retained. For p, (5) makes U_D nonzero on |x|>=M once capacity is small. For q_n, this conclusion follows from (5) only if q_n is uniformly nonvanishing there; the extra global convergence in(C) guarantees it. Compact convergence of q_n alone does not.

## 3. Actual unbounded common exterior and compact restrictions

Take any pair in(A). Let E be the unbounded component of G_A intersect G_B. F's Rellich implication and interior analyticity give U_A=U_B on E only. The complement of closure(B_L) lies in E. If x belongs to boundary(E) intersect G_A, it belongs to boundary(B): it cannot be in B, and if it were in G_B a small connected ball in G_A intersect G_B meeting E would be contained in E. Approaching through E and using the whole zero trace of U_B gives U_A(x)=0. Points of boundary(E) on closure(A) also have zero value of u_A. Hence every connected component of the open nonzero set {U_A!=0} in G_A is either wholly inside or wholly outside E. Crossing boundary(E) within such a component is impossible. All components outside E are bounded inside B_L; outside that ball every point is in E.

Let M be the union of these outside nonzero components. It is open, contained in B_L minus closure(A). The closures of the obstacles actually lie in a strictly smaller ball, so all these components are in that smaller ball: the exterior of any such containing ball is already in E. Thus M has positive distance from S_L. If B is not a subset of A, there is a nonempty open ball in B minus closure(A). To justify this for arbitrary allowed components, a one-sided smooth open set A is regular open, A=int(closure(A)); if the open B were contained in closure(A), it would be contained in A. The ball lies outside E. Analyticity and connectedness of G_A imply U_A cannot vanish identically on this ball. Otherwise U_A=0 on G_A; then q=-s_A outside a ball is an outgoing entire field and hence zero by the empty-obstacle uniqueness in F, contrary to q nonzero. Thus M is nonempty and its actual field restriction is nonzero.

Here is the full H1 cutoff argument, including critical zeros and arbitrarily many components. Extend U_A by zero into A and multiply by a smooth cutoff which equals1 on a containing ball and has support inside B_L. Call the resulting continuous compact H1 function v. Individual-obstacle regularity in F and the zero trace imply v is Lipschitz on this compact set; no uniform Lipschitz bound over obstacles is used. On M it equals U_A, and the whole boundary of M lies in {v=0}. For epsilon>0 put

 w_epsilon=1_M (1-epsilon/|v|)_+ v,

interpreting it as0 when v=0. Its support is a compact subset of M. Indeed any limit point from M with |v|>=epsilon has a connected small ball on which v!=0; this ball remains in the same selected component. The radial truncation of a complex number is Lipschitz, and its restriction creates no jump, since it is identically zero near boundary(M). Hence w_epsilon is H1 and can be mollified with support inside M. Its values and gradients converge by dominated convergence to w=1_M u_A and 1_M grad u_A: the truncation derivatives are bounded by a fixed multiple of |grad v| and converge pointwise on {v!=0}. Applying this first to differences of truncations proves the limit has that weak derivative, without assuming it in advance. Thus w in H_0^1(M), hence H_0^1(B_L), and grad w=1_M grad u_A almost everywhere. This argument works for the entire union, not just a finite selection of components.

The Helmholtz equation holds on M. Test it first with compact smooth tests and then with w using its H_0^1(M) approximation. This gives

 ||grad w||_2^2=k^2||w||_2^2.                                (6)

This does NOT assert (Delta+k^2)w=0 on R3. The zero extension still has the actual signed normal sources at its interfaces. No equality was granted in a bounded common-exterior component outside E; any nonzero portions there are simply retained in M.

## 4. Support bound and unnormalized plane gap

Normalize w only temporarily to v=w/||w||_2, so ||v||_2=1 and ||grad v||_2=k. Use the unitary Fourier transform (2pi)^(-3/2) integral exp(-ix dot xi)v(x) dx. Plancherel and the gradient identity give that the high-frequency piece v_hi on |xi|>2k has squared L2 norm<=1/4. The complementary piece has

 ||v_lo||_infinity^2 <= (2pi)^(-3) |B_(2k)| ||v||_2^2
                        =4k^3/(3pi^2).

Since v vanishes off M, integrate |v|^2<=2|v_lo|^2+2|v_hi|^2 on M to get 1<=8k^3 |M|/(3pi^2)+1/2. Therefore |M|>=v_k=3pi^2/(16k^3). This elementary bound needs neither a regular boundary nor an imported eigenvalue inequality.

Now return to the ACTUAL unnormalized w. Put e=u_A-p and f=p^(-1)w in H_0^1(B_L). Multiplication by the smooth unit-modulus p^(-1) preserves H_0^1 and ||f||_2=||w||_2. The restriction gradient identity gives exactly

 grad f=1_M grad(p^(-1)u_A)=1_M grad(p^(-1)e),

since p^(-1)p=1. Consequently ||grad f||_2<=E_k(e), whereas

 ||f||_2=||w||_2 >= sqrt(|M|)-||e||_2 >= sqrt(v_k)-E_k(e)/k.

Extend f by zero to the cube(-L,L)^3. Expanding in the one-dimensional Dirichlet sine basis in its first coordinate, or integrating the corresponding one-dimensional inequality for almost every other coordinate, proves ||f||_2<=(2L/pi)||grad f||_2. Density extends it from compact smooth functions to H_0^1. Combining proves

 E_k(e) >= sqrt(v_k)/(2L/pi+1/k).                             (7)

This bound uses the coefficient-one nonvanishing plane on the WHOLE M, including regions inside B. No lower bound on the amplitude of U_A or its original normalization was assumed. Parts(A) follow.

## 5. Confinement of arbitrary original competitors

For original-plane reference A contained in B_R, (5) implies |U_A|>=1/2 on |x|>=M for a FIXED M>R once cap(A) is sufficiently small. Suppose an admissible same-data B reaches radius M. At a point x_0 of maximum radius r_max on closure(B), r_max>=M, the ray {(1+s)x_0:s>0} is outside both closures and reaches infinity. It lies in E, so U_A=U_B along it. The reference is smooth near x_0 because x_0 is outside closure(A), and continuity of the actual B trace yields U_A(x_0)=U_B(x_0)=0. Contradiction. Therefore closure(B) is contained in B_M. Neither bounded buried components nor a chosen topology were used. The same argument applies to the second version of(C) using sup_R3|q_n-p|->0 and the uniform scattered-field decay from section2. It is unnecessary in the first version of(C), where both obstacles are bounded by hypothesis.

## 6. Proof of the capacity exclusions

First fix k,R and d and set c=0. If the conclusion of(B) failed for every capacity threshold, there would be distinct original pairs (A_n,B_n) with closure(A_n) in B_R and cap(A_n)->0. Sections2 and5 put both obstacles in one fixed ball B_M for all sufficiently large n. Select C_n as follows. If B_n is not a subset of A_n, use C_n=A_n with other obstacle B_n. Otherwise B_n is a proper subset of A_n; use C_n=B_n with other obstacle A_n. Monotonicity gives cap(C_n)<=cap(A_n)->0 in both cases, and C_n lies in B_M. For any fixed L>M, section2 gives ||u_Cn-p||_H1(B_L)->0. The nonzero compact restriction and (7), applied in this ordering, give instead a fixed strictly positive lower bound on E_k(u_Cn-p). Contradiction.

Empty members cause no exception. For p, an empty member has field exactly p and far field0. Equality would force the other actual total field to be p in its connected exterior, contradicting its whole zero trace if it is nonempty. The cutoff argument also applies with empty anchor. All nonempty capacity-zero cases were excluded directly in section1.

The constants can be chosen uniformly in d, either from the explicit uniform norms in(3), or by orthogonal rotation of the entire argument. Translating a pair by -c and multiplying its total and scattered fields by exp(-ik c dot d) converts the SAME original plane to exp(ik y dot d). Its far field is multiplied by exp(ik c dot(hat x-d)), a unit-modulus factor, so equality is preserved. Capacity is translation invariant by a change of variables in its defining tests. Thus the threshold depends on k,R only. This proves(B).

For(C), perform the same ordering after either the assumed common radius bound or the confinement of section5. The selected C_n has capacity->0 and remains in a fixed ball. Apply(4), not a changed incident field, to its ACTUAL q_n solution. Since q_n->p locally, q_n is nonzero for all large n. Apply(A) with this same q_n; the comparison in(7) is still to the fixed p. It contradicts(4) exactly as above. This proves both correctly quantified sequence versions.

## 7. Executed quantifier countertest and scope

The first exploratory NEXT_ACTION claimed the one-bounded-member auxiliary-sequence version from compact convergence of incidence alone. The first unsupported inference was uniform nonvanishing at all large distances. It is false: with d=e_z, q_n=exp(ikz)-exp(-n^2)exp(ik sqrt(1+n^2)x-kn y) solves Helmholtz because (sqrt(1+n^2),in,0) has complex squared length1. On every complex compact the second term and each fixed derivative tend0, while at (0,-n/k,0) the whole q_n equals0. This is an exact incident-field countertest of that inference, NOT a physical pair. No counterexample to the unqualified physical assertion is claimed. Parts(B),(C) use only the repaired quantifiers.

The theorem removes capacity-null degeneration for the stated ACTUAL pairs. The sources and the complete second zero wall were essential in deriving(6), not discarded in passing to H1. It does not control any positive-capacity limiting set's smoothness, prove a uniform meridian collar or inner chord, construct a global coefficient-free sequence, or exclude all original pairs. No final original-goal audit or original success is claimed. All arguments are analytic; no finite residual, numerical tail or certificate replay is used. Reproduction: run build.py with the installed interpreter to materialize the exact proof/request, then independently check sections1--6 and the complete foundation F.

## Main scoped theorem

The statement submitted as S.md is proved by F and sections1--6. It is repeated exactly below to fix all quantifiers.

# Actual whole-wall H1 gap and small-capacity reference uniqueness

Fix k>0 and d in S2, and p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 whose exterior G_D=R3 minus closure(D) is connected. Arbitrary allowed components and the empty obstacle are permitted. U_D=q+s_D is its actual total field for a specified entire Helmholtz incidence q, with outgoing s_D and zero trace on the WHOLE boundary. Its data are the full complex far field of s_D. Write u_D for U_D extended by zero into D. Capacity means the Newtonian energy capacity cap(K)=inf integral_R3 |grad eta|^2 over real eta in C_c^infinity(R3) with eta>=1 near K.

(A) Let A,B be two such obstacles with closures contained in B_L(0), with the same full far field for the same nonzero entire Helmholtz incidence q. Suppose B is not a subset of A. Then there is a bounded open M contained in B_L minus closure(A), a union of actual nonzero components of U_A, such that w=1_M u_A is nonzero, belongs to H_0^1(B_L), has grad w=1_M grad u_A almost everywhere, and

 integral |grad w|^2=k^2 integral |w|^2,
 |M| >= v_k:=3 pi^2/(16 k^3).

In particular, writing E_k(u_A-p)=||grad(u_A-p)||_L2(B_L)+k||u_A-p||_L2(B_L), one has the ACTUAL unnormalized gap

 E_k(u_A-p) >= sqrt(v_k)/(2L/pi+1/k).

No equality of fields in disconnected bounded common-exterior components, regularity of nodal boundaries, or nonvanishing normal derivative is assumed.

(B) For every k>0 and R>0 there is epsilon(k,R)>0 such that, for every c in R3 and every d in S2, an admissible reference D with closure(D) contained in B_R(c) and cap(closure(D))<epsilon(k,R) is uniquely determined among ALL admissible competitors by its full complex far field for the SAME coefficient-one plane exp(ik x dot d). No size bound on the competitor, curvature bound, component-count bound, connected-boundary condition or nesting assumption is imposed. The assertion includes the empty reference. The threshold is existential, not an explicitly evaluated numerical constant.

(C) There cannot be a sequence of distinct admissible pairs (A_n,B_n), having equal full far fields for the same entire Helmholtz incidence q_n at each n, such that both closures are contained in one fixed ball, cap(closure(A_n))->0, and q_n->p in C1 on every real compact set. The same exclusion holds with only A_n in a fixed ball if additionally sup_R3 |q_n-p|->0. Compact convergence alone is NOT asserted to control an unbounded competitor. In particular these clauses apply to their stated ACTUAL plane-approaching pair sequences, not to separately constructed one-wall fields.

This is a scoped theorem. It does not prove full-class original uniqueness, construct a counterpair, exclude positive-capacity degenerations, give an endpoint sequence, or supply the collar/chord bounds of a conditional continuation theorem.

## C137 packet002: exact complete STATEMENT_PACKET_002.md

# C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family

REPAIRED AUTHOR CANDIDATE, packet002, pending a second actual independent return. Packet001 received the bound verdict wrong; no subtheorem acceptance is inherited from that return. RH_MODE=RETHLAS_ONLY. No numerical evaluation or Lean formalization is claimed.

## Fixed physical and reference data

Fix k>0, d in S2, and exactly p(x)=exp(ik d dot x), with coefficient one. Let c be a center and use any orthonormal frame for y=x-c. Fix real alpha_1,alpha_2,alpha_3 and s_-<s_+ with s_-+alpha_i>0. Define the complete reference solids and shell by

    D_s^0={sum_i y_i^2/(s+alpha_i)<1},
    D_-^0=D_(s_-)^0, D_+^0=D_(s_+)^0,
    Omega_0=D_+^0 minus closure(D_-^0), Gamma_+^0=boundary D_+^0.

Choose a nonempty ball B with closure B contained in D_-^0, x0 in B, and R with closure D_+^0 contained in B_R(c). Put O_0=B_R(c) minus closure D_-^0. All normal derivatives on material walls point from the corresponding material into its fluid; the shell's inner outward normal is the negative of the inner material normal.

Let A_0=-Delta on L2(Omega_0;C), with domain H2 intersect H1_0, and retain its ENTIRE eigenspace E_0=ker(A_0-k^2), including all multiplicities. Set m=dim_C E_0, Pi_0 its ordinary L2 orthogonal projection, and

    K_0=sum_(i<j)(y_i partial_j-y_j partial_i)^2+sum_i alpha_i partial_i^2,
    P_0(z)=det(zI-K_0|E_0),
    Q_0=partial_v^(2m)P_0(K_0), gamma=(2m)!(-k^2)^m,
    ell_0(f)=(Q_0 f)(x0)/(gamma p(x0)),

where v is any fixed real unit vector perpendicular to d. If m=0, P_0=Q_0=1 and gamma=1. The complete reference intertwining and the exact identities ell_0(p)=1 and ell_0(G_0E_0)=0 are included in the proof; separation itself is not assumed.

## Fixed constants with specified norms

For functions on Omega_0 use ||u||H2^2=||u||L2^2+||grad u||L2^2+||D2u||L2,Frobenius^2. For a vector field use ||W||C4=max_(0<=j<=4) sup_R3 ||D^j W||, with Euclidean multilinear operator norms. Surface Sobolev norms on S_R are defined using S_R-orthonormal spherical harmonics by weights [1+l(l+1)/R^2]^s in the squared H^s norm.

Choose any fixed smooth vector field N on closure Omega_0 equal to its outward unit normal on BOTH boundary components. Put

    n=max(1,||N||infty), d_N=max(1,||div N||infty),
    h=||H_boundaryOmega0||infty,
    Cg=2h d_N+4h^2 n^2,
    C_ell=sqrt((5+Cg)/2), C_tr=sqrt(d_N+2n),
    g0=dist(k^2,spectrum(A_0) minus {k^2})>0,
    C_R=C_ell[1+(1+k^2)/g0], C_reg=2C_ell(1+k^2).

Here H is the trace of the shape operator D_tangent nu. Such N exists by disjoint smooth normal collars. The proof establishes the stated elliptic and trace estimates, compact resolvent, g0>0 and ||R_0||L2->H2<=C_R for R_0=(A_0-k^2)^(-1)(I-Pi_0). The only shell spectral gap in these constants is the FIXED reference gap g0.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi_k=-delta_0. Set

    delta_geom=min(1/2,dist(x0,Gamma_+^0)/2),
    Psi(z)=ell_0[Phi_k(.-z)],
    T_test={z:dist(z,Gamma_+^0)<=delta_geom},
    M0=max_T_test |Psi|, M1=max_T_test |grad Psi|,
    S0=area(Gamma_+^0),
    C_src=C_reg C_tr sqrt(S0)[14M1+26M0+128M0 C_R].

These are finite maxima of the explicitly defined fixed kernel. Q_0 has order at most 4m, so at most 4m+1 derivatives of the separated fundamental solution occur. No boundary trace of order 4m is required.

Let V={w in H1(O_0):Tr_Gamma-0 w=0}, with its full H1 norm, and V' its anti-dual. On S_R use the COMPLETE outgoing DtN

    Lambda_out Y_lm=mu_l Y_lm,
    mu_l=k h_l^(1)'(kR)/h_l^(1)(kR), l=0,1,2,...,

without truncating any l or m. Define mathcal B_0:V->V' by

    <mathcal B_0 w,v>=integral_O0 (grad w dot grad conjugate(v)-k^2 w conjugate(v))
                                -<Lambda_out Tr_Rw,Tr_Rv>.

The proof establishes that it is invertible for every k>0 and that

    M_ext=||mathcal B_0^(-1)||V'->V<infinity.

Define the fixed finite trace norm C_S=||Tr_R||V->H1/2(S_R), and put

    C_Lambda=1+1/R+k,
    L_p=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)],
    C_ext=26+5k^2,
    C_hat=max(1,C_src), L_hat=max(1,L_p),
    delta_* = min(delta_geom, 1/(256C_ell),
                  1/(2M_ext C_ext), 1/(4C_hat M_ext L_hat)) >0.

All these quantities are fixed reference data with definitions and finiteness proofs. None contains the desired plane-source distance, any unknown actual-field norm, or any moving internal spectral gap. They are symbolic constants, not evaluated numerical certificates.

## The full source and actual-plane estimates

Let F be an orientation-preserving C-infinity global diffeomorphism, identity on neighborhoods of closure B and S_R, and suppose delta=||F-id||C4<=delta_*. Define D_±^F=F(D_±^0), Omega_F=F(Omega_0), and the ENTIRE complex Dirichlet eigenspace

    E_F={e in H1_0(Omega_F;C):(Delta+k^2)e=0 weakly}.

For e in E_F let u=e composed with F, q_e=partial_nu_-F e and r_e=partial_nu_+F e. These are the two correlated normals of the same complete shell field. Define g_e^F=S_+^F r_e on D_+^F using the full physical single layer with kernel Phi_k.

Write D=DF, J=det D, B_F=D^-1D^-T, T_F=J B_F, and

    A_F=-J^-1 div(T_F grad),
    b_j=J^-1 sum_i partial_i(J(B_F)_ij),
    d_A(F)=||B_F-I||Linf,Frobenius+||b||Linf,Euclidean,
    a_F=nu_+^0 dot T_F nu_+^0 on Gamma_+^0,
    G_Fw(x)=integral_Gamma+0 Phi_k(x-Fy)a_F(y)partial_nu+0 w(y)dS_y,
    epsilon_src(F)=C_reg C_tr [||Psi(F.)a_F-Psi||L2(Gamma+0)
                              +||Psi||L2(Gamma+0)C_R d_A(F)].

Then, for EVERY e in E_F, without any constancy of dim E_F,

    u=Pi_0u+R_0(A_0-A_F)u,
    ell_0(g_e^F)=ell_0((G_F-G_0)u)+ell_0(G_0 R_0(A_0-A_F)u),
    |ell_0(g_e^F)|<=epsilon_src(F)||u||L2(Omega_0),
    epsilon_src(F)<=C_src delta.                         (S)

The identical normal/area pullback formula holds at the inner wall as well. A_F is not claimed to be self-adjoint in unweighted L2.

Independently of any same-data hypothesis, the actual total sound-soft solution U_-^F[p] for the original p satisfies

    ||U_-^F[p] composed with F||L2(Omega_0)
       <=A_*(F):=M_ext L_p/(1-M_ext C_ext delta).           (P)

The weak load used to obtain (P) is the full nonhomogeneous (partial_R-Lambda_out)p on S_R. In particular, every such F has

    epsilon_src(F) A_*(F)<=1/2<1.                         (C)

Therefore no e in E_F has g_e^F=p on D_+^F, and the two actual sound-soft obstacles D_-^F,D_+^F have different COMPLETE COMPLEX far fields for this same original coefficient-one plane. Every outgoing mode, shell mode, possible nonradiating component, and the full fluid shell is retained.

## An actual nonconfocal family paying the threshold at multiplicity at least three

Let mu be the minimum Dirichlet Rayleigh quotient on {1<|x|<2} among functions odd in x1 and even in x2,x3, and put rho=sqrt(mu)/k. For this special family explicitly choose the confocal parameters

    c=0, alpha_1=alpha_2=alpha_3=0,
    s_-=rho^2, s_+=4rho^2.

Use this normalized actual reference D_-^0=B_rho, D_+^0=B_(2rho), B=B_(rho/4), x0=0, R=4rho in all definitions above. Thus K_0=sum_(i<j)(x_i partial_j-x_j partial_i)^2=Delta_S2; this identity uses the stated zero alpha_i, not the balls alone. In this particular reference the FULL kernel is exactly three-dimensional: the complete angular/radial spectral comparison in the proof gives

    pi^2+1/2<=mu<=pi^2+2,
    E_0=span of the l=1 first radial mode times its three angular harmonics,
    K_0|E_0=-2I, P_0(z)=(z+2)^3,
    Q_0=partial_v^6(K_0+2)^3, gamma=-720k^6,
    g0>=1/(2rho^2), C_R<=C_ell[1+2rho^2(1+k^2)].

Thus there is no uncounted reference resonance. The latter explicit larger bound for C_R may replace C_R throughout the source and threshold formulas, with all downstream constants computed using that replacement. The ACTUAL deformed kernels below still retain every mode and are asserted to have dimension at least three, without assuming equality.

Every special-family source kernel and threshold uses this same normalized Q_0. In particular p(0)=1 and

    ell_0(h)=-[partial_v^6(K_0+2)^3 h](0)/(720k^6),
    Psi(z)=-[partial_v^6(K_0+2)^3 Phi_k(.-z)](0)/(720k^6).

The special M0,M1 are the maxima of this Psi and its z-gradient on the stated T_test; epsilon_src,C_src,C_hat,delta_* and t_* use those maxima and this reference throughout. No constants from an unspecified shifted confocal parameter choice are imported. The general confocal assertion above retains its original arbitrary alpha_i and characteristic-polynomial definition.

Let b(s)=exp(-1/s) for s>0 and zero otherwise, and H(s)=b(s)/(b(s)+b(1-s)). Define

    tau(r)=H((r-3rho/4)/(rho/8))H((5rho/4-r)/(rho/8)),
    psi(r)=H((r-rho/2)/(rho/4))H((3rho-r)/(3rho/4)),
    f(omega)=omega_1^4+omega_2^4+omega_3^4-3/5,
    V_0(x)=tau(|x|)f(x/|x|)x/|x|, with V_0=0 near 0,
    W(x)=psi(|x|)x, Z(x)=psi(|x|)V_0(x)=V_0(x),
    L_1=max(1,||DV_0||infty),
    C_F=max(1,20L_1||W||C4+4||Z||C4).

For |t|L_1<=1/4 let H_t=id+tV_0. On Omega_t=H_t(Omega_0), let lambda_1(t) be the minimum eigenvalue in the same parity subspace, and set a(t)=sqrt(lambda_1(t))/k. Put

    F_t=id+(a(t)-1)W+a(t)tZ,
    t_* = min(rho/4, 1/(4L_1), delta_*/(2C_F)) >0.

For EVERY 0<|t|<=t_* these are smooth global diffeomorphisms with the required protected regions and

    ||F_t-id||C4<=C_F|t|<=delta_*/2.

Their actual solids have boundaries

    r=a(t)[rho+t f(omega)],   r=2a(t)rho,

are strictly nested, have connected smooth complete walls and connected own exteriors, and are NOT a confocal ellipsoid pair. Their full shell eigenspace at the original fixed k^2 has complex dimension at least three. With eta=L_1|t|,

    (1-eta)^3/(1+eta)^5 <=lambda_1(t)/k^2
                               <=(1+eta)^3/(1-eta)^5,
    exp(-9eta/2)<=a(t)<=exp(5eta)<4,
    |a(t)-1|<=20eta, |lambda_1(t)/k^2-1|<=100eta.

No spectral simplicity or differentiability in t is required. Every fixed actual domain is spatially C-infinity. For these SAME triple-resonant domains, (S), (P) and the stronger payment epsilon_src(F_t)A_*(F_t)<=1/4 hold. Their two actual original-plane far fields are consequently different.

## Scope

This theorem concerns the displayed quantitative neighborhood and family. It does not prove arbitrary nested N or general CB, does not remove any modes, and does not propagate the local inequality along an unproved same-data path. Basic perturbation theory, qualitative openness, the C136 reference annihilator and prior confocal exclusions are reused. No worldwide or whole-library novelty is asserted. The remaining general arrow is full-source separation for arbitrary original geometries outside this paid neighborhood.

## C137 packet002: exact PROOF lines 71–155

# Lemma 2. The complete outgoing sphere operator and the fixed exterior inverse

## statement

The full Lambda_out in STATEMENT.md is bounded H1/2(S_R)->H-1/2(S_R), with norm at most 1+1/R+k. Its real quadratic form is nonpositive and its imaginary quadratic form is positive on every nonzero trace. The reference exterior operator mathcal B_0 is invertible, with finite M_ext, for every k>0. The exterior scattering solution and the usual outgoing uniqueness/Rellich statements in this proof use all angular modes.

## proof

We supply the spherical identities rather than importing a Fredholm assertion from an abstract. For integer l>=0 the outgoing radial solution is

    h_l(z)=(-i)^(l+1)e^(iz)/z sum_(j=0)^l
                  [(l+j)!/(j!(l-j)!)](i/(2z))^j.        (2.1)

Direct substitution checks h''+2h'/z+[1-l(l+1)/z^2]h=0 and its outgoing leading coefficient. For real z>0 set w=z h_l(z) and S=|w|^2. The finite formula makes S a polynomial in z^-1 of degree at most 2l, constant coefficient one, with odd powers absent: its two conjugate factors are A(i/z) and A(-i/z) for a real polynomial A. The equation w''+[1-l(l+1)/z^2]w=0 gives

    S'''+4[1-l(l+1)/z^2]S'+4l(l+1)S/z^3=0.

Comparing coefficients in S=sum_(j=0)^l c_lj z^-2j yields

    c_l,0=1,
    c_l,j+1=(2j+1)(l-j)(l+j+1)c_lj/[2(j+1)],
    c_lj=(2j)!(l+j)!/[2^(2j)(j!)^2(l-j)!]>0.            (2.2)

Thus |h_l(z)|^2=z^-2 sum c_lj z^-2j, with no positive real zero. The same radial ODE gives (z^2 Im(conjugate(h_l)h_l'))'=0; (2.1) at infinity sets its constant to one. Logarithmically differentiating the positive sum in (2.2) gives

    Re[h_l'(z)/h_l(z)]
      =-1/z-(1/z)(sum j c_lj z^-2j)/(sum c_lj z^-2j).

Therefore the full outgoing eigenvalues mu_l satisfy

    -(l+1)/R<=Re mu_l<=-1/R,
    0<Im mu_l=k/[(kR)^2|h_l(kR)|^2]<=k,
    |mu_l|<=(l+1)/R+k.                                (2.3)

These independently derived identities agree with the precise primary formulas NIST DLMF §10.49, equations 10.49.6 and 10.49.17–18, and §10.50.1. Their scope here is integer l>=0 and real positive argument. They are standard identities, not a new theorem of this work. Source identifiers: paper_id=NIST-DLMF-Ch10; theorem_id=10.49.6,10.49.17,10.49.18,10.50.1; arXiv id=not applicable. The equations actually needed, their hypotheses and their derivation are (2.1)–(2.3), so no unexamined source proof is a premise.

The harmonics form a complete orthonormal basis: restrictions of homogeneous harmonic polynomials give the eigenvalue l(l+1) of -Delta_S2; successive subtraction of |x|^2 times lower-degree polynomials decomposes every polynomial into such pieces. Polynomials restricted to the compact sphere are dense in continuous functions and hence L2, giving completeness. Orthogonal normalization on S_R yields exactly the spectral Sobolev norms in STATEMENT.md. Since

    ((l+1)/R+k)/sqrt(1+l(l+1)/R^2)<=1+1/R+k,

(2.3) proves the asserted boundedness. The corresponding forms converge by the H1/2/H-1/2 pairing. Every term of the imaginary form is nonnegative and its coefficient is strictly positive, so a zero imaginary form forces every trace coefficient to be zero; no uniform lower bound in l is asserted or needed.

The operator is genuinely the full outgoing DtN. For a trace g on S_R its radial extension is

    sum_(l,m) g_lm h_l(kr)/h_l(kR) Y_lm(R omega), r>=R. (2.4)

This is a full series, not a finite harmonic ansatz. To check convergence and its trace class, the recurrence in (2.2) gives, for l>=1,

    c_l,j-1/c_lj=2j/[(2j-1)(l+j)(l-j+1)]
                           <=2/[l(l-j+1)].

Consequently the positive sum in (2.2) lies between c_ll z^-2l and c_ll z^-2l exp(2z^2/l). For r in any fixed [R,R1],

    |h_l(kr)/h_l(kR)| <= (R/r)^(l+1) exp((kR1)^2/l),
    |partial_r h_l(kr)| <=[(l+1)/r+k]|h_l(kr)|.        (2.5)

Integrating these bounds in r shows that the H1 norm of the l-th extension on [R,R1] is bounded by a fixed multiple of (1+l) times |g_lm|^2 in squared norm. This follows explicitly from integral_R^R1 (R/r)^(2l+2)dr<=R/(2l+1); angular and radial derivatives contribute at most a constant times (l+1)^2. Thus (2.4) converges in H1 on a finite annulus for g in H1/2, and smoothly away from S_R by the geometric factor. Its conormal is Lambda_out g in H-1/2, by the same bounds and (2.3).

For clarity, outgoingness is not inferred from pointwise-in-l asymptotics alone. At any sphere r=R1>R the smoothly convergent series supplies smooth Cauchy data. The outgoing Green layer on that sphere with those data has, in each harmonic, the exterior radial coefficient in (2.4), by the radial Green identity and its nonzero Wronskian. Orthogonality and the convergence just proved identify it with (2.4) outside R1. The compact-sphere layer kernel has the differentiated Sommerfeld expansion obtained directly from exp(ik|x-y|)/(4pi|x-y|). It is outgoing with its complete far field. This also proves the familiar representation and radiation facts without deleting a tail.

Here is a concrete finiteness check for the exterior trace norm C_S. Let r_-max=max_(x in closure D_-^0)|x-c|<R and choose eta_R=(R-r_-max)/2. The collar R-eta_R<r<R lies in O_0. For each smooth radial harmonic coefficient v_lm(r), put w_l=sqrt(1+l(l+1)/R^2). The one-dimensional endpoint inequality and Young's inequality give

    w_l |v_lm(R)|^2
       <=(1+2/eta_R) integral_(R-eta_R)^R
                              (|v_lm'|^2+w_l^2|v_lm|^2)dr.

The volume factor r^2/R^2 in this collar is bounded below by ((R-eta_R)/R)^2, and the angular energy is l(l+1)/R^2 times the radial squared coefficient. Summing gives

    C_S <= [R/(R-eta_R)] sqrt(1+2/eta_R)<infinity.       (2.6)

Density extends the inequality to H1. Thus all trace and load constants have a specified fixed-geometric source.

On V the form a_0+(k^2+1)(.,.)L2 has real part at least ||w||H1^2 by (2.3), and is bounded by (2.6). The coercive-form argument in Lemma 1 gives its inverse. The mass form is compact V->V', because the H1-to-L2 inclusion proved in Lemma 1 is compact. Factor the resulting operator as B_coercive(I-K), with K compact on V. Here is the finite-dimensional Fredholm reduction in full. Compactness gives a finite-rank operator K_N with ||K-K_N||<1: project the image of the unit ball onto the span of a finite sufficiently fine net. Then

    I-K=[I-(K-K_N)] [I-(I-(K-K_N))^-1 K_N].

The first factor is invertible by its norm-convergent Neumann series. Write L=(I-(K-K_N))^-1 K_N, of finite rank, and W=range L. Relative to V=W direct-sum W-perp the second factor has block form

    [ I_W-L|W   -L|Wperp ; 0   I_Wperp ].

Its kernel and cokernel are those of the square finite-dimensional block I_W-L|W, so have equal finite dimension. It is onto if it is one-to-one, and in that case the block formula gives a bounded inverse. This proves precisely the Fredholm alternative needed here, without presuming a scattering inverse.

To prove injectivity, suppose a_0(w,v)=0 for every v. The imaginary part with v=w and (2.3) give Tr_R w=0 in its entirety. The weak equation in the collar, tested against arbitrary local traces, then gives partial_R w=Lambda_out Tr_Rw=0. Extend w by zero across S_R. Green's formula shows this is a weak homogeneous Helmholtz solution on an open neighborhood of S_R, with neither value nor derivative jump. Interior regularity makes it smooth. For a Helmholtz solution u, exp(ks)u(x) is harmonic in four variables; the mean-value derivative estimates give real analyticity. Hence a solution zero on a nonempty open set vanishes on each connected domain where it solves the equation. O_0 is connected, so w=0. The Fredholm alternative and the bounded inverse theorem yield the claimed finite M_ext.

The same imaginary-flux argument proves uniqueness of an outgoing zero-Dirichlet field in the connected exterior of any fixed smooth obstacle contained in a sphere: the inner whole-wall boundary contribution is zero and the outer form has (2.3). Entire outgoing homogeneous solutions are likewise zero by integration over the whole ball. Finally an outgoing field with zero complete far field has all its outgoing harmonic coefficients zero, since each h_l has the nonzero far-field leading coefficient (-i)^(l+1)/k. It is zero outside a sphere, then on the connected fluid region by analyticity. This is the Rellich implication used below. All coefficient and continuation assertions concern the actual domains of definition. QED.

## C137 packet002: exact PROOF lines 306–341

# Lemma 6. Independent original-plane response and the strict paid certificate

## statement

The actual sound-soft field obeys (P) independently of a same-data assertion. For delta<=delta_*, equations (S) and (P) give epsilon_src(F)A_*(F)<=1/2. Under this strict inequality no full source g_e^F can equal the original p on D_+^F, and the two actual full complex far fields differ.

## proof

Because a global diffeomorphism F fixes S_R pointwise, it maps B_R(c) onto itself: the compact image of its closed ball is the bounded side of the same separating sphere. Thus it maps O_0 exactly to the actual truncated fluid O_F=B_R(c) minus closure D_-^F. It is identity on a whole sphere collar, so the outer measure, normal and full outgoing DtN do not change.

The actual TOTAL field satisfies partial_R U-Lambda_out U=(partial_R-Lambda_out)p on S_R. This follows from applying Lambda_out to its outgoing part U-p, not to its total field as though that were outgoing. Pulling the actual weak equation back to O_0 therefore gives

    a_F(w,v)=F_p(v),
    a_F(w,v)=integral_O0 [T_F grad w dot grad conjugate(v)-k^2 Jw conjugate(v)]
                                   -<Lambda_out Tr_Rw,Tr_Rv>,
    F_p(v)=<(partial_R-Lambda_out)p,Tr_Rv>.             (6.1)

We use mathcal B_F for this weak operator and T_F for the tensor. By (4.3) and |J-1|<=5delta,

    ||mathcal B_F-mathcal B_0||V->V'
                         <=(26+5k^2)delta=C_ext delta. (6.2)

The operator bound follows by applying Cauchy–Schwarz separately to the gradient and mass products and the full H1 norms; the stated sum is a safe upper bound.

The prescribed plane has |p|=1, |partial_Rp|<=k, and |grad_tangent p|<=k on S_R. The chosen surface spectral norms have H1 norm squared equal to integral(|p|^2+|grad_tangent p|^2), H1/2<=H1, and H-1/2<=L2. Lemma 2 and the trace bound give

    ||F_p||V'<=C_S[||partial_Rp||H-1/2+C_Lambda||p||H1/2]
               <=C_S sqrt(4pi R^2)[k+C_Lambda sqrt(1+k^2)]=L_p. (6.3)

This is the full original-plane load, not additional measured data. It keeps its actual phase, amplitude and every harmonic. No unknown actual response norm is present in L_p.

Let theta=M_ext C_ext delta<1. Factoring mathcal B_F through mathcal B_0 and summing the norm-convergent Neumann series gives

    ||mathcal B_F^-1||V'->V<=M_ext/(1-theta).

This proves (P) from (6.1)–(6.3). It also constructs the physical solution if existence was not presumed: push the weak solution to O_F and attach, outside S_R, p plus the outgoing extension (2.4) of its trace minus p. Equation (6.1) matches the conormal, so the joined field solves Helmholtz weakly, has zero whole inner trace, and is p plus an outgoing field. Local regularity makes it the ordinary smooth fluid solution. The exterior uniqueness in Lemma 2 identifies it with U_-^F[p]. For D_+^F, existence instead follows by applying the general smooth-obstacle argument of Lemma 2 directly on B_R(c) minus closure D_+^F: the coercive shift, compact mass term and homogeneous injectivity give its own fixed-domain inverse. This uses smoothness and connectedness of that own exterior, not the inner-obstacle Neumann threshold. No outer-obstacle inverse norm or response bound is inherited from M_ext, and none is needed here. Both existence arguments are independent of any comparison between the two far fields.

## C139: exact STATEMENT.md

# C139 — exact B_all review statement

Status: complete author candidate, not independently verified for these quantifiers. RH_MODE=RETHLAS_ONLY. HISTORY_VISIBILITY=V2_FULL_HISTORY with the supplied fixed sources.

For every real k>0, every d in S², every real a>0, every c in R³, and every nonempty bounded open material D in the stipulated CB class, assume that D is path-connected, its full boundary is compact, embedded, one-sided C∞ and connected, and its own exterior G_D=R³\closure(D) is connected. For both D and the ball B_a(c), consider ordinary three-dimensional sound-soft scattering of the same coefficient-one incident plane wave p(x)=exp(ik d·x). The total field U=p+s solves (Δ+k²)U=0 in its own exterior, has zero Dirichlet trace on the full obstacle boundary, and s satisfies the outgoing Sommerfeld radiation condition. Write F for its complete complex far-field pattern on S² at this one fixed frequency and direction.

Then

    F_D(θ;d,k)=F_{B_a(c)}(θ;d,k) for every θ in S²
        implies D=B_a(c).                                      (B_all)

There is no assumption on the relative positions of D and B_a(c), and no assumption on whether c lies in D, G_D or ∂D. In particular D need not be spherical, analytic, convex, star-shaped, close to a ball, nonresonant or subject to a simple-spectrum or low-frequency condition. All original physical conditions of the stated CB obstacle class are retained.

This is uniqueness against every stated CB competitor when the reference obstacle is a ball. It does not claim general uniqueness for two arbitrary nonspherical obstacles, a general N/X/CB terminal result, stability, phaseless or partial-aperture uniqueness, formalization, or external novelty.

The complete fixed input data/c139.md is reproduced verbatim in the final statement section of PROOF.md. Its historical operational provisions are subordinate to the current sole-author dispatch; they are not additional mathematical hypotheses. C138's old accepted statement and metadata are unchanged.

## C139: exact complete PROOF.md

# C139 — B_all: full physical closure and explicit predecessor interface

Complete author candidate for a new independent review. No C139 correct return exists at this freeze. The mathematical proof below uses the exact full-mode sphere field and the audited intermediate C138 positive-radius law; it does not apply the narrower final theorem T_sph as a black box. The full original C138 and C059 texts accompany this proof in the review packet with byte bindings.

## 1. Field, notation and exact imported statements

Let k>0, d∈S², a>0 and c∈R³. Put A=ka, r=|x-c|, t=kr, μ=(x-c)·d/r and z=tμ. Let j_l,y_l be the spherical Bessel functions with j_0(t)=sin(t)/t, y_0(t)=-cos(t)/t and the usual recurrence v_{l+1}=(2l+1)v_l/t-v_{l-1}; let h_l=j_l+i y_l and let P_l be the Legendre polynomial normalized by P_l(1)=1. Define

    a_l(A)=(2l+1)j_l(A)/h_l(A),
    Q_l(w)=sum_{m=0}^l (l+m)!/[m!(l-m)!] (w/2)^m,
    B_A(t,z)=sum_{l=0}^∞ a_l(A) Q_l(i/t)P_l(z/t),
    V_A(t,z)=exp(iz)+i exp(it) B_A(t,z)/t,
    W_A(t,μ)=V_A(t,tμ).                                      (1)

All sums retain every nonnegative angular degree. The Wronskian j_l y_l'−j_l' y_l=t^{-2} implies h_l(A)≠0 for every real A>0. On real t>0 the same function is

    W_A(t,μ)=sum_{l=0}^∞ (2l+1)i^l
        [j_l(t)−j_l(A)h_l(t)/h_l(A)]P_l(μ).                  (2)

The mathematical continuation of the ball's total field is

    Ũ_B(x)=exp(ik d·c) W_A(k|x-c|,(x-c)·d/|x-c|), x≠c.     (3)

The constant factor in (3) restores exactly p(x)=exp(ik d·x), with coefficient one. It does not change the incident data.

**P1 (complete response and continuation).** For every A>0, (1) is holomorphic on C*×C, (2) converges with every finite derivative on compact punctured real sets, and (3) is a real analytic solution of (Δ+k²)Ũ_B=0 on R³\{c}. Its restriction to r>a is the actual total field of the sound-soft ball. It is invariant under rotations about c+R d and equals p+O(1/r) in the real far region. In particular it is not identically zero. Define

    W_A^sharp(t,μ)=overline(W_A(overline(t),overline(μ))).      (4)

This is holomorphic on C*×C and equals the complex conjugate of W_A at real arguments.

P1's exact source is C138_PROOF_PACKET_002.md §§1–2, together with C059_P.md/C059_P_BODY.md §§1–2 and §6 for the real smooth convergence, outgoing condition and physical identification. These are all supplied in full. Their fixed commits, full paths and hashes are in DEPENDENCIES.md and SOURCE_CHECK_001.json. This is a scoped mathematical dependency, not an inference from their acceptance labels.

**P2 (positive-radius common-germ classification).** Fix any A>0. If a nonconstant holomorphic curve germ γ:(Δ,0)→C*×C satisfies W_A∘γ=W_A^sharp∘γ=0 and its t-coordinate at 0 is a positive real number b, then b=A. There is no upper bound assumed on b. There is no hypothesis concerning an obstacle, its position, its center, a proper coordinate projection, global sheet number, a single-valued radial graph, or removability at t=0.

P2 is precisely the intermediate conclusion of C138_PROOF_PACKET_002.md §§3–9, reconstructed below to check the claimed range. C138's separate physical §§10–11 and its final strictly nested T_sph are not imported for C139's physical comparison.

## 2. Reconstruction and scope audit of P1/P2

### 2.1 Full-mode estimates and the two phases

The elementary radial formulas used in the supplied proofs are

    j_l(t)=t^l/(2l+1)!! sum_{m≥0}
       (-1)^m t^{2m}/[2^m m! product_{r=1}^m(2l+2r+1)],
    h_l(t)=(-i)^{l+1}exp(it)Q_l(i/t)/t.                       (5)

The first follows by the radial ODE and the second by the recurrence and the l=0,1 initial values. Rodrigues' formula and integration by parts give exp(itμ)=Σ(2l+1)i^l j_l(t)P_l(μ), yielding (2). The finite expression for h_l gives the positive identity

    |h_l(A)|²=sum_{m=0}^l
      (2m)!(l+m)!/[4^m(m!)²(l-m)!] A^{-2m-2}.                (6)

For example, writing |A h_l(A)|²=Σb_m A^{-2m} in the differentiated radial ODE gives b_0=1 and b_m=(2m−1)[l(l+1)−m(m−1)]b_{m-1}/(2m), which proves (6). Its last term and the absolute series for j_l imply

    |a_l(A)|≤A exp(A²/6)(A²)^l/(l!)².                       (7)

For T=|t|>0 and M=2|z/t|+1, the Legendre recurrence gives |P_l(z/t)|≤M^l. The finite polynomial satisfies |Q_l(i/t)|≤(1+l/T)^l≤2^l[1+(l/T)^l] for l≥1. Using Σx^l/(l!)²≤exp(2√x) and Σx^l l^l/(l!)²≤exp(ex), including l=0, gives

    |B_A(t,z)|≤K_A(T,M),
    K_A(T,M)=A exp(A²/6)
       [exp(2√2 A√M)+exp(2e A² M/T)].                       (8)

These majorants sum uniformly on compact subsets of C*×C, so the series is holomorphic with all local holomorphic derivatives. The real composition in (3) is analytic even on the rotation axis away from c, since r is real analytic there. The separated summands satisfy Helmholtz, and compact derivative convergence passes the equation to the sum.

For physical identification, C059's full outgoing estimate uses (5): on r≥a, the term m=l−p in Q_l(i/(kr)) relative to its top absolute term at kr=A is bounded by (2A)^p/p!. Combined with (7) or the sharper double-factorial estimate, this gives a summable factorial majorant for r times every scattered mode, with any fixed derivatives gaining only polynomial factors in l. The series obeys radiation and cancels the whole trace at r=a. Exterior Dirichlet uniqueness identifies it with the ball field. On real t→∞, |μ|≤1, (8) also gives the uniform scattered bound O(1/t). Thus P1 retains the full outgoing response, including the infinite tail.

Define B_A^sharp by conjugating coefficients and replacing i/t with −i/t; the corresponding V_A^sharp is exp(−iz)−i exp(−it)B_A^sharp(t,z)/t. At a common zero of W_A and W_A^sharp, with g=(μ−1)t, their two equations give exactly

    exp(ig)=−i B_A(t,tμ)/t,
    exp(−ig)= i B_A^sharp(t,tμ)/t.                            (9)

Neither equation divides by an angular coefficient or by a derivative. Since each exponential is nonzero, both B factors are nonzero at that point. Taking the larger modulus in (9) gives

    T exp(|Im((μ−1)t)|)≤K_A(T,2|μ|+1).                       (10)

For |μ|≤R, this yields |t|≤H_A(R), where

    H_A(R)=max{1,A exp(A²/6)[exp(2√2 A√(2R+1))
                                  +exp(2e A²(2R+1))]}.

Indeed use T≥1 in (10), and otherwise T<1. Taking logarithms when T≥1, and using |(μ−1)t|≤1+|μ| when T<1, also gives

    |Im((μ−1)t)|≤L(1+|μ|),
    L=1+|log(2A)|+A²/6+4A+4e A².                            (11)

These bounds apply to every complex common zero, with no lower bound on |t|.

### 2.2 Closed pure analytic curve carrying the germ

Let Z={W_A=W_A^sharp=0} in M=C_μ×C*_t (the order of coordinates here is μ,t). It is closed analytic and has no two-dimensional component, since W_A is nonzero somewhere: for example W_A(t,0)→1 along real t→∞.

The local analytic-set facts used here are supplied with their construction in C138 §4. A nonzero defining holomorphic f near a point can be put in coordinates (u,v) such that f(0,v) is not identically zero. Choose a small v-circle enclosing just its root at 0. For small u, the argument principle fixes a finite root count. Contour integrals of v^j f_v/f and Newton identities give a monic polynomial in v with holomorphic u-coefficients and those roots. Removing repeated factors over the field of meromorphic u-germs and shrinking the base disk leaves distinct roots on the punctured disk, with finite monodromy. A finite power substitution u=w^m makes each monodromy cycle single-valued. The root is bounded and tends to 0, so it extends holomorphically to w=0. The resulting finitely many nonconstant disks w↦(w^m,v(w)) exhaust the local zero set of f. Restricting the other defining functions to these disks either retains the entire branch or leaves only an isolated zero after shrinking.

Consequently Z's one-dimensional part Z_1 is relatively closed, analytic and pure one-dimensional. It is locally connected; at each of its points a sufficiently small representative consists of finitely many branches through that point. A connected component C of Z_1 is therefore relatively open and closed in Z_1, locally a union of all the branches through each of its points, and closed analytic in M. It is pure one-dimensional. A nonconstant common-zero germ lies in Z_1 and its connected representative lies in one such C. This construction requires finitely many branches locally, not finitely many sheets globally. It does not claim closedness in all of C² or analytic structure at t=0.

### 2.3 Compact comparison including arbitrary center ends

For any bounded μ-disk Ω, take

    K=closure in C² of { (μ,t)∈C : μ∈closure(Ω) }.

The local bound H_A makes K compact. Every point of K with t≠0 belongs to C by its relative closedness in M; only t=0 points can have been added. Suppose F is holomorphic on a neighborhood of the indicated nonzero portion of C, continuous on K, zero at all its added t=0 points, and |F|≤b_0 on C over ∂Ω. Then |F|≤b_0 over Ω.

To prove this, if |F(p)|>b_0 choose b'>b_0 with 0<b'<|F(p)|. Let N bound |μ|²+|t|² on K and choose ε>0 with εN<log(|F(p)|/b'). The upper-semicontinuous function

    log|F|+ε(|μ|²+|t|²), with log 0=−∞,

attains a finite maximum on K. It cannot attain it at a zero of F, a center end or over ∂Ω. Hence a maximum occurs at a nonzero point of C over Ω. On a nonconstant local branch through that point, log|F| is harmonic nearby and the squared-norm term has Laplacian 4ε times the sum of the squared coordinate derivatives. The pullback is subharmonic and has a local maximum, so would be constant. Its Laplacian is not identically zero on a neighborhood, since the branch is nonconstant. This contradiction proves the comparison. A ramified branch may have zero derivative at its origin; nonconstancy still makes the squared derivative nonzero somewhere arbitrarily nearby, which is all that the argument requires.

No sequence escapes to |t|=∞ over this disk. All t→0 limits are included, with no asserted continuation of W_A through them. This is the precise compactness used below.

### 2.4 Uniform radius bound

On |μ−1|≤R set L_R=L(R+2), g=(μ−1)t and

    F_R(μ,t)=tanh(πg/(8L_R))/(μ−1),
    F_R(1,t)=πt/(8L_R).                                     (12)

Equation (11) implies |Im g|≤L_R. The tanh argument has imaginary part at most π/8, so it has no pole on a neighborhood of this curve set and its modulus is at most 1, by

    |tanh(x+iy)|²=(sinh²x+sin²y)/(sinh²x+cos²y).

The apparent singularity at μ=1 is removable. In fact F_R=t ψ_R(g) with ψ_R holomorphic near 0. Thus F_R tends to zero at every added center point, including μ=1. On the base circle |F_R|≤1/R. The preceding comparison yields this bound throughout C over the disk. Fix a point of C and let R→∞. Using tanh w=w+O(w³) if μ≠1, or the displayed value in (12) if μ=1, gives

    |t|≤8L/π everywhere on C.                               (13)

This is a uniform bound without a proper projection or a global finite covering.

### 2.5 Fiber envelope, maximum and constant radius

Define on the entire μ-plane

    r(μ)=sup({|t|:(μ,t)∈C}∪{0}),
    u(μ)=log r(μ), log 0=−∞.

A positive fiber supremum is attained: (13) bounds a maximizing sequence, and a limit with nonzero modulus remains in C. Similarly, for μ_n→μ_0, any positive limsup of r(μ_n) is attained in the limit by a nonzero fiber point over μ_0. Hence r, and therefore u, is upper semicontinuous, also at empty fibers where r=0. The function u is bounded above by log(8L/π) and finite somewhere because C is nonempty.

If h is harmonic on a neighborhood of a closed disk and u≤h on its boundary, take a holomorphic H with Re H=h on a slightly larger disk. Apply the compact comparison to F=t exp(−H(μ)), which is zero at every added center end. Its boundary modulus is at most 1, so u≤h throughout the disk. For h only harmonic in the disk and continuous on its closure, dilate its argument toward the center by 0<s<1 and add the uniform error of this dilation. These harmonic majorants extend past the original boundary and converge uniformly to h. The same comparison follows by taking s↑1.

Thus u satisfies the full harmonic-comparison criterion for a subharmonic function on C. This criterion permits the value −∞: decreasing continuous boundary majorants, after lower truncation, give the sub-mean inequality by their Poisson extensions and monotone convergence. An upper-semicontinuous locally upper-bounded function with these inequalities, not identically −∞, is subharmonic. A bounded-above subharmonic function on the entire plane is constant: positive mass of its nonnegative distributional Laplacian in any fixed disk would force logarithmic growth of its large-circle means by the Jensen/Riesz formula; zero mass leaves a harmonic function bounded above, hence constant. Since u is finite somewhere, its constant is finite. Write r_0=exp(u)>0.

Take an attained maximum (μ_*,t_*) with |t_*|=r_0. The coordinate t has global modulus at most r_0 on C. On every local branch through any point where t=t_*, the maximum modulus principle makes it constant t_*. The set {t=t_*} in C is closed and, by the finite local branch description, also open. It is nonempty, so connectedness gives t=t_* on C.

This checks in particular that empty fibers and arbitrary center ends were not discarded from the envelope, and that a maximum on one branch was not silently propagated to unrelated branches.

### 2.6 The positive constant equals A

For a common germ starting at t=b>0, the preceding argument makes t≡b on its carrying curve. The germ is nonconstant, hence its μ-coordinate is nonconstant; its image contains an open subset of C. The entire function W_A(b,μ) vanishes on that subset, so is identically zero.

For every fixed real s>0, (5) and the singular Frobenius series give

    j_l(s)=s^l/(2l+1)!! [1+O_s(1/l)],
    y_l(s)=−(2l−1)!! s^{−l−1}[1+O_s(1/l)].                   (14)

To retain the whole tail for the second assertion, its exact relative series is Σ_{m≥0}(−1)^m(s²/4)^m/[m!(1/2−l)_m]. For 1≤m≤floor(l/2), the absolute denominator product is at least (l/2)^m, so the sum after 1 is O_s(1/l); for larger m every half-integer factor has modulus at least 1/2, and the tail is bounded by Σ_{m>floor(l/2)}(s²/2)^m/m!=o_s(1/l). The analogous estimate for j_l follows immediately from (5).

For fixed A,b>0 and all sufficiently large l, the ratios are nonzero and

    [j_l(A)/h_l(A)]/[j_l(b)/h_l(b)]
       =(A/b)^{2l+1}[1+O_{A,b}(1/l)].                        (15)

If b≠A, its modulus tends to zero or infinity. Therefore the lth Legendre coefficient

    (2l+1)i^l h_l(b)[j_l(b)/h_l(b)−j_l(A)/h_l(A)]             (16)

cannot vanish for all sufficiently large l. Uniform convergence on μ∈[−1,1] and Legendre orthogonality contradict W_A(b,·)≡0. At b=A all coefficients vanish by (2). Thus b=A, proving P2 for the entire range b>0. Neither b<A nor c∈D occurs anywhere in this reconstruction. In the old C138 proof those assumptions enter only its separate physical use and final contradiction.

## 3. Punctured exterior comparison in every center position

Let D satisfy the complete conditions in the final statement, and assume its full complex far field equals that of B_a(c) for the same p. Denote its actual exterior total field by U_D=p+s_D, defined on G_D=R³\closure(D).

A connected open subset O of R³ is polygonally path-connected: the points reachable from a fixed point by finite polygonal paths form a nonempty relatively open and relatively closed subset of O. Moreover O\{c} is path-connected whenever nonempty. If c∉O there is nothing to remove. Otherwise choose a finite polygonal path between two points different from c, and a small closed ball centered at c contained in O and excluding the endpoints. Replace the path from its first entry into that ball to its last exit by a path on its sphere, which is path-connected. The resulting path avoids c; outside this replaced interval the path is outside the ball. Tangencies can be left unchanged. This proves the assertion with no simple-connectivity hypothesis.

Outside a sufficiently large ball containing both closed obstacles, s_D−s_B is outgoing with zero far field. Rellich's conclusion gives s_D=s_B there. In this setting the conclusion can be read directly from the outgoing spherical-harmonic expansion: the far-field coefficients determine every outgoing radial coefficient; all of them vanish. Thus U_D=Ũ_B on that exterior open set.

Both U_D and Ũ_B solve the same Helmholtz equation on

    O_D=G_D\{c}.

This is connected by the preceding argument and is nonempty since it contains the far region. Their difference is real analytic on O_D, so unique continuation gives

    U_D=Ũ_B on all of O_D.                                 (17)

If c∈D, O_D=G_D. If c∈G_D, the comparison is made only on G_D\{c}; no removability at c is used. If c∈∂D, c is already excluded from the open exterior, so (17) is again legitimate. All comparisons use U_D only where its actual physical solution is defined. The value of the mathematical continuation Ũ_B inside the ball, wherever outside c, is permitted by P1 and makes no assertion about a physical field inside either material.

Write M=∂D and let ν be the unit normal from D into its exterior. Smooth-boundary regularity makes U_D smooth up to the exterior side of M; set

    q_D=∂_ν U_D on M.

For each x∈M\{c}, choose a sufficiently small neighborhood avoiding c in which the one-sided embedded wall separates material and exterior. Equation (17) holds on its fluid side. Taking the smooth exterior limits of the field and its first derivatives, and using the analyticity of Ũ_B across this local wall, yields

    Ũ_B(x)=0,    ∇Ũ_B(x)=q_D(x)ν(x).                       (18)

The second identity includes the zero tangential derivatives of the Dirichlet trace. It does not assume that the two obstacles share a local fluid collar or that x lies outside the reference ball.

## 4. Actual Neumann regular points are dense on the entire wall

The continuous function q_D cannot vanish identically on any nonempty relatively open patch of M. Suppose it did. Choose a small coordinate ball meeting only that smooth wall patch, in which the two sides are material and exterior. Extend the actual U_D from the exterior side by zero to the material side, calling the resulting locally integrable function w. For every compactly supported smooth test function φ in this ball, Green's formula computes the distribution (Δ+k²)w. Its possible interface terms are U_D times a normal derivative of φ and φ times the normal derivative of U_D. Both vanish since U_D=0 and q_D=0 on this patch. Hence (Δ+k²)w=0 distributionally in the whole ball.

Interior elliptic regularity makes w smooth. The function w(x)exp(ks) is harmonic in the extra real variable s together with x, and hence real analytic; thus w is real analytic. It vanishes on the nonempty open material side, so it vanishes throughout a smaller connected ball. Consequently U_D vanishes on a nonempty open subset of its connected exterior G_D; analyticity and continuation imply U_D≡0 on G_D. But in the far region U_D=p+s_D with |p|=1 and s_D=O(1/|x|), which precludes this. The contradiction proves the density assertion.

This proof used the actual physical U_D, not a potentially singular value of Ũ_B. It applies unchanged to a patch containing c if c∈M. Define L_d=c+R d. A two-dimensional embedded smooth surface has no nonempty relatively open patch contained in a line; its coordinate parametrization has rank two. Thus M∩L_d is closed with empty relative interior. Both {q_D≠0} and M\L_d are relatively open dense sets, so

    P={x∈M:q_D(x)≠0 and x∉L_d}                              (19)

is relatively open and dense in all of M. In particular P is nonempty, every point of P differs from c, and no claim is made that q_D is nonzero everywhere.

## 5. Every point of P supplies the precise common germ

Fix x_0∈P. Shrink its wall neighborhood so that it avoids the axis and c and has q_D≠0. Let X(x)=d×(x-c), the infinitesimal rotation about L_d. Axisymmetry of Ũ_B and (18) imply on this neighborhood

    0=XŨ_B=q_D X·ν,
    hence X·ν=0.                                           (20)

Thus X is a nonzero smooth tangent field on this wall neighborhood. Its local intrinsic integral curves agree with ambient rotations by ODE uniqueness, for the short times for which they remain in the neighborhood. Global rotational symmetry of D is unnecessary.

Use dimensionless cylindrical coordinates (ρ,z,φ) centered at c, with axial coordinate z=k(x-c)·d and ρ=k times the distance from L_d. At x_0, ρ>0. The ambient rotation field is the nonzero φ-direction. Since it lies in the tangent plane of M, φ restricted to M has nonzero differential. Therefore a local level set φ=φ_0 cuts M transversely in a regular smooth meridian arc through x_0. This step uses neither a spherical parametrization of M nor a radius graph.

On that half-plane define u(ρ,z)=exp(−ik d·c)Ũ_B(x). It is complex real analytic, and u=W_A(t,μ), where t=√(ρ²+z²)>0 and μ=z/t. Equation (18) and (20) show that at x_0 its meridian gradient equals a nonzero complex scalar α times a nonzero real meridian normal vector: explicitly the dimensionless gradient has scalar exp(−ik d·c)q_D/k. Choose a constant phase θ with exp(−iθ)α positive real. Then

    f(ρ,z)=Re(exp(−iθ)u(ρ,z))

is real analytic and has nonzero gradient at x_0. The real analytic implicit function theorem makes {f=0} a regular analytic curve near x_0. The smooth meridian wall arc is contained in this curve, because u=0 on the wall. Both are regular one-dimensional curves. Project onto a coordinate having nonzero derivative along their common tangent at x_0; both curves are locally graphs over intervals in that coordinate, and the uniqueness in the implicit function theorem forces the smooth graph to equal the analytic graph on a smaller interval. Thus this actual wall arc is a relatively open analytic subarc. No claim about global analyticity of M has been made.

Parametrize it real analytically by s near 0, with nonzero velocity and x(0)=x_0. The coordinate map

    (ρ,z)↦(t,μ)=(√(ρ²+z²),z/√(ρ²+z²))

has Jacobian ρ/t²≠0. Its image along the arc is therefore a nonconstant real analytic curve (t(s),μ(s)); it extends holomorphically to a small complex s-disk, with t remaining nonzero. For real s, both W_A and W_A^sharp vanish along it, by u=0 and the real-conjugation property (4). The one-variable identity theorem gives both vanishing identities on the complex disk. This is exactly the nonconstant common germ in P2, with

    t(0)=k|x_0-c|>0.

No assumption that μ is a parameter, t is a single-valued function of μ, or a radial zero is simple enters this construction. Apply P2 to obtain

    |x_0-c|=a for every x_0∈P.                              (21)

## 6. Dense wall conclusion, full sphere, and full material

The distance function is continuous and P is dense in M. Equation (21) therefore implies

    M⊂S_a(c)={x:|x-c|=a}.                                  (22)

If c were on M, take a sequence from P approaching c. Equation (21) would give a=0, contrary to a>0. This excludes the center-on-wall case as a consequence, without ever taking a trace of Ũ_B at c.

The nonempty full boundary M is a compact embedded smooth two-manifold without boundary. Differentiating (22) gives T_xM⊂T_xS_a(c). Both tangent spaces have dimension two, so the derivative of the inclusion M→S_a(c) is an isomorphism at every point. The inverse function theorem makes its image open in the sphere; compactness makes the image closed. It is nonempty, and S_a(c) is connected, hence

    ∂D=M=S_a(c).                                           (23)

Finally D is open and disjoint from its boundary. The two connected components of R³\S_a(c) are B_a(c) and {x:|x-c|>a}. On each component, D has no relative boundary, so its intersection with that component is both open and closed and is therefore either empty or the entire component. Boundedness excludes the unbounded component; nonemptiness forces the bounded component to be included. Thus D=B_a(c). In particular equality also forces c∈D after the conclusion, rather than assuming it beforehand.

## 7. Dependencies, limitations and reproduction

The only nonlocal carrying mathematics is the exact supplied C138 §§1–9 and the stated C059 response material; the preceding reconstruction exposes the entire interface and its range. Basic holomorphic and subharmonic theory, smooth implicit functions, distributional Green identities, constant-coefficient elliptic regularity and outgoing spherical-harmonic uniqueness are used in the precise forms spelled out here and in DEPENDENCIES.md. No external research-paper theorem or novelty assertion is an omitted premise.

The author audit found no first unsupported mathematical implication in this connected proof. That is an author finding, not an independent verdict. The first open validation arrow at freeze is: this exact full B_all packet, together with its carrying predecessor texts, receives the coordinator-dispatched independent native review. No verified blueprint, general N/X/CB conclusion, center removability assertion, numerical certificate or formal proof is claimed.

To reproduce, compare source bytes to SOURCE_CHECK_001.json; read §§1–2 against complete C138 §§1–9 and C059 §§1–2,6; then check §§3–6 for the arbitrary-position physical closure. The coordinator must provide the full predecessor texts inline in the independent review request. File hashes identify the object under review and are not mathematical evidence by themselves.

# theorem B_all

## statement

For every k>0, d∈S², a>0 and c∈R³, and every nonempty bounded path-connected open material D whose full boundary is compact, embedded, one-sided C∞ and connected and whose own exterior R³\closure(D) is connected, consider ordinary three-dimensional sound-soft scattering with the same coefficient-one incident plane p(x)=exp(ik d·x). Equality of the complete complex far-field patterns of D and B_a(c) on S² at this one k and d implies D=B_a(c). No relative-position or center-location assumption is imposed; all original physical conditions of the stipulated CB class remain in force. The competitor is an arbitrary member of that class, not an a priori ball. No general N/X/CB assertion is made.

The original complete fixed input is included verbatim below for exact task binding; operational historical text is not executed by this author proof.

````text
# C139 — 球对任意合法 CB 竞争障碍的单入射可识别性

状态 PREPARED。固定任务发布不启动本机。用户把启动语派发给本地执行端后，授权执行一次 C139；不恢复 C138 或 Pharos，不自动开启 C140。

## 1. 唯一目标与范围

一般 CB 唯一性仍是终极目标。本轮只补足和核验 C138 已有机制可能支持的更广范围：

    对任意 k>0、d∈S²、a>0、c∈R³，及任意合法光滑 CB 障碍 D，
    F_D(·;d,k)=F_{B_a(c)}(·;d,k)  =>  D=B_a(c)。        (B_all)

D 非空有界、材料路径连通；完整边界紧致、嵌入、单侧 C∞ 且连通；自身外域 G_D=R³\closure(D) 连通。保留原仓库其余物理条件。入射始终是系数一的 p(x)=exp(ik d·x)，只用这一频率、这一方向的完整复远场。

不假设 c∈D；允许 c 在材料内、流体内或原边界上。不假设 D 与球嵌套、相交、分离或接触中的任何一种关系；不假设 D 球形、解析、凸、星形、近球、无共振或简单谱。只要求竞争者属于上述原 CB 类。

成功得到的是“其中一件原障碍为球时，对全部 CB 竞争者的唯一性”，不是两件任意非球形障碍的一般 CB 唯一性。不得用“球类可识别”模糊成竞争者也预先被假设为球。

## 2. 固定前件与准确接受状态

仓库：ddd99-debug/single-far-field-root。
C138 数学固定提交：da9c4f9a6f8d3da072ef7416aa756a0926451809。
前缀 R138：

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/

读取 R138/PROOF_PACKET_002.md、DEPENDENCIES_PACKET_002.md、ACCEPTANCE.json、review_002/ACTUAL_RESPONSE.json；请求/返回/文件绑定从同目录及父级 MANIFEST.json 恢复。实际接受范围仍是旧 T_sph（c∈D 且 closure(D) 严格在球内），不得先修改旧接受记录以包含 B_all。

本轮承重前件是完整证明中 §§1–9 已经给出的球场去中心延拓与共同零曲线半径律，不是旧 T_sph 最后一句结论。须核实这些中间结论本身只要求初始实半径 b>0，并不使用 b<A 或 c∈D。§§10–11 的物理入口需要按本轮新几何重新证明。

新非作者验证工作区必须实际获得所用 C138 正文和依赖，登记 SHA-256、原 commit/path 和本地路径。不要重复 C138 第二审查中“历史文件不在工作区却声称认证历史哈希”的潜在歧义。C059 的历史元数据不与数学复核混算；如直接继承其公式，按 C138 的来源绑定取得原文；若将公式自含重建，明确记录。

CANDIDATE.md 是网页側提出的待核候选证明及来源表，不是新接受事实。发现缺口就修正或保留准确断点，不以任务要求为理由采信结论。C138 末尾复制的旧四小时启动文字仅是历史任务绑定，不作为本轮指令执行。

## 3. 要完成的证明链

按候选稿完整核实以下四步，可以选更短的正确实现：

1. 同远场 => U_D=U_B~ 在 G_D\{c}。先证明三维连通开集去一个点仍路径连通；区分实际场 U_D 与球场的数学延拓 U_B~。不要求球心奇点可去，不穿过 D 延拓 U_D。
2. 对每个离轴、非中心且实际 q_D≠0 的壁点，从球场局部旋转不变性得到旋转场切于壁面；经正规子午弧、实解析隐函数和复化，产生 W_A、W_A^sharp 的非恒定共同零曲线 germ。
3. C138 的正实半径律使上述每个点满足 |x-c|=a。通过正规点稠密和连续性推广到整张边界，特别处理 c∈∂D 与 q_D 的临界零点。
4. 从 ∂D⊂S_a(c) 推出 ∂D=S_a(c)，再由非空、有界、单侧完整边界得到 D=B_a(c)。不能从“存在一个球面壁片”直接跳到整壁相等。

本轮不要求先全局证明 D 轴对称；局部旋转切向已够用。不得在球心不属于材料时直接沿用旧“G_D 内处处是球场定义域”说法。不能将非恒定参数误当作 μ 必须是参数、t 必须是 μ 的单值函数。

## 4. 独立核验重点

冻结一份完整新陈述、连贯证明与依赖后，通过现有真实 Rethlas 原生独立上下文提交完整对象。仅一个提交在途。审查至少重建：

- 去点外域连通及唯一延拓的精确域；c 在三种位置时均合法；
- 球场相等给出的外侧迹和法向是否足够，是否偷用了材料内物理延拓；
- q_D 非零点稠密的局部零延拓证明；离轴正规点仍稠密；
- 局部旋转流/横截子午弧/解析零弧/全纯 germ 的每一接口；
- C138 §§3–9 的正半径律无嵌套前提，保留中心端点、无限全局分支及完整模态；
- 稠密点结论到整壁，以及开闭性到整个球和整个材料的末步。

可复用未变的前件，不为每个小引理安排两份整包冷审；但不能只让审查者看旧 correct 标签。记录作者稿接触情况，不称操作系统级盲审。若发现 C138 承重引理中的疑点，冻结最小问题与证据，C139 记 CHECKPOINT；没有授权撤销或改写旧事实图。

有完整修订可针对真实问题再提交；拒绝、修复前版本和最终绑定均保留。correct 只对应实际冻结版本，未返回记 pending/interrupted；不把无回执当数学错误。RETHLAS_VERIFIED、Lean、人工终审及 root 最终裁决分开记录。

## 5. 角色、时限与本机工具

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖分工读取。一个主作者及一个独立原生验证者为主，最多三个同时活动模型角色，包含协调器、helper、verifier 和 Horizon。最多一个原生验证请求在途。不启动 Pharos。

这是短程范围闭合，不另开非球形场探索。上限90分钟，从首次本地处理本启动授权（含准备、阅读和上传）起登记唯一T0，T_stop=T0+5400秒。约30–35分钟汇总准确证明接口，成熟整稿即送审；不等待统一时点。约60分钟优先冻结修订和交付，到点停止全部模型研究与审查。完成可提前收束，不以时间、额度或fact_id数量为目标。

先核对 C139 和本机活动状态：同轮 active 沿用已有T0，已结束不重启，有后继不回退，其他任务冲突先报告。使用现有已授权账号/后端，不购额、不自动溢出付费API、不升级重装。

本机已有 Archon Horizon。若非形式证明已完成且语义冻结，可以在现有权限允许和剩余时限内调用；本轮不把库开发或完整复分析形式化设为门槛。形式化去点连通等辅助引理不等于整个球可识别性已形式化。保存构建/公理审计，不使用 sorry/admit 或目标等价黑箱；权限不允许就记录，不绕过。

## 6. 定向历史比较与完成后的决策

在不拖延数学闭合的前提下做一次有界的原始文献/旧库对照（建议不超过15分钟，计入本轮时限）。比较准确量词：单个固定实频率与方向、完整复远场、三维声软、参考障碍为球但竞争者任意CB。球半径恢复、竞争者先验为球、共振区小频率、多次照射、仅模数据的特殊结果不能自动视为同一命题。取得原始定理全文才声称覆盖；访问不到则标未核实，不从未搜到推断世界首次。不把文献新颖性作为数学正确性的前提。

若 B_all 完成，在 NEXT_DECISION.md 只做后续评估：哪些步骤特属于球（单点外的全局延拓、轴对称、两相位增长律、正半径分类），哪个非球形子类可能有一个可明确检查的替代接口。最多选一个有依据的下一命题，并列首个未证箭头；没有依据则写明，不编造“直接推广”。本轮不启动这些推导、不自动C140。

用户后续贴回新结果时，网页协调者默认读取评估并给下一轮任务，无需用户重复“制定下一轮”；这不是无限本地续跑、恢复旧Goal或跨轮额度授权。

## 7. 交付、上传和停止

成果先保存为一个完整可复核对象：STATEMENT.md、PROOF.md、DEPENDENCIES.md、REVIEW_REQUEST/RESPONSE与绑定、RESULT.md、SCOPE_DELTA.md、NEXT_DECISION.md、STATE_DELTA.json、DEPENDENCY_GRAPH.mmd。旧C138正文只按固定链接复用；给验证者的本地副本登记来源。SCOPE_DELTA逐项对照去掉的两项几何前提及仍保留的CB条件。

沿 Rethlas continuation_138 接续到 continuation_139 的新activation，写独立 author/* 分支。成熟数学交付与终场均增量上传私有 GitHub，固定 commit/path 并逐路径回读，生成全对象索引及 SHA-256。回复必须给完整证明、范围、真实验证与回读链接，不仅本机路径。不把归档成功当数学验收。网页任务单独 root/* 分支，不改旧归档、main、C064、原分叉、canonical/control、PR91。

启动时准备不依赖剩余额度的保存/停止/最小归档流程。到点、用户停止或更早真实硬限额时，停止本轮所有模型活动与待返请求；记录取消可见性。旧Goal只读确认paused，旧定时任务暂停或不存在均不重建。停止与上传独立处理，失败单独记录。截止后只允许非模型工具处理已有字节，不继续模型写总结，不自动C140。

本轮最高完成标准：完整 B_all 新范围证明获得准确绑定的独立原生 correct，并已固定归档。若只有范围草图、条件性推论或证据未返，准确CHECKPOINT，不扩大旧C138接受范围。

````

## proof

Assume the far fields are equal. Section 3 compares the actual competitor field with the ball's mathematical continuation precisely on the connected punctured own exterior. Section 4 supplies a dense set of actual nonzero-Neumann off-axis wall points. At every such point Section 5 supplies the nonconstant common holomorphic germ, and the fully scoped positive-radius law of Sections 1–2 forces its radius to be a. Section 6 extends that conclusion to the entire boundary and then to the entire material, obtaining D=B_a(c). All k,d,a,c,D above were arbitrary. This completes the author candidate for B_all, pending the independent review of the exact frozen packet.

## Primary complex analysis: precise used statements and applicability

Demailly, *Complex Analytic and Differential Geometry*, version
2012-06-21, Chapter II, Theorem 5.9: in a complex space whose global
holomorphic functions separate points, each compact analytic subset
is finite. Lemma 8.1(a): a finite holomorphic map (proper, with finite
fibers) \(X\to Y\) satisfies \(\dim_\mathbb C X\le\dim_\mathbb C Y\).
The fixed side-boundary construction is the proof of Proposition 8.2.
Here the fiber space is an open ball in \(\mathbb C^2\), so its coordinate
functions separate points; the common-zero sets are analytic there.
Properness is proved directly using the fixed nonzero side-boundary
margin. No fixed-map semicontinuity statement is mistaken for an
infinite-dimensional parameter theorem. The exact saved passages
(extraction lines 5555–5618 and 6222–6292) follow.

and the proof is complete.                                                                     

   As a consequence of these general results, it is not difficult to show that a com-
plex space always admits a (locally finite) stratification such that the strata are smooth
manifolds.
104                            Chapter II. Coherent Sheaves and Analytic Spaces

(5.6) Proposition. Let X be a complex space. Then there is a locally stationary in-
creasing sequence of analytic subsets Yk ⊂ X, k ∈ N, such that Y0 is a discrete set and
such that Yk r Yk−1 is a smooth k-dimensional complex manifold for k ⩾ 1. Such a
sequence is called a stratification of X, and the sets Yk r Yk−1 are called the strata (the
strata may of course be empty for some indices k < dim X).
Proof. Let F be the family of irreducible analytic subsets Z ⊂ X which can be obtained
through a finite sequence of steps of the following types:

a) Z is an irreducible component of X ;
                                                      ′
b) Z is an irreducible component of the singular set Zsing of some member Z ′ ∈ F ;
c) Z is an irreducible component of some finite intersection of sets Zj ∈ F.

    Since X has locally finite dimension and since steps b) or c) decrease the dimension of
our sets Z, it is clear that F is a locally finite family of analytic sets
                                                                       S in X. Let Yk be the
union of all sets Z ∈ F of dimension ⩽ k. It is easily seen that Yk = X and that the
irreducible components of (Yk )sing are contained in Yk−1 (these components are either
intersections of components Zj ⊂ Yk or parts of the singular set of some component
Z ⊂ Yk , so there are in either case obtained by step b) or c) above). Hence Yk r Yk−1
is a smooth manifold and it is of course k-dimensional, because the components of Yk of
dimension < k are also contained in Yk−1 by definition.

(5.7) Theorem. Let X be an irreducible complex space. Then every non constant
holomorphic function f on X defines an open map f : X −→ C.
Proof. We show that the image f (Ω) of any neighborhood Ω of x ∈ X contains a neigh-
borhood of f (x). Let (Xl , x) be an irreducible component of the germ (X, x) (embedded
in Cn ) and ∆ = ∆′ × ∆′′ ⊂ Ω a polydisk such that the projection π : Xl ∩ ∆ −→ ∆′ is a
ramified covering. The function f is non constant on the dense open manifold Xreg , so
we may select a complex line L ⊂ ∆′ through 0, not contained in the ramification locus
of π, such that f is non constant on the one dimensional germ π −1 (L). Therefore we can
find a germ of curve
                                (C, 0) ∋ t 7−→ γ(t) ∈ (X, x)
such that f ◦ γ is non constant. This implies that the image of every neighborhood of
0 ∈ C by f ◦ γ already contains a neighborhood of f (x).                           

(5.8) Corollary. If X is a compact irreducible analytic space, then every holomorphic
function f ∈ O(X) is constant.

   In fact, if f ∈ O(X) was non constant, f (X) would be compact and also open in C
by Th. 5.7, a contradiction. This result implies immediately the following consequence.

(5.9) Theorem. Let X be a complex space such that the global holomorphic functions
in O(X) separate the points of X. Then every compact analytic subset A of X is finite.
Proof. A has a finite number of irreducible components Aλ which are also compact.
Every function f ∈ O(X) is constant on Aλ , so Aλ must be reduced to a single point. 
               § 6. Analytic Cycles and Meromorphic Functions                            105

§ 5.2. Coherent Sheaves over Complex Spaces
    Let X be a complex space and OX its structure sheaf. Locally, X can be identified
to an analytic set A in an open set Ω ⊂ Cn , and we have OX = OΩ /IA . Thus OX
is coherent over the sheaf of rings OΩ . It follows immediately that OX is coherent over
itself. Let S be a OX -module. If S̃ denotes the extension of S↾A to Ω obtained by setting
S̃x = 0 for x ∈ Ω r A, then S̃ is a OΩ -module, and it is easily seen that S↾A is coherent
over OX↾A if and only if S̃ is coherent over OΩ . If Y is an analytic subset of X, then Y
is locally given by an analytic subset B of A and the sheaf of ideals of Y in OX is the
quotient IY = IB /IA ; hence IY is coherent. Let us mention the following important
map is always coherent ([Grauert 1960], see 9.?.1). Hence ÕX = π⋆ OY is a coherent sheaf
over OX .



§ 8. Holomorphic Mappings and Extension Theorems
§ 8.1. Rank of a Holomorphic Mapping
   Our goal here is to introduce the general concept of the rank of a holomorphic map
and to relate the rank to the dimension of the fibers. As in the smooth case, the rank is
shown to satisfy semi-continuity properties.

(8.1) Lemma. Let F : X −→ Y be a holomorphic map from a complex space X to a
complex space Y .
a) If F is finite, i.e. proper with finite fibers, then dim X ⩽ dim Y .
b) If F is finite and surjective, then dim X = dim Y .

Proof. a) Let x ∈ X, (Xj , x) an irreducible component and m = dim(Xj , x).           S If−1(Yk , y)
are the irreducible components of Y at y = F (x), then (Xj , x) is contained in F (Yk ),
hence (Xj , x) is contained in one of the sets F −1 (Yk ). If p = dim(Yk , y), there is a ramified
covering π from some neighborhood of y in Yk onto a polydisk in ∆′ ⊂ Cp . Replacing
X by some neighborhood of x in Xj and F by the finite map π ◦ F↾Xj : Xj −→ ∆′ , we
may suppose that Y = ∆′ and that X is irreducible, dim X = m. Let r = rank dFx0
be the maximum of the rank of the differential of F on Xreg . Then r ⩽ min{m, p} and
the rank of dF is constant equal to r on a neighborhood U of x0 . The constant rank
theorem implies that the fibers F −1 (y) ∩ U are (m − r)-dimensional submanifolds, hence
m − r = 0 and m = r ⩽ p.

b) We only have to show that dim X ⩾ dim Y . Fix a regular point y ∈ Y of maximal
dimension. By taking the restriction F : F −1 (U ) −→ U to a small neighborhood U of y,
we may assume that Y is an open subset of Cp . If dim X < dim Y , then X is a union
of analytic manifolds of dimension < dim Y and Sard’s theorem implies that F (X) has
zero Lebesgue measure in Y , a contradiction.                                        

(8.2) Proposition.  For any holomorphic map F : X −→ Y , the fiber dimension
dim F −1 (F (x)), x is an upper semi-continuous function of x.

Proof. Without loss of generality, we may suppose that X is an analytic set in Ω ⊂ Cn ,
that F (X) is contained in a small neighborhood of F (x) in Y which is embedded in CN ,
              § 8. Holomorphic Mappings and Extension Theorems                             117

and that x = 0, F (x) = 0. Set A = F −1 (0) and s = dim(A, 0). We can find a linear form
ξ1 on Cn such that dim(A ∩ ξ1−1 (0), 0) = s − 1 ; in fact we need only select a point xj 6= 0
on each irreducible component (Aj , 0) of (A, 0) and take ξ1 (xj ) 6= 0. By induction, we
can find linearly independent forms ξ1 , . . . , ξs on Cn such that
                                                               
                         dim A ∩ ξ1−1 (0) ∩ . . . ∩ ξj−1 (0), 0 = s − j

for all j = 1, . . . , s ; in particular 0 is an isolated point in the intersection when j = s.
After a change of coordinates, we may suppose that ξj (z) = zj . Fix r ′′ so small that
           ′′                                                                  ′′
the ball B ⊂ Cn−s of center 0 and radius r ′′ satisfies A ∩ ({0} × B ) = {0}. Then
A is disjoint from the compact set {0} × ∂B ′′ , so there exists a small ball B ′ ⊂ Cs
                                    ′
of center 0 such that A ∩ (B × ∂B ′′ ) = ∅, i.e. F does not vanish on the compact set
              ′
K = X ∩ (B × ∂B ′′ ). Set ε = minK |F |. Then for |y| < ε the fiber F −1 (y) does not
            ′
intersect B × ∂B ′′ . This implies that the projection map π : F −1 (y) ∩ (B ′ × B ′′ ) −→ B ′
is proper. The fibers of π are then compact analytic subsets of B ′′ , so they are finite
by 5.9. Lemma 8.1 a) implies

          dim F −1 (y) ∩ (B ′ × B ′′ ) ⩽ dim B ′ = s = dim(A, 0) = dim(F −1 (0), 0).         


   Let X be a pure dimensional complex space and F : X −→ Y a holomorphic map.
For any point x ∈ X, we define the rank of F at x by
                                                                
(8.3)                   ρF (x) = dim(X, x) − dim F −1 (F (x)), x .

By the above proposition, ρF is a lower semi-continuous function on X. In particular,
if ρF is maximum at some point x0 , it must be constant in a neighborhood of x0 . The

## Hadamard division source: exact context and Lemma 2.1

Maciej P. Denkowski, *A c-holomorphic effective Nullstellensatz with
parameter*, arXiv:1406.5310v1 (2014), Lemma 2.1.
Its original parameter space is locally compact and first countable.
We use the elementary integral proof, reproduced internally on fixed
convex radial stadiums, not its parameter theorem or a substitution of
the infinite-dimensional shape ball into those parameter assumptions.
Exact extracted lines 1–90 and 225–268 follow.

                                            A C-HOLOMORPHIC EFFECTIVE NULLSTELLENSATZ
                                                        WITH PARAMETER

                                                                       MACIEJ P. DENKOWSKI

                                                 Abstract. We prove a local Nullstellensatz with parameter for a con-
arXiv:1406.5310v1 [math.CV] 20 Jun 2014




                                                 tinuous family of c-holomorphic functions with an eﬀective exponent
                                                 independent of the parameter: the local degree of the cycle of zeroes of
                                                 the central section section. We assume that this central section deﬁnes
                                                 a proper intersection and we show that we can omit this assumption in
                                                 case of isolated zeroes.




                                                                         1. Introduction
                                             The idea of writing this note comes from an observation made in our
                                          recent paper on the Lojasiewicz inequality with parameter [D3]. Using
                                          the methods of [PT] that led to the c-holomorphic eﬀective Nullstellensatz
                                          presented in [D2] and some intersection theory results introduced in [T], we
                                          obtain an eﬀective Nullstellensatz for a continuous family of c-holomorphic
                                          functions.
                                             We shall brieﬂy recall the notion of c-holomorphic functions introduced
                                          by Remmert in [R] (see also [Wh]). These are complex continuous func-
                                          tions deﬁned on an analytic set (or more generally, analytic space) A that
                                          are holomorphic at its regular points RegA. We denote by Oc (A) their ring
                                          for a ﬁxed A. They have similar properties to those of holomorphic func-
                                          tions. Nevertheless, they form a larger class and do not allow the use of
                                          methods based on diﬀerentiability. Their main feature is the fact that they
                                          are characterized among all the continuous functions A → C by the ana-
                                          lycity of their graphs (see [Wh]) which makes geometric methods appliable.
                                          Some eﬀective results obtained for this class of functions from the geometric
                                          point of view are presented in [D1]–[D3]. In particular, we have an identity
                                          principle on irreducible sets and a Nullstellensatz — see [D2].
                                             Throughout the paper we are working with a topological, locally compact
                                          space T that in addition is 1st countable. We ﬁx also a pure k-dimensional
                                          analytic subset A of an open set Ω ⊂ Cm with 0 ∈ A and consider a
                                          continuous function f = f (t, x) : T × A → Cn . We will use the nota-
                                          tion ft (x) = f (t, x) and ft = (ft,1 , . . . , ft,n ). We assume that each ft is
                                          c-holomorphic. Of course, this happens to be true iﬀ all the components
                                          ft,j ∈ Oc (A).

                                            Date: June 3rd 2014.
                                            1991 Mathematics Subject Classiﬁcation. 32B15, 32C25, 14Q20.
                                            Key words and phrases. Nullstellensatz, c-holomorphic functions.
                                                                                    1
2                               MACIEJ P. DENKOWSKI

  Let It (U) ⊂ Oc (A∩U) denote the ideal generated by ft,1 , . . . , ftn restricted
to U ∩ A 6= ∅ where U is an open set.
  If a mapping h ∈ Oc (A, Cn ) deﬁnes a proper intersection, i.e. h−1 (0)
(which corresponds to the interesection of the graph Γh with Ω × {0}n ) has
pure dimension k − n (1), then we introduce the cycle of zeroes for h as the
Draper proper intersection cycle ([Dr])
                            Zh := Γh · (Ω × {0}n ).
                                     P
In other words, Zh is a formal sum       αj Sj where {Sj } is the locally ﬁnite
family of the irreducible components of h−1 (0) and αj = i(Γh · (Ω × {0}); Sj )
denotes the Draper intersection multiplicity along Sj (cf. [Dr] and [Ch]).
We deﬁne theP local degree (or Lelong number) of Zh at a point a usually as
dega Zh :=     αj dega Sj with the convention that dega Sj = 0 if a ∈ / Sj .
   Note that Γh is a pure k-dimensional analytic set and k −n is the minimal
possible dimension for the interesection Γh ∩ (Ω × {0}n ) which means this
interesection is what we call a proper one.
   Now we are ready to state our main result:
Theorem 1.1. Let T, A, f be as above. Assume moreover that ft (0) = 0
for any t, and that ft−1  0
                            (0) has pure dimension k − n. Then there is a
neighbourhood T0 × U of (t0 , 0) ∈ T × A such that
    (1) for all t ∈ T0 , the sets ft−1 (0) have pure dimension k − n, too;
    (2) for all t ∈ T0 , for any g ∈ Oc (A ∩ U) vanishing on ft−1 (0) ∩ U,
        g δ ∈ It (U) where δ = deg0 Zft0 is independent of t ∈ T0 ;
    (3) if g : T0 × (A ∩ U) → C is continuous and such that each gt ∈
        Oc (A∩U) vanishes on ft−1 (0)∩U, then there is a continuous function
        h : T0P× (A ∩ U) → Cn with c-holomorphic t-sections and such that
        g = nj=1 hj fj where δ is as above.
          δ


  This is somehow related to some results of [GGVL]. In the particular
case when dim ft−1
                0
                   (0) = 0, we relax the assumptions in the last Section.
                         2. Proof of the main result
   The proof of Theorem 1.1 will be derived in several steps from some

is continuous.
   Observe that
              p−1 (0) = {(t, ϕt (x), gt (x)) ∈ T0 × P × C | x ∈ A0 }.
The set P ⊂ Ck is a polydisc centred at zero, hence we can write P =
P1 × . . . × Pk = (P1 × . . . × Pn ) × P ′′ . Now, by the assumptions,
          p−1 (0) ∩ (T0 × {0}n × P ′′ × C) = T0 × {0}n × P ′′ × {0},
which implies that aj |T0 ×{0}n ×P ′′ ≡ 0. We have the following parameter
version of the Hadamard Lemma:
Lemma 2.1. Let h = h(t, x, y) : T × D × U → C be a continuous function
where T is a locally compact, 1st countable topological space, D ⊂ Cn is
a convex neighbourhood of the origin and U ⊂ Cr is an open set. If ht ∈
O(D × U) and h|T ×{0}n ×U ≡ 0, then
                            n
                            X
             h(t, x, y) =         xj hj (t, x, y),    (t, x, y) ∈ T × D × U
                            j=1

for some continuous functions hj , holomorphic in (x, y).
Proof. Since h is continuous, then for each t0 and tν → t0 , we see as in
[D3] Lemma 2.5 that htν converge to ht0 locally uniformly. But htese are
                                                                 ∂h
holomorphic functions, hence ∂h tν
                              ∂xj
                                   converge locally uniformly to ∂xtj0 . This
                                                         ∂ht
in turn implies that that the functions h̃j (t, x, y) = ∂x j
                                                             (x, y) are continuous
(and holomorphic in (x, y)).
   Then we proceed as Hadamard: thanks to the convexity of D we can
write
                    Z   Xn
       h(t, x, y) =         xj h̃j (t, sx, y) ds, (t, x, y) ∈ T × D × U.
                      [0,1] j=1
                           R
Therefore, hj (t, x, y) := [0,1] h̃j (t, sx, y) ds are the functions looked for.
Their continuity follows from classical analysis.                             
6                             MACIEJ P. DENKOWSKI

  Applying this Lemma   Pto aj with w = (w1 , . . . , wn , w ′′ ) ∈ P1 ×. . .×Pn ×P ′′
                          n
we obtain aj (t, w) =     i=1 wi aji (t, w) with aji continuous functions with
holomorphic t-sections.
  Finally, (3) follows from the identity p(t, ϕ(t, x), g(t, x)) ≡ 0. This ends
the proof of Theorem 1.1.                                                          

## intuition
Strong analytic smallness constructs the actual original-plane response on a fixed inner complex tube. After removing the known wall, finite projection preserves absence of a common complex hypersurface. The accepted arbitrary-competitor reduction leaves strict inner bodies, excluded by an actual accessible wall or by the original absolute-capacity theorem.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "rg --files -g AGENTS.md -g '*verifier*.md' -g SKILL.md .agents /home/ddd/src/Pharos/agents/contracts /home/ddd/src/Pharos/agents/skills/verify" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/contracts/paper_verifier.md
/home/ddd/src/Pharos/agents/contracts/verifier.md
/home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md
/home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/710f3a7e2925744b.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 710f3a7e2925744b
problem_id: cb-uniqueness-20261010t153933z
author: stage11n
predecessors: [2c98210dc59fde04, edce6d1507222d53, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Gab21-local-factor", "authors": ["Ravil Gabdurakhmanov"], "title": "On the Dirichlet-to-Neumann operator for the Connection Laplacian", "arxiv": "2112.13466v1", "year": 2021, "cited_for": "Propositions 3.2 and 3.4, Corollary 3.5, recursion (3.6)–(3.10); local factorization only, with explicit scalar, zero-order-potential and inward-fluid-normal adaptation in P §5", "source_url": "https://arxiv.org/abs/2112.13466v1", "theorem_id": "Corollary 3.5"}]
---

## statement
# Physical conormal transverse zeros and one complete residual descent

Execution backend: PHAROS. Worker stage11n, 2026-10-22.
One complete gate candidate, independently reconstructed by stage11a from
stage11b round18. The scalar physical construction, complete consumer,
non-spherical observation family and endpoint restriction are one object.
Author status remains unverified until the native verifier accepts.
No unaccepted source manuscript is a predecessor.

## Definitions

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
A legal CB material is a nonempty bounded open subset D of R³ with
path-connected material, connected compact embedded one-sided smooth complete
boundary Γ, and connected own fluid G=R³\closure(D). Put L_k=Δ+k².
Its actual total field U_D=p+s_D solves L_k U_D=0 on G, U_D=0 on Γ, and
s_D is outgoing. The full complex FF4 convention is
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^(-2)).
The material normal n points into G, and g=∂n U_D on Γ.

Let E be another legal CB material with closure(D) compactly contained in E.
Put Σ=∂E, let N point out of E, and set Ω=E\closure(D),
T=U_D|Σ, r=∂N U_D|Σ, M=∫Σ|T|².
Σ is an observation wall for U_D; it is not inserted into that field's
scattering problem. For real smooth normal graphs f on Γ supported in a
fixed open patch P, and σ on the complete Σ, define
K(f,σ)=1/2 ∫Σ |U_(D_f)(x+σ(x)N(x))|² dS_x.
This uses the fixed reference area on Σ.

For a complete legal wall, Λ denotes its full outgoing exterior Dirichlet
to Neumann operator, differentiated from material into its own fluid.
Let v be the outgoing solution on G of
L_k v=-conjugate(T) δΣ, v|Γ=0,
where δΣ is physical surface area as a distribution. Put q=∂n v.
The same-normal jumps are [v]=0 and [∂N v]_(out-in)=-conjugate(T).
Define
EΣ(T)=Re ∫Σ T ΛΣ conjugate(T).


All spatial integrals use Lebesgue volume or induced surface area; angular
integrals on S² use ordinary area of total mass 4π. Fields and Sobolev
spaces are complex unless specified real. The norm on H¹(O) is
[∫O(|u|²+|∇u|²)]^(1/2), and H¹_0(O) is the closure of C∞_c(O).
For integer m≥0, the squared H^m norm is the sum of the squared L²
norms of weak derivatives through order m. H¹_loc up to a smooth wall means H¹ on every bounded
fluid collar including that wall. Actual total fields and homogeneous
outgoing boundary solutions are understood in this class. Surface-source
fields are interpreted distributionally with their stated jumps:
v is locally H¹, while dot v is piecewise H¹ across Σ and may have its
displayed nonzero value jump. Outgoing means
(∂r-ik)s=o(r^(-1)) uniformly in direction at infinity.

For a compact smooth surface S, define H^s(S), s real, by the squared
norm ||u||_(H^s(S))²=Σ_j(1+λ_j(S))^s|u_j|², where λ_j(S) and an area-orthonormal
eigenbasis belong to -Δ_S. The bilinear H^(-1/2),H^(1/2) duality extends
the area integral without conjugation. A conjugated energy test will be
written explicitly. For a normed space V its dual V' consists of
continuous complex-linear functionals, with norm sup_(||v||≤1)|L(v)|.
Every operator norm below is the norm induced by its specified domain
and range. Finite real or complex coefficient vectors have Euclidean
norm; finite-dimensional matrix norms are the corresponding operator
norms. A scalar norm is absolute value. No Frobenius inverse bound is
claimed. For fixed compact wall patches, C^j is the sum of sup norms
of induced covariant derivatives through j; fixed smooth charts give
equivalent norms. C∞_c(P;R) consists of real smooth functions with compact
support in the open patch P. A transverse conormal zero means g(x*)=0
and the real derivative of (Re g,Im g):Γ→R² has rank two at x*.

The homogeneous energy space D^(1,2)(R³) is the completion of
C∞_c(R³) in ||∇u||_2, with its L⁶ representative. A finite complex
measure μ has total variation norm sup Σ_j|μ(E_j)| over finite measurable
partitions; for an L¹ density f this is ∫|f|. Norms denoted L^p use
absolute values and their stated volume or area measures.

Write B_a={x∈R³:|x|<a} and S_a=∂B_a for a>0.
For sufficiently small smooth graphs, D_f and E_σ are the materials
obtained by extending their normal graph maps to compactly supported
ambient diffeomorphisms in fixed disjoint collars. These extensions
agree with x↦x+f(x)n(x) on Γ and x↦x+σ(x)N(x) on Σ.
The resulting materials do not depend on the chosen extension within
this collar isotopy. K'(ρ,η) and K''(ρ,η) denote the first and second
derivatives at t=0 of K(tρ,tη).

For any real ρ∈C∞_c(P) and η∈C∞(Σ), let w be the full homogeneous
outgoing field on G with trace -ρg on Γ and put W=w|Σ. Then
K'(ρ,η)=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).
At joint first stationarity the complete Hessian is
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η², where
Q(ρ)=∫Σ|W|²+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U_D).
All DtN maps act on complete walls, and their natural trace mapping
is H^(1/2)→H^(-1/2).

For the fixed-reference-area objective the adjoint on a deformed
observation wall has physical density conjugate(T_t)/Jsurf_t, where
T_t(x)=U_(D_(tρ))(x+tη(x)N(x)) and Jsurf_t is that graph's area
Jacobian relative to dS_x. Its Eulerian derivative dot v obeys
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),  dot v|Γ=-ρq,
with [dot v]=ηconjugate(T) and
[∂N dot v]_(out-in)=-conjugate(W)-ηconjugate(r).
Here <δΣ,φ>=∫Σφ and <div(aNδΣ),φ>=-∫Σ a∂Nφ
for compactly supported smooth tests φ. The undeformed and differentiated
fields retain their full material sources; in particular extension
of w by zero into D has source
(∂n w)δΓ+div((w|Γ)nδΓ).

## A. Exact physical consumer

Suppose M>0, EΣ(T)≠0, and g has a real-rank-two zero x* in P.
Then either an allowed real smooth first variation decreases K, or both
first-stationarity equations
Re(gq)=0 on P, Re(conjugate(T)r)=0 on all Σ
hold and a real ρ in C∞_c(P) has the actual material-only Hessian
K''(ρ,0)<0. In either case a fixed direction, followed by every sufficiently
small positive parameter, gives
0<K(f,σ)<K(0,0).
The two complete materials remain legal, strictly nested and distinct.

The conormal zero is an actual original-plane boundary zero, not a freely
chosen source. No sign is assumed for the real part of an arbitrary
surface's outgoing DtN. EΣ(T)≠0 is an independent hypothesis here.

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},
ℓ(u)=∫B_R φu, and W_h={u∈V_h:ℓ(u)=0}, with their inherited H¹ norms.
The restriction of a bilinear form to W_h is regarded as an operator
W_h→W_h' in these norms.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s∈φ+W_h satisfy B_s(w_s,t)=0 for all t∈W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
B_s include the full S_Rcut traces of both arguments.
For real s the physical lift is w_s^phys=w_s∘Ts^(-1), with its complete
outgoing extension beyond S_Rcut. Small complex s are used only in the
holomorphic coefficient family J_s,A_s and its fixed-space inverse;
no complex physical obstacle is asserted.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). Here Dunit={z'∈R²:|z'|<1}; all eigenfunctions ψ_j are real and
orthonormal in its physical two-dimensional Lebesgue area, and
0<λ_1<λ_2≤λ_3≤... are counted with multiplicities.
The trace space X=H^(1/2)_(00)(Dunit) is used in this explicit energy
realization: complete C∞_c(Dunit) in the norm
||f||_X²=Σ_j sqrt(λ_j)|∫Dunit fψ_j|²
                +∫R² |ζ| |Fourier(E0 f)(ζ)|² dζ.
E0 is zero extension to R², and the Fourier transform has unitary
normalization (2π)^(-1)∫R² exp(-iζ·z')f(z')dz'.
Let D0 and Λhalf be the continuous maps X→X' obtained by the complex
bilinear extension of, respectively, the two real quadratic energy
forms in this norm. Thus D0=sqrt(-Δ_Dunit) in the full eigenbasis,
and Λhalf is the positive half-space DtN of the zero-extended trace.
An inverse of D0+Λhalf is always the full energy inverse X'→X;
1 and ψ_1 on its right side mean the functionals
f↦∫Dunit f and f↦∫Dunit ψ_1 f. All brackets in the cell formulas are
these bilinear pairings, agreeing with ordinary integrals for functions.
Set
f_in=(D0+Λhalf)^(-1)1, A_in=〈f_in,ψ_1〉>0,
f_out=(D0+Λhalf)^(-1)(2μψ_1), m=-2μ A_in² q*/k³>0,
t_h=h³exp(-μ/h), Aε=m²aε.
For each fixed ε and all sufficiently small h>0 there is a unique small
real s_h=O(h³) satisfying the exact equation Re Z_h(s_h)=t_h²Aε.
Define D_(h,ε)=T_(s_h)(k^(-1)Dhat_h).

This is a legal material with connected genus-zero boundary and connected
own fluid through a positive channel. Its actual field is for the same p.
For every compact K in S_L\{y} and each fixed integer j≥0,
∂n U_(D_(h,ε)) → ∂r Wε in C^j(K), as h→0 with ε fixed.

Here exp_y denotes the Riemannian exponential map of S_L and a^sharp
is the metric-dual tangent vector to the covector a.
Choose an oriented orthonormal tangent frame (e1,e2) at y with
e1=a^sharp/|a|. The limiting conormal has two distinct transverse zeros
x_(ε,±)=exp_y(ε(±e2+o(1))) as ε→0. Its real Jacobian determinants in
these coordinates are |B|² ε^(-1)(∓3|a|+o(1)).
For the already fixed small ε, the actual finite-h conormal has a transverse
zero near each of these for all sufficiently small positive h. Their
patches can be chosen at distance >ε/4 from the whole mouth and rounding.
This asserts at least these two zeros, not a classification of all zeros.

## C. An independently paid non-spherical observation family

Fix one finite-h body from B. Choose a sphere S_ℛ sufficiently large that
|s_D|≤1/2 there. Set T0=U_D|S_ℛ and M0=∫S_ℛ|T0|²>0.
For all sufficiently small nonzero real δ, the full radial surfaces
Σδ={(ℛ+δ[(d·ω)²-1/3])ω:ω∈S²},
with bounded materials Eδ={rω:ω∈S², 0≤r<ℛ+δ[(d·ω)²-1/3]},
enclose D strictly, are legal non-spherical walls, and satisfy
E_(Σδ)(U_D|Σδ)<-M0/(2ℛ).
Thus A applies to this complete family. A remains valid for any other
legal enclosing Σ under its explicitly retained energy hypothesis.

## D. Endpoint scope, including accepted reference uniqueness

A gives one finite decrease with positive residual. It gives no lower
bound on the amount of decrease, no uniform inverse or Taylor remainder,
no summable geometric cost, and no convergent root construction.

Accepted fact_id c9b870abbc056ca4 states that for each fixed k>0,
d∈S², radius a0>0 and center c0∈R³ there are σ*>0 and η*>0
such that the material
{c0+rω:ω∈S², 0≤r<a0+F(ω)}
has singleton full same-p CB fiber among all legal competitors whenever
F is real on S², holomorphic on an open neighborhood in
Q={ω∈C³:ω·ω=1} of the closure of
Q_(σ*)={ω∈Q:|Im ω|<σ*},
and sup_(closure Q_(σ*))|F|<η*. The complex dot product here is bilinear;
vector absolute values use the Hermitian norm. Singleton fiber means
that equality of all complex FF4 values for the fixed coefficient-one
p forces equality of the two materials. We use a0=ℛ,c0=0.
This is a strong analytic norm, not the C∞ shape topology.

The polynomial Fδ(ω)=δ[(d·ω)²-1/3] is entire on that complex quadric and
satisfies sup|Fδ|≤|δ|(4/3+2σ*²). Hence δ in C can additionally be chosen
to place Eδ in this accepted neighborhood. For a fixed such Eδ there is
no distinct legal D compactly contained in Eδ with U_D|Σδ=0: exterior
uniqueness would imply the same full complex FF4 data and the accepted
fact would force D=Eδ. The competitor need not resemble a sphere.

More generally, a proposed convergent descent with legal limit bodies,
positive limiting separation, continuous convergence of the actual
fields at the limiting wall, residual tending to zero, and observation
limit in that covered strong analytic family is impossible. An arbitrary
smooth observation variation need not remain in the strong analytic
family. No claim is made about endpoints outside the accepted range.

On R² with real coordinates (x,y), the separate local diagnostic
functions g=(x²+y²)exp(ix), b=x, q=i b conjugate(g) have
Re(gq)=0 and db=d arg g away from its zero, but nonconstant b and zero
winding index. It is a smooth-function diagnostic only, with no claimed
Helmholtz or original-plane realization. It explains why nonflatness
cannot replace the real-rank-two source hypothesis.

## E. Combined physical conclusion

For every preassigned k>0 and d∈S², the specified construction, with
ε chosen first and h then chosen sufficiently small and strictly
positive, produces a legal actual material for the same unit plane p
whose material conormal has the two transverse zeros in B. For any
one such fixed body, the complete non-spherical observation walls in C
satisfy the independent energy hypothesis in A and have positive residual.
Consequently a fixed real smooth direction and every sufficiently small
positive step give a strict decrease of that full residual, which remains
positive, while both materials remain legal, strictly nested and distinct.
The full physical construction and the one-step consumer are asserted
together; no freely assigned source is a premise of this conclusion.

There is no assertion of an enclosing zero wall, an equal-FF4 pair,
a uniform iteration estimate or a convergent zero-residual construction.
The selected quadrupole family can satisfy the accepted restriction in D,
where a distinct separated exact root is impossible. General smooth
observation motions can leave that family. Endpoints outside the accepted
scope are neither promised nor excluded by this one finite decrease.

## proof
# Complete physical source and descent proof

Execution backend PHAROS. Worker stage11n, 2026-10-22.
One whole gate candidate. The statement is S.md.
The complete independent reconstruction of stage11a is carried internally
in Sections 1–10 below; its immutable original and the b18 original are
preserved separately. Statement-level norms and definitions are those
explicitly specified in this packet's S.md.
Every new assertion below is internal to this one candidate. The n27/n29
and b17/b18 manuscripts are provenance and objects audited, never accepted
predecessors. The native accepted inputs actually used are
2c98210dc59fde04 part 1, edce6d1507222d53 part 1, and
c9b870abbc056ca4 for the endpoint boundary only.

## 1. Fixed outgoing problems, notation, and the scalar cavity complement

We use bilinear forms without conjugation when defining the Schur scalar.
When deriving energy estimates we insert a conjugated test. All matrix
norms that might appear are operator norms; the constructed Schur object
is a scalar, so the rejected multidimensional Frobenius estimate is not
used.

For a sphere of radius Rcut the complete outgoing multiplier in degree l is
λ_l=k(h_l^(1))'(kRcut)/h_l^(1)(kRcut).
The j_l,y_l Wronskian gives nonzero denominators and
Im λ_l=1/(k Rcut² |h_l^(1)(kRcut)|²)>0.
The finite outgoing formula
h_l^(1)(z)=(-i)^(l+1)e^(iz)z^(-1)
 Σ_(j=0)^l (l+j)!/[j!(l-j)!](i/(2z))^j
follows by inserting the finite inverse-power ansatz in the radial ODE.
Its large-l expansion at fixed z, with fixed z derivatives, gives
λ_l=-(l+1)/Rcut+O((l+1)^(-1)).
One can obtain the uniform remainder by factoring the highest inverse
power: the remaining finite sum has coefficients (-iz)^m/m! times
Π_(a=0)^(m-1) 2(l-a)/(2l-a), which approach those of exp(-iz), with
O(1/l) error on fixed complex disks. Cauchy's formula gives the fixed
derivative estimates. The reciprocal outgoing denominators have
factorial decay.

Consequently the outgoing-minus-Laplace DtN is compact
H^(1/2)→H^(-1/2). On ambient H¹(B_Rcut),
Q(u)=∫|∇u|²-〈Λ_Lap u,conjugate(u)〉
controls ||u||_(H¹)²: otherwise a normalized sequence has vanishing
gradient and outer trace, and compact L² convergence makes its limit a
constant with zero trace, a contradiction. Mass and the outgoing
DtN correction are compact forms. Restrictions to closed zero-material
subspaces are therefore Fredholm of index zero. The imaginary energy
identity of a homogeneous outgoing zero-wall field sets every exterior
spherical coefficient to zero. Constant-coefficient unique continuation
then makes the field zero on its connected own fluid. This supplies the
fixed full outgoing inverse at every real k, including possible interior
Dirichlet eigenvalues. It also supplies full, untruncated far-field maps.

For the smoothed one-port material, mδ≤min and |mδ-min|≤δ follow from
concavity and the zero mean of the smoothing variables. Its partial
derivatives are nonnegative, sum to one, and involve only coordinates
within 2δ of the minimum. At separated minima the affine averaging leaves
the minimum unchanged. The cutoff part of Gtube prevents an opening at
the negative pole. In its transition zone the transverse squared distance
in the shell is bounded below independently of h, so it cannot be active.
Only one spherical constraint and the cylindrical constraint can be
simultaneously active. At each of their edges the spherical gradient has
a uniformly nonzero axial component and the cylindrical gradient is
transverse. No positive convex combination can vanish. Thus the complete
rounded zero level is a compact smooth embedded one-sided boundary.

For completeness, the unrounded shell is the product of an interval
with a sphere minus one disk. Angular radial changes in a fixed cap chart
make the cap independent of shell radius. This surface-with-boundary is
a disk. In a two-constraint corner chart the two constraint values are
coordinates. Translation along (1,1) increases both the minimum and its
smoothed version at unit speed. Their zero graphs differ by at most δ;
interpolating the translation to the identity outside the corner collar
is a homeomorphism carrying one material to the other. Thus the rounded
material is connected and its boundary double has genus zero. The cavity,
positive cylindrical passage, and infinite exterior remain connected;
rounding enlarges the fluid by these same attached corner collars.

For |s| small, ||DTs-I||<1/2 and the equation x=y-(Ts(x)-x) is a contraction.
This proves global invertibility of the ambient map, with a smooth inverse.
It moves both the inner wall and its junction coherently and is identity
near S_L. All legality statements therefore hold at each positive h.

The function φ in S.md has L² norm one, is positive in B_R, and solves
-Δφ=k²φ with zero boundary. Its value at zero is its smooth limit
k/sqrt(2πR). The identity
∫B_R(|∇u|²-k²|u|²)=∫B_R φ²|∇(u/φ)|²
for compactly supported smooth u establishes the lower spectral bound by
density. Equality has one-dimensional kernel: applying the identity to
interior cutoffs of a zero-energy minimizer, or equivalently testing its
weak equation against φ times cutoffs of u/φ, gives ∇(u/φ)=0 in every
interior compact set. Connectedness gives a multiple of φ. Compact
H¹_0→L² embedding gives a strict gap on the entire orthogonal complement.

At h=0 the ambient zero-material space is the direct sum of H¹_0(B_R)
and the exterior-of-B_L zero-trace space up to S_Rcut. It is contained in
V_h because the rounded material lies inside the closed shell. Every
H¹-bounded sequence in V_h has a weak limit zero throughout the shell:
compact sets away from the single axis are eventually material, and the
axis has measure zero. Ambient H¹ membership enforces the zero traces
on both limiting spheres. Moment-zero sequences have moment-zero limits.

The restriction of B_0 to W_0 is injective. The cavity block has had its
entire one-dimensional kernel removed; a restricted null vector also pairs
to zero with φ by its eigenfunction identity, so it is a full kernel
vector and vanishes. The exterior block vanishes by outgoing uniqueness.
Fredholm index zero gives an inverse. If the W_h inverse norms were
unbounded, take unit approximate null vectors, pass to the just-described
weak limit, and test against every fixed W_0 vector. The limit is zero.
Testing the approximate equation against the conjugated vector then
contradicts coercivity of Q, since its compact mass and boundary terms
converge to zero. This proves a uniform complementary inverse.
A fixed small complex s ball follows by a form-norm Neumann series.
Only the single complete ground-state direction was removed.

## 2. Exact Schur tuning and the same original load

At s=0, B_0(φ,t)=∫S_R q* t for t in V_h. The trace is supported in an
O(h²)-area cap including its rounded rim. The fixed-sphere trace estimate
H¹→H^(1/2)→L⁴ yields
|B_0(φ,t)|≤C h^(3/2)||t||_(H¹).
The full complementary inverse therefore gives
||w_0-φ||_(H¹)≤C h^(3/2).
Since ℓ(w_0)=1 and B_0(w_0,W_h)=0,
Z_h(0)=B_0(w_0,φ)=B_0(φ,w_0-φ)=O(h³).

Differentiating the fixed-space lift equation is legitimate on the
complex s ball. Both lift derivatives have zero moment, giving the exact
formula Z_h'(s)=B_s'(w_s,w_s). Second derivatives are uniformly bounded.
At zero, replacement of both lifts by φ costs O(h^(3/2)).
For the real radial velocity V_s(x)=Rχ(|x|)x/|x|, expand the derivative
of J_s and A_s. For two Helmholtz fields u,v its volume integrand is the
divergence of
V_s(∇u·∇v-k²uv)-(V_s·∇u)∇v-(V_s·∇v)∇u.
At a zero-Dirichlet cavity wall the flux is
-(V_s·n)∂n u∂n v. Hence
Z_h'(0)=-R q*² |S_R|+O(h^(3/2))=-2k²+O(h^(3/2)).
In particular the real derivative stays away from zero.

Write Re Z_h(s)=Re Z_h(0)+L_h s+R_h(s), with L_h→-2k²,
|R_h(s)|≤Cs² and |R_h'(s)|≤C|s|. For fixed ε, Aε is finite and
t_h² Aε=o(h³). The map
s↦L_h^(-1)(t_h²Aε-Re Z_h(0)-R_h(s))
is invariant and contracting on |s|≤Cε h³ for small h. It gives the exact
real root s_h=O(h³). The derivative remains nonzero on a small fixed
s interval, giving uniqueness there. No second eigenvalue constraint
has been imposed.

Let L_p(t)=〈(∂r-Λ_(S_Rcut))p,t〉 be the actual unit-plane load.
Let v_h in W_h solve B_s(v_h,t)=L_p(t) for all t in W_h.
The physical total field has exactly the decomposition
U_h=α_h w_s^phys+v_h^phys, Z_h α_h=L_p(w_s)=b_h.
Every test t in V_h decomposes as ℓ(t)w_s plus a vector in W_h, so
B_s(w_s,t)=Z_hℓ(t).
After the real change of variables this is the full volume source
-L_k w_s^phys=Z_h (φ/J_s)∘Ts^(-1), supported in Ts(B_R).
The lift is not a homogeneous exterior field throughout the cavity.

Outside all forcing and the material, the lift is outgoing. The
bilinear Wronskian of this lift and p on S_Rcut equals its FF4 far field
at -d, namely 4π f_h(-d), where f_h is its ordinary far field. Therefore
b_h=4π f_h(-d).
Testing the preceding moment identity against conjugate(w_s) uses
ℓ(conjugate(w_s))=1 and yields
Im Z_h=-k∫S²|f_h|².
This is the whole radiation Gram; the coefficient is k in ordinary
normalization, or k/(16π²) in FF4. Thus
Z_h=Re Z_h-ik G_h, G_h=||f_h||_2².
If Z_h vanished, the lift would be homogeneous outgoing on the full
connected fluid with zero wall and unit moment, contradicting uniqueness.

The filled-ball total field V, zero extended inside B_L, is a member of
W_0⊂W_h. Its complementary residual is the outer-cap functional
∫S_L g0 t, because Ts is identity there. Consequently
||v_h^phys-V||_(H¹(B_Rcut))≤C h^(3/2)
and its S_L trace has L¹ norm ≤Ch³. These are absolute estimates on
the complementary field, whose coefficient in U_h is one.

## 3. Relative transmission, all modes, and tuning stability

This section pays the estimate needed before multiplication by α_h.
Use dimensionless z=kx and fix Mcut>4. Cut the exact reference cylinder
at axial distances Mcut h from the two poles. The between-cut length is
l_h=1-2Mcut h. The receiver consists of the terminal stub, the entire rounded
outer junction, and the complete exterior up to S_Rcut. Ts is identity
on the receiver.

For every homogeneous outgoing receiver solution u with arbitrary
admissible disk trace and zero material trace, its sesquilinear form
obeys Re a_out(u,u)≥c||u||_(H¹(receiver))², for small h.
Here is the compactness proof. Reflect through the cut into a cylindrical
strip of length h and cut the extension off in the next strip.
The side Dirichlet condition gives
h^(-2)∫strip|u|²≤C∫strip|∇u|²,
so the extension has a uniform ambient H¹ and gradient bound. The
ambient gradient-plus-outer-trace inequality from §1 controls its norm.
If the receiver estimate failed, normalize a sequence to receiver H¹
norm one. Its extension has a weak limit supported outside B_L with
zero trace on S_L. Away from the limiting mouth point it solves the
homogeneous exterior equation with the full outgoing truncation.
A cutoff deleting a radius-r ball around the point has squared gradient
integral O(r); apply it first to smooth tests, then use density. Thus
the limiting weak equation holds through that point. Outgoing uniqueness
sets the limit to zero. The compact mass and DtN corrections vanish,
contradicting the positive reference energy. This proof estimates actual
receiving solutions, and includes all radiation modes.

For complex |s|≤c0h² the fixed-space lift is holomorphic and
||w_s-φ||_(H¹)≤C(h^(3/2)+|s|)≤Ch^(3/2).
Near an inlet cut, φ=0. Rescale space by h and values by h^(-1).
Transverse Poincare bounds the complete scaled H¹ norm. The pulled-back
coefficients differ from identity by O(h²), and their scaled fixed
derivatives are bounded. Interior and zero-side-wall elliptic estimates
on a smaller strip give an H² bound. Rescaling the trace product gives
|∫cut(A_s∇w_s·ν)conjugate(w_s)|≤C_(Mcut) h³.
No fundamental-mode assumption is made at the inlet.

Take β_h=μ/h-C_* with C_* fixed and sufficiently large. Multiply by the
real weight exp(β_h t) on the cylinder, starting at the inlet, and its
terminal constant exp(β_h l_h) on the entire receiver. Test the
homogeneous equation there with the weight squared times conjugate(w_s).
Every internal conormal term cancels. With u equal to weight times w_s,
the identity-coefficient tube integrand is
|∇u|²-(1+β_h²)|u|².
For complex coefficients the real-part error is at most
Ch²(|∇u|²+(1+β_h²)|u|²).
The first complete transverse Dirichlet eigenvalue gives
(1-Ch²)μ²/h²-(1+Ch²)(1+β_h²)≥c/h.
The remaining axial energy has a positive coefficient. The receiver
contributes at least c exp(2β_h l_h)||w_s||²_(H¹(receiver)).
The inlet flux bounds the right-hand side. Hence, uniformly on this
complex ball,
||w_s||_(H¹(receiver))≤C_(Mcut) h^(3/2)exp(-μ/h),
||Tr_(S_L)w_s||_(L¹)≤C_(Mcut) h³exp(-μ/h)=C_(Mcut) t_h.                 (3.1)
The L¹ bound follows by the receiver extension and the fixed-sphere L⁴
trace inequality. The finite exp(2Mcut μ+C_*) loss is included in C_(Mcut);
there is no exp(δ/h) loss. Every rounded outer piece is inside the
receiver, not discarded from this estimate.

We next identify the nonzero mass at s=0. The positive form D0+Λhalf
on the full energy trace space X is coercive. Its two harmonic extension
energies also show the functionals 1 and ψ_1 are continuous on X.
Their solutions f_in and f_out from S.md therefore exist uniquely.
For the entrance cell (lower half-space joined to the positive tube),
take unit background -t in the lower half-space. The derivative matching
equation for its trace is
-1+Λhalf f_in=-D0 f_in.
The correction is nonnegative: its negative part is an admissible energy
test and would have zero energy. The nonzero forcing and the harmonic
maximum principle make it positive on an interior disk. Thus A_in>0.
For the exit cell (upper half-space joined to the negative tube), prescribe
the growing tube component exp(-μt)ψ_1. The derivative matching equation
is D0 f_out-2μψ_1=-Λhalf f_out. Symmetry gives
∫Dunit f_out=2μ〈f_in,ψ_1〉=2μ A_in.                           (3.2)

The correction w_0-φ, extended through the material by zero and cut off
beyond the fixed outer sphere with a bounded extension, has squared
gradient norm O(h³). Blowing up the inner pole by h and dividing values
by h makes this a bounded D^(1,2)(R³) family with a uniform L⁶ bound.
The boundary spheres become planes, the relative rounding width is
O(h), and the mass coefficient in the scaled equation is h².
The volume source Z_h φ has vanishing scaled local size. The background
φ/h tends to (q*/k)min(t,0). Compact interior tests identify each weak
limit as the entrance problem with this linear part and a finite-energy
correction. The limiting cell is Lipschitz, and zero-extension membership
preserves its zero-wall energy condition; tests compactly inside it and
density suffice, without a uniform estimate at a shrinking rim.
A zero-wall finite-energy harmonic difference is zero by cutoff energy
testing. Thus every subsequence has the same entrance limit.
On a fixed positive tube slice, compact trace convergence and local
elliptic estimates identify the first decaying coefficient, measured
from the inner pole, divided by h as -(q*/k)A_in.

To transport this coefficient, use the complete disk expansion on the
exact cylinder at s=0. For every j,
κ_j=(λ_j/h²-1)^(1/2),
u_j(t)=A_(j,h)exp(-κ_j t)+C_(j,h)exp(κ_j(t-1)).
The endpoint equations are invertible; equivalently their DtN block is
κ_j[[coth(κ_j l_h),-csch(κ_j l_h)],
    [-csch(κ_j l_h),coth(κ_j l_h)]].
These blocks act on the whole energy-weighted trace sequence space.
The inlet bound and (3.1) bound both endpoint sequences. Solving the
two equations shows that the reflected term at the inlet carries a
round-trip exponential and is o(h). Thus the entrance calculation
indeed determines A_(1,h)/h, not merely the sum of incoming and reflected
fundamental coefficients.

For all j≥2 simultaneously, the off-diagonal block after removing the
natural energy weights and dividing by the first exponential is bounded
by C h^(-N)exp[-(sqrt(λ_2)-μ)(1-2Mcut h)/h] for some finite N.
This follows from csch(x)≤Cexp(-x) for x≥1; the remaining supremum of
polynomial κ_j factors times exp[-(κ_j-κ_2)l_h] is bounded for small h.
It is an operator estimate on the entire tail. Reflected exit modes
remain in the complete exit problem. Also κ_1=μ/h+O(h), so
exp(-κ_1)/exp(-μ/h)→1.

Divide the receiver field by h exp(-μ/h), blow up the outer pole by h,
and use (3.1). Its extensions have bounded Dirichlet energy on the
receiving half-space and each fixed tube segment. The far cutoff escapes
to infinity in scaled coordinates. The limiting equation is harmonic,
with zero wall, finite-energy half-space part, and growing tube
component -(q*/k)A_in exp(-μt)ψ_1. All other incoming modes have vanished
by the operator estimate. On a fixed negative slice the remaining
complete trace is in X; its decaying modal extension has finite energy
toward negative infinity. Subtraction of the specified growing term
therefore leaves precisely the finite-energy correction class.
Cutoff energy testing again makes the exit limit unique. It is
-(q*/k)A_in times the full exit-cell solution.

Bounded local H¹ extensions give compact L² trace convergence on each
fixed scaled disk. The actual sphere is a C¹-small graph there. The
part of the rounded cap outside the limiting disk has vanishing scaled
area and a bounded L⁴ trace, so it contributes vanishing L¹ mass.
Restoring physical area h²/k² gives, by (3.2),
t_h^(-1)∫S_L Tr w_0 dS→-(q*/k³)A_in∫f_out=m>0.              (3.3)

The S_L trace is a Banach-valued holomorphic map on |s|≤c0h², bounded in
L¹ by Ct_h. Cauchy's formula gives ||∂s Tr w_s||_1≤Ct_h/h² on the
half-sized ball. The same real root from §2 has |s_h|=O(h³), hence
||Tr w_(s_h)-Tr w_0||_1≤C h t_h.                            (3.4)
Both the mass limit and the total-variation bound survive at that exact
root. This relative bound is the essential interface; a polynomial
absolute error would fail after multiplying by α_h.


## 4. Complete physical coefficients and actual wall convergence

For the filled ball, the full Poisson kernel and its ordinary far field,
in a real orthonormal harmonic basis on the unit sphere, are
P_(Lξ)(rω)=L^(-2)Σ_(l,m) h_l^(1)(kr)/h_l^(1)(kL) Y_lm(ω)Y_lm(ξ),
P_(Lξ)^∞(θ)=(kL²)^(-1)Σ_(l,m) (-i)^(l+1)/h_l^(1)(kL)
                                       Y_lm(θ)Y_lm(ξ).
The first series is smooth with all fixed derivatives on separated
exterior collars; the second converges factorially with all derivatives.
There is no finite angular truncation. Exterior uniqueness gives the
exact Poisson representation for every actual S_L trace.

The trace of the lift is supported in a cap of diameter O(h/k).
Equations (3.1), (3.3), and (3.4), followed by this complete kernel, imply
t_h^(-1)w_h^phys→mP_y on separated collars,
t_h^(-1)f_h→mP_y^∞ in every fixed C^j(S²),
t_h^(-2)G_h→m²J.
A zero J would give zero far field for P_y and hence zero field by its
full outgoing expansion and continuation, contradicting its boundary
distribution δ_y. Thus J>0.

The reciprocity constant can be checked without another physical input.
For the outgoing Dirichlet Green function of B_L, its far field in x is
(4π)^(-1) times the total field in y for the plane exp(-ikθ·y).
Differentiation in the material normal at y gives
4πP_y^∞(-d)=g0(y)=B.
This is a kernel identity, not an extra measured illumination. It follows
also by the full exterior Green representation and its bilinear symmetry.
It is consistent with the FF4 Green/source convention in accepted
fact_id edce6d1507222d53, part 1.

At the exact tuning root the finite scalar equation becomes
(Aε-ik t_h^(-2)G_h)(t_hα_h)=t_h^(-1)b_h.
Its limit is nonzero in the denominator because J>0. Hence
t_hα_h→c=(Aε-ikm²J)^(-1)mB,
mc=B/(aε-ikJ)=zε.
The background, column, load, and Gram are therefore linked as
H=mP_y, b=mB, G=m²J. The incident coefficient stayed one.
In the scalar case the elementary inverse bound is
|(A-ikG)^(-1)|≤1/(kG); no multidimensional Frobenius inequality enters.

Let μ_h be the actual trace U_h|S_L times physical surface measure,
extended by zero off the aperture. It satisfies
sup_h ||μ_h||_TV<∞, μ_h(S_L)→zε,
because |α_h|=O(t_h^(-1)), the lift trace has L¹ size O(t_h),
and the complementary trace has L¹ size O(h³). Its support has diameter
O(h/k) about y. It need not converge in total variation to a Dirac mass.
The exact representation outside S_L is
U_h=V+∫S_L P_ζ dμ_h(ζ).                                    (4.1)

For a compact K⊂S_L\{y}, the true fluid conormal of P_ζ and any fixed
tangential derivative in x are smooth on K times a sufficiently small
cap about y. The same holds after one ζ derivative. Thus (4.1), including
its boundary limit, gives for every fixed j
||∂n U_h-(g0+zε K_y)||_(C^j(K))
 ≤C_(K,j)|μ_h(S_L)-zε|+C_(K,j)(h/k)||μ_h||_TV→0,             (4.2)
where K_y(x)=∂_(r_x)P_y(x) on S_L away from y. This proves the actual
boundary derivative convergence. Convergence on a separated exterior
collar alone has not been used to infer (4.2).

## 5. The local kernel, source regularity, and two scaled zeros

Here is the precise analytic input and its normal convention.
Ravil Gabdurakhmanov, On the Dirichlet-to-Neumann operator for the
Connection Laplacian, arXiv:2112.13466v1 (2021), Propositions 3.2, 3.4,
Corollary 3.5 and equations (3.6)–(3.10), constructs a classical
order-one tangential factor whose boundary symbol gives the DtN symbol.
In the paper's compact smooth Riemannian manifold with boundary and
smooth Euclidean vector bundle with compatible connection, a boundary
normal frame writes the negative connection Laplacian as
D_t²+iF D_t+Q(x,D_x), where t increases into the domain.
Proposition 3.2 constructs a classical tangential A of order one with
-L=(D_t+iF-iA)(D_t+iA) modulo a smoothing operator.
Its leading symbol is -sqrt(g^ij ξ_iξ_j). Proposition 3.4 identifies
the inward-coordinate derivative of the Dirichlet solution with
A at t=0 modulo smoothing; Corollary 3.5 identifies their complete
symbols. The recursion divides each next homogeneous equation by
2sqrt(g^ij ξ_iξ_j). These are the full local assertions used here.
The scalar trivial bundle gives our scalar factor, and the added
zero-order potential enters at order minus one. We use the factorization,
rather than the paper's compact-domain existence conclusion.

The paper calls ν outward in §2, but its equation (3.4) differentiates
the inward coordinate defined in §3.1. We therefore fix the sign directly:
in the half-space t>0 the decaying Fourier solution is exp(-t|ξ|), so
our derivative into the fluid has symbol -|ξ|. This explicit check
resolves the convention and does not import any compact-domain
solvability theorem into exterior scattering.

For additional detail of the adaptation, in fluid normal coordinates
L_k=∂t²+H(t)∂t+Δ_(Γ_t)+k².
Factoring into tangential first-order factors equates the principal
square to |ξ|²; the decaying root is negative. Successive homogeneous
symbol equations determine each next coefficient by division by 2|ξ|.
The potential k² occurs only in the degree-zero residual equation,
hence first changes the degree-minus-one coefficient. A boundary Poisson
parametrix localized in this collar has smoothing errors at the boundary
and compact smooth forcing away from it. The full outgoing inverse
from §1 corrects these errors smoothly up to the wall. Thus it has the
same local symbol for the actual exterior problem, regardless of an
interior eigenvalue or a cavity and positive channel. This also explains
why all lower symbol orders are retained.

The imaginary part of the full exterior DtN has a smooth real symmetric
kernel. Indeed bilinear Green symmetry makes the DtN transpose symmetric.
The outgoing flux form identifies its anti-Hermitian part with the Gram
of the complete Poisson far fields. Those far fields are smooth in the
source boundary point (they are conormals of the smooth actual
plane-wave response by reciprocity) and in the radiation direction.
Taking the two boundary normal derivatives in the Green identity gives
Im K_y(x)=k∫S² P_x^∞(θ)conjugate(P_y^∞(θ))dθ.                (5.1)
Transpose symmetry makes this kernel real symmetric. This identity is
smooth including x=y. The singular portion of the kernel is real.

For the same sphere at k=0 the complete exterior Poisson kernel is
P_y^Lap(rω)=(r²-L²)/(4πL|rω-y|³).
For example, it follows from the generating series of all Laplace
multipliers (L/r)^(l+1); its integral is L/r, as required for constant
boundary data. Differentiation on the sphere away from y gives
∂r P_y^Lap=1/(2π|x-y|³), with a positive sign.
The k and zero local symbols agree in orders one and zero, so their
difference has order minus one. On a local frequency shell |ξ|≈2^j,
a kernel derivative of order m has bound
C_N 2^(j(1+m))(1+2^j|x-y|)^(-N).
Sum shells below and above 2^j|x-y|=1, with N>1+m. For m=0,1 this yields
K_y(x)=1/(2π|x-y|³)+R_y(x),
|R_y(x)|≤C|x-y|^(-1), |∇_Γ R_y(x)|≤C|x-y|^(-2).             (5.2)
The same shell argument supplies any fixed higher off-diagonal
derivative used in (4.2), including derivatives in y. Smooth coordinate
and global errors add bounded kernels. The estimate is differentiated
at the operator level, not inferred by differentiating a bare asymptotic
of a sequence of eigenvalues.

Accepted fact_id 2c98210dc59fde04 part 1 says that the complete physical
current Im(conjugate(g0)dg0) is not flat at any boundary point. If it
were identically zero on S_L this would be impossible. At a point
where it is nonzero both B≠0 and a=d arg g0≠0. Continuity makes their
joint strict condition open, so a fixed dense enumeration can select
such a point. This fact is used only here, for the phase-regular port.

Put Xε(z)=exp_y(εz) in an orthonormal tangent frame. On a compact annulus
in the tangent plane,
zε/B=-2πε³+i4π²kJε⁶+O(ε⁹),
g0(Xε(z))/B=1+ε(dg0/B)_y(z)+O_(C¹)(ε²).
Chord and geodesic distance differ relatively by O_(C¹)(ε²).
The real remainder in (5.2) multiplied by ε³ is O_(C¹)(ε²).
The smooth imaginary kernel from (5.1) contributes O_(C¹)(ε³);
the imaginary coefficient multiplying the inverse-cube real kernel
has the same order. Consequently the anisotropically scaled real map
Fε(z)=(Re[(g0+zεK_y)(Xε(z))/B],
        ε^(-1)Im[(g0+zεK_y)(Xε(z))/B])
converges in C¹ on every such annulus to
F0(z)=(1-|z|^(-3),a(z)).                                   (5.3)
The second output row's remainder is O(ε), including the original
Taylor remainder and all kernel terms.

Choose e1=a^sharp/|a|. The two zeros of F0 are ±e2; its Jacobian rows
there are 3(±e2)^T and (|a|,0), with determinant ∓3|a|.
To keep quantitative slack explicit, choose two disjoint disks of
radius r0<1/8 around ±e2 on which
||I-J_±^(-1)DF0||<1/8, where J_±=DF0(±e2).
Choose ε so small that, on each of those closed disks,
sup ||J_±^(-1)(DFε-DF0)||_op<1/8 and
||J_±^(-1)Fε(±e2)||<r0/8. The maps
z↦z-J_±^(-1)Fε(z) have derivative norm <1/4 and send each disk
strictly into itself. Their unique fixed points give two transverse
zeros. Multiplication by B has real determinant |B|²; undoing the
imaginary-output scaling contributes ε and undoing the input scaling
contributes ε^(-2). Thus their physical Jacobians are
|B|² ε^(-1)(∓3|a|+o(1)).
The opposite signs are part of the conclusion, not a claim of a nonzero
total degree on the complete closed wall.

Now hold ε fixed. Let F_(h,ε) be the map in (5.3) with the limiting
conormal replaced by the actual ∂n U_h. Equation (4.2) gives its C¹
convergence to Fε on these same disks. Choose h so small that
sup ||J_±^(-1)(DF_(h,ε)-DFε)||_op<1/8 and
||J_±^(-1)(F_(h,ε)(±e2)-Fε(±e2))||<r0/8.
All these are induced Euclidean operator or vector norms. The actual maps
have derivative contraction norm <3/8 and center displacement <r0/4,
so still send the radius-r0 disks strictly inside themselves.
They have genuine transverse zeros of the finite-h physical conormal.
This explicit choice avoids demanding an improved center error from
h when an earlier ε error was already fixed.

Decrease h until the complete mouth and rounding cap radius is <ε/8.
The zero disks lie near distance ε from y and have radius <ε/8.
A smaller open patch about either zero is therefore separated from
the mouth by >ε/4. Its radial inward collar can be chosen of width
min(ε/32,1/(8k)), reduced if necessary, and is disjoint from the
inner tuning support. Every margin here is positive before selecting
any descent direction. No simultaneous ε,h limit is required.

## 6. Exact variations and the moving adjoint source

Fix one finite-h body, or more generally any fixed legal D and Σ in S.A.
The complete truncated outgoing weak problem on the fixed fluid domain
has an inverse by §1. Pulling a fixed smooth graph curve back to this
domain gives C² coefficient and boundary-load families. A norm-small
inverse perturbation proves C² dependence in H¹; local boundary elliptic
estimates in fixed smooth charts give all traces needed below.
The same argument with lifted Dirichlet data gives continuity of the
full outgoing DtN H^(1/2)→H^(-1/2) under a fixed smooth graph family.
All constants may depend on this fixed positive-h geometry.

The adjoint is S_Σ conjugate(T) minus its full outgoing Γ-Dirichlet
correction. It satisfies L_k v=-conjugate(T)δΣ and the jumps in S.md.
For an outgoing homogeneous w with trace f on Γ, split the bilinear
Green identity at Σ. The fluid-outward inner normal is -n and the
outgoing/outgoing infinity Wronskian vanishes, giving
∫Σ conjugate(T)w=∫Γ f q.                                   (6.1)

Take graph curves f(t)=tρ+t²α/2 and σ(t)=tη+t²β/2, with real smooth
ρ,α supported in P and η,β on the whole Σ. Let w be the Eulerian first
physical field derivative and a2 the second. Since the original plane
is fixed, w and a2 are outgoing. Twice differentiating the actual
zero trace at the material wall gives
w|Γ=-ρg,
a2|Γ=2ρΛΓ(ρg)+HΓρ²g-αg, HΓ=div_Γ n.                        (6.2)
Here ∂n²U=-HΓg follows from the Helmholtz equation and zero tangential
trace. Let W=w|Σ. The observation trace derivatives are
dot T=W+ηr,
ddot T=a2|Σ+2η∂N w+η²∂N²U+βr.                              (6.3)
Thus the complete reference-area first variation is
K'=-∫P ρ Re(gq)+∫Σ η Re(conjugate(T)r).                      (6.4)

Before stationarity the second derivative includes the curvature and
acceleration pairings from (6.2)–(6.3). At joint stationarity these
pairings vanish, and only then the full joint Hessian becomes
K''(ρ,η)=Q(ρ)+2∫Σ η Bρ+∫Σ cΣ η²,
Q(ρ)=||W||²_(L²(Σ))+2Re∫P ρqΛΓ(ρg),
Bρ=Re(conjugate(r)W+conjugate(T)∂N w),
cΣ=|r|²+Re(conjugate(T)∂N²U).                               (6.5)
No response norm, mixed term, radiating mode, or part of the induced
complete source is omitted.

The distributional source derivative provides a separate check of
the reference-area convention. At the moving Σ its physical density
is conjugate(T_t)/J_t, with J_t the surface Jacobian. Testing its
pushforward against φ gives
∫Σ conjugate(T_t(x))φ(x+σ(t,x)N(x))dS_x.
Differentiation yields
L_k dot v=-(conjugate(W)+ηconjugate(r))δΣ
                  +div(ηconjugate(T)NδΣ),
dot v|Γ=-ρq.                                               (6.6)
The jumps are [dot v]=ηconjugate(T) and
[∂N dot v]=-conjugate(W)-ηconjugate(r).
Indeed for a piecewise homogeneous u,
L_k u=div([u]NδΣ)+[∂N u]δΣ at the interface.
If jumps are instead differentiated geometrically, the HΣηconjugate(T)
term from the reciprocal area factor cancels the shifted second normal
derivative term. No extra curvature source survives in this objective.

All original-wall sources are retained as well: for extension by zero
inside D, L_k(1_G w)=(∂n w)δΓ+div((w|Γ)nδΓ).
Having zero Dirichlet trace outside P does not erase its induced
conormal on the rest of Γ.


## 7. The real Hessian symbol and division through the actual zero

Assume the two stationarity equations from (6.4). At a transverse zero use
the actual coordinates (x,y)=(Re g,Im g), and write q=A+iC with A,C real.
The stationary equation is xA-yC=0. On x=0, continuity gives C(0,y)=0
including y=0. Hence
C(x,y)=x b(x,y), b(x,y)=∫_0^1 ∂x C(tx,y)dt.
Substituting gives A=yb first for x≠0 and then everywhere. Therefore
q=i b conjugate(g) with one real smooth b through the zero.
In particular q itself vanishes at that zero. This is smooth division
by a coordinate via the fundamental theorem of calculus, not division
by the complex conormal.

Let ΛΓ=Rop+iIop denote real and imaginary kernels. Green reciprocity
makes them real bilinearly symmetric. Section 5 gives principal symbol
-|ξ| for Rop, with the entire Iop smoothing. Write g=u+iv0.
Expanding the material quadratic term in (6.5), and symmetrizing for
real controls, gives the exact real symmetric operator
Aop=M_(v0)[M_b,Rop]M_u-M_u[M_b,Rop]M_(v0)
 -M_(bu)Iop M_u-M_u Iop M_(bu)
 -M_(bv0)Iop M_(v0)-M_(v0)Iop M_(bv0).                     (7.1)
The first line equals
M_(v0)[[M_b,Rop],M_u]-M_u[[M_b,Rop],M_(v0)].
The would-be order-zero contributions therefore cancel as an exact
operator identity, not just at one cotangent point.

With the convention D=-i∂, the double commutator [[M_b,Rop],M_u]
has principal symbol ∂ξ²(-|ξ|)(db,du).
On a nonzero-g patch, u dv0-v0 du=|g|²dθ for θ=arg g, where dθ
is the single-valued one-form Im(dg/g). Since
∂ξ²(-|ξ|)=-(Id-ξhat⊗ξhat)/|ξ|,
the resulting degree-minus-one symbol is
a_(-1)(x,ξ)=|g|²/|ξ| [db·dθ-(db·ξhat)(dθ·ξhat)]
           =|g|²/|ξ| db(τ)dθ(τ),                          (7.2)
with τ a unit tangent perpendicular to ξ. Coordinate measure and the
lower-order symbol of Rop contribute only lower orders after the two
commutators. The map ρ↦W is smoothing because Γ and Σ have positive
separation, so its positive squared norm also contributes no symbol.

If (7.2) is negative somewhere, choose a bump A0 and a real local phase
ψ with dψ≠0 so it remains negative on the bump support. The real test
ρ_N=A0 cos(Nψ) gives
Q(ρ_N)=(2N)^(-1)∫A0² a_(-1)(x,dψ)dS+O(N^(-2)).             (7.3)
To see the sign and factor, apply the local symbol integral separately
to exp(±iNψ). The diagonal products give one half of the degree-minus-one
symbol; the same-sign oscillatory products have nonstationary phase.
Every smoothing contribution, including ||W||², decreases faster than
any fixed inverse power. The lower symbol terms yield O(N^(-2)).
This works with a finite sufficiently large N, which is then fixed.

If no such negative symbol point exists, (7.2) is nonnegative for every
tangent direction on the punctured g-coordinate disk. For a nonzero
real covector β, the condition α(t)β(t)≥0 for every t implies
α=λβ, λ≥0. Indeed a nonzero restriction of α to ker β, added with either
sign to a vector where β=1, would contradict the condition; the
remaining scalar coefficient is nonnegative. Here dθ is nonzero
throughout the punctured disk because g is a coordinate map. Thus
db=λ dθ with smooth λ≥0 there.

For each sufficiently small s>0 use the actual closed curve
γ_s(t)=g^(-1)(s exp(it)), 0≤t≤2π.
It has dθ(dot γ_s)=1, independently of the sign of the physical
Jacobian of g. Periodicity of the single-valued smooth b gives
0=∫_0^(2π) λ(γ_s(t))dt.
Every integrand is continuous and nonnegative, so λ=0 on each circle.
Their union fills the punctured disk. Therefore b is constant there,
and smoothness extends the same constant c across its center.

This argument proves the necessary symbol implication for the full
Hessian before using its material restriction. It does not claim
symbol nonnegativity suffices for the Hessian to be nonnegative.
Conversely, excluding the constant case below forces a negative symbol
point and hence an actual negative material-only direction by (7.3).

## 8. Connected fluid, the entire observation jump, and the contradiction

The whole Ω=E\closure(D) is connected. A point in Ω has a path to infinity
in the connected own fluid of D. Stop it at the first crossing of Σ;
the part before crossing lies in Ω and reaches its interior collar.
The collar of the complete connected Σ is connected and disjoint from
D, because the separation is positive. Every component of Ω meets that
same collar. This includes the cavity and the full positive passage.

If q=i c conjugate(g) on the open zero patch, set z=v-i c conjugate(U)
in Ω. It has zero Dirichlet and conormal data there on Γ. Zero extension
through a smaller smooth patch produces a distributionally homogeneous
Helmholtz solution, since both interface distributions vanish. Interior
elliptic analyticity and connected continuation yield z=0 on all Ω.
For example analyticity follows locally by lifting a Helmholtz solution
u(x) to the harmonic function exp(kt)u(x) in one extra variable.

Continuation stops at Σ. Its exterior outgoing trace is
v|Σ=i c conjugate(T), while its inner derivative is
i c conjugate(r). The full source jump therefore gives
i c(ΛΣ conjugate(T)-conjugate(r))=-conjugate(T).             (8.1)
Green's identity for U on the whole Ω gives
Im∫Σ conjugate(T)r=0; the whole-Σ stationarity equation gives the
real part zero. Multiplication of (8.1) by T and full-wall integration
gives
i c AΣ=-M, AΣ=∫Σ TΛΣ conjugate(T).                          (8.2)
If c=0 then (8.1) would give M=0. Otherwise AΣ=iM/c, so Re AΣ=0.
This contradicts the independent EΣ(T)≠0.

As a normalization check, the homogeneous outgoing field with trace
conjugate(T) on Σ has nonzero far field when T≠0, by uniqueness.
The full FF4 flux identity of accepted edce6d1507222d53 part 1 gives
Im AΣ=k||F_(EΣ conjugate(T))||²/(16π²)>0,
and (8.2) also implies c>0. This sign is compatible but is not needed
for the real-energy contradiction. Neither a source term nor a
bounded hidden-fluid component was removed.

It follows that joint stationarity under the hypotheses of S.A forces
a negative symbol point in (7.2); otherwise the preceding phase circles
and jump give a contradiction. A finite-frequency real material
direction from (7.3) has Q<0 in the entire Hessian (6.5).

## 9. A finite legal step and the non-spherical energy margin

If FΓ=Re(gq) is not identically zero on P, choose a nonnegative bump χ0
meeting its nonzero set and set ρ=χ0FΓ, η=0. Then
K'=-∫χ0FΓ²<0.
If FΓ=0 but FΣ=Re(conjugate(T)r) is not identically zero, set ρ=0 and
η=-FΣ on the complete observation wall, giving K'=-∫ΣFΣ²<0.
If both vanish, §8 supplies a fixed smooth material-only direction
with K'=0, K''=Q<0.

Extend the selected controls using fixed normal collars to compactly
supported ambient smooth vector fields Vρ,Vη. They can be chosen with
finite C¹ bounds controlled by the corresponding fixed C¹ graph norms.
For the constructed material the support near P avoids the cavity,
channel, mouth and inner tuning. Choose t>0 after these fields, the
body, the zero, and any oscillation integer N have been fixed. Impose
t(||DVρ||∞+||DVη||∞)<1/4,
t(||ρ||∞+||η||∞)<dist(closure(D),Σ)/4,
and displacements smaller than half both collar widths.
The ambient maps are global diffeomorphisms and preserve the complete
material, boundary and fluid topology, positive channel, and strict
nesting. Their support leaves the old inner geometric tuning unchanged.

The actual fixed-geometry Taylor expansion from §6 now gives a decrease:
in a first-order case make its remainder smaller than -tK'/2; in the
stationary case make it smaller than -t²Q/4. Further decrease t until
the change in K is less than K(0,0)/2. Then
0<K(tρ,tη)<K(0,0).
This is a finite step for the full objective. The changed Schur scalar,
original-plane load and radiation Gram are the ones of the changed
physical domain; no effective coefficient is frozen during variation.

The observation energy condition is separately paid as follows.
For real z>0 set P_l(z)=|z h_l^(1)(z)|². Multiplying the finite
outgoing formula by its conjugate makes this a polynomial in z^(-2):
P_l(z)=Σ_(j=0)^l a_(l,j)z^(-2j), a_(l,0)=1.
Odd powers cancel in conjugate pairs. The radial ODE gives
P_l'''+4(1-l(l+1)/z²)P_l'+4l(l+1)z^(-3)P_l=0.
Matching coefficients gives
a_(l,j+1)=[(2j+1)(l(l+1)-j(j+1))/(2(j+1))]a_(l,j)>0
for 0≤j<l. Thus for every l,
Re[k(h_l^(1))'(kℛ)/h_l^(1)(kℛ)]
=-1/ℛ-(1/ℛ) [Σ j a_(l,j)(kℛ)^(-2j)]/
                       [Σ a_(l,j)(kℛ)^(-2j)] ≤-1/ℛ.
Finite harmonic sums and density in H^(1/2) give the full quadratic
inequality
Re∫S_ℛ conjugate(f)Λ f≤-||f||²/ℛ.                         (9.1)
The real multipliers have absolute value at most (l+1)/ℛ, so the
quadratic pairing converges on this trace space. This proof sums every
angular mode.

The outgoing decay of the fixed finite-h s_D permits ℛ with |s_D|≤1/2.
Since |p|=1, M0>0 and (9.1) applied to f=conjugate(T0) yields
E_(S_ℛ)(T0)≤-M0/ℛ.
For the quadrupole graph Σδ, the actual U_D is smooth in a neighborhood
of all surfaces for sufficiently small δ. Its pulled-back trace and
the surface Jacobian are continuous. The full outgoing map on these
surfaces is continuous H^(1/2)→H^(-1/2) by the pullback inverse and
normal-trace argument in §6. Consequently
|E_(Σδ)(Tδ)-E_(S_ℛ)(T0)|<M0/(2ℛ)
for |δ| sufficiently small. Reduce |δ| further to preserve strict
enclosure and positive radial graphs. The radial function is even and
nonconstant for δ≠0. A sphere with this central symmetry would have
center zero and constant radius, so these surfaces are non-spherical.
This proves S.C. No arbitrary-surface negativity is inferred.

## 10. Endpoint audit and exact local diagnostic

The theorem's quantifiers are ordered: choose k,d and a phase-regular
port; choose ε and its finite Aε; choose h>0 and the exact real root;
fix the actual zero patch and observation wall; fix a smooth descent
direction and, if needed, a finite N; only then choose t. All source
coefficients at the first limit come from the same root.

Even strict decrease at every nonzero iterate supplies neither a
quantitative decrease rate nor a geometric compactness theorem. Positive
decreases can have a finite sum with a positive limiting residual.
Directions, inverse norms and Taylor constants may deteriorate. If the
reference area is reset at successive walls, even the objectives being
compared require a uniformly controlled identification of their measures.

A repeated descent argument would have to pay at least the following
interfaces in its chosen topology:
* positive separation and strict differentness, nonzero channel width,
  embedded collars and reach, bounded support, complete material and own
  fluid connectivity, and control of accumulated graph derivatives;
* a transverse zero with quantitative inverse-Jacobian and C¹-conormal
  control on a patch that stays away from mouth and tuning regions;
* actual complete source/load/Gram estimates and forward/adjoint inverse
  bounds for the changed bodies, rather than retained effective coefficients;
* a suitably normalized nonvanishing observation-energy condition,
  trace regularity, fixed-area comparisons and Taylor remainders;
* enough cumulative decrease and enough compactness to pass the physical
  fields and whole-wall traces to a legal limiting scattering problem.
The present proof pays these only locally at one fixed body and one
step. In a regular limit with T→0 in H^(1/2), the unnormalized energy
also tends to zero, so a fixed absolute negative energy margin is not
the appropriate possible root budget. No iteration theorem is asserted.

There is a stronger exact endpoint restriction in the specified family.
Use accepted fact_id c9b870abbc056ca4 at the fixed sphere S_ℛ and the
same k,d. Let its complex width and norm threshold be σ*,η*.
For ω=u+iv on ω·ω=1 with |v|≤σ*, |ω|²=1+2|v|².
Therefore the entire polynomial graph
Fδ(ω)=δ[(d·ω)²-1/3]
satisfies sup|Fδ|≤|δ|(4/3+2σ*²).
Taking δ in the non-spherical energy family smaller if necessary gives
a strict accepted strong-analytic margin.

If a legal D compactly contained in this Eδ had U_D=0 on all Σδ,
the restriction of U_D outside Eδ would solve exactly Eδ's sound-soft
problem for p. Outgoing uniqueness gives U_D=U_(Eδ) there and equality
of their full complex FF4 data. The accepted singleton fiber theorem
forces D=Eδ, contradicting strict nesting. It imposes no sphere-like
assumption on D, so the cavity of the source construction does not
evade this endpoint restriction.

The same argument applies to convergent sequences with legal limit
bodies, strict limiting separation, convergent actual wall traces,
residual tending to zero, and observation limit inside that accepted
strong analytic neighborhood. At least one of these premises must fail.
An arbitrary smooth η can leave the strong analytic class, even when
small in finitely many smooth norms. The statement does not rule on an
endpoint outside the accepted class. The finite step intentionally
keeps its residual positive and is consistent with all these facts.

Finally, g=(x²+y²)exp(ix), b=x and q=i b conjugate(g) give the claimed
local diagnostic. The only zero of g is the origin, dg(0)=0,
Re(gq)=0, db=d arg g=dx off the zero, and
Im(conjugate(g)dg)=(x²+y²)²dx has a nonzero finite jet.
Nevertheless b is nonconstant, and the phase winds zero times around
any small circle. This verifies only the failure of a local
smooth-function implication from nonflatness; it is neither a physical
Helmholtz realization nor an obstacle counterexample.

The reconstructed proof therefore preserves both the physical
source-zero theorem and its finite full-objective consumer, with the
explicit one-step scope in S.md. No original CB pair, root, convergent
iteration, or general uniqueness conclusion has been established.

## intuition
The exact one-port scalar cavity and same-plane load produce two actual transverse boundary conormal zeros. At joint residual stationarity a rank-two zero allows smooth real division and phase circles; the full adjoint jump and independent observation energy then force a finite negative Hessian direction. The complete physical source construction, finite descent and endpoint limitation are submitted as one object.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# 当前执行：三维原题反例，动态约六实际研究角色

用户2026-10-22 12:08香港逐字：“让三维 main 尽快安排后继任务，尽量维持约6个实际运行的研究角色，允许动态调整；重点探索能突破整张零边界闭合缺口的新机制，充分利用 Rethlas 历史，避免重复研究。”完整原话/转达已入INSTRUCTIONS，materials/replenish6-closure-mechanisms-20261022三文件全文已读。这继续覆盖旧main＋2/3C3U/UNIQUENESS_ONLY配置；六是动态建议，角色自然完成后及时启动有用不同后继，不能凑数或只写计划。

保持预先固定k,d、系数恰一原p、完整CB材料/壁/自身外域连通、全复FF4；严格反例主攻不变，二维完全停止。保持原Goal、模型账户、最多一在途native gate、历史信用和准确阅读边界。原审完整Rethlas结果作为高可信基线，不因缺native fact_id否定；新增承重箭头按实际需要gate，不整库重证。C093—095双壁inverse/actual同plane远照射/jointdegree和C127响应/C043-C137原源预算全部保留正面机制及精确范围。

05:37自然返回当前：A36整包accepted3079f11ab880c409保持。N37实际run051406终态wrong/1critical/0gaps：P5精确伪微分输入及一致余项支持，整个候选未接受；不反驳结论、不撤销原审C127。A37 whole独立无gap意见已完成但未native。R2A14作者5590f2fef1ebc3df交一致单步/连续实频/实际chart运输，并交实际高阶C^S非自映射下界；N39作者208a2ff907c5b985交实际target固定正宽延拓及源预算，但同几何common-radius费用指数失败。二者均未接受。实际a39完整N37定向支持修补、n40自适应传播费用有界挑战、r2b32same-body非球seed、sub61非线性架构、sub62全局存在替代、sub63 R2A14完整独立读。05:37:18UTC六实际模型子进程，gate0；运行数只按STATE。旧a35保存、n36/r2a12停放，不恢复未知inverse。没有原题pair。

12:00复盘已完成。05:45控制已完成；下一控制与宏审暨整体止损同06:15:31UTC，保持原锚，不因问答/新gate顺延。自然交付/关键失败提前比较；若只得到单项功能范围/定性dense/固定几何成本而不能支付实际seed及同几何闭合，则停具体组合，不自动加腔/端口/模态。精确回执REPLENISH_SIX_ACK与STATE，最新中文状态NEW_MECHANISM_PROGRESS_20261022_1251.md。

用户12:51“看看这轮三维反例构造的最新进展，新机制有没有实质突破？”是状态问答，已记录并回答，不是改方向或追加gate授权。现有两个依次整包gate由main依据实际新承重候选、完整独立读取安排，非为运维回执或问答新开。二维不恢复，上传已由ops完成不重复。以下旧资源与分工均沿革，不能覆盖本节。

香港13:29用户逐字：“看看最新进展，A36 的审核结果出来了吗？整张零边界闭合的三个缺口有没有进一步突破？”是状态询问，已入INSTRUCTIONS；最新答复human_report/A36_AND_THREE_GAPS_20261022_1329.md。旧13:14快照已更正N37终态。后继来自既有自主动态分配，不因问答增gate。N39等半径证书组合现停放，n40仅检验改变该具体损失的一次新机制，失败不自动续配；R2A14不能作为高阶球上的迭代自映射。

05:54自然接续覆盖上述角色沿革：a39修订N37完整author cb022965b16d67ac已交、S不变、精确fixedbodycalculus/linearphase余项新P，sub63整个独立读，未新gate。R2A14整读为WHOLE_OBJECT_CONCRETE_GAP，P3统一余项未付，不当已得uniform；实际highCS配方失败仍候选。现n40 adaptivecost、r2b32samebodyseed、r2a15 Gevrey局部物理响应新probe、sub61 Gevrey实际控制供应、sub62强残差nestedcollar尺度、sub63 N37修订整读。六actual，gate0，具体STATE。main完整三卡/新报告均读。Gevrey是改变固定代数频率失败的一次新机制，未试不能计进展，也不重置06:15止损。globalminimization无不塌缩/同目标证书不作可用出口。

---
 当前生效：三维约六研究角色的动态建议，保留原题反例焦点

2026-10-22香港11:36用户逐字：“加大马力，三维实际运行的研究角色提升到6个（仅建议），允许助手，允许动态变化；把我的watch命令行告诉我”。本项目materials/parallel6-advisory-20261022/START_HERE.md、POLICY.json、USER_REQUEST.txt已全文读，完整指令已追加INSTRUCTIONS。

**旧main＋2研究上限被明确取代。** 目标约六名实际运行研究角色，workers和native pharos sub合计，main/verifier不计其中；六是动态建议，不强制凑数，也不重新实行3C3U。原题反例主攻、Rethlas高可信原审信用与实际阅读边界、原题全部条件、当前模型账号、单在途gate均保持。二维继续暂停停止，禁止恢复。不得为这条运维变更新开审核／上传。

保留a35两端共振完整相对C¹与n36环面原题整壁闭合在途任务；新增角色须各自处理未重复的承重问题和历史反检验，以真实运行计数，不只写计划。具体动态实际分配与未用容量原因在human_report/PARALLEL_SUGGESTION_6_ACK_20261022.md及control/parallel-suggestion-6-20261022/STATE.json。旧当前TASK中的“两份额”元数据由本条覆盖，已有数学问题不打断。

**香港2026-10-22 12:00／04:00UTC复盘、自然交付／失败提前触发、原锚下一04:15:31控制与06:15:31宏审保持，不因扩容顺延。** 只得固定秩代数／绝对误差、未同时支付原载荷／完整辐射／相对误差，或两结构模块结束仍无第二整壁独立闭合输入，仍须停具体设计、综合失败，不自动堆腔／端口／模态。新增可用容量不是解除止损，也不承诺短期部分定理。原Goal持续active。

以下资源集中历史中的“两份额”只保留执行沿革；其原题反例焦点、保存成果、止损和二维停止条款继续有效。

---

# 历史资源集中：RESOURCE_FOCUS_20261022（两份额上限已取代，反例焦点保持）

用户已明确执行：“那就按你的建议执行：当前所有pharos上传github仓库，然后集中三维反例构造，保留 main＋2份研究容量；二维在途审核自然收尾后暂停，保存全部成果。让三维 main 充分利用 Rethlas 历史，避免重复研究，当然也要有自主意识探索新机制，并明确下一次复盘的止损条件。” 本项目START_HERE.md及ARCHIVE_BASELINE.json已全文读，逐字命令入INSTRUCTIONS。

**此命令取代下文旧3C3U及N2/X1配置，也使上一轮“建议未执行”成为历史。** 研究工人／原生助手合计最多2，main之外按需最多1原生verifier；保持模型、reasoning、当前账号与原题。只由main决定本三维数学派工，不操作二维。原Goal保持active，旧Goal文字UNIQUENESS_ONLY不再是有效方向。不能把源零点、一次下降、有限秩代数、小残差或部分定理代替两个不同合法CB体的精确同单位平面波全复FF4反例。

保留原C2真实目标场的源控制在途工作；另一份额主攻两端同时共振的真实连接传输，先核完整相对C0候选，再支付实际归一化、同根调谐、全外反应的相对C1，而非另开多模实例。N/X证明成果和其完整待审包保存并作为反检验，不继续占研究份额；这不是宣告证明路线死亡。详细实际角色、复盘和止损见control/focus-20261022/STATE.json、human_report/RESOURCE_FOCUS_ACK_20261022.md、human_report/NEXT_REVIEW_20261022.md。

准确复用C093—C095双壁实逆、同一原plane有限远照射、联合degree／自洽及其真实拓扑缺口；C043/C137源预算、已证唯一性类及既有反例继续约束新普适断言。原审完整历史高可信，未native登记不是无效；只针对新增承重箭头读取原件／必要gate，不整库重证，不宣称151轮全懂。

下一次复盘须判断两结构模块能否用于合法完整零壁、第一条未付独立箭头和继续／改线理由。只有固定秩代数或绝对误差、未同时支付原载荷／完整辐射／所需相对误差，或两模块结束仍无独立整壁闭合输入，即停放具体设计并综合失败，不自动增腔／端口／模态。允许在两份容量内主动转向经反检验的新机制；不因此自行暂停、complete或blocked原Goal。

**11:23香港执行续记：** n35完整目标近似已自然返回，仍未接受且具体球目标精确根已被c9排除；该具体设计已按止损停放。第二份额原生改派stage11n36，直接探固定实心环面目标的完整实壁联合闭合；仅推广近似到环面不算交付。a35两端共振主线保持，总研究2、无新gate。回执和早复盘已更新，04:00UTC集中review不取消。

全量初始公开研究快照已上传，03:24:24UTC固定ARCHIVE_BASELINE_VERIFIED.json由ops确认全部远端路径/blob/大小和完整manifest相符；本次消息另报告23862逻辑文件恢复哈希检查完成。固定commit5104d4928ce2fa094ce8e9cc91b8fa2e84b1634e。main仅读回执，不重复上传／核验，不为状态消息新增角色或gate。最终交接增量由ops补传。此调整本身不新增数学审核或重跑历史。香港11:34最终回执ARCHIVE_FINAL_VERIFIED.json已读：总索引commit c10ee66e12264f8359048dba765c4e8342eb3464，全部归档及最终交接远端核对通过；ops另报告24396逻辑文件恢复哈希通过。二维已完全停止，禁止恢复；本次消息不增模型、gate、研究任务或重复上传，a35/n36及香港12:00复盘继续。以下均为旧阶段沿革，不能覆盖当前授权。

---

# 历史方向与分工：原题反例3C＋唯一性3U（已被上述授权取代）

**香港2026-10-22 10:35资源咨询，非方向变更：** 用户明确以“原题的完整证明或严格反例，接受阶段性没有新定理”为本次决策评估标准。human_report/RESOURCE_DECISION_20261022_1028.md仅作三维建议；不能凭部分定理或模块数量排序原题成功可能性。用户尚未决定缩减或重排，现行3C3U、Goal、模型及单gate不变；此次咨询不触发额外研究、计算或审核。逐字请求与判据已追加INSTRUCTIONS。

用户原话：“三维和二维都分配一半力量开始找原题反例。” **首次实际3C＋3U为2026-10-21 20:38:10UTC／香港2026-10-22 04:38:10；首C证明工人20:35:13UTC／香港04:35:13。** 截至2026-10-22 02:45UTC／香港10:45，六份额仍3C＋3U、U=N2/X1；实际四研究工人在线，U1/U2已自然完成并吸收，未重分配。main＋至多一审核，总模型不超过8。资源咨询不是低配执行命令，本拍不追加新探索。原UNIQUENESS_ONLY及禁止原题物理构造的human-closed已被明确覆盖。固定k/d、系数一p、全部CB条件、全复FF4、模型账户不变。

**02:45自然终态／运行核对：** C1复核拒绝的具体原因是明确双线性约定下复能量漏共轭，不是源定理结论的反例；整包仍未接受。a33/n34均因模型capacity错误退出，02:42只用原生start恢复原任务到a34/n35，无assign、改模型或重复gate。U1几何接口卡已main全文读；U2完整独立重建556d79b8cf99fcd9及023345Z报告已main读，仍AUTHOR_UNVERIFIED。U3和C3继续原任务。当前四live与六份额分配分别记录，不把自然完成计作live；本次资源咨询建议未执行。


**02:51返回更新（分配未改）：** U3/b20完整独立重建98077ee02c8cb415及024443Z报告已main全读，未见本范围承重缺口、未gate；C3/r2b30完整024657Z报告已main全读，只交d24a21d997b0ac61相对C⁰候选，所求相对C¹未得，精确缺同根调谐／真实泄漏归一化／外反应的参数导数，不用移动正则点代替统一逆。C1/a34完整024801Z恢复报告及全部binding已main读，原审核终态wrong、进程消失，原工具response／自动verification_id缺失明确保留，未重送。C1/C3及全部U任务均已自然完成；当前仅C2/n35原任务在途。六份额原侧别保留，此次咨询未执行缩编或改派、未新开后继探索／gate。RESOURCE_DECISION已据这些真实返回修订，建议仍待人类自己决定。


| 份额 | 当前实际角色 | 具体问题及历史去重 | 实际启动／报告门禁 |
|---|---|---|---|
| C1 | stage11a round34，恢复报告已完成／未运行 | 完整有限multiplet修订的唯一wholegate：全部norm/port/complexwall接口及整个承重证明；一次调用 | 02:23:47UTC／香港10:23:47；a32完整021926Z报告/RESULT/NORM/SOURCE已读，assign/cmp/start；C2实际终态释放后接slot |
| C2 | stage11n round35，PID1519081（原任务恢复） | 固定三模腔、按一个实际原p目标设计外场列：多条真实管道独立内外口、完整被动约束/整墙误差；无gate | 02:24:58UTC／香港10:24:58；n33完整022044Z报告及接受全文已读，原生新TASK已cmp；非重复finite下降 |
| C3 | stage11r2b round30，部分范围自然完成／未运行 | 两端同时共振的真实内连接，在同一两条外泄漏乘积尺度上的相对C¹传输；完整补空间/外反馈/实调谐 | 01:57:10UTC／香港09:57:10；r2b29完整报告已读，sub57来源卡全文已读，原生assign/cmp/start，新C任务生效 |
| U1/N | sub55，已自然完成／未运行 | 凸性到一般CB的真实几何闭合接口：星形/细丝/容量极限，区分响应界与完整弱壁识别；不重复U2整证明 | 02:13:27UTC／香港10:13:27；空间延拓来源卡完整已读，原生同份额续启 |
| U2/N | stage11r2n round13，已自然完成／未运行 | 整个凸实际域闭合＋普通C⁰球壳夹逼消费者独立重建，保全部退化极限/weaktrace/实际原源，无gate | 02:13:27UTC；b19完整020132Z报告/S/RESULT/SCOPE已读，r2n最新完成151818Z报告全读，native报告门禁通过、assign/cmp/start，新round确认，非旧N11恢复 |
| U3/X | stage11b round20，独立检查完成／未运行 | C045实际正宽CB临界圈＋单侧局部零壁刚性的完整独立重建；全参数一致原响应/容量/壁导数/degree | 02:26:59UTC／香港10:26:59；b19及r2a11完整报告/S/RESULT/SOURCE已main读，r2a自然完成后逐个assign/cmp/start |

**最新接受710f3a7e2925744b，共62项。** 实际正h、原单位p、完整合法CB体的横截法导零点及在明确能量条件下的一次全墙残差严格下降已整包接受；没有第二完整零墙或原题pair。run20261022T020411Z_ab44dfab2505，02:17:45UTC correct/0critical/0gap，verificationffc1267b8a610493；完整022044Z自然报告释放slot。此前5548完整实际域/原源/背景/反力约化及两个channel反检验继续保留，不给一般响应界。**C1唯一调用已用于run20261022T023052Z_6641978313f5，终态wrong/1critical/0gaps；a34仅恢复绑定和报告，暂无新gate授权。**

C1 n32修订8ff0b1033bc06564及a32完整独立重建b219a03c618ee327仍未接受，原n31wrong/1critical/2gaps不改写。C2有限下降现有真实接受，但若观察体留在c9已覆盖stronganalyticfamily，distinctstrictnested精确根仍不可能。新C2是main提出的target-adapted receiving columns首probe：维数仍三，允许针对一个实际目标改变几何列像，必须支付独立内外口/曲管/全补/同根/Gram及整体被动修正；当前没有新定理，不用秩三偷换全空间逆。C3两端共振相对传输保持独立，不提前称任意Sym₃或secondwall已得。

X/r2a11新增完整作者ed94f40646303ef3：真实轴对称正宽CB连接、完整原响应参数一致H1/法导C²、旧degree与ratio余量、实际流体侧局部无第二零壁。尚未接受，b20整包独立重建；不把这一单体物理countertest记作C原题反例。

N独立源预算仍以C043/C137正面机制为重点；强解析球/prolate/oblate原接受范围保留，一般CB及普通光滑推广不冒称闭合。X新任务只反检验“CB禁止临界圈”的捷径，并保留C045严格局部零集刚性，不替代真正双壁源选择，也不计入C成果。所有旧parked路线和返回条件留存。

历史信用：C093—C095局部双实壁section、同一plane有限远照射、联合degree；C069完整Cauchy输运；C081 B4完整原plane刚性；C127/C128实际非线性响应/有限下降均保留原范围。完整有原审历史高可信，未登记不等于不成立，只定向核新增承重输入。

阅读账本当前 **98／52／55／53**：指定模块/摘要、助手工人指定原P、实际原审指定范围、仍未知编号。main原承重P仅1指定模块，整C全部理解确认0。新增sub58对C045 phase034指定S17/P626及真实原审/绑定阅读；未重放证书、不转授main。C033别名归C030的纠正和C121作者原件范围继续保留。

02:45:31控制已完成，完整记录control/launch-20261021/CONTROL_BEAT_0245.md；下一control03:15:31UTC、macro06:15:31UTC，原10:15:31锚不重置。Goal持续active，不新建Goal，不操作二维/C158。以下旧时点记录为沿革，不能覆盖当前执行。


02:15宏审最新：b19完整候选a49597edbc8a3010已自然交付，拟对每个固定球、原k/d，普通C⁰ filled-core夹逼内的任意合法known D排除所有不同凸竞争体，无曲率/内球/间隙/复宽附加界。完整证明声称支付convex Mosco全退化、真实全逆及弱墙消费者；这是AUTHOR_UNVERIFIED结构子类，非一般CB。U2现在独立重建整个对象。U1原文来源卡只有条件调和→Helmholtz延拓和带辅助迹前件的平面定量Cauchy机制，没有一般core证书，已转不同几何闭合接口调查。



---

# CURRENT — 2026-10-21 已授权的3维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

**当前明确数学优先级（2026-10-21 15:49 UTC）：N严格嵌套优先，重点吃透并推广C043/C137的独立预算机制；X暴露交线保留实际并行承担者。** 用户原话及完整转达已逐字追加INSTRUCTIONS；材料为materials/n-priority-c043-c137-20261021/USER_REQUEST.txt与HANDOFF.txt。此新命令替代此前15:41只作状态比较、不改变分工的结论；一般三维CB目标、6研究/总8模型/单在途审核、原模型账户及human-closed均不变。保护现有在途有价值工作，在自然边界逐个调整。完整有原审历史继续高可信，不以“重点吃透”为由整轮重证。

C043现已由sub55全文读phase031最终S/P180行及实际原审；main全文读机制卡C043_PLANE_DISTANCE_SOURCE_BUDGET。其容量无关实际平面距离下界与小容量统一resolvent上预算、任意竞争者约束/换锚分别复用。C137原S及P137–370/Lemma3–6已读；16:08 sub56补齐P1–136基础及真实packet002原审/修订绑定，见C137_SOURCE_BUDGET_FOUNDATIONS.md；main仅全文读卡，不冒称原件个人阅读；16:33 sub55补齐Lemma7 P371–457、D全文及真实原审，P458–647仍未读。不重复已有全核两误差等式或将待证距离定义为预算。新增任务必须写清已解、新缺口、独立输入、CB/原p用途、兄弟边界及R019反检验。实际执行回执见N_PRIORITY_C043_C137_ACK_20261021.md，完成回执后持续研究。

17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。

17:32实际读取更新（非新指令）：sub57已补C137固定packet002 P458–647，结合已有1–457，整份固定P的集体读取已齐；主要尾段与原S逐字相同，没有新增未知内体预算。仍不等于C137其它packet/分支全部理解；main仅全文机制卡。准确正面输入是完整参考全核测试、近该单体的完整原p外逆、在双壁受控类中组合成严格源预算；已知外体近参考不能自动代付未知内体的响应。两新N完整候选独立阅读无缺口但未接受，a16实际合成弱参考容量消费者；X独立整包gate由n16承担，具体实时角色见ROUTES。

17:54执行更新（非新用户指令）：N优先落实为b8的C142弱参考接口与n18的完整a16消费者gate，辅以非解析墙片来源/独立阅读/组合审计；X由sub55持续调查已接受ab6之后的单侧观察输入。C137固定P集体读齐不等于一般内体预算已得；两份未知内体架构没有新独立桥。全部实际角色及历史去重见ROUTES顶部；六研究、单审核不变。

18:23宏审计执行更新（非新用户指令）：N弱参考788781237016f43a已接受；C043/C137优先继续为n19单known-side响应/形变拓扑首probe，a18完整C142/NA-patch应用已交，准备自然边界复用继承9777的NA-point更强出口。9777整外壁解析性是旧接受，不报新发现。X b10完整单侧观察已交，b11唯一wholegate准备＋sub57独立读真实并行。sub56读N新连接、sub58核capacity/shape准确范围，三工人三助手六研究。C054真实q物理rank在已加分离小球参考上有效，但不支付原CB实际墙速度；不重开构造或同义rank任务。全解析壁/一般参考源限制未付。下一control18:45:31、macro22:15:31不改原锚。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。接续本项目原固定PROBLEM、43份原生事实及最新完整检查点；保留原字节与精确范围。优先恢复一般N/X的完整定义、原物理入口和首未证箭头，再比较C135—C158增量。SC或四次体位似结果不替代一般CB。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 完整且有原审查的历史成果是高可信研究基线。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明、已知勘误和真实审查范围。明确区分“未在本项目登记”与“数学不成立”；不因缺少本项目fact_id整库降级，不默认整库重证。已固定174个分支；默认main不是全部历史。
5. 新证明实际调用的承重前提若需成为本项目事实，只就该调用做必要的原生gate；新下游证明的正确性仍由本项目verifier把关。未作新承重调用的历史机制/反例可据原范围用于研究综合与候选引理反检验，不以重复登记作为阅读或借鉴门槛。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。怀疑旧结论时必须给出精确疑点及影响范围并定向复查。ops未手改任何事实图或全局/工人私有记忆。
6. 旧接续摘要的二维R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题；该编号不得与新历史保全包by-id/R017.md（C094证明义务账本）混淆。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. **2026-10-21 12:02 UTC新授权已替代先前两名研究角色/四个模型角色及“不扩并行”条款。** 本项目研究角色目标且同时最多6名，建议3证明工人＋3原生pharos sub助手，main按独立数学缺口调整组合；连main及最多1个在途verifier，总模型角色同时最多8名。立即实际扩容，不等待下次心跳。保留在途有价值工作/验证；每个新增任务说明准确历史来源、已解决部分、实际新缺口和兄弟边界，单个完整assign/start，禁止整批恢复旧任务、过期deadline或旧roundcap。已有研究角色计入6名。数字来自用户明确接受的ops实施预算，不冒充原话中的数字。完整依据：materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

指定历史仓库与本项目已固定材料。2026-10-21补充明确指定materials/history-preservation-20261021/README.zh-CN.md、USER_CONTEXT.md，以及其C093—C095完整原件/审查链；本包by-id/R014、R016—R020为准确入口，R019为完整最小修订证明，counterexample-evidence/为原送审与审查绑定。原论文/定理必须按原生prior-work读取和引用；以上是历史稿件，不冒称新发表或新验证。

## 2026-10-21 历史机制接续补充（当前有效）

用户全文逐字保存在INSTRUCTIONS.md的11:18 UTC条目；本节是main执行摘要。用户特别强调Rethlas成果的重要性、高可信度，以及有限分离障碍反例来自历史启发。49项原输入和12份额外原证据的路径/字节保全是来源核对，不是本次重证。

- 优先恢复C093—C095在三维的准确原范围及正面机制：一般局部解析输入的完整双壁逆；有限共同远环面在同一原单位平面波下实现局部照射；联合紧尾/度数闭合原响应自洽根。分别记录对当前N/X的实际使用、启发或具体未满足接口，不能只以“不直接证明CB”结束。
- 既有有限分离材料反例是任何新普适源不可能/核秩/自洽不可能断言的反检验基准。须指出材料与完整边界连通性在哪一步发挥作用，并保留全部共同远材料的真实源；只截取中央壳不能否定历史结果。阅读与逻辑反检验不重开human-closed的物理反例构造。
- 本补充沿用当前Goal与唯一在途验证；其中原“两项研究角色、不扩并行”已由12:02 UTC新明确扩容授权替代为第10条的6名研究角色/总8模型角色。保留在途工作与验证，历史完整原稿/审查机制接续持续进行，不增加外部发布权限。
- 具体接续写入HISTORY_REUSE_ACK_20261021.md、当前ROUTES、全局记忆与下一份策略检查点；源阅读卡区分原fresh、修订审查、本项目事实及探索判断。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

## 扩容执行门禁核对（2026-10-21 12:15 UTC）

新任务必须native assign成功并回读TASK相同后才start；旧任务误恢复不计新分工。报告门禁拒绝时不绕过、不改私有记忆/事实图；可选另一名已有完整报告的工人，经阅读、成功assign后逐个start。4小时进程硬超时是基础设施保护，不是必须耗尽的研究时长。若确需补旧报告，只收束既有公开成果，不能冒充新数学攻坚。此次main立即停止误恢复的stage11r2a/r2n；改用已读最新报告且成功assign的stage11a/stage11n，三原生助手已并行启动。详PARALLEL_EXPANSION_ACK_20261021.md。

## C001—C151阅读覆盖询问（2026-10-21 14:34 UTC）

这次用户原话是状态询问，不新增数学目标。运维已完成watch持续思考累计计时；main在C001_C151_READ_COVERAGE.md逐C核对实际阅读，分别列main/助手、结论摘要/承重证明/原审查/当前使用/待补读。refs、路径、提及、43个旧事实及后继模块均不等于151轮全部理解；未确认项保留未知。使用现有角色自然补账本，保持现有研究和验证；不额外开角色，不默认整库重读/重证，不把未读或未登记变为历史结果无效。

### 14:54覆盖回执（读取状态，不是新指令）

C001_C151_READ_COVERAGE.md及配套JSON已由main复核发布，每C一行。现有记录确认29个编号中至少一个模块有阅读证据，其中21个有助手原承重证明全文/指定段阅读，19个有原review/实际response全文或指定段；122个仍未确认具体模块阅读。不是29轮全部理解，也不是122轮全未读或无效。main本人摘要/卡阅读与原S/P/review分开，C095仅指定K/ModuleII证明段。C084-R3原件/原fresh已补，C096最终T/P/G/F原稿/两原审已补，C097只指定模块；C020/C029正在定向读取，尚不预计。后续凭实际证据更新，不整库重证。

### 15:34—15:36状态记录（非新数学指令）

阅读账本已由main复核更新为36个ID至少一模块、26个助手原证明、24个原审正文、115个未确认；C043/C066目前仅main原RESULT摘要，不能算原证明。旧main C087不同版本的公开阅读回执另列，不冒称本会话本人读原稿。上述均非整轮理解数，完整有原审历史保持高可信。

用户追问“两大情形是否穷尽”已逐字记INSTRUCTIONS；main回读e069完整statement后公开确认：在原三维CB、同原单位p、全复远场相等且不同障碍下，严格嵌套N与非空有限暴露有理角闭圈X恰一穷尽；未排除N/X本身，不删hidden，不套二维。这只解释既有接受结果，不新增角色、任务、gate或数学方向。

### N/X瓶颈比较问答（15:41，状态说明）

用户问两路卡点及哪条更有希望，逐字已存INSTRUCTIONS。main依据已有结果判断：N工具与独立预算成功先例更充分，近期“可核验推进”弱优先；直接闭合一般CB无法据现有证据排序。两路都缺独立原p源限制，P/filter和X完整像不代付它。C043原P/review尚在补读，不按未读判否定；C066已恢复全场传递闭环。此回答不改变路线配置或human-closed，不创建新任务/角色/Goal。

### 16:18执行回执（非新用户指令）

N两probe已有完整作者稿，尚未验证；当前n13收束、r2b20承担X新local-stability问题，四原生助手分别capacity文献、adjoint文献、signed稿独立阅读、capacity稿独立阅读，均在六研究预算内。详ROUTES与N_PRIORITY_ACK。阅读账本54个至少一模块、31个原P指定范围、30个真实原审、97个未确认；C137基础及原审已补，不代表全151轮理解。

18:30实际执行补记：a19已assign/cmp/start，另存完整NA-point修订；sub57全文X新proof独立读完成无所见gap但非接受，继续一个known-side几何供给独立X预算的架构问题。sub58完成capacity/shape范围并恢复C137只需一阶的单体weakform输入，n19仍独立完整首probe。sub55现stage151阅读账本的新实际reader证据，根账由main采用。当前3工人3原生助手=6（N3、X2、历史接续1），未用容量0；唯一gate仍b11，固定目标/模型账户/human-closed不变。


### 2026-10-21 18:50:56 UTC 18:45控制执行（非新用户指令）

N优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。


## 18:58自然返回：X删减前提建议与N完整稿独立阅读

sub57完整一链依赖审计由main全文读：P553/677–678/695–697所有全局函数均为第一自身场，完整D的包围球足够，B的统一尺寸/先限域和第二链未用；B原合法性、完整两局部侧/壁及真实E/exposure仍必需。此为ADVICE，不改860声明；n20已有同一准确审计问题，继续完整新consumer，不打断。GM ec89e761289e0a92供共享接续。

a20公开RESULT已声明完整作者定理，main全读新S405行/RESULT/CHANGE/SOURCE_SCOPE240行；未读完整P1430行、不预记接受。原生publication/report仍在收束。sub57已原生启动helper_n_integrated_whole_independent_read，读整个新proof与原C142承重输入，前后hash绑定，不借其他reader的全文信用。当前N5/X1六研究、单审核仍空闲；X由n20真实推进。只在整包/独立读完成后考虑单次wholegate，不分拆b8/n19/a19审核。


## 19:04已执行的新独立输入：解析已知侧固定内环带FC

来源与选择：sub58 N_ANALYTIC_REFERENCE_FRONTIER及sub56独立审计完整返回，main全读。普适W足以经788781零容量差关闭原链，不能称它显然较易；一般解析outer的内体排除就是strictN核心。没有从旧谱P/filter/Q或全源余项得到新上界，因此不再派同义预算任务。新选择仅为原N主线下一个首probe，非原目标收窄或路线关闭。

FC准确前沿：固定k,d,a,c,L>a与0<rho<a/2，预先选有限复角宽sigma、复实环带tube宽tau、epsilon及趋零模量；对所有在closureQ_sigma邻域全纯、实S²上实值且sup小的已知径向图f，实际同原p声软响应应单值全纯延到整个固定T_tau(rho<=|x-c|<=L)，解Helmholtz并以原幅度在supnorm趋于精确球延拓。没有未知B、匹配或未知H_f范数前件。新信息是材料内的齐次空间延拓；物理零延拓在材料内为零、外域H1连续、形状参数解析均不代付。强解析拓扑不冒充所有有限C^m小的解析墙。

历史接口：C137固定完整逆/原load为正问题起点，C139 P1/P2给精确球全内侧对象/共零germ，C142全product延拓的quartic阻碍保留，有限tube没有因此自动失败。FC若真，还须三复变量除实际已知墙因子后的共同超曲面稳定与真实可达片消费者；不把两变量共同曲线定理直接搬到C3。小rho分支可能用C043旧绝对容量唯一性，不预设未知体小、不增新几何实例。

实际分工为a21完整FC proofprobe，sub58窄读相关primaryanalyticspace/Rayleigh方法，sub56只核下游复解析稳定source，三者边界清晰；b12+sub57完成a20唯一完整审核流程，n20继续真实X几何消费者。3工人3原生助手N5/X1=6，未用0。a20完整报告185818Z已main全读；GM8e8883bc96a2a49f、Ssha d5d58b9af83d39de4688599b2d699a967cdbe0f3758b1fa5c2f08ab47c61d0dd、Psha2a4031a29308468139702bd2fc578517eaef4a42a032ae2b39403202edb00db2与main读取版相同。无新acceptedfact；FC为untested。

C054剩余原P105–193及原review78–157由sub55补齐，整个指定模块P193/R157通过其分次实读齐。§8是同拓扑NA壁输入，§7强横截稳定与AppendixF固定外逆保留原范围；不提供仅W的开放性或全壁非零collar。新consumer只需W(A0)，故不必另证明W(D)才能用NA出口；不另开密度/泛型证明轮。main只读完成卡。次control19:15:31/macro22:15:31原锚不变。


19:14执行补记：sub56复解析稳定primarysource完成并main全读；其研究份额已转为stage11r2b23的完整fixed-tube严格内壁消费者首probe。r2b最新完整报告172028Z已读，新TASK原生assign/cmp/start成功并确认round23工作，非旧X轮恢复。与a21独立解析延拓FC分工，均无gate；b12 N整包准备、n21/sub57 X整包准备/独立读、sub58 FC来源继续。4工人2助手N4/X2=6，未用0；单审核顺序及所有原约束不变。详情见ROUTES及新TASK。


19:26执行接续：N完整整合定理已原生接受f0504a2b98a31670（run191001Z，19:18:15 correct）。实际响应/材料差及通常C1已知侧入口与精确C142、旧NApoint出口现可在原范围引用；一般W/解析outer仍开放。N新问题为a21实际固定内部解析延拓FC与r2b23条件完整内壁消费者，均未验证；sub58续原joint-analytic来源。X完整独立读无所见gap，n21于19:24:11实际唯一wholegate，sub57续一般局部入口缺口审计。四工人两助手N4/X2六份额，b12仍收束必要报告，结束即接续；不改原用户指令或模型账户，未重开human-closed路线。原C043/C137高可信机制及C093–C095反检验持续使用。19:15控制已完成，次19:45:31/macro22:15:31不重置。


19:30自然接续：a21/b12两完整原生报告main全读，均已stopped；其份额已分别转sub56完整FC独立读及sub55精确reading-delta归并。当前2工人4助手=6，N3/X2/history1，未用0。a21 GMdb2094ecc18027c5完整FC候选不预记接受；r2b23继续条件内壁消费者，sub58继续原解析文献，X n21唯一在途gate及sub57局部入口审计保持。原控制/宏锚不变。


19:42实际接续：X56c5c4b65c66dea4已原生接受，main全S/verdict/terminal/193107Z报告读；一般X入口未解。N FC完整独立读无所见gap仍advice；r2b23完整consumer GM0e7f63208c32edc0/193308Z报告main读，sub59独立读中。a22已原生assign/cmp/start整合一个stronganalytic near-sphere fullfiber候选，无gate。当前1worker5helpers=N4/X2=6，未用0；sub55进展/一般化、sub58精确旧范围、sub59consumer、sub57 q_D形变rank、sub56 primarytransversality。1930七行ledgermain19:39:58采用，54/35/32/97/main原P1/整C0不变，任一reader原P并集36为独立补充口径。所有历史正面基线与human-closed保持，次控制19:45:31/宏22:15:31不改。


19:45控制完成：两N模块完整独立读均无所见gap仍ADVICE；a22整合继续，sub59已续最终whole读准备，sub58旧范围卡完成后续C140实际承重原审恢复；sub55难度审计、sub57/sub56 X形变秩/primary继续，N4/X2六份额无gate。次control20:15:31/macro22:15:31UTC不改。详CONTROL_BEAT_1945及完整新事件checkpoint。


### 19:56实际角色接续与整包边界（非新用户指令）

a22强解析近球full-fiber完整作者GMbc7021a966c5320b及194915Z自然报告已完，main全读S201/RESULT/SOURCE_SCOPE/CHANGE/report。两个原模块完整内联，新globalradialmap/参数次序接f0504；只覆盖每固定球的强复域小扰动，不报一般CB或新颖性。b13完整wholegate准备已nativeassign/cmp/start；当前release=false，必须finalsub59whole卡及main实际放行后才可一次提交。sub59此前亲读FC/consumer完整P，不等于最终整合已读。

X由n22实际新任务推进original-wall conormal rank；sub57完整建议main全读，核实三阶奇性、严格正辐射虚部与有限jet奇偶是新具体待证接口。sub56真实域横截性两primary卡main全读后继续精确DtNkernel来源；不能把实标量/谱多重旧定理当本题rank2。sub55独立N架构审计main全读后以同份额stage新实际历史reader增量；sub58定向C140实际原审继续。当前b13/55/58/59=N4，n22/56=X2=6研究，未用容量0，无在途gate；固定Goal/PROBLEM/模型账户、单审核、人类关闭路线均不变。19:45控制已完，checkpoint1947存在；下一control20:15:31UTC/macro22:15:31UTC保持原锚。


### 20:27实际执行更新（沿用N优先，非新指令）

c9b870abbc056ca4整包已原生接受：每固定球的预选强解析邻域对任意合法CB竞争体唯一。C043/C137/C139旧正面机制、C029特定C3邻域、C140/C142旧非球及条件范围保留。新a23全m加权实际延拓、r2b24焦线小容量核心完整消费者均已nativeassign/cmp/start；不是恢复旧数学报告。sub55具体逆估计反检验完成main全卡读，sub56一般原壁流体零点控制screen真实续启动；N四份。X b14原壁rank+有限参数generic消费者完整author任务真实新启动，sub57独立接口审计续启动；X两份。全部六研究、无在途gate，b13实际accepted201729Z自然报告已main全文读，当前三工人皆author-only。无空置份额，完成任务后按自然边界续有用问题；完整当前表见ROUTES顶部。

主账54指定模块/36helper原proof/33原审正文/97unknown，main原proof1、整C0；不等于151全懂。最新用户问答“新结果相比历史新增什么/一般化卡哪里”仅讨论，报告human_report/STRONG_ANALYTIC_INCREMENT_AND_GENERAL_GAPS_20261022.md，不变更优先级、Goal或原human-closed。下一control20:45:31UTC，macro22:15:31UTC。


20:29自然补位：sub55的CP1–CP5完整卡已main全文读、GM1f8db21b9ae81d7c交共享，旧进程自然结束。同一份额实际原生续启动helper_n_positive_capacity_core_screen.md，核C043phase032的正容量零体积极限能否消费任意未知B缩进核心；不重复两个prolate证明、不默认单调/包含K/唯一极限。当前仍N4/X2=6，无在途gate。后端check-codex实际回答ok；近期日志有既往API错误，但工人/助手持续活动，未把它当数学难度或宣称当前断网。


## 20:35实际首个C工人启动

sub56旧U任务自然完成，main全文读N_ORIGINAL_WALL_FLUID_ZERO_RANK_SCREEN：没有新全域rank，平移/观测点/单角Green零/乘积方程均未付缺口，不重复派同义轮。其PID896250已结束，释放一份额。main再次全文读stage11n22报告200730Z，逐个nativeassign新C_CONNECTED_PAIRED_DONOR_CONSTRUCTION_PROBE.md、cmp当前TASK、start成功；不是旧X任务恢复。当前C1=stage11n新round23待状态确认；3U=a23/r2b24/b14保持；sub55/57旧U卡尚在途、各预留C2/C3，合计仍6，实际3C+3U尚未达成。

C-N首构造路线为全部供体都有不同成对零壁的有限耦合网络＋完整连通解析壁完成，目标原单位p、两个完整CB、exact全FF4。新缺口为全网络实际照射/响应和连接修正，不是重证R019局部section/CFIE或把共壁粘管当完成。C-X独立候选为single-filled-block中的交叉零壁seed及完整物理实现，尚待helper自然交接screen；不以C084交换已有块代替第一对的构造。两方案GM4ee75bad94d85beb/16d7cbaeca007b27，当前授权GMab7fc167fc6c9ff1。

当下新的C计划皆untested，不是数学成果。旧源预算/原壁rank/prolate证明继续保留准确结果；新授权并不撤销任何接受数学，只撤销与原题反例构造冲突的方向禁令。下一控制20:45:31，macro22:15:31UTC仍原锚。当前无在途审核。

Recorded 2026-10-21T20:36:04.494495+00:00

21:48已读完成回执的覆盖账本更新：60个编号的指定模块、41助手proof范围、39实际原审范围、91未知；main原proof1、整C0。未读不否定历史；当前任务不预记。

exec
/bin/bash -lc "rg -n '"'^## (statement|proof)|''^## .*cite|''^## .*superseded|Hard Prohibitions'"' ../fact_graph/facts/710f3a7e2925744b.md ../fact_graph/facts/c9b870abbc056ca4.md ../expert_guidance/GUIDANCE.md /home/ddd/src/Pharos/agents/contracts/verifier.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/agents/contracts/verifier.md:198:## Hard Prohibitions to enforce
../expert_guidance/GUIDANCE.md:142:## Do not cite / superseded
../fact_graph/facts/c9b870abbc056ca4.md:10:## statement
../fact_graph/facts/c9b870abbc056ca4.md:212:## proof
../fact_graph/facts/c9b870abbc056ca4.md:2532:## statement
../fact_graph/facts/c9b870abbc056ca4.md:2536:## proof
../fact_graph/facts/c9b870abbc056ca4.md:2620:## statement
../fact_graph/facts/c9b870abbc056ca4.md:2624:## proof
../fact_graph/facts/c9b870abbc056ca4.md:2936:## statement
../fact_graph/facts/c9b870abbc056ca4.md:3032:## proof
../fact_graph/facts/710f3a7e2925744b.md:10:## statement
../fact_graph/facts/710f3a7e2925744b.md:296:## proof

exec
/bin/bash -lc "sed -n '1,235p' ../fact_graph/facts/c9b870abbc056ca4.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: c9b870abbc056ca4
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [f0504a2b98a31670]
glossary_introduces: {}
external_refs: [{"key": "C043-phase031-B", "title": "Actual whole-wall H1 gap and small-capacity reference uniqueness", "year": 2026, "cited_for": "Theorem B; complete original proof and review, commit 5afeef3da02a27edf671e3b35f90083fd504ec03; exact prefix and hashes in SOURCE_SCOPE.md", "source_type": "reviewed historical project manuscript"}, {"key": "C137-packet002", "title": "C137: quantitative full-kernel source separation and a paid nonconfocal triple-resonant family", "year": 2026, "cited_for": "Lemma 2 and Lemma 6 original-load/gluing only; commit 99e34bc1c748dda09f0130ed9220dc87be4813da", "source_type": "reviewed historical project manuscript"}, {"key": "C139-P1-P2", "title": "C139 — B_all: full physical closure and explicit predecessor interface", "year": 2026, "cited_for": "Exact P1/P2 and PROOF §§2.1–2.6, all positive starting radii; commit 7cc51ec9ce79bf19e49b0514fa8bfce5756096df", "source_type": "reviewed historical project manuscript"}, {"key": "Demailly2012", "authors": ["Jean-Pierre Demailly"], "title": "Complex Analytic and Differential Geometry", "year": 2012, "cited_for": "Chapter II Theorem 5.9, Lemma 8.1(a), proof of Proposition 8.2; exact saved 2012-06-21 primary text read", "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf"}, {"key": "Denkowski2014", "authors": ["Maciej P. Denkowski"], "title": "A c-holomorphic effective Nullstellensatz with parameter", "arxiv": "1406.5310v1", "year": 2014, "cited_for": "Lemma 2.1 integral method only, directly reproduced; no use of Theorem 1.1 or infinite-dimensional parameter specialization", "grounding": "sources/consumer_author/SEARCH_RECORD.json", "theorem_id": "Lemma 2.1"}]
---

## statement
# A strong analytic neighborhood of every fixed sphere has a singleton full CB fiber

execution_backend: PHAROS. Author: stage11a, continuation round22.
Status: AUTHOR_UNVERIFIED, one complete integration proof; no fact_submit.
The two new source modules are reproduced internally in P.md and are not
asserted to be accepted predecessors. The direct native predecessor is
f0504a2b98a31670, used only at its accepted parts 2 and 5.
The frozen status prose in its saved statement predates its acceptance.

## Physical class and analytic norm

Fix \(k>0\), \(d\in\mathbb S^2\), \(a>0\), and \(c\in\mathbb R^3\).
The original incident field is \(p(x)=e^{ikd\cdot x}\), with coefficient
exactly one. A legal CB obstacle \(C\) is a nonempty bounded open
subset of \(\mathbb R^3\) with path-connected material, complete compact
connected embedded one-sided \(C^\infty\) boundary, and connected complete
exterior \(G_C=\mathbb R^3\setminus\overline C\). Handles are allowed.

Its actual sound-soft total field \(U_C=p+s_C\) solves
\[
 (\Delta+k^2)U_C=0\ \text{on all of }G_C,\qquad
 U_C|_{\partial C}=0,
\]
where \(s_C\) is outgoing. The complete complex FF4 convention is
\[
 s_C(R\theta)=\frac{e^{ikR}}{4\pi R}F_C(\theta;d,k)+O(R^{-2}).
\]
Define its full same-experiment fiber by
\[
 \mathcal F_{k,d}(C)=
 \{B:B\text{ is any legal CB obstacle},\
       F_B(\theta;d,k)=F_C(\theta;d,k)\ 
                         \text{for every }\theta\in\mathbb S^2\}.
\]
No a priori geometric, analytic, spectral, size, response, or proximity
condition is imposed on \(B\) beyond this original class.

On complex vectors the dot product is bilinear and the norm is Hermitian.
For \(\sigma>0\) put
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_\sigma=\{\omega\in Q:|\operatorname{Im}\omega|<\sigma\}.
\]
For \(f\) holomorphic on an open neighborhood in \(Q\) of
\(\overline{Q_\sigma}\), real on the real sphere, put
\[
 \|f\|_\sigma=\sup_{\overline{Q_\sigma}}|f|,\qquad
 D_f=\{c+r\omega:\omega\in\mathbb S^2,\ 0\le r<a+f(\omega)\}.
\]
The positive radial function includes a neighborhood of \(c\) in this
material. The closure of \(Q_\sigma\) is compact: if \(\omega=u+iv\in Q\),
then \(u\cdot v=0\) and \(|u|^2=1+|v|^2\).

For any fixed \(0<\rho<a/4\) and \(L_{\rm ann}>a\), write
\[
 K_{\rho,L_{\rm ann}}=\{x\in\mathbb R^3:\rho\le|x-c|\le L_{\rm ann}\},
 \quad
 T_\tau=\{z\in\mathbb C^3:\operatorname{dist}(z,K_{\rho,L_{\rm ann}})<\tau\}.
\]

## Scoped external results and accepted native input

The following historical results are used as explicit external results,
with their original proofs, exact immutable bindings, and actual original
reviews preserved in sources/ and SOURCE_ACCESS.md. Their original
correct returns do not verify this new integration. They are not new
hypotheses on \(f\) or on a competitor.

**C043 phase031(B), absolute capacity uniqueness.**
For compact \(K\subset\mathbb R^3\), define
\[
 \operatorname{cap}_N(K)=
 \inf_{\substack{\eta\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \eta\ge1\ {\rm near}\ K}}\int_{\mathbb R^3}|\nabla\eta|^2.
\]
For every \(k,R>0\) there is \(\epsilon_{043}(k,R)>0\), uniform in
the center and the real unit incident direction, such that any bounded
open one-sided smooth reference \(C\), with connected complete exterior,
\(\overline C\subset B_R(c)\), and
\(\operatorname{cap}_N(\overline C)<\epsilon_{043}(k,R)\), is uniquely
determined among all obstacles of that admissible class by the complete
complex far field for the same coefficient-one plane. That historical
class also allows multiple material components and the empty obstacle;
only its legal-CB subcase is needed here. The competitor has no
containment, capacity, or nesting premise.
Source: local-C043-phase031, theorem B, commit
5afeef3da02a27edf671e3b35f90083fd504ec03. The complete S/P and actual
review are saved. This is absolute capacity, not the capacity of a
symmetric difference.

**C137, fixed complete outgoing inverse and physical load.**
For the fixed real annulus \(\mathcal A=\{x:a<|x|<b\}\), \(b>a\),
let \(V=\{v\in H^1(\mathcal A;\mathbb C):\operatorname{Tr}_{|x|=a}v=0\}\)
with its full \(H^1\) norm and anti-dual \(V'\). The full outgoing
DtN \(\Lambda_b\), whose degree-\(\ell\) multiplier is
\(k(h_\ell^{(1)})'(kb)/h_\ell^{(1)}(kb)\), is bounded
\(H^{1/2}(S_b)\to H^{-1/2}(S_b)\), with norm at most \(1+1/b+k\)
in the area-normalized spectral sphere norms. The operator
\[
 \langle B_0w,v\rangle
 =\int_{\mathcal A}(\nabla w\cdot\nabla\bar v-k^2w\bar v)
       -\langle\Lambda_b\operatorname{Tr}_bw,\operatorname{Tr}_bv\rangle
\]
has a finite inverse \(V'\to V\) for every \(k>0\).
All outgoing angular modes are retained; the complete radial extension
of trace \(g=\sum g_{\ell m}Y_{\ell m}\) is
\(\sum g_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}/h_\ell^{(1)}(kb)\).
The actual total-field load is
\(\langle(\partial_r-\Lambda_b)p,\operatorname{Tr}_bv\rangle\).
Source: local-C137-packet002, Lemma 2 and Lemma 6 equation (6.1)
and its gluing proof, commit 99e34bc1c748dda09f0130ed9220dc87be4813da.
Only this fixed inverse, full radial representation, and original-load
scope is used. The new complex coefficients and their holomorphic
inverse family are proved internally.

**C139, complete sphere continuation and positive-radius common-germ law.**
Put \(A=ka\), \(h_\ell^{(1)}=j_\ell+i y_\ell\), where \(j_\ell,y_\ell\)
are the spherical Bessel functions, and let \(P_\ell\) be the Legendre
polynomial with \(P_\ell(1)=1\). The complete series is
\[
 W_A(t,\mu)=\sum_{\ell=0}^\infty(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell^{(1)}(A)}
                     h_\ell^{(1)}(t)\right]P_\ell(\mu).
\]
P1 gives its holomorphic realization on \(\mathbb C^*\times\mathbb C\),
full finite-derivative convergence on compact punctured real sets, and
the actual homogeneous sphere continuation
\[
 \widetilde U_0(x)=e^{ikd\cdot c}
 W_A\left(k|x-c|,\frac{(x-c)\cdot d}{|x-c|}\right),\quad x\ne c.
\]
It solves Helmholtz, equals the actual ball field outside \(B_a(c)\),
is invariant under rotations about \(c+\mathbb Rd\), and equals
\(p+O(|x-c|^{-1})\) uniformly at real infinity.
Set \(W_A^\sharp(t,\mu)=\overline{W_A(\bar t,\bar\mu)}\).
P2 says that every nonconstant holomorphic disk germ \(\gamma\)
into \(\mathbb C^*\times\mathbb C\) with
\(W_A\circ\gamma=W_A^\sharp\circ\gamma=0\) and positive real
initial radial coordinate \(b>0\) has \(b=A\).
This includes ramified germs and all positive radii. It assumes
no obstacle, center position, simple zero, or unramified projection.
Source: local-C139, PROOF P1/P2 and §§2.1–2.6, commit
7cc51ec9ce79bf19e49b0514fa8bfce5756096df.
Those sections reconstruct both inputs in the stated range, including
the full outgoing tail and arbitrary center ends; the original review
explicitly checks them. Thus the spherical application below does not
silently erase a conditional premise of the native fact.

**Native reduction, fact_id f0504a2b98a31670, parts 2 and 5.**
For \(A_0=B_a(c)\), the preceding P1/P2 certify condition (W):
every connected component of
\(G_{A_0}\setminus\{U_{A_0}=0\}\) is unbounded.
For any fixed origin-centered \(0<R_{\rm amb}<S_{\rm amb}<L_{\rm amb}\)
with \(\overline{A_0}\subset B_{R_{\rm amb}}(0)\), there is
\(\delta_{\rm red}>0\), depending only on these fixed data and \(k,d\),
such that every smooth ambient diffeomorphism \(\Psi\), equal to the
identity outside \(B_{S_{\rm amb}}(0)\), with
\[
 t(\Psi):=\sup_{\mathbb R^3}|\Psi-I|
            +\sup_{\mathbb R^3}\|D\Psi-I\|_{\rm op}<\delta_{\rm red},
\]
has legal \(D=\Psi(A_0)\), closure inside \(B_{R_{\rm amb}}(0)\),
and every distinct \(B\in\mathcal F_{k,d}(D)\) satisfies
\(\overline B\Subset D\). In its full conclusion,
\(O_D=G_D\setminus\overline{E(D,B)}=\varnothing\), where \(E(D,B)\)
is the unbounded common exterior. All hidden fluid was included in
\(O_D\) before that conclusion. No initial ball or topology bound
is imposed on \(B\). We do not replace this accepted reduction by
a statement about the difference of two fields in hidden fluid.

## Complete theorem

For EVERY fixed \(k>0\), \(d\in\mathbb S^2\), \(a>0\), and
\(c\in\mathbb R^3\), there are finite \(\sigma>0\) and
\(\varepsilon>0\), chosen before \(f\) and \(B\), such that every
\(f\) holomorphic near \(\overline{Q_\sigma}\), real on \(\mathbb S^2\),
and satisfying \(\|f\|_\sigma<\varepsilon\), defines a legal \(D_f\)
and obeys
\[
                  \mathcal F_{k,d}(D_f)=\{D_f\}.
\]
The competitor ranges over ALL original legal CB obstacles, without
closeness, analyticity, radial form, size, topology, norm, capacity,
or spectral premises beyond the original class.

A choice of the constants is supplied in P.md: first choose
\(\rho\) from the C043 absolute-capacity threshold at \(R=a\);
then take \(L_{\rm ann}=2a\) and the FC values
\(\tau_+=\rho/16\), \(b=(a+L_{\rm ann})/2\), and finite \(\sigma\).
The final \(\varepsilon\) is one positive minimum paying the FC
construction, the consumer's strict tolerances, legality, and the
native global \(C^1\) reduction. It contains no \(B\)-dependent quantity.

This is a fixed strong analytic neighborhood about each fixed sphere.
It does not claim every \(C^1\)-small analytic wall, a radius uniform in
frequency, arbitrary known-body topology, or general CB/SC uniqueness.
C029 already gives a particular \(C^3\) near-\(B_{4/k}\) class against
arbitrary competitors. The present scope overlaps it and proposes a
different, stronger analytic norm neighborhood for every fixed sphere;
no worldwide novelty claim is made.

## proof
# One complete strong-analytic full-fiber proof

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
The source modules below are internal parts of this one proof, not native
predecessors. Their original source/status prose is retained verbatim for
provenance. A statement there that FC or the consumer has a limited scope
describes that frozen module, not the final integration in Part E.

The direct native citation is fact_id f0504a2b98a31670, parts 2 and 5,
at the exact scope stated in S.md. The complete accepted statement is
saved in sources/native/. C043, C137 and C139 are explicit reviewed
historical results with source-access text in SOURCE_ACCESS.md; none has
been assigned an invented fact_id. The historical premises are discharged
at their original reviewed scope, not merely by their status labels.

Every symbol in a frozen block is local to that block. In particular its
\(L\) is the annulus radius \(L_{\rm ann}\), not the origin-centered
\(L_{\rm amb}\) used in Part C. Its FC \(A\in SO(3)\), dimensionless
\(A=ka\), and reference \(A_0\) have different locally declared meanings.
In the final application both blocks use the SAME
\(k,d,a,c,\rho,L_{\rm ann},\sigma,\tau_+=\rho/16\), the SAME original
\(p\), and the SAME exact sphere continuation.


exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

codex
The annular circulation, divergence lift, and finite phase decomposition check out so far. The two cited facts also support their stated uses. I’m now checking the exterior operator calculus and the estimates that pass from weak wall limits to the full observation norm.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: 
exec
/bin/bash -lc "sed -n '142,151p' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '275,295p' ../fact_graph/facts/710f3a7e2925744b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

## 当前 main 已接收启动指令

2026-10-21 主会话明确收到“Read AGENTS.md and begin.”，已记录于 INSTRUCTIONS.md。沿用以上本次连续研究授权；实际启动回执为 LAUNCH_ACK_20261021.md。回执完成不结束持续 Goal。

 succeeded in 0ms:
## E. Combined physical conclusion

For every preassigned k>0 and d∈S², the specified construction, with
ε chosen first and h then chosen sufficiently small and strictly
positive, produces a legal actual material for the same unit plane p
whose material conormal has the two transverse zeros in B. For any
one such fixed body, the complete non-spherical observation walls in C
satisfy the independent energy hypothesis in A and have positive residual.
Consequently a fixed real smooth direction and every sufficiently small
positive step give a strict decrease of that full residual, which remains
positive, while both materials remain legal, strictly nested and distinct.
The full physical construction and the one-step consumer are asserted
together; no freely assigned source is a premise of this conclusion.

There is no assertion of an enclosing zero wall, an equal-FF4 pair,
a uniform iteration estimate or a convergent zero-residual construction.
The selected quadrupole family can satisfy the accepted restriction in D,
where a distinct separated exact root is impossible. General smooth
observation motions can leave that family. Endpoints outside the accepted
scope are neither promised nor excluded by this one finite decrease.


web search: Michael Taylor Short Course Pseudodifferential Operators smooth coordinate changes principal symbol 8.1 8.2 off diagonal kernel 1.21 ...
web search: Gerd Grubb Theorem 7.13 properly supported symbols composition asymptotic expansion remainder classical symbols ...
web search: 
web search: 'Theorem 7.13' in https://web.math.ku.dk/~grubb/dist7n.pdf
web search: 
web search: 
web search: 
web search: 
codex
The cited Grubb and Taylor results match the calculus used here. The exterior normal sign and the outgoing/incoming comparison also check out. I’m tracing the finite-phase remainder and nonlinear scaling next, including the common normalization for both signs.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The remainder estimates support the stated normalization: both first variations vanish after division by ε_N, and the second-order term gives the factor ±i/4. The topology, transverse-zero persistence, and geometric-cost arguments also check out. I’m finishing the appendix and citation audit before writing the report.
web search: 
web search: Evans Zworski version 0.2 Theorem 3.15 stationary phase compact amplitude unique nondegenerate critical point ...
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: 
web search: 'THEOREM 3.15'
codex
The sequential and source checks are complete. I’m writing the report, including how the new derivations replace the historical calculus appeals and support the claimed estimates.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7e2338fa604c8bf8de263d67d3701bb813315b87
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified sections 1–9 sequentially and checked the source appendix. No critical errors or gaps were found. The statement is self-contained. The statements of facts 710f3a7e2925744b and c9b870abbc056ca4 support, respectively, existence of the fixed actual body with a transverse conormal zero and the stated endpoint countertest; neither introduces an unproven residual-narrowing premise.\n\nSections 1–3 correctly construct the divergence-free positive baseline, the supported continuous real-linear divergence lift, and the fixed finite phase decomposition. The single zero-integral condition suffices: the radial correction has zero total radial integral at each angle, and the angular primitive is periodic. Smooth support extensions, positivity margins, amplitude square roots, and every mixed-phase noncriticality condition are justified.\n\nSections 4–7 establish the complete fixed-load forward map, exact compensation, and the required observation estimates. The exterior layer signs give principal symbol -|xi|_g, while the outgoing/incoming comparison makes the entrywise imaginary part smoothing without assuming single-layer invertibility. The exact transpose identity and direct Fourier-shift calculation give the O(N^-2) oscillatory remainder uniformly for bounded C8 test families. The complete observation kernels supply those test bounds and superalgebraic decay of both first variations. The two factors of one half in the weak calculation and the second-order Taylor factor yield the claimed coefficient ±i/4.\n\nSections 8–9 correctly control the nonlinear remainder after normalization by epsilon_N=t_N^2/N. In particular, the normalized first-order term is bounded by t_N and the normalized remainder by C_r t_N N^6. These estimates prove S1–S2 and convergence in every fixed smooth geometry seminorm. The ambient diffeomorphisms preserve the required topology, connectedness, support, and observer separation. Boundary regularity and degree stability preserve a nearby transverse zero. Injectivity proves nonvanishing for r≠0, and the L2 lower bound establishes the divergent normalized geometric cost.\n\nAfter arXiv-first searches, the cited composition, mapping, and parametrix results were verified in [Grubb, Chapter 7](https://web.math.ku.dk/~grubb/dist7n.pdf); coordinate invariance and off-diagonal smoothness in [Taylor's Short Course](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf); and the smooth layer construction in [Taylor's Dirichlet-to-Neumann paper, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof explicitly supplies the different exterior signs and Helmholtz specialization. The quoted C127 calculus appeals are historical source material whose required uses are supplied by sections 6a–6e and 7; no historical verdict or unsupported generic-phase assertion is used as a premise. No applicable hard prohibition was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7e2338fa604c8bf8de263d67d3701bb813315b87
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified sections 1–9 sequentially and checked the source appendix. No critical errors or gaps were found. The statement is self-contained. The statements of facts 710f3a7e2925744b and c9b870abbc056ca4 support, respectively, existence of the fixed actual body with a transverse conormal zero and the stated endpoint countertest; neither introduces an unproven residual-narrowing premise.\n\nSections 1–3 correctly construct the divergence-free positive baseline, the supported continuous real-linear divergence lift, and the fixed finite phase decomposition. The single zero-integral condition suffices: the radial correction has zero total radial integral at each angle, and the angular primitive is periodic. Smooth support extensions, positivity margins, amplitude square roots, and every mixed-phase noncriticality condition are justified.\n\nSections 4–7 establish the complete fixed-load forward map, exact compensation, and the required observation estimates. The exterior layer signs give principal symbol -|xi|_g, while the outgoing/incoming comparison makes the entrywise imaginary part smoothing without assuming single-layer invertibility. The exact transpose identity and direct Fourier-shift calculation give the O(N^-2) oscillatory remainder uniformly for bounded C8 test families. The complete observation kernels supply those test bounds and superalgebraic decay of both first variations. The two factors of one half in the weak calculation and the second-order Taylor factor yield the claimed coefficient ±i/4.\n\nSections 8–9 correctly control the nonlinear remainder after normalization by epsilon_N=t_N^2/N. In particular, the normalized first-order term is bounded by t_N and the normalized remainder by C_r t_N N^6. These estimates prove S1–S2 and convergence in every fixed smooth geometry seminorm. The ambient diffeomorphisms preserve the required topology, connectedness, support, and observer separation. Boundary regularity and degree stability preserve a nearby transverse zero. Injectivity proves nonvanishing for r≠0, and the L2 lower bound establishes the divergent normalized geometric cost.\n\nAfter arXiv-first searches, the cited composition, mapping, and parametrix results were verified in [Grubb, Chapter 7](https://web.math.ku.dk/~grubb/dist7n.pdf); coordinate invariance and off-diagonal smoothness in [Taylor's Short Course](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf); and the smooth layer construction in [Taylor's Dirichlet-to-Neumann paper, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof explicitly supplies the different exterior signs and Helmholtz specialization. The quoted C127 calculus appeals are historical source material whose required uses are supplied by sections 6a–6e and 7; no historical verdict or unsupported generic-phase assertion is used as a premise. No applicable hard prohibition was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified sections 1–9 sequentially and checked the source appendix. No critical errors or gaps were found. The statement is self-contained. The statements of facts 710f3a7e2925744b and c9b870abbc056ca4 support, respectively, existence of the fixed actual body with a transverse conormal zero and the stated endpoint countertest; neither introduces an unproven residual-narrowing premise.\n\nSections 1–3 correctly construct the divergence-free positive baseline, the supported continuous real-linear divergence lift, and the fixed finite phase decomposition. The single zero-integral condition suffices: the radial correction has zero total radial integral at each angle, and the angular primitive is periodic. Smooth support extensions, positivity margins, amplitude square roots, and every mixed-phase noncriticality condition are justified.\n\nSections 4–7 establish the complete fixed-load forward map, exact compensation, and the required observation estimates. The exterior layer signs give principal symbol -|xi|_g, while the outgoing/incoming comparison makes the entrywise imaginary part smoothing without assuming single-layer invertibility. The exact transpose identity and direct Fourier-shift calculation give the O(N^-2) oscillatory remainder uniformly for bounded C8 test families. The complete observation kernels supply those test bounds and superalgebraic decay of both first variations. The two factors of one half in the weak calculation and the second-order Taylor factor yield the claimed coefficient ±i/4.\n\nSections 8–9 correctly control the nonlinear remainder after normalization by epsilon_N=t_N^2/N. In particular, the normalized first-order term is bounded by t_N and the normalized remainder by C_r t_N N^6. These estimates prove S1–S2 and convergence in every fixed smooth geometry seminorm. The ambient diffeomorphisms preserve the required topology, connectedness, support, and observer separation. Boundary regularity and degree stability preserve a nearby transverse zero. Injectivity proves nonvanishing for r≠0, and the L2 lower bound establishes the divergent normalized geometric cost.\n\nAfter arXiv-first searches, the cited composition, mapping, and parametrix results were verified in [Grubb, Chapter 7](https://web.math.ku.dk/~grubb/dist7n.pdf); coordinate invariance and off-diagonal smoothness in [Taylor's Short Course](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf); and the smooth layer construction in [Taylor's Dirichlet-to-Neumann paper, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof explicitly supplies the different exterior signs and Helmholtz specialization. The quoted C127 calculus appeals are historical source material whose required uses are supplied by sections 6a–6e and 7; no historical verdict or unsupported generic-phase assertion is used as a premise. No applicable hard prohibition was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7e2338fa604c8bf8de263d67d3701bb813315b87
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified sections 1–9 sequentially and checked the source appendix. No critical errors or gaps were found. The statement is self-contained. The statements of facts 710f3a7e2925744b and c9b870abbc056ca4 support, respectively, existence of the fixed actual body with a transverse conormal zero and the stated endpoint countertest; neither introduces an unproven residual-narrowing premise.\n\nSections 1–3 correctly construct the divergence-free positive baseline, the supported continuous real-linear divergence lift, and the fixed finite phase decomposition. The single zero-integral condition suffices: the radial correction has zero total radial integral at each angle, and the angular primitive is periodic. Smooth support extensions, positivity margins, amplitude square roots, and every mixed-phase noncriticality condition are justified.\n\nSections 4–7 establish the complete fixed-load forward map, exact compensation, and the required observation estimates. The exterior layer signs give principal symbol -|xi|_g, while the outgoing/incoming comparison makes the entrywise imaginary part smoothing without assuming single-layer invertibility. The exact transpose identity and direct Fourier-shift calculation give the O(N^-2) oscillatory remainder uniformly for bounded C8 test families. The complete observation kernels supply those test bounds and superalgebraic decay of both first variations. The two factors of one half in the weak calculation and the second-order Taylor factor yield the claimed coefficient ±i/4.\n\nSections 8–9 correctly control the nonlinear remainder after normalization by epsilon_N=t_N^2/N. In particular, the normalized first-order term is bounded by t_N and the normalized remainder by C_r t_N N^6. These estimates prove S1–S2 and convergence in every fixed smooth geometry seminorm. The ambient diffeomorphisms preserve the required topology, connectedness, support, and observer separation. Boundary regularity and degree stability preserve a nearby transverse zero. Injectivity proves nonvanishing for r≠0, and the L2 lower bound establishes the divergent normalized geometric cost.\n\nAfter arXiv-first searches, the cited composition, mapping, and parametrix results were verified in [Grubb, Chapter 7](https://web.math.ku.dk/~grubb/dist7n.pdf); coordinate invariance and off-diagonal smoothness in [Taylor's Short Course](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf); and the smooth layer construction in [Taylor's Dirichlet-to-Neumann paper, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof explicitly supplies the different exterior signs and Helmholtz specialization. The quoted C127 calculus appeals are historical source material whose required uses are supplied by sections 6a–6e and 7; no historical verdict or unsupported generic-phase assertion is used as a premise. No applicable hard prohibition was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified sections 1–9 sequentially and checked the source appendix. No critical errors or gaps were found. The statement is self-contained. The statements of facts 710f3a7e2925744b and c9b870abbc056ca4 support, respectively, existence of the fixed actual body with a transverse conormal zero and the stated endpoint countertest; neither introduces an unproven residual-narrowing premise.\n\nSections 1–3 correctly construct the divergence-free positive baseline, the supported continuous real-linear divergence lift, and the fixed finite phase decomposition. The single zero-integral condition suffices: the radial correction has zero total radial integral at each angle, and the angular primitive is periodic. Smooth support extensions, positivity margins, amplitude square roots, and every mixed-phase noncriticality condition are justified.\n\nSections 4–7 establish the complete fixed-load forward map, exact compensation, and the required observation estimates. The exterior layer signs give principal symbol -|xi|_g, while the outgoing/incoming comparison makes the entrywise imaginary part smoothing without assuming single-layer invertibility. The exact transpose identity and direct Fourier-shift calculation give the O(N^-2) oscillatory remainder uniformly for bounded C8 test families. The complete observation kernels supply those test bounds and superalgebraic decay of both first variations. The two factors of one half in the weak calculation and the second-order Taylor factor yield the claimed coefficient ±i/4.\n\nSections 8–9 correctly control the nonlinear remainder after normalization by epsilon_N=t_N^2/N. In particular, the normalized first-order term is bounded by t_N and the normalized remainder by C_r t_N N^6. These estimates prove S1–S2 and convergence in every fixed smooth geometry seminorm. The ambient diffeomorphisms preserve the required topology, connectedness, support, and observer separation. Boundary regularity and degree stability preserve a nearby transverse zero. Injectivity proves nonvanishing for r≠0, and the L2 lower bound establishes the divergent normalized geometric cost.\n\nAfter arXiv-first searches, the cited composition, mapping, and parametrix results were verified in [Grubb, Chapter 7](https://web.math.ku.dk/~grubb/dist7n.pdf); coordinate invariance and off-diagonal smoothness in [Taylor's Short Course](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf); and the smooth layer construction in [Taylor's Dirichlet-to-Neumann paper, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof explicitly supplies the different exterior signs and Helmholtz specialization. The quoted C127 calculus appeals are historical source material whose required uses are supplied by sections 6a–6e and 7; no historical verdict or unsupported generic-phase assertion is used as a premise. No applicable hard prohibition was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..7e2338fa604c8bf8de263d67d3701bb813315b87
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T061316Z_210ac2666700/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified sections 1–9 sequentially and checked the source appendix. No critical errors or gaps were found. The statement is self-contained. The statements of facts 710f3a7e2925744b and c9b870abbc056ca4 support, respectively, existence of the fixed actual body with a transverse conormal zero and the stated endpoint countertest; neither introduces an unproven residual-narrowing premise.\n\nSections 1–3 correctly construct the divergence-free positive baseline, the supported continuous real-linear divergence lift, and the fixed finite phase decomposition. The single zero-integral condition suffices: the radial correction has zero total radial integral at each angle, and the angular primitive is periodic. Smooth support extensions, positivity margins, amplitude square roots, and every mixed-phase noncriticality condition are justified.\n\nSections 4–7 establish the complete fixed-load forward map, exact compensation, and the required observation estimates. The exterior layer signs give principal symbol -|xi|_g, while the outgoing/incoming comparison makes the entrywise imaginary part smoothing without assuming single-layer invertibility. The exact transpose identity and direct Fourier-shift calculation give the O(N^-2) oscillatory remainder uniformly for bounded C8 test families. The complete observation kernels supply those test bounds and superalgebraic decay of both first variations. The two factors of one half in the weak calculation and the second-order Taylor factor yield the claimed coefficient ±i/4.\n\nSections 8–9 correctly control the nonlinear remainder after normalization by epsilon_N=t_N^2/N. In particular, the normalized first-order term is bounded by t_N and the normalized remainder by C_r t_N N^6. These estimates prove S1–S2 and convergence in every fixed smooth geometry seminorm. The ambient diffeomorphisms preserve the required topology, connectedness, support, and observer separation. Boundary regularity and degree stability preserve a nearby transverse zero. Injectivity proves nonvanishing for r≠0, and the L2 lower bound establishes the divergent normalized geometric cost.\n\nAfter arXiv-first searches, the cited composition, mapping, and parametrix results were verified in [Grubb, Chapter 7](https://web.math.ku.dk/~grubb/dist7n.pdf); coordinate invariance and off-diagonal smoothness in [Taylor's Short Course](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf); and the smooth layer construction in [Taylor's Dirichlet-to-Neumann paper, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof explicitly supplies the different exterior signs and Helmholtz specialization. The quoted C127 calculus appeals are historical source material whose required uses are supplied by sections 6a–6e and 7; no historical verdict or unsupported generic-phase assertion is used as a premise. No applicable hard prohibition was found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
158,932
{
  "verification_report": {
    "summary": "Verified sections 1–9 sequentially and checked the source appendix. No critical errors or gaps were found. The statement is self-contained. The statements of facts 710f3a7e2925744b and c9b870abbc056ca4 support, respectively, existence of the fixed actual body with a transverse conormal zero and the stated endpoint countertest; neither introduces an unproven residual-narrowing premise.\n\nSections 1–3 correctly construct the divergence-free positive baseline, the supported continuous real-linear divergence lift, and the fixed finite phase decomposition. The single zero-integral condition suffices: the radial correction has zero total radial integral at each angle, and the angular primitive is periodic. Smooth support extensions, positivity margins, amplitude square roots, and every mixed-phase noncriticality condition are justified.\n\nSections 4–7 establish the complete fixed-load forward map, exact compensation, and the required observation estimates. The exterior layer signs give principal symbol -|xi|_g, while the outgoing/incoming comparison makes the entrywise imaginary part smoothing without assuming single-layer invertibility. The exact transpose identity and direct Fourier-shift calculation give the O(N^-2) oscillatory remainder uniformly for bounded C8 test families. The complete observation kernels supply those test bounds and superalgebraic decay of both first variations. The two factors of one half in the weak calculation and the second-order Taylor factor yield the claimed coefficient ±i/4.\n\nSections 8–9 correctly control the nonlinear remainder after normalization by epsilon_N=t_N^2/N. In particular, the normalized first-order term is bounded by t_N and the normalized remainder by C_r t_N N^6. These estimates prove S1–S2 and convergence in every fixed smooth geometry seminorm. The ambient diffeomorphisms preserve the required topology, connectedness, support, and observer separation. Boundary regularity and degree stability preserve a nearby transverse zero. Injectivity proves nonvanishing for r≠0, and the L2 lower bound establishes the divergent normalized geometric cost.\n\nAfter arXiv-first searches, the cited composition, mapping, and parametrix results were verified in [Grubb, Chapter 7](https://web.math.ku.dk/~grubb/dist7n.pdf); coordinate invariance and off-diagonal smoothness in [Taylor's Short Course](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf); and the smooth layer construction in [Taylor's Dirichlet-to-Neumann paper, section 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). The proof explicitly supplies the different exterior signs and Helmholtz specialization. The quoted C127 calculus appeals are historical source material whose required uses are supplied by sections 6a–6e and 7; no historical verdict or unsupported generic-phase assertion is used as a premise. No applicable hard prohibition was found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
