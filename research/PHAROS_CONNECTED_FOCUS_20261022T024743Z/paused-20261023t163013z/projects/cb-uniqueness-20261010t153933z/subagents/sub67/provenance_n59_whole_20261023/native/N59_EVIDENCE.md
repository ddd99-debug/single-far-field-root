# N59 complete bounded mixed-transport packet

execution_backend: PHAROS. AUTHOR_UNVERIFIED / BOUNDED_PARTIAL_RESULT.
No fact_submit or automatic successor. Plan GM42a9629c5bbaa433.
Exact fixed-positive-h formulas/prices are derived; residual-relative renewal is unproved.

===== BEGIN S.md =====

# N59 — mixed physical source transport at the literal N58 states

execution_backend: PHAROS. AUTHOR_UNVERIFIED. One bounded research packet.
No fact_submit is authorized or made. The result below is a finite-positive-h
transport and cost proposition, followed by a precise unresolved relative
estimate. It is not an h-uniform differentiated transmission theorem.

## 1. Physics, input status, and the two different motions

Fix k>0, d in S² and p(x)=exp(ik d·x), with coefficient one. A legal CB
material is a nonempty bounded path-connected open subset of R³ whose
complete boundary is compact, connected, smoothly embedded and one-sided,
and whose own exterior is connected. Its actual total field U_E=p+s_E
has zero complete wall trace and outgoing scattered field. Material normals
point into the fluid. FF4 is the coefficient in
s_E(rω)=exp(ikr)FF4_E(ω)/(4πr)+O(r^-2).

Keep the SAME observers

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 Y+=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C).

The sphere component is the complete complex FF4, with ordinary area 4π;
the volume norm counts each multiindex of order at most two once. All
geometry/motion is inside |x|<44/k; the full outgoing weak sphere is 45/k.
Obs means these fixed observations of an outgoing field. Matrix norms are
Euclidean operator norms unless Frobenius norm is expressly indicated.

The input is the LITERAL finite N58 data, frozen in sources/N58_S.frozen.md
and sources/N58_P.frozen.md, originating in AUTHOR GM dbc4ce94a3ff8ca4.
That author finding is not a mathematical predecessor. The structural
input checks used here are listed in P1; the N58 residual factors,
qualification and first-return claim are not assumed as verified theorems.
Equivalently the proposition applies to any supplied data passing those
checks, and in particular to the literal N58 formulas when its stipulated
selections hold. Accepted428 supplies only its one-path conclusions on
such data, not any derivative in the new parameter.

Write λ in [0,1] for the N58 source path, t(λ)=Tσ(2λ), and
α_def(λ)=1-(15/16)σ(2λ-1). Here σ is the fixed smooth step in N58.
Its cavity K0=B_(z1/k)(x0), x0=(32/k)e1, its three real normalized modes
φ_j, its six real cavity maps T_u, its m=n² real rows R_p(λ), its exact
routes γ_p(λ), and its fixed n and positive h=h_* are NOT reselected.
Here e3=d, z1 is the first positive zero of
j1(z)=(sin z-z cos z)/z², and
φ_j(x0+rω)=N j1(kr)sqrt(3/(4π))ω_j, with N chosen for
L²(K0) orthonormality and each φ_j extended by zero.
Put R=z1/k and Y(ω)=sqrt(3/(4π))ω. The six controls are
T_u(x0+rω)=x0+[r+Rχ_rad(r)χ_Q(ω)Σ_l u_l Y(ω)^t T_lY(ω)]ω,
extended by identity; (T_l) is the fixed Frobenius-orthonormal
basis of real symmetric 3-by-3 matrices and χ_Q,χ_rad are the
original protected patch and radial cutoffs. Their supports
are part of the frozen data. The moments are ∫K0 φ_j v.
The housing C_λ has embedding Y_λ=diag(1+t(λ),1,1)Y_C. Every normal-ended
route has its actual dimensionless length ℓ_p(λ). The outer body is B_t.
The original housing Y_C is the torus of major radius 32/k and minor
radius 8/k-δ. All feedback rows, perturbations and strengths are exactly
those of N58. In particular the existing horizontal feedback row is frozen.

Let Σ=∂B_0, ν0 its material normal, and f the one real polynomial profile
selected by N58 from native ac6edaca56e3ddfa. Its outer chart is

 Φ^B[b](y+rν0(y))=y+rν0(y)+χ_B(r)b(y)ν0(y).

Let b_A(t) be the exact normal height of B_t in that chart, obtained by
nearest-normal projection, not the affine displacement dotted with ν0.
At the receiving endpoint let a_R be the N58 ordinary step size, defined
from its actual residual and actual response. Append its literal segment

 D=D_1,  B=Φ^B[b_A(T)+v a_R f](B_0),  0≤v≤1.             (S1)

In particular the last base pair is (D_1,B_+), with
B_+=Φ^B[b_A(T)+a_R f](B_0). It is never replaced by an affine B_t.
The theorem applies uniformly on the original λ interval and on (S1).
If one parameter interval is convenient, concatenate with smooth flat
reparametrizations; call this complete base parameter τ in I. On the
appended segment C_τ, R_p(τ), γ_p(τ), A_τ and D_τ are the endpoint data,
held exactly fixed. Let b_τ denote the corresponding actual outer height.

There are two different a motions, and their distinction is essential.

* The independent ordinary ray has B_(τ,a)=Φ^B[b_τ+a f](B_0), D fixed.
  Its inner source, complementary field and all six roots are constant in
  a. Thus ∂a U_D=0 and
  ∂a Obs(U_B-U_D)=-Obs E_B(q_B f_B). All quantities here are current.
* For a NONTRIVIAL source transport, this packet specifies an additional
  correlated lift of that ordinary profile. Its outer body is the same
  B_(τ,a), but the housing and every channel also change as follows.
  This lift is an available new physical family, not a description of the
  already executed ray (S1). Its value at a=0 is exactly each literal base
  state, including the nonaffine last state.

## 2. The specified correlated lift, at the old n and h

Pull f to the housing through the original torus angular labels:
f_C(θ,φ)=f(Y_B0(θ,φ)). Set

 Y_(τ,a)(θ,φ)=Y_τ(θ,φ)+a f_C(θ,φ)ν_Cτ(Y_τ(θ,φ)).        (S2)

Use the normal-collar isotopy in P2 to carry the existing centerlines to
normal-ended routes for this housing, equal to the identity near K0 and
the six tuning supports. It is exactly identity when a=0. Retain the
same REAL rows R_p(τ,a)=R_p(τ). Thus entry directions are fixed in a;
their original τ dependence is retained. This is a definite row law,
not a claim that old rows track the new outer target trace.

Let ℓ_p(τ,a) be the actual new dimensionless route length. Keep the same
cell constant γ_cell and disk exponent μ from native428. Define
μ² as the lowest Dirichlet eigenvalue of the unit disk, ψ1 its
positive normalized eigenfunction, D0 the full square-root
Dirichlet Laplacian there, and Λ_half the half-space DtN of
the zero-extended disk trace in its energy space. With
q0=Nk j1'(z1), the constant is
γ_cell=-2μ q0〈(D0+Λ_half)^-1 1,ψ1〉²/k³>0.
Use the complete trace energy space and real bilinear pairing
of native428; no transverse mode truncation is made. Define

 β_p=μ^-1 log(|R_p|/[γ_cell sqrt(3/(4π))ℓ_p³]),
 r_p=ℓ_p h(1+hβ_p),       ϑ=h³ exp(-μ/h).                (S3)

The scalar r_p is dimensionless; the physical radius is r_p/k.
Rebuild LITERAL circular distance tubes and the original smoothed minimum
at width h²/100, with the original extensions at a=0. Apply T_u afterward.
Neither an ambiently stretched tube nor a different rounding is used.

For the moving sealed housing let V=U_C, P_y its complete physical-area
Poisson column, and put

 H=Σ_p P_(C,y_p) R_p^t,   F=H^infinity,
 G=F*F, b=4πF(-d), c0=(1,i,0)^t,
 ρ=-Im(c0*b)/(k||Fc0||²), c=ρ c0.                       (S4)

Here infinity means ordinary far field, FF4/(4π). Recompute the FULL real
symmetric A from P3, so (A-ikG)c=b. Positivity of ρ and of G persists on
the small a interval constructed below. This does not remove the third
equation, any off-diagonal Gram entry, or the actual physical third
coefficient. There is no new feedback solve or new free complex load.

For the complete three-moment lifts w_j and complementary field v_h on
this untuned material, use the SAME six real root equations

 Re Z(τ,a,u(τ,a))=ϑ² A(τ,a).                            (S5)

P2–P5 construct a positive a_h and a single root branch on I×[-a_h,a_h]
at the already frozen h. Its value at a=0 is the old root, by the identical
equation and local uniqueness. The construction gives explicit sufficient
inequalities for a_h; it does not assert that a prescribed macroscopic
ordinary step fits it. Each body remains legal, all physical branches
remain present, and all geometric margins remain positive.

The full normalized physical source is

 Hhat=ϑ^-1 w^phys on G_C, Fhat=Hhat^infinity,
 Ghat=Fhat*Fhat, bhat=4πFhat(-d), Mhat=A-ikGhat,
 chat=Mhat^-1 bhat,    S_h=v_h^phys+Hhat chat=U_D.        (S6)

Only outgoing differences/derivatives of S_h are observed. The coefficient
vector chat has three actual entries. The volume forcing of v_h and all
three lifts cancels exactly in S_h, including after mixed differentiation.

## 3. Exact root and source derivatives, with a uniform paid price

Subscripts a and τ below are TOTAL derivatives on the root unless a
partial derivative at fixed u is explicitly written. At fixed h the
normalization ϑ is constant. With J=D_u Re Z at the actual root,

 u_a=J^-1[ϑ² A_a-Re(∂a Z)],
 u_τa=J^-1[ϑ² A_τa-Re(∂τa Z+∂τu Z[u_a]
                     +∂au Z[u_τ]+∂uu Z[u_τ,u_a])].     (S7)

All six equations are used. Moving moments are differentiated in P4;
they are not silently fixed during housing/mouth transport.

At those roots, EXACTLY,

 bhat_a=4πFhat_a(-d),
 Ghat_a=Fhat_a*Fhat+Fhat*Fhat_a,
 chat_a=Mhat^-1[bhat_a-(A_a-ikGhat_a)chat],
 S_h,a=v_h,a^phys+Hhat_a chat+Hhat chat_a,                (S8)

 Ghat_τa=Fhat_τa*Fhat+Fhat_τ*Fhat_a
             +Fhat_a*Fhat_τ+Fhat*Fhat_τa,
 chat_τa=Mhat^-1[bhat_τa-Mhat_τa chat
                            -Mhat_τ chat_a-Mhat_a chat_τ],
 S_h,τa=v_h,τa^phys+Hhat_τa chat+Hhat_τ chat_a
                         +Hhat_a chat_τ+Hhat chat_τa.   (S9)

Here Mhat_r=A_r-ikGhat_r, including r=τa. Formula (S9) is also valid
with τ=a, with the two first-derivative products both retained.

Here is the first-order price, with NO unnamed physical derivative in
its right side. P4–P6 define the following quantities from the geometry,
the accepted complementary/root inverse and fixed sphere observation:

 M = a majorant for the constrained saddle inverse, not the full inverse;
 K_a = a majorant for the TOTAL pulled saddle coefficient derivative,
       including the already priced u_a;
 C_obs = the fixed full outgoing sphere-to-Y+ observation norm;
 L_p = the norm of the unchanged original-plane weak load;
 H_* ≥ sup||Hhat||, C_c ≥ sup|chat|,
 g_h>0 with Ghat≥g_h I, Γ_h=1/(kg_h),
 c_F=1/(4π), C_b = the full H² sphere point-evaluation constant
                  including the three-column vector factor.

The price is the explicit expression

 N_a=C_obs sqrt(3) M² K_a/ϑ,
 V_a=C_obs L_p M² K_a,
 C_a=Γ_h[C_b N_a+(||A_a||+2k c_F² H_* N_a)C_c],
 P_a=V_a+N_a C_c+H_* C_a.                              (S10)

All norms on the right are suprema on the declared compact strip, or
the uniform local charts covering it. Then

 sup_τ ||∂a S_h(τ,0)||_Y+ ≤ P_a.                        (S11)

