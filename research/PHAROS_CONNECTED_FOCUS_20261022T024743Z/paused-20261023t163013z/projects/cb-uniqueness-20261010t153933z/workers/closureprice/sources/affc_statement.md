# Existing-channel finite net descent with compensated exposed charts

execution_backend: PHAROS. Worker stage11r2a, continuation R23.
This is one complete scoped proposition submitted for native verification.
Its scope is two finite physical decreases with their complete costs and
the stated restricted-continuation floor. It is not the full H theorem
or the original exact equal-far-field theorem. The frozen R22 source
is preserved separately; its author status is not a premise.

The only mathematical predecessors used are accepted facts
be009316fe50f7a8 and 0344a2af43a272ae. The finite-family continuity
statement of accepted 9c6765dbbdd8695f is used only at its stated C1
scope. All new arguments, including the R19-type lattice calculation,
are internal to this manuscript. R19, R20, R21 and the advice cards are
not predecessors. Historical AUTHOR headings in native copies do not
change the native status of those three accepted facts.

## Fixed physical data and observation

Fix k>0 and d in S² first, and retain only p(x)=exp(ik d.x), with
coefficient one. A legal material is nonempty, bounded and path
connected, has complete connected compact embedded one-sided C∞
boundary, and has connected own exterior. For such a material E,
U_E is its actual complete sound-soft total field for this p.
Thus G_E=R³\closure(E), U_E=p+s_E solves (Δ+k²)U_E=0 on G_E,
U_E|∂E=0, and s_E is outgoing, meaning
(∂r-ik)s_E=o(r^-1) uniformly in direction as r→∞.
For outgoing v, its FF4 coefficient F_v is defined by
v(rω)=exp(ikr)F_v(ω)/(4πr)+O(r^-2).

Choose the be009 orthonormal coordinates with e3=d. Put R0=32/k,
a=8/k and
B={(sqrt(x1²+x2²)-R0)²+x3²<a²}.
Choose the accepted complete inward continuation width ε_B and set
δ=min(ε_B/4,1/(2k)), b=a-δ,
C={(sqrt(x1²+x2²)-R0)²+x3²<b²}, Γ=∂C.
Write W for the actual continuation of U_B to all G_C, V=U_C,
g=W|Γ, q_C=∂ν_C V, and P for the full exterior Poisson operator
on C, with physical-area kernel P_y. Thus W=V+Pg.
The material normal points into the fluid. Put
K_y(x)=∂ν_C,x P_y(x) for x≠y on Γ.

Use exactly the master real Hilbert observation space

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 ||v||_X²=||v||_H²({50/k<|x|<52/k})²+||F_v||_H²(S²)².

The analogous Y_plus uses 46/k<|x|<54/k and the identical full FF4
term. We identify an outgoing field with this pair when writing a
norm or inner product. All physical paths below are supported inside
|x|<44/k. No deep or complex continuation is required by these norms.

Parameterize Γ by
Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
J(θ)=b(R0+b cosθ). The actual analytic g depends only on θ.
Set f=(Re g,Im g,cosφ), H0=(Pf1,Pf2,Pf3), c0=(1,i,0)^T,
F0=H0^∞, G0=F0*F0 and E0=||F0 c0||_L²(S²)².
Superscript ∞ denotes ordinary far field, so FF4 is 4π times it.

For any real three-column source map H, write
F=H^∞, G=F*F, b_load=4πF(-d), and
ρ(H)=-Im(c0* b_load)/(k||F c0||²).
The full G, its cross terms and all three equations are retained.

The H² norm on a real open subset of R³ is the square root of the
sum of the L² norms squared of all weak partial derivatives through
order two. On S² use the sum of the L² norms squared of the function
and its covariant derivatives of orders one and two. All surface
integrals use physical area, and S² has ordinary area 4π. The complex
inner product of X is conjugate-linear in its first entry; its real
part defines the real Hilbert structure. Column norms are induced
operator norms from Euclidean C³. Finite-dimensional matrix norms
are induced Euclidean norms. C^j uses covariant derivatives on a
fixed surface or ordinary derivatives in the specified finite charts.
For compactly supported ambient maps, all C^j map bounds are on the
fixed ball |x|≤44/k, and their displacement is zero outside that ball.
O(s^a) means a bound C s^a for all sufficiently large even n, with
C independent of n and of τ in the stated compact interval. The
fixed k,d,housing and initial θ_* may enter C. After n and its finite
routes have been fixed, constants may additionally depend on that
design. No uniformity across these designs is asserted.

