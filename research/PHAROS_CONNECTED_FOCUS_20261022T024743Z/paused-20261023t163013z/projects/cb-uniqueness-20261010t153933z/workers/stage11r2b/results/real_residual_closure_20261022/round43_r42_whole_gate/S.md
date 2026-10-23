# Conditional normalized transfer on moving smooth housings

execution_backend: PHAROS. Worker stage11r2b, R43 whole consumer.
This is one conditional theorem prepared for a single native review.
It does not construct the input family, qualify H, or assert an exact
CB pair. All new arguments are internal to the accompanying proof.
The accepted predecessors are be009316fe50f7a8, affc6ad13adab66d and
edce6d1507222d53, only at the scopes specified in the proof.

## Fixed physical objects and independently supplied inputs

Fix k>0 and d in S², and use only p(x)=exp(ik d·x), with coefficient
one. A legal CB material is a nonempty bounded path-connected open
set with compact connected embedded one-sided C∞ boundary and
connected own exterior. Material normals point into their own fluid.
The actual sound-soft field is U_D=p+s_D; its full FF4 is defined by
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^-2). For an outgoing field its ordinary
far field, denoted by a superscript infinity, is FF4/(4π).

Keep the master squared-sum norms
 X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
 Y_plus=H²({46/k<|x|<54/k};C)⊕H²(S²;C),
where the second component is the COMPLETE complex FF4. The H² norm
on an annulus is the square root of the sum of the L² norms squared
of all weak partial derivatives through order two. On S² use the
function and covariant derivatives through order two, with ordinary
area 4π. Column and matrix norms are induced by Euclidean C³.
The weak sphere is |x|=45/k and all geometry and motion is inside |x|<44/k.

Use the original cavity of be009316fe50f7a8: x0=(32/k)e1, e3=d,
K0=B_R(x0), R=z1/k, z1 the first positive zero of spherical j1.
Its three real L²-normalized k² eigenfunctions are
 φ_j(x0+rω)=N j1(kr)Y_j(ω), Y_j(ω)=sqrt(3/(4π))ω_j,
 q0=Nk j1'(z1)<0, j=1,2,3.
They are zero extended. Retain the same six real cavity controls
T_u, u∈R⁶, supported on one protected open spherical patch and a
fixed collar of it. Their quadratic-profile Gram is positive with
a specified lower bound; no extra mode, cavity or tuning profile
is introduced. Complex u below means pulled-back coefficients only.

The following entire data set, denoted by D_data, is supplied BEFORE
h or a desired physical success is selected. Parameters λ range over
[0,1]; a different compact interval is reparameterized to this one.

(I1) Smooth housings C_λ have parametrizations X_λ:Σ→∂C_λ on one
fixed compact connected surface Σ, with smooth dependence on λ.
They are legal, contain closure K0, and have connected exteriors.
Supply a positive common reach, positive distance from ∂C_λ to
closure K0, a margin inside |x|<44/k, and all finite chart/inverse/parameter derivative
bounds. The control collar is strictly inside every C_λ and separated
from their walls. These are arbitrary smooth isotopic housings;
neither parallel toroidal shape nor analyticity is required.

(I2) Supply one finite m≥1, smooth nonzero REAL rows a_p(λ)∈R³,
outer endpoints y_p(λ)∈∂C_λ, and actual smooth embedded routes in
dimensionless coordinates from kx0+z1 ξ_p(λ) to ky_p(λ), where
ξ_p=a_p/|a_p|. The routes are parametrized by actual arclength s,
with lengths ℓ_p(λ). They have straight normal collars of a common
positive length at both endpoints, and lie in C_λ\closure K0 between
them. Supply positive lower bounds for |a_p|, distinct inner and
outer endpoint separation, mutual and unintended-wall clearance
outside the declared collars, nonlocal self-separation, tubular
radius, and distance from the control support. Supply
0<ℓ_min≤ℓ_p≤ℓ_max, an upper row bound, and every finite route,
endpoint, curvature and parameter derivative bound. These conditions
hold on the WHOLE interval, not just at its endpoints. Any prescribed
protected patches also have positive separation from all moving mouths.

