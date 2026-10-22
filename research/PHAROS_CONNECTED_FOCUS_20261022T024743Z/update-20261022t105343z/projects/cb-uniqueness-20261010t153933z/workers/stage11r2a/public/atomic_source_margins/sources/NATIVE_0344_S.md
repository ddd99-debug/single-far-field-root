# Same-body exposed conormal zeros by replacing one existing row

execution_backend: PHAROS. stage11r2b, continuation round34, 2026-10-22.
Status: AUTHOR_UNVERIFIED. One complete new proposition and proof attempt.
The accepted predecessor is be009316fe50f7a8; this new exposed-wall
conclusion has not been submitted to a verifier. No new gate is authorized.

## Fixed objects and conventions

Fix k>0 and d in the real unit sphere before selecting any geometry.
The sole incident field is p(x)=exp(ik d·x), with coefficient one.
A legal CB material D is a nonempty bounded path-connected open subset
of R³ with compact connected embedded one-sided C∞ complete boundary,
and connected own exterior G_D=R³\closure(D). Its actual sound-soft
total field is U_D=p+s_D. The normal ν_D points from material into
its own fluid. The full complex FF4 convention is
s_D(rθ)=exp(ikr)F_D(θ)/(4πr)+O(r^-2).

Use the fixed construction of accepted fact be009316fe50f7a8. In an
orthonormal frame with e3=d, let ρ_cyl(x)=sqrt(x1²+x2²), R0=32/k,
a=8/k, x0=R0 e1, and
B={(ρ_cyl-R0)²+x3²<a²}.
Let ε_B>0 be a complete inward analytic continuation width of U_B,
fix δ=min(ε_B/4,1/(2k)), b_C=a-δ, and
C={(ρ_cyl-R0)²+x3²<b_C²}, Γ_C=∂C.
The fixed actual continuation W of U_B exists on all G_C.
Put V=U_C, g=W|Γ_C, and let P be the complete outgoing exterior
Dirichlet Poisson operator on G_C, for physical surface area.
Its kernel P_y has boundary trace δ_y. Write v^∞ for the ordinary
far field, equal to the FF4 coefficient divided by 4π.

Fix the same complete observation collar and complex width as be009:
K={x:dist(x,∂B)≤δ/4}, O_η={z in C³:dist(z,K)<η},
X=H∞(O_η), and
||v||_Y=max(||v||_X,4π||v^∞||_C0(S²))
for outgoing differences. The positive η is chosen once from the
fixed housing and target, before any requested accuracy.

Let f1=Re g, f2=Im g, f3(y)=y1/sqrt(y1²+y2²),
H^0=(Pf1,Pf2,Pf3), and c0=(1,i,0)^T.
The fixed cavity is the same ball K0=B_R(x0), R=z1/k, where z1 is
the first positive zero of the spherical Bessel function j1.
Its complete k² Dirichlet kernel consists of the three real L²-normalized
degree-one eigenfunctions
φ_j(x0+rω)=N j1(kr)sqrt(3/(4π))ω_j, j=1,2,3,
where N>0 is the common normalization. Put q_*=Nk j1'(z1)<0.
No further mode is removed. Let μ² be the first Dirichlet eigenvalue
of the unit disk in R².
Use the same six real cavity-wall controls supported away from all
inner mouths and two protected polar caps.

For a finite list of distinct y_p in Γ_C and nonzero rows r_p in R³,
write
H_j=Σ_p r_pj P_(y_p), F=H^∞, G=F*F,
b_j=4π H_j^∞(-d),
ρ(H)=-Im(c0* b)/(k c0*G c0).
Here * denotes Hermitian transpose and F*F is the complete L²(S²)
Gram with ordinary angular area. No radiation direction is removed. Finite vector norms are Euclidean
and matrix norms are the induced operator norms. A C¹ norm in a fixed
chart is the maximum of the function sup norm and the sup of the
real derivative's operator norm; on a fixed surface set the equivalent
metric version is used. Total variation of a trace measure with
density f is the integral of |f| against physical surface area.

## Proposed conclusion

For every ε>0 one can choose an initially admissible finite quadrature
list with m rows in the construction of be009, then replace just one
of its existing rows and move just that row's outer endpoint, without
adding a row, a port, a mode, or a cavity, with the following result.

