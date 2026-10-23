# Complete proof of the entire finite correlated-to-ordinary consumer

Worker stage11r2a, R35. All new source and handoff arguments are internal.
Native predecessors are only the five named accepted facts. The essential
external factorial estimate is fully identified and applied in SP1.
N56 and N57 are internally proved author components, never predecessors.
The source text is reproduced in full, including its complete cost ledger.
Its old local P1--P8 references mean SP1--SP8 below. Its standalone
scope limitations distinguish that component from the handoff proved later.

# N56 — complete argument for the bounded finite component

All new steps of this complete source component are internal to this consumer.
Accepted inputs are affc6ad13adab66d (initial source/controller),
be009316fe50f7a8 (fixed torus, cavity, controls and source conventions),
9c6765dbbdd8695f (actual fixed-space exterior formulation), and
428d11a65fe08077 (conditional C0 transfer for one supplied smooth path).
The external analytic estimate is specified in P1. Advice and N54/N55
are method leads only. The target here is S.md, not the exact-pair goal.

## SP1. An actual moving outer solve and a common complete collar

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

## SP2. Full rank, original load, and a pre-grid nonzero defect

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

## SP3. One finite signed-grid family with whole-interval entry avoidance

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

## SP4. Correlated source defect, real symmetry and finite recovery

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

## SP5. Complete moving routes, with the reference cavity fixed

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

## SP6. The one-path428 consumer and exact initial binding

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

## SP7. Original-e amplification and recovery, with all physical terms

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

The source-stage full cost ledger reproduced below is part of this argument. It specifies the finite
wall, tube, root, moment, area, normal, inverse and regraph prices
by the explicit428 recurrences and by the outer cutoff map. Their
dependence on n,h_* is recorded and can be large. The two bodies
remain different because D_λ⊂C_t⊂⊂B_t with gap≥δ. No price
comparison for a subsequent target controller is inferred merely
from finiteness of these quantities.

## SP8. Exact thin-class screen and the limitation of this component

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
next-input tests are addressed in statement Part B and HP1--HP8 below. In particular
no output conormal-zero chart is established by the frozen initial
feedback row, so it cannot be silently used as the receiver for a
next phase-controlled correction. The candidate is the finite
moving-B source/physical component above, not an automatic successor
or a full H assertion.

## Source-stage full cost ledger (internal to the proof)

# N56 — complete finite cost and source-transfer ledger

Internal source ledger. Accepted428 supplies the finite physical
cost recurrences after P6 checks its inputs. No physical derivative
is inferred by differentiating its C0 error. All constants below
are attached to the ONE selected path, not a controller rectangle.

## Selection order and source budget

1. Fix k,d,unit p, X,Y_plus,45/k weak sphere,44/k support and the
original K0/modes. Select the cutoff affine direction, weak inverse
perturbation interval and the factorial-analytic estimates. Obtain
T_pre and ε_* before δ,n,h or a residual.
2. First select the prospective θ_* and global polynomial from the
actual B0 data as in HP1. Then select INITIAL δ≤min(ε_*/16,1/(4k)),
the housing C, continuum kernels/profiles, positive Gram and E
margins, and L0>0, including the positive pairing in HP1.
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

## HP1. Order of choices and the exact input being carried

All claims of the source component are proved inside this manuscript
in SP1--SP8 and its full cost ledger. They have not been promoted
from GM a016891bbc423749 to a fact. The accepted inputs used there
are affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f and
428d11a65fe08077 at their stated scopes. The only additional
accepted input here is ac6edaca56e3ddfa, specifically its actual
small-gap profile and complete outer forward estimates. We do not
apply its controller theorem to a state missing its q-zero tests.
Instead HP4--HP7 prove the ordinary receiver declared in B.

SP1 first produces its common collar and a preliminary parameter
interval from the original actual B_0 field. The profile and
prospective theta_* in ac6 S3--S6 depend on the same original
q_B0, its physical Poisson kernel and the fixed master norms.
Its small-gap conclusion applies for every sufficiently small
positive delta after the finite polynomial has been fixed.
Consequently impose also delta<=epsilon_*/16, delta<=1/(4k),
and all SP1 initial collar conditions, and then freeze delta.
The native phase inequalities for g_0 hold for this SAME theta_*.
The L in ac6 S2 is exactly the t=0 L of SP2: their physical area,
source node, three profiles, load, full Gram and passive derivative
are identical. Thus (H1) holds for this jointly chosen source.
No value of n,h or an actual endpoint enters this choice.

