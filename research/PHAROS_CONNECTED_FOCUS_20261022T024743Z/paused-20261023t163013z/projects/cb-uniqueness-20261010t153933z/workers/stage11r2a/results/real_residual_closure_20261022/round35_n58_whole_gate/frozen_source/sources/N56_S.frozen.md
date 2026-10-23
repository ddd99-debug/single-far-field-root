# N56 — actual correlated outer motion with a paid finite source recovery

execution_backend: PHAROS. AUTHOR_UNVERIFIED. One bounded new-mechanism
probe. No fact submission is authorized. The new arguments in P.md form
one candidate; neither advice nor N54/N55 is a predecessor.

## Objects and the joint INITIAL selection

Fix k>0 and d in S², take an orthonormal frame with e3=d, and retain
only the coefficient-one plane p(x)=exp(ik d·x). A legal material is a
nonempty bounded path-connected open set with compact connected embedded
one-sided C∞ boundary and connected own exterior. U_E=p+s_E denotes its
actual sound-soft total field; the material normal points into its fluid.
For an outgoing field v, write
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2). Its ordinary far field is F_v/(4π).

The fixed observation norms are the squared-sum norms
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
Y_plus=H²({46/k<|x|<54/k};C)⊕H²(S²;C),
with the COMPLETE complex FF4 in the second component. The annular H²
norm sums all weak derivatives through order two, and the spherical H²
norm uses covariant derivatives through order two and area 4π. Source
columns use the induced C³ operator norm. The weak sphere is |x|=45/k.
All physical motions are supported inside |x|<44/k.

Let R0=32/k, a=8/k and
B={(sqrt(x1²+x2²)-R0)²+x3²<a²}.
The original reference cavity is K0=B_(z1/k)(x0), x0=R0 e1, with z1
the first positive zero of spherical j1. Its three normalized real modes
are φ_j(x0+rω)=N j1(kr)sqrt(3/(4π))ω_j, extended by zero. The same
three moments are ℓ_j(v)=∫K0 φ_jv. No other cavity or mode is introduced.

P1 constructs an independently chosen T_pre>0 and ε_*>0, before any
grid, channel scale or residual is selected, for the actual family
F_t=diag(1+t,1,1), B_t=F_t B, 0≤t≤T_pre. The actual U_Bt has a
single-valued Helmholtz continuation W_t through the ENTIRE wall into
the collar dist(x,∂B_t)<ε_*. A cutoff ambient map equals F_t near the
complete walls, is the identity near K0 and its future control collar,
and is the identity outside |x|<44/k. This is a nonrigid outer family.
W_t is obtained from the actual exterior solve, not by transporting W_0.

Choose ONCE, at this INITIAL stage,
0<δ≤min(ε_*/16,1/(4k)), b=a-δ,
C={(sqrt(x1²+x2²)-R0)²+x3²<b²}, C_t=F_t C, Γ_t=∂C_t.
The fixed-B continuation width in the initial affc construction may be
taken as 4δ, so its prescribed initial housing is exactly this C.
This is not a change to an already qualified positive-h design.

Write Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
Y_t=F_tY and J_t=|∂θY_t×∂φY_t|. P_t is the complete exterior
Dirichlet Poisson operator on C_t, with PHYSICAL AREA kernel P_t,y;
V_t=U_Ct. Put g_t=W_t|Γ_t. These are actual fields and satisfy
W_t=V_t+P_tg_t on all G_Ct=R³\closure(C_t).

Define the real profiles, in these fixed labels, by
f_t(Y_t(θ,φ))=(Re g_t(Y_t(θ,φ)), Im g_t(Y_t(θ,φ)), cosφ),
H_t^0=P_tf_t, c0=(1,i,0)^T, F_t^0=(H_t^0)^infinity,
G_t^0=(F_t^0)*F_t^0, b_t^0=4πF_t^0(-d), E_t=||F_t^0 c0||².
Here and below a star is the Hermitian adjoint, and infinity means
ordinary far field. The matrix notation F_t^0 is distinct from the
affine spatial map F_t.

Choose θ_* at t=0 satisfying the two affc conditions
Im(conjugate(g_0(θ_*))∂θg_0(θ_*))≠0 and g_0(θ_*+π)≠0.
Let y_*(t)=Y_t(θ_*,0), y_bar(t)=Y_t(θ_*+π,π), and
D_t=J_t(θ_*+π,π) P_t,y_bar(t) f_t(y_bar(t))^T.
For a column map D, put b(D)=4πD^infinity(-d). Define
r_t=[-Im(c0* b(D_t))-2k Re〈F_t^0 c0,D_t^infinity c0〉]/(kE_t),
L_t=D_t c0+r_t P_tg_t, and L0=||L_0||_X.