P6 gives the equally explicit mixed and second-a price, using
N_τa=C_obs sqrt(3)(M²K_τa+2M³K_τK_a)/ϑ and its unnormalized
background counterpart. The constants are uniform along the supplied
interval, keep their h dependence, and are assembled by finite
coefficient/geometry recurrences. This improves on an unspecified
fixed-h smoothness assertion. It is NOT a small h-uniform price:
the displayed first-order certificate includes ϑ^-1. No lower bound on
the actual derivative is inferred from this upper certificate.

For the current outer wall put x=Φ^B[b_τ+a f](y),
f_B(x)=f(y)ν0(y)·ν_B(x), and q_B=∂ν_B U_B. The actual residual obeys
the following formulas, where E_E is the complete outgoing exterior
Dirichlet Poisson solver of the material E:

 R_h,a=-Obs E_B(q_B f_B)-Obs S_h,a
      =Obs E_D(q_D f_D)-Obs E_B(q_B f_B),                (S12)

where f_D is the COMPLETE real normal velocity of the circular-tube
family composed with T_u and q_D=∂ν_D U_D. P7 gives the current normal, area, conormal
and mixed outer response, not an old q_B or a transported old solution.
No continuation of the new U_B into C is used. Both observations are in
the unchanged common exterior annuli and full FF4 sphere.

## 4. The exact unclosed relative estimate

Let S=V+Hc, E_h=S_h-S, Δ=Hhat-H, z=chat-c and B_h=v_h^phys-V.
Set δb=bhat-b and δG=Ghat-G. With the SAME A,

 z=Mhat^-1(δb+ikδG c),
 z_a=Mhat^-1[δb_a+ikδG_a c+ikδG c_a-Mhat_a z],
 Ξ_h:=∂a E_h=B_h,a+Δ_a c+Δ c_a+Hhat_a z+Hhat z_a.       (S13)

This SIGNED expression is the exact missing mixed source term. The
mixed derivative ∂τΞ_h follows by the full product rule from (S7)–(S9);
P8 writes it out. When δ_0≤1, a sufficient bound is

 ||Ξ_h||_Y+ ≤ β_1+C_src(δ_1+δ_0),                     (S14)

where β_1=sup||∂a(v_h^phys-V)||, δ_0=sup||Hhat-H||,
δ_1=sup||∂a(Hhat-H)||. P8 gives an explicit, noncircular C_src in
the source/Gram/first-derivative bounds. No term B_h,a is replaced by
∂a v_h alone; the background housing itself moves.

P8 also gives a directly testable aperture version of δ_1, including
the changing physical area, cap location, housing kernel and all six
root derivatives. Its missing quantities are the derivatives of the
NORMALIZED cap masses and a weighted first moment/variation of their
material derivatives, together with the differentiated background.

For an actual proposed step a*, suppose the source predictor, formed
from the actual starting residual, has norm at most q e at its end,
where e=||R_h(τ,0)||_X>0 and 0<q<qbar<1. A sufficient physical remainder
test is exactly

 |a*| sup_(segment)||Ξ_h||_Y+ ≤ (qbar-q)e.               (S15)

The available N58/428 constants do NOT certify (S15) at the already
chosen h, or its persistence as the observed residual decreases.
Nor do they certify the needed source-predictor descent for the carried
row law (S2)–(S4). We exhibit both missing arrows, without treating either
as a universal obstruction. The frozen-row lift is deliberately not
relabeled as a new target-adapted quadrature seed.

P9 derives a useful exact cancellation in the differentiated tube
interior: after fractional-arclength coordinates, subtracting
(ℓ_a/ℓ) times the original tube form leaves relative O(h) principal
coefficients, with an explicit mixed counterpart. The calibrated scalar
propagation prefactor also has a logarithmic a derivative O(h).
Its boundary term is a moving CUT FLUX. The complete
mouth/cut/receiver matching and differentiated mass error still need a
normalized estimate. This cancellation is a possible next step toward
that estimate; it is not declared to close it.

All these conclusions remain AUTHOR_UNVERIFIED, with complete proofs
and precise limitations in P.md. No source remainder contraction,
invariant controller, renewed exact target-tracking family, summable
geometry, or exact distinct equal-FF4 CB pair is claimed.

===== END S.md =====

===== BEGIN P.md =====

# N59 complete bounded-probe argument

AUTHOR_UNVERIFIED. The statement is S.md, with the deliberately explicit
limits in S4. No result of N52, N56, N57 or N58 is used as a verified lemma.
The calculation does not require a new external theorem. Native sources
and their exact read/use scopes are recorded in SOURCE_LEDGER.md.

## P1. Structural input, literal binding, and the actual output

We use the following structural data from the literal N58 formulas:

1. A finite smooth compact path of sealed housings C_λ containing the
   fixed spherical cavity, nonzero real rows R_p(λ), and disjoint
   normal-ended circular-route centerlines. The positive finite minima
   of row norm, endpoint separation, tube neighborhood, control clearance
   and wall clearance, and the finite jets, are those specified by SP3–SP5.
2. The defining functions, their extensions, fixed even min mollifier,
   original six quadratic controls and moments are part of the data.
   Their gradient-angle and control-Gram margins are strict.
3. H_λ has full positive Gram, positive passive scalar ρ, and the exact
   real A interpolation of S4. The initially chosen h obeys the literal
   native428 conditions on this one path, including its physical Gram
   closeness. This is a check on the supplied physical instance.
4. The supplied outer normal heights b_A(t) and b_A(T)+v a_R f are in
   the ordinary chart, with positive gap from D_λ or D_1 and positive
   observation/support margins. For the appended segment the inner data
   and all six roots are CONSTANT. Its actual step size a_R is retained.

For clarity about existence versus a formal hypothesis: the housing is
the explicitly given affine image of the original torus. The rows are
the original real grid rows plus the fixed perturbations, the fixed
feedback row, and the stated positive multiplier of the w row.
Their nonzero norms and distinct directions on the one-dimensional
path are exactly the finite data checks, not new consequences of a
parameter rectangle. The original routes are transported by a
housing normal-collar flow and a spherical entry-direction flow
supported away from the fixed tuning patch. Such flows preserve their
disjointness and positive compact clearances. On the appended ordinary
segment there is no new entry or route motion. These are the input
geometry mechanisms specified by N58, not an asserted acceptance of
its residual or receiver theorem.

Once these inputs are given, fact_id 428d11a65fe08077, S(I1)–(I5) and
P2–P7, supplies the base complementary inverse, small six-root branch,
mass/TV bounds, full background and full-source identities, and positive
physical Gram. Its optional fixed enclosing body is irrelevant to the
subtracted target: it supplies the D field, not a new moving-B theorem.
On the appended segment the same conclusions hold because the inner
body is exactly unchanged.

All τ derivatives can be taken on a smooth concatenation by composing
each leg with a smooth increasing function flat at its endpoints. This
does not change any material or root. Uniformity on the original λ
interval can also be stated separately without this reparametrization.
Constants for a τ derivative contain the specified derivatives of this
fixed reparametrization.

The independent outer ray is immediate from the full forward problems:
the exterior problem defining U_D contains no B wall. Changing only B
changes neither its coefficients, load, moments, root nor solution.
Native9c I§1 then gives the exact outer derivative. Thus declaring a
nonzero inner-source derivative on this ray would describe a different
physical motion. The new lift below is stated expressly as that different
motion. At its last base point B remains the literal nonaffine B_+.

## P2. A concrete small a family with literal moving junctions

For each τ, (S2) is a normal graph of the sealed housing. Let r_C be
less than one quarter of its minimum reach and cavity/control clearance.
Choose the housing graph radius so |a| ||f_C||C2 is less than the
ordinary normal-chart inverse threshold. Compactness of the specified
finite housing atlas gives a positive common choice a_geo. Reduce it
so the outer graph remains in its supplied chart, the outer/inner gap
loses at most one quarter of its base minimum, and all geometry remains
inside 44/k. These tests concern the fixed smooth housings, not h.

Here is a route law with exact normal ends. Write X_a(y)=y+a f_C(y)ν_C(y)
and n_a(y) for the actual normal to this graph. In a uniform housing
collar prescribe the a-dependent velocity

 V^C_a(X_a(y)+r n_a(y))=∂a X_a(y)+r ∂a n_a(y).          (P2.1)

Multiply by a collar cutoff equal to one on a smaller collar and zero
near its edges; extend by zero near the cavity and all six controls.
The trajectory X_a(y)+r n_a(y) solves the corresponding ODE as long as
|r| is in the smaller collar. Therefore the flow maps each existing
straight outer end to a straight normal end of the same collar length.
It fixes the inner straight ends. Apply the flow to the CENTERLINES.
It maps C_τ to C_(τ,a), fixes K0, and carries route interiors inside the
new housing. Since the flow is a diffeomorphism, all routes remain
embedded and disjoint. The positive infima on the finite compact
parameter strip persist after a_geo is decreased.

The flow starts with identity at a=0, for every τ. Reparametrize each
new centerline by its actual arclength. If γ is any regular fixed-label
parametrization in dimensionless coordinates and T_γ=γ_s/|γ_s|, then

 ℓ_a=∫ T_γ·γ_sa ds,
 ℓ_τa=∫[T_γ·γ_sτa+
       (γ_sτ·γ_sa-(T_γ·γ_sτ)(T_γ·γ_sa))/|γ_s|]ds.       (P2.2)

The speed has a positive lower bound, so these quantities and every
specified finite derivative are bounded by the input geometry. The
following exact terms, often lost when the old radius is retained,
must be used:

 β_a=-(3/μ)ℓ_a/ℓ,
 β_τa=-(3/μ)(ℓ_τa/ℓ-ℓ_τℓ_a/ℓ²),
 r_a=hℓ_a+h²(ℓ_aβ+ℓβ_a),
 r_τa=hℓ_τa+h²(ℓ_τaβ+ℓ_τβ_a+ℓ_aβ_τ+ℓβ_τa).          (P2.3)

The original τ derivative of log|R_p| is still in β_τ. It has no a
derivative because our row law holds R_p fixed in a. Thus the calibrated
leading mass ℓ³exp(μβ) sqrt(3/(4π))γ_cell is exactly |R_p|,
including when the length changes.

Define the new material from squared distance to these NEW curves,
the fixed cavity defining function, and a smoothly extended housing
defining function agreeing with the original one at a=0. Squared
distance is smooth in a common tube neighborhood by the positive tube
Jacobian. Extend the curves through their end walls as in native428.
Use the SAME mollified minimum at ε=h²/100.
More explicitly, transport the original housing defining function
and its extension by the inverse of (P2.1). Transport the chosen
outer tube-neighborhood cutoff by that same centerline flow,
replace the tube function inside the smaller neighborhood by its
new exact squared-distance expression, and interpolate on the
region where it is inactive for the zero set. Choose this
interpolation to be the original extension at a=0. Positive
separation of the inactive region from every material zero makes
this choice preserve the asserted literal boundary and its jets.

To transport these already defined material boundaries, not to define
elliptic tube images, use the following exact local equations for a
parameter r (a, τ, or later a root component). In a two-active junction
let G_1 be the wall function and G_2 the tube function. Set

 H_g=(dG_1;dG_2), b_g=-(∂r G_1,∂r G_2)^t,
 V_r=H_g^t(H_gH_g^t)^-1 b_g.                           (P2.4)

Their angle bound makes this well defined. Each active defining
function has zero material derivative, so their smoothed minimum
does too, by the chain rule. In a one-active patch solve that one
wall equation. At an inner junction ∂r G_cavity=0 for a, so the
velocity is tangent to K0. Extend across the aperture disk using
smooth endpoint-frame coordinates and preserve the whole housing
as a set. The center y_p can be assigned its prescribed velocity:
the disk interior has no material boundary, and this choice is
compatible with the rim equations. Partitions of unity preserve
the linear constraints where they are required. Set all cutoffs to
zero near the control support and observer. This is the construction
of native428 P7 with an additional REAL parameter, proved here locally;
no normalized derivative theorem is being imported.

