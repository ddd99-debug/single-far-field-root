# N53 complete actual existing-row dipole correction candidate

AUTHOR_UNVERIFIED. No fact_submit is authorized or made. H, geometric escape, next-target eligibility and the exact original CB pair remain open.

Plan GM8669da7989cf1653; main plan GM81677f9f7b4ac5d7. All new subclaims below are internal to this one proof attempt; none is an accepted building block.

<!-- BEGIN S.md -->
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

<!-- END S.md -->

<!-- BEGIN P.md -->
# N53 carrying proof — AUTHOR_UNVERIFIED

This is one proposed proof. No new assertion below is an accepted
predecessor. The accepted inputs are fact_id affc6ad13adab66d
and fact_id be009316fe50f7a8. In particular no N52 derivative,
receiver or moment assertion is cited. The source expansion
suggested there is reconstructed in §1. The new physical C0
extension is proved in §§4–6, before the physical comparison.

## 1. The full source at tau=1, the sign, and the row to move

All source estimates in this section use the complete Y_plus
column norm, together with the full smooth far-field norms for
the original load. Accepted affc P(1.4)–(1.6) gives bounded
source derivatives of every fixed order on this observer.
Its periodic Fourier estimate P(2.2) gives
 ||H_raw-H0||≤C_Q s^4.                                  (1.1)
The complete perturbed rule changes this by at most C s^8.
The fixed feedback field is O(s^8), and its coefficient ζ is
not reselected here.

The deleted raw location and the doubled survivor have coordinates
 (θbar-s/2,φbar-s/2), (θbar-3s/2,φbar-s/2).
For T defined in S, the fundamental theorem of calculus gives
 P_y_p0 r_p0^T-P_y_w r_w^T
 =s²∫_(θbar-3s/2)^(θbar-s/2) ∂θT(t,φbar-s/2)dt+O(s^8)
 =s³D1+O(s^4).                                          (1.2)
The last bound follows by subtracting ∂θT(θbar,π) under the
integral; the derivative difference is bounded by C s.
Thus it retains derivatives of J, of all THREE real entries of f,
and of the complete Poisson/far-field kernel.

At τ=1, the exact source bookkeeping is
 H_start=H_raw,pert-P_y_p0 r_p0^T+P_y_w r_w^T
        +P_y_* r_fb^T+Σ_(p=±)x_p(1)P_y_p r_p^T.
The near rows have norm O(s²) and x_p(1)=O(s²), by accepted affc.
Together with (1.1)–(1.2) this proves
 H_start-H0=-s³D1+O(s^4).                                (1.3)

On the accepted source neighborhood E(H)=||H^∞c0||²≥E0/2,
and the real-smooth quotient ρ has bounded derivatives of each
fixed order. Its derivative at H0 is exactly r1(E) in S:
differentiate its linear numerator and quadratic denominator,
using -Im(c0*b0)=kE0 and ρ(H0)=1.
For the real-smooth source residual map
 Ssrc(H)=Pg-ρ(H)Hc0
one has
 DSsrc(H0)[E]=-E c0-r1(E)Pg.                             (1.4)
Taylor's integral remainder and (1.3) now yield
 R_src,start=s³L1+O_Y_plus(s^4).                         (1.5)
No physical approximation has been differentiated.

The nonvanishing is essential. The coefficient of the
source-derivative column ∂θP_ybar in D1c0 is
J(θbar)g(θbar)≠0. If L1 vanished in X, its field would vanish
on the full open annulus, hence throughout connected G_C by
analytic continuation for the homogeneous Helmholtz equation.
On a source-free wall patch its trace is r1(D1)g, since both
P_ybar and its source derivative have zero trace there. Nonzero
analytic g implies r1(D1)=0. The remaining conormal would be
 Jg ∂θ,y K_y|ybar+(Jg)'K_ybar.
Accepted affc P(1.2), including its differentiated remainder,
gives a nonzero directional r^-4 singularity in the first term
when the observer approaches along the nonzero tangent Y_θ.
The second term and the differentiated curvature remainder have
order at most r^-3. They cannot cancel it. This contradicts
vanishing in G_C and proves L1_X>0. This argument applies to
the complete complex column, not its absolute value.

To derive the proposed correction, initially ignore the tiny
avoidance perturbation. Replacing the doubled row 2s²Jf by its
value at θw+a s changes the full field by
 2s²[T(θw+a s,φw)-T(θw,φw)]
 =2a s³D1+O(s^4)
uniformly for a in a fixed bounded interval. Equations (1.3)–(1.4)
therefore give (1-2a)s³L1 as the residual's leading term.
Since L1≠0, the unique cancellation in this one real displacement
coordinate is a=+1/2. A displacement in the negative direction
increases this leading coefficient. The factor two is the
ACTUAL doubled survivor at τ=1.