Here are the physical objects used in the proposition. Put x0=R0e1,
R=z1/k and K0={x:|x-x0|<R}, where z1 is the first positive zero of
j1(z)=(sin z-z cos z)/z². Choose N>0 so that the three real functions
φ_j(x0+rω)=N j1(kr)sqrt(3/(4π))ω_j are L²(K0)-orthonormal, and
extend them by zero outside K0. Put q0=Nk j1'(z1)<0.
Let μ² be the lowest Dirichlet eigenvalue of the unit disk, and let
ψ1 be its positive L²-normalized eigenfunction. On the disk trace
energy space, D0 is the full square-root Dirichlet Laplacian and
Λ_half is the positive DtN of the zero-extended trace in a half-space.
Explicitly that space is the completion of smooth compactly supported
disk traces in the norm squared
Σ_j sqrt(λ_j)|〈f,ψ_j〉|²+∫R²|ξ||Fourier(E_zero f)(ξ)|²dξ,
where (λ_j,ψ_j) are all real orthonormal Dirichlet eigenpairs and E_zero f
denotes zero extension. The Fourier transform has unitary factor
(2π)^-1 in two dimensions.
Define A_in=〈(D0+Λ_half)^-1 1,ψ1〉 and
γ=-2μA_in²q0/k³>0, with real bilinear energy duality in this formula.

For each final nonzero row r_p, put ξ_p=r_p/|r_p| and choose disjoint
smooth dimensionless routes γ_p from kx0+z1ξ_p to ky_p, of length
ℓ_p>0, straight and normal at both walls. The proposition proves
that they can be chosen with positive mutual and unintended-wall
clearances. To remove ambiguity, γ is the positive cell constant;
γ_p is the indexed route. The rounded domain is the positive set
of m_(h²/100)(G_in,G_C,G_1,...,G_m), where
G_in=(|z-kx0|²-z1²)/(2z1), G_C is the material-positive torus defining
function, G_p=(dist(z,γ_p)²-r_p(h,τ)²)/(2r_p(h,τ)) in its fixed
tube neighborhood, and the smooth fixed extensions are those of
fact_id be009316fe50f7a8. Here the unindexed r_p is a row vector;
r_p(h,τ) is a scalar radius. The function m_ε is min convolved with
a fixed even nonnegative product probability density supported in
(-ε,ε) in each coordinate. The rounded material in physical
coordinates is subsequently mapped by T_u, the same six-control
ambient map as in that fact. More explicitly, with
Y_cav(ω)=sqrt(3/(4π))ω, a Frobenius-orthonormal basis (T_a) of
real symmetric 3-by-3 matrices, a nonnegative cutoff χ on an open
cavity patch missing all mouths, and a fixed radial cutoff χ_rad,
put f_u(ω)=χ(ω)Σ_(a=1)^6u_aY_cav(ω)^TT_aY_cav(ω) and
T_u(x0+rω)=x0+[r+Rχ_rad(r)f_u(ω)]ω. Extend by the identity outside
the patch collar. Thus u is a real six-component vector.

For the full outgoing weak problem truncate at |x|=45/k. On the
zero-material H¹ space V_(h,β) of the untuned rounded domain use
the moments ℓ_j(v)=∫K0 φ_jv and their common nullspace W_(h,β).
Pull back by T_u and use the bilinear form
B_u(v,w)=∫(A_u∇v·∇w-k²J_uv w)-〈Λ_(45/k)Tr v,Tr w〉,
where J_u=det DT_u and A_u=J_uDT_u^-1DT_u^-T; Λ_(45/k) is the full
outgoing DtN on that sphere. Let w_j∈φ_j+W_(h,β) solve
B_u(w_j,t)=0 for all t∈W_(h,β), and set Z_ij=B_u(w_i,w_j).
These definitions retain the full infinite complement. The real
six-root equation in the conclusion means equality of all six
independent entries of this symmetric Z's real part. The physical
lifts are w_j∘T_u^-1. Their far-field columns are F_h, their full
Gram is G_h=F_h*F_h, and their original-plane load is
b_h=4πF_h(-d). The complementary field v_h is the solution on
W_(h,β) driven by 〈∂rp-Λ_(45/k)p,Tr t〉. The total physical field
is w^phys α_h+v_h^phys with Zα_h=b_h; it is not a field obtained by
discarding the complementary source. All these objects are at the
same (h,β,u) when used together.