Take the fixed outer collar and forward constants from the generic
normal-height neighborhood in ac6 S7--S9. Its proof sections
5.1--5.4 concern the complete outer problem independently of D.
Increase its inverse and strong-field/conormal upper bounds by
a factor two when declaring K_B,H_B,Q_B, to retain strict margins;
the already proved response bounds remain valid. Equations (H3)
are therefore used with exactly their proven hypotheses. Set e_*
by (H4). These choices also precede n,h. The whole complete inner
inverse is not being omitted; its later value determines K_I and
the cost of an inner motion, but not this outer-only response price.

## HP2. The honest affine-to-normal chart and eta precision

Let pi be nearest-normal projection to Sigma on a fixed tubular
neighborhood. For sufficiently small |t| the map
m_t(y)=pi(F_t y), y in Sigma, is a diffeomorphism of Sigma.
Here is a quantitative justification that uses no microscopic
inner reach. On finitely many smaller coordinate disks the
derivative of m_0=I has a positive smallest singular value.
Uniform C1 closeness preserves a lower bound on these disks by
the mean-value estimate on convex coordinate subdisks. Pairs of
points outside the corresponding diagonal neighborhoods have
positive image separation at t=0; C0 closeness preserves it.
Thus m_t is globally injective and locally invertible. Its image
is both open and compact in connected Sigma, hence is Sigma.
The initial tubular distance bound ensures pi is defined everywhere.

For z in Sigma define

 b_A(t)(z)=(F_t m_t^{-1}(z)-z).nu_0(z).                 (HP2.1)

Nearest-normal projection means F_t m_t^{-1}(z)
=z+b_A(t)(z)nu_0(z) exactly. The graph is the complete boundary
of B_t, and its material side agrees by the ambient isotopy.
The analytic torus, pi and the local inverse theorem show that
b_A(t) is real analytic on Sigma. Smooth parameter/spatial
derivatives follow by differentiating m_t composed with its
inverse. The finite product/partition inverse recurrence of
ac6 proof (5.11), now for m_t, supplies constants A_j with
||b_A(t)||_Cj<=A_j |t| for each fixed j on a smaller fixed interval.
The affine cutoff map and this graph map describe the same actual
body. Their coordinate transition and inverse have all finite
costs obtained by composition of these recurrences; they agree
with the identity on the observer. No field has been transported
and relabeled as the actual new Helmholtz solution.

By SP1--SP2, t maps to L_t in Y_plus smoothly on a continuum
interval fixed before n. In particular C_L=sup||partial_t L_t||_X
is finite there. By (H3), the response variation is at most
C_mix A_6 t. All previously required strict continuum margins
hold after a sufficiently small fixed shrink. Choose a positive
T, for example the first dyadic subinterval of T_pre satisfying
all those margins and

 A_6 T<=r_B/32, C_L T<=eta ell/64,
 C_mix A_6 T<=eta v_0/64.                              (HP2.2)

Zero constants impose no restriction. Positivity of ell,v_0,eta
proves that some such T exists. This is the only final selection
of T; it remains fixed when n,h and the inner caps are selected.
The outer chart radius and every constant in (HP2.2) have already
been obtained from continuum physical problems.

The normal projection is J-equivariant, because Sigma and its
normal are J-equivariant and F_t commutes with J. Therefore m_t
is J-equivariant and b_A(t) is J-even. This fact will distinguish
an actual recipient output from all affine source targets.

## HP3. One compatible finite design and its actual residual

Apply the entire construction SP3--SP6 on the interval just fixed.
Its source error is C_R s^3 in Y_plus, with C_R independent of n,h,
including the permitted total s^8 row perturbations and the
initial fixed feedback row. Choose one n divisible by four large
enough for every original source condition and the two n
inequalities in (H6). Then choose the constant all-time row
perturbations, feedback, protected Q, six original controls and
the complete moving centerlines as in SP3--SP5. Their finite
geometric constants may depend on n and do not enter (HP2.2).

