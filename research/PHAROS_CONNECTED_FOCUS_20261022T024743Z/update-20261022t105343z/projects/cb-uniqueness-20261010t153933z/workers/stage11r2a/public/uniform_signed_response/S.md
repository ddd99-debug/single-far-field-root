# Uniform signed response on an independently specified actual shape neighborhood

Worker stage11r2a, continuation R2A14. Execution backend: PHAROS.
AUTHOR_UNVERIFIED. This is one integrated candidate; no gate is assigned.
The frozen R2A13 and N37 packets are credited as strategies, not accepted
predecessors. The new uniform estimates are proved in P.md.

## Physical data and domains, specified before the realization

Fix k>0 and d in S², and keep p(x)=exp(ik d·x), with coefficient one.
A legal CB material is a nonempty bounded path-connected open subset of
R³, with connected compact C∞ embedded one-sided complete boundary and
connected complete own exterior. Fix ONE finite actual legal material
D_* and one transverse zero x_* of its actual material-normal conormal
q_*=∂νU_*, where U_*=p+s_* is its sound-soft total field. Such a fixed
body exists by fact_id 710f3a7e2925744b, parts B/E. In that fact the
actual conormal is called g; it is not that fact's adjoint q. Fix its
small parameters, including the strictly positive channel width, once.
There is no uniformity as these construction parameters degenerate.

Put Γ_*=∂D_*. Choose a smooth reference inverse coordinate
κ_*: {|z|<R_3}→Γ_* with q_*(κ_*(z))=z=z_1+i z_2 and κ_*(0)=x_*.
Choose 0<R_2<R_3, and radii

    0<a<a0<a1<b1<b0<b<R_2.

All closed disks used below have a strict margin inside the next larger
disk. Put A={a<|z|<b}, A0={a0<|z|<b0}, and
A1={a1≤|z|≤b1}. Choose a smooth nonnegative radial χ compactly
supported in (a,b) and equal to one near [a0,b0]. These are fixed
coordinate domains, not sets selected by the subsequent construction.
Write κ_*^*dS_*=μ_*(z) dz_1 dz_2, with μ_*>0.

Fix a legal CB observer B with closure(D_*) compactly contained in B
and connected shell B\closure(D_*). Put
γ_*=dist(closure(D_*),∂B)>0. Fix a complete smooth outward offset
Γ^dagger of Γ_* inside B. Choose a two-sided reference deformation
tube strictly inside Γ^dagger and a smaller positive tubular radius.
Fix a compact real collar K of the ENTIRE ∂B, outside Γ^dagger, and
η>0 with dist(K,Γ^dagger)>2η, with a strict remaining margin.
Fix σ>0 and the compact complex observation sets

    Q_σ={ζ∈C³: ζ·ζ=1, |Im ζ|≤σ},
    K_η^C={x+i y: x∈K, |y|≤η}.

The complex dot is bilinear. For an outgoing field v define

    ||v||_X=sup_(Q_σ)|F_v|+sup_(K_η^C)|v|,
    v(Rω)=exp(ikR)F_v(ω)/(4πR)+O(R^-2).

The second term is the holomorphic outgoing representation across a
fixed source-free region. A slightly smaller real collar is used for
Cauchy derivative estimates. The observer, these domains, and X do not
move. X controls both complete ∂B traces in every fixed spatial C^j norm.

Here is a conservative FINITE regularity budget. Fix a requested
integer m≥0. Let R_src be a fixed finite derivative count sufficient
for the order-minus-one localized oscillatory estimate in original
C127 candidate002 P §4, including its symbol/amplitude/phase/test
seminorms. That source leaves this count implicit. It is the sole
unnumbered source count below, independent of bodies and targets.
Set

    M=max{m,6},       Q=2M+3,       L=M+3,
    R=max{8,R_src},   T=M+2R+16,    S=12T+100.             (D1)

The large integers T,S are sufficient, not optimal. P §§1–3 gives the
finite derivative ledger; no hidden derivatives of a target above T
or of a base above S enter the uniform constants.

Use the fixed reference normal extension

    Ψ_f(y+sν_*(y))=y+[s+β(s)f(y)]ν_*(y)

in the reference tube and the identity elsewhere, with one fixed smooth
cutoff β=1 near zero. Let ι_f=Ψ_f|Γ_* and D_f=Ψ_f(D_*). For one
δ>0 chosen from the fixed reference data and (D1), define

    B_S(δ)={f∈C∞(Γ_*;R): ||f||_(C^S(Γ_*))<δ}.           (D2)

