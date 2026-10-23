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
2010, paper_id CDN2010Smooth, Theorem2.7.1(i), estimate(2.68),
gives factorial local Sobolev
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
Explicitly, after the one shrink there are a fixed compact pulled
collar K containing the whole closed housing layer and a parameter
margin rho_par>0 such that, for all finite j,m,
  sup_(t in [0,T]) ||partial_t^j(W_t composed with F_t)||_Cm(K)
       <=C_m j! rho_par^(-j).
Here K and rho_par are independent of j,m; C_m may depend on m.
The uniformly factorial spatial jets on the larger complex parameter
disk give this by Cauchy after gluing. This bound is used only for
finite-order source/route calculus, never to differentiate the
normalized physical C0 transfer.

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