P2 proves L0>0 and selects a final T>0, independent of n,h,e, such
that 0<T≤min(T_pre,kδ/160) and throughout [0,T]
G_t^0≥g0 I, E_t≥E0/2, |g_t(y_bar(t))|≥|g_0(y_bar(0))|/2,
||L_t-L_0||_X≤L0/4, where g0>0 and E0=E_(t=0)>0.
No axisymmetry or vanishing third-column cross terms is asserted at t>0.
All finite source derivatives in t and the surface labels are bounded
on this fixed interval before n. Set L_plus=sup_t||L_t||_Y_plus.

## The finite curve and its actual source

Fix a smooth nondecreasing σ:R→[0,1], zero on (-∞,0], one on [1,∞),
with σ'>0 on (0,1). For 0≤λ≤1 prescribe
t(λ)=T σ(2λ), a_def(λ)=1-(15/16)σ(2λ-1).
Thus the first half moves both outer wall and complete housing while
a_def=1; the second half recovers at t=T with a_def decreasing to1/16.
This is ONE smooth compact path, not a two-parameter transfer assertion.

For one sufficiently large n divisible by4, put s=2π/n and use
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s, i,j=-n/2,...,n/2-1.
Let p0=(n/2-1,n/2-1), w=(n/2-2,n/2-1). The raw rows are
v_ij(t)=s²J_t(θ_i,φ_j)f_t(Y_t(θ_i,φ_j)).
P3 chooses constant real perturbations ε_ij, total norm at most s^8,
so r_ij(t)=v_ij(t)+ε_ij never vanishes and its normalized directions
are pairwise distinct and avoid both cavity poles on the WHOLE interval.
All ordinary rows have
nonzero third coordinate throughout; at t=0 their first coordinates
are also nonzero. The perturbation is chosen once, before h.

Remove p0. In its place use the initial affc horizontal feedback row
r_fb=(Re ζ0,Im ζ0,0) at y_*(t), where ζ0≠0 is the INITIAL complete
passive-feedback solution, |ζ0|≤C s^8. Keep this row fixed thereafter.
Multiply r_w(t) by 2-a_def(λ); all other ordinary rows have multiplier
one. Call the resulting exactly m=n² real rows a_p(λ) and their outer
endpoints y_p(λ). The multiplier is always positive. No moving
conormal-zero or exposed-chart conclusion is claimed from this choice.

Use ALL THREE columns in
H_λ=Σ_p P_t(λ),y_p(λ) a_p(λ)^T,
F_λ=H_λ^infinity, G_λ=F_λ*F_λ, b_λ=4πF_λ(-d),
ρ_λ=-Im(c0*b_λ)/(k||F_λc0||²), c_λ=ρ_λc0.
P4 proves G_λ≥g0 I/2, 3/4<ρ_λ<5/4. The real symmetric target A_λ
is the full interpolation formula (P4.4), with all six entries used.
It obeys (A_λ-ikG_λ)c_λ=b_λ; the third equation is retained even
though the target coefficient c_λ,3 is zero.

The first decision-bearing source conclusion is
R_src(λ):=U_Bt(λ)-[V_t(λ)+H_λc_λ]
          =a_def(λ)s²L_t(λ)+O_Y_plus(s³),                 (S1)
uniformly in λ, with constants fixed BEFORE n,h. The same expansion
holds after each prescribed finite number of λ derivatives, with
its own pre-n constant. It is a linked cancellation using the actual
W_t, original plane load, passive scalar and full Gram. Separate
order-one bounds for U_Bt and V_t are not substituted for (S1).

## Literal physical realization and finite recovery

P5 chooses one protected spherical cavity patch Q, disjoint from the
whole entry-direction tracks, and the original six quadratic controls
T_u on a fixed collar of Q. They remain fixed throughout the path.
All actual entry directions are ξ_p=a_p/|a_p|. P5 supplies disjoint
smooth routes from kx0+z1ξ_p to ky_p, with straight normal ends,
actual arclengths ℓ_p(λ), positive whole-path margins, and all finite
derivative bounds. K0 itself and its control collar do not undergo
the bulk affine motion. Literal circular distance tubes are rebuilt
around these routes; no affine image of a physical tube is used.

