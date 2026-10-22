# Prescribed finite C127 response with a finite-order geometric budget

Worker stage11r2a, R2A13. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED. No native verification is authorized or made.
The original reviewed C127 theorem retains its original credit. The new
assertion is the prescribed-response scaling and its geometric and uniformity
consequences below, not a new review of the historical theorem.

## Fixed physical data

Fix k>0 and d in S² before the geometry, and retain the sole incident field
p(x)=exp(ik d·x), with coefficient exactly one. Let D and B be nonempty
bounded open subsets of R³ with path-connected material, compact connected
smooth embedded one-sided complete boundary, and connected complete own
exterior. Assume closure(D) is compactly contained in B and the shell
B\closure(D) is connected. Put Γ=∂D and γ=dist(closure(D),∂B)>0.
All boundaries are C∞, with no restriction on handles or interior resonances.

Let U_D=p+s_D be the actual sound-soft total field on
G_D=R³\closure(D), with U_D=0 on Γ and outgoing s_D. Let ν point from
material into its own fluid, q=∂νU_D, H=div_Γν, E_D the complete outgoing
Dirichlet solution operator, and Λ_D=∂νE_D the complete exterior DtN.
Every far field uses FF4: v(rθ)=exp(ikr)v^∞(θ)/(4πr)+O(r^-2).

Fix one C127 profile: a real a∈C∞_c(U), and a real smooth phase φ on a
neighborhood of supp(a), where U is a fixed wall coordinate patch on which
q does not vanish. There is a fixed compact neighborhood K₀ of supp(a)
inside U on which |q|≥c_q>0 and |∇_Γφ|≥c_φ>0. Define

    J=Im(conjugate(q)∇_Γq),   e=∇_Γφ/|∇_Γφ|,
    r=div_Γ[a²|∇_Γφ|^-1(I-e⊗e)J],
    V=(i/4)E_D[r/conjugate(q)].

Assume that this GIVEN generated r is nonzero. The supported divisions and
products extend by zero away from U. The result does not select a profile
for an arbitrary r and does not provide both signs of a direction.

Use the strong fixed-observation norm of original C127. More explicitly,
fix σ>0, a compact real collar K of the ENTIRE ∂B in G_D, a smooth
outward offset Γ′ of Γ lying strictly inside B and outside the deformation
support, and η>0 with dist(K,Γ′)>2η. Put

    K_σ={ζ∈C³: ζ·ζ=1, |Im ζ|≤σ},
    K_η^C={x+iy: x∈K, |y|≤η},
    ||v||_X=sup_(K_σ)|v^∞|+sup_(K_η^C)|v|.

The complex dot is bilinear. The last term is the holomorphic extension
of the actual outgoing representation on Γ′. It is not a physical field
inside material. All real points of K remain in the true common fluid.
The collar and complex width can be shrunk once at the outset, and are
then fixed. This X controls the entire ∂B value and same-oriented normal
trace in every fixed C^j norm by fixed Cauchy estimates.

For a positive integer N set, on the whole Γ,

    h_N=a cos(Nφ),
    g_N=Hh_N²+2h_N Re(Λ_D(qh_N)/q),
    ρ(t,N)=t h_N+(t²/2)g_N.

Both profiles are real and supported; g_N retains the FULL outgoing DtN.

## Prescribed-scale statement

For every nonnegative integer m put

    M=max{m,6},   Q=2M+3,   δ_m=1/Q,
    β_m=(M-m+1)/Q.

There are fixed finite constants C,A_0,…,A_M and ε₀>0 such that for
EVERY real 0<ε<ε₀ the explicit choices

    N(ε)=ceil(ε^(-1/Q)),   t(ε)=sqrt(εN(ε)),
    ρ_ε=ρ(t(ε),N(ε))

give a finite smooth real normal graph with lawful complete material
D_ε, satisfying

    ||(U_Dε-U_D)-εV||_X ≤ C ε^(1+1/Q),                 (1)
    ||ρ_ε||_(C^j(Γ)) ≤ A_j ε^((M-j+1)/Q),  0≤j≤M.   (2)

In particular (2) gives the requested C^m bound with exponent β_m>0.
The difference in (1), not the total field separately, is outgoing.
Neither ε nor t changes the incident coefficient.

The complete material, boundary, and own exterior of D_ε are the images
of those of D under a smooth compactly supported ambient isotopy which
fixes a neighborhood of ∂B. The connected shell is carried to the new
connected shell. The gap is at least γ/2. Fix at the outset a sufficiently
small r₀>0 with 4r₀ below a tubular radius of Γ and with the deformation
collar contained inside Γ′ and B. The smallness thresholds in the proof
ensure reach(∂D_ε)≥r₀ for all ε<ε₀. Every original CB condition is
retained, and simple connectivity is preserved if present at the base.

The field V is nonzero. After decreasing ε₀,

    (||V||_X/2)ε ≤ ||U_Dε-U_D||_X ≤ (3||V||_X/2)ε.

Thus these are distinct finite physical shapes with responses comparable
to the prescribed scale, not a formal rescaling of an old sequence.
For the fixed nonzero profile there is also c>0 such that

    c ε^((M+1)/Q) ≤ ||ρ_ε||_C⁰ ≤ A_0 ε^((M+1)/Q).     (3)

