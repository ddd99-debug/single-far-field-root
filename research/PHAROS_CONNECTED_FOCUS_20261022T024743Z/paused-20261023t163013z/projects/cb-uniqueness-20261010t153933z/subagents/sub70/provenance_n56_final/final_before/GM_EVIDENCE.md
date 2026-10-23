# N56 complete correlated moving-source finite-component candidate

AUTHOR_UNVERIFIED. No native gate. Plan GM9ad9399cc91c26a1.

<!-- BEGIN S.md -->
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

<!-- END S.md -->

<!-- BEGIN P.md -->
# N56 — complete argument for the bounded finite component

AUTHOR_UNVERIFIED. All new steps are internal to this one candidate.
Accepted inputs are affc6ad13adab66d (initial source/controller),
be009316fe50f7a8 (fixed torus, cavity, controls and source conventions),
9c6765dbbdd8695f (actual fixed-space exterior formulation), and
428d11a65fe08077 (conditional C0 transfer for one supplied smooth path).
The external analytic estimate is specified in P1. Advice and N54/N55
are method leads only. The target here is S.md, not the exact-pair goal.

## P1. An actual moving outer solve and a common complete collar

First declare the affine direction M=e1 e1^T. In physical coordinates
choose a fixed smooth cutoff χ which is zero for
k|x-x0|≤z1+1, one for k|x-x0|≥z1+2 and k|x|≤41,
and zero for k|x|≥43. It can be a product of the two indicated radial
cutoffs. Both norms are evaluated away from their nonsmooth origins
in the transition regions, and the cutoffs are constant near those
origins. Define Ψ_t(x)=x+tχ(x)x1e1. Choose a preliminary positive
interval small enough that |t| ||D(χx1e1)||∞≤1/4 and |t|≤1/160.
The inverse equation x=y-tχ(x)x1e1 is a contraction, so Ψ_t is a
global smooth diffeomorphism for real t in this interval. It agrees
with F_t near ∂B, fixes K0 with a collar, and is identity outside43/k.
The image of B is B_t: its boundary is F_t∂B and its bounded material
side is the image side. Thus every B_t is a legal solid torus. Its
boundary is analytic although the remote cutoff is only smooth.

For the actual exterior equation truncate at45/k. On the fixed zero-
trace space of B set
  B_t(u,v)=∫(A_t∇u·∇conjugate(v)-k²J_tu conjugate(v))
              -〈Λ_45 Tr u,Tr v〉,
  A_t=det(DΨ_t)(DΨ_t)^-1(DΨ_t)^-T, J_t=det(DΨ_t),
  ℓ_p(v)=〈∂r p-Λ_45p,Tr v〉.                            (P1.1)
The complete outgoing spherical DtN and the original load are
unchanged. The reference inverse has finite norm N by the actual
solver in fact9c, proof II.1, also constructed in be009. For complex
t the displayed coefficients are defined algebraically, without
complex conjugating t. They are holomorphic for small |t|. Direct
matrix bounds give ||B_t-B_0||≤C_op|t| in H¹→(H¹)*, with finite
C_op depending on the fixed cutoff,k. Require C_op|t|≤1/(4N).
The Neumann series then gives an inverse of norm≤2N and
  u_t=B_t^-1ℓ_p, sup||u_t||H¹≤2N||ℓ_p||.               (P1.2)
For real t, change of variables and outgoing uniqueness identify
u_t=U_Bt∘Ψ_t. This step solves the new physical problem; it does not
assert that U_B∘Ψ_t^-1 solves it. No material eigenfrequency is
excluded and no large-frequency inverse estimate is imported.

Here is the precise external input. Costabel–Dauge–Nicaise,
Corner Singularities and Analytic Regularity for Linear Elliptic
Systems, Part I: Smooth domains, author preliminary version February
2010, Theorem2.7.1(i), estimate(2.68), gives factorial local Sobolev
bounds for H² solutions of analytic second-order elliptic systems on
an analytic boundary piece with admissible complementing analytic
boundary operators. With zero equation and Dirichlet data the bound
is |u|H^m(Ω1)≤m! A^(m+1)||u||H¹(Ω2), m≥2, on nested charts.
Remark2.6.8 makes the constants depend continuously on chart radius,
the basic H² constant, the inverse highest-normal coefficient and
coefficient analyticity moduli. Proposition2.6.4 includes the normal
derivatives. Primary source:
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf .
The relevant proof passages were read; no arXiv identifier is supplied
for this preliminary text. The theorem-search results were irrelevant,
not a replacement source. Dölz–Henríquez2305.19853v2 is not an input.

We now verify its application uniformly, rather than postulating a
family of continuations. Cover the outer torus by finitely many
angular rectangles strictly shorter thanπ in each coordinate, with
nested rectangles, using the analytic coordinates
 ((R0+(a+r)cosθ)cosφ,(R0+(a+r)cosθ)sinφ,(a+r)sinθ).
Take |r|<1/k and smaller angular rectangles for the actual estimates.
The radial and azimuthal metric factors are bounded away from zero:
a+r≥7/k and R0+(a+r)cosθ≥23/k. These charts and their local inverses
have common positive complex radii and factorial derivative bounds.
This follows directly from the sine/cosine functions and the local
square-root/arctangent inverse branches on these separated compact
rectangles; finitely many shrinkings give one radius. Near the entire
wall DΨ_t=I+tM, spatially constant. After flattening the pulled-back
equation its coefficients therefore have common bounds
  ||∂^α a_t||∞≤M_a L_a^|α| |α|!,                       (P1.3)
uniform for small complex |t|. Their principal part is a small
perturbation of the fixed strongly elliptic principal part.

In the paper's Definition2.2.20 the scalar Dirichlet choice has
N=1, N1=0, N0=1 and the identity Dirichlet projector/operator;
the two-real-component version has N0=N=2 and identity projector.
Definition2.2.31 asks for invertible interior principal symbol and
an isomorphism from decaying tangent modes to boundary values.
For zero Dirichlet data the complementing condition at t=0 follows
by solving the decaying principal half-space mode: its boundary
amplitude must be zero. For the small complex perturbation the
basic H² estimate persists by absorption. Specifically, apply the
fixed local H² estimate to w and write L_0w=L_tw+(L_0-L_t)w;
choose |t| so C_H²||L_0-L_t||H²→L²≤1/2 in each of the finitely
many charts. First-order differences are controlled in the same
norm. The Dirichlet operator is unchanged. The resulting constant
is at most2C_H². Ellipticity and the inverse highest-normal
coefficient are uniformly controlled by the same small perturbation.
For complex coefficients this is the corresponding two-real-component
system; the same absorption estimate and noncharacteristic normal
coefficient apply. These checks supply all the stated dependencies
of the analytic estimate; remote cutoff derivatives are not being
called spatially analytic. Smooth up-to-boundary regularity needed
to start the H² estimate follows from the fixed weak inverse and
the local Dirichlet elliptic estimates, as in fact9c II.1–II.2.

The factorial estimate and Sobolev embedding on a smaller half-chart
now give fixed M_*,L_* with
  sup|∂^αu_t|≤M_* L_*^|α| |α|!                         (P1.4)
for all α, uniformly in the preliminary disk of complex t. Indeed
apply the Sobolev estimate at order |α|+2 in dimension3; the factor
(|α|+2)!/|α|! is absorbed by increasing L_*. Coordinate changes
preserve this form of the bound. All normal derivatives are included.

For completeness the continued traces used later are smooth in the
parameter, not just separately existing. The Neumann series makes
u_t holomorphic with values in H¹. Its Cauchy coefficients can also
be integrated in every fixed H^r on smaller charts, using the uniform
H^r bounds just proved. The integrals agree with the H¹ coefficients
by inclusion, and their H^r norms are bounded by M_r times the inverse
radius to the coefficient order. Their series therefore converges in
every smaller H^r parameter disk. Apply the same argument with (P1.4)
to the boundary Taylor coefficients. The resulting normal Taylor
series and all fixed parameter derivatives converge uniformly after
one further spatial and parameter shrink. This proves smooth (in
fact locally analytic) parameter dependence of the spatial extension.
This argument uses the actual pulled-back equation; it does not infer
spatial continuation from parameter holomorphy alone.

Taylor's series at a boundary point converges for a fixed radius
below a geometric multiple of1/L_*. Taylor's remainder on the
exterior side tends to zero by (P1.4), so this series agrees there
with u_t, and its analytic equation holds on both sides. Choose a
finite tubular cover with nested tangential bases. Neighboring
extensions agree: for a point in their sufficiently small tubular
overlap, the normal segment through its boundary footpoint has an
overlapping neighborhood reaching the exterior, where both equal
the actual solution; analytic uniqueness continues equality down
that segment. Shrinking below the common tubular radius rules out
overlaps of different sheets. The finite cover thus glues to a
single-valued extension on the complete small collar. Pushing by
F_t near the wall gives W_t with one physical width ε_*>0 for
0≤t≤T_pre. These constants were chosen before δ,n,h or e.

Now choose δ as in S. The whole layer is
  B_t\closure(C_t)=F_t(B\closure(C)).
