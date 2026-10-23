Native fact_get: affc6ad13adab66d, with_proof true, project default bound to this project.
Exact scope extraction; not a new verification.

Statement lines 140-178:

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

Proof lines 304-353:

## 4. The complete leading residual and its nonvanishing

Let D_s=s^-2 P_y_p0 r_p0^T. Smoothness of f,J,P away from the observer
and (2.3) imply D_s=D+O(s) in the full column Y_plus norm, where D
is defined in S. The far neighbor is only distance O(s/k) from p0
in source coordinates. Thus

 P_y_w r_w^T=P_y_p0 r_p0^T+O_Y_plus(s³).                 (4.1)

The near balances add O(s²) times rows of norm O(s²), hence O(s^4).
The fixed feedback contributes O(s^8). Using (2.2) and (2.3),

 H_τ=H0-(1-τ)s²D+O_Y_plus(s³),                          (4.2)

uniformly on [0,1]. The same estimate holds in the product with
the old collar norm and in the smooth full far-field norms used
for b and G. No estimate singles out only the first two columns.

Write N(H)=-Im(c0*b(H)), E(H)=||F(H)c0||².
At H0, N=kE0 and ρ=1. Differentiation gives precisely r_D in (S5).
Since E is bounded away from zero, the quotient has bounded second
derivative on the fixed column neighborhood. Taylor's formula in
(4.2) therefore gives

 ρ_τ=1-(1-τ)s²r_D+O(s³),
 Pg-ρ_τH_τc0=(1-τ)s²(Dc0+r_DPg)+O_Y_plus(s³).            (4.3)

The leading field cannot vanish. Indeed Dc0 is
J(θ_*+π)g(θ_*+π)P_y_bar with a nonzero coefficient.
Suppose L=0 in X. It vanishes on the open exterior annulus,
and analyticity of homogeneous Helmholtz solutions propagates
that equality throughout the connected G_C. On every open
source-free part of Γ, P_y_bar has zero trace whereas Pg has
trace g. Hence r_D g=0 on Γ\{y_bar}. If r_D≠0 this contradicts
nonzero analytic g. If r_D=0 it would give P_y_bar=0 in G_C,
which is impossible: its conormal on nearby source-free wall
points is K_y_bar, with the nonzero r^-3 leading term (1.2).
This proof uses neither a cancellation-blind lower bound nor
continuity of singular fields through the source point.
Put L_X=||L||_X>0.

Let C_R be a fixed bound for the remainder in (4.3). Choose the
initial n sufficiently large that C_R s≤L_X/64, as well as all
earlier source conditions. Then, before any physical transfer,

 sup_τ ||R_src(τ)-(1-τ)s²L||_X≤s²L_X/64.                (4.4)

The value of L_X depends only on the fixed initial housing, target,
and selected θ_*. It does not depend on n or h.

Additional statement lines 178-230 (linked c_tau, full A_tau/Gram/load, passive derivative and full residual):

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