The normal-graph and tube charts, with ε fixed at the old h²/100,
give finite coefficient derivatives. A completely specified way to
majorize them is this jet algebra:

 * seed the table with derivatives of the supplied routes, wall
   functions, cutoffs, row functions, (P2.2)–(P2.3), and h;
 * use the product rule with multinomial coefficients;
 * for an invertible matrix Q use
   (Q^-1)_r=-Q^-1 Q_r Q^-1 and
   (Q^-1)_rs=Q^-1 Q_s Q^-1 Q_r Q^-1
            +Q^-1 Q_r Q^-1 Q_s Q^-1-Q^-1 Q_rs Q^-1;
 * use ||D^j m_ε||≤C_j ε^(1-j), j≥1, with the ACTUAL fixed
   mollifier constants C_j. For mixed jets apply the ordinary chain
   rule with these constants and the supplied G jets;
 * for longer spatial jets differentiate these displayed identities.

Denote the resulting bounds for the local untuned transport jets by
v_(r,j)(h), v_(rs,j)(h). They are finite sums/products of known
geometric jets, positive inverse margins and powers of h^-1, not
unspecified response constants. No physical derivative occurs in their
definition. Using fresh local charts at each base τ avoids inserting
an exponential flow over the entire macroscopic path into a local
derivative estimate. Take the maximum over the finite atlas. For an
actual finite-a motion its full flow is paid by Gronwall and P10 below.

This construction accounts for moving rims and rounded fringes.
It makes no O(h) assertion about the derivative of the ENTIRE
macroscopic pulled form.

## P3. Full source, load, passive factor and real A

The sealed housing is an ordinary compact smooth graph family with
fixed observer separation. Pull its complete exterior equation to a
fixed zero-wall space; the plane load and full 45/k DtN stay fixed.
The explicit matrix coefficients are J=det DΦ and
Q=J(DΦ)^-1(DΦ)^-t. The inverse identity from native9c II.1,
and local elliptic estimates II.2, give each finite parameter derivative
on a small compact housing strip. Bounds are obtained from the fixed
housing inverse and the same jet algebra, not from a thin-body inverse.
The Green/Poisson construction in native428 P1 gives the full
physical-area kernel P_(C,y) and its separated source/shape derivatives.
All sphere derivatives through order two are retained.

For each parameter r,

 H_r=Σ_p[(P_(C,y_p))_r R_p^t+P_(C,y_p)(R_p)_r^t].      (P3.1)

Here (R_p)_a=0, but (R_p)_τ need not vanish. The first term includes
the derivative of the housing solver AND the source-point motion.
It is not merely a tangential derivative of an old fixed kernel.
The corresponding second formula has both cross terms. This gives
explicit finite source bounds for H,H_a,H_τ,H_τa,H_aa on the strip.

The real-source outgoing Green identity makes G real symmetric; apply
it first to smooth real boundary profiles and then approximate the
finite real measures using the smooth separated far-field kernels.
The full imaginary energy identity is retained. At a=0 the Gram and
ρ have their supplied strict positive margins, so choose the strip
small enough that G≥g_s I and ρ≥ρ_->0. These follow from the estimates
just obtained and their initial margins, not from a desired output.

For completeness write N=-Im(c0*b), E=||Fc0||². Then

 b_r=4πF_r(-d), G_r=F_r*F+F*F_r,
 E_r=2Re〈Fc0,F_r c0〉,
 ρ_r=(N_r-kρE_r)/(kE),
 E_τa=2Re〈F_τc0,F_ac0〉+2Re〈Fc0,F_τa c0〉,
 ρ_τa=(N_τa-kρ_τE_a-kρ_aE_τ-kρE_τa)/(kE).             (P3.2)

Set c=x+iy=ρc0, b=u+iv, X_c=[x,y],
Y_c=[u-kGy,v+kGx], Q_c=X_c/ρ=[e1,e2], R_c=Y_c/ρ.
The exact identity N=kρE implies Im(c*b)+k c*Gc=0.
Its only off-diagonal condition is precisely symmetry of Q_c^t R_c.
Define

 A=R_cQ_c^t+Q_cR_c^t-Q_c(Q_c^tR_c)Q_c^t.               (P3.3)

Multiplying by X_c gives AX_c=Y_c. Hence (A-ikG)c=b,
including its third equation. Differentiating (P3.2)–(P3.3), with
E and ρ bounded below, supplies A_r,A_rs and c_r,c_rs.
All quantities are actual functionals of the same three columns.

This choice exactly recovers A_τ at a=0, including on the appended
segment. It does NOT assert U_B=V+Hc. In particular after the ordinary
step the outer field has changed while H,c,V at a=0 have not. Keeping
the row law explicit prevents the R41 frozen-row/target-trace error.

## P4. Moving moments and the entire constrained saddle

Use local transport charts of the untuned zero-material space, preserving
K0 as a set and identity near the six-control supports and the sphere.
The pulled moments have densities

 d_j(τ,a,x)=φ_j(Φ_(τ,a)(x)) det DΦ_(τ,a)(x), x∈K0.      (P4.1)

Their parameter derivatives include mode composition and determinant.
For example d_j,r=div(φ_j V_r) at an identity chart. The modes have
zero trace on ∂K0 and the flow preserves K0, so no moving
characteristic function has been discarded. The controls T_u have
the original fixed supports; pull them back as in native428.
These moments do not acquire a u derivative.

Let B be the full symmetric BILINEAR outgoing form on the local fixed
zero-material Hilbert space V. Its three moments form L:V→C³.
Use the complex bilinear transpose, not a Hermitian transpose, in

 T=[B,-L^t; L,0].                                      (P4.2)

The full complement is ker L. If R:C³→V is an exact moment right
inverse, ||R||≤r0, ||B||≤b0, and the complement inverse is at most W,
then a valid product-sum-norm saddle bound is

 M0=(1+r0 b0)[W+r0(1+W b0)]+r0.                       (P4.3)

Indeed solve T(w,z)=(f,g) by w=Rg+x, x∈ker L.
The complementary equation gives
||x||≤W(||f||+b0 r0|g|), hence
||w||≤W||f||+r0(1+W b0)|g|.
Testing B w-L^t z=f against R gives
|z|≤r0(b0||w||+||f||). Adding proves (P4.3).
The exact right inverse can be obtained by pulling the three φ modes
back through the set-preserving chart. Its finite norm is priced by
the chart, and its moment matrix is exactly identity. This argument
uses no inverse of the small Schur matrix.

At a base point W is supplied by native428. In a small a/u chart,
coefficient perturbations less than 1/(2M0) preserve the saddle
inverse, with bound M≤2M0. This is a quantitative local strip
construction, uniformly over the compact base interval. It is not
an application of native428 to an unsupplied multiparameter rectangle.

For partial coordinates x=(τ,a,u_1,...,u_6) write
k_r≥||∂r T|| and k_rs≥||∂rs T||. These are obtained directly
from B,L and their jets:
||∂r T||≤||∂r B||+2||∂r L|| in product-sum norms. The bound for
∂r B follows by integrating the derivatives of Q,J against H¹
functions; include the fixed factor max(1,k²).
The sphere term has derivative zero. Bounds for ∂r L use the
actual densities (P4.1), Cauchy–Schwarz, and the finite cavity volume.
The jet algebra of P2 computes k_r,k_rs from geometry, not solutions.

Let Q_j=(w_j,Z_.j) and Q_v=(v_h,-b_h).
The defining equations are exactly

 T Q_j=(0,e_j),          T Q_v=(L_p,0).                 (P4.4)

The sign in Q_v is important: Bv_h=L_p-L^t b_h.
Both right sides are constant in the fixed charts, since the
incident plane is fixed in physical coordinates near the sphere.
Differentiating gives

 (Q_j)_r=-T^-1 T_r Q_j,
 (Q_j)_rs=T^-1[T_r T^-1 T_s+T_s T^-1 T_r-T_rs]Q_j,      (P4.5)

and the identical formulas for Q_v. Thus, per lift column,

 ||Q_j||≤M, ||(Q_j)_r||≤M² k_r,
 ||(Q_j)_rs||≤M² k_rs+2M³ k_r k_s.                     (P4.6)

Multiply the right side by L_p=||L_p|| for the background block.
For the three-column operator a safe factor is sqrt(3).
For Frobenius bounds on Z or Re Z, also use sqrt(3) relative to
the three-column operator norm. All finite dimensional conversions
are included in the root majorants below.

Equivalently, direct differentiation of the lift equations gives

 B(w_j,r,t)=-B_r(w_j,t)+Σ_i Z_ij,r L_i(t)
                                    +Σ_i Z_ij L_i,r(t),
 L_i(w_j,r)=-L_i,r(w_j),
 Z_ij,r=B_r(w_i,w_j)-Σ_l Z_lj L_l,r(w_i)
                               -Σ_l Z_il L_l,r(w_j).  (P4.7)

This is the exact moving-moment Schur derivative. Formula (P4.5)
retains all of its terms automatically. It also retains their mixed
derivatives; replacing them by zero is not a permissible chart choice.

## P5. Six-root continuation, root derivatives and explicit strip tests

Put F_root=Re Z-ϑ²A, in six orthonormal Frobenius coordinates.
The base root is the actual native428 root. Let J_* be its uniform
inverse bound, supplied there by twice the inverse six-quadratic Gram.
There is an open u neighborhood of the base branch inside its
original admissible control ball. Select its radius r_u>0 so

 J_* Z_uu r_u≤1/8,                                    (P5.1)

where Z_uu bounds D_u² Re Z on a preliminary compact neighborhood.
Obtain Z_uu from (P4.5)–(P4.6), not from a new inverse hypothesis.
If needed first use the preliminary saddle Neumann neighborhood
to define those bounds, and then shrink r_u.

Let F_a bound ||∂a F_root|| and J_a bound ||∂a D_u F_root||
on this preliminary neighborhood. Sufficient tests for a_h are

 a_h≤a_geo,  M0 ||T(τ,a,u)-T(τ,0,u(τ,0))||≤1/2,
 J_* J_a a_h≤1/8,
 J_* F_a a_h≤r_u/4.                                   (P5.2)

All are uniform in τ. The perturbation test is imposed with
|u-u(τ,0)|≤r_u; shrink r_u first to pay its part.
The map u↦u-J(τ,0)^-1 F_root(τ,a,u) has derivative norm at most
1/4 on this ball, after (P5.1)–(P5.2), and displacement at its
center at most r_u/4. It maps the ball into itself and contracts.
This gives one root, with J^-1 norm at most (4/3)J_*; using 2J_*
as a majorant is convenient. Uniqueness glues overlapping τ charts.
Nothing has changed n, h, the existing branch at a=0 or the
number of controls.

At fixed u, form partial majorants F_r,F_rs,F_ru,F_uu for F_root
using (P4.6), the finite dimensional conversions, and the already
priced A derivatives. Define Jbar=2J_* and

 F_r≤3M² k_r+ϑ²||A_r||F,
 F_rs≤3(M² k_rs+2M³k_r k_s)+ϑ²||A_rs||F,              (P5.2b)

with the A terms omitted when a derivative is in u. The factor
3 safely covers the three columns and Frobenius conversion.
These are formulas for selecting the majorants, not assumed
additional response estimates. Define

 U_r=Jbar F_r,
 U_rs=Jbar[F_rs+F_ru U_s+F_su U_r+F_uu U_r U_s].        (P5.3)

Implicit differentiation proves |u_r|≤U_r, |u_rs|≤U_rs
and the exact formulas (S7). In particular small |u| does NOT
by itself supply these bounds. The six real self-energy derivatives
and A_r,A_rs have been paid.

The total, root-composed saddle derivatives have the majorants

 K_r=k_r+k_u U_r,
 K_rs=k_rs+k_ru U_s+k_su U_r+k_uu U_r U_s+k_u U_rs.      (P5.4)

These formulas contain every mixed control/geometry term. They are
the K_r,K_rs used in S10 and P6.

The base physical Ghat has a strict positive margin g_base from
native428. Initially use the local unnormalized bounds and ϑ>0
to bound Hhat on the provisional strip, then reduce a_h so

 2 c_F² H_prov N_a a_h≤g_base/2.                       (P5.5)

N_a here uses the provisional constants; hence this is not a
circular use of the final Gram bound. We can take g_h=g_base/2,
H_*=H_base+N_a a_h, C_c=(C_b H_*)/(kg_h).
The finite positivity of all strip widths follows from positive
base margins and finite displayed majorants. Their smallness is
not a residual-relative control price.

## P6. Exact normalized solve and a fully assembled derivative price

For real parameters the complete Green identities give

 Z=Re Z-ik F_w*F_w,  b_h=L_p(w)=4πF_w(-d).              (P6.1)