This is a full relative finite-regularity neighborhood among smooth
normal graphs. It is not the image of any realization map. All its
bodies are legal, lie inside Γ^dagger, have gap at least 3γ_*/4, and
have reach at least 2r0 for a fixed r0>0. Their complete forward
inverse is uniformly bounded, as proved from the reference inverse.

For f∈B_S(δ), let U_f be the actual same-p total field, ν_f its
material normal, q_f=∂ν_f U_f, H_f=div_Γf ν_f, and E_f,Λ_f the
complete outgoing exterior Dirichlet solution and material-normal DtN.
Define on the reference disk

    F_f(z)=q_f(ι_f(κ_*(z))),
    κ_f(z)=ι_f(κ_*(F_f^-1(z))),       |z|<R_2.           (D3)

After choosing δ sufficiently small, F_f^-1 in (D3) is the unique
inverse taking values in the reference disk. In particular
q_f(κ_f(z))=z exactly. Write κ_f^*dS_f=μ_f(z) dz_1 dz_2.
The positive metrics, μ_f, their inverses, and the needed derivatives
are uniformly bounded. On closure(A), |q_f|≥a and

    J_f=Im(conjugate(q_f)∇_Γf q_f),     |J_f|≥c_J>0.    (D4)

The chart has one transverse actual zero at κ_f(0); no assertion about
all zeros on the complete wall is made.

For a prescribed finite R0>0, the target domain is the independently
specified symmetric ball

    R_T(R0)={rhat∈C∞_c({|z|<R_2};R):
       supp(rhat)⊂A1, ∫rhat μ_* dz_1 dz_2=0,
       ||rhat||_C^T≤R0}.                                (D5)

Its transport to the actual wall is the AREA-DENSITY transport

    r_f(κ_f(z))=(μ_*(z)/μ_f(z))rhat(z),                 (D6)

extended by zero. Thus supp(r_f)⊂κ_f(A1) and ∫Γf r_f dS_f=0
exactly. The finite C^T norms in (D5) and the corresponding transported
norms are uniformly equivalent. In particular this covers a full
bounded functional ball in a zero-actual-area-mean annular class.
Plain scalar composition without the density factor is not used.

## Candidate uniform realization

There exist a fixed finite number P of carriers, fixed real covectors
ξ_1,…,ξ_P in the z-plane with fixed positive rescalings, a number
λ≥1, constants C,A_0,…,A_M, and ε0>0, depending only on the fixed data,
m,R_src,R0, with the following properties for ALL f∈B_S(δ),
rhat∈R_T(R0), and 0<ε≤ε0.

On each actual annulus set φ_(f,j)(κ_f(z))=ξ_j·z. There are real
amplitudes a_(f,rhat,j), smoothly supported inside κ_f(A), with
uniform C^T bounds. They are chosen by the explicit finite positive
coefficient formula in P §4, continuously in (f,rhat). Their tensor
identity is

    Σ_j a_j² |∇φ_j|^-1(I-e_j⊗e_j)
         =λ K_(0,f)+L_(f,rhat),                         (R1)
    e_j=∇φ_j/|∇φ_j|,
    div_Γf(K_(0,f)J_f)=0,
    div_Γf(L_(f,rhat)J_f)=r_f.

K_(0,f) is positive semidefinite, smooth and compactly supported in
κ_f(A), and positive definite on κ_f(A0). The same λ K_(0,f) works
for the entire signed target ball. The finite covectors are chosen
before f,rhat,ε, and every individual and mixed phase satisfies a
common noncritical lower bound on its relevant supports:

    |∇φ_j|≥c_φ,     |∇(φ_i±φ_j)|≥c_mix   (i≠j).        (R2)

Use the REAL carrier frequency and amplitude

    τ(ε)=ε^(-1/Q),       t(ε)=sqrt(ε τ(ε)),
    h=Σ_j a_j cos(τφ_j),
    g=H_f h²+2h Re[Λ_f(q_f h)/q_f],
    ρ_(ε,f,rhat)=t h+(t²/2)g.                           (R3)

There is no integer or periodic-angle condition on φ_j: each is a
single-valued linear function of the real coordinates of q_f.
All quotients occur on a fixed nonzero-q neighborhood of the support
and extend by zero after multiplication by h. In particular no division
is performed at the actual zero. g is the ONE TOTAL compensator of h.