One extra geometric marking is useful for the effective-class test.
The top housing circle has labels theta=pi/2 and arbitrary phi,
with physical x3=a-delta for every t. The outer mouth labels are
a finite fixed list of (theta_i,phi_j) plus (theta_*,0). Choose a
phi_top distinct from the finitely many labels on this circle.
The compact trajectory F_t Y(pi/2,phi_top) has positive distance
from all mouth trajectories, by the injectivity of each F_t and
the positive least singular value on the whole interval. A small
closed surface disk about this trajectory remains separated.
The routes have no other housing contact. Require the complete
aperture caps and the h^2 rounding neighborhoods to miss that
disk. This is an eventual small-h condition for the fixed finite
data, not a displacement of any row, source or cavity.

Next choose one positive h_* satisfying every original affc
initial threshold, every accepted428 condition, this exposure
condition, and E_plus(h_*)<=S0 eta/2048. The right side is fixed
and positive BEFORE h. The qualitative normalized convergence
of accepted428 suffices on its ONE supplied smooth path.
No derivative of that convergence is used. All choices are
made once, before qualification; there is no later replacement
of an already qualified R30 or N56 instance.

The exact initial binding in SP6 identifies D_0 literally with
the selected affc tau=0 initial material. All real rows, endpoints,
routes, true arclengths, literal circle radii, defining functions,
extensions, smoothing, moments, six controls and small root agree.
At lambda=1, D_1 is the actual physical output of this SAME N56
formula. No receiving-state modification has yet taken place.
Its actual third coefficient, full complementary field, all
Gram entries, original load and all six root equations are still
in accepted428's physical error (S6), evaluated at the same roots.

For alpha=a_def(lambda), t=t(lambda), write

 R_lambda=alpha s^2 Obs L_t+epsilon_lambda,
 ||epsilon_lambda||_Yplus<=S0 eta/1024.                 (HP3.1)

Since alpha>=1/16, (H5) implies

 ||R_lambda-alpha s^2 L||_X<=alpha S0 eta/32,
 ||V[b_A(t)]-V_0||_X<=eta v_0/32.                      (HP3.2)

The second estimate deliberately weakens its /64 bound. To check
the angle without a relative-smallness omission, normalize the
first vector by alpha S0 and the second by v_0. The original
unit vectors have real pairing eta. The two errors have norms
at most eta/32. Their pairing is at least
eta-eta/16-eta^2/1024>=959eta/1024, and their product of norms
is at most (33/32)^2=1089/1024. Thus

 theta_lambda>=959eta/1089>7eta/8.                     (HP3.3)

This comparison uses the actual V[b_A(t)], including the new
q_Bt and new exterior operator. It does not use V_0 at the output.
Also

 0<(31/32)alpha S0<=e_lambda
          <=(33/32)alpha S0<=33e_*/256<e_*/4.          (HP3.4)

The stronger choices imply the weaker hypotheses of SP7
(total error <=S0/256 and ||L_t-L_0||<=ell/4).
Consequently its original-e bounds 107/85,7/85,11/257 remain
valid without changing their reference e_0. The entire first
half movement T and second half source recovery are included.

## HP4. A priori inner caps and the independent ordinary class

At this fixed h_* the source cost ledger and accepted428 give
complete ambient maps Xi_lambda from D_ref=D_0, their inverse
and derivative bounds B_j, complete reach >=r_s, and
M_full=C_data[1+2/(k g_* theta_h*^2)]. These are quantitative
upper bounds from the supplied finite family and positive h,
not success criteria involving its residual. They can be
declared before checking any C_ord test.

For completeness, let P_Xi u=u composed with Xi map the complete
physical H1 space to the D_ref H1 space. If both first derivatives
are bounded by B_1>=1, change of variables gives

 ||P_Xi u||_H1^2 <= B_1^3 ||u||_L2^2+B_1^5 ||grad u||_L2^2
                   <= B_1^6 ||u||_H1^2.

The identical estimate holds for P_Xi^{-1}. If A_phys is the
complete physical weak operator, its fixed-reference form is
A_ref=(P_Xi^{-1})^* A_phys P_Xi^{-1}; the star here is the
induced dual/antidual map, with the same operator norm. Consequently
A_ref^{-1}=P_Xi A_phys^{-1} P_Xi^*, whose norm is at most
B_1^6 M_full=K_s. This explicitly includes the load-space factor
as well as the field-space factor. Before fixing the caps, enlarge
B_j to dominate the SUM of map and inverse displacement norms and
all needed chart-equivalence constants. No residual or output angle
is involved in this enlargement.
The source complete inverse is <=K_s=K_I/4. No complement-only
inverse or sealed-housing inverse has replaced this full bound.