The fields here are the actual full lifts; F_w is their ordinary
far-field column map. These identities follow exactly as in
native428 P6, retaining every spherical mode and every fluid region.
On the roots, Z=ϑ²(A-ikGhat), b_h=ϑ bhat and α=chat/ϑ.
The imaginary part gives ||Mhat^-1||≤Γ_h=1/(kg_h).
The full source is v_h+wα, with coefficient-one incident field.

To check that differentiation has not introduced a fictitious source,
let σ_i be the ACTUAL pushed moment densities. In physical coordinates
on the fluid interior, with L=-(Δ+k²), the exact equations are

 Lw_j=Σ_i Z_ij σ_i, Lv_h=-Σ_i b_h,i σ_i.

Upon differentiation,
L(v_h,a+w_aα+wα_a)
=(Z_aα+Zα_a-b_h,a)·σ+(Zα-b_h)·σ_a=0.
Both coefficients vanish by differentiating Zα=b_h. A second mixed
derivative gives the derivative of these two zero expressions,
including σ_τa and both cross products. They also vanish. Moving
moment densities have been differentiated, not suppressed.

Let O45 be the complete outgoing extension from the fixed sphere
trace to Y+. Its norm composed with the H¹ trace is C_obs.
This constant is independent of the thin geometry: the sphere
radius is 45/k, the observation starts at 46/k, and the full
spherical outgoing expansion gives a bounded map with all required
two volume/angular derivatives. Exponential separation of the
spherical radial factors controls the high orders, and the finitely
many low orders have nonzero outgoing Hankel denominators.
This is the separated observation used in native428 P1/P6.
For the background, apply it only to derivatives or outgoing
differences, not to its fixed incident part.

Put W_r=M²K_r and W_rs=M²K_rs+2M³K_rK_s. Formula (P4.5), now
with TOTAL coefficients from (P5.4), gives

 N_r=C_obs sqrt(3) W_r/ϑ, N_rs=C_obs sqrt(3) W_rs/ϑ,
 V_r=C_obs L_p W_r,      V_rs=C_obs L_p W_rs.             (P6.2)

These bound Hhat_r,Hhat_rs and v_h,r,v_h,rs respectively.
Maps are identity near the sphere/observer, so these are physical
derivatives there, with no uncharged observation-coordinate term.

For r,s chosen from τ,a define, using suprema on the same strip,

 m_r=||A_r||+2k c_F² H_* N_r,
 m_rs=||A_rs||+2k c_F²(H_*N_rs+N_rN_s),
 C_r=Γ_h(C_b N_r+m_r C_c),
 C_rs=Γ_h(C_b N_rs+m_rs C_c+m_r C_s+m_s C_r),
 P_r=V_r+N_r C_c+H_* C_r,
 P_rs=V_rs+N_rs C_c+N_r C_s+N_s C_r+H_* C_rs.            (P6.3)

Here c_F=1/(4π), since the Y+ sphere component is FF4, and
C_b bounds the three-component point evaluation of that full H²
sphere field. Multiplication of matrices uses Euclidean operator
norms. Every derivative in (S8)–(S9) is now bounded by its
corresponding term in (P6.2)–(P6.3). Thus

 ||S_h,r||Y+≤P_r, ||S_h,rs||Y+≤P_rs.                    (P6.4)

In particular a first-order secant has remainder at most
P_aa |a|²/2, and variation of the a tangent across a base interval
is at most P_τa times its parameter length. These are uniform
on the whole original interval and the appended segment.

The recursion is closed: M comes from (P4.3) and the accepted base
complement; K_r,K_rs from geometric jets and the solved six-root
majorants; C_obs,C_b from the FIXED sphere/observer; H_*,g_h,C_c
from (P5.5) and the original normalized source bounds. No unpriced
derivative of a field, a root or a Gram coefficient remains on the
right of (P6.4). At a=0 one may use only the base constants rather
than their enlarged strip versions.

The explicit normalization loss in this certificate is at least
the factor ϑ^-1 in N_r. The two products of first derivatives in
P_rs can introduce ϑ^-2. This is an UPPER certificate, not a lower
bound or a claim of exponential growth of the actual derivative.
It proves a finite uniform price at fixed h, not the desired small
normalized error modulus.

## P7. Actual outer response, new q_B and the common domain

Let Ψ=Φ^B[b_τ+a f], F_B=DΨ, J_B=det F_B and
a_B=|F_B^-t ν0|. The actual normal, area and scalar conormal are

 ν_B(Ψy)=F_B^-tν0/a_B,
 dS_B(Ψy)=J_B a_B dS0,
 q_B(Ψy)=a_B ∂ν0 (U_B∘Ψ)(y).                           (P7.1)

The scalar conormal identity has no area factor. The density has
the separate Jacobian displayed in (P7.1). These are the exact
identities of native9c II.4, applicable to the present full outer
chart. The current a velocity at the wall is f(y)ν0(y), so its
normal part is precisely f_B in S12. Its tangential part need not
vanish, since b_τ may already be nonzero.

For any smooth current-wall velocity V with normal component f_n
and tangent component V_T, differentiation at its material labels
gives

 qdot=-Λ_B(q_B f_n)-H_B q_B f_n+V_T·∇_Γ q_B,
 (dS)dot=(div_Γ V)dS,
 νdot=-(I-νν^t)(DV)^tν.                               (P7.2)

Indeed the Eulerian derivative U'=-E_B(q_B f_n) solves the full
outgoing problem. Differentiating ∇U at the moved wall gives
∇U'+D²U V; νdot·∇U=0 because ∇U=qν. The wall equation gives
∂νν U=-H_Bq, and the tangential Hessian contribution is
V_T·∇_Γq. This proves (P7.2) with all signs. It does not substitute
q_D or the old q_B0.

There is an independent coefficient price for these quantities.
On the fixed outer zero-wall space let K_B bound its full inverse,
and let b^B_r,b^B_rs be the norms of its pulled weak coefficient
derivatives, computed from F_B,J_B by the jet rules in P2.
The load is constant. Therefore

 O_r=C_obs L_p K_B² b^B_r,
 O_rs=C_obs L_p[K_B² b^B_rs+2K_B³ b^B_r b^B_s]           (P7.3)

bound Obs U_B,r and Obs U_B,rs. The local H⁴ collar estimates in
native9c II.2–II.4, applied to their differentiated forcings, give
the scalar q_B and q_B,r in C¹, with their actual finite coefficient
and chart bounds. For higher finite orders repeat tangential
difference quotients and solve for the highest normal derivative
using the positive principal normal coefficient. No new analytic
continuation hypothesis is involved.

Subtracting the COMPLETE inner field derivatives yields

 R_h,r=Obs U_B,r-Obs S_h,r,
 R_h,τa=Obs U_B,τa-Obs S_h,τa,
 ||R_h,r||≤O_r+P_r, ||R_h,τa||≤O_τa+P_τa.              (P7.4)

The actual shape identity S_h,a=-E_D(q_D f_D) is derived in the
same way from the zero full material trace. The complete velocity
is the untuned transport followed by T_u, and includes u_a.
Hence (S12) is exactly the ordinary two-wall response to the
specified physical correlated lift.

These identities hold on the same exterior annuli and full sphere.
No field is evaluated through a material wall. In particular no
new W_B on G_C is inferred after the ordinary output. R44's
continuation warning is respected. If a future target-tracking row
law invokes such a W_B, that is a separate input to prove.

## P8. The signed derivative defect and a checkable aperture test

Subtract the limiting and physical coefficient equations with the
same A. Writing Δ=Hhat-H, δF=Fhat-F, δG=Ghat-G, δb=bhat-b,
z=chat-c and B_h=v_h^phys-V gives exactly (S13).
For mixed derivatives it gives

 z_τa=Mhat^-1[
  δb_τa+ikδG_τa c+ikδG_τ c_a+ikδG_a c_τ+ikδG c_τa
  -Mhat_τa z-Mhat_τ z_a-Mhat_a z_τ],                    (P8.1)

 ∂τΞ_h=B_h,τa+Δ_τa c+Δ_τ c_a+Δ_a c_τ+Δ c_τa
           +Hhat_τa z+Hhat_τ z_a+Hhat_a z_τ+Hhat z_τa. (P8.2)

The full δG_τa is the difference of the four-term mixed Gram
formulas; none of those terms, or the actual third component,
is zeroed by the limiting choice c3=0.

Here is one fully explicit version of (S14). Restrict to
δ0=sup||Δ||≤1. Let H0≥sup||H||, H1≥sup||H_a||,
C0≥sup|c|, C1≥sup|c_a|, A1≥sup||A_a||, D=H0+1.
Use Γ=1/(kg_h) and the fixed constants c_F,C_b of P6. Define

 g0=c_F²(2H0+1), g1=2c_F²D, g2=2c_F²H1,
 z0=Γ(C_b+k g0 C0),
 m0=A1+2k c_F²D H1, m1=2k c_F²D,
 z1=Γ(C_b+k g1 C0+m1 z0),
 z2=Γ(k g2 C0+k g0 C1+m0 z0),
 CΔ1=C0+z0+D z1, CΔ0=C1+H1 z0+D z2.                   (P8.3)

Then |z|≤z0 δ0 and |z_a|≤z1 δ1+z2 δ0. To verify these
inequalities explicitly, use

 ||δG||≤g0 δ0,
 ||δG_a||≤g1 δ1+g2 δ0,
 ||Mhat_a||≤m0+m1 δ1,
 |δb|≤C_b δ0, |δb_a|≤C_b δ1.

The second inequality follows by writing
δG_a=F_a*δF+δF*F_a+δF_a*Fhat+Fhat*δF_a.
All six expanded products are present. In the products containing
δ0δ1 use δ0≤1. Substituting into (S13) proves

 ||Ξ_h||≤β1+CΔ1 δ1+CΔ0 δ0.                            (P8.4)

Thus the relative question is sharply reduced to actual normalized
aperture/background derivatives, or cancellations in Ξ_h itself.
This reduction is internal to this whole candidate, not a new fact.

For a geometric version, fix τ and pull the actual housing back to
a=0 by the restriction ψ_a of an exact transport from P2. It carries
each actual aperture cap, including its rounded fringe, and its
center y_p to the new cap and center. For each column put

 dμ_j(a)=ϑ^-1 Tr_(Γ_a) w_j^phys dS_a,
 dμtilde_j(a)=ψ_a^*dμ_j(a),
 dη_j(a)=dμtilde_j(a)-Σ_p R_pj δ_(y_p(0)).              (P8.5)

On the fixed cap, differentiation of the pulled density is

 dμtilde_j,a
 =ϑ^-1[ D_a^mat Tr w_j^phys
                  +(Tr w_j^phys) div_Γ V^C_a]dS        (P8.6)

at a=0. The material derivative contains the six-root derivative.
At nonzero a use the corresponding pulled Jacobian. Since the
caps are carried and the physical wall trace is zero at their
edge, no additional uncancelled rim term is introduced. One can
derive (P8.6) directly in the full smooth pulled boundary/cap charts;
it is a surface-density derivative, not the scalar q formula.

Let Ptilde_a(y)=P_(C_a,ψ_a(y)) on the FIXED observation. The exact
Poisson representation, valid because every moment forcing is
inside the housing, gives

 Δ=∫ Ptilde_a dη(a),
 Δ_a=∫ (Ptilde_a)_a dη(a)+∫ Ptilde_a dη_a(a).           (P8.7)

The kernel derivative includes the new housing solver and the
source-point displacement. Each column of this formula is valid
as a field plus its entire FF4. The atomic term has zero a
derivative under our specified row law. For a varying-row law
one must subtract Σ_p R_pj,a δ_y_p in η_a.

Write d0 for the maximum diameter of a base cap, and let M0,M1 be
the maximum, over columns, of the TOTAL VARIATION of μtilde_j and
μtilde_j,a. Let ε0 be the maximum sum of cap mass errors
Σ_p|μtilde_j(cap p)-R_pj|, and ε1 the maximum sum
Σ_p|∂a μtilde_j(cap p)-R_pj,a|. At the base,
d0≤C_ap h/k and ε0,M0 have the native428 estimates. Let K0,K1
bound Ptilde and its first tangential source derivative into Y+,
and let Ka0,Ka1 be the analogous bounds for (Ptilde)_a in these
actual transport charts. They are obtained from the sealed
housing estimates and the explicit chart jets; any h dependence
of the latter is recorded.
Subtract each kernel's value at its cap center in (P8.7). Then

 δ0≤sqrt(3)[K0 ε0+K1 d0 M0],
 δ1≤sqrt(3)[Ka0 ε0+Ka1 d0 M0+K0 ε1+K1 d0 M1].          (P8.8)

