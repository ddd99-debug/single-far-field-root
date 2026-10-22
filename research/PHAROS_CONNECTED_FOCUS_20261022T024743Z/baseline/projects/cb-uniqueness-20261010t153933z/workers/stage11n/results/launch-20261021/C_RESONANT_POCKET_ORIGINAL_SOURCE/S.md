# A complete outer-wall obstruction for the actual C050 resonant pocket

Worker stage11n, round25. PHAROS. AUTHOR_UNVERIFIED.
No fact_submit is authorized or performed. This is outcome (iii) of TASK.md,
with the exact scope below, not a fact or a general CB uniqueness theorem.

## Physical objects and the selected finite-dimensional family

Fix k>0 and d in S² first. The incident field is always
p_d(x)=exp(ik d·x), with coefficient exactly one. For a smooth bounded obstacle
D with connected exterior, U_D=p_d+s_D denotes its complete sound-soft total
field, with outgoing s_D and FF4 convention

    s_D(rθ)=exp(ikr) F_D(θ;d,k)/(4πr)+O(r^-2).

A legal CB body has path-connected material, connected complete compact
embedded one-sided smooth boundary, and connected own exterior. Handles are
permitted. All traces below concern the actual field on its own fluid.

Let x₁ be the first positive zero of j₁(z)=(sin z-z cos z)/z². Set

    R=x₁/k,  L=R+1/k,  ρ=L+π/(2k),  a=(ρ-L)/4,  T=ρ+4a.

Write x=rω, and define

    A(ω)=∏(1-ω_j²),
    C_ε={R<r<L : (r-R)(L-r)A(ω)>ε²}.

This is ONE material body with ONE nearly enclosed fluid pocket and six
strictly positive passage components. It is not a single-aperture geometry.
Take a fixed radial C∞ cutoff χ equal to 1 for
r≤R+(L-R)/4 and to 0 for r≥R+(L-R)/2. For a real symmetric 3×3 matrix B put

    T_B(x)=x+χ(|x|)Bx.

The small matrix norm bound used below ensures that T_B is a global
diffeomorphism. For any proper rotation O, the inner candidate is

    D_-(ε,B,O)=O T_B(C_ε).

Let

    q(ω)=(5/2)∑ω_j⁴-3/2,
    K_η={rω : 0≤r<ρ+ηq(ω)},
    Ψ_η(ω)=(ρ+ηq(ω))ω,   Σ_η=∂K_η.

The outer candidate is D_+(η,O)=O K_η. The value η=η₀/2 specified below
selects one fixed complete nonspherical, nonellipsoidal outer wall. Allowing
|η|≤η₀ records the robustness of the same test, not a search over new modes.

To define a concrete permitted wall size, let V_e be the actual total field
for the FILLED ball B_L with unit incident exp(ik e·x), e∈S². This auxiliary
reference is used only to measure an exterior limit, not as a replacement
material for D_-. It has the complete convergent expansion, for r>L,

    V_e(rω)=∑_{ℓ=0}^∞(2ℓ+1)i^ℓ
       [j_ℓ(kr)-j_ℓ(kL)h_ℓ^(1)(kr)/h_ℓ^(1)(kL)]P_ℓ(e·ω).

Define the finite positive constant

    M=max{1/ρ, sup_{e,ω∈S², |r-ρ|≤a}|∂_r V_e(rω)|},
    η₀=min{a/2, 1/(4kρM)}.

This definition uses the fixed, explicit full spherical solution; no
unknown pocket residual or assumed zero wall enters it. P.md proves the
needed convergence and finiteness without numerical truncation.

For the actual inner field write its full outer-wall residual, in body
coordinates, as

    R_{ε,B,O,η}(ω)=U_{D_-(ε,B,O)}(OΨ_η(ω)),
    P_ev f(ω)=[f(ω)+f(-ω)]/2.

The norm on the complete wall is its pullback H^{1/2}(S²) norm, with the
usual spherical harmonic weights (1+ℓ(ℓ+1))^{1/2} in the squared norm.
In particular this norm dominates L²(S²). It is equivalent to the intrinsic
wall norm, uniformly for |η|≤η₀. The radial mean uses dω, not physical area.

## Complete reduction retained in the assertion

P.md constructs the full outgoing reduction on H¹(B_T), with zero extension
only as a Sobolev convention through the inner material. Its complete closed
cavity kernel is

    E=span_C{φ_j : φ_j=c j₁(kr)ω_j, j=1,2,3},