For x in B\closure(C), the original inward normal segment from ∂B
has length at mostδ; its image has length at most(1+T_pre)δ≤2δ.
Thus every point of the layer and its inner boundary has distance
at most2δ≤ε_*/8 from ∂B_t. There is a positive remaining collar
margin≥7ε_*/8, not merely a collection of continued mouth points.
Also dist(closure C_t,∂B_t)≥δ, since the least singular value of
F_t for t≥0 is1. W_t is consequently defined on all G_Ct and in a
neighborhood across Γ_t. All finite trace/parameter bounds there
are fixed before n. The cavity clearance is uniformly positive:
at t=0 it is at least b-z1/k>3/k, and small t loses at most40t/k.
The previously chosen cutoff is one near Γ_t and zero in a fixed
neighborhood of the original cavity and controls.

The difference W_t-V_t is outgoing on G_Ct and has trace g_t.
Outgoing Dirichlet uniqueness yields
  W_t=V_t+P_tg_t on ALL G_Ct.                            (P1.5)
This is the actual moving-target cancellation required by the task.

## P2. Full rank, original load, and a pre-grid nonzero defect

The sealed housing C_t is a smooth analytic compact family. The same
fixed-space weak construction on C, with a possibly smaller parameter
interval, gives its complete outgoing inverse and every fixed smooth
parameter derivative. Higher derivatives follow by differentiating
the analytic inverse in H¹ and applying the local elliptic estimates
at the required finite spatial order. The observation annulus starts
at46/k while the housings lie inside41/k. The exact Green construction
  P_t,y(x)=∂ν_y Φ_k(x-y)-Λ_Ct[Φ_k(x-·)|Γ_t](y)
and its full far-field counterpart give uniform finite derivatives
in x,ω,y,t on these separated sets, by this inverse and boundary
regularity. Thus their H² annulus/full-FF4 bounds and all finite
source derivatives are uniform. The physical normal and area are
  ν_t(F_ty)=F_t^-Tν_0(y)/|F_t^-Tν_0(y)|,
  dS_t(F_ty)=det(F_t)|F_t^-Tν_0(y)| dS_0(y).            (P2.1)
These factors are retained in J_t and P_t,y. In particular no fixed
reference-area kernel is silently used. For the actual outer field
q_Bt∘Ψ_t=|DΨ_t^-Tν_B|∂ν_Bu_t, since u_t vanishes on ∂B.
It is the new U_Bt, not U_D, that occurs in this identity.

At t=0, be009 gives independence of Re g_0, Im g_0 and cosφ, and
strict positivity of G_0^0. One way to see why the third profile is
valid at this starting point is that its azimuthal modes are±1,
whereas the first two have mode0. That argument is not repeated at
t>0. Instead H_t^0 and its far fields are continuous in their full
observation norms by P1 and the actual Poisson construction. Hence
||G_t^0-G_0^0|| can be made less than half the smallest eigenvalue
of G_0^0 by fixing a positive parameter interval before n. This
proves rank on the ENTIRE selected nonaxisymmetric family. It also
gives a common positive E_t. All cross terms, including G_13,G_23,
are retained. Real symmetry of G follows by applying the exterior
bilinear reciprocity and conjugated Green identities to the three
real boundary profiles. This is the calculation in be009 P2, which
uses no symmetry of the housing. The same argument by smooth real
approximation applies to the later finite real boundary measures;
the full far fields of the approximants converge by the smooth
source kernels, so real symmetry passes to the point-source Gram.

The plane/outgoing Green identity gives for every real profile f
  4π(P_tf)^infinity(-d)=∫Γ_t f q_Ct dS_t.
The imaginary energy of W_t in the COMPLETE layer B_t\closure C_t
is zero: the outer trace is zero and the differential operator is
real. Insert (P1.5) at the inner boundary and use its outward-to-fluid
normal to obtain
  Im(c0*b_t^0)+kE_t=0.                                  (P2.2)
This is the original-load passive compatibility. It is valid on the
new nonaxisymmetric geometry without prescribing a complex source
coefficient or deleting any radiation mode.

The native affc statement/proof P1 supplies θ_* with both required
conditions. Its P4 supplies precisely the t=0 field L_0 of S and
proves ||L_0||_X>0, using the nonzero point-source coefficient at the
far limiting node. These are accepted inputs at the newly chosen
initial δ, not claims imported from N54. The formulas defining
D_t,r_t,L_t are continuous in Y_plus and smooth to every fixed
parameter order by the preceding estimates and E_t>0. Therefore
there is a positive final T≤T_pre on which all inequalities of S
hold. Also impose T≤kδ/160 and any previous cutoff/inverse bounds.
For a fully specified existential selection, take the first member
T_pre/2^j of the dyadic sequence for which the stated SUPREMUM
inequalities hold on [0,T] (and on a slightly larger interval where
smooth extension is needed). Continuity and the strict t=0 margins
prove this set is nonempty. This is a declaration in terms of the
actual continuum fields before n; it is not a computable numerical
certificate or an adjustment after a residual has been observed.

The condition T≤kδ/160 also gives
  sup_(x∈C,t∈[0,T])|F_tx-x|≤40T/k≤δ/4,
  dist(closure C_t,∂B)≥3δ/4.                             (P2.3)
The fixed auxiliary nesting body needed for428 is thus the original
B. All physical B_t and C_t are within41/k, leaving a margin3/k to
the support boundary. The outer motion is nonrigid: at t>0 the
e1 extent of B_t increases while its e2 extent does not. No positive
time is selected as a function of e,n or h.

## P3. One finite signed-grid family with whole-interval entry avoidance

For the three columns let
T_j(t,θ,φ)=J_t(θ,φ) f_t,j(Y_t(θ,φ))
             (P_t,Y_t(θ,φ),4πP_t,Y_t(θ,φ)^infinity).
These are periodic Y_plus-valued C^r functions, uniformly for every
fixed r, with the same property after every fixed number of t
derivatives. Integrating their Fourier coefficients by parts using
(1-∂θ²-∂φ²)^2 gives
  ||T_hat_j(t,l)||≤C(1+|l|²)^-2.
The right side is summable in dimension2. Absolute convergence and
the periodic node rule show that only frequencies l=nq survive
besides the constant term, and therefore
  ||H_raw,t-H_t^0||≤C_Q s^4.                            (P3.1)
The same bound holds for each fixed number of parameter derivatives.
This is actual periodic quadrature cancellation, not a sum of local
absolute second-order errors. All constants here are fixed before n.

Choose n divisible by4. Then none of cosφ_j is zero, and its smallest
absolute value is sin(π/n). Since J_t has a positive common lower
bound, every raw third row coordinate has magnitude≥c_n>0 for all
t, where c_n is of order s³. Restrict the constant perturbations
ε_p to an open ball in R^(3m) small enough that Σ|ε_p|<s^8 and
|ε_p,3|<c_n/2. This ensures nonzero rows and nonzero third coordinates
throughout the interval. We next choose a tuple in this same ball
avoiding every positive parallelism and every zero first coordinate
at t=0; doing so costs no larger source error.

Here is a direct proof that such a constant tuple exists. For a pair
p≠q, positive parallelism means
  ε_p=α(v_q(t)+ε_q)-v_p(t), α>0.                         (P3.2)
All row norms are bounded above and below on the chosen perturbation
ball and parameter interval. Thus the α needed for a collision lie
in some fixed compact interval [c_n',C_n']; a countable covering by
such intervals would also suffice. Treat t,α and all ε except ε_p
as parameters. The right-hand prescription is a smooth map from a
space of dimension3m-1 into R^(3m). On compact boxes it is Lipschitz.
Covering its parameter box by cubes of sideη shows its image has
3m-dimensional outer volume at mostCη: there are O(η^-(3m-1)) cubes
and each image fits in a ball of volumeO(η^(3m)). The bad set thus
has measure zero. Avoiding either cavity pole is handled in the
same way: a pole direction imposes ε_p,1=-v_p,1(t) and
ε_p,2=-v_p,2(t), leaving one free row coordinate and t, again
dimension3m-1 after the other rows are included. Take the finite
union of these bad sets, pair collisions, and the finite hyperplanes
for zero first coordinates at t=0. Their union
cannot fill the open perturbation ball. This proves a simultaneous
choice. The bad set is closed on each compact parameter range, so
one may specify a choice as the first rational tuple in an enumeration
lying in the open good subset. This is an existential rule, not a
claimed finite computation of all-time avoidance.

Remove p0 and use the native INITIAL affc feedback construction with
these t=0 rows, this θ_* and e_src=s³/k. The hypotheses are the same
total perturbation bound, nonzero first/third coordinates and distinct
entry directions required there; no particular perturbation algorithm
is used downstream in its proof. It supplies ζ0≠0 and |ζ0|≤C s^8,
including its original passive feedback and load. We freeze ζ0 for
this finite moving experiment. Every ordinary row remains off the
horizontal plane, so none can have the direction of this feedback
row. Multiplying the w row by2-a_def preserves directions. The
nonzero row norms and pairwise entry distances therefore have
positive minima on the whole compact λ interval. Their sizes may
depend on n; no pre-n geometric separation is claimed.