Choose compact core arcs in the actual fluid channels of D_ref,
including short extensions into their endpoint fluid. They
are disjoint from its closed material and have positive
clearance c_ref. Their transported marks are Xi_lambda of these
arcs. Bi-Lipschitz distortion gives clearance >=c_ref/B_1=c_s.
Thus the ordinary channel predicate has a concrete physical
meaning even after the source's literal circular representation
is no longer used. It guarantees a positive fluid neighborhood
of every marked core. Source actual radius and reach bounds
remain available separately. There are finitely many channels,
with no later addition.

Here are the actual complete field/conormal caps. Put
Omega_ref=B_(45/k) minus closure D_ref and use the entire
zero-inner-trace H1 space on that domain. For an independent
Psi=Psi_D define F=D Psi, j=det F, A=j F^{-1}F^{-T}.
The pulled form is

 A_Psi(u,v)=integral_Omega_ref
       (A grad u.grad conjugate(v)-k^2 j u conjugate(v))
           -<Lambda_45 Tr u,Tr v>.                    (HP4.1)

The plane load ell_p is unchanged since Psi is identity near
the sphere. On the C6 map/inverse cap G_6, these coefficients
have finite W^{3,infinity} bounds and a positive ellipticity
lower bound depending only on G_6 and the fixed reference
charts. Their bounds are obtained from the derivatives of
det F and F^{-1}, using the product and inverse recurrences.
On the fixed nested complete fluid collars, the homogeneous
Dirichlet estimate of native 9c Part II gives

 ||u||_H4(W_D)<=C_reg(G_6)||u||_H1(Omega_ref).

This applies also to a full forced difference equation with
the additional H2 norm of its right side. It follows either
by the local estimate in that fact or its displayed
tangential-difference-quotient and highest-normal-derivative
proof; all atlas, separation and coefficient constants are
fixed. To make the extension from a small map ball to this
bounded map cap explicit, ||F||,||F^{-1}||<=1+G_6 and positive
det F give A>= (1+G_6)^{-5}I. Its W3,infinity coefficient
bound is a finite product-rule expression in 1+G_6. In a
flattened fixed collar, cutoff tangential difference quotients
in the Dirichlet energy identity control every second derivative
with a tangential index by the L2 forcing and H1 norm. Solving
the equation for the pure second normal derivative uses the
positive normal coefficient. Apply the same difference-quotient
argument twice more on nested collars; the commutator terms
use coefficient derivatives through order three, and recovering
the derivatives with two or more normal indices uses that same
normal coefficient. This gives the displayed H4 estimate with
only those uniform constants. It does not infer a large-map
inverse from 9c's small-map theorem: the FULL inverse is an
independent actual test and was proved for the source family.
In particular the inverse test <K_I bounds the actual
total-field norm by C_reg K_I||ell_p||. Define H_I to be twice
this bound, increased by one if it vanishes.

Because u=U_D composed with Psi vanishes on the complete
reference wall, its tangential derivatives there are zero.
With a_Psi=|F^{-T}nu_ref| one has exactly

 q_D composed with Psi=a_Psi partial_nu_ref u,
 dS_D composed with Psi=j a_Psi dS_ref.                (HP4.2)

Trace H4 to H^{5/2} for the first normal derivative and the
two-dimensional embedding H^{5/2} into C1 bound this conormal
by C_norm(G_6) C_reg K_I||ell_p||. Define Q_I to be twice
that bound, increased by one. These constants are finite
recipes, not assumptions about a favorable q_D. No division
by q_D, no zero stability and no source parametrization is
used. For every fixed higher order, the same coefficient
and elliptic recurrence gives a finite bound from the
corresponding map derivatives. We impose no infinitely
many extra smallness restrictions on h.

This proves every inner predicate with strict slack along the
source curve: its maps have norms <=B_6=G_6/4, its inverse
<=K_I/4, reach >=r_s, core clearance >=c_s, and its field
and conormal bounds are at most half their caps. The class
uses these same constants for arbitrary independent maps
passing the tests, not just for source maps. Actual field
tests are allowed to reject other inputs; no future success
appears among them.

