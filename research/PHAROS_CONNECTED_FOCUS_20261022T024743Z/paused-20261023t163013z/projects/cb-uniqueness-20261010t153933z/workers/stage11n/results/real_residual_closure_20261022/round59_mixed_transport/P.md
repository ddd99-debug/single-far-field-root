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