Moving only P_y, with the real row vector held fixed, yields only
J(∂θP_y)f^T. It does not account for
P_y(J'f+J∂θf)^T. In particular a scalar multiplier can supply
only a multiple of the old vector, whereas the latter vector
need not be parallel to it. We implement the entire vector
in S(N1) by a genuine direction and a positive strength.

## 2. A real collision-free row path, and exact linked balances

Let b_can(λ)=2s²J(θλ)f(θλ,φw)+2ε_w. For small s,
 b_can,3≤-c s², |b_can|≥c s²,
 |(b_can,1,b_can,2)|≥c s².                               (2.1)
The third inequality uses g(θbar)≠0, not the near-node phase
condition. All fixed λ derivatives of b_can are bounded; in
particular |b_can'|≤C s³. These estimates persist after adding
λ(a1,a2,0) with |a|<s^8.

Here is an explicit selection argument which avoids every entry,
including an entry extremely close to the starting direction.
Directions with nonnegative third coordinate cannot be hit.
For every other fixed entry let
 v_p=(ξ_p1,ξ_p2)/(-ξ_p3).
Collision with it at λ>0 would require
 a_H=[-b_can,3(λ)v_p-b_can,H(λ)]/λ=:A_p(λ).              (2.2)
At λ=0 the numerator is nonzero because b_can(0)=2r_w
and the initial directions are distinct. Thus for each p,
|A_p(λ)|>s^8 for all sufficiently small λ>0.
On the remaining compact interval, A_p is a smooth plane curve.
A C1 curve on a compact interval has zero plane area: partition
into intervals of length ε; a derivative bound covers the image
by O(ε^-1) disks of radius O(ε), whose total area is O(ε).
Its compact image has empty interior. The finite union of these
forbidden compact curves therefore has empty interior and is
closed. Its complement in the open disk |a_H|<s^8 contains
a rational point. Choose the first such point in a fixed
enumeration of rational pairs, and put a_vec=(a_H,0).

This gives the whole path bλ, not merely distinct endpoints.
It also supplies the strict margin
 d_ξ=min_(λ,p≠w)|ξλ-ξ_p|>0, ξλ=bλ/|bλ|.                (2.3)
All other directions are constant under their positive near
strengths. The horizontal feedback direction is included.
The path lies within C s of ξ_w by (2.1), is away from the
poles, and satisfies |ξλ'|≤C s. The possibly very small d_ξ
is charged in the geometric constants; it is not replaced
by a uniform-in-n separation.

Let Htildeλ=H_start-2P_y_w r_w^T+P_yλ bλ^T.
Direct differentiation of the ENTIRE moving row gives
 d/dλ(P_yλ bλ^T)
 =(s/2)(∂θP_yλ)bλ^T
   +P_yλ{s³[J'f+J∂θf](θλ,φw)+a_vec}^T
 =s³D1+O_Y_plus(s^4),                                  (2.4)
uniformly in λ. The terms involving ε_w are O(s^9);
the perturbation a_vec costs O(s^8). The same calculation holds
for every fixed conormal derivative on a neighborhood of y_*,
because this far arc stays a fixed positive distance away.
Integration, and its zero value at λ=0, give
 ||Htildeλ-H_start||≤C s³.

Write α_p=r_p1+i r_p2 and B_p=α_p K_y_p(y_*) for p=±.
Accepted affc P(3.1)–(3.3) proves the real inverse bound
 ||[B_+,B_-]^-1||_(C≃R²→R²)≤C.                         (2.5)
We use these same existing near rows. With
 ΔS_far(λ)=(bλ1+i bλ2)K_yλ(y_*)-2α_w K_y_w(y_*),
the required equation is exactly
 z=-[B_+,B_-]^-1{ΔS_far(λ)
       +q_C(y_*)[ρ(Htildeλ+Σz_pP_y_p r_p^T)^-1
                                  -ρ(H_start)^-1]}.    (2.6)
Its center value is O(s³), its derivative in z is O(s²),
and its derivatives in λ through any fixed order are bounded.
The O(s²) comes from the near column norm, not from ignoring
the passive factor. On |z|≤C_z s³, choose C_z once large
and then n large so the map preserves that ball and contracts
with constant ≤1/4. It has a unique smooth solution, z(0)=0,
|z|≤C_zs³, |z'|≤C s³. All total near strengths exceed 1/2.
Thus (N2) is exact, and
 Hλ-H0=-(1-λ)s³D1+O_Y_plus(s^4).                        (2.7)
All ordinary full far-field norms used for b_load and G obey
the same bounds.

The Gram remains real symmetric by the accepted reciprocity
identity for REAL source measures, and Gλ≥λ_min(G0)I/2.
Also 3/4<ρλ<5/4. The definition of ρ gives
Im(cλ*b_load,λ)+k cλ*Gλcλ=0.
Consequently X_c^T Y_c is symmetric and direct multiplication
of the interpolation formula in S gives AλX_c=Y_c.
This proves every entry of
 (Aλ-ikGλ)cλ=b_load,λ.                                  (2.8)
No third equation, mixed Gram term or original load is dropped.
The finite bound ||Aλ||≤3||Y_c||/ρλ and its derivative bounds
follow from the displayed formula; all six real entries are used.

Taylor expansion of Ssrc using (2.7) proves (N4).
Let C_sour be a common bound for its O(s^4) remainder.
This constant is independent of the avoidance clearance,
because only |a|<s^8 enters this SOURCE estimate.
As a signed source check, (2.4), (2.6) and (1.4) also give
 R_src'(0)=-s³L1+O(s^4),
 Re〈R_src,start,R_src'(0)〉_X
                   =-s^6||L1||_X²+O(s^7)<0            (2.9)
for sufficiently large n. The finite physical proof below uses
(N4), not a claim that (2.9) is a normalized physical derivative.

## 3. Transport of the existing entries, mouths and complete routes

The following is part of the one INITIAL finite design.
It does not change a previously qualified body after e1 is defined.
Select the original accepted routes once, with reserves for the
new corridor, and freeze them at λ=0. Choose the six-control
patch in the positive-third-coordinate hemisphere, away from
the finite fixed entries and polar caps. For large n the entire
moving entry cap in (2.1) lies in the negative hemisphere and
misses this patch. Make the six-control radial collar small enough
to miss every initial route. This is exactly the freedom in the
accepted be009 initial construction; no profile is added later.

The outer moving arc joins θw to θw+s/2 at φw. The deleted p0
has no channel. Every other grid endpoint is separated from this
closed arc by at least c s/k: the closest coordinate spacings
are at least s, apart from the absent p0 and the moving w.
The feedback point is a fixed distance away. Choose a surface
tube around this arc with radius less than one tenth this
minimum, and a fixed normal collar disjoint from K0 and the
protected exposed neighborhoods. In the coordinates
 (θ,φ,z)↦Y(θ,φ)+zν_C(θ,φ)
use the velocity (s/2)χ_λ(θ,φ,z)∂θ, with χ=1 near the
moving normal segment and zero outside this collar.
Its flow takes that WHOLE straight normal segment exactly to
yλ+zν_C(yλ), keeps z fixed, preserves Γ and C as sets, and
fixes all other endpoint neighborhoods.

At the inner entry use physical coordinates x0+(r/k)ω,
where r is a dimensionless radius, and the skew matrix
 Ωλ=ξλ' ξλ^T-ξλ ξλ'^T.
Since ξλ·ξλ'=0, Ωλξλ=ξλ'. The velocity
 χ_in,λ(r,ω) (r/k) Ωλω
with χ=1 near the moving radial segment transports it exactly,
preserves each concentric sphere, and is supported in an angular
neighborhood of radius less than d_ξ/10 about ξλ.
A radial cutoff and the moving cap keep it away from the six
controls, protected caps and all fixed entry neighborhoods.
The two wall collars are disjoint. Extend these two velocities
by zero to one smooth compactly supported field Wλ in |x|<44/k.
Its ambient flow Ψλ is the identity at λ=0, preserves both C
and K0, and fixes the protected control and exposed neighborhoods.

Let γ_p,0 be the existing dimensionless extended routes and put
γ_p,λ=k Ψλ(γ_p,0/k), followed by arclength reparameterization.
Denote the dimensionless conjugate flow z↦kΨλ(z/k) by Ψhatλ.
This transports every existing curve; no fresh arc is inserted.
Other curve interiors may move, which is allowed and paid here.
A diffeomorphism preserves their disjointness and embeddedness.
The specified end behavior preserves the straight normal collars.

Here are positive margins, stated before choosing h. Let
 L_Ψ=max(1,supλ||DΨhatλ||,supλ||DΨhatλ^-1||),
 M_j=maxλ||D^jΨhatλ|| and corresponding inverse bounds.
They are finite from the flow recurrence in §7, starting from
the explicitly constructed Wλ. If d0 is the minimum initial
mutual/unintended-wall clearance outside the declared end
collars, the corresponding moving clearance is at least
d0/L_Ψ. The undeformed C and K0 can be included in this
distance comparison because Ψλ preserves them as sets.
If ℓ0,min and ℓ0,max bound initial lengths, then
 ℓ_min=ℓ0,min/L_Ψ≤ℓ_p(λ)≤L_Ψℓ0,max=ℓ_max.              (3.1)
The straight end lengths retain a positive minimum a_end:
at moving endpoints the full normal segment has exactly the
same length; at fixed endpoints a smaller collar is fixed.
For initially unit-speed arcs, a curvature bound is
 κ_max=L_Ψ²(M_2+M_1 κ0,max),                            (3.2)
enlarged to at least one.

For explicit tubular margins, choose a positive small arclength
a_loc below a_end/4 and 1/(16κ_max L_Ψ). On each extended
initial embedded arc the minimum distance between parameter
points at separation at least a_loc is a positive d_far,0.
Take the minimum over the finite arcs, and include the initial
inter-arc clearances. Images have separation at least
d_far,0/L_Ψ. Local arclength graphs have turn at most
κ_max times arclength and therefore injective normal disks
for radius below 1/(8κ_max), after decreasing a_loc if needed.
Thus a common usable tube neighborhood radius is any
 0<r_tub<min(a_loc/(16L_Ψ),1/(16κ_max),
            d_far,0/(16L_Ψ),d0/(16L_Ψ)).               (3.3)
These constants can be tiny but are strictly positive and defined
from the actual finite path. They supply fixed neighborhoods
for the Euclidean distance functions and their smooth extensions.

Use the exact lengths in (N5), for ALL transported routes.
Positive row norms have a uniform lower bound after n is fixed;
this includes the small fixed feedback and both near strengths.
Consequently every β_p(λ) and every fixed parameter derivative
is finite. There is a compact β box containing these values,
and ℓ_min>0. The normalization identity is precisely
 γℓ_p(λ)^3exp(μβ_p(λ))sqrt(3/(4π))ξ_p(λ)=b_p(λ).         (3.4)
At λ=0 it agrees with the literal affc τ=1 radius:
the far row has strength two, the near strengths are
1+x_p(1), all routes are γ_p,0, and the other parameters agree.
This equality will also identify the small root at λ=0.

For fixed h define the tubes from their actual Euclidean distances,
use (N5), and form the SAME convolution-of-min material with
ε_round=h²/100. Choose the extension cutoffs smoothly in the
finite moving tube charts, equal to the accepted extensions at
λ=0. The inner and outer wall defining functions are unchanged.
Near each corner only one wall and one tube function are active;
their independent gradient directions are uniformly separated.
All radii are between ℓ_min h/2 and 3ℓ_max h/2 for
h max|β|≤1/2. Take h small enough that the radii and rounding
fit inside (3.3), the straight collars and the protected reserves.
This gives smooth real domains for every λ. Full transport of the
actual rounded surfaces and its costs are supplied in §7.
The centerline flow alone is not being substituted for that surface
transport or for the physical C0 theorem.

## 4. Entire complementary inverse and all three moving moments

Write V_(h,λ) for the ambient zero-material H¹ space of the
untuned rounded body inside |x|<45/k, and
 ℓ_j(v)=∫_K0 φ_j v, W_(h,λ)=∩_(j=1)^3 ker ℓ_j.
These are the original THREE moments, without a mode deletion.
Use the complete outgoing weak form B_u and Λ_45/k of be009.
The six controls are supported on the same fixed protected patch
and vanish near every route for all λ.

We prove uniform complementary invertibility, rather than infer it
from fixed-h compactness. If h_l→0, λ_l∈[0,1], pass to
λ_l→λ∞. The route curves converge in every fixed C^j norm by §3.
Every point in C\closure(K0) off the finite limiting curves
has a neighborhood eventually in the material. Thus a bounded
ambient H¹ sequence from V_(h_l,λ_l) has weak limit zero there.
The limiting curves have volume measure zero, so its limit is in
 V0=H¹_0(K0)⊕{zero-Γ exterior space up to 45/k}.
Ambient H¹ gives the zero wall traces. V0 is a subspace of every
V_(h,λ), since min-convolution enlarges the fluid and the housing
and cavity themselves are fixed. The moments pass to the limit.

The accepted be009 P§4 proves invertibility on W0 using the
entire closed-cavity complement, whose only k² eigenspace is the
three degree-one modes, and the full outgoing exterior inverse.
Its positive form Q=∫|∇v|² minus the Laplace spherical DtN
controls ambient H¹. The mass and outgoing-minus-Laplace DtN
are compact corrections. Suppose the W_(h,λ) inverse norms
were unbounded along the sequence. Unit approximate null vectors
can be tested against every fixed element of W0; their weak limit
is a W0 null vector and hence zero. Testing against their complex
conjugates, which still have zero real-mode moments, makes the
compact corrections vanish. Q then forces their unit norms to
zero, a contradiction. This proves one M_W for all small h and λ.

The fixed six-control coefficient perturbation is uniformly small
in form norm on a fixed complex u ball. Its Neumann series
therefore preserves this bound on that ball. Complex u is used
only for coefficients on fixed spaces; physical parameters remain
real. The small lift errors and Schur matrix satisfy uniformly
 ||w_j-φ_j||_H¹≤C_n(h^(3/2)+|u|),
 ||Z(h,λ,0)||≤C_n h³.                                  (4.1)
Indeed the complete inner aperture caps have area ≤C_n h²
uniformly. The fixed sphere trace H¹→L⁴ bounds their forcing
dual norm by C_n h^(3/2), and a second cap trace bound gives Z.
This retains all moments even when one mode has zero entry value.

The exact u derivative is
 D_u Z_ij[v]=(D_u B_u[v])(w_i,w_j),                     (4.2)
since the u derivatives of lifts have zero fixed moments.
Replacing w_i,w_j by φ_i,φ_j costs O_n(h^(3/2)).
The limiting real six-coordinate derivative is the SAME matrix
 L:u↦-R³q0²∫_S² f_u Y_cavY_cav^T,
where R=z1/k, q0=Nk j1'(z1)<0 and
Y_cav=sqrt(3/(4π))ω. Its invertibility follows from the accepted
positive Gram of six quadratic forms on the fixed open patch.
It is independent of the moving entry because the limiting
cavity and the controls are fixed. Uniform second u derivatives
follow by the bounded weak inverse and fixed coefficient
derivatives. The contraction used in be009 now has common ball
|u|≤C_n h³, Lipschitz constant ≤1/2, and u-Jacobian inverse
at most 2||L^-1|| for every λ and every bounded target A.
It gives the same unique real root
 Re Z(h,λ,u_h(λ))=t_h² Aλ.                              (4.3)

Fixed-h smoothness does not omit moving moments. The actual
rounded-domain flow in §7 preserves K0 as a set. Pulling back
by it makes the moments integrals on FIXED K0 with densities
φ_j(Φλ x) det DΦλ. These densities and all fixed parameter
derivatives are smooth inside K0 with their correct zero trace.
A local right inverse for the three moments is obtained by
pulling back the three original φ_j. Its moment matrix is
invertible; on finite parameter subintervals one can equivalently
invert its explicit finite Gram. The pulled-back saddle system
 [B  ℓ^T; ℓ  0](w,η)=(0,e_j)
therefore has a bounded inverse. Its equations include derivatives
of BOTH entries of the saddle block, not just derivatives of B.
Smooth dependence follows by the inverse identity. The roots
in (4.3) agree on overlaps by uniqueness in the same small ball.
At λ=0 the literal space, source, target and root coincide with
accepted affc at τ=1. Thus there is no initial physical retuning
or preparation before R_start.

## 5. Uniform complete receiver, relative propagation and aperture cells

Compactness of the parameter interval is not a normalized
transmission proof. We now check the estimates that retain the
factor t_h, including their uniform dependence on the moving
geometry. Everything in this section is on one fixed finite n;
no n-uniform receiver or routing constant is asserted.

Use dimensionless coordinates. Set r_p=ℓ_p h(1+hβ_p).
Choose M>4 and cut each tube at Mr_p and ℓ_p-Mr_p in the
uniform straight collars. The receiver contains ALL outer stubs,
all rounded mouths and the entire exterior of the fixed C up to
the full truncation sphere. Its energy is sesquilinear:
 a_rec(v,w)=∫rec(∇v·∇conj(w)-v conj(w))
              -〈Λ_dim Tr v,conj(Tr w)〉.                (5.1)
It has no artificial terminal impedance replacing other mouths.

Uniform coercivity on homogeneous outgoing receiver solutions
with arbitrary complex cut traces follows as follows. Reflection
in each straight cut, followed by a cutoff in a second strip of
length r_p, extends a receiver field into the ambient domain
with a uniform H¹ bound. Transverse Poincare pays the cutoff
term r_p^-2||v||². The radius ratios, straight lengths and
disjointness constants are uniform by §3. If
Re a_rec(v,v)≥c||v||_H¹(rec)² failed along h_l→0, λ_l→λ∞,
normalized fields would have a weak ambient limit solving the
outgoing zero-wall exterior problem away from the finitely many
LIMITING mouth points. The points are distinct. A radius-ε cutoff
at each has gradient-square integral O(ε); on smooth tests,
then by H¹ density, this removes them from the weak equation.
The limit is therefore the zero-wall outgoing field on G_C,
which is zero. Compact mass and outgoing-minus-Laplace terms
vanish. The positive gradient plus Laplace boundary energy,
together with the extension estimate, contradicts unit receiver
norm. This proves
 Re a_rec(v,v)≥c_n||v||_H¹(rec)²                         (5.2)
uniformly in the new family. Conjugation in (5.1) is essential.

For |u|≤c h², (4.1) bounds the inlet energy of every lift.
On a scaled straight inlet strip, transverse Poincare and the
homogeneous elliptic equation bound the value/conormal pairing
by C_n h³ in physical dimensionless energy. The coefficients
on these strips are Euclidean even for complex u, because T_u
is supported away from the channels. All transverse modes enter
this estimate.

Choose a relatively parallel orthonormal normal frame on each
moving curve, smoothly in λ; the interval of λ permits this by
solving its frame ODE from smooth initial frames. In arclength
coordinates the exact tube metric is
 diag(g_p²,r_p²,r_p²), g_p=1-r_p c_p(s)·t, |t|<1.
All curvature derivatives needed below are uniformly bounded,
by the smooth finite flow and (3.1)–(3.3). Put
 B_h=μ/h-C_*, b_p=B_h/(ℓ_p-2Mr_p),
 ω_p(s)=exp(b_p(s-Mr_p)).
Take C_* larger than 2Mμ+μ max|β| and all the fixed curvature
penalties times ℓ_max, with a strict additional margin.
Expansion gives
 μ/r_p-b_p=[C_*-2Mμ-μβ_p]/ℓ_p+O_n(h)≥c_*>0.            (5.3)
The weights all equal exp(B_h) at the shared receiver.

Test the tube equations with ω_p² times conjugate fields and
the entire receiver with exp(2B_h) times its conjugate. The
interface conormals cancel. For W=ω_p w the axial energy is
g_p^-1|∂sW|²-b_p²g_p^-1|W|²; the transverse part is
g_p r_p^-2|∇tW|²-g_p|W|², with measure r_p²dsdt.
Disk Poincare, g_p=1+O_n(h), and (5.3) leave the axial energy,
the nonnegative transverse excess and c_n h^-1|W|².
The O(h) metric perturbation of the transverse threshold costs
O(h^-1), absorbed by the strict deficit chosen in (5.3).
There is no exp(ε/h) loss. Equation (5.2) then yields
 Σ||ω_p w_j||²_L²(tube p)≤C_n h^4,
 ||w_j||_H¹(rec)≤C_n h^(3/2)exp(-μ/h),
 ||Tr_Γ w_j||_L¹≤C_n h³exp(-μ/h).                       (5.4)
The last inequality uses the fixed torus trace H¹→L⁴ and total
cap area O_n(h²). These are uniform on the complex u ball.
No derivative in λ has been taken.

For relative propagation on one curve put U=g^(1/2)w.
The exact conjugated operator is
 H_r=-∂s g^-2∂s-r^-2Δ_t+V_r,
 V_r=-|c|²/(4g²)-r(c''·t)/(2g³)
                       -5r²(c'·t)²/(4g^4).             (5.5)
It follows by direct differentiation of the diagonal metric.
All coefficients and needed s derivatives are uniformly bounded,
and curvature vanishes on the straight end collars. Let ψ1 be
the positive normalized disk ground state, and let
L_perp=-Δ_disk-μ² on ψ1-perpendicular. Its full inverse has
norm at most (λ2-μ²)^-1. Define
 χ=2μ² L_perp^-1[(c·t)ψ1],
 κ_r=(μ²/r²-1)^(1/2), V_+=exp(κ_rs)(ψ1+rχ).
The radial symmetry of ψ1 gives
〈ψ1,(c·t)ψ1〉=0. Substituting V_+ in H_r-1 cancels precisely
the order r^-1 term
L_perpχ-2μ²(c·t)ψ1. All remaining terms have uniformly
bounded L² norm after multiplication by exp(-κ_rs).
The corrector uses the complete transverse complement.

Equation (5.4), and bounded comparison of ω_p with exp(κ_rs),
give ||exp(κ_rs)U||_L²(dsdt)≤C_n h. The bilinear Green
identity for U,V_+ has residual pairing O_n(h³) after restoring
the physical tube factor r². At straight cuts the Wronskian
annihilates the ground reflected coefficient and all higher
modes exactly. Since κ_r r² is comparable to h,
 A_out exp(κ_rℓ)=A_inlet+O_n(h²).                       (5.6)
This is an absolute error valid even if the particular mode's
leading entrance value is zero.

For the higher incoming tail choose a common positive straight
length a0<a_end. Its exact full two-end trace block in mode j is
 κ_j[[coth(κ_j a0),-csch(κ_j a0)],
     [-csch(κ_j a0),coth(κ_j a0)]],
 κ_j=(λ_j/r²-1)^(1/2).
Weighted trace estimates from (5.4) bound both endpoint sequences
in their complete energy norms by the ground exponential times
a fixed h^-N. Inverting this two-end expression gives upstream
incoming factors exp(-κ_j a0) and downstream factors
exp(-2κ_j a0). The j≥2 incoming tail on a fixed scaled exit slice,
relative to the ground exponential, is bounded by
 C_n h^-N exp[-(sqrt(λ2)-μ)a0/(2r)]→0                   (5.7)
uniformly. Polynomial weights are absorbed by half this
exponential; the full spectral gap controls all j≥2.
The reflected tail is retained in the exit cell. Finally,
 κ_rℓ=μ/h-μβ_p+O_n(h)                                 (5.8)
uniformly, including the moving ℓ. The normalization of the
radius by its ACTUAL length is what makes this statement true.

For clarity, the cell identification is also uniform under
moving endpoints, not asserted from pointwise convergence.
The trace energy space E on the unit disk has squared norm
 Σ sqrt(λ_j)|〈f,ψ_j〉|²
       +∫R² |ζ||Fourier(E_zero f)(ζ)|²dζ.
It includes the complete tube DtN D0 and the half-space DtN Λ_H.
Set
 f_in=(D0+Λ_H)^-1 1, A_in=〈f_in,ψ1〉,
 f_out=(D0+Λ_H)^-1(2μψ1).
The accepted cell energy argument gives A_in>0 and
∫f_out=2μA_in; it proves uniqueness in the full finite-energy
class by subtracting the prescribed linear/growing part and
testing the difference. Define η_cell=2μA_in²,
γ=-q0η_cell/k³>0, as in S.

Consider any sequence (h_l,λ_l) with h_l→0 and λ_l→λ∞.
At an inner aperture rescale space by r_p and field by r_p.
The zero extension of w_j-φ_j has gradient-square norm O_n(h³),
so the scaled field has bounded energy and L⁶. The fixed sphere
and moving normal frame tend to the tangent plane, the relative
rounding width is h²/(100r_p)→0, and every other mouth escapes
to infinity because (2.3) and §3 give fixed positive separations.
The rescaled eigenfunction background tends to
 (q0/k)Y_cav,j(ξ_p(λ∞))min(t3,0).
The Helmholtz mass and the full O(h³) moment forcing vanish in
this scaling. Testing off the corner and then using density
in the energy class identifies the limiting cell; uniqueness
fixes its coefficient. On a fixed straight scaled slice the
value and conormal projections give
 A_inlet/r_p→-(q0/k)Y_cav,j(ξ_p(λ∞)) A_in.               (5.9)
Reflections cancel in that projection. This treats every j,
including zero entry values.

At the outer aperture divide the receiver field by
r_p exp(-κ_rℓ) and rescale by r_p. Equations (5.4), (5.6)
and (5.7) give uniform energy and L⁶, the prescribed ground
incoming part, and zero other incoming limit. The fixed torus
has a uniformly flat tangent limit at the moving point y_p(λ∞).
Subtract the growing part; the remaining full reflected trace
is in E. Cell uniqueness identifies it as the f_out solution.
Other mouth interactions have not been dropped: they were in
(5.1)–(5.4); their scaled local limits leave no non-energy
addition. Compact trace convergence on the scaled disk and
bounded L⁴ trace on the vanishing rounded fringe give
 ∫_(aperture p) Tr_Γ w_j dS
 =γ r_p³exp(-κ_rℓ)Y_cav,j(ξ_p(λ))
                            +o_n(t_h).                 (5.10)
The error is uniform in λ. Otherwise a violating sequence,
then the above convergent subsequence, would contradict the
identified unique limiting cell. This subsequence argument uses
ALL the uniform estimates just proved; compactness alone would
not give (5.10).

The traces are holomorphic in the six coefficient controls
on |u|≤c h² with L¹ norm ≤C_n t_h by (5.4). Cauchy's estimate
therefore gives ||D_u Tr w_j||≤C_n t_h/h² on a smaller ball.
At the SAME root |u_h|≤C_n h³, its trace change is at most
C_n h t_h. Thus (5.10) and its total-variation bound hold
at the physical roots. By (3.4), (5.8), define
 μ_h,j=t_h^-1 Tr_Γ(w_j^phys)dS
and obtain, uniformly on the whole moving path,
 max_j||μ_h,j||_TV≤M_TV,n,
 e_mass(h):=supλ max_jΣ_p
    |μ_h,j(aperture p)-b_pj(λ)|→0,
 d_ap(h):=max aperture diameter≤C_n h/k.                (5.11)
These are concentration and mass estimates, not total-variation
convergence to point masses.

## 6. Background, original load, full matrix and observed physical error

Retain exactly the be009 identities on each of the new bodies.
For the physical moment densities σ_j the lifts satisfy
 -(Δ+k²)w_j^phys=Σ_i Z_ijσ_i.
The complementary solution v_h has the opposite original-plane
forcing -(Δ+k²)v_h^phys=-Σ_j b_h,jσ_j. The exact field is
 U_D=w^phys α_h+v_h^phys, Zα_h=b_h,
 b_h=4πF_h(-d), Z=Re Z-ikG_h, G_h=F_h*F_h.              (6.1)
The original load identity is the complete spherical Wronskian.
The last identity is the complete radiation energy; G_h is real
symmetric and retains every cross term. The moment forcings cancel
in (6.1), so the assembled field is the actual homogeneous
sound-soft field for coefficient-one p.

For background control extend V=U_C by zero into C. It belongs
to W0⊂W_(h,λ) and is fixed by T_u. Its complementary residual
is the complete outer-cap functional ∫_Γ q_C t.
Its dual norm is O_n(h^(3/2)), uniformly in the moving caps.
The complementary inverse from §4 gives
 ||v_h^phys-V||_H¹≤C_n h^(3/2),
 ||Tr_Γ v_h^phys||_L¹≤C_bg,n h³.                         (6.2)
The second estimate is Holder on the cap set, using its area
O(h²) and the fixed torus L⁴ trace. Outside C the difference is
exactly P applied to this trace. This pays the entire background.

Let K_j^+=sup_y||D_y^j(P_y,4πP_y^∞)||_Y_plus, finite by affc.
From (5.11) the exact exterior Poisson formula gives the full
normalized column error
 e_H(h)=sqrt(3)[K_0^+ e_mass(h)+K_1^+ d_ap(h)M_TV,n]→0.
Use also the smooth far-field kernel to control its C0 norm at
-d; denote that corresponding ordinary far-field error δ_F,C0.
Let δ_F,L² be its L² operator error and put
 Δ_b=4πδ_F,C0,
 Δ_G=(2supλ||Hλ^∞||+δ_F,L²)δ_F,L².
All these quantities tend uniformly to zero. Put g_*=λ_min(G0)/2,
C_c=supλ|ρλc0| and H_*=supλ||Hλ||_Y_plus.
At the roots divide (6.1) by t_h² and set c_h=t_hα_h.
Then
 (Aλ-ik t_h^-2G_h)c_h=t_h^-1 b_h.
For Δ_G≤g_*/2, imaginary energy gives
 ||(Aλ-ik t_h^-2G_h)^-1||≤2/(kg_*),
 |c_h-ρλc0|≤e_c(h):=2(Δ_b+kΔ_G C_c)/(kg_*).             (6.3)
The ACTUAL third component of c_h is retained; it is not
declared zero because the limiting c has third entry zero.

The complete physical error in (N6) is consequently bounded by
 E_plus(h)=C_bg,n K_0^+h³+e_H(h)C_c
                              +(H_*+e_H(h))e_c(h)→0.  (6.4)
This is the required normalized physical finite-path transfer
in the MASTER observer. There is no use of an absolute full
resolvent error divided by exp(-μ/h), and no λ derivative of
(6.4). It applies to both endpoints and the whole intervening
path at the same h.

For the complete weak inverse, split into the three lifted
moments and W_(h,λ). Lift and moment maps have uniformly bounded
H¹ norms on this finite family. The W inverse is M_W; (6.3)
gives ||Z^-1||≤2/(kg_*t_h²). Solving the two exact blocks yields
 M_full(h)=C_n[1+2/(kg_*t_h²)].                           (6.5)
This is a bound from full H¹-dual forcing to full H¹, including
the receiver, cavity and complement. It need not be small or
uniform as h→0. The forward C0 error (6.4) was proved separately.

## 7. Actual complete geometry, path cost, root derivatives and regraphs

All quantities here are for the finite design and the ONE
chosen positive h. They are actual costs, without assertions
of summability, low price or uniformity in n.

For the literal untuned family let
 Fλ=m_(h²/100)(G_in,G_C,G_1,λ,...,G_m,λ).
On a thin zero-level band its gradient has norm at least c_n>0.
The reason is the independent wall/tube gradient pair at every
active junction, the nonnegative mollified-min derivatives
summing to one, and the uniform straight-normal collars.
Only a specified such pair can be active. Single active pieces
have the same bound. Smooth min derivatives of order r cost
C_r h^-2(r-1); tube and moving-distance derivatives are bounded
by the fixed tubular constants and powers of h^-1.

There is an actual ambient surface velocity satisfying
 ∂λFλ+dFλ(Vλ)=0 on Fλ=0.                               (7.1)
Away from inner and outer junctions take
 -χ(Fλ/h²)(∂λFλ)∇Fλ/|∇Fλ|²,
with a zero-level cutoff and support in the finite tube/wall
neighborhoods. At a wall/tube junction use their two independent
coordinates. If a is the fixed wall defining function, choose
the smooth dual field X with da(X)=0, dG_p(X)=1, and take
Vλ=-(∂λG_p)X. This also satisfies (7.1), because ∂λa=0.
Retain this tangent choice on ∂K0 and Γ, and extend it smoothly
through the aperture interior tangentially to that fixed wall.
The dual construction is required only near the rim, where
dG_p is nonzero; inside the cap the moving radial/normal-segment
velocity of §3 gives a smooth tangential extension. A cutoff in
their overlap joins the two tangent extensions. Both solve the
wall equation wherever the actual rounded wall occurs.
A partition of unity between the other wall-equation solutions
preserves (7.1). Thus the resulting flow Φλ preserves K0 and C
as sets, transports the complete rounded domain, and is the
identity on the protected control and exposed neighborhoods.

At an active tube/rim d=O(h), r=O(h), and
 ∂λG_p=(∂λ d²)/(2r)-(1+d²/r²)r'/2.
Here ∂λd=O_n(1), r'=hℓ_p'+h²(ℓ_p'β_p+ℓ_pβ_p').
It follows that ∂λG_p=O_n(1) in the active band.
Differentiating the formula and the zero-level cutoff gives,
for every fixed j≥0, an explicit finite bound
 v_j(h):=supλ||Vλ||_Cj≤C_n,j h^-2j.                    (7.2)
The constants include all positive inverse clearances, derivatives
of moving curves, the dual-coordinate determinant, cutoffs and
β. The very conservative powers are intentional: the endpoint
transport is O(s/k), not the h² radius-only motion of affc.
Physical k conversion factors are included in C_n,j.

To make the cost recipe unambiguous, let B_j(t) bound spatial
derivatives of the actual flow up to parameter t. Take
 B_1(t)=exp(∫_0^t v_1),
 B_j(t)≤exp(∫_0^t v_1)∫_0^t
   Σ_(partitions π of {1,...,j}, |π|≥2)
        v_|π| Π_(Q∈π) B_|Q|, j≥2.                    (7.3)
The right side uses smaller derivative orders. C0 displacement
is at most ∫v_0. Reverse time to obtain the same bounds for
the inverse flow. The Wλ centerline flow in §3 obeys this
recurrence with its own explicitly specified cutoff bounds.
Integrating its derivative bounds also bounds total arclength
change, not just endpoint lengths.

Root and moment costs are additional. On fixed finite chart
intervals pull back the weak form AND moments by Φλ as in §4.
Let E_r(h) be the sum of suprema of coefficient, boundary-chart
and moment-density derivatives through parameter order r,
as computed from (7.1)–(7.3), the fixed φ_j and Jacobians.
These are bounds on explicit functions, independent of an
unknown inverse. Use the complete moment saddle matrix of §4;
its inverse has a finite uniform bound determined by M_W,
the moment Gram and lift bounds. For any such inverse T^-1,
the differentiated identity T T^-1=I gives
 ||(T^-1)^(r)||≤||T^-1||Σ_(a=1)^r binom(r,a)
                     ||T^(a)|| ||(T^-1)^(r-a)||.       (7.4)
It supplies bounds for derivatives of lifts, Z and all mixed
(λ,u) derivatives of
 F_root(λ,u)=Re Z(h,λ,u)-t_h²Aλ.
Let F_ab bound ∂λ^a∂u^b F_root, and J_L=2||L^-1||.
If U_j bounds |u_h^(j)|, implicit differentiation gives
 U_r≤J_L Σ
 [r! F_(a,Σb_j)/(a! Π_(j<r)b_j!(j!)^b_j)]
                          Π_(j<r)U_j^b_j,             (7.5)
where a+Σ_(j<r)j b_j=r. The excluded highest derivative
is the term moved to the left; for r=1 the sum is F_10.
Start with U_0=C_nh³. This is a finite recursive cost for each r.
In particular the whole ∫|u_h'| is charged; we do not infer
u_h'=O(h³) or O(h^4) from the C0 root bound.

The COMPLETE physical ambient maps are
 T_u_h(λ)∘Φλ∘T_u_h(0)^-1.
Composition and inverse differentiation using (7.3)–(7.5) give
every fixed C^j map, inverse and cumulative path cost. Normal
velocity is the normal component of their exact velocity.
Bounds for it in surface charts follow from the same composition
rules and the surface normal derivatives; no tangential part
is confused with a free normal deformation.

For geometry, the radii are ≥ℓ_min h/(2k). In a rounded corner
the scaled h² chart has uniformly bounded curvature after
multiplication by h² and a nonzero gradient. Other local pieces
have curvature O_n(h^-1). Nonlocal pieces are separated by the
fixed route margins or by c_n h for opposite sides of the
specified tubes. Local graph injectivity together with those
separations gives untuned reach ≥c_n h²/k. The six-control
map has C2 displacement O_n(h³) on a fixed separated support
and preserves this estimate after a fixed reduction of c_n.
These facts also follow by the direct same-corner graph argument
in accepted affc P§8, whose required gradient and separation
constants have just been established for this moving family.
All margins used there are now uniform over λ.

The same positive-set construction shows D⊂C, so the gap to B
is at least δ. The full unrounded wall is the same torus and
sphere with m disks removed, joined by m annuli. The two-coordinate
rounded graph is isotopic to that corner graph. It remains a
connected one-sided genus-m boundary. Its adjacent material
component is locally constant along the connected wall, so there
is one material component, hence path connected. The cavity,
positive channels and G_C are connected together, proving
connected own fluid. No extra chamber, mouth, mode or handle
has been inserted. The actual ambient flow preserves this topology.

For a finite regraph partition take
 r_re=c_n h²/(8k),
and let V0*,V1* bound the COMPLETE physical velocity in C0,C1,
including T_u. A subdivision with each interval length smaller
than
 min(log(5/4)/(1+V1*), r_re/[8(1+V0*)])
makes the displacement derivative smaller than 1/4 and its
height smaller than r_re/4. The nearest-normal projection is
then invertible on the full starting wall of each interval:
its derivative is a small perturbation of the identity, with
curvature bounded by the paid reach. Repeated differentiation
of the inverse relation gives every regraph derivative and the
normal-height C^j costs. This is a finite number of actual
regraphs; the whole O(s/k) motion is not forced into the initial
h²-sized graph ball.

Finally (6.5), local flattening in this finite full-wall atlas,
cutoffs, tangential differentiation of the PDE and recovery of
the highest normal derivative give recursive finite field/trace
bounds. If E_wall,r(h) denotes the explicit coefficient and chart
bound through order r, one can take
 K_(r+1)(h)≤C_r(E_wall,r+2(h))[K_r(h)+M_full(h)],          (7.6)
with the product-rule polynomial C_r enlarged to include the
fixed incident data. Start at the complete weak H¹ estimate.
Applying (7.4) before these estimates also pays fixed parameter
derivatives. This is a finite C∞ ledger, not a global Gevrey
claim or an h-uniform whole-wall inverse estimate.

## 8. New actual q charts, physical area and one joint scale selection

The exposed housing neighborhoods are geometrically fixed and
miss all moving mouth collars, routes and six controls.
Their actual field is nevertheless different at every λ.

Let Sλ(x) be the source conormal sum without the feedback row,
and Qλ=q_C+ρλSλ. The exact balance (N2) implies
 Qλ(y_*)=ρλ C_s=-ρλζ/(2πe_src³), |Qλ(y_*)|~s^-1.         (8.1)
The accepted affc lattice calculation gives, at λ=0,
 Im(dQλ/Qλ)(y_*)=χ_lat Im(g'/g)(θ_*)dθ+O(s log(2/s)),
with nonzero fixed leading covector, and
||Qλ||_Cj≤C_j s^-1-j for j≤3.
The new far-row change has conormal C^j size O(s³) near y_*.
The new near controls are O(s³); their first derivative
contribution is O(s), and their general j≤3 contributions
are bounded by C s^(2-j). The scalar change of ρ is O(s³)
and is real. Consequently the same phase and C^j estimates
hold uniformly on the new path. Equation (8.1) is crucial:
there is no unbalanced imaginary constant amplified by 1/e_src.

For completeness, align an orthonormal frame with the phase
covector at y_* and use its surface exponential chart X_e,λ
at scale e=e_src. On fixed disks about z±=(0,±1), the rescaled
two-real conormal
 (Re(q_src/Qλ(y_*)), e^-1 Im(q_src/Qλ(y_*)))∘X_e,λ
differs in C1 by O(s) from
 (1-|z|^-3,aλ z1), 0<c≤aλ≤C.                            (8.2)
The largest imaginary Taylor error is bounded by
e||Qλ||_C²/|Qλ(y_*)|≤C e s^-2=O(s).
The real curvature error is O(e) and is not divided by e,
because ρλζ/Qλ(y_*)=-2πe³ is real. The complete smooth
imaginary part of K contributes O(e²).
Thus this is the same full curved-kernel calculation as
accepted affc, with its hypotheses verified here.

The model Jacobians at z± are invertible with opposite signs.
Choose fixed small doubled disks and then n so the inverse-weighted
Jacobian variation and C1 error are below 1/16. The corresponding
Newton maps are contractions, yielding two moving transverse
source zeros in those disks. At the positive-index zero let Lλ
be the actual source derivative in z and λ_q=σ_min(Lλ).
Undoing the output scaling shows λ_q~s², ||Lλ||~s^-1.
The source second z derivatives are O(s^-1).
The normalized source chart
 Ψ_q,λ(t)=X_e,λ(z_zero+λ_q Lλ^-1 t)
therefore satisfies, on |t|≤2r_s, r_s=κ s³,
 ||D(q_src∘Ψ_q,λ)-λ_q I||≤λ_q/32.                      (8.3)
Its physical derivative singular values lie between
c s^6/k and C s³/k; the radius-r_s image contains a
geodesic disk of radius c s^9/k. These source charts and their
larger protected neighborhoods are fixed as a finite family
before h is chosen.

Take source caps containing the full moving aperture corridor,
disjoint from those protected neighborhoods. All fixed off-diagonal
bounds
 K_T,j,a=sup_(y in caps)||D_y^a K_y||_Cj(T), a=0,1,
are finite after n is fixed. With ν_h the complete trace measure,
(6.1)–(6.3) give exactly on the exposed housing
 U_D=V+Pν_h, q_h=q_C+Kν_h,
 M_ν=sqrt(3) supλ|c_h|M_TV,n+C_bg,n h³,
 e_ν=sqrt(3) supλ|c_h|e_mass
                   +e_c supλΣ_p|b_p(λ)|+C_bg,n h³.
Hence
 ||q_h-q_src||_Cj(T)
 ≤K_T,j,0 e_ν+K_T,j,1 d_ap M_ν=:E_q,j(h)→0.             (8.4)
This includes the actual third coefficient and the background.

Here is the one simultaneous selection. First take finite even n
large enough for ALL accepted affc source inequalities and
§§1–2,8, and additionally
 C_sour s≤L1_X/64.                                     (8.5)
Fix the permitted real perturbations, the avoidance vector,
control patch, the original routes and their entire transport,
and every compact geometry/source constant above. Nothing here
requires a choice of h.

There is a useful additional strictly positive fixed-design number.
For each moving endpoint list let
 E_p(λ)=Obs_X P_y_p(λ), K_pq(λ)=〈E_p,E_q〉_X,
 b_p^proj(λ)=〈E_p,Pg〉_X.
All m point columns are complex linearly independent: if their
sum vanished on the observer, continuation to G_C and the
distinct r^-3 conormal singularity at each mouth would force
every coefficient to vanish. The real span of E_p,iE_p is
the same complex space. Define
 d(λ)²=||Pg||_X²-(b^proj)*K(λ)^-1 b^proj.                (8.6)
It is strictly positive, since a finite sum of point-trace
columns cannot equal Pg: on every wall patch away from its
points that sum has zero trace, whereas nonzero analytic g
does not. The entries in (8.6) are continuous in λ and K
stays invertible on the compact interval. Thus
 d_mov=minλ d(λ)>0.                                    (8.7)
This is a NEW varying-span statement, not the old separating
functional applied after the endpoint has moved.

Now choose h from the intersection of the following eventual
conditions, and only then freeze h_*=h:
* all native small-h thresholds for the old affc corridor and
  the uniform proofs §§3–6, and h max|β|≤1/2;
* all radii and roundings inside the positive margins (3.3),
  straight collars and protected source/entry/control reserves;
* Δ_G(h)≤g_*/2 and all six-root small-ball requirements;
* E_plus,new(h)≤s³L1_X/64 and E_plus,new(h)≤d_mov/4;
* the full old-corridor physical error inequalities, including
  its old finite-endpoint floor reserve and exposed chart bounds;
* for the new charts, with λ_min=minλ λ_q>0 and C_Ψ a C1
  composition bound,
  C_Ψ E_q,1(h)≤λ_min r_s/64 and E_q,2(h)≤1,
  together with the scaled C1 zero-contraction margin in (8.2);
* all physical aperture diameters in their declared source caps,
  including the feedback diameter <e_src/8.

Every source/geometric margin is a fixed positive number after
n and the transport are fixed. The uniform errors in (6.4),(8.4)
tend to zero; the remaining geometric and root thresholds hold
eventually. Their finite intersection contains (0,h0).
For an exact selection rule take the first dyadic h=2^-N,
N a positive integer, satisfying them all, with weak inequalities
replaced by strict ones when defining the open margins.
This is one jointly qualified whole-path instance. It is not
a proof that an arbitrarily earlier frozen affc/N52 h already
satisfies the added conditions.

At this selected h, (N4),(6.4),(8.5) give
 ||R_h,λ-(1-λ)s³L1||_Y_plus≤s³L1_X/32.                  (8.8)
With M=s³L1_X,
 31M/32≤e1≤33M/32, e_new≤M/32,
 maxλ eλ≤33M/32.
Thus (N7) follows, relative to the ACTUAL complete τ=1 state.
There is no preprocessing before this comparison. The entire
larger-observer maximum is also paid:
 maxλ||R_h,λ||_Y_plus
 ≤s³||L1||_Y_plus+M/32
 ≤[32||L1||_Y_plus/L1_X+1]e1/31.                        (8.9)
The old corridor retains all of its already accepted comparisons
because its original physical inequalities were included in the
same initial selection.

Each new source residual has projection distance d(λ).
The norm-one real functional based on its own projection
remainder, and (6.4),(8.7), give
 eλ≥d(λ)-E_plus,new(h)≥3d(λ)/4≥3d_mov/4>0.              (8.10)
This proves the claimed nonzero endpoint without incorrectly
reusing the old fixed-list floor.

Equations (8.3)–(8.4) give actual zeros by the same quantitative
contraction with strict slack. On radius r_s disks in source
coordinates one may write
 q_h∘Ψ_q,λ=λ_q(t1+it2)+E_h,
 ||E_h||_C0≤λ_q r_s/16, ||DE_h||_C0≤λ_q/16.
On r_s/2≤|t|≤r_s the angular phase derivative exceeds 1/2,
by expanding Im(conj(q)∂angle q) and bounding the two error
products; the zero-free radial homotopy to λ_q(t1+it2) gives
winding +1. The opposite disk has the opposite index.
Centering at the ACTUAL zero and normalizing the ACTUAL derivative
gives actual q-coordinate charts on smaller common disks.
Repeated differentiation of q∘q^-1=identity supplies each
finite inverse bound from (8.4), the source C^j bounds, and
the positive minimum singular value.

In any fixed geometric chart x=X(z) of the exposed housing,
let Z_h,λ(w) be the actual q inverse. Its actual physical area
density is
 μ_h,λ(w)=sqrt(det(DX^TDX)(Z_h,λ(w))) |det DZ_h,λ(w)|.     (8.11)
It has positive lower/upper bounds on the chosen compact disks.
Every fixed derivative of μ and 1/μ is bounded by the paid
q-inverse, chart and product recurrences. If a profile is
transported between two actual q charts, use exactly
 rλ(x_h,λ(w))=r0(x_h,0(w)) μ_h,0(w)/μ_h,λ(w).
Its physical mean is preserved by change of variables.
This is a transport identity with finite costs, not a new
residual correction theorem. Local geometric height is zero
on the exposed housing; its q, centers and area coordinates
do change and have just been paid.

## 9. Scope, first remaining arrow and review boundary

The new proposed conclusion is an actual finite dipole correction
from τ=1 on a single newly qualified finite positive-scale
construction. Its fixed fraction, full path maximum, real controls,
same roots, background, moments, complete inverse and finite
geometric costs are in one proof. It does not merely recompute
an initial quadrature table: the actual τ=1 body is the starting
state, its far endpoint travels the nonzero surface distance
b s/2, and its actual real cavity entry, strengths, routes,
rounding and tuning undergo the charged path.

The old affc parameter box fixed every endpoint and direction.
This output leaves that box. Hence its old separating functional
and its old next-source law do not apply unchanged. Equations
(8.6)–(8.10) instead identify the limited floor on THIS new
compact list family. They do not obstruct general full-wall
controls, and do not certify a further correction of the actual
O(s^4) endpoint residual.

The output carries positive gap/channel/reach reserves, actual
q and area charts, protected supports, complete physical roots,
and full operator bounds. One can record numerical bounds larger
than these maxima and smaller than these positive margins as
geometric/operator conditions for a subsequent input.
Those conditions do not include an independently proved,
affordable correction criterion for the NEW complete residual.
No claim of membership in a reusable H target/control class
follows from their finiteness.

Most of Γ remains stationary and B is fixed. The moved hole
and altered internal paths do not move every obstructing housing
patch or establish the task3.2/4.1 escape corridor. R25's outer
target question and R41's moving-housing question are separate.
This result therefore cannot be called H, first full H reentry,
an invariant exact tail, or an exact legal distinct CB pair.
Even an accepted version would only supply a concrete actual
finite correction and its endpoint data for a later handoff.

No native verification is authorized this round. The substantial
new portions requiring whole-object review are: the entire-row
and collision-avoidance construction, the literal moving route
and mouth realization, the uniform full receiver/cell/root C0
extension, and the final simultaneous selection and actual
comparison. The fixed-h derivative cost ledger cannot substitute
for the relative transmission proof, and the latter does not
claim the N52 C1 theorem.



<!-- END P.md -->

<!-- BEGIN SELECTION_LEDGER.md -->
# N53 simultaneous physical selection and cost ledger

AUTHOR_UNVERIFIED. This ledger accompanies the single S/P candidate.
It is not a numerical parameter certificate and not an H input class.

## Order of choices

1. Fix original k,d,p, B,C, Γ, W,V,g, P, the master X/Y_plus,
   full weak sphere 45/k and support ball 44/k. These are the
   accepted affc/be009 data, not new observations.
2. Choose θ_* by the accepted nonzero near-phase and antipodal-g
   conditions. Define T,D1,r1,L1 and its positive L1_X BEFORE n.
   Kernel constants and the source remainder bound C_sour are
   uniform in sufficiently large even n.
3. Choose finite even n, s=2π/n, satisfying all old affc source
   tests, the new balance contraction and source-zero tests,
   and C_sour s≤L1_X/64. Use the SAME n×n grid and one replaced
   feedback channel. No new grid is inserted in the update.
4. Choose the original real perturbations with total size ≤s^8,
   compute the single fixed feedback ζ, and keep the accepted
   old strengths x_±(τ). At τ=1 the far row is exactly 2r_w.
5. Choose the single two-real avoidance vector a_H, |a_H|<s^8,
   outside the finite forbidden curves (P2.2). It fixes a whole
   smooth path, not an endpoint-only distinctness test.
   Record d_ξ=min|ξλ-ξ_p|>0, the positive row lower bound,
   and the positive distance from poles/control patch.
6. Solve the exact existing near balances z_±(λ), bounded by
   C_zs³; form complete Hλ, ρλ, b_load,λ, Gλ and Aλ.
   No extra load, source phase, mode or tuning parameter is free.
7. Select the protected six-control patch and original finite
   accepted routes with the reserves of P3, before any physical
   scale is chosen. Construct the existing-route ambient isotopy.
   Record ℓ_min,ℓ_max,a_end,d0,d_far,0,L_Ψ,M_j,κ_max,r_tub.
   Every one is finite and the declared margins are positive.
8. Define ALL β_p(λ) from the exact moving row and length:
   β=μ^-1 log(|row|/(γ sqrt(3/(4π))ℓ³)).
   Record a compact containing β box and A_max. This includes
   lengths of other routes whose interiors the isotopy transports.
9. Define the whole-family inverse/root/cell constants, e_mass(h),
   d_ap(h), E_plus,new(h), E_q,j(h), and the old affc error moduli.
   The new moduli are proved in P4–P6; none is inferred from
   mere parameter compactness. Define d_mov>0 from P8.6–P8.7.
10. Select h_*=2^-N for the FIRST positive integer N satisfying
    ALL inequalities below. This occurs before any physical
    old-corridor state or new update is qualified. Freeze it.
    There is no h shrink at τ=1 or λ=1.

The old corridor and new corridor meet literally:
b0=2r_w, y0=y_w, γ_p,0 are the original routes,
near strengths are 1+x_p(1), β(0) is the old calibration,
A0 is the old target, and uniqueness identifies the SAME root.
Thus D(h_*,λ=0)=D_old(h_*,τ=1) exactly.

## Simultaneous inequalities at the single h_*

Let M=s³L1_X and g_*=λ_min(G0)/2. Require:

- all accepted old-corridor complement, root, transmission,
  geometry, exposed-q and finite-endpoint-floor thresholds;
- all new uniform small-h thresholds in P3–P6;
- h_* max|β|≤1/2;
- 3ℓ_max h_*/2+h_*²/100 below the fixed r_tub, straight
  collar and all unintended-wall/entry/control reserves,
  with the fixed safety factors specified in P3;
- all outer aperture caps inside their declared source regions;
  the feedback cap diameter <e_src/8;
- Δ_G(h_*)≤g_*/2, |u_h|≤C_n h_*³ within the uniform real-root
  contraction ball and inside the smaller complex h_*² ball;
- E_plus,new(h_*)≤M/64 and E_plus,new(h_*)≤d_mov/4;
- old E_plus,old(h_*)≤s²L_X/64 and its old d_n/4 floor reserve,
  with ALL old chart conditions retained;
- C_Ψ E_q,1,new(h_*)≤λ_min r_s/64, E_q,2,new(h_*)≤1,
  and the inverse-weighted zero-contraction error from P8.2
  below its fixed strict margin.

The source error is separately ≤M/64 by the initial n test.
All constants on the right are fixed positive data before h;
all required errors tend uniformly to zero. Thus their finite
intersection contains a positive interval. The existence of
the first admissible dyadic value uses no monotonicity and no
numerical extrapolation.

## Complete physical comparison

e1 is the actual ||U_B-U_D_old(τ=1)||_X BEFORE the new update.
All entry motion, mouth motion, radii, balancing, route length
changes, six roots and regraphs belong to this update.

From P8.8:
31M/32≤e1≤33M/32,
e_new≤M/32≤e1/31<q e1 with q=1/2 fixed in advance,
max_path e≤(33/31)e1.
The full Y_plus maximum is bounded by
[32||L1||_Y_plus/L1_X+1]e1/31.
The new compact finite-source floor and physical error imply
e_new≥3d_mov/4>0. No exact matching is claimed.

## Geometry, full inverse and every fixed-order path cost

The following are same-instance bounds, not smallness
certificates relative to a future H allowance.

| Quantity | Paid bound or definition |
|---|---|
| Channels and modes | Exactly m=n² channels, one cavity, all three original modes. |
| Entry separation | d_ξ>0 from the WHOLE direction path; other entries stay fixed. |
| Outer endpoint separation | At least c s/k from every other actual mouth center. |
| Route clearance | At least d0/L_Ψ; all transported curves remain embedded. |
| Route lengths | ℓ0,min/L_Ψ≤ℓ_p≤L_Ψℓ0,max. |
| Centerline tube neighborhood | r_tub defined by curvature and nonlocal distances in P3.3. |
| Physical channel radius | ≥ℓ_min h_*/(2k). |
| Complete boundary reach | ≥c_n h_*²/k. |
| Complete topology | Genus m, connected boundary/material/own exterior; positive openings. |
| Gap and support | D⊂C, dist(D,∂B)≥δ; all motion supported in |x|<44/k. |
| Root amplitude | |u_h(λ)|≤C_n h_*³, with same unique branch. |
| Root path derivatives | P7.4–P7.5 include moving moment densities and all mixed terms. |
| Full weak inverse | M_full=C_n[1+2/(kg_*t_h*²)], with the ENTIRE complement. |
| Untuned ambient velocity | v_j≤C_n,j h_*^-2j for each fixed j; C_n,j contains actual clearances and route derivatives. |
| Ambient flow/inverse | Exact partition recurrence P7.3; integrate for cumulative costs. |
| Complete ambient motion | Compose T_u(λ), Φλ, T_u(0)^-1; product and inverse recurrences include roots. |
| Normal heights | Project complete velocity to actual normals; use paid atlas/normal derivatives. |
| Regraphs | r_re=c_n h_*²/(8k); finite partition bounded by P7's C0 and C1 tests. |
| Higher full field/trace bounds | P7.6 from actual charts and complete inverse, plus parameter inverse recurrence. |
| Outer body | Unchanged; original full q_B and field fixed; physical motion cost zero. |
| Exposed inner geometry | Height zero on protected neighborhoods; q and coordinates still change. |

For an explicit finite subdivision count one may use any integer
N_re larger than
1+(1+V1*)/log(5/4)+8(1+V0*)/r_re,
with V0*,V1* the already defined suprema for the COMPLETE
physical velocity. Composition over these finitely many charts
is included in the same derivative recurrences.
There is no claim that h_*^-2j or the flow bounds are inexpensive.

## Endpoint information and next-controller boundary

The actual endpoint retains its newly computed q zero, inverse
q coordinates, positive-winding annulus, source-free supports,
positive area density and reciprocal bounds. Its exact mean
transport is μ_old/μ_new in actual q coordinates. The full
physical root and operator data are those at λ=1, not recycled
from τ=1.

These give geometric/operator eligibility only. They do not
prove an independently specified next residual correction,
a full H class or task3.2/4.1 escape. The moving endpoint
invalidates the OLD fixed-list functional, but the NEW compact
family has its own positive floor. Most housing patches and B
remain fixed. No automatic successor or infinite update is
authorized or inferred.

<!-- END SELECTION_LEDGER.md -->

<!-- BEGIN RESULT.md -->
# N53 result and exact status

AUTHOR_UNVERIFIED_COMPLETE_CANDIDATE. No fact_submit was authorized
or made. There is no new accepted fact, H, geometric escape,
invariant exact tail or exact distinct equal-FF4 CB pair.

The proposed result is a finite actual correction of the residual
at the complete τ=1 state of the accepted corridor. Rebuilding
the full source from accepted affc/be009 gives
R_src,start=s³L1+O_Yplus(s^4), with L1_X>0. The entire moving
row has both a point-kernel derivative and real vector derivatives.
Its doubled weight makes the leading residual after displacement
a s equal to (1-2a)s³L1. Hence the proposed movement is toward
the deleted location by s/2 in θ, a physical length b s/2.

The same existing row changes through three REAL components.
A two-real perturbation of size <s^8 avoids all finitely many
forbidden direction curves for the entire path. Its norm is a
positive strength and its normalized vector is the actual cavity
entry. Exact existing near balances preserve the conormal anchor.
The complete passive factor, original load, all Gram terms, third
equation and six real A entries change together.

The physical proof transports the existing normal mouth segments,
routes and cavity entry. It gives positive whole-path separation,
length and tube-neighborhood margins. All changed route lengths
enter β through the length-cubed calibration. The literal smoothed
mouths and caps are retained. Some other route interiors may move;
their costs and radius recalibrations are included.

The main new analytic bridge is a uniform C0 transfer for this
moving family. It reconstructs complementary compactness, all
three moments, the same six roots, complete receiver coercivity,
weighted relative transmission and the entire entrance/exit cell
limits. Background and actual third coefficient remain. No N52
C1 estimate is imported and no C0 approximation is differentiated.

One enlarged JOINT INITIAL choice of finite n and positive h_*
qualifies both corridors. At this same h_* the candidate gives
 0<e_new≤e1/31<e1/2,
 max_new_path e≤(33/31)e1.
Here e1 is the original ACTUAL τ=1 residual before any new
operation. This is not claimed for an arbitrary previously
frozen affc/N52 h. Full fixed C^j, root, normal, inverse, path,
regraph, topology, gap and channel costs are retained; they may
be large.

Actual q/zero/area/support/tuning/operator data at the endpoint
are paid. A new varying-list finite-source floor is proved for
this compact corridor; the old fixed-list floor is not reused
after movement. No next-target correction criterion is proved.
Most housing patches remain stationary and B is unchanged, so
the pinned escape/handoff requirement remains open.

The complete N52 whole advice arrived during this round and was
read. Its positive conclusion remains advice, explicitly not a
certificate for N53. Frozen N52's 17-entry checksum manifest
passed unchanged.

Route worth continuing: YES, subject to whole-object review.
The useful new mechanism is an actual finite source-specific
movement with a complete physical candidate, not a generic
quotient claim or a proposed new free source. Next review should
audit direction avoidance, literal route/mouth realization,
uniform receiver/cell/root transfer and the joint actual
comparison together. No gate or successor is started here.

<!-- END RESULT.md -->

<!-- BEGIN SELF_AUDIT.md -->
# N53 self-audit and scope pressure

AUTHOR_UNVERIFIED. Self-audit is not a native correctness verdict.

## Mathematical dependency boundary

Only accepted affc6ad13adab66d and be009316fe50f7a8 are direct
mathematical inputs. Their relevant exact source, geometry, full
receiver and moment proofs were read. The 0344 kernels and exposed
geometry enter at their accepted affc restatement, not via an
unverified draft. N52's source expansion is reconstructed inline;
its physical derivative proof is unused.

The result is submitted nowhere this round. New source, geometry,
uniform transfer and consumer arguments remain inside one whole
candidate. No author-only intermediate is promoted to a fact.

## Source checks

- The τ=1 formula starts from the exact original row bookkeeping,
  including raw quadrature, removed reference row, doubled survivor,
  fixed feedback and both near strengths.
- D1 differentiates J, P and all three real f components. Pure
  endpoint movement would miss P(J'f+Jf')^T.
- The sign and s/2 displacement follow from 1-2a, with L1≠0;
  no generic positive quotient pairing is asserted.
- L1_X>0 has its own trace/dipole-singularity proof.
- The row path starts at exactly 2r_w. Its tiny perturbation
  affects the source only at O(s^8); it is not an arbitrary phase.
- Collision avoidance covers EVERY λ and every existing direction.
  The bad-set proof reduces to finitely many compact plane curves;
  endpoint distinctness alone is not used.
- Near balances are two REAL existing strengths. Their exact
  passive equation is solved by the accepted invertible pair,
  with z(0)=0 and z=O(s³). Feedback ζ is fixed.
- The original load, real Gram including cross terms, third
  equation, passive normalization and all six A entries remain.

## Geometry checks

- A newly qualified INITIAL design reserves a fixed six-control
  patch away from the whole moving entry cap. It is not replaced
  after the physical starting state.
- The ambient route isotopy preserves C and K0 as sets, transports
  normal straight end segments exactly, and fixes other entries.
- Other curve interiors can move; their actual lengths and all
  induced radius changes are included. This is not a hidden
  cost-free rerouting.
- Distances are measured on the actual compact paths. The positive
  d_ξ may be very small; it remains in the constants.
- Physical and dimensionless coordinates are distinguished:
  γλ=kΨλ(γ0/k); r_p is dimensionless and physical radius is r_p/k.
  The outer θ arc has physical length b s/2.
- No number of ports, modes, cavities or handles increases.
- The literal Euclidean distance tubes, convolution minimum,
  moving caps and h² rounding remain in the actual family.
- A separate exact zero-level transport maps the rounded surfaces.
  Centerline transport alone is not claimed to do that.
- The chart field is confined to a zero-level band. No favorable
  O(h) C1 chart bound is needed; v_j≤C_n,j h^-2j is paid.
- Full reach, channels, all connectedness, gap and finite regraphs
  are proved for the same positive h. No infinitesimal graph radius
  is mistaken for a maximum finite migration distance.

## Uniform normalized transfer checks

The compact parameter interval alone proves none of the normalized
limits. P4–P6 instead establish, in order:

1. Uniform full complementary inverse by ambient weak limits with
   moving arcs converging to a fixed finite arc set.
2. All three moment constraints and all six real root equations;
   fixed-h smooth dependence includes pulled moment densities.
3. Receiver coercivity by the complete homogeneous outgoing
   exterior problem, with arbitrary complex cut traces.
4. Full weighted tube/receiver energy with a common exponential
   endpoint weight and a strict curvature-paying deficit.
5. Relative ground-channel propagation via the complete transverse
   corrector, with reflected modes and the entire higher tail.
6. Uniform entrance and exit cell identification on any parameter
   subsequence, retaining the rounded fringe and physical area.
7. Same-root trace transfer by holomorphy only in u on fixed real
   geometries, not in λ.
8. Full complementary background, exact plane load and radiation
   matrix, with the actual third coefficient.
9. A direct Y_plus and full FF4 C0 bound before the finite step.

No C0 error is differentiated. No N52 C2/C1 or its forced-receiver
estimate is used. A generic full inverse is not divided by t_h
and renamed a relative transmission estimate.

A useful calibration check: if one scaled r=ℓλ h(1+hβ0) but
held β0 fixed while the actual route length changed, the limiting
row magnitude would acquire ℓλ³/ℓ0³. If instead the old radius
ℓ0 h were held while length changed by a fixed amount, the
normalized exponential would acquire exp[-μ(ℓλ/ℓ0-1)/h].
Neither is a harmless endpoint transport. Formula (N5) pays both
length and attenuation changes, with the complete fixed cell law.

## Selection and actual residual checks

q=1/2 is declared independently of target precision.
The proven candidate bound e_new/e1≤1/31 uses two M/64 error
allowances, with M=s³L1_X. The source constant is chosen before
n, the entire geometric path before h, and h once for both old
and new corridors. No frozen h is reduced at τ=1.
The actual start equals the old endpoint by equality of literal
radii, geometry, A and the unique root, not merely by convergence.

The full path maximum and Y_plus maximum are recorded. Every
post-start movement/strength/root/regraph is charged. Full inverse
cost may grow as t_h^-2; high C^j costs may grow. No favorable
comparison with a later H allowance is inferred from finiteness.

## Endpoint and claim limits

Actual q and its centers change although the exposed geometric
wall is fixed. Area uses the new actual inverse q chart, and mean
transport uses its exact Jacobian ratio. Complete boundary and
outer q are not replaced by source-limit data.

The old finite-list separating functional is invalid after the
mouth moves. A new distance is defined at every actual endpoint
list and has a positive compact minimum; that new statement is
proved directly. It prevents unlimited use of THIS finite family
without refuting broader full-wall control.

Paid endpoint data do not give a next-target correction theorem.
Large housing patches and B remain fixed. Neither geometric escape,
first full H reentry, invariant tails, exact matching nor the
original CB target is claimed.

## Advice and activity audit

The entire N52_SOURCE_DERIVATIVE_WHOLE_ADVICE.md was read after
arrival. Its no-gap opinion is advice and explicitly excludes N53.
The old N52 source files were preserved; their 17 manifest entries
passed. No issue in that report was silently treated as acceptance.

No fact_submit, mathematical computation, new actor, external
publication, protected/interface edit, Goal/model/account action
or other-worker private-memory read occurred. All new mathematics
is in the assigned N53 packet. The required natural report is
written separately at project worker_report/stage11n.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN SOURCE_READINGS.md -->
# N53 sources, direct reads and exact use

## Steering and memory

Read current TASK.md first and again before packaging; it is still N53.
Read current GUIDANCE opening and its activation directions, the pinned
PHAROS_LONG_TERM_TASK.md including tasks3–5/8 and the final scope
sections, and the complete current INTERFACE.md. Historical guidance
was not treated as current pause or acceptance. No shared interface
or protected file was edited.

Recalled own notes/events through N52. Used targeted gm_search and
fact_search for N52, compact moving transfer, relevant verification
and existing-mouth plans. No shared jsonl store was scanned.

The native main plan 81677f9f7b4ac5d7 and direction a4917e73961ef6f7
were read in full. The new N53 plan is GM8669da7989cf1653.

Read the complete MOUTH_QUOTIENT_PROBE_ADVICE.md and
STRUCTURED_REENTRY_ALTERNATIVE_ADVICE.md. These are awareness,
not mathematical inputs. The former's quotient warnings are
respected: this proof treats the FULL actual τ=1 residual and
its newly identified dipole, not an assumed derivative of the
small missing projection component.

Read own N52 P§5 in full, plus its complete RESULT, SOURCE_READINGS
and natural REPORT. The N52 derivative proof was not re-audited
or used. Its exact source calculation was reconstructed from
accepted formulas inside the new P1–P2.

The complete N52_SOURCE_DERIVATIVE_WHOLE_ADVICE.md arrived and
was read. Its GM9c06656bd3559ba4 entry was located in search.
The report's positive assessment is advice only and explicitly
does not certify N53. Frozen N52's 17-entry manifest passed.

## Accepted inputs

- affc6ad13adab66d: fresh fact_get(with_proof=true), saved exact
  native S/P copies in sources/affc_S.md and affc_P.md.
  Carrying proof reading covered the full source grid/balance/
  derivative-kernel discussion §§1–5, the compact-radius C0/root/
  background proof §6, actual chart and geometry/cost proofs
  §§7–8, and the fixed-list floor/reentry limitations §§9–10.
  This input gives the exact old corridor and accepted formulas.
  It does NOT give moving-endpoint uniform transfer; that proof
  is new P4–P6 here.
- be009316fe50f7a8: fresh fact_get(with_proof=true), exact native
  copies saved in sources/be009_S.md and be009_P.md.
  Direct carrying reading covered P§§3–7 (finite routes and
  smoothed construction, full complementary inverse, all moments,
  root, source/load/Gram/background, complete receiver, curved
  propagation, entire cells and same-root normalization).
  The needed fixed-target/kernel facts are also restated in the
  fully read affc proof. No recursive re-audit of all ancestors
  or complete fresh reading of every be009 section is claimed.

Native historical AUTHOR prose inside these accepted objects does
not change their graph status. Fact 0344 is used only through the
carrying accepted affc statements and proof, not as an unexamined
additional independent theorem.

There is no independent external mathematical theorem imported.
No web/arXiv citation or literature search was needed for this
finite-family adaptation of the supplied accepted proofs.

## Procedure and activity

Skills applied: query-memory, obtain-immediate-conclusions and
direct-proving. Their exact SKILL.md files were read using the
developer-provided skill paths. The explicit N53 no-fact_submit
instruction controls this exploratory round. New subclaims live
inside one proposed consumer; none is a new accepted predecessor.

No mathematical computation was run. Shell operations were
restricted to reading/writing the allowed own packet/memory and
assigned shared guidance/report paths, plus documentary hashes
and exact comparisons. No extra actor, other-worker private
memory, parent-directory scan, truth-store write, protected-file
edit or external publication occurred.

<!-- END SOURCE_READINGS.md -->