The outer nodes Y_t(θ_i,φ_j), other than p0, remain distinct. The
feedback endpoint Y_t(θ_*,0) is different from all those nodes, by
the half-grid offsets and injectivity of the torus parametrization.
All endpoint separations have positive compact minima. There are
exactly n² physical rows, including the same one horizontal feedback
row as the initial affc design. No channel is added or deleted along
λ. The row ζ0 is not claimed to solve a feedback equation at t>0.

## P4. Correlated source defect, real symmetry and finite recovery

Define D_t as in S. The omitted raw-plus-perturbation row satisfies
  P_t,y_p0(t) r_p0(t)^T=s²D_t+O_Y_plus(s³),
uniformly in t; the limiting angular coordinates of p0 are exactly
(θ_*+π,π), and its angular error isO(s). The neighbor w differs
from p0 byO(s) in source labels, so
  P_t,y_w(t)r_w(t)^T=P_t,y_p0(t)r_p0(t)^T+O_Y_plus(s³).
The perturbation total costsO(s^8). The fixed feedback row costs
O(s^8) because its complete Poisson kernel is uniformly bounded in
the exterior observation norm. Combining these estimates with
(P3.1), and retaining the third column, gives
  H_λ=H_t^0-a_def(λ)s²D_t+O_Y_plus(s³).                 (P4.1)
Every fixed λ derivative obeys the same order bound, since the
continuum kernels/profiles are smooth uniformly before n and the
perturbations/feedback rows are constant. Constants for different
derivative orders are separately finite; there is no simultaneous
smallness claim for infinitely many seminorms.

For a column map H in a fixed neighborhood of H_t^0, set
  N(H)=-Im(c0*b(H)), E(H)=||H^infinity c0||²,
  ρ(H)=N(H)/(kE(H)).
Point evaluation of the complete far field is bounded by its H²(S²)
norm. The full Gram is a continuous quadratic map of these columns.
The compact continuum family has E bounded below, so ρ has bounded
first and second derivatives on one common column neighborhood,
independent of n. Equation(P2.2) says ρ(H_t^0)=1 exactly, for every
actual moving outer field. Differentiating this quotient in the
column direction D_t gives r_t in S. Taylor expansion of the linked
map in(P4.1) yields
  ρ_λ=1-a_def s²r_t+O(s³),
  P_tg_t-ρ_λH_λc0=a_def s²(D_tc0+r_tP_tg_t)+O(s³).     (P4.2)
The same expansion with each fixed number of λ derivatives follows
by the chain rule and the uniform higher derivatives of the quotient.
Equation(P1.5) identifies the left side with the ACTUAL target source
residual. Thus all order-one movement of the actual W_t,V_t,P_t and
trace cancels before an estimate is made. This proves(S1), including
its original-load and passive correction, and is the new mechanism.

For large n, (P4.1) and the uniform Gram gap imply
G_λ≥g0I/2, 3/4<ρ_λ<5/4. Real symmetry of G_λ was proved in P2
for the complete real boundary measures. Write c=ρc0=x+iy,
b=u+iv, X_c=[x,y], Y_c=[u-kGy,v+kGx],
Q_c=X_c/ρ, R_c=Y_c/ρ. Here ρ>0, Q_c^TQ_c=I_2. The exact
definition of ρ gives
  Im(c*b)+k c*Gc=0.                                     (P4.3)
It follows by expanding the one off-diagonal entry that Q_c^TR_c
is real symmetric. Define the entire real3×3 symmetric target
  A=R_cQ_c^T+Q_cR_c^T-Q_c(Q_c^TR_c)Q_c^T.               (P4.4)
Multiplication gives AX_c=Y_c and hence (A-ikG)c=b. In particular
the last row of the equation is satisfied using the actual third
column/load and all cross terms; c3=0 is not removal of that mode.
All six entries are implemented by the same six real root controls.
The imaginary part gives ||(A-ikG)^-1||≤2/(kg0). Thus the coefficient
selected by the physical passive source equation is exactlyρc0.
The formula at λ=0 is the identical affc interpolation formula.

Choose n large enough, still divisible by4, that the zeroth-order
remainder in(P4.2) has norm≤s²L0/512 in Y_plus, in addition to the
uniform Gram/passive/initial feedback conditions. This choice is
possible because its constant is independent of n. No h-dependent
recovery factor appears. The source conclusion is now proved before
constructing or taking the scale of a thin physical channel.

## P5. Complete moving routes, with the reference cavity fixed

The finite direction tracks ξ_p(λ) are smooth maps into S². Their
union, together with the fixed feedback direction, has area zero:
cover a smooth curve of finite length by O(η^-1) disks of radiusη
and letη tend to zero. The union is compact, so its complement is
a nonempty open set. The tracks also avoid the poles by P3, so first
choose disjoint sufficiently small polar caps whose closures miss
all tracks. Choose a closed spherical disk Q strictly in the
complement of the tracks and these caps, with positive distance
from them; a smaller
open disk supports the control cutoff. The six original quadratic
profiles on Q have positive Gram: a quadratic form vanishing on an
open subset of S² vanishes on all of S² by its polynomial identity,
and then its symmetric matrix is zero by evaluating on the coordinate
axes and their pairwise sums. Compactness of the unit sphere in
Sym3 gives a positive lower eigenvalue. These are the original six
profiles, not additional controls. Choose their fixed radial collar
inside the uniform C_t-to-K0 clearance.

At λ=0, choose the n² disjoint normal-ended routes required by the
accepted be009/affc construction, from x0+(z1/k)ξ_p(0) to y_p(0),
avoiding Q and the prescribed exposed-zero neighborhoods except
their own permitted mouth collars. The construction in be009 P3
applies to any finite distinct endpoint list: first take disjoint
short normal segments inside the cavity-to-housing region, connect
their inner ends by polygonal arcs, perturb vertices in dimension3
so finitely many one-dimensional arcs are disjoint, then smooth the
corners in disjoint balls. Avoiding the finite protected sets is
possible in that connected three-dimensional region. Choosing all
arcs first and then the positive tubular radii gives positive
clearances and no unintended wall contacts. No numerical uniform
lower clearance as n→∞ is asserted.

We give a whole-interval transport of the CENTERLINES only, so
pointwise route existence is not being substituted for I2. First
move the housing by a normal-collar isotopy. For fixed y∈Γ_0 write
X_t(y)=F_ty, n_t(y)=F_t^-Tν_0(y)/|F_t^-Tν_0(y)|. On a small
uniform two-sided collar of Γ_t prescribe the time-dependent vector
field
  V_t(X_t(y)+r n_t(y))=∂tX_t(y)+r∂t n_t(y).
Multiply by a cutoff equal to one on a smaller collar and extend
by zero outside a larger one. The normal-coordinate representation
is unique by the compact positive reach. Its flow J_t satisfies
  J_t(y+rν_0(y))=X_t(y)+r n_t(y)
on the smaller collar, because this curve solves the prescribed
ODE with the correct initial value. The collar widths are chosen
below the cavity and original-B gaps, so this field is zero near
K0/control support and near∂B. It maps C onto C_t and preserves
straight normal outer route collars with their lengths.

For the inner endpoints use a smooth tangential vector field on S²
equal to ξ_p'(λ) at each ξ_p(λ), supported in small disjoint moving
disks about them and zero near Q and the selected polar caps. Such
disks have one common positive
radius after the row curves have been fixed. Extend ξ_p'(λ) smoothly
within its disk using a local tangent frame and projection, and sum
the disjoint contributions. Its flow S_λ maps each initial direction
to ξ_p(λ). In a fixed cavity collar extend radially by
  x0+rω ↦ x0+r S_λ(ω).
It preserves K0 as a set, is identity near the controls, and sends
every radial straight inner endpoint segment to a radial straight
segment. A radial cutoff extends the corresponding vector field
to an ambient isotopy supported away from the housing collar.

Compose these two disjoint-collar isotopies, using t=t(λ), and apply
the resulting smooth ambient diffeomorphism to the initially chosen
centerlines. Their interiors stay in C_t\closure K0, they remain
pairwise embedded and disjoint, and both endpoint collars remain
straight and normal. The full routes stay separated from the fixed
control support. At no point have we applied this map to define a
physical thin tube. After the centerlines are fixed, their actual
arclengths ℓ_p(λ) in coordinates z=kx are integrated from their
nonzero speeds. Reparametrization by these arclengths is smooth,
since the speeds have a compact positive lower bound.

Here are explicit definitions of all needed geometric constants.
Take the infima over p,λ of row norm, length, straight-collar length,
endpoint separation and distance to the control support. For mutual
and unintended-wall distances exclude only the already declared
endpoint collars; take compact infima there. For nonlocal self-
separation exclude a fixed small arclength neighborhood of the
diagonal, using the initially chosen parametrizations and their
uniform speed bounds. Each infimum is positive: the diffeomorphism
and its inverse are uniformly Lipschitz and the corresponding
initial distances are positive. A uniform tube radius follows from
these nonlocal bounds and the bounded curvatures of the smooth
compact route family. Define derivative constants as suprema in
these finitely many smooth charts. They are finite and independent
of h, though dependent on this n and the avoidance choice.

