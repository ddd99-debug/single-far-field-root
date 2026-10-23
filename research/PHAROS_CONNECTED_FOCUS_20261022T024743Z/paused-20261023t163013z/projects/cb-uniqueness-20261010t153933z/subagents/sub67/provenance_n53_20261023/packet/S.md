# N53 — One existing-row dipole correction on a jointly selected physical body

execution_backend: PHAROS. Worker stage11n. AUTHOR_UNVERIFIED.
This is a complete exploratory candidate, not a fact or an H claim.
The assignment prohibits fact_submit this round; none is made.
All new arguments are internal to S/P. Mathematical predecessors are
accepted affc6ad13adab66d and be009316fe50f7a8, at their native scopes.
N52 is awareness only. Its physical C1 estimate is not used.

## Data, conventions and actual starting state

Fix k>0 and d in S² and the original incident p(x)=exp(ik d·x),
with coefficient one. A legal material is a nonempty bounded
path-connected open set with connected compact embedded one-sided
C∞ complete boundary and connected own exterior. Its actual
sound-soft total field is U_D=p+s_D. The outgoing scattered field
has full complex FF4 F_D, defined by
s_D(rω)=exp(ikr)F_D(ω)/(4πr)+O(r^-2).

Use exactly the accepted toroidal construction: R0=32/k, a=8/k,
B={(sqrt(x1²+x2²)-R0)²+x3²<a²}, with e3=d; its complete inward
continuation width ε_B; δ=min(ε_B/4,1/(2k)); b=a-δ; and the
housing C with cross-section radius b. Put Γ=∂C, V=U_C, and
let W be the actual continuation of U_B to G_C. Write g=W|Γ,
so W=V+Pg for the complete physical-area exterior Poisson
operator P of C. Its point kernel is P_y, and
K_y(x)=∂ν_C,x P_y(x) off the diagonal. Material normals point
into fluid.

The observations are the master
 X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
 Y_plus=H²({46/k<|x|<54/k};C)⊕H²(S²;C),
with the full FF4 as second component and squared-sum norms.
The H² conventions are precisely those of affc. No weights,
angles or domains are changed. All physical paths are supported
in |x|<44/k; the complete weak problem is truncated at 45/k.

Set
 Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
 J(θ)=b(R0+b cosθ), f(θ,φ)=(Re g(θ),Im g(θ),cosφ),
 H0=(Pf1,Pf2,Pf3), c0=(1,i,0)^T, F0=H0^∞,
 G0=F0*F0, E0=||F0c0||²_L²(S²)>0.
Here ∞ denotes ordinary far field; FF4 is 4π times it.
For real three-column source data H put
 F=H^∞, G=F*F, b_load=4πF(-d),
 ρ(H)=-Im(c0*b_load)/(k||Fc0||²).
The complex inner product is conjugate-linear in its first slot;
real Hilbert pairings take its real part. All norms of finite
matrices are Euclidean operator norms.