This is a literal derivative test, not a derivative of the C0
bound. At fixed h, M1 and ε1 are finite and priced by the saddle
derivative and trace/area maps. No smallness of them follows from
the old ε0 or M0.

For the background use dν_v=(Tr_Γ v_h^phys)dS. Exactly
B_h=P_C ν_v, and

 B_h,a=∫(Ptilde)_a dνtilde_v+∫Ptilde dνtilde_v,a.        (P8.9)

The second density has the same area/trace derivative as (P8.6),
without ϑ^-1. Thus
β1≤Ka0||νtilde_v||TV+K0||νtilde_v,a||TV.
The first TV is O(h³) by native428; the differentiated TV is
not furnished by that assertion. In particular one must estimate
v_h,a-V_a, not claim the moving sealed field V_a is O(h⁴).

Combining (P8.3), (P8.8) and (P8.9) is a completely checkable
sufficient missing rate:

 |a*|{Ka0||νtilde_v||TV+K0||νtilde_v,a||TV
       +CΔ1 sqrt(3)[Ka0ε0+Ka1d0M0+K0ε1+K1d0M1]
       +CΔ0 δ0} ≤ (qbar-q)e.                          (P8.10)

This is only sufficient; the exact signed Ξ_h can be smaller.
Neither this estimate nor its opposite is established by the
native C0 moduli. The explicit coarse price P_a likewise does
not imply (P8.10).

## P9. A real cancellation in the tube interior, and what it leaves

Two direct routes were examined. The full constrained differentiation
above succeeds and gives its explicit ϑ^-1 price. Applying N52's
weighted estimate unchanged does not succeed: it used relative O(h)
form derivatives for a fixed-endpoint radius change, whereas an
ordinary housing deformation has order-one components. We now refine
that diagnosis by removing an actual cancellable term.

Work in z=kx, where the homogeneous equation is (Δ+1)w=0.
In a parallel normal frame along one route, let s be arclength,
q=s/ℓ, η∈unit disk, ε_r=r/ℓ=h(1+hβ), and
g(q,η)=1-r κ(ℓq)·η. The frame is the relatively parallel frame
of native428 P4, so there are no suppressed torsion cross terms.
On a fixed fractional-arclength middle tube the EXACT bilinear
form, with its full transverse field, is

 B_tube(w,z)=ℓ ∫[
       ε_r² g^-1 w_q z_q+g ∇ηw·∇ηz
                       -ℓ² ε_r² g wz] dq dη
            =ℓ Btilde(w,z).                           (P9.1)

Take cuts q=Mh and q=1-Mh, independent of a, in the straight
end collars; M is fixed large enough for the supplied β range.
It is legitimate to use these cuts at small positive h because
their physical distances are comparable to r and the original
straight-collar lengths have a fixed positive lower bound.

From (P2.3),
ε_r,a=h²β_a, ε_r,a/ε_r=O_data(h).
Moreover g_a=-(r_a κ+r∂a[κ(ℓq)])·η=O_data(h);
all needed fixed-order geometric derivatives here have finite
pre-h bounds on the centerline family. Consequently

 ∂a B_tube-(ℓ_a/ℓ)B_tube=ℓ ∂a Btilde                 (P9.2)

has relative O_data(h) coefficients in its principal axial and
transverse energies. The mass derivative is bounded by a constant
times the mass coefficient; disk Poincare controls it with an
additional O(h²) factor. The same reasoning applies to its fixed
second/mixed derivatives after keeping both derivatives of ℓ.
This is a computation on the exact full form, not a ground-mode
substitution.
The exact mixed identity being used is

 B_tube,τa-(ℓ_a/ℓ)B_tube,τ-(ℓ_τ/ℓ)B_tube,a
       +(2ℓ_τℓ_a/ℓ²-ℓ_τa/ℓ)B_tube
       =ℓ Btilde_τa.                                  (P9.2m)

In these formulas derivatives act on coefficients at fixed pulled
test functions. They are not derivatives of an already solved
homogeneous equation with its cut data omitted.

It explains why a naive O(1) coefficient norm overstates part of
the weighted forcing. It also gives the correct attenuation
identity

 ∂a[μℓ/r]=-μβ_a/(1+hβ)²
          =3ℓ_a/[ℓ(1+hβ)²].                           (P9.3)

Thus length motion with the ACTUAL calibrated radius has no
uncompensated 1/h derivative in its principal action. Keeping the
old radius would have produced μℓ_a/r instead.

The scalar prefactor has a stronger elementary cancellation. Set
κ_r=sqrt(μ²/r²-1) and
A_prop=r³ exp(-κ_rℓ)/ϑ. On a compact finite smooth data family with
h|β|≤1/2 and r≤μ/2, expansion of the explicit square root gives

 log[A_prop/(ℓ³ exp(μβ))]
   =h[3β-μβ²+ℓ²/(2μ)]+O_data(h²).                     (P9.3b)

The remainder has the same bound after any of the fixed parameter
derivatives used here: expand the analytic functions
log(1+hβ), (1+hβ)^-1 and sqrt(1-ℓ²h²(1+hβ)²/μ²)
on their stated closed subdisks, using their convergent power
series and bounded input jets. No unknown PDE limit is being
differentiated. Since 3 logℓ+μβ=log(|R_p|/
[γ_cell sqrt(3/(4π))]) has zero a derivative,

 ∂a log A_prop
   =h[(3-2μβ)β_a+ℓℓ_a/μ]+O_data(h²).                  (P9.3c)

The τa derivative is also O_data(h). This prices the scalar
propagation factor only. It does not identify the derivative of
the actual inlet coefficient, reflected modes, receiver or
rounded-cell mass, so it cannot be substituted for ε1 in P8.

However the scalar form in (P9.2) does not vanish for the tests
used to connect the tube and receiver. A homogeneous lift obeys

 B_tube(w,z)=Σ_(two cuts)∫ (∂n w)z dS                  (P9.4)

for tests zero on the tube side; the cut term is generally nonzero.
After a derivative the corresponding signed term is
-(ℓ_a/ℓ) times (P9.4), together with the derivatives of the cut
normal, its area and its matching to the receiver chart. The
fractional cuts themselves move in physical coordinates.
The complete receiver has nonzero forcing in the differentiated
problem. Its homogeneous coercivity cannot be applied to that
forced field. Native428 P3 supplies a zero-cut inverse and its
forced inequality, but the normalized bounds for the new joint
forcing and its mixed derivative have not been proved here.

The needed remaining weighted step is therefore concrete:
after (P9.2), control the transported inlet/exit cut pairings,
the forced receiver term and the changing rounded-cell traces at
scale ϑ, so that ε1 and d0 M1 in (P8.8), and the background
derivative in (P8.9), have a sufficiently small bound. One possible
route would first prove a normalized C² estimate on an a
neighborhood and then interpolate with a proved C0 estimate on
THAT neighborhood. Native428 only gives the original supplied
path. Neither the rectangle C0 error nor a uniform C² bound is
being inferred from it.

The existing N51 scalar countertest remains decisive against that
inference: for a unit observation vector z and ε→0,
E_ε(a)=ε sin(a/ε²)z is smooth, has sup norm at most ε, but
E_ε'(0)=ε^-1z. The construction verifies the logical countertest
directly. It is not an actual CB family and not evidence that our
physical derivative diverges. Likewise the bad upper price
ϑ^-1 does not prove such divergence. No counterexample to the
actual normalized moving-cell estimate was obtained.

## P10. Full geometry/field costs and the residual decision

Let V_r be the explicit untuned ambient velocity from P2.
The physical velocity after T_u is

 W_r=(∂u T_u[u_r]+DT_u V_r)∘T_u^-1.                    (P10.1)

All complete wall pieces occur: housing, rounded outer mouth,
channel wall, rounded inner mouth and cavity/control support.
For each spatial order j, the product/inverse jet recurrences
applied to (P10.1), with U_r,U_rs from P5, give W_(r,j).
The full normal cost is bounded by
Σ_(l=0)^j binom(j,l)||D^l W_r|| ||D^(j-l)ν_D||.
Normal derivatives use the same positive-gradient charts;
the rounding may cost powers of h^-2, which remain in the table.
The surface area derivative is div_Γ W_r times actual dS.

For a finite path of length A, let v_j bound the full spatial
j-jet of its velocity. Its flow satisfies B1≤exp(A v1).
For j≥2 the complete derivative recurrence is

 Bj(s)≤exp(sv1)∫_0^s
       Σ_(partitions π of {1,...,j}, |π|≥2)
          v_|π| Π_(E∈π) B_|E|(u) du.                  (P10.2)

Reverse the path for the inverse map; compose with the base maps
using the same partition rule. Parameter derivatives use the
already paid mixed jets. This gives each fixed C^j path, inverse,
normal and area cost. No infinite sum is asserted.

Choose r_u also below the fixed multiple of h³ allowed by the
base control margin. The circular radii are at least ℓ_min h/(4k)
after the strip shrink, and the complete rounded reach is at
least c_geo' h²/k: use the local scaled two-gradient charts,
the tube curvature and the positive nonlocal sheet separations,
as in native428 P7. The fixed-support controls have size O(h³)
in C² and preserve those bounds. The material is isotopic to
the original one, so it retains path-connected material,
connected complete boundary, connected own exterior and its
genus. It stays strictly separated from B by the paid gap.

If normal regraphs are wanted, subdivide a path into pieces
shorter than both log(5/4)/(1+v1) and
r_re/[8(1+v0)], with r_re=c_geo' h²/(8k).
Each piece has invertible nearest-normal projection and the
height and derivative margins of native428 P7. Applying the
inverse differentiation recurrence pays its full C^j regraph.
This avoids squeezing a finite migration into one initial
microscopic graph chart.

The COMPLETE weak inverse, after the root, is also explicit.
For a full forcing solve the constrained background problem
with zero moments, then add the three lifts to cancel its
moment multiplier. Formula (P4.4) and
||Z^-1||≤Γ_h/ϑ² give the safe bound

 M_full≤M+sqrt(3)M² Γ_h/ϑ²,                            (P10.3)

in the declared local pulled norm, with physical norm
conversion factors from the ambient chart recorded separately.
Local elliptic estimates using this inverse, the actual atlas,
and coefficient jets pay all finite field and conormal
seminorms on their OWN collars. No continuation into a material
region is obtained from (P10.3). The outer analogue uses K_B
and (P7.1)–(P7.3), including the new q_B after the output.

Finally fix an actual starting τ and let e=||R_h(τ,0)||_X.
Define the source predictor from this actual residual, not
from a reset seed:

 R_pred(a)=R_h(τ,0)+R_src(τ,a)-R_src(τ,0),
 R_src=Obs(U_B-S).

Since R_h=R_src-Obs E_h,

 R_h(τ,a)-R_pred(a)=-∫_0^a Obs Ξ_h(τ,b) db.             (P10.4)

This proves (S15), and also the whole-path upper estimate
sup||R_h||≤sup||R_pred||+|a*|sup||Ξ_h||. If using only
Ξ_h at zero, add |a*|² sup||∂aΞ_h||/2; P6 supplies a
finite explicit bound for this derivative after subtracting
the source second derivative.

There are two separate unresolved alternatives.

1. For the specified carried-row lift, the ACTUAL source
   predictor must itself decrease by the desired amount.
   No linked W_B cancellation proves that here. R41's
   frozen-row diagnostic explains why that cannot be
   silently inherited from N58's original source law.
2. Even if an alternative target-tracking row law supplies
   that predictor gain, its same-positive-h physical
   discrepancy still needs (S13)/(P8.10), its actual
   differentiated geometry, and the old-h strip/cost tests.
   Any continuation of the post-ordinary U_B to the housing
   required by that row law must be paid on its actual
   domain; R44 and native b0d83's different scope do not
   supply it for a moving nonaxisymmetric outer wall.

The missing target-following input can itself be written precisely.
If a NEW actual continued family W_(τ,a) on the complete required
housing exterior has independently been proved, define
g_a^mat=(∂a W_(τ,a)+V_C·∇W_(τ,a))|Γ_(τ,a).
At a grid node, a target-adapted ordinary row would have derivative

 (R_p)_a=σ_p s²{ J_a (Re g,Im g,cosφ)^t
                    +J(Re g_a^mat,Im g_a^mat,0)^t},     (P10.5)

