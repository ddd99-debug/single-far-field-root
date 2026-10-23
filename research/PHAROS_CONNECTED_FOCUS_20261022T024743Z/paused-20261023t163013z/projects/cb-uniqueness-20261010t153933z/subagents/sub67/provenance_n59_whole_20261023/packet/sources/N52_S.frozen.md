# N52 — differentiated physical source on the actual radius/root path

execution_backend: PHAROS. Worker stage11n, continuation round52.
Status: AUTHOR_UNVERIFIED, one complete candidate for whole-object review.
No fact_submit is authorized in this exploratory round. None is made.
The proposed theorem below is not an accepted fact or H.

## Physical definitions and the one path

Fix k>0 and d in S² and the sole incident field p(x)=exp(ik d·x),
with coefficient one. A legal CB material is a nonempty bounded open
subset of R³ with path-connected material, complete compact connected
embedded one-sided C∞ boundary, and connected own exterior. Its actual
sound-soft total field U_D solves (Δ+k²)U_D=0 in that complete exterior,
is zero on the complete wall, and has outgoing scattered part U_D-p.
For an outgoing field z, its complete complex FF4 coefficient F_z is
defined by z(Rω)=exp(ikR)F_z(ω)/(4πR)+O(R^-2).

Use the exact family in accepted fact_id affc6ad13adab66d, with its
be009316fe50f7a8 construction and 0344a2af43a272ae exposed chart.
In coordinates with e3=d, B is the solid torus of major radius 32/k
and minor radius 8/k. Its inward housing C has minor radius 8/k-δ,
where the positive δ and the complete continuation W of U_B to G_C
are those of affc. Put Γ=∂C, V=U_C, g=W|Γ, and let P_y be the full
physical-area exterior Dirichlet Poisson kernel of C. Thus W=V+Pg.
All normals point from material into fluid.

The observer is unchanged:
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
Y_plus=H²({46/k<|x|<54/k};C)⊕H²(S²;C).
Each norm is the square root of the sum of the squared norms of the
field and its FULL FF4 coefficient. Complex spaces are regarded as
real when taking a scalar compatibility functional. No angular mode
or component is removed. Obs denotes this full observation.