For the outer tests, ||b_A(t)||_C6<=r_B/32 and the common
forward neighborhood proves the complete inverse and strong
field bounds, with the enlarged caps just declared. The
norm of V stays strictly between v_- and v_+. All source
bodies lie inside 41/k and have gap >=delta. Equations
(HP3.3)--(HP3.4) prove the residual and angle tests.
The geometry reserves have, for example,

 ||b_A||_C6+2e F_6^+/v_-<r_B/32+r_B/128<r_B/2,
 gap-2e F_0^+/v_->delta-delta/128>delta/2.

Both response reserves are <=1/256<1/16.
Thus EVERY source state, including its exact endpoint, passes
the predeclared C_ord tests. None of these tests requires a
source-state membership or an output conormal-zero chart.

## HP5. Complete ordinary control and first actual return

For an arbitrary C_ord input set v=||V||, theta=(R,V)_R/(ev),
a=tau theta e/v. Then 0<a<=tau e/v_-. Its reserve tests imply
that the whole segment b_o+uaf lies in the common outer
neighborhood and remains separated from fixed D by >delta/2.
In particular (H3) applies on the entire actual segment.
Write N_u=R(u)-R+uaV. Then

 ||N_u||<=M u^2 a^2<=u^2 tau theta^2 e/16.

The exact linear norm and both nonlinear error terms give

 ||R(u)||^2
 <=e^2-u tau theta^2 e^2
       [2-u tau-u/8-u^3 tau theta^2/256]
 <=e^2-u tau theta^2 e^2.                             (HP5.1)

The bracket is greater than one for 0<=u<=1,
tau=1/4 and 0<theta<=1. This proves the whole-path
maximum e and the fixed q in (H9). The final residual
is bounded below by

 e-av-Ma^2>=(3/4-1/64)e=47e/64>0.                    (HP5.2)

Now take the ACTUAL receiving input (D_1,B_T). By HP4,
e<e_*/4, ||b_o||_C6<=r_B/32, gap>=delta, and
theta>=7eta/8. The output height obeys
||b_o+af||_C6<r_B/32+r_B/1024<r_B/4, and the
gap is >delta-delta/1024>15delta/16. Its next-use
geometry reserves hold since

 ||b_o+af||_C6+2e_+ F_6^+/v_-
       <=r_B/32+(tau+2)e F_6^+/v_-<r_B/2,
 gap_+-2e_+ F_0^+/v_-
       >=delta-(tau+2)e F_0^+/v_->delta/2.

The inner body and every inner field/operator/mark are
literally unchanged; all six physical endpoint roots stay
the same. Their forward problem does not contain B as a
boundary, so moving B creates no inner retuning or drift.
Outer strong bounds follow from the common actual
neighborhood; e_+<=e and (HP5.2) give the residual cap,
positivity and both response reserves.

To pay the new angle let DeltaV=V[b_o+af]-V[b_o],
N=R_+-R+aV, and A=(R,V)_R. Then

 (R_+,V_+)_R=(1-tau)A+(R-aV,DeltaV)_R+(N,V+DeltaV)_R.

The first error divided by A is at most
L_resp tau e/v^2<1/16. Since ||V_+||/v<=17/16,
the second error divided by A is at most
(M tau e/v^2) tau theta(17/16)<17/1024<1/16.
Hence (R_+,V_+)_R>=(5/8)A. Using e_+<=e,

 theta_+>=10theta/17>=35eta/68>eta/2>mu.               (HP5.3)

This is the new actual q_B, area, normal profile, solver
and residual, as required by (H2)--(H3). Thus every
defining C_ord test holds again, with the SAME constants.
No generic all-input invariance is deduced. In particular
the next call is available at this output, but another
return after that call is not part of this theorem.

Concatenating this receiver step after the already paid
source path gives (H10) directly. The comparison reference
is the original e_0, not the smaller residual redefined
after some uncharged preparation. No change to n,h_*,
the old source endpoint, or the frozen affine T occurs.

## HP6. Complete costs on the concatenated path