(I3) Specify smooth signed defining functions, positive in the
housing and outside the cavity and tubes, and their extensions.
In each tube neighborhood the tube function is exactly
 (dist(z,γ_p,λ)²-r²)/(2r).
The same fixed even compactly supported convolution of min used in
be009 is used at width h²/100. Its one-active-coordinate regions
agree with that coordinate. Only the declared wall/tube pairs can
be active at a junction; their gradient angle has a positive lower
bound. The defining functions, extensions and their finite derivative
bounds are part of D_data. This defines LITERAL circular distance
tubes and their rounded junctions, rather than transported ellipses.

(I4) Let V_λ=U_Cλ, and let P_λ be the complete outgoing Dirichlet
Poisson operator on G_Cλ with PHYSICAL AREA point kernel P_λ,y.
Supply bounds K_0,K_1 for the Y_plus norm of this kernel and its first
source tangential derivative, and uniform smooth conormal and kernel
bounds on any protected off-diagonal patches that will be used.
Also supply a finite bound for ∂ν_Cλ V_λ on the wall. These concern
only the sealed housing family, not the thin-channel response. P1
explains why compact smooth separated data give such finite bounds
in this external observer; alternatively they can be independent
sealed-housing certificates. No complex wall continuation is assumed.

(I5) Form the complete three-column source
 H_λ=Σ_p P_λ,y_p a_p^t, F_λ=H_λ^infinity,
 G_λ=F_λ*F_λ, b_λ=4πF_λ(-d).
Supply a real symmetric smooth target A_λ and its finite derivative
bounds. Supply the ACTUAL full Gram margin G_λ≥g_*I, g_*>0, throughout
the interval. Real symmetry of G is proved in P1; all cross terms
remain. Define c_λ=(A_λ-ikG_λ)^(-1)b_λ. No coefficient is prescribed
independently of this original load, and no third coordinate is removed.

(I6) If nesting is required, supply a fixed legal B with C_λ⊂⊂B and
dist(closure C_λ,∂B)≥δ_B>0. B and its actual original-plane field stay
fixed. For application to R41 this is the original B and its original
continued field on any separately certified common domain. No source
tracking, recovery tolerance, or next-input predicate is inferred from
(I1)–(I6); those are separate consumer inputs.

## Literal physical construction and proposed conclusion

Let (λ_j,ψ_j) be all real L²-orthonormal Dirichlet eigenpairs of the
unit disk, with ψ1 positive and μ²=λ_1. On the complete disk trace
energy space E, define D0 by multipliers sqrt(λ_j), and Λ_H as the
positive half-space Dirichlet-to-Neumann map of the zero extension of
the disk trace. Precisely, E is the completion of smooth compactly
supported disk traces in the norm squared
 Σ_j sqrt(λ_j)|〈f,ψ_j〉|²
 +∫R² |ζ||Fourier(E_zero f)(ζ)|²dζ,
where E_zero extends by zero and the two-dimensional Fourier transform
has unitary factor (2π)^-1. Put
 A_cell=〈(D0+Λ_H)^(-1)1,ψ1〉,
 η_cell=2μ A_cell²>0, γ_cell=-q0 η_cell/k³>0.
The inverse, positivity and full-cell interpretation are proved in P5.
Define, without using any unknown transmission,
 β_p(λ)=μ^-1 log(|a_p(λ)|/[γ_cell sqrt(3/(4π))ℓ_p(λ)³]),
 r_p(h,λ)=ℓ_p(λ)h(1+hβ_p(λ)), t_h=h³exp(-μ/h).       (S1)
The physical radius is r_p/k. Form the positive set of the specified
smoothed minimum of the housing, cavity and all tube functions, and
then apply T_u. Denote the resulting material by D(h,λ,u).

There are h0>0 and finite constants depending only on D_data and the
fixed k, cavity and controls, such that for 0<h<h0 the following hold.

1. The entire three-moment complementary weak problem has a uniform
inverse. Its lifts w_j have moments ∫K0 φ_i w_j=δ_ij; the complementary
field v has all three moments zero. For the complete Schur matrix Z
there is one unique small real root, smoothly depending on λ at each
positive h,
 Re Z(h,λ,u_h(λ))=t_h² A_λ, |u_h(λ)|≤C_root h³.       (S2)
All controls are the original six controls. No λ derivative estimate
is inferred from this amplitude bound.