Choose θ_* with Im(conj(g)g')(θ_*)≠0 and g(θ_*+π)≠0 as in
accepted affc. For sufficiently large even n set s=2π/n and use
the same shifted n×n grid
 θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s.
Its raw rows are v_ij=s²J(θ_i)f(θ_i,φ_j).
Use the accepted perturbation r_p=v_p+ε_p,
Σ|ε_p|≤s^8, with distinct directions and nonzero third entries.
The deleted reference index is p0=(n/2-1,n/2-1), the surviving
far index w=(n/2-2,n/2-1), and the near indices are p+=(0,0)
and p-=(-1,0). The p0 physical channel has already been replaced
by the single fixed horizontal feedback row
r_fb=(Re ζ,Im ζ,0) at y_*=Y(θ_*,0), with e_src=s³/k and
the exact initial affc feedback equation. There are m=n²
channels throughout.

Use the accepted positive-strength path τ∈[0,1], with
σ_w=1+τ, σ_±=1+x_±(τ), and the exact affc conormal balance.
Its complete source at τ=1 is denoted H_start.
All routes, mouths, rounding, six controls and roots below are
chosen before one positive h_* is frozen. The resulting actual
old corridor includes a body D_start at τ=1. Define, BEFORE
any new movement or retuning,
 R_start=U_B-U_D_start, e1=||R_start||_X.
The new path begins at exactly D_start, not at a source surrogate.

## Proposed finite correction

Write θbar=θ_*+π, φbar=π, θw=θbar-3s/2,
φw=φbar-s/2. Define the full column-valued function
 T(θ,φ)=J(θ)P_Y(θ,φ) f(θ,φ)^T, D1=∂θT(θbar,φbar).
For a real source-column perturbation E let F_E=E^∞ and
 b_E=4πF_E(-d),
 r1(E)=[-Im(c0*b_E)-2k Re〈F0c0,F_Ec0〉]/(kE0).
Put L1=D1c0+r1(D1)Pg and L1_X=||L1||_X.
The proof establishes L1_X>0 and finite ||L1||_Y_plus.

There is a fixed real a_vec=(a1,a2,0), |a_vec|<s^8,
selected before geometry, such that for 0≤λ≤1
 θλ=θw+λs/2, yλ=Y(θλ,φw),
 bλ=2s²J(θλ)f(θλ,φw)+2ε_w+λ a_vec                 (N1)
is nonzero and ξλ=bλ/|bλ| avoids EVERY other existing cavity
entry direction. Its entire path stays in a fixed small cap
about the initial ξ_w. The proof gives an avoidance selection,
not an assumption that a straight interpolation is collision free.
In particular b0=2r_w exactly. All three entries in (N1) are REAL.

Only this existing far endpoint/direction is moved. Its positive
strength is |bλ|; no free complex coefficient is used. The existing
near rows acquire additional REAL multipliers z_±(λ), z_±(0)=0,
|z_+|+|z_-|≤C s³. They solve
 q_C(y_*)/ρ(Hλ)+Σ_(p≠fb) α_p(λ)K_y_p(λ)(y_*)=C_s,     (N2)
where C_s=-ζ/(2πe_src³), α_p is the sum of the first row entry
and i times its second, and
 Hλ=H_start-2P_y_w r_w^T+P_yλ bλ^T
                         +Σ_(p=±) z_p(λ)P_y_p r_p^T.  (N3)
All other rows and endpoints are fixed. The total near strengths
1+x_p(1)+z_p remain positive. The fixed feedback row is unchanged.

For cλ=ρλc0, use the complete real symmetric interpolation
 Aλ=R Q^T+Q R^T-Q(Q^T R)Q^T,
 Q=X_c(X_c^TX_c)^(-1/2), R=Y_c(X_c^TX_c)^(-1/2),
 X_c=[Re cλ,Im cλ],
 Y_c=[Re b_load,λ-kGλ Im cλ, Im b_load,λ+kGλ Re cλ].
Then (Aλ-ikGλ)cλ=b_load,λ. The full Gram, load, third
equation and all six real entries are retained.

The complete SOURCE residual, reconstructed without N52, satisfies
 R_src,start=Pg-ρ(H_start)H_start c0=s³L1+O_Y_plus(s^4),
 Pg-ρλHλc0=(1-λ)s³L1+O_Y_plus(s^4).                  (N4)
All constants in these source remainders are independent of large n.
The exact entire-row derivative and its sign are proved in P.
Displacement a s in θ would give leading coefficient 1-2a;
thus the positive half-spacing in (N1) is derived by cancellation.

The existing routes admit a real smooth transport γ_p,λ, straight
and normal at every endpoint, with positive uniform mutual, wall,
curvature, length and tube-neighborhood margins. Some other route
interiors may also be transported by the ambient isotopy; all their
changed lengths, radii, roots and costs are charged. Their endpoints
and row vectors stay fixed except for the stated near strengths.
There is still one cavity with precisely the original three modes
and the same six tuning profiles on one protected patch.

If ℓ_p(λ) are actual DIMENSIONLESS arclengths and b_p(λ) are
the complete real row vectors, use exactly
 β_p(λ)=μ^-1 log(|b_p(λ)|/
                [γ sqrt(3/(4π))ℓ_p(λ)^3]),
 r_p(h,λ)=ℓ_p(λ)h(1+hβ_p(λ)), t_h=h³exp(-μ/h).         (N5)
Here μ² is the unit-disk ground eigenvalue and γ>0 is the full
be009 entrance/exit cell constant. The literal material is the
accepted smoothed-min positive set for K0, C and these Euclidean
distance tubes, rounded at h²/100, followed by T_u. Physical tube
radii are r_p/k. K0 is the original radius-z1/k cavity centered
at x0=R0e1; z1 is the first positive zero of spherical j1.
Its three normalized real modes are the be009 degree-one modes.
T_u is the original six real cavity-quadratic control map.

The full three-moment weak construction has one uniform
complementary inverse and the same unique small real roots
 Re Z(h,λ,u_h(λ))=t_h² Aλ, |u_h(λ)|≤C_n h³.
For the actual complete fields on this moving family, including
the complementary field, all three coefficients and the original
load, P proves a uniform modulus
 E_plus(h)=sup_λ||U_D(h,λ)-[V+ρλHλc0]||_Y_plus→0.       (N6)
It is a newly proved compact-family C0 extension. Neither (N6)
nor accepted affc C0 convergence is differentiated.

One joint INITIAL selection of finite n, the original finite
routes/control support, and h_*>0 satisfies the old affc corridor
AND this new corridor. At this SAME h_* the proposed conclusion is
 0<||U_B-U_D(h_*,1)||_X≤e1/31<e1/2,
 sup_(0≤λ≤1)||U_B-U_D(h_*,λ)||_X≤(33/31)e1.             (N7)
The predeclared required fraction is q=1/2; 1/31 is a stronger
consequence of the chosen slack. This is not asserted for an
arbitrary h previously selected only for affc or N52.

All fixed C^j ambient, inverse, normal, path, root and regraph
costs are specified in P and SELECTION_LEDGER. At this same
positive h_* the full boundary has reach at least c_n h_*²/k,
channel radii at least c_n h_*/k, and gap to ∂B at least δ.
Material, boundary and own exterior remain connected; genus m
and cavity/channel counts are unchanged. The complete weak
inverse is bounded by C_n(1+C_n t_h*^-2), not by a favorable
h-uniform full-resolvent constant.

## Endpoint data and exact limits of the conclusion

On the protected exposed pair of housing neighborhoods, the
complete actual q has opposite-index transverse zeros, and a
positive-winding annulus with the same finite-design chart
reserves as affc. Actual zero centers, q-coordinate inverses,
area densities and their derivatives are recomputed at every λ.
The material there is geometrically unchanged, but q is not.
Area-corrected profile transport preserves its actual mean.
The outer body, its actual q_B and field are fixed on this probe.

The endpoint has paid geometry, full operator and actual local
q/area/support/tuning data. No independent next-target correction
criterion is established. The old affc endpoint list has changed;
its separating functional cannot be reused unchanged. For each
new list the finite-source distance is again positive, and the
proof constructs a positive minimum on THIS compact corridor.
This prevents interpreting this finite path as an invariant exact
tail. It does not forbid more general actual wall motions.

Large housing patches remain stationary and B is fixed. This
probe does not establish pinned task3.2/4.1 geometric escape,
the first full H reentry, an all-state controller, summable
infinite costs, or an exact distinct legal equal-FF4 pair.
Those are not conditional conclusions hidden inside this S.