The full source ledger reproduced above is part of this
proof. In particular it includes the actual B_t solve,
all rounded mouth and radius velocities, actual length
changes, moving moments, six root derivatives, complete
inverse, physical area and normal, ambient/inverse
composition and finite regraphs. It is not replaced by
an outer-only ledger on that first part of the path.

For the receiver path the actual complete operator on
the fixed pair space is A_D1 plus A_B[b_o+uaf].
The perturbation is 0 plus Delta A_B. Its inverse norm
is at most max(K_I,K_B), with the declared geometric
pullback factors when coordinates change. The outer
inverse perturbation and its two derivatives are the
ones in ac6 proof (5.2)--(5.6):

 u'_B=-A_B^{-1}A'_B u_B,
 u''_B=2A_B^{-1}A'_B A_B^{-1}A'_B u_B
                               -A_B^{-1}A''_B u_B.

The derivative of Obs U_B is exactly
-Obs E_B(q_B f[b_o]), by differentiating its complete
zero trace in Eulerian variables. Surface area uses
det(D Phi^B)|D Phi^B^{-T}nu_0|, and scalar conormal
uses |D Phi^B^{-T}nu_0| partial_nu0(U_B composed
with Phi^B). Their different roles are not conflated.
The unchanged sphere load and complete spherical
DtN retain every Hankel and FF4 mode.

For each fixed j, differentiating (H2) and its inverse
gives receiver ambient and inverse path lengths
<=C_B,j |a|, where C_B,j is a finite product/partition
expression in the fixed collar, f through order j+6,
and b_A(T) through the required orders. The inverse
recurrence differentiates Phi composed with Phi^{-1}=I;
its highest derivative is solved by the uniformly
invertible first derivative. Applying the same
recurrence to normals, area and nearest-normal
regraph projections gives their <=C_B,j |a| bounds.
Local elliptic estimates applied to the difference
equation give complete pulled field/conormal costs
<=C'_B,j |a|. The source endpoint b_A(T) has its
pre-n,h bounds from HP2, so these receiver constants
can all be fixed before n,h, separately for every j.
The inner contribution on this segment is exactly zero,
although its full inverse remains in the pair norm.

Use Xi_lambda as the inner reference map throughout
the source and Xi_1 thereafter. For the outer map
use (H2) with b_A(t(lambda)) in the source and
b_A(T)+uaf thereafter. The SP1 affine cutoff can
instead be used on the first segment; the transition
between these two representations is the priced
composition in HP2. If C_src,j denotes the source
ledger bound, a bound for the concatenated maps is
a finite product-rule polynomial in
C_src,i, A_i and C_B,i|a| for i<=j. Cumulative
normal/path costs add after those coordinate factors
are applied. The finite source regraph count plus
the complete outer chart transition and its local
regraphs suffices. It introduces no new physical
motion or source error.

The source gap is >=delta, the receiver gap is
>15delta/16, and its inner body stays fixed. Thus
the positive source radii and reach stay unchanged
on the receiver segment. Outer reach is >=r_out.
All support and observer clearances are fixed;
no new inward continuation is used by the receiver.
All material, complete-boundary and exterior
connectedness properties follow from the complete
ambient diffeomorphisms. Strict nesting gives
physical distinction at every point of the path.

## HP7. Real full-wall freedoms, with their actual inner price

Fix the receiving state or its first output. Write
E=D_1 and keep its actual outer B fixed for this
paragraph. All C_ord inequalities at this state
have strict margins, by HP4--HP5 and the doubled
strong-field caps. Take a two-sided collar of the
ENTIRE partial E of width
rho_E<min(r_s/8,delta/128,1/(4k)), inside 44/k.
For any prescribed smooth real normal velocity w
on partial E extend it by

 H_w(y+r nu_E(y))=chi_E(r)w(y)nu_E(y),
 Xi^w_z=I+z H_w, T_j(w)=||H_w||_Cj.                  (HP7.1)

The real parameter z is unrelated to h. For
z T_1<1/4 this is a global diffeomorphism, with
all inverse derivatives controlled by the same
partition recurrence. Its physical normal velocity
at z=0 is precisely w everywhere, including the
cavity and mouth walls.