with fixed perturbation and feedback rows treated by their actual
specified laws. Here ∂a W must be the continued ACTUAL shape
derivative -E_B(q_B f_B), not an independently assigned density.
The corresponding new entry and calibration are

 ξ_p,a=(I-ξ_pξ_p^t)(R_p)_a/|R_p|,
 β_p,a=μ^-1[R_p·(R_p)_a/|R_p|²-3ℓ_p,a/ℓ_p].            (P10.6)

The mixed derivative includes ∂τ of every term in (P10.5),
including the new q_B, housing motion and area. The saddle,
root, load and Gram formulas proved above would retain these
terms if those row/geometry data were supplied; they do not
create g_a^mat. On this alternative the scalar cancellation
reads ∂a log[A_prop/|R_p|]=O(h), not ∂a log A_prop=O(h).
Thus even the improved propagation calculation does not supply
the missing post-ordinary target trace. Equations (P10.5)–(P10.6)
are required data identities, not an assertion of their actual
continuation or derivative price.

Neither the old C0 tolerance nor selecting a smaller damping
step certifies a prescribed net contraction. For instance,
a damping bound obtained from the present price can have
size at most a constant times eϑ divided by geometric
coefficients; there is no certified source gain at that
size. This is a deficiency of the available certificate,
not a lower bound on all physical controls.

There is also an exact check specific to the literal appended
ordinary segment: our C,R_p,γ_p,f_C and their a lift do not
depend on its parameter v. Therefore E_h and Ξ_h for this
correlated lift are the same throughout that segment, while
the actual outer field and observed residual change. No
proportional law between ||Ξ_h|| and that new residual is
created by the construction. We do not assert Ξ_h is nonzero.
For the separate independent outer ray, ∂a E_h is exactly
zero instead, because its inner source has not moved.

The nontrivial new calculation retained from this probe is
the actual mixed root/source price, its signed error
decomposition with the normalized moving-cap test, and
the exact length-scalar cancellation (P9.2) leaving an
explicit cut/mouth obligation. The main relative
transmission/renewal arrow remains unproved. This is the
end of the authorized bounded round, not an automatic
successor or a native verification.

===== END P.md =====

===== BEGIN RESULT.md =====

# N59 result — explicit mixed transport, relative renewal still unproved

execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED / BOUNDED_PARTIAL_RESULT.
No fact_submit, native acceptance, new actor or automatic successor.

The probe derives the complete fixed-positive-h derivative of the physical
source, and its mixed base/ordinary derivative, on the literal N58 input.
The full six-root derivative, moving moment density, original load, every
Gram cross term, physical third coefficient, passive interpolation,
background, moving mouths, actual normals/areas and new q_B are retained.
The observer remains the full master X/Y+ annuli and complete complex FF4.

There is an explicit source-law choice. The executed independent ordinary
outer ray fixes D, so its inner-source derivative is exactly zero. To test
nontrivial source renewal we construct a correlated lift of that same
outer profile: move the housing by a specified normal graph, transport
the existing centerlines with normal ends, retain the real rows in a,
recalibrate each radius by its actual length, recompute the full real A,
and continue the same six roots. At a=0 it is exactly the N58 state.
The base interval includes N58's nonaffine ordinary output (D_1,B_+);
no affine replacement or reselected n/h is used. This new lift is not
misidentified as the already executed independent outer ray.

The paid derivative bound is (S10)/(P6.2)–(P6.3). Its constants are
defined by the full complementary saddle, explicit geometric coefficient
jets, root inverse, fixed observer map and full Gram margin. It is uniform
on the supplied compact interval at the old h. The conservative first
derivative certificate includes ϑ^-1, ϑ=h³exp(-μ/h); the mixed certificate
can contain ϑ^-2. The strip width is given by explicit old-h inequalities
and may be very small. These are upper bounds, not evidence of an actual
lower-price obstruction.

The exact missing error is

 Ξ_h=∂a[U_D-(V+Hc)]
    =B_h,a+Δ_a c+Δ c_a+Hhat_a z+Hhat z_a,

where Δ=Hhat-H, z=chat-c and z_a is the full load/Gram/root expression
in S13. Equation P8.10 states a sufficient normalized aperture/background
test for |a*| sup||Ξ_h||≤(qbar-q)e. Native428 C0 error does not pay that
test. A source-predictor gain for the carried rows is also not proved:
transporting old rows does not automatically track a changed outer field.
Both missing arrows are stated, rather than hidden in a new input class.

A useful new refinement is proved in P9. In fractional-arclength tube
coordinates, subtracting (ℓ_a/ℓ) times the original form leaves relative
O(h) principal coefficient derivatives; P9.2m gives the mixed identity.
The calibrated scalar propagation prefactor has ∂a log A_prop=O(h).
The removed term becomes a moving cut-flux term when the test couples
to the full receiver. Its normalized matching through the moving
rounded mouths, the differentiated cap masses and background remain
unpaid. The scalar cancellation is not promoted to a full transmission
derivative estimate.

The literal N58 input is AUTHOR, not a new verified predecessor.
This result uses native428 at its one-path scope, native9c for the
complete fixed-space shape/conormal mechanism, nativeac6 for the
ordinary outer profile/chart, and the native source/Green foundations
at their recorded scopes. It does not inherit N58's first-return claim
as mathematical truth and does not re-prove it here.

Route worth continuing: **yes**, narrowly. The highest-value next task is
the normalized moving-cut/rounded-cell estimate after the exact scalar
length cancellation, on a specified actual row law. For target-following
rows after B_+, the actual new-field continuation and row-direction
transport must be supplied separately. Repeating a finite C0 handoff,
shrinking h after the output, or quoting smooth dependence is not a repair.

The original exact distinct legal equal-FF4 CB pair remains unproved.

===== END RESULT.md =====

===== BEGIN SOURCE_LEDGER.md =====

# Source and reading ledger — N59

All source identities below are scoped. A fetched full payload does not
mean every line of its proof was reread this round. Only native facts
are correctness predecessors; author packets and advice remain leads.
No new external published result is used.

| Source | Status and actual use/read scope |
|---|---|
| TASK.md and PARALLEL24_COMMON.md | Read completely; bounded mixed derivative probe, no gate, no successor. TASK_AT_START.md preserves the assignment. |
| PROBLEM.md | Complete fixed physics read. No extra data, source freedom, deleted walls, changed FF4 or changed CB class. |
| OPERATOR.md, expert_guidance/GUIDANCE.md | Newest current activation/capacity/direction entries read; older conflicting history is not an instruction to restart another project. |
| Pinned PHAROS_LONG_TERM_TASK.md | Complete task read, including the final report, unresolved-arrow and archive rules; SOURCE_INDEX.md read at current carrying-object/native-source/primary-source scope; reading ledger read completely. |
| 428d11a65fe08077 | Fresh full native S/P retrieved. Complete statement and P2–P4, P6–P7 read for base complement, same roots, exact source identities, moving-moment saddle and complete finite costs. P1 sealed kernel mechanism consulted through the statement and N58 SP2. No derivative or rectangle theorem imported. P5 cell conclusions used only through the accepted statement. |
| 9c6765dbbdd8695f | Fresh full native S/P retrieved. I§1 and II.1–II.4 read for full fixed-space inverse, physical shape derivative, H4 difference estimates, scalar conormal and actual area/normal. Its generic transversality theorem is not used. |
| ac6edaca56e3ddfa | Fresh full native payload retrieved; complete statement read, particularly S5 and S7–S9. Only the once-selected real outer profile, independent full outer chart and response neighborhood are used; no new invariant-class return is inferred. |
| affc6ad13adab66d | Fresh full payload retrieved. Initial fixed finite source/cavity/row/root scope recalled from its statement and exact N58 binding. No new derivative is attributed to its finite two-step result. It is ancestral context, not a proof of the new rectangle. |
| be009316fe50f7a8 | Fresh full payload retrieved; original cavity/control/cell definitions checked against native428 and N58. Its normalized transfer conclusions are used through accepted428. No claim of fresh whole-proof re-verification. |
| edce6d1507222d53 | Fresh full payload retrieved; statement §1 read for complete Green/source/FF4 conventions. The derivative proof uses the exact identities already instantiated in native428 P6. No rotation-rigidity assertion is used. |
| N58 GM dbc4ce94a3ff8ca4 | Exact native GM entry retrieved; S read completely. P SP1–SP6, HP2, HP4–HP5, HP8 read, with endpoint/derivative-relevant cost and source passages. Entire S/P frozen locally as literal input data, not accepted conclusions. No claim that the whole N58 proof was newly independently reviewed. |
| N52 GM bdabfa615b6a7b8c / own round52 files | S read completely; P1–P4 read at radius-following geometry, moving moments, forced weighted argument and interpolation. AUTHOR method only; its O(h) radius derivative is not used for ordinary macro motion. |
| R41 GM 9579819e9882a466 | Fresh complete entry retrieved; P6–P7 read exactly, exposing frozen-row target mismatch, actual length calibration, changing directions, same six roots and the old-h quantifier. AUTHOR awareness only. |
| R44 GM d1c2c6b5a40b0949 | Fresh complete entry retrieved; statement/heading scope and P4–P5 read for actual continuation dependence. Its spectral screening is not used; no deep continuation is granted to B_+. |
| sub65 MOVING_JUNCTION_SOURCE_AUDIT.md / GM ebe6d0dab918446b | Full advisory report read, with truncated curvature/cell passage reread separately. Its warning about O(1) form derivatives motivated P9; its advice is not a theorem. |
| N51 GM f5fca17ac1a253e4 | Fresh entry read; the scalar C0/derivative countertest is reconstructed inside P9, not used as a fact. No physical counterexample is claimed. |

Native source strings are preserved in sources/. N58 files are preserved
unchanged. SOURCE_BINDINGS.json and CHECKSUMS.sha256 record actual hashes
and exact native/evidence comparisons after assembly. Terminal archive
LF differences, if any, are recorded rather than silently called exact.

The new proof does not use CDN analytic continuation, Rüland–Salo Runge,
N50 price, N52 derivative transfer, N55 tangent asymptotics, any helper
opinion, or N58 finite qualification as a black-box mathematical input.
The source-family physical statement is explicitly conditional on its
literal supplied structural data passing P1. No new field continuation
through the moved outer wall is assumed or constructed.

===== END SOURCE_LEDGER.md =====

===== BEGIN COST_PARAMETER_LEDGER.md =====

# N59 source, parameter, domain and cost ledger

## Quantifiers and order

1. Keep the original k,d,p and master X/Y+. Read the literal N58 data:
   δ,T,n, every row/route/extension/control, the one positive h, and its
   actual final ordinary height. Nothing in this list is reselected.
2. The original source parameter λ and appended ordinary parameter v
   are base labels only. One smooth concatenation τ is optional.
3. Choose the explicit housing lift (S2), a fixed real row law
   R_p(τ,a)=R_p(τ), and its normal-ended CENTERLINE flow. Rebuild circular
   tubes using actual lengths. This specifies the new a derivative.
4. First select a_geo from positive smooth-housing, outer-chart, route,
   control and observation margins. Select the sealed source Gram and
   passive strip from the actual complete source derivatives.
5. At the old h, select the saddle/root neighborhoods and a_h using
   P5.1–P5.5. The latter may depend strongly on h and ϑ. The positive
   interval is a finite-cost existence conclusion, not an affordable
   macroscopic migration claim.
6. All price suprema are over that SAME compact strip or finite
   overlapping local charts. Derivative bounds at a=0 are uniform over
   the entire supplied original interval and appended ordinary segment.
7. A proposed a* must meet |a*|≤a_h, the full geometry/field/regraph
   budget and the actual residual tests. Neither n nor h is changed
   if those tests fail.

## Complete retained source