Extend each straight endpoint collar a fixed short distance through
its wall into the corresponding fluid before defining distance, as
in the original be009 construction. Thus no nonsmooth distance to
a terminated arc is used at a junction. The actual circular tube
functions use Euclidean squared distance to these extended final
curves in a smaller uniform tubular neighborhood.
Distance is smooth there by the normal exponential coordinates and
their positive Jacobian. Choose smooth extensions with cutoffs in
these neighborhoods; at λ=0 choose exactly the extensions used to
define the initial affc design. The housing function near its wall
is G_C,0(F_t^-1z), with the original material-positive torus function
G_C,0 and compatible smooth extensions. The cavity function is the
fixed (|z-kx0|²-z1²)/(2z1). At every mouth, a route is normal to its
wall, so the wall and lateral tube gradients are orthogonal in the
limiting rim coordinates, with a uniform positive angle after h is
small. There are no triple contacts by the positive separations.
These functions and the original fixed smooth minimum meet I3.

## P6. The one-path428 consumer and exact initial binding

All objects in I1 are now supplied: C_t has a compact analytic
embedding with positive reach, K0/control/observer margins and
bounded derivatives. P3 and P5 supply every part of I2, including
whole-interval nonzero real rows, distinct directions, protected
control patch and actual normal-ended routes. P5 supplies I3 with
literal circular tubes. P2 supplies I4 using the actual sealed
housing solver, physical-area Poisson kernels, their source
derivatives and smooth protected off-diagonal conormal kernels.
No zero-chart conclusion from I4 is used. P4 supplies I5 with the
ACTUAL full Gram and the real symmetric target, original load and
all three source equations. For I6 use (P2.3) with the original
fixed B and gap3δ/4. This is only the fixed containing body in that
optional predicate. Our physical comparison is separately against
U_Bt; it does not invoke428's fixed-B comparison as a moving-B
theorem. The approximation of U_D by V_t+H_λc_λ is independent of
which target field is subtracted from both sides.

Apply accepted428 at its ONE smooth path scope, with λ∈[0,1].
Use its complete cell constant, radius calibration by the ACTUAL
ℓ_p, and its full three-moment weak system and roots. Its conclusions
give a uniform normalized C0 error E_plus(h)→0, the unique small
smooth real root u_h(λ), and the legality/cost conclusions. All the
input constants were supplied before h; the theorem is not being
used to manufacture an unsupplied geometry. The symbol θ_h in this
packet is exactly its t_h=h³exp(-μ/h).

Fix the positive tolerance s²L0/512. Select one positive h_* for
which E_plus(h_*) is at most this tolerance and all other428
thresholds hold, together with the original affc initial/corridor
thresholds and the small-mouth area condition in P8. These are a
finite intersection of eventual conditions for the one finite
design. The first sufficiently small dyadic h is an existential
selection rule. No rate for the cell modulus is claimed. In
particular no product of E_plus(h) with an unbounded h-dependent
recovery factor is required: the source factors L_plus/L0 and
5/4 were fixed before n,h. All modes and the full background
are retained in the actual428 representation at the same root.

At λ=0, t=0 and a_def=1. Hence the initial housing, every ordinary
perturbed row and endpoint, the fixed feedback row and endpoint,
the complete matrix A_0, entry directions, routes and lengths are
exactly those of the INITIAL affc τ=0 construction just selected.
The same cavity modes, six controls, moment functionals, defining
functions and extensions, smoothing kernel/width and h_* are used.
The radius formulas coincide entry by entry; thus the untuned
material and full weak forms coincide. Their equations
Re Z=θ_h*²A_0 are identical and their roots belong to the same
small uniqueness ball. The actual root and material therefore
coincide. This invokes the exact binding of428 P8, not equality
only of limiting fields. Taking a smaller allowed continuation
width to define δ happened at the joint INITIAL stage and is not
a post-update change of gap, scale or seed.

The physical path D_λ is generally different from any affine image
of D_0. The reference cavity is fixed except for T_u_h(λ), the
routes have actual new arclengths, cross-sections are literal
circles, and their full rounded junctions are defined anew. The
smooth ambient flows used to PRICE that already defined family
are not its physical definition.

## P7. Original-e amplification and recovery, with all physical terms

Let S0=s²L0. Combining(P4.2), its selected source remainder and the
actual428 C0 error at h_* yields, in Y_plus and hence in X,
  ||R_λ-a_def(λ)s²L_t(λ)||≤S0/256.                     (P7.1)
This single estimate includes source quadrature, missing/surplus
rows, small perturbations, fixed initial feedback, passive scalar,
full Gram/load, all modes, actual complementary background, root
and moving aperture effects. It does not differentiate any C0
transfer statement. The actual U_Bt appears on both sides of the
subtraction and is the field constructed in P1.

At λ=0, ||a_def s²L_t||_X=S0, so
  255S0/256≤e0≤257S0/256.
Everywhere a_def≤1 and ||L_t||_X≤5L0/4, giving
  ||R_λ||_X≤321S0/256≤(107/85)e0.
At λ=1, a_def=1/16, giving
  ||R_1||_X≤21S0/256≤(7/85)e0.
Everywhere a_def≥1/16 and ||L_t||_X≥3L0/4, giving
  ||R_λ||_X≥11S0/256≥(11/257)e0.
The Y_plus estimate follows from the same(P7.1) and L_plus.
Thus a finite macroscopic movement T chosen before the residual is
paid relative to the original e0, including the first-half movement
and the second-half recovery. There is no order-one preparatory
error hidden in a new reference residual. This is a positive finite
comparison, not a lower bound inferred from the full inverse norm.

COST_LEDGER.md is part of this argument. It specifies the finite
wall, tube, root, moment, area, normal, inverse and regraph prices
by the explicit428 recurrences and by the outer cutoff map. Their
dependence on n,h_* is recorded and can be large. The two bodies
remain different because D_λ⊂C_t⊂⊂B_t with gap≥δ. No price
comparison for a subsequent target controller is inferred merely
from finiteness of these quantities.

## P8. Exact thin-class screen and the limitation of this component

The original thin toroidal layer has the be009 slice estimate
  ∫|∇v|²≥(21/40)π²δ^-2∫|v|² for v∈H¹_0(B\closure C).
For the affine layer substitute v∘F_t in this inequality. The
Jacobian is constant and the least energy singular factor is
(1+t)^-2, so its first Dirichlet Rayleigh quotient is at least
  (21/40)π²/[δ²(1+T)²]>k².                              (P8.1)
This uses δ≤1/(4k) and T≤1/160, both fixed at INITIAL selection.

Take h_* small enough that the total areas of all complete moving
aperture caps are less than half the minimum housing area. For
example m C_cap h_*²/k²<min_t area(Γ_t)/2 suffices using the
uniform cap charts from428. Away from those caps the one-active
smooth-min identity and the control support imply that ∂D_λ equals
the exposed analytic housing Γ_t on a nonempty open patch.

If an equal-FF4 pair occurred anywhere in this implemented class,
Rellich equality and continuation in the connected G_Ct would
give U_D=W_t there. Its zero trace on that exposed patch forces
g_t=0 on the patch. The continued W_t is analytic near the connected
analytic Γ_t; analytic identity therefore gives g_t=0 everywhere
on Γ_t. W_t then has zero trace on both layer walls. By(P8.1) it
vanishes in the layer, hence the actual exterior U_Bt vanishes by
unique continuation, contradicting its original unit plane wave.
This is a screen of the entire specified thin analytic-housing
implementation, including varying its finite rows and six targets
while retaining its structural hypotheses. It is not a theorem
about every allowed full-wall continuation.

Accordingly the finite comparison(P7.1) does not qualify H. The
implemented class would need a larger paid architecture to be an
eventual exact-root controller. The broad geometric envelope alone
does not supply that architecture. Conversely, this screen does
not require every finite root-free guard of a different controller
to execute an escape excursion. The precise distinction and the
missing next-input tests are stated in CLASS_SCOPE.md. In particular
no output conormal-zero chart is established by the frozen initial
feedback row, so it cannot be silently used as the receiver for a
next phase-controlled correction. The candidate is the finite
moving-B source/physical component above, not an automatic successor
or a full H assertion.

<!-- END P.md -->

<!-- BEGIN COST_LEDGER.md -->
# N56 — complete finite cost and source-transfer ledger

AUTHOR_UNVERIFIED consumer. Accepted428 supplies the finite physical
cost recurrences after P6 checks its inputs. No physical derivative
is inferred by differentiating its C0 error. All constants below
are attached to the ONE selected path, not a controller rectangle.

## Selection order and source budget

1. Fix k,d,unit p, X,Y_plus,45/k weak sphere,44/k support and the
original K0/modes. Select the cutoff affine direction, weak inverse
perturbation interval and the factorial-analytic estimates. Obtain
T_pre and ε_* before δ,n,h or a residual.
2. Select INITIAL δ≤min(ε_*/16,1/(4k)), the housing C, θ_*, the
continuum kernels/profiles, positive Gram and E margins, and L0>0.
Select final T by the stated continuum inequalities and T≤kδ/160.
This is the declared nonzero motion size, independent of e,n,h.
3. Declare the smooth ONE path t(λ),a_def(λ). The continuum estimates
give C_R and all separately finite parameter/source derivative
constants. Select one n divisible by4 with C_R s≤L0/512 and all
initial source/passive requirements. The all-time perturbation
choice has total size≤s^8 and does not enlarge C_R.
4. Select the constant perturbations, initial ζ0, protected Q and
the original six controls, initial routes, full route isotopies,
lengths and defining functions/extensions. These choices are made
before h. Define the finite geometric/source input constants below.
5. Select h_* once by the complete428 and initial affc inequalities,
including E_plus(h_*)≤s²L0/512, positive tube scales, and the total
small-mouth area test. No later h,δ,n,channel-count or incident change.

