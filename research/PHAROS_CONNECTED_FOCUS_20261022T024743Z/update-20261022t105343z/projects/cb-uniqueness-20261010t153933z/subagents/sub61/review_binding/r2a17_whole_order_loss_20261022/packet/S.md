# R2A17 — prescribed physical response with a loss of Gevrey order

Worker stage11r2a; execution_backend: PHAROS; 2026-10-22 UTC.
Status: **AUTHOR_UNVERIFIED. One integrated candidate; no gate.**
The assignment permits a fixed-body theorem. That is the scope here:
the base body does not vary over a Gevrey ball. The theorem applies
to every fixed body satisfying the following physical hypotheses,
and to arbitrary orders 1<s<s_+.

## Independent physical data, supports and profile space

Fix k>0, d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
Fix a legal CB material D in R³: it is nonempty, bounded, open and
path connected; its complete boundary Γ is compact, connected,
embedded, one-sided and C∞; its complete own exterior is connected.
Its actual field U_D=p+s_D is zero on Γ, solves (Δ+k²)U_D=0 in
the complete own exterior, and has outgoing scattered part. The
normal ν points from material into fluid. Set q=∂νU_D and H=div_Γν.

Assume Γ has a real analytic open patch with an actual transverse
zero x_* of q. The distant wall need only be C∞. Fix an analytic
geometric chart X_0:V→Γ on this patch, compactly nested real
coordinate domains V_out⊂⊂V_mid⊂⊂V, and a positive normal collar
thickness. They contain all supports below with positive margins.
The analytic bounds for the actual q, and hence the analytic nature
of its real coordinate inverse, are proved in P.2–P.3; they are not
assumptions about a freely prescribed density.

The smooth real map Q=(Re(q∘X_0),Im(q∘X_0)) is a diffeomorphism
on a neighborhood of the closure of V_mid, after choosing these
nested domains inside its transverse chart. Fix a disk W_+={|z|<R_*}
in its image, with a strictly larger image neighborhood, such that
Z=Q^{-1} maps its closure into V_out with a positive margin. All
singular-value and image margins refer to this actual map. Put
x(z)=X_0(Z(z)), μ(z)=sqrt(det(Dx(z)^T Dx(z))) and dS=μ(z)dz.
Thus q(x(z))=z_1+i z_2 exactly. Fix, before choosing a profile,

    0<a<a_0<a_1<b_1<b_0<b<R_*,
    A={a<|z|<b}, A_0={a_0<|z|<b_0}, A_1={a_1≤|z|≤b_1}.

Their wall preimages are intended when support is stated on Γ.
No change of these annuli during the construction is allowed.

For a function on a real d-dimensional coordinate domain O define

    |f|_{v,r;O}=Σ_{β∈N^d} r^{|β|}/(|β|!)^v
                                      ||∂^β f||_{L∞(O)}.       (S1)

For components, take the sum of their norms. A supported function
has smooth zero extension. Fix 1<s<s_+, a positive profile width
ρ, and a finite bound M≥0. The independent profile ball consists
of every real r∈C∞(Γ) for which

    supp r⊂x(A_1),  |r∘x|_{s,ρ;W_+}≤M,
    ∫_Γ r dS=∫_{W_+} μ(z)r(x(z))dz=0.                         (S2)

This is actual-area compatibility. This class is not defined as the
range of a response operator or as a previously generated image.