| Object | Value/update | Where priced |
|---|---|---|
| Original load | coefficient-one fixed physical plane; full sphere load L_p constant in pulled charts | P4.4, P6.1 |
| Rows | real full R_p(τ); ∂a R_p=0 by the stated lift, original ∂τ R_p retained | P3.1 |
| Endpoints/routes | actual moving housing normal ends; fixed a-entry directions; original τ entry motion retained | P2.1–P2.2 |
| Radius/calibration | r=ℓh(1+hβ), β=log(|R|/(cell·ℓ³))/μ | P2.3; no old length/radius substitution |
| Full cell | same complete disk/half-space cell constant; all higher modes kept | native428 exact scope; no derivative cell law inherited |
| Root | original six real equations; all components occupied | S7, P4.7, P5.3 |
| Passive coefficient | ρ from full load and complete radiation norm | P3.2 |
| Real target A | complete symmetric interpolation with actual third equation | P3.3 |
| Physical coefficients | chat=Mhat^-1 bhat, three actual entries | S8–S9, P6.3 |
| Gram | all entries; both first and four mixed products | S8–S9, P8.3 |
| Background | full complementary v_h; compare its derivative with moving V_a | P4.4, P8.9 |
| Volume moment source | actual pushed densities; all derivative sources cancel in U_D | P4.1, P6 |
| Norm/domain | unchanged complete exterior annuli and full complex FF4 | P6–P7 |

## Price definitions and dependencies

| Symbol | Recipe | Allowed dependence / limitation |
|---|---|---|
| v_(r,j), v_(rs,j) | explicit active-function velocity, 2-by-3 gradient solve, cutoff/rounding jet algebra | finite geometry and h; no field or desired residual |
| r0,b0,W | moment right inverse, complete form norm, native base complementary inverse | same design and complete complement |
| M | P4.3 plus saddle Neumann neighborhood | no inverse of small Schur block |
| k_r,k_rs | derivatives of actual form and actual moment densities | finite geometric coefficient jets |
| J_*,F_r,F_rs | base six-root inverse; P5.2b partial Schur majorants | all six coordinates, actual A derivatives |
| U_r,U_rs | P5.3 | explicitly pays root derivatives |
| K_r,K_rs | P5.4 | all root/geometry mixed terms |
| C_obs,C_b,c_F | fixed sphere outgoing/trace/point-evaluation maps; c_F=1/(4π) | fixed k and observer; no angular truncation |
| H_*,g_h,C_c | P5.5 physical column and complete Gram margin | actual finite h, no zero third coefficient assumption |
| P_a,P_τa,P_aa | P6.2–P6.3 | uniform base parameter, includes ϑ^-1 and possibly ϑ^-2 |
| K_B,b^B_r,b^B_rs | full outer inverse and matrix coefficient jets | whole ordinary outer chart; pre-n outer physics |
| O_a,O_τa | P7.3 | current physical outer field |
| M_full | P10.3 | all three moments plus full complement, includes ϑ^-2 |
| Scalar q, physical dS | P7.1–P7.2 and P10.1 | normals/area never frozen |
| Full C^j maps and inverse | P10.2 plus root/control compositions | every fixed j; no infinite summability |
| Regraphs | subdivision by reach and actual C0/C1 velocity | positive old-h reach; no free initial chart |
| Conormal higher jets | full inverse + local coefficient/atlas elliptic recurrence | every fixed finite order; no common analytic width |

## Actual missing terms and sufficient tests

Let δ0=||Hhat-H||, δ1=||∂a(Hhat-H)||, β1=||∂a(v_h-V)||.
The complete signed defect is Ξ_h in S13, not an arbitrary source norm.
P8.3 gives explicit CΔ0,CΔ1 so
||Ξ_h||≤β1+CΔ1 δ1+CΔ0 δ0.

For the normalized material aperture derivative the missing quantities
are ε1 (sum of derivative cap-mass errors) and d0 M1 (derivative
variation weighted by cap diameter), with the shape/source kernel
derivatives Ka0,Ka1. The background derivative density is separate.
All have an exact same-root definition in P8.5–P8.9.

At the frozen h, sufficient physical error contraction requires
P8.10, or the smaller SIGNED test |a*|sup||Ξ_h||≤(qbar-q)e.
It also requires an actual source-predictor decrease. No available
native constant certifies either of these for this carried-row lift.
No lower bound refuting them is proved.

The tube interior length-scalar cancellation and scalar prefactor rate
are paid in P9.2/P9.2m/P9.3c. A normalized derivative estimate for the
matching moving cuts, complete forced receiver and rounded cells is
the next unresolved analytic step. A target-following alternative row
law additionally requires actual new-field continuation/trace data,
new entry-direction derivatives and their real full geometry.
Their exact additional row, entry and length-calibration derivatives
are P10.5–P10.6; the carried-row theorem does not assume them.

## Exact preservation

The entire N58 source curve is the a=0 edge. Its appended ordinary
ray is the a=0 edge with D,C,rows,routes,roots fixed and the literal
nonaffine outer b_A(T)+v a_R f. No executed segment is replaced by
the new correlated a lift. No affine reseed, changed n, changed h,
extra cavity/control, discarded Gram coefficient, old q_B or changed
observation domain occurs.

===== END COST_PARAMETER_LEDGER.md =====

===== BEGIN PARAMETER_LEDGER.json =====

{
  "execution_backend": "PHAROS",
  "worker": "stage11n",
  "round": 59,
  "status": "AUTHOR_UNVERIFIED_BOUNDED_PARTIAL_RESULT",
  "frozen_parameters": ["k", "d", "incident coefficient 1", "delta", "T", "n", "h_star", "all N58 base rows/routes/extensions", "six controls", "original moments", "master X and Yplus"],
  "base_parameter": {
    "source": "literal lambda in [0,1]",
    "ordinary_appendix": "literal v in [0,1], D=D1 and outer height b_A(T)+v a_R f",
    "optional_combined_parameter": "smooth flat concatenation tau; no state changed"
  },
  "new_parameter": {
    "symbol": "a",
    "outer_height": "b_tau+a f",
    "housing": "Y_tau+a f_C nu_Ctau",
    "rows": "R_p(tau,a)=R_p(tau)",
    "routes": "normal-collar centerline flow, fixed near cavity/control supports",
    "radii": "actual ell_p h_star (1+h_star beta_p)",
    "root": "same six Re Z=vartheta^2 A equations",
    "base_binding": "identity at a=0 including the actual nonaffine last output"
  },
  "strip_tests": [
    "normal housing/outer graph and gap/support tests P2",
    "source full Gram and passive positive margins P3",
    "root radius and saddle Neumann inequalities P5.1-P5.2",
    "all partial Schur and mixed root majorants P5.2b-P5.4",
    "physical full Gram test P5.5",
    "positive full geometry and regraph tests P10"
  ],
  "derivative_price": {
    "first": "S10 and P6.2-P6.3",
    "mixed": "P6.2-P6.3 with r=tau,s=a",
    "second": "P6.2-P6.3 with r=s=a",
    "outer": "P7.3",
    "h_dependence": "first certificate includes vartheta^-1; mixed/second can include vartheta^-2 plus geometric jet factors",
    "uniformity": "whole supplied compact base interval at the same fixed positive h; local a strip may depend on h"
  },
  "relative_test": {
    "signed_term": "Xi_h in S13",
    "sufficient_rate": "P8.10",
    "physical_step": "|a_star| sup_segment ||Xi_h|| <= (qbar-q) e_actual_before",
    "source_gain": "must also prove source predictor decreases; not supplied by carried rows",
    "status": "UNPROVED_AT_FROZEN_H"
  },
  "new_internal_calculation": ["exact fractional-arclength length-scalar cancellation P9.2", "mixed identity P9.2m", "calibrated scalar prefactor derivative O(h), P9.3b-P9.3c"],
  "forbidden_substitutions_excluded": ["reseeded affine output", "new h after handoff", "free density/load", "deleted third coefficient", "discarded Gram terms", "old q_B", "differentiated C0 theorem", "unknown new-B continuation"],
  "fact_submit_count": 0,
  "mathematical_computation_count": 0,
  "new_actor_count": 0,
  "automatic_successor": false
}

===== END PARAMETER_LEDGER.json =====

===== BEGIN SELF_AUDIT.md =====

# N59 self-audit — author checks, not independent verification

The authorized deliverable is one bounded S/P/RESULT with a source,
parameter and cost ledger, followed by a natural round report. It
does not authorize a native gate. This packet remains AUTHOR.

Checks made on the final argument:

1. The a=0 edge is the literal input. The appended output retains
   B[b_A(T)+a_R f] and D_1 at its old six roots. It is not reseeded
   as an affine body. The genuine outer-only ray has zero inner
   derivative; the additional correlated lift is explicitly separate.
2. All physical fields are solved for the same coefficient-one plane.
   The original load is constant only as a weak sphere functional;
   its reduced load bhat changes with the actual lifts.
3. The saddle sign is [B,-L^t;L,0]. Its lift multiplier is Z and
   its complementary multiplier is -b_h. The moving moment derivative
   and every control/geometry mixed term are retained.
4. Root and coefficient derivatives were checked by differentiating
   their exact equations. All nine Gram entries and all four mixed
   products remain. The physical third coefficient is not prescribed.
5. The price is closed in geometric jets, accepted inverse data and
   fixed observation constants. It is uniform in the base parameter
   but contains explicit unfavorable h factors. It is not claimed
   small, uniformly affordable, or evaluated numerically.
6. The exact signed discrepancy contains both normalized lift and
   moving-background derivatives. The aperture formula differentiates
   kernel, cap transport, physical area and same-root trace.
7. The tube form was recomputed in fractional arclength: axial
   coefficient r²/ℓ=ℓ ε_r², transverse coefficient ℓ, mass ℓr².
   Both the single and mixed scalar-length subtractions are exact.
   The scalar prefactor expansion is only an explicit elementary
   calculation; it is not the derivative of a PDE asymptotic.
8. Scalar-length cancellation has a cut-flux term for nonzero cut
   tests. No homogeneous receiver estimate is applied to a forced
   differentiated field. The normalized mouth/cell step is unresolved.
9. The scalar conormal transport q∘Ψ=|DΨ^-tν0|∂ν0(U∘Ψ)
   is kept separate from the physical area determinant. The new q_B
   and reference-vector normal profile occur in the actual response.
10. The observer is unchanged. No new outer continuation through C is
    inferred. A target-following row law after B_+ would require that
    separate actual input; the frozen-row law is not called tracking.
11. Exact coefficient error differentiation yields P8.3–P8.4 with
    δ0δ1 bounded using δ0≤1, not by assuming δ1 small.
12. The proposed step is compared to the actual old residual by
    P10.4. Two unresolved conditions remain: source-predictor gain
    and the relative signed discrepancy. Their failure to follow from
    known bounds is not an impossibility theorem.

The N51 smooth scalar countertest was recalled and reconstructed.
It refutes only C0-to-derivative inference. No physical counterexample
to the normalized moving-cell estimate was found.

No fact has been added to the graph. No whole independent review has
been received for this packet. No original exact CB endpoint, H renewal,
uniform derivative transmission, invariant iteration or summable limit
is asserted. Hash/byte checks validate publication identity only.

===== END SELF_AUDIT.md =====

===== BEGIN STATE_DELTA.json =====

{
  "execution_backend": "PHAROS",
  "worker": "stage11n",
  "round": 59,
  "mathematical_status": "AUTHOR_UNVERIFIED_BOUNDED_PARTIAL_RESULT",
  "direct_native_predecessors": ["428d11a65fe08077", "9c6765dbbdd8695f", "ac6edaca56e3ddfa"],
  "source_foundations_exact_scope": ["edce6d1507222d53", "be009316fe50f7a8", "affc6ad13adab66d"],
  "literal_author_input": "dbc4ce94a3ff8ca4",
  "new_fact_ids": [],
  "first_derivative_formula_and_uniform_fixed_h_price": "author derived",
  "mixed_six_root_and_physical_source_formula": "author derived",
  "actual_output_preserved": true,
  "ordinary_ray_and_correlated_lift_distinguished": true,
  "normalized_derivative_transmission": false,
  "residual_relative_source_remainder": false,
  "renewal": false,
  "exact_CB_endpoint": false,
  "route_worth_continuing": "yes",
  "recommended_next_step": "Price the normalized moving-cut/rounded-cell and background derivatives after P9 scalar cancellation, for an explicitly specified actual row law.",
  "fact_submit_count": 0,
  "new_actor_count": 0,
  "mathematical_computation_count": 0,
  "automatic_successor": false
}

===== END STATE_DELTA.json =====

===== BEGIN DEPENDENCY_GRAPH.mmd =====