with each φ_j L²(B_R)-normalized and extended by zero outside B_R.
Let ℓ_j(v)=∫_{B_R}φ_jv, V_ε={v∈H¹(B_T):v=0 a.e. on C_ε}, and
W_ε=V_ε∩⋂ker ℓ_j. After pullback by T_B the complete symmetric outgoing
bilinear form is denoted by ℬ_B. Its exact moment lifts w_j satisfy

    ℓ_i(w_j)=δ_ij,  ℬ_B(w_j,t)=0  (t∈W_ε),
    Z_ij=ℬ_B(w_i,w_j).

Their physical outgoing far fields f_j use exp(ikr)f_j/r. If e=O^T d,
the actual pulled-back original-plane field, without any normalization of
its incident amplitude, satisfies

    U∘O∘T_B=∑α_jw_j+v_e,    v_e∈W_ε,
    Zα=b(e),                b_j(e)=4πf_j(-e),
    (Z_ij-conj(Z_ji))/(2i)=-k∫_{S²}f_i conj(f_j).

Z is invertible for each permitted positive ε and real B. There is no
assertion of a uniform inverse for Z. The complement inverse on W_ε is
uniform, and no other angular or radial modes are removed. The lifts retain
their exact cavity volume forces and are not separately physical total
fields. In FF4 units their amplitudes are 𝓕_j=4πf_j and the Gram prefactor
is -k/(16π²).

On the whole Σ_η retain BOTH trace columns

    H_j^D(ω)=w_j(Ψ_η(ω)),
    H_j^N(ω)=ν_η(Ψ_η(ω))·∇w_j(Ψ_η(ω)),

where the fields need no pullback there because T_B is the identity near
and outside S_L. Both columns are exactly inversion odd. The normal ν_η
points out of K_η. Their full Cauchy space is
H^{1/2}(S²)×H^{-1/2}(S²), with these pullback conventions.

## Scoped author theorem

There are constants b_*>0 and 0<ε_*<(L-R)/256 such that, simultaneously
for every 0<ε<ε_*, every real symmetric B with ||B||≤b_*, every proper
rotation O, and every |η|≤η₀:

1. D_- and D_+ are legal CB bodies, and cl(D_-) is compactly contained in
   D_+. The complete inner boundary is connected of genus five. Their gap
   is at least ρ-η₀-L>0. There is no common wall patch or extra disconnected
   screen attached to both candidates. For η≠0 the outer wall is not an
   ellipsoid.

2. The complete actual residual obeys

       |(4π)^-1∫_{S²}R_{ε,B,O,η}(ω)dω| ≥ 1/(2kρ),

       ||P_ev R_{ε,B,O,η}||_{H^{1/2}(S²)}
          ≥ √(4π)/(2kρ),

       ||R_{ε,B,O,η}||_{H^{1/2}(S²)}
          ≥ √(4π)/(2kρ).

   Thus the actual radiative correction cannot remove the complete outer
   mismatch. The same lower bound is a distance bound from -Tr v_e to
   the entire closed inversion-odd trace space, hence also to the actual
   three-column resonant trace range. This conclusion does not treat α
   as a control: α is always the actual solution of Zα=b(e).

3. The error underlying this test is uniform on the ENTIRE candidate wall:

       sup_{||B||≤b_*, e∈S², |η|≤η₀}
       ||𝒞_η(v_e-V_e)||_{H^{1/2}×H^{-1/2}} → 0  as ε↓0,

   where 𝒞_η is the complete Dirichlet/normal trace pair and V_e is used
   only outside B_L. The uniform convergence follows from a full-space
   compactness/coercivity proof and fixed-fluid elliptic estimates; it is
   not assumed. The entire resonant contribution disappears exactly from
   the even Cauchy projection, regardless of its size.

4. F_{D_-}(·;d,k) and F_{D_+}(·;d,k) are unequal as complete complex FF4
   functions. This includes the actual C050 choices with ||α||→∞ and
   two uniformly independent phases, reconstructed in P.md. Those positive
   excitation conclusions remain valid; they do not supply a second wall.

The aperture threshold is qualitative. No numerical threshold or lower
bound for the norm of the far-field DIFFERENCE is claimed. This theorem
does not cover inversion-breaking pocket deformations, an even resonant
cavity mode, nonsymmetric candidate walls, arbitrary distant outer walls,
or all singular pockets. It is separate from C049's internal subshell test
and C050's disjoint internal ellipsoid test. General N/X/CB/SC remains open.