2. At the SAME roots, set w_j^phys=w_j∘T_u^-1 and define the complete
aperture measures on ∂C_λ by
 μ_h,λ,j=t_h^-1 Tr_∂Cλ(w_j^phys)dS.
They are supported in m caps of intrinsic diameter d_ap(h)≤C_ap h/k,
and satisfy
 sup_λ max_j ||μ_h,λ,j||TV≤M_TV,
 e_mass(h)=sup_λ max_j Σ_p |μ_h,λ,j(cap p)-a_pj(λ)|→0. (S3)
This is mass concentration and bounded total variation, not TV
convergence to point masses. It includes zero entries of individual
rows, every higher tube mode, moving entrance and exit cells and fringes.

3. Write H_h=t_h^-1 w^phys on G_Cλ, F_h for the ORDINARY far-field
columns of w^phys, and b_h for its exact original-plane load. Then
 b_h=4πF_h(-d), Z=Re Z-ikF_h*F_h,
 U_D=v^phys+w^phys α_h, Zα_h=b_h.                    (S4)
All three physical coefficients and the full background are retained.
Define C_c=sup|c_λ|, H_*=sup||H_λ||Yplus, F_*=sup||F_λ||op and
 e_H=√3(K_0 e_mass+K_1 d_ap M_TV),
 Δ_b=C_emb e_H,
 Δ_G=(2F_*+e_H/(4π))e_H/(4π),
 e_c=2(Δ_b+kΔ_G C_c)/(kg_*).                          (S5)
Here C_emb is the fixed H²(S²)→C0 point-evaluation bound, with a
harmless dimensional vector factor included. For Δ_G≤g_*/2,
 ||t_h α_h-c_λ||≤e_c,
 sup_λ ||U_D(h,λ,u_h)-[V_λ+H_λ c_λ]||Yplus
 ≤E_plus(h):=C_bg K_0 h³+e_H C_c+(H_*+e_H)e_c→0.       (S6)
An upper monotone envelope of the errors is allowed. No normalized
parameter derivative follows from (S3) or (S6).

4. Every D at these roots is legal. Its complete boundary has genus
genus(Σ)+m-1, channel radii at least ℓ_min h/(2k), and reach at least
c_geo h²/k. With (I6) its gap to B is at least δ_B. The whole weak
inverse is bounded by C_data[1+2/(kg_*t_h²)]. For every fixed j, P7
gives finite full C^j path, root, normal, ambient inverse and regraph
costs, including all cavities, channels, mouths and rounded walls.
These costs may be large; no uniform infinite-iteration budget is claimed.

5. On a supplied protected housing patch, (I4) yields convergence of
the ACTUAL conormal to
 q_src,λ=∂ν_Cλ V_λ+Σ_p (∂ν_Cλ P_λ,y_p)a_p^t c_λ
in every specified finite C^j norm, with the modulus in P6. Actual
zeros and inverse q coordinates follow ONLY when the consumer supplies
the nondegenerate source-chart hypotheses stated there. There is no
unconditional q-zero, phase representation or Gevrey claim.

## Selection and exact scope

All geometric/source margins and a supplied positive transfer tolerance
are fixed first. The explicit inequalities in proof Appendix A
then permit one JOINT INITIAL positive h, since (S3)–(S6) were proved
uniformly by normalized estimates. The cell modulus is qualitative in
h; no numerical or algebraic rate is claimed. At an existing frozen
h_old the inequalities, including E_plus(h_old) versus the ACTUAL
budget, must pass at that same h_old. An eventual limit is insufficient.

Application to R41's source alternative additionally requires equality
of every initial defining function, row, route, radius, control, moment
and A target with the literal affc tau=0 state. P8 proves that these
equalities identify the same physical small root and initial body.
The literal ambient compression Φ_z(D0) is a DIFFERENT family, whose
field estimate is not used here. No supplied N54 family is assumed to
satisfy any input. The proposed theorem transfers such a family only
after its complete input, same-start and source-budget checks.

The quantifier is one supplied smooth path on [0,1]. It does not assert
uniform constants for an independent multi-parameter controller rectangle
or for a collection of paths. Any such extension, including its mixed
derivative costs and actual family data, requires its own proof.