Fix also any legal CB material B with closure(D)⊂B and connected
shell B\closure(D), a compact real collar K of the ENTIRE ∂B in
the fluid of D, an outward offset Γ' of Γ strictly inside B, and
η_o>0 so that dist(K,Γ')>2η_o and the entire complex tube
K^C_{η_o}={y+iv:y∈K, |v|≤η_o} has a source-free open enlargement.
Fix σ_o>0 and the whole compact complex quadric region
Q_{σ_o}={ζ∈C³:ζ·ζ=1, |Im ζ|≤σ_o}. The dot is bilinear. Define

    ||v||_X=sup_{K^C_{η_o}}|v|+sup_{Q_{σ_o}}|F_v|,
    v(Rω)=exp(ikR)F_v(ω)/(4πR)+O(R^{-2}).                       (S3)

This is the full complex collar/FF4 norm. No part of either compact
is removed. Cauchy estimates on a smaller real collar give every
fixed whole-∂B value and same-normal derivative seminorm.

The complete outgoing Dirichlet solver on D is E_D; its actual
material-normal derivative is Λ_D. Fixed physical constants include
K_*=||A_D^{-1}|| for the COMPLETE truncated weak problem with its
full outgoing sphere map, finite trace-lift and chart norms, the
reference tube and separation radii, and the finite fixed-body
calculus constants in native fact 91c17995419db195. No complementary
or projected inverse replaces K_*.

## Candidate theorem

For the data above there are positive constants δ_0, ρ_+, c, b, C
and N_0, constructed in P.md before ε is chosen. Constants may
depend on this fixed finite design, s,s_+,ρ, its actual q chart,
all source/observer margins, and the finite phase cover. They are
uniform for r in (S2) after inserting the displayed amplitude factor

    λ=1+2M/δ_0.                                               (S4)

There is one fixed finite list of phases φ_j(z)=κ_j·z, with all
κ_j≠0 and κ_i±κ_j≠0 on overlapping supports. For each r in (S2)
and sign ε_s∈{+1,-1}, P.4 constructs real supported Gevrey-s
amplitudes a_j^{ε_s}, with norms bounded by C sqrt(λ), such that

    K^{ε_s}=Σ_j(a_j^{ε_s})² |∇_Γφ_j|^{-1}(I-e_j⊗e_j),
    e_j=∇_Γφ_j/|∇_Γφ_j|,
    div_Γ(K^{ε_s} Im(conj(q)∇_Γq))=ε_s r.                     (S5)

For each positive integer N form the SINGLE finite carrier and
COMPLETE compensator on the original actual wall:

    h_N^{ε_s}=Σ_j a_j^{ε_s}cos(Nφ_j),
    g_N^{ε_s}=H(h_N^{ε_s})²
                  +2h_N^{ε_s}Re[Λ_D(qh_N^{ε_s})/q].           (S6)

The quotient is evaluated in the fixed nonzero-q annulus and
extended by zero after multiplication. Every mixed carrier term is
included. No diagonal replacement of g_N is made.

Put A=max(1,2/c), L=log(1/ε), and, for 0<ε<e^{-1}, set

    N(ε)=ceil((A L)^s),  t(ε)=sqrt(ε N(ε)),
    ρ_ε^{ε_s}=t h_{N(ε)}^{ε_s}+(t²/2)g_{N(ε)}^{ε_s}.           (S7)

For every requested accuracy η>0 and every 0<α<1/2, P.7 gives an
explicit finite L_* and ε_*=exp(-L_*), using the named constants,
such that EVERY 0<ε≤ε_* gives an actual legal graph D_{ρ_ε^{ε_s}}
and

    ||(U_{D_{ρ_ε^{ε_s}}}-U_D)/ε
                   -ε_s(i/4)E_D[r/conj(q)]||_X ≤ η,            (S8)
    |ρ_ε^{ε_s}∘X_0|_{s_+,ρ_+;V_out}
                           ≤ C_G λ ε^α →0.                    (S9)

The graph vanishes off one fixed compact subset of x(A), so the
original wall is unchanged near x_*. The perturbed actual conormal
has a transverse zero near x_*, proved by the native C6→C1 physical
continuity and the explicit smallness threshold. The whole material,
wall, own exterior and shell connectedness, the fixed positive gap
to B, and all topology are preserved by an ambient isotopy.

More precisely, before choosing L_*, the entire error is bounded by

    C_1 sqrt(λ) ε^{-1/2}N^{1/2}exp(-cN^{1/s})
               +C_2 λ/N+C_3 λ^{3/2}sqrt(ε)N^{13/2},            (S10)

provided N≥N_0 and sqrt(λε)N^{7/2}≤c_T, where c_T>0 is a fixed
actual Taylor-ball constant. The first term uses only an upper
estimate on the actual first variation. No useful lower bound,
monotonicity or chosen subsequence for its size is assumed.

## Scope and attribution

This would be a prescribed-amplitude strengthening at ONE fixed
actual base of the accepted subsequence response in native fact
91c17995419db195. Its repaired full calculus, sign i/4, mixed-phase
remainder and actual forward Taylor ball are reused at that exact
fixed-body scope. Native facts 710f3a7e2925744b and
9c6765dbbdd8695f provide the physical finite analytic-patch example
and the finite-order physical continuity, respectively.

R2A16 candidate 58d4591043c22a62 is not a predecessor fact. The
entire local factorial input needed here is reproved inside P.1–P.3,
specialized to the fixed analytic patch. It includes the nonzero
global H1/2 input and all conormal terms. There is no assertion of
uniformity over a moving base ball, a degenerating neck parameter,
or a collapsing q chart. A perturbed body is of order s_+, so this
is not a same-order self-map. A changing-order iteration would need
new uniform estimates, a fixed final width, actual target costs and
summable geometry. None is supplied here.

The result does not put an actual target in (S2), give a bounded
inverse per unit response, close a second complete zero wall, or
construct two distinct legal CB bodies with identical original-p
full complex FF4 data. The original problem remains unresolved.