Let S0=s²L0. Source error≤S0/512 and physical error≤S0/512 give
total error≤S0/256. Since e0≥255S0/256, each individual error is
≤e0/510 and their sum is≤e0/255. These are comparisons with the
same actual ORIGINAL residual; e0 was not increased by preparation.
The source recovery factor uses ||L_t||≤5L0/4 and a_end=1/16,
and is independent of h. No unbounded amplification times E_plus
is hidden in the selection. Physical max/end factors are107/85
and7/85. The protected source-chart tolerances of428 are not used
at the moving output; the initial affc chart thresholds are included
only to bind the original initial design.

## Geometry and actual data constants, all before h

Define a_min,a_max from the minimum/maximum of all real row norms;
d_in,d_out from the minimum pairwise cavity/outer endpoint distances;
d_Q from the minimum distance of complete routes to the control
collar; d_wall and d_mut from unintended-wall and mutual-route
distances outside the declared endpoint collars; d_self from the
minimum self-separation after excluding a fixed local arclength
neighborhood; r_tub from the common tubular radius; ℓ_min,ℓ_max
from actual dimensionless lengths; ℓ_end from normal-collar lengths.
P3–P5 prove all these are positive. Their values may depend on n.
For each fixed j let M_j be the sum of the relevant finite C^j norms
of embeddings, route charts/inverses, endpoints, defining functions,
extensions, cutoff isotopies, rows, source targets and parameter
derivatives, taken on the declared compact domains. Define
B_beta=max_p,λ|β_p(λ)| and include each fixed derivative of β in M_j.
There is no assumption that these constants remain bounded as n grows.

The six-control quadratic Gram on Q has minimum eigenvalue g_Q>0.
Let J_root be twice the norm of the inverse linear six-entry cavity
tuning map from be009/428. The full source Gram is≥g0I/2, proven
before h; every cross term is present. K_P,0,K_P,1 are the actual
sealed-housing Y_plus kernel and first source-derivative bounds
from P2, with separately finite conormal/off-diagonal bounds at
each fixed required order.

The physical moving-B gap is≥δ. The fixed-B auxiliary428 gap is
≥3δ/4. The original cavity clearance is>3/k before the small motion
and has a fixed positive remainder after it. All walls and routes
are within41/k; ambient supports are inside44/k. The full continued
layer lies withinε_*/8 of ∂B_t, leaving a uniform positive collar
margin. This is a local collar only, not a deep receiving domain.

## Radius, rounding, full roots and physical field error

For θ_h=h³exp(-μ/h), use the actual calibration
r_p=ℓ_p h(1+hβ_p), β_p=μ^-1log(|a_p|/[γ_cell sqrt(3/(4π))ℓ_p³]).
Require hB_beta≤1/2. Then physical radii≥ℓ_min h/(2k), while
3ℓ_max h/2 plus h²/100 is taken below fixed safety fractions of
r_tub,ℓ_end,d_in,d_out,d_mut,d_wall,d_Q,d_self. The positive
gradient-angle and no-triple-contact conditions are those proved
in P5. The smoothing kernel and its width are the original ones.

Accepted428 supplies M_W for the three-moment complement, M_TV for
the complete normalized aperture measures, cap diameter d_ap≤C_ap h/k,
and uniform mass modulus e_mass(h)→0. Define, using its notation
and the ACTUAL supplied g_*=g0/2,
 e_H=√3(K_P,0 e_mass+K_P,1 d_ap M_TV),
 Δ_b=C_emb e_H,
 Δ_G=(2F_*+e_H/(4π))e_H/(4π),
 e_c=2(Δ_b+kΔ_G C_c)/(kg_*),
 E_plus=C_bg K_P,0 h³+e_H C_c+(H_*+e_H)e_c.
Here C_c=sup|c_λ|, H_*=sup||H_λ||Y_plus, and F_*=sup||F_λ||op.
Require Δ_G≤g_*/2, E_plus≤S0/512 and all root/complement/receiver/
cell thresholds in428 AppendixA, as well as the initial affc tests.
The same-root solution uses all moments, full load b_h=4πF_h(-d),
Z=Re Z-ikF_h*F_h and the complete background v_h. In particular the
actual third coefficient is retained even when its limiting target
is zero. The full inverse bound is
 M_full(h)≤C_data[1+2/(kg_* θ_h²)].
This large finite upper bound is charged, not used as a lower bound.

## Entire boundary, normal, area, moment and root costs

On the literal untuned smoothed-min boundary let G_h,λ be its full
defining function. Use the actual428 velocity construction: on
one-active pieces solve dG(V)=-∂λG; at a housing/tube junction
use V=H^T(HH^T)^-1b, with H the two gradient rows and b their
negative parameter derivatives; at an inner junction the cavity
equation has right side zero. The angle bound controls the inverse.
Cutoffs and partitions preserve these linear equations. Hence
the velocity includes ALL rims, channels, housing and cavity mouths.
For a tube-only active function,
 ∂λG_p=(∂λdist²)/(2r_p)-(1+dist²/r_p²)r_p'/2,
 r_p'=hℓ_p'+h²(ℓ_p'β_p+ℓ_pβ_p').
These formulas retain actual length changes and radius changes.
A derivative of orderj of the smooth minimum costs at most a
constant times(h²/100)^(1-j). Define v_j(h) as the sum of suprema
of the explicit chart formulas and their derivatives throughj.
They are finite functions of h and the pre-h input constants,
with possible powers of h^-1; they do not depend on a successful
physical residual. This is the constructive428 P7 cost recipe.

For the resulting untuned flow Φ_h,λ, use B_1≤exp(∫v_1),
B_0≤∫v_0 and, for j≥2,
 B_j(t)≤exp(∫_0^t v_1)∫_0^t
  Σ_(partitions π,|π|≥2) v_|π|∏_(E∈π)B_|E|.
Reverse time bounds the inverse; parameter derivatives obey the
same differentiated flow recurrence. These are finite full ambient
costs over the whole interval, not just endpoint displacements.

The transported moment density on fixed K0 is
φ_i(Φ_h,λ(x))det DΦ_h,λ(x), since the flow preserves K0 as a set.
Its derivatives include BOTH composition and Jacobian. Use the
complete saddle operator T=[B ℓ^T;ℓ 0] with the exact moment right
inverse, and differentiate T^-1 by
 ||(T^-1)^(r)||≤||T^-1||Σ_(a=1)^r binom(r,a)
                         ||T^(a)|| ||(T^-1)^(r-a)||.
Mixed λ,u versions supply F_ab(h), bounds for derivatives of
Re Z-θ_h²A_λ. For U_r bounding |u_h^(r)|, set U_0=C_root h³ and
for r≥1 take the explicit implicit-differentiation recurrence
 U_r≤J_root Σ [r! F_(a,Σb_j)/(a!∏_(j<r)b_j!(j!)^b_j)]
                         ∏_(j<r)U_j^b_j,
where a+Σ_(j<r)j b_j=r. The term containing the rth root derivative
has been moved left. Thus ∫|u_h'| and every fixed mixed derivative
are charged; small root amplitude does not imply small velocity.

The actual physical ambient map for D is
 Ξ_λ=T_u_h(λ)∘Φ_h,λ∘T_u_h(0)^-1.
Use the composition/product rules with these recurrences to define
each finite C^j cost of Ξ, its inverse, velocity and parameter
derivatives. If n_0 is the initial complete D normal, then
 n_λ(Ξ_λx)=DΞ_λ^-T n_0/|DΞ_λ^-T n_0|,
 dS_λ(Ξ_λx)=det(DΞ_λ)|DΞ_λ^-Tn_0|dS_0.
The physical normal speed is ∂λΞ_λ·n_λ. Its every fixed C^j and
integrated cost follows from the displayed inverse/flow bounds,
so neither normal normalization nor physical area is omitted.

For the physical outer B_t use Ψ_t from P1, composed with t(λ).
Its derivatives and inverse follow from the fixed cutoff, |t|≤T,
||DΨ-I||≤1/4 and the finite derivatives of σ. On the complete
wall its velocity is t'(λ)y1e1 at F_ty, with true normal(P2.1).
Thus f_B=t' y1 e1·ν_Bt, and its wall/area/normal/C^j costs are
finite constants fixed before n,h. The conormal used is the
actual q_Bt from(P1.1) and(P2.1). The motion is supported inside44/k.

## Reach, regraphs, fields and exact unclaimed budget

Accepted428 gives complete reach≥c_geo h_*²/k and connected
one-sided boundary of genus m, with connected material and own
exterior. The control displacement of orderh³ occurs on its
separated fixed support; the positive reach and gap persist.
Let r_re=c_geo h_*²/(8k), and V_0,V_1 bound the actual full D
velocity in C0,C1 from the preceding recurrences. A number of
normal regraphs greater than
 1+(1+V_1)/log(5/4)+8(1+V_0)/r_re