The whole normal graph of ρ over Γ_f bounds a finite C∞ legal
material D_(ε,f,rhat), with the SAME coefficient-one plane. It is the
image of the entire D_f by a smooth ambient isotopy supported inside
Γ^dagger and fixing B. Material, entire boundary, own exterior, and
the shell in B retain their connectedness and topology. Uniformly,

    gap(D_(ε,f,rhat),∂B)≥γ_*/2,     reach(∂D_(ε,f,rhat))≥r0,

    ||U_(D_(ε,f,rhat))-U_f
              -ε(i/4)E_f[r_f/conjugate(q_f)]||_X
                            ≤C ε^(1+1/Q),              (R4)

    ||ρ_(ε,f,rhat)||_(C^j(Γ_f))
                   ≤A_j ε^((M-j+1)/Q),   0≤j≤M.        (R5)

The same estimates hold after pulling graph functions to Γ_* by ι_f,
with adjusted uniform constants. Taking rhat and -rhat gives BOTH
signs individually as increments from U_f. No subtraction of two
physical responses is used as a physical signed control.
If rhat≠0, the limiting direction is nonzero by complete outgoing
injectivity. No uniform lower response norm is asserted on (D5), which
contains zero and directions with arbitrarily small observation norm.
The target-radius dependence can be bounded explicitly:
λ=1+C_bal R0, C=C_* λ^(3/2), and A_j=C_(j,*)sqrt(λ)
are sufficient, after including
ε0≤λ^(-Q/(2(M-2))) among the geometric thresholds.
The starred constants and C_bal depend on the fixed reference data
and finite orders, not on R0 or on a particular target.

## Exact continuity range

Set ρ_(0,f,rhat)=0. The selection (R3), pulled to Γ_*, is jointly
continuous into C^M for

    [0,ε0] × B_S(δ) × R_T(R0)

using C^S and C^T on the latter factors. For each fixed smooth f,rhat
it is smooth in ε>0. At zero it satisfies the uniform anchored bounds
(R5). For any fixed f,rhat, and uniformly over their entire domains,
one also has the pairwise estimates

    ||ρ_(ε,f,rhat)-ρ_(ε',f,rhat)||_C^j
       ≤C_j |ε-ε'|^((M-j+1)/(Q+1)),  0≤j≤M.            (R6)

At a fixed f, target dependence is uniformly Lipschitz:

    ||ρ_(ε,f,rhat)-ρ_(ε,f,shat)||_C^j
       ≤C_j ε^((M-j+1)/Q)||rhat-shat||_C^T.             (R7)

The realized full X increments are jointly continuous as well.
No derivative at ε=0 is claimed. This continuous choice is obtained
by proving the same estimates for every real τ≥1; it does not
interpolate two uncompensated physical fields at integer switches.

## Actual zero and transport at the next body; derivative loss

Let Θ be the ambient map realizing ρ, and put D'=Θ(D_f).
On the fixed disk the actual scalar pullback obeys

    ||q_(D')∘Θ∘κ_f-z||_C^1
                     ≤C ε^((M-5)/Q).                  (R8)

It has a unique transverse zero near z=0, displaced by at most the
right side. The chart with q_(D')=z persists on a slightly smaller
fixed disk still containing closure(A), with uniform first-order
invertibility and the same positive q/J margins there. If κ' is that
chart and κ'^*dS'=μ' dz_1 dz_2, the exact next-base transport is

    r'(κ'(z))=(μ_f(z)/μ'(z))r_f(κ_f(z))
             =(μ_*(z)/μ'(z))rhat(z).                   (R9)

It preserves the same support labels and zero actual area mean.
This transports the chosen class, not an arbitrary physical residual.

There is an explicit regularity LOSS in this one-step theorem:
inputs use C^S/C^T, while the uniformly small output is in C^M.
The new body always remains in a fixed independently specified C^6
shape neighborhood, with the stated inverse, zero, gap and reach
margins. The theorem DOES NOT assert that it remains in B_S(δ).
To apply the same high-order uniform constants at a later step, that
later actual base must again satisfy (D2), and its target must satisfy
(D5). No invariance of that high-order ball, cumulative iteration, or
C∞ limiting wall follows from (R5) or (R8). One may request any larger
finite m in advance, obtaining the corresponding larger T,S; this is
not a same-norm iteration theorem.
Indeed P §10 proves that, at the fixed reference base and a fixed
allowed target (even zero), this schedule has C^j graph norm bounded
below by c_j ε^((M+1-j)/Q) for every fixed j≥1 and all sufficiently
small ε. Its C^S norm diverges. Thus invariance
of (D2) is false for this particular selection, not merely omitted.

There is no target matching, closed-range result, full physical inverse,
second zero wall, or equal-FF4 pair. Fact_id c9b870abbc056ca4 still
excludes an automatic exact-root conclusion when B is a sphere or in
its stated strong analytic neighborhood. The original CB problem
remains open. This candidate's complete new proof has not been gated.