Consequently this is a Hölder cost, not a linear-cost correction.
The constants depend on the fixed D,k,d, observation/gap/collar data,
profile seminorms, and the chosen finite m. No numerical values or
uniformity in a degenerating base geometry or gap are asserted.

## Low orders and a known transverse conormal zero

For m=0 and m=1 the SAME conservative choice M=6 gives

    δ=1/15,  β_0=7/15,  β_1=2/5,
    ||ρ_ε||_C²=O(ε^(1/3)),  ||ρ_ε||_C⁶=O(ε^(1/15)).

Thus the low-order claims actually pay stronger geometry. Small C⁰
norm alone is not asserted to preserve embeddings, and small C¹ norm
alone is not asserted to give a uniform reach or conormal C¹ continuity.

Suppose in addition that a specified y₀∈Γ has q(y₀)=0 and the real
linear derivative D_Γq(y₀):T_y₀Γ→R² is invertible. Native fact_id
9c6765dbbdd8695f supplies the actual scalar conormal pullback map,
continuously Fréchet differentiable from a fixed small C⁶ ambient
displacement ball to C¹(Γ). Its use, including the physical normal
factor, is detailed in P.md. For the maps Ψ_ε realizing our normal graphs,

    ||q_Dε∘Ψ_ε-q||_C¹ ≤ C_q ε^((M-5)/Q).             (4)

In a fixed sufficiently small chart about y₀ there is a unique nearby
zero y_ε of that scalar pullback; it is transverse and its coordinate
distance from y₀ is O(ε^((M-5)/Q)). The corresponding physical zero is
Ψ_ε(y_ε). A fixed finite collection of known transverse zeros persists
by taking the minimum threshold. No assertion about all other q zeros
is made. In particular fact_id 710f3a7e2925744b may supply its specified
two actual finite-positive-channel zeros, after that physical D is fixed;
it does not assert that every zero of that D is transverse.
The sufficient order six is the accepted continuity scope, not a claim
that six is optimal.

## Uniformity for supplied compact profile families at the same base

Here is the precise additional family scope proved in P.md. Keep D,B,k,d,
X, all geometric collars and a fixed compact support K₀⊂U unchanged.
Let λ run over a compact subset P of a finite-dimensional Euclidean
space. Supply real smooth profiles a_λ,φ_λ, with supp(a_λ)⊂K₀, phases
defined on one fixed neighborhood U₀ of K₀, and

    inf_(U₀)|q|≥c_q>0,
    inf_(λ∈P,y∈U₀)|∇_Γφ_λ(y)|≥c_φ>0.

For the chosen M require uniform finite spatial seminorm bounds through
some order R≥max{M+4,R_osc}. Here R_osc is a fixed finite order sufficient
for the original C127 order-minus-one oscillatory remainder O_L²(N^-2)
and its nonstationary cross terms on the fixed atlas. Original C127
specifies finite-seminorm dependence but does not print a numerical
R_osc; no minimal derivative count or explicit dependence on R_osc is
claimed here. A jointly smooth family on a neighborhood of P×closure(U₀)
has all the finite bounds needed. No parameter derivatives are needed
for the uniform norm estimates themselves.

Then (1)–(2), the same N(ε), t(ε), the same ε₀, and the stated gap,
reach, and optional (4) hold uniformly in λ, with r_λ,V_λ substituted.
This follows by tracking the finite seminorms in the original proof,
including the full observation kernels, not by taking a supremum of
uncontrolled pointwise constants. If λ↦(a_λ,φ_λ) is continuous in the
required finite seminorms, then λ↦ρ_(ε,λ) and its actual observations
are continuous for each fixed ε. For a smooth family they are smooth
at fixed ε. If r_λ≠0 for every λ and this parameter continuity holds,
compactness gives min_λ||V_λ||_X>0 and the response comparability is
uniform. Without that condition the upper error statement still holds,
but no uniform nonzero response size is asserted.

This is uniformity for SUPPLIED profiles on one fixed physical base.
It does not choose profiles from arbitrary target data, control a growing
number of profiles, invert a response map, move the base D or observation
B, or remain uniform as q/phase nondegeneracy or geometric gaps vanish.

## Selection and endpoint limitations

The integer choice N(ε) is generally discontinuous at its frequency
switches. The corresponding shape is piecewise smooth in ε and extends
continuously to ρ_0=0 in C^M, but continuity at positive switch values
has not been obtained and cannot be inferred from (1)–(2). No degree
argument depending on a continuous ε-selection is furnished.
At a fixed ε the common integer is independent of λ, so the family
continuity just stated is a different, valid assertion.

For fixed M this power-law family does not in general converge in C∞.
It does converge in the stated finite norms; every individual shape is
C∞. The historical source-norm sequence had a different, stronger
all-finite-orders convergence property, which is not transferred here.

There is no whole zero wall, signed or arbitrary-r realization, target
inverse, cumulative iteration, infinite-step legal limit, or equal-FF4
pair in this result. A summable sequence of the displayed upper costs
at uniformly controlled fixed data is an arithmetic consequence only;
the needed uniform moving-base hypotheses and target choice are not
provided. The original complete CB problem remains open.