suffices by428 P7; each chart has derivative displacement<1/4
and height<r_re/4. Differentiate its inverse projection relation
to bound every specified regraph derivative. The outer wall has
its own fixed positive reach and the same construction, or one
small normal-graph chart after the INITIAL T restriction.

Actual full fields and conormals are priced using M_full(h_*),
the entire finite wall atlas, and the inverse/coefficient derivative
recurrences, followed by the local elliptic estimate at each finite
order. This includes the full cavity/channel fluid, actual q_D,
actual q_B, and parameter derivatives of both original-plane solves.
The coefficients may carry negative powers ofθ_h and h. No upper
bound so obtained is relabeled a sharp tangent estimate or a
residual-proportional control price. Every used observation is
the SAME fixed X or Y_plus; there is no norm rescaling or cropped
far-field data and no unpriced inward observation recovery.

The candidate pays a finite physical path and its original-e
maximum/recovery. It does not prove these possibly large geometry
costs fit a later H price/reserve test, nor that the output has a
nondegenerate exposed q chart or an affordable receiver. These
are actual uncompleted requirements, not consequences of finiteness.

<!-- END COST_LEDGER.md -->

<!-- BEGIN CLASS_SCOPE.md -->
# N56 — three separate classes and the exact missing application

AUTHOR_UNVERIFIED. This scope declaration follows the whole
FIRST_H_CLASS_SCOPE_CHECK_ADVICE reading and exact task §§3–4;
the mathematical screen is proved internally in P8.

1. Geometric envelope. The original task allows complete independent
real motions of the necessary inner and outer walls, with the same
unit plane, same finite cavities/channels and initial positive scale,
legal topology, support inside44/k, fixed X/Y_plus, positive channel/
gap/reach margins and finite priced regraphs. The complete housing
wall is allowed to move, and a broader implementation could release
the analytic thin-housing constraint. Listing these geometric
coordinates does not qualify an actual field/price/controller class.
N56 constructs neither every such motion nor a paid receiving module
on that broader envelope. Its reference cavity restriction is the
one expressly required for this finite accepted428 application.

2. Eligible finite source-controller class actually supplied here.
Its data consist of the initial thin torus C, the predeclared
small affine family B_t,C_t with actual continued W_t, the full
real target-adapted profiles, a finite perturbed signed grid and
one initial feedback row, positive full Gram/passive margins,
complete real A, whole-interval direction/route/control separation,
literal circular defining functions, the original six moments/
controls and same-root construction, and the finite428 inequalities
at one INITIAL h. These predicates are independently specified;
they are not defined as successful outputs. The source recovery
curve satisfies them. No conormal-zero, target-price, remaining-
reserve or next-H eligibility predicate has been added without
proof. In particular this is a one-use finite source class, not
a proposed full H input class.

If this thin analytic-housing implementation is adopted as the
ENTIRE operational controller architecture, P8 excludes an exact
equal-field endpoint throughout it, even when its source rows and
six A entries vary. Its complete housing remains thin and analytic
and it retains some exposed housing patch. A larger paid control
or receiving architecture then remains missing. Moving B and the
complete housing has not by itself supplied an escape certificate.

3. Executed finite curve. The first half uses t=Tσ(2λ), a_def=1;
the second holds t=T and decreases a_def to1/16. The original
reference cavity and its control collar are fixed in the ambient
bulk motion, with only the paid six-root tuning. Actual circular
tubes, endpoints and radii move. Both outer and housing walls move
in the first half. The result is the same-initial-design relative
max/end budget107/85 and7/85, on one positive h. A single finite
root-free curve is consistent with that improvement and is not
itself a refutation of first H for a larger eligible class.

The exact absent application is an independently specified broader
eligible class that permits the necessary released-wall geometry,
plus actual output qualification under the SAME complete next-use
tests and the price/reserves of the receiving controller, when one
is invoked. This includes actual output q_D,q_B and all forward
operators. Here the INITIAL feedback row was deliberately retained
only as an O(s^8) source term; it is not proved to maintain moving
exposed zero charts. Therefore it cannot be reused as an asserted
phase-controller input. A future consumer may instead use another
actual controller and its own tests. N56 does not prove that all
possible alternatives preserve the thin analytic housing, and
does not require every unrelated finite guard to leave a root-free
neighborhood. The whole broader envelope is neither excluded nor
qualified by this result. R29's first-return/class lane and R44's
deep-continuation lane are not replaced by this finite probe.

<!-- END CLASS_SCOPE.md -->

<!-- BEGIN RESULT.md -->
# N56 bounded result

AUTHOR_UNVERIFIED — actual moving-B continuation and correlated finite
source/physical recovery candidate. No fact submission or successor.

The new mechanism survives this probe. The nonrigid family
B_t=diag(1+t,1,1)B has its own actual original-plane exterior field.
A fixed-space weak inverse and the verified applicability of the
Costabel–Dauge–Nicaise factorial boundary estimate give a common
complete local continuation collar. The one INITIAL housing gap is
selected inside it before n,h; the entire affine layer fits with
positive margin. The old W is not transported as a new solution.

From the actual traces g_t, the full real three-profile source has
uniform positive Gram by continuity from the native initial rank.
The original-load optical identity holds on every actual layer.
Deleting one far grid row and increasing its neighbor yields the
complete linked law
 U_Bt-[V_t+H_λ(A_λ-ikG_λ)^-1b_λ]
   =a_def(λ)s²L_t+O_Y_plus(s³),
with ||L_t-L_0||_X≤||L_0||_X/4 and ||L_0||_X>0 fixed before n.
The passive scalar, actual third mode, real six-entry A, full Gram,
load and feedback/quadrature errors remain in the calculation.
Order-one background/outer changes cancel through the actual
Poisson identity before they are estimated.

The candidate supplies whole-interval nonzero real rows and distinct
directions by a small constant perturbation, a common protected
cavity control patch, and complete normal-ended routes. Their actual
arclengths calibrate literal circular tubes. The reference cavity
and same six controls are fixed except the actual small root. Every
I1–I6 input and exact initial affc binding of native428 is checked;
only its ONE smooth-path C0 transfer scope is used. A fixed positive
tolerance independent of h permits one joint INITIAL h_*.

For the actual original residual e0 the resulting candidate gives
 max_path e≤(107/85)e0, e_end≤(7/85)e0,
 min_path e≥(11/257)e0>0.
Every fixed geometry, area, normal, full field/inverse, root, channel,
reach, gap and regraph cost is retained in COST_LEDGER.md. These
finite costs are not automatically affordable for a next controller.
No differentiated C0 theorem or N55 tangent estimate is asserted.

This is not H first reentry or an exact pair. The entire implemented
thin analytic-housing class is root-free by its actual affine-layer
Poincaré bound and retained exposed analytic housing patch. A larger
paid controller/receiver architecture remains missing if this class
is to become an eventual root-finding architecture. The broader
permitted full-wall envelope is neither excluded nor qualified.
In particular the fixed initial feedback row does not certify
moving output conormal-zero charts or next-use phase inputs.

Route worth continuing: YES for independent whole review of this
finite correlated moving-target component; NO for treating the
thin-housing implementation alone as a complete H architecture.
Recommended next step: whole-object review of the common-collar
uniformization, linked source law, whole-interval row/route geometry,
and exact428 initial binding. Any broader first-return application
must supply its actual next-input class and receiving prices.
No automatic gate or successor is started in this bounded return.