flowchart TD
  F428["native428: one supplied path, full complement/root/source C0"]
  F9c["native9c: full physical shape and conormal calculus"]
  Fac6["nativeac6: ordinary outer profile and chart"]
  N58["N58 literal AUTHOR data; qualification not assumed verified"]
  Geo["P1-P3: explicit correlated a lift at old n,h"]
  Saddle["P4-P5: complete saddle, moments and six roots"]
  Price["P6-P7: exact source/residual derivatives and finite uniform price"]
  Defect["P8: signed Xi and normalized cap/background test"]
  Cancel["P9: exact scalar length cancellation and cut flux"]
  Gap["Unproved: predictor gain and relative normalized mixed error"]
  F428 --> Geo
  N58 -. input data only .-> Geo
  F9c --> Geo
  Fac6 --> Geo
  Geo --> Saddle
  Saddle --> Price
  F9c --> Price
  Price --> Defect
  Geo --> Cancel
  Defect --> Gap
  Cancel --> Gap

===== END DEPENDENCY_GRAPH.mmd =====

===== BEGIN SOURCE_BINDINGS.json =====

{
  "execution_backend": "PHAROS",
  "worker": "stage11n",
  "round": 59,
  "utc": "2026-10-23T11:25:00.984Z",
  "plan_id": "42a9629c5bbaa433",
  "sources": [
    {
      "file": "sources/428d11a65fe08077.native.json",
      "bytes": 71244,
      "sha256": "d4772461804589f7f7b829943c6e4458130253e01dae95b048ada7cc5616ada5"
    },
    {
      "file": "sources/428d11a65fe08077_proof.md",
      "bytes": 58204,
      "sha256": "ce89355f0ad437f3ba2627ec88039cbdfc8a954ca44523cb5f88a0e4b10ed8d6"
    },
    {
      "file": "sources/428d11a65fe08077_statement.md",
      "bytes": 11580,
      "sha256": "2c89e75be1b9d20f625742923f2c7d9a74fe770725f36e4e181e8a6c10e0a23c"
    },
    {
      "file": "sources/9c6765dbbdd8695f.native.json",
      "bytes": 157702,
      "sha256": "2b809c1756e985e76a151257e2d52e66a188c1015179d286dfe5afa68ca27141"
    },
    {
      "file": "sources/9c6765dbbdd8695f_proof.md",
      "bytes": 146675,
      "sha256": "10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07"
    },
    {
      "file": "sources/9c6765dbbdd8695f_statement.md",
      "bytes": 5280,
      "sha256": "43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b"
    },
    {
      "file": "sources/INTERFACE.md",
      "bytes": 10322,
      "sha256": "10ef3f80d24c4e39fd4021c3db5da07d2a8b6e53aeaaa210993d2fa8d5b08971"
    },
    {
      "file": "sources/MOVING_JUNCTION.native.json",
      "bytes": 1598,
      "sha256": "cce5f11339869c5a33aa995d6b01ae93efd31c47a48a2b870c6f2ea6f837bde1"
    },
    {
      "file": "sources/MOVING_JUNCTION_SOURCE_AUDIT.md",
      "bytes": 33023,
      "sha256": "2c757a97fa9896bc3acbec3963dedb5608b24cd3503a38bf9bb7a94c258a7a4d"
    },
    {
      "file": "sources/N51_COUNTERTEST.native.json",
      "bytes": 1651,
      "sha256": "79c6a33d186502c2d44caf0a9a7f3547b0e18e5ec20ca1a664b7d932c5e94206"
    },
    {
      "file": "sources/N52_P.frozen.md",
      "bytes": 34765,
      "sha256": "ae1d03ab5ae435d9e49d4f10dcd0db99e609c9291890a93b3c795e941fce2c24"
    },
    {
      "file": "sources/N52_S.frozen.md",
      "bytes": 9934,
      "sha256": "fee573dea110428b0bb7b34eb1d1a75c4a51dddd98bd2b227952bcd4eab3564c"
    },
    {
      "file": "sources/N58.native.json",
      "bytes": 155975,
      "sha256": "74c811be2e031b81ea8e4dac5b3a753981103e0a012b6242321019f0b8431f71"
    },
    {
      "file": "sources/N58_P.frozen.md",
      "bytes": 78964,
      "sha256": "b8c40f16653b664431a403a1c51df71f3e67a3b8f06a510aa9f191520405352b"
    },
    {
      "file": "sources/N58_S.frozen.md",
      "bytes": 23979,
      "sha256": "e3f7eb616bf901a2dcc17a6f9711a51ec0b425ef2d3054eba4ca5e967bf98d9c"
    },
    {
      "file": "sources/PARALLEL24_COMMON.md",
      "bytes": 3847,
      "sha256": "1f8f372a744dede9a94039c04967f28f24f8956c5cb0710a13ddae0fe3bf73b9"
    },
    {
      "file": "sources/R41.native.json",
      "bytes": 65800,
      "sha256": "c4094b817dba8255a803384b39a67ada3308ae3a990b2d83f15bec3fedac5f7f"
    },
    {
      "file": "sources/R44.native.json",
      "bytes": 41639,
      "sha256": "9be56b1ae7d33854984294295a949904cece7cf271fce8650e69043e77d7330f"
    },
    {
      "file": "sources/ac6edaca56e3ddfa.native.json",
      "bytes": 63016,
      "sha256": "135698a1b901f3010d46b62bd471a7f20b167387290598fbc8ba378c3510e434"
    },
    {
      "file": "sources/affc6ad13adab66d.native.json",
      "bytes": 64482,
      "sha256": "a63312a7b5bb895c4e89611ef61c9987f8e98e4c02ecad3ea68983fb38d08568"
    },
    {
      "file": "sources/be009316fe50f7a8.native.json",
      "bytes": 61898,
      "sha256": "e46b4c317ee64bc62bb70dd5a75bdd4b40aedb90dbc7ff8c7dae63094cbd8697"
    },
    {
      "file": "sources/edce6d1507222d53.native.json",
      "bytes": 63711,
      "sha256": "1347f4ab98b2634505376ebe4c3b1ebc68e2431f6c430637d3cdbbd84cc6db43"
    },
    {
      "file": "sources/edce6d1507222d53_proof.md",
      "bytes": 46107,
      "sha256": "83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387"
    },
    {
      "file": "sources/edce6d1507222d53_statement.md",
      "bytes": 14252,
      "sha256": "5cd392a9313ab6815e2f6c2d8082c87d92a1161dd86f15cd148797ab2009618b"
    }
  ],
  "author_bindings": [
    {
      "file": "sources/N58_S.frozen.md",
      "original": "../round58_preflight/S.md",
      "sha256": "e3f7eb616bf901a2dcc17a6f9711a51ec0b425ef2d3054eba4ca5e967bf98d9c",
      "exact": true,
      "native_GM_id": "dbc4ce94a3ff8ca4",
      "native_evidence_contains_exact_file": true,
      "native_evidence_contains_terminal_LF_trimmed": true
    },
    {
      "file": "sources/N58_P.frozen.md",
      "original": "../round58_preflight/P.md",
      "sha256": "b8c40f16653b664431a403a1c51df71f3e67a3b8f06a510aa9f191520405352b",
      "exact": true,
      "native_GM_id": "dbc4ce94a3ff8ca4",
      "native_evidence_contains_exact_file": true,
      "native_evidence_contains_terminal_LF_trimmed": true
    },
    {
      "file": "sources/N52_S.frozen.md",
      "original": "../round52_source_derivative/S.md",
      "sha256": "fee573dea110428b0bb7b34eb1d1a75c4a51dddd98bd2b227952bcd4eab3564c",
      "exact": true
    },
    {
      "file": "sources/N52_P.frozen.md",
      "original": "../round52_source_derivative/P.md",
      "sha256": "ae1d03ab5ae435d9e49d4f10dcd0db99e609c9291890a93b3c795e941fce2c24",
      "exact": true
    }
  ],
  "core": [
    {
      "file": "S.md",
      "bytes": 14550,
      "sha256": "dbe8290e1f5cf7feee5b336fc773bc54d0f14e2fc4b1830001283de2591dddbb"
    },
    {
      "file": "P.md",
      "bytes": 44845,
      "sha256": "317237f36aa86fc1d6bf743875d54872adc4104aa1c858c400576c3acf713467"
    },
    {
      "file": "RESULT.md",
      "bytes": 3928,
      "sha256": "e6ceb69fef26db84fd9a4e000e3ca9a4fc64a5051b28f981581017f85d4ba977"
    },
    {
      "file": "SOURCE_LEDGER.md",
      "bytes": 4852,
      "sha256": "9e567a9ab3c34e65cff48e4642deaad37df643a822fc5248d45778ae20332b72"
    },
    {
      "file": "COST_PARAMETER_LEDGER.md",
      "bytes": 6465,
      "sha256": "ef157669ba560d197fa78861fec8c41f3ff176c506cc1d926006f7aaf49424ef"
    },
    {
      "file": "PARAMETER_LEDGER.json",
      "bytes": 2570,
      "sha256": "cbdf51c0ff54bfded654e71cc9f5a1e8aa826e6ac73e8e2fda67c10324bbe044"
    },
    {
      "file": "SELF_AUDIT.md",
      "bytes": 3409,
      "sha256": "e2513ce7dd27edabae6f038b6e3f5a094050a6fbcb3a882839686139fdc364fd"
    },
    {
      "file": "STATE_DELTA.json",
      "bytes": 1113,
      "sha256": "f7ea1828ed8c4ed4ddc54d9eef2c9f8f4aec482d32097ea3264105d0c1300f4e"
    },
    {
      "file": "DEPENDENCY_GRAPH.mmd",
      "bytes": 849,
      "sha256": "66d823aa0065008ee7784309e82fb26203a7b6b7696d8ed086095be767469a99"
    }
  ],
  "native_text_bindings": [
    {
      "fact_id": "428d11a65fe08077",
      "field": "statement",
      "file": "sources/428d11a65fe08077_statement.md",
      "exact": false,
      "plus_one_lf": true,
      "same_after_terminal_lf": true,
      "native_sha256": "7e4af8f44f67fa6e374d7387dce97b9df0ff25de1d6e8deb4007c40e1acb7959",
      "file_sha256": "2c89e75be1b9d20f625742923f2c7d9a74fe770725f36e4e181e8a6c10e0a23c"
    },
    {
      "fact_id": "428d11a65fe08077",
      "field": "proof",
      "file": "sources/428d11a65fe08077_proof.md",
      "exact": false,
      "plus_one_lf": true,
      "same_after_terminal_lf": true,
      "native_sha256": "084ee043b1aeb6e4eadfd6b31e90302bc275099f84cba26b79294618c96ffc09",
      "file_sha256": "ce89355f0ad437f3ba2627ec88039cbdfc8a954ca44523cb5f88a0e4b10ed8d6"
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "field": "statement",
      "file": "sources/9c6765dbbdd8695f_statement.md",
      "exact": false,
      "plus_one_lf": true,
      "same_after_terminal_lf": true,
      "native_sha256": "44f39687e9c199b56eecbdb2678304706b8adb65e1d4d79f620116de5e52896b",
      "file_sha256": "43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b"
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "field": "proof",
      "file": "sources/9c6765dbbdd8695f_proof.md",
      "exact": false,
      "plus_one_lf": true,
      "same_after_terminal_lf": true,
      "native_sha256": "97a559a42b877a5785208a902fbe93a592bc74be3041ef903f6262d15ec8ffe8",
      "file_sha256": "10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07"
    },
    {
      "fact_id": "edce6d1507222d53",
      "field": "statement",
      "file": "sources/edce6d1507222d53_statement.md",
      "exact": false,
      "plus_one_lf": true,
      "same_after_terminal_lf": true,
      "native_sha256": "6f74fe155a64a1abddeb29644dacd4e1a3ef9af27b1896790d77573f9b3a216d",
      "file_sha256": "5cd392a9313ab6815e2f6c2d8082c87d92a1161dd86f15cd148797ab2009618b"
    },
    {
      "fact_id": "edce6d1507222d53",
      "field": "proof",
      "file": "sources/edce6d1507222d53_proof.md",
      "exact": false,
      "plus_one_lf": true,
      "same_after_terminal_lf": true,
      "native_sha256": "c37d49abf0f66ee043de39d07b55b528c1b8dd1edb10a62bbf8ff248ec5f7196",
      "file_sha256": "83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387"
    }
  ]
}

===== END SOURCE_BINDINGS.json =====