Let (λ_j,ψ_j) be all real orthonormal Dirichlet eigenpairs of the unit
disk, with μ²=λ_1 and ψ_1 positive. Let D0 be its spectral square root
and Λ_half the positive half-space DtN of the zero-extended disk trace.
Their common energy space is the completion of compactly supported
smooth disk traces for the norm squared
Σ_j sqrt(λ_j)|〈f,ψ_j〉|²+∫R²|ξ||Fourier(E_zero f)(ξ)|²dξ,
where E_zero is zero extension and Fourier has unitary factor(2π)^-1.
Put A_cell=〈(D0+Λ_half)^-1 1,ψ_1〉, q0=Nk j1'(z1)<0 and
γ_cell=-2μA_cell²q0/k³>0, the constants of accepted428. Set
β_p(λ)=μ^-1 log(|a_p(λ)|/[γ_cell sqrt(3/(4π))ℓ_p(λ)^3]),
r_p(h,λ)=ℓ_p(λ)h[1+hβ_p(λ)], θ_h=h³exp(-μ/h).
Here r_p and ℓ_p are dimensionless; physical radii are r_p/k.
Use the same fixed be009 smoothed minimum at width h²/100, with
the fixed cavity defining function, a defining function for C_t,
and exact tube functions (dist(z,route_p)²-r_p²)/(2r_p).
Apply only the original six-control map T_u to this material.

P6 checks every input I1–I6 of accepted 428d11a65fe08077. For I6 the
fixed auxiliary enclosing body is the original B: C_t⊂⊂B with gap
at least3δ/4. This does not identify B with the moving physical B_t;
the latter has the separately proved gap dist(C_t,∂B_t)≥δ.
Accepted428 is applied only to the one supplied smooth λ path.

After the continuum source constants are fixed, choose n so the
remainder in (S1) is ≤s²L0/512, and then fix its real rows and all
finite route/control/defining-function data. Choose ONE
joint INITIAL h_*>0 satisfying the complete affc initial thresholds,
the complete428 thresholds, and E_plus(h_*)≤s²L0/512. No parameter
is reselected after the initial physical pair is qualified for this
finite proposition. At the unique small real roots
Re Z(h_*,λ,u_h(λ))=θ_h*² A_λ,
let D_λ be the resulting actual material. All three moments, full
complementary background, original load and physical coefficients
are those of accepted428 at those SAME roots.

The initial D_0 is literally an affc τ=0 design: all rows, endpoints,
routes, arclengths, defining functions/extensions, smoothing, six
controls, modes/moments, target A_0, h_* and unique root agree.
No initial retuning or preprocessing is left outside the comparison.

Writing R_λ=U_Bt(λ)-U_Dλ and e0=||R_0||_X, the candidate proves
e0>0, ||R_1||_X≤(7/85)e0,
sup_(0≤λ≤1)||R_λ||_X≤(107/85)e0,
inf_(0≤λ≤1)||R_λ||_X≥(11/257)e0.                       (S2)
Also sup_λ||R_λ||_Y_plus≤[(256L_plus/L0+1)/255]e0.
The full physical source-transfer error is an absolute tolerance fixed
before h; no derivative is inferred from its C0 convergence.

All D_λ,B_t are legal and different, the actual nesting gap is≥δ,
the channel radius is≥ℓ_min h_*/(2k), complete reach is≥c_geo h_*²/k,
and genus(∂D_λ)=m. COST_LEDGER.md gives every finite full-wall,
normal, area, tuning, field, inverse, ambient and regraph cost. These
costs may depend strongly on this finite n,h_*; affordability for a
future controller is not a conclusion.

## Class and endpoint scope

This is a finite source-adapted correlated moving-B component. The
geometric envelope, eligible finite source-controller class and executed
curve are distinguished in CLASS_SCOPE.md. The entire implemented
thin analytic-housing class is root-free by P8's actual layer estimate;
this is consistent with (S2). The broader full-wall envelope is neither
proved excluded nor supplied with a paid eligible next controller.

In particular, keeping the initial tiny feedback row does not preserve
the affc conormal-zero charts at the moving output. No H first reentry,
fixed-radius real-control price, deeper continuation, escape certificate,
all-control no-go, infinite iteration or exact CB pair is asserted.
The new contribution is the actual moving-target continuation and
correlated original-e finite recovery, with a complete one-path physical
realization candidate. It remains AUTHOR_UNVERIFIED until independently
reviewed and accepted; no gate is run in this bounded round.