The two complete ordinary derivatives have the exact signs
DR[w,g]=Obs E_D(q_D w)-Obs E_B(q_B g). Indeed differentiating
U_E=0 on the moving entire wall makes the Eulerian field
derivative have trace -q_E times its real normal speed.
It solves the homogeneous Helmholtz equation on the complete
own exterior and is outgoing; uniqueness identifies it with
-E_E(q_E times speed). Subtracting the two actual total
fields gives the displayed derivative. All normals,
conormals and physical-area operators are current ones.

Use the FULL actual E inverse M_E<=M_full at z=0 in its
physical H1 space. Let A_E(z) be the new physical weak form pulled
back by Xi^w_z to that fixed E space; its load is unchanged. Matrix
coefficient differences give ||A_E(z)-A_E(0)||<=c_E |z| T_1.
For M_E c_E |z| T_1<1/4, this FIXED-E inverse is at most
(4/3)M_E. If a physical-space bound at the new body is needed,
include the two H1 composition factors for Xi^w_z; these are finite
and tend to one as z tends to zero. In the fixed E coordinates,

 ||Obs(U_Xi^w_z E-U_E)||_Yplus
 <=C_Efor z,
 C_Efor=(4/3)C_Eobs M_E^2 c_E T_1||ell_p,E||.          (HP7.2)

The receiver inverse test lives on D_ref, so we also pay its
coordinate price explicitly. Let P_1 u=u composed with Xi_1.
The new D_ref operator is
A_ref(z)=(P_1^{-1})^* A_E(z) P_1^{-1}; its coefficient
difference is <=B_1^6 c_E |z| T_1. Its base inverse is <=K_s.
Impose the additional positive tolerance
 K_s B_1^6 c_E |z| T_1<1/4.
Then ||A_ref(z)^{-1}||<=(4/3)K_s<K_I. This is a fixed-reference
resolvent calculation, so no unpriced change of inverse norm is
hidden in the optional branch. The field/conormal comparisons
below are finally composed with Xi_1; include its fixed C6 and
higher-order composition factors in their constants.

For the H4 difference, apply the complete collar
estimate to
L_z(u_z-u_0)=-(L_z-L_0)u_0. Its H2 forcing norm
is bounded by C_E z T_6||u_0||_H4, including all
Leibniz terms. Together with the preceding H1
bound and (HP4.2), this gives finite constants
C_E4,C_Eq with pulled H4 and C1 conormal changes
<=C_E4 z T_6, C_Eq z T_6. The constants include
the full M_E, actual collars, coefficient and
normal factors. This is not an exposed-local
inverse and does not use source conormal zeros.
Each fixed higher derivative has the analogous
finite elliptic/product recurrence and a factor z.

There is also a constructive geometric tolerance, now with its
target radius explicit. The complete normal map
 N_0(y,r)=y+r nu_E(y)
is an embedding on the compact cylinder partial E times
[-3r_s/4,3r_s/4], since reach(partial E)>=r_s. In a finite nested atlas
its differential has a positive least singular value sigma_geo.
Shrink the local coordinate disks so the derivative variation
there is <=sigma_geo/4. On the complement of these diagonal
neighborhoods, distinct parameter pairs have positive image
separation d_geo by compactness and injectivity. For
 N_z(y,r)=Xi^w_z(y)+r nu_(Xi^w_z E)(Xi^w_z(y)),
the exact normal formula gives C1 differences bounded by
C_N |z| T_2 on this cylinder, and C0 differences by the same
finite bound. Choose |z| so these are respectively smaller than
sigma_geo/8 and d_geo/4. On each smaller convex coordinate disk,
comparison with the fixed center differential proves injectivity
by the mean-value integral; off the diagonal use d_geo. Thus N_z
is an embedding on the whole cylinder. Every point at distance
<3r_s/4 from the compact new wall has a minimizing footpoint and
is represented by its normal, so this injectivity proves
reach(partial(Xi^w_z E))>=3r_s/4>r_s/2.

The transported core arcs have clearance at least
(1-|z|T_1)c_s>3c_s/4 when |z|T_1<1/4. The elementary inequality
|Xi^w_z(x)-Xi^w_z(y)|>=(1-|z|T_1)|x-y| proves it against
EVERY material point. The finite composition/inverse recurrences
for Xi^w_z composed with Xi_1 bound the change of the SUM of
reference C6 displacement norms by C_map |z|, with C_map finite
and depending on the fixed full Xi_1. Requiring this change below
half its G_6 margin retains that test. These bounds concern the
complete normal bundle and all marked channels.
All normal, area, map/inverse and regraph costs
are <=C_E,j z for each fixed j, using (HP7.1)
and the exact normal/area formulas (HP4.2).