Write b=8/k-δ and
Y(θ,φ)=((32/k+b cosθ)cosφ,(32/k+b cosθ)sinφ,b sinθ),
J(θ)=b(32/k+b cosθ), f=(Re g,Im g,cosφ), c0=(1,i,0)^T,
H0=(Pf1,Pf2,Pf3). Select θ_* with
Im(conj(g(θ_*))g'(θ_*))≠0 and g(θ_*+π)≠0 as in affc.
For a sufficiently large even n, set s=2π/n. Use its exact positive
shifted n-by-n grid, the real perturbations of total size ≤s^8, and
the replacement of row p0=(n/2-1,n/2-1) by its one fixed feedback row
at Y(θ_*,0). The final row vectors are r_p∈R³ and endpoints y_p∈Γ.
Their directions and all endpoints are frozen. Put
w=(n/2-2,n/2-1), p+=(0,0), p-=(-1,0).

The accepted source path changes only whole-row strengths:
σ_w(τ)=1+τ, σ_±(τ)=1+x_±(τ), all other σ_p=1,
where the same two real balancing functions x_± solve affc(S3).
They satisfy |x|+|x'|≤Cs² on [-1/32,33/32], inside the accepted
[-1/16,17/16]. In particular 1+τ is strictly positive. Define
H_τ=Σ_p σ_p(τ)P_y_p r_p^T. If F=H^∞ is the ordinary far-field
column map, set G(H)=F*F, b_load(H)=4πF(-d), and
ρ(H)=-Im(c0* b_load(H))/(k||Fc0||²).
Here * uses the complete L²(S²) inner product, and all three columns
and both cross terms in every derivative of G are retained.
Set ρ_τ=ρ(H_τ). The exact real symmetric matrix A_τ is affc(3.5),
so (A_τ-ikG(H_τ))ρ_τ c0=b_load(H_τ).

Keep its same finite dimensionless routes of lengths ℓ_p, same
cavity K0 and moment eigenfunctions φ_j (j=1,2,3), same six protected
real cavity controls T_u, and same literal smoothed minimum at width
ε=h²/100. The dimensionless radii and the parameter scale are
r_p(h,τ)=ℓ_p h(1+hβ_p(τ)),
β_p(τ)=β_p(0)+μ^-1 log σ_p(τ), t_h=h³ exp(-μ/h).
The positive μ is the square root of the first Dirichlet eigenvalue
of the unit disk. Derivatives in this manuscript are in τ or β at
FIXED h and n. They are not radius derivatives at a fixed relative
radius, h derivatives, or spatial derivatives of the exposed field.

Let w_h,j be the exact moment-normalized lifts of the full outgoing
weak form on the sphere 45/k, and v_h its full complementary field
for the original plane load. Its Schur matrix is Z_h. At every τ use
the SAME small real six-root branch
Re Z_h(h,β(τ),u_h(τ))=t_h² A_τ.
Physical superscripts mean composition with T_u^-1. On the observer
put Hhat_h=w_h^phys/t_h, Fhat_h=Hhat_h^∞,
Ghat_h=Fhat_h*Fhat_h, bhat_h=4πFhat_h(-d),
M_h=A_τ-ikGhat_h, c_h=M_h^-1 bhat_h.
Exactly U_Dτ=v_h^phys+Hhat_h c_h; the moment volume sources cancel
in this sum. R_h(τ)=U_B-U_Dτ and R_src(τ)=Pg-ρ_τH_τc0.

## Proposed complete result

For each fixed finite design above, there is a compact β neighborhood
of the whole path and h_0>0 on which the following assertions hold.
Constants may depend on that design, routes, k and the stated compact
sets, but not on 0<h<h_0. There is no assertion uniform as n changes.

1. The literal changing mouths, caps and smoothed junctions admit
radius charts preserving K0 and Γ as SETS and equal to identity at
the observer and protected exposed neighborhoods. Each fixed number
of β derivatives of these charts has C¹ size O(h). Their generating
velocities have C0 size O(h²). This is proved for the actual smooth
minimum, without asserting holomorphic dependence of its geometry.
With the pulled moment derivatives retained,
||D_β Z_h||≤C h^4 on |u|≤c h²,
|u_h'(τ)|+|u_h''(τ)|≤C h^4.

2. Put Hhat_h^0(β)=t_h^-1 w_h^phys(β,0) on Y_plus and
ε0(h)=sup_β||Hhat_h^0(β)-H(β)||_Y_plus. The supremum may be taken
on a slightly larger compact neighborhood. The accepted C0 transfer
gives ε0(h)→0. The new differentiated weighted estimates give
sup ||D_β^a Hhat_h(β,u)||_Y_plus≤C, |a|≤2, |u|≤c h²/2,
where these are pure β derivatives with u fixed. Complex u in the
proof means fixed-space coefficient continuation, never a physical
complex body. On the actual real compensated path,
δ0(h):=sup_τ||Hhat_h-H_τ||_Y_plus≤C(ε0(h)+h),
δ1(h):=sup_τ||Hhat_h'-H_τ'||_Y_plus≤C(sqrt(ε0(h))+h),
b1(h):=sup_τ||(v_h^phys)'||_Y_plus≤C h^4.
In particular all three errors tend to zero on the entire finite
path. No rate for ε0 across designs is claimed.

3. Differentiate the exact normalized equations, not a C0 asymptotic:
c_h'=M_h^-1[bhat_h'-A_τ'c_h+ikGhat_h'c_h],
bhat_h'=4π(Fhat_h')(-d),
Ghat_h'=(Fhat_h')*Fhat_h+Fhat_h*Fhat_h',
R_h'=-(v_h^phys)'-Hhat_h'c_h-Hhat_h c_h'.
The positive Gram bounds then give
sup_τ||R_h'-R_src'||_Y_plus≤b1+C(δ1+s²δ0)=:ω1(h)→0.
The exact source formulas also give R_src'=-s²L+O_Y_plus(s³).
This is a proposed actual-source derivative bound, not an unknown
inverse price or a consequence of C0 convergence alone.

