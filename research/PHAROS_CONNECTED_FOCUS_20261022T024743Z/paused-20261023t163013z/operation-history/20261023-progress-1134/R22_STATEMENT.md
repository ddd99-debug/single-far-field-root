# Existing-channel finite net descent with compensated exposed charts

execution_backend: PHAROS. Worker stage11r2a, continuation R22.
Status: AUTHOR_RESEARCH, UNVERIFIED. This is a complete partial-result
candidate and a precise remaining-interface report, not a completed H.
No fact_submit is authorized by the current TASK and none is made.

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
F0=H0^∞ and E0=||F0 c0||_L²(S²)².
Superscript ∞ denotes ordinary far field, so FF4 is 4π times it.

For any real three-column source map H, write
F=H^∞, G=F*F, b_load=4πF(-d), and
ρ(H)=-Im(c0* b_load)/(k||F c0||²).
The full G, its cross terms and all three equations are retained.

## Candidate proposition: what is actually constructed

Choose, before the grid and geometry are frozen, a point θ_* such that

 Im(conjugate(g(θ_*))g'(θ_*))≠0,
 g(θ_*+π)≠0.                                             (S1)

The proof establishes that such a point exists; the second condition
is not inferred from the first. Put y_*=Y(θ_*,0).
For a sufficiently large even integer n, let s=2π/n and use the
unchanged positive product periodic rule with nodes
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s,
i,j=-n/2,...,n/2-1, and raw rows v_ij=s²J(θ_i)f(θ_i,φ_j).
Make a real perturbation of total size at most s^8 so all directions
are distinct and all first and third coordinates are nonzero.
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
 β_p(τ)=β_p(0)+μ^-1 log σ_p(τ),                           (S8)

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
On a predeclared compact positive-strength/symmetric-A box containing
the path, its full physical model error ε_phys(h) tends uniformly
to zero. We may additionally choose the initial h_* so that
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

This packet establishes neither that such first reentry is impossible
nor that it has been achieved. It gives a candidate for the concrete
finite physical decrease and chart part, plus a rigorous-scope floor
test for its restricted continuation. H and the original equal-FF4
endpoint remain unproved; no new fact is claimed.