Choose z_bar>0 as half the minimum of the finite
positive upper tolerances just described and the
following additional tests:

 z_bar<delta/128, z_bar T_0<delta/128,
 K_s B_1^6 c_E z_bar T_1<1/4,
 C_Efor z_bar<mu e/16,
 every class field/operator/map/reserve variation
       <one half its already proved strict slack.    (HP7.3)

The last tests have finite Lipschitz constants:
inverse differences follow from the resolvent
identity; coefficient/H4/q changes were just
bounded; geometry follows from the Fermi estimates;
and residual, norm and reserve changes follow from
(HP7.2). They are inequalities for an explicitly
priced local forward problem, not a desired
affordable correction hidden as a hypothesis.
All tolerances are positive at the fixed n,h_*.

Since the outer body is fixed, V is unchanged.
The residual perturbation is at most mu e/16.
The base angle is at least eta/2=4mu, so the
new angle is at least

 (4mu-mu/16)/(1+mu/16)>mu.

The base is a receiving state or its first output, where e<e_*/4.
The residual therefore lies between (1-mu/16)e and
(1+mu/16)e<e_*; all other C_ord tests are
preserved by (HP7.3). Its path maximum is
<=(1+mu/16)e. Thus this is a paid available
inner motion. Its size may be very small and
depends on the fixed full inverse; this does
not shrink the previously executed affine T.

Take w=1 on the ENTIRE inner wall. The marked
top patch from HP3 is exactly the housing wall
with normal e3 at its center, since cavity
control is supported away from it. For any
0<z<=z_bar its normal image has center height
a-delta+z, with material on the inner side.
Local graph coordinates therefore give material
points with x3>a-delta. Every affine housing
C_t, 0<=t<=T, has x3<a-delta. The deformed
material is not contained in ANY of them.
This is an actual eligible release, not a
formal coordinate direction. It is not a
macroscopic escape from every possible
nonzero-field region.

For completeness, the outer freedom is also
full. A prescribed smooth real physical normal
velocity g on partial B[b_o] is represented
at its starting state by a reference height
direction
g composed with Phi^B divided by nu_0.nu[b_o].
The denominator has the positive chart bound
already proved. The complete matrix inverse
and mixed-direction formulas of ac6 section
5.2 give its finite local price. Together with
the strict class margins, a sufficiently small
positive interval stays in C_ord. For any
specified simultaneous inner and outer
velocities the two complete forward prices
add and the gap reserve is decreased by
the sum of displacements. This proves the
claimed full ordinary freedoms without
pretending that they all correct arbitrary
targets or share the outer-only price.

## HP8. The source class is actually left, and renewal is still open

The first recipient output has normal height
b_A(T)+a_R f, where a_R>0 by HP3. Its odd
part under J is a_R f, which is not zero.
Every affine B_t has J-even normal height.
Uniqueness of the normal graph therefore
precludes equality to any affine B_t in
the source implementation. If it retained
an open patch of B_T, equality of the two
graph heights would make f vanish on an
open set. A nonzero trigonometric polynomial
cannot do so: its real analytic Taylor
series and overlapping connected torus
charts would force it to vanish everywhere.
The optional full-inner branch in HP7
independently leaves every C_t containment.

These observations concern actual eligible
states and actual paid controls. They do not
assert that the full ordinary class avoids
every other exact-endpoint exclusion. Nor
does the finite transfer allowance in HP3
become an estimate relative to arbitrarily
small later residuals. At fixed n,h_* its
absolute O(s^3)+E_plus(h_*) allowance is
unchanged. After further updates the new
target need not keep the original angle.

The first unpaid estimate toward renewal
is control of the WHOLE evolving finite-h
physical residual by actual real full-wall
responses at a relative gain and cost that
remain useful along the trajectory, with
summable full geometry and positive channels.
Neither (H9) for eligible inputs nor first
return proves that estimate. This packet
resolves only the requested finite
correlated-to-ordinary receiving interface,
at this finite scope; it does not claim
renewed iteration or an exact CB pair.