<!-- END RESULT.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->
{
  "status": "AUTHOR_UNVERIFIED",
  "round": 56,
  "plan_id": "9ad9399cc91c26a1",
  "selection_order": [
    "original k,d,unit p,master X/Y_plus,K0/modes",
    "fixed cutoff affine direction and T_pre,epsilon_star from actual weak inverse and uniform factorial estimate",
    "INITIAL delta,housing,theta_star,continuum Gram/E/L0 and final positive T independent n/h/e",
    "one smooth motion/recovery path; finite n divisible by4, C_R s<=L0/512",
    "constant all-time real-row perturbation; initial feedback; Q and same six controls; complete normal-ended routes; actual arclengths; defining functions/extensions",
    "ONE INITIAL positive h_star meeting affc plus428 and E_plus<=s^2 L0/512; freeze thereafter"
  ],
  "physical_outer": "B_t=diag(1+t,1,1)B",
  "physical_housing": "C_t=diag(1+t,1,1)C",
  "physical_cavity": "original K0 fixed except same six real root controls T_u",
  "path": {
    "lambda": "[0,1]",
    "t": "T sigma(2lambda)",
    "a_def": "1-(15/16)sigma(2lambda-1)",
    "sigma": "eta(u)/(eta(u)+eta(1-u)), eta(u)=exp(-1/u) for u>0 and0 otherwise"
  },
  "layer": {
    "gap_to_moving_B": ">=delta",
    "gap_to_fixed_auxiliary_B": ">=3delta/4",
    "whole_layer_depth": "<=epsilon_star/8",
    "support": "inside44/k",
    "observation": "unchanged master X and Y_plus"
  },
  "source": {
    "profiles": "(Re g_t,Im g_t,cos phi), actual g_t=W_t|Gamma_t",
    "rank": "G_t^0>=g0I, G_lambda>=g0I/2 on declared interval",
    "row_count": "m=n^2 fixed",
    "third_mode": "retained; target c3=0 does not remove physical mode",
    "load": "b=4pi F(-d), unit original plane",
    "passive": "rho=-Im(c0*b)/(k||Fc0||^2)",
    "A": "real Sym3 interpolation, all six entries",
    "leading": "a_def s^2 L_t+O_Yplus(s^3)",
    "nonzero": "||L_t-L_0||X<=L0/4, L0>0 before n"
  },
  "budget": {
    "source_error": "<=S0/512",
    "physical_error": "<=S0/512",
    "total_error": "<=S0/256",
    "S0": "s^2 L0",
    "original_residual": "255S0/256<=e0<=257S0/256",
    "path_max": "107e0/85",
    "end": "7e0/85",
    "path_min": "11e0/257",
    "recovery_amplification_independent_h": true
  },
  "physical_transfer": {
    "fact_id": "428d11a65fe08077",
    "scope": "ONE supplied smooth path C0 only",
    "I1_I6": "checked P6; I6 fixed auxiliary original B, separate moving physical target B_t",
    "same_initial": "literal joint INITIAL affc tau0, all defining functions/routes/radii/moments/controls/A/root equal",
    "derivative_inference": false
  },
  "class_scope": {
    "whole_implemented_thin_class": "root-free by P8",
    "broader_envelope": "neither excluded nor qualified",
    "H_first_reentry": false,
    "output_q_zero_charts": false,
    "exact_pair": false
  },
  "costs": "COST_LEDGER.md: every fixed finite complete cost, possibly large and not next-controller affordability",
  "new_actors": 0,
  "fact_submit_count": 0,
  "mathematical_computation_count": 0,
  "automatic_successor": false
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN SOURCE_READINGS.md -->
# N56 source and exact read-scope ledger

Read/copy/hash are distinct. Native status is checked by fresh tools;
copied full proofs are not represented as whole fresh proof audits.
The new argument remains AUTHOR_UNVERIFIED, with no fact_submit.

- TASK.md was read completely at round start and archived. Its no-gate,
  one bounded probe, fixed-cavity/circular-route and no-successor
  restrictions control this packet. A later cmp confirmed unchanged.
- Own local_memory notes/events: recent continuation records were read,
  especially the full N55 terminal record. The first combined output
  was truncated; no whole-history read is claimed.
- query-memory, obtain-immediate-conclusions, search-math-results and
  direct-proving skill files were read. The applied methods were
  memory retrieval, primary-source applicability, and direct proving
  of the task's ordered discriminator. No new actors were used.
- Whole MOVING_OUTER_CONTINUATION_ADVICE.md and whole
  FIRST_H_CLASS_SCOPE_CHECK_ADVICE.md were read from the exact paths
  supplied by TASK/shared findings and archived under sources/.
  The latter was reread separately after a combined display. Both
  are ADVICE_ONLY, not accepted predecessors.
- GM7157b82b9ce050f2, GM9c877c331b603ab4 and GMde5cf51235ed5e76
  were fetched and read in full. GMdc73edd0ad5c6164 was recalled
  through its summary and the own N55 S/RESULT/local terminal record;
  no fresh whole N55 proof review is claimed. No N54/N55 argument
  is used as a correctness input. Their existing checksum manifests
  passed26 and18 entries respectively and their bytes were preserved.
- expert_guidance/GUIDANCE.md current opening1–28 was read, along
  with both do-not-cite sections (line23 and376–382); the second was
  separately reread. Historical material was not a mathematical
  premise. An earlier broad display was truncated and does not
  constitute a complete guidance-history read.
- The exact pinned PHAROS_LONG_TERM_TASK.md, named in the advice,
  lines50–180 including entire §§3–4, was read. It supplies the
  original-e, full-wall, first-reentry and class-screen requirements,
  not a mathematical theorem.

## Accepted sources

Fresh native fact_get(with_proof=true) was performed for affc, be009,
9c and428. Full returned strings are archived in sources/NATIVE_STRINGS.json;
the statement/proof files are documentary text copies. SOURCE_BINDINGS.json
compares each with the native string, allowing only an explicit final-LF
normalization if present. Search of the verified graph was done before
the new proof; no accepted moving-B target-adapted finite component
was adopted from a search summary.

| Native fact | Actual carrying reading in this round | Use |
|---|---|---|
| affc6ad13adab66d | Complete S; P1–P2 through initial feedback, local text1–245; P4 complete,304–354; interpolation formula also checked against be009 | Initial geometry/source conventions, valid θ_*, full initial feedback magnitude of order s^8, initial nonzero L_0, allowed perturbation predicates and exact τ=0 source |
| be009316fe50f7a8 | P1 opening1–100; complete P2,126–194; initial geometry/route construction194–253; passive/interpolation844–884; relevant statement definitions are reproduced in affc/428 | Fixed initial torus/collar/layer, initial rank, original load/Gram identity, original cavity and six controls, initial routes and calibration |
| 9c6765dbbdd8695f | Statement theorem/shape clause61–106; proofII.1 fixed-space formulation872–970 | Actual unchanged-load weak inverse and normal pullback mechanism; higher analytic-family estimates are proved inside P1/P2, not inferred from its C1 theorem |
| 428d11a65fe08077 | Complete statement; proofP1 actual sealed inverse/kernel discussion and input conventions; P7 and P8 plus AppendixA complete | One-path normalized C0 physical transfer, finite complete costs, exact initial binding and initial selection inequalities. P2–P6 are accepted theorem inputs, not claimed as freshly re-audited proofs |

edce6d1507222d53's native statement was also fetched as a source-
convention check; the long output is not a fresh whole proof reading.
Its results are already included in the accepted be009/428 inputs;
no independent new use of its later rigidity statements occurs.

## Exact primary analytic source

Costabel, Dauge, Nicaise: Corner Singularities and Analytic Regularity
for Linear Elliptic Systems, Part I: Smooth domains, February2010
author preliminary version. Existing project PDF/text were reused,
not re-extracted. Public original PDF URL opened:
https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf .
The public arXiv2305.19853v2 metadata page was also opened to check the
advice's parameter-holomorphy source, but that paper is NOT a proof input.
No journal-version identity or exhaustive corrigendum search is claimed.

Read in the saved primary text:
- lines3880–3988: local parametrix perturbation proof and Corollary2.2.16;
- lines4095–4145 and4350–4438: admissible boundary systems and tangent
  ellipticity/covering definitions, including Definitions2.2.20/2.2.31;
- lines4690–4760: regularity context and basic estimate(2.47);
- lines4960–5305: homogeneous nested estimates, Proposition2.6.3 and
  Proposition2.6.4;5200–5305 separately reread through the completed
  highest-normal induction after a combined display;
- lines5420–5625 separately read: Remark2.6.8 and Theorem2.7.1 with
  its complete proof, printedpp104–107.

The single Matlas query sought factorial boundary estimates with
uniform coefficient dependencies. Its three returned theorems concerned
Monge–Ampère, Lévy processes and cone-metric Schauder estimates; none
was used. The exact primary CDN source came from the mandatory advice.
P1 expands its Dirichlet admissibility, fixed analytic atlas, basic H²
absorption, coefficient moduli, complete normal derivatives, uniform
Taylor gluing and actual-field identification. This is the application
under test, not an assumed external project theorem.

No mathematical computation was performed. File assembly, byte/hash
comparison and report writing are documentary operations only.

<!-- END SOURCE_READINGS.md -->

<!-- BEGIN SOURCE_BINDINGS.json -->
{
  "utc": "2026-10-23T09:21:46.862Z",
  "status": "AUTHOR_UNVERIFIED",
  "native_facts": [
    {
      "fact_id": "affc6ad13adab66d",
      "predecessors": [
        "be009316fe50f7a8",
        "0344a2af43a272ae",
        "9c6765dbbdd8695f"
      ],
      "fields": {
        "statement": {
          "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/affc6ad13adab66d_statement.md",
          "bytes": 15786,
          "sha256": "72ade9f5a102004c020783abd9b8339eb3dc6f8ea66f00271022fa1389a09305",
          "native_utf8_sha256": "c7ec867b9a8d077aafca399e1a70177db2b4942e4468dcba1ab7f6f288cbbae6",
          "native_bytes": 15785,
          "exact": false,
          "terminal_LF_only": true
        },
        "proof": {
          "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/affc6ad13adab66d_proof.md",
          "bytes": 47196,
          "sha256": "5cfbe9d4f87c64858e016b09c99b540006d3c8953419b2c55b4f63e7f4390787",
          "native_utf8_sha256": "696f4e008f3f61faf9d0354efc7f466407a83d27451d22c34a09c1ac93604745",
          "native_bytes": 47195,
          "exact": false,
          "terminal_LF_only": true
        }
      }
    },
    {
      "fact_id": "be009316fe50f7a8",
      "predecessors": [
        "edce6d1507222d53",
        "c9b870abbc056ca4",
        "536348d713ad1b11",
        "c20a00c4648e849b"
      ],
      "fields": {
        "statement": {
          "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/be009316fe50f7a8_statement.md",
          "bytes": 7801,
          "sha256": "9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a",
          "native_utf8_sha256": "791ff7f58190835835b3c602a951c377f984f307c790a965dd636140486ae7ab",
          "native_bytes": 7800,
          "exact": false,
          "terminal_LF_only": true
        },
        "proof": {
          "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/be009316fe50f7a8_proof.md",
          "bytes": 52609,
          "sha256": "dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838",
          "native_utf8_sha256": "c41dc38dbf487d0c59717c11f0abfff3d0f1faec17aeb93086f20b8e860eaafb",
          "native_bytes": 52608,
          "exact": false,
          "terminal_LF_only": true
        }
      }
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "predecessors": [
        "2c98210dc59fde04",
        "edce6d1507222d53",
        "e069ec44db95bf21"
      ],
      "fields": {
        "statement": {
          "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/9c6765dbbdd8695f_statement.md",
          "bytes": 5280,
          "sha256": "43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b",
          "native_utf8_sha256": "44f39687e9c199b56eecbdb2678304706b8adb65e1d4d79f620116de5e52896b",
          "native_bytes": 5279,
          "exact": false,
          "terminal_LF_only": true
        },
        "proof": {
          "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/9c6765dbbdd8695f_proof.md",
          "bytes": 146675,
          "sha256": "10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07",
          "native_utf8_sha256": "97a559a42b877a5785208a902fbe93a592bc74be3041ef903f6262d15ec8ffe8",
          "native_bytes": 146674,
          "exact": false,
          "terminal_LF_only": true
        }
      }
    },
    {
      "fact_id": "428d11a65fe08077",
      "predecessors": [
        "be009316fe50f7a8",
        "affc6ad13adab66d",
        "edce6d1507222d53"
      ],
      "fields": {
        "statement": {
          "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/428d11a65fe08077_statement.md",
          "bytes": 11580,
          "sha256": "2c89e75be1b9d20f625742923f2c7d9a74fe770725f36e4e181e8a6c10e0a23c",
          "native_utf8_sha256": "7e4af8f44f67fa6e374d7387dce97b9df0ff25de1d6e8deb4007c40e1acb7959",
          "native_bytes": 11579,
          "exact": false,
          "terminal_LF_only": true
        },
        "proof": {
          "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round56_correlated_source_family/sources/428d11a65fe08077_proof.md",
          "bytes": 58204,
          "sha256": "ce89355f0ad437f3ba2627ec88039cbdfc8a954ca44523cb5f88a0e4b10ed8d6",
          "native_utf8_sha256": "084ee043b1aeb6e4eadfd6b31e90302bc275099f84cba26b79294618c96ffc09",
          "native_bytes": 58203,
          "exact": false,
          "terminal_LF_only": true
        }
      }
    }
  ],
  "known_files": [
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/TASK.md",
      "bytes": 5962,
      "sha256": "65289c4a2fc698b6f376b6f994082f7ad4b0afbdac7d4fa555c9e1a2fa007136"
    },
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub66/MOVING_OUTER_CONTINUATION_ADVICE.md",
      "bytes": 15079,
      "sha256": "4a192775dd8f3876296fb24f37df76960756142d391955376e156bb98c8996c2"
    },
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/subagents/sub66/FIRST_H_CLASS_SCOPE_CHECK_ADVICE.md",
      "bytes": 13906,
      "sha256": "1a09686a6373ade29246afeaee3063427e2458bc1582e66ec3e6b0de06976675"
    },
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/expert_guidance/GUIDANCE.md",
      "bytes": 83207,
      "sha256": "2a133165a00a1572ac32b020138777ceecf89d32e19b084e8a3d3cf8bc5b932c"
    },
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md",
      "bytes": 21561,
      "sha256": "d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5"
    },
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Costabel_Dauge_Nicaise_2010_Smooth_Domains.pdf",
      "bytes": 1683399,
      "sha256": "768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c"
    },
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/literature/papers/Costabel_Dauge_Nicaise_2010_Smooth_Domains.txt",
      "bytes": 635502,
      "sha256": "6fabd500ec077fde65bed97205d8ce69dd20e081b5bbc8f5fcdb7bf9ccd6088e"
    },
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round55_correlated_drift_probe/CHECKSUMS.sha256",
      "bytes": 2295,
      "sha256": "322064e58849b1ae92b77683bb30631a912775c61c68b45655288173782e2cd6"
    },
    {
      "path": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/workers/stage11n/results/real_residual_closure_20261022/round54_migration_source_family/CHECKSUMS.sha256",
      "bytes": 1474,
      "sha256": "5050b5a8092a68324ffa60722d7e2460194d4cd634ad927c2c120fce6bb88050"
    }
  ],
  "external_refs": [
    {
      "key": "CDN2010Smooth",
      "authors": [
        "Martin Costabel",
        "Monique Dauge",
        "Serge Nicaise"
      ],
      "title": "Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains",
      "year": 2010,
      "version": "author preliminary version, February 2010",
      "url": "https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf",
      "cited_for": "Definitions2.2.20/2.2.31, Corollary2.2.16, Proposition2.6.4, Remark2.6.8 and Theorem2.7.1(i), estimate2.68; uniform scalar Dirichlet application proved in P1"
    }
  ],
  "read_scope": "SOURCE_READINGS.md",
  "preserved_prior_manifests": {
    "N55_entries_passed": 26,
    "N54_entries_passed": 18
  }
}

