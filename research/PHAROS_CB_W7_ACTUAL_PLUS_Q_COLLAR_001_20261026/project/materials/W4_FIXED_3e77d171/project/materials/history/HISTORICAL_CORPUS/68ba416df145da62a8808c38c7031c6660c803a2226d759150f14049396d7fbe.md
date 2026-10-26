---
fact_id: 91c17995419db195
problem_id: cb-uniqueness-20261010t153933z
author: stage11a
predecessors: [710f3a7e2925744b, c9b870abbc056ca4]
glossary_introduces: {}
external_refs: [{"key": "Grubb-dist7n", "authors": ["Gerd Grubb"], "title": "Distributions and Operators, Chapter 7: Pseudodifferential operators on open sets", "arxiv": null, "year": 2009, "cited_for": "Theorem 7.5; Theorem 7.13(1),(3); Theorem 7.18(1); Corollary 7.19(1): compactly localized Sobolev mapping, classical (1,0) composition with order remainder, and elliptic parametrices. Proofs read. Actual global surface and finite-family derivative bounds supplied in P sections 6a-6d.", "paper_id": "Grubb-dist7n", "url": "https://web.math.ku.dk/~grubb/dist7n.pdf", "version_sha256": "f67d41781d8c824a94178e59a538c5fe40a7f00a8d8cedafb4dacea2e1214bc8"}, {"key": "Taylor-dton", "authors": ["Michael Taylor"], "title": "The Dirichlet-to-Neumann Map and Fractal Variants", "arxiv": null, "cited_for": "Section 2.2, equations (2.2.1)-(2.2.9), printed pp.12-13: smooth Laplace layers and local DtN construction. The distinct exterior normal, fundamental-solution sign, Helmholtz correction, resonant single layer, and smoothing global exterior term are derived in P section 6b.", "paper_id": "Taylor-dton", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf", "version": "112-page current author PDF retrieved 2026-10-22; URL path is not a revision date", "version_sha256": "925ea1721e03b58353c3ad677ef0d62553fc25459bb2a44f372c4a9f5fd86144"}, {"key": "Taylor-psidolect", "authors": ["Michael Taylor"], "title": "Short Course on Pseudodifferential Operators", "arxiv": null, "cited_for": "Chapter I section 8 equations (8.1)-(8.2), smooth coordinate and cotangent principal-symbol invariance; section 1 equations (1.21)-(1.24), off-diagonal smoothness. Supplementary composition/parametrix discussion read, with numbered carrying inputs from Grubb.", "paper_id": "Taylor-psidolect", "url": "https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf", "version": "Current author download exactly matches shared project copy named 20220620", "version_sha256": "2155a6db9f56ec76f84285005902c4071d132950829dd9ebfda82a8653937475"}, {"key": "local-C127-candidate002", "authors": ["Rethlas project, continuation_127 / CB_NEXT_05 / topology_T032"], "title": "Complete compensated response of one actual sound-soft wall", "year": 2026, "cited_for": "Original candidate002 PROOF sections 1-3 and 7-9: fixed actual original-plane forward inverse, complete X observation and Taylor ball, exact compensation, nonlinear costs, exact-image and moving-observer scope. The response strategy is historical. For this N37 use the new integrated P sections 6a-6e and 7 supply all former section 4/dependency item 4 calculus and uniform remainder appeals and section 5 full-observer transfer. The original generic-phase theorem is not separately asserted or promoted.", "commit": "821773b2f62ab669a6ceef19759acc3b1618e1f9", "proof_git_blob": "18f326cfaa658d1f9a440cbe4699fc4ec1fae317", "proof_path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/PROOF.md", "proof_sha256": "d83c48b59073584e6be2c9e33d98b8c094cc1ee35d691bf37261389420e24074", "repository": "materials/rethlas-history-20261021/repository.git", "review_scope": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/REVIEW_COVERAGE.md at the same commit; candidate002 separately bound R1/R2 addenda, service NOT_SUBMITTED, NOT_FORMALIZED. No original review accepts N37's new claims.", "source_type": "Unpublished historical mathematical manuscript, exact original source appended", "statement_git_blob": "ae1c02d21f836ab620811dbd27de411315c11718", "statement_path": "research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_127/CB_NEXT_05/topology_T032/candidate002/STATEMENT.md", "statement_sha256": "a9e8fb919c65911d21be19534339df63f7eae01ab5add7f18d77f8d10be2cbc7"}]
---

## statement
# Annular phase-vortex control by one actual compensated wall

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

## proof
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