4. Define the fixed column fields
D=J(θ_*+π)P_Y(θ_*+π,π) f(θ_*+π,π)^T,
D1=∂θ[J(θ)P_Y(θ,φ)f(θ,φ)^T] at (θ_*+π,π).
For any column perturbation E define the real linear functional
ρ0'[E]=[-Im(c0* b_load(E))-2k Re〈H0^∞c0,E^∞c0〉]
                   /(k||H0^∞c0||²).
Put L=Dc0+ρ0'[D]Pg and L1=D1c0+ρ0'[D1]Pg.
Both have strictly positive X norm. Internally the proof obtains
R_src+(1-τ)R_src'=s³L1+O_Y_plus(s^4).
The leading remaining error is an actual far-endpoint dipole. It is
not inferred by dividing two unrelated upper bounds.

5. First select one finite n and then one positive h_* meeting the
accepted affc thresholds and the additional explicit inequalities
in SELECTION_LEDGER.md. Freeze both. At the accepted first updated
state a=3/4, let ν_a be the full material normal and V_a the complete
ambient velocity of the radius flow composed with T_u_h(τ).
The real complete-wall ordinary control is
f_src=(1-a)V_a·ν_a on ∂D_a, with outer control f_B=0.
Its actual response is O_a(f_src,0)=(1-a)R_h'(a), where
O_a(f_D,f_B)=Obs[E_Da^+(q_Da f_D)-E_B^+(q_B f_B)].
Here q_Da=∂ν_a U_Da and q_B=∂ν_B U_B are the ACTUAL conormals.

Define γ=k/(16π²), χ_B=i q_B, Z0=E_B^+χ_B,
T=U_Da|∂B, Q=∂ν_B U_Da|∂B,
λ_D=i(Q-Λ_B^-T), d_D=Re∫∂B χ_B conj(λ_D),
α=γ||F_R_h(a)||²_L²/d_D, and Z_a=-R_h(a)+αZ0.
The complete outgoing/incoming Dirichlet maps are E_B^± and Λ_B^±.
The selection pays d_D≥||q_B||²/2>0. With S0 the sphere 49/k,
define the actual weak real functional
ell_D(z)=Im∫S0[z ∂r conj(U_Da)-conj(U_Da) ∂r z].
Then ell_D(Z_a)=ell_D(O_a(f_src,0))=0. The actual remainder
W_a=Z_a-O_a(f_src,0) is nonzero and satisfies
ell_D(W_a)=0,
||W_a||_X≤e_a/16, e_a=||R_h(a)||_X>0,
||W_a||_Y_plus/||W_a||_X≤2(1+||L1||_Y_plus/||L1||_X).
More precisely ||W_a+s³L1||_Y_plus≤s³||L1||_X/4.

6. Every fixed complete-wall C^j/H^j cost is retained. The ambient
radius velocity has bounds C h² in C0, C h in C1, and
C_j(h^(2-j)+h^(3-2j)) in C^j for j≥2. The root velocity costs
C_j h^4 on its fixed supports. After the actual normal conversion,
||f_src||_Cj≤C_j h_*^(2-2j) and its H^j bound includes the actual
finite wall area and chart constants. Full flow/inverse/regraph
costs, complete reach ≥c_m h_*²/k, channel radius ≥c_m h_*/k,
outer gap ≥δ and all connectedness conditions are paid in P.
The control is identically zero near the protected exposed housing,
so its local ordinary height norm (G) is zero at every measuring
width there. The actual q, its inverse charts, area and phase data
still change. No phase profile is used to obtain this tangent.

## Limits and status

This proposed result supplies a source-specific ordinary tangent and
both sizes needed to price its compatible remainder. It does not
prove that its large remote C^j costs fit a prescribed H budget,
that N50's unaccepted price theorem is affordable, that the tangent
can be executed as a finite contraction with reentry, or that any
infinite update converges. R24's finite nonlinear controller and
R40's independent family/regularity questions are not proved here.
The original exact distinct legal CB pair remains open.

Direct accepted inputs: affc6ad13adab66d, be009316fe50f7a8,
3079f11ab880c409. All new geometry, differentiated estimates, dipole
expansion and remainder consumer are internal to P.md. N51 and the
ordinary-secant advice motivate the question but are not premises.