<!-- END SOURCE_BINDINGS.json -->

<!-- BEGIN SELF_AUDIT.md -->
# N56 self-audit — not independent verification

Status: complete AUTHOR_UNVERIFIED finite-component candidate. No native
gate, peer verdict or automatic successor. The full target theorem and
H first reentry remain unresolved.

Checks performed in the written argument:

- Actual new-B field: solved by B_t^-1ℓ_p with unchanged original p;
  no transport of W_0 used as a solution.
- Spatial continuation: explicit analytic torus charts, scalar pure
  Dirichlet admissibility, uniform basic H² estimate, factorial normal
  derivatives, Taylor agreement and whole-collar gluing. Parameter
  holomorphy alone is not used as spatial continuation.
- Layer: whole B_t\closure C_t lies withinε_*/8 of the moving wall;
  initial δ chosen before n/h, gap≥δ, positive cavity/control margin.
- Nonaxisymmetric rank: actual full Gram continuity from t=0 with
  positive lower bound on the complete interval; no mode-zero/±1
  orthogonality assumed after t=0.
- Sources: full physical-area J_t/P_t, actual traces, complete FF4,
  original load b, full Gram, passiveρ and real Sym3 interpolation;
  actual physical third coefficient/background retained by428.
- Leading law: remove p0 and strengthen its far neighbor, retaining
  every O(s^8) perturbation/feedback term. Entire linked law is
  a_def s²L_t+O(s³) with nonzero coefficient fixed before n.
- All-time rows: n divisible by4 prevents third-coordinate zeros;
  elementary measure-zero avoidance chooses constant perturbations
  excluding positive parallelism and cavity poles for every time.
  No instantaneous distinctness is substituted for interval margins.
- Controls/routes: one common Q avoids all tracks and polar caps;
  normal-collar housing flow plus radial cavity angular flow gives
  complete normal-ended curves. The physical tubes use new Euclidean
  circular distance functions and actual lengths, with extensions
  beyond endpoints. No affine transported ellipse is substituted.
- Native428: all I1–I6 inputs checked. Its auxiliary fixed B encloses
  C_t; target U_Bt motion is separately proved/priced. Only one smooth
  path C0 error is used; no normalized derivative theorem is inferred.
- Exact initial binding: every input defining function/moment/control/
  row/route/radius/target/root matches a joint INITIAL affc τ=0 state.
  The constant perturbation is an allowed affc perturbation; the
  particular sample selection algorithm in its proof is not a premise.
- Budget arithmetic: source and physical tolerances eachS0/512 give
  totalS0/256, initial interval[255,257]S0/256, path upper321S0/256,
  endpoint upper21S0/256 and path lower11S0/256. These give107/85,
  7/85 and11/257 relative to the ORIGINAL actual e0. Y_plus uses
  exactly the same FF4 component and a larger fixed annulus.
- Costs: every fixed C^j, ambient inverse, root derivative, moment
  density, normal, area, reach, channel, gap, regraph and full-field
  cost is retained; possible h^-1 andθ_h^-1 losses are not called
  affordable future-control prices.
- Scope: the entire implemented thin analytic-housing class is
  root-free by the actual affine layer estimate; the broader envelope
  is neither excluded nor qualified. A finite guard is not equated
  with the entire allowed class. Output q-zero charts/phase eligibility
  are explicitly unproved, so H reentry is not claimed.

Review priorities: the uniform complex-parameter/local-spatial analytic
estimate and gluing; simultaneous row/route choices with literal initial
binding; and use of428's optional fixed containing B while separately
moving the physical target. These are new application arguments within
the candidate, not verified facts in their own right.

N54 and N55 were not edited. Their complete existing checksum manifests
passed in this round. Native inputs were fetched fresh; whole read
scopes and limitations are in SOURCE_READINGS.md. No protected/private
worker memory, other project, goal/model/account operation, new actor,
mathematical computation, outward message or fact submission was used.

<!-- END SELF_AUDIT.md -->