There is one final finite design, a fixed positive physical length e,
and h_ε>0 such that every 0<h<h_ε gives a single actual legal CB
material D_h satisfying all of the following.

1. closure(D_h)⊂B, dist(closure(D_h),∂B)≥δ, and
B\closure(D_h) is connected. For the same original plane p,
||U_Dh-W||_Y<ε.
The entire complex collar and full complex FF4 are included.

2. The construction uses the same one degree-one cavity and m positive
channels. In dimensionless coordinates z=kx, channel p follows a fixed
smooth embedded route of length ℓ_p and has radius
ℓ_p h(1+β_p h); corners are rounded at scale h²/100.
All β_p are finite design constants. The same outgoing six-control
root u_h, with |u_h|≤C_new h³, is used both for the approximation
and for the exposed zeros. The complete boundary has genus m.
The smallest physical channel radius is ≥c_new h/k and the complete
normal tubular radius is ≥c_new h²/k, with c_new>0 depending on the
chosen finite design.

3. There is a fixed smooth orientation-preserving chart
Ψ:{s in R²:|s|≤2r}→Γ_C, with 0<r<1/4, and a fixed λ>0,
both chosen before h, whose image and a larger surface neighborhood
miss every mouth and rounding for all 0<h<h_ε.
On this patch ∂D_h is exactly Γ_C, with the same normal into fluid.
The actual conormal q_h=∂_(ν_Dh)U_Dh has exactly one zero in
Ψ({|s|≤r}), lying in Ψ({|s|<r/4}), and its real derivative in
s coordinates has smallest singular value at least λ/2.
On the fixed exposed annulus r/2≤|s|≤r,
|q_h(Ψ(s))|≥λ r/4,
∂_θ arg q_h(Ψ(r'cosθ,r'sinθ))≥1/2
for every r/2≤r'≤r.
Thus each positively oriented circle in this annulus has winding
number +1. The displayed derivative is defined locally and equals
Im(conjugate(q_h)∂_θq_h)/|q_h|²; no single-valued angle on the
whole annulus is asserted. A second transverse zero of opposite
oriented index can also be retained on a disjoint exposed patch.

4. The new finite-design bias and the positive-h error have the
separate budgets
Q_new=||ρ(H)Hc0-Pg||_Y<ε/2,
||U_Dh-W||_Y≤Q_new+E_new(h), E_new(h)→0.
There is also an explicit fixed-patch modulus R_q(h)→0, constructed
from the same-root full aperture masses, their bounded total variation,
the actual three coefficients, and the full background trace, such that
||q_h-q_ext||_C1(T)≤R_q(h).
Here T is the union of two fixed exposed zero disks and a neighborhood
of Ψ's closed chart, and
q_ext=q_C+ρ(H)Σ_p(r_p1+i r_p2)K_(y_p),
q_C=∂_(ν_C)V, K_y(x)=∂_(ν_C,x)P_y(x).
All points of T are separated from all limiting endpoints.

The finite-design construction proves, rather than assumes, the
source condition used to select the new endpoint. After removing the
chosen row as reference coefficient data only, let H^- be the remaining
columns, ρ0=ρ(H^-), and
β0=q_C+ρ0 ∂_(ν_C)(H^-c0).
There exists y away from every remaining endpoint with
β0(y)≠0 and Im(d_Γβ0(y)/β0(y))≠0.
The final row is (Re ζ,Im ζ,0), with ζ≠0, where the full updated
ρ(ζ)=ρ(H^-+P_y(Re ζ,Im ζ,0)) solves
ρ(ζ)ζ=-2πe³β_ζ(y),
β_ζ=q_C+ρ(ζ)∂_(ν_C)(H^-c0).
All b, G, ρ and the full real symmetric tuning matrix A are
recomputed with this row.

The proof fixes the quadrature, its error reserve, the endpoint y,
e, ζ, all routes, their transmission parameters, A, protected charts
and positive margins first. It then chooses the same positive h to
pay the Y error, scaled conormal error and every geometric threshold.
A zero row or h=0 is never asserted to be a legal physical body.

No constant is asserted uniform as ε or the finite design changes.
There is no residual/reach rate, inexpensive response estimate, uniform
inverse, nonlinear closure, second exact zero wall, or original
equal-far-field pair. The annulus supplied here is exposed; it does
not inherit the buried-cap t_h^-1 conormal scale or any claimed
improvement of a downstream control cost.