## Proposition: the complete finite construction

Choose, before the grid and geometry are frozen, a point θ_* such that

 Im(conjugate(g(θ_*))g'(θ_*))≠0,
 g(θ_*+π)≠0.                                             (S1)

The proof establishes that such a point exists; the second condition
is not inferred from the first. Put y_*=Y(θ_*,0).
For a sufficiently large even integer n≥8, let s=2π/n and use the
unchanged positive product periodic rule with nodes
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s,
i,j=-n/2,...,n/2-1, and raw rows v_ij=s²J(θ_i)f(θ_i,φ_j).
Make a real perturbation of total size at most s^8, writing r_ij
for the perturbed rows, so all directions are distinct and all
first and third coordinates are nonzero.
Let p0=(n/2-1,n/2-1), w=(n/2-2,n/2-1),
p+=(0,0) and p-=(-1,0).

Replace the one existing p0 row, as in 0344, by its nonzero horizontal
feedback row (Re ζ,Im ζ,0) at y_*. Set e_src=s³/k.
The initial ζ solves the complete passive feedback equation.
It is chosen only once. There are exactly m=n² physical channels;
the original far p0 endpoint has no channel thereafter.

There is a smooth real path, defined on a neighborhood of [0,1],
which changes only three existing whole-row strengths:

 σ_w(τ)=1+τ,
 σ_+(τ)=1+x_+(τ),  σ_-(τ)=1+x_-(τ),
 |x_+(τ)|+|x_-(τ)|≤C s²,  x_+(0)=x_-(0)=0.              (S2)

All other strengths, including that of ζ, equal one. Every multiplier
is positive. Endpoints and all row directions stay fixed.
For these full columns H_τ let ρ_τ=ρ(H_τ). The two balancing variables
solve the exact two-real equation

 q_C(y_*)/ρ_τ+
 Σ_(p≠feedback) σ_p(τ)(r_p1+i r_p2)K_y_p(y_*)
             =-ζ/(2π e_src³).                           (S3)

No complex row is reselected and no free feedback equation is invoked
after the initial design. The scalar multipliers in (S2) are the
actual extra source controls used to maintain (S3).

Let c_τ=ρ_τ c0. The full real symmetric interpolation matrix A_τ
specified in P satisfies

 (A_τ-ikG_τ)c_τ=b_load,τ,
 G_τ≥λ_min(G0)I/2, 3/4<ρ_τ<5/4.                         (S4)

All six entries of A_τ are implemented by the same six cavity controls.
They are not unused controls after another retuning.

Define y_bar=Y(θ_*+π,π), f_bar=f(θ_*+π,π),
D=J(θ_*+π)P_y_bar f_bar^T, and

 r_D=[-Im(c0* b_D)-2k Re〈F0c0,F_Dc0〉]/(kE0),
 L=Dc0+r_D Pg, b_D=4πD^∞(-d), F_D=D^∞.                  (S5)

Here r_D is real. The candidate proves L≠0 in X and, uniformly in
τ∈[0,1],

 R_src(τ):=Pg-ρ_τ H_τc0=(1-τ)s²L+O_Y_plus(s³).          (S6)

This is the COMPLETE original finite-source residual, including raw
quadrature, real-row perturbation, removed row, fixed feedback row,
passive rescaling and the third column. The raw periodic quadrature
error is O(s^4), proved for the actual source kernel without an
assumed analytic strip.

The complete source conormal
q_src,τ=q_C+ρ_τΣ_p σ_p(r_p1+i r_p2)K_y_p
has exposed transverse zeros of opposite index throughout the path.
On its positive-index moving chart Ψ_τ, constants independent of n
give, after reducing a fixed κ>0,

 r_s=κs³,   c s²≤λ_τ≤C s²,
 ||D(q_src,τ∘Ψ_τ)-λ_τI||≤λ_τ/32 on |z|≤2r_s.           (S7)

These charts stay in a preassigned source-free pair of surface
neighborhoods of size O(e_src), with room for the whole center path.
They are not claimed to remain in the initial tiny chart.

There is one finite set of actual routes, with all its original
rounding included, and one strictly positive h_* such that the
literal radius family

 r_p(h_*,τ)=ℓ_p h_*[1+h_*β_p(τ)],
β_p(τ)=β_p(0)+μ^-1 log σ_p(τ),
β_p(0)=μ^-1 log(|r_p|/[γ sqrt(3/(4π))ℓ_p³]),             (S8)

together with the SAME six real roots
Re Z(h_*,β(τ),u_h(τ))=t_*² A_τ,
t_*=h_*³exp(-μ/h_*),
gives a smooth path D_τ of actual legal materials. In (S8) radii are
dimensionless; physical radii are divided by k.
The rounding is the full be009 smoothed-min construction at width
h_*²/100. Mouth rims move; the proof accounts for this motion.
No fixed-mouth C1 transmission theorem is imported.

At this SAME h_*, the actual residual R_τ=U_B-U_Dτ satisfies

 sup_(0≤τ≤1)||R_τ-(1-τ)s²L||_X≤s²||L||_X/32,             (S9)
 ||R_(3/4)||_X≤(9/31)||R_0||_X<||R_0||_X/2,
 ||R_(15/16)||_X≤(3/7)||R_(3/4)||_X<||R_(3/4)||_X/2.    (S10)

Both comparisons are against the actual residual before that update,
with no preprocessing that increases it. Along the entire path the
norm is at most (33/31)||R_0||_X. The original physical initial body
is D_0. The design, channel count and h_* do not change.

The complete physical fields, including the complementary field,
original load and actual third coefficient, converge uniformly to
the above source path before h_* is selected. The actual exposed
charts, their inverses, positive annuli and winding margins are paid
uniformly. Channel radii are ≥c_m h_*/k, complete reach is
≥c_m h_*²/k, and the outer gap is ≥δ. For every fixed integer j,
P gives finite bounds for the complete ambient maps and inverses,
their cumulative C^j costs, finite regraphs, full weak inverse,
source maps, and exposed-chart inverse derivatives. These bounds
can be large; no sum over infinitely many updates is asserted.

## Exact obstruction and uncompleted part of H

Let S_n be the real span in X of all
P_y_p and iP_y_p, using EVERY endpoint of the final existing list.
It contains the output of any three-mode solve with those endpoints,
irrespective of the chosen positive strengths and six real A entries.
The candidate constructs the norm-one real functional

 ℓ_n(v)=Re〈r_perp,v〉_X/d_n,
 r_perp=Pg-Π_Sn Pg,  d_n=||r_perp||_X>0.                 (S11)

An explicit finite Gram formula for d_n is given in P.
The independent compact box is as follows. Let σ_w range over
[1/2,5/2], σ_± over [1/2,3/2], and every other final existing
strength, including the feedback strength for this box only, over
[1-ε_b,1+ε_b]. Choose 0<ε_b<1/2 sufficiently small that the complete
Gram stays ≥g_K I for some g_K>0 throughout the box. The three
exceptional rows have size O(s²), so the proof establishes this
choice. Let K_β be its logarithmic image under (S8), and let
K_A={A=A^T real: ||A||≤A_max}, where A_max exceeds the maximum
of ||A_τ|| by one. These boxes are fixed before h is selected.
For each (β,A) in this box, use the same-root domain
D_(h,β,A) and the complete limiting coefficient
c(β,A)=(A-ikG(β))^-1b_load(β). The full physical model error
ε_phys(h)=sup_(K_β×K_A)||U_D(h,β,A)-[V+H(β)c(β,A)]||_X
tends uniformly to zero. We may additionally choose the initial h_* so that
ε_phys(h_*)≤d_n/4. Every state in that entire box then obeys

 ℓ_n(U_B-U_D)≥3d_n/4.                                   (S12)

Consequently a half-step within that box is impossible from a state
with residual norm <3d_n/2. This is a quantitative threshold for that
restricted finite-endpoint family, not a claim that the initial or
first updated residual lies below it. Equations (S9)–(S10) prove the
opposite of an asserted first-step obstruction.

Two finite successful updates do not provide a noncircular full H
input class closed under the required later ordinary inner/outer
motions, with every new target eligible for a further affordable
update. The class cannot be defined as the path's successful
outputs, and the finite-endpoint floor cannot be hidden by such a
definition. The still missing arrow is an actual next-target/control
criterion on an independently specified class allowing the needed
whole-wall motion, proved at this new state with its full costs.

The conclusion is the two finite physical decreases, their complete
path costs and actual chart control, and the restricted-continuation
floor. It makes no assertion that full H reentry is achieved or
impossible. A reusable full-wall target/price class, summable infinite
updates and a distinct legal exact equal-FF4 pair remain outside its
scope.

