# Queued rotation input: complete anisotropic response and endpoint tests

AUTHOR_RESEARCH / CHECKPOINT. Separate manuscript from PROOF.md and the
D006 countertest. ROOT_ROTATION_SOURCE_INPUT_001.md was read FULL. This is
a bounded test of that proposed specialization, not a newly selected root,
full-class reduction or inherited theorem acceptance.

## 1. Exact specialization and covariance: preparation, not an advance

Fix the original k,d,p. Let R∈SO(3) be a nonidentity rotation of FINITE
order, with Rd=d. Let a fixed lawful CB material D_1 be given and put
D_2=RD_1. We do not assume D_1 is R-invariant or that its whole SO(2)
orbit is physical. Assume its actual residual F=F_1-F_2 is nonzero for the
finite response test; no near-root is assumed or constructed.

The actual uniqueness problem gives

    U_2(x)=U_1(R^-1x),
    U_2(x;-θ)=U_1(R^-1x;-R^-1θ),
    F_2(θ;d)=F_1(R^-1θ;d).

Each identity is on the corresponding rotated true exterior. Since p is
R-invariant and rotations preserve the equation, walls and outgoing
condition, these are consequences of the same physical forward solve.
At x=-rd beyond an enclosing sphere, U_1(x)=U_2(x)=u_r EXACTLY. Thus
W(-rd)=0 and the exact b(r) in C2-004 is zero, not merely small.

Let V_j(r,θ)=U_j(-rd;-θ). Its incident part is the same for both members,
so reciprocity and the complete outgoing expansion give

    V_1-V_2=exp(ikr)F(θ)/(4πr)+O_Cm(r^-2).

Since u_r=exp(-ikr)+O(1/r),

    u_r(V_1-V_2)=F/(4πr)+O_Cm(r^-2).                 (1.1)

There is no angular plane factor multiplying a discarded scalar radial
remainder in (1.1). This is precisely why the axis identity helps. It does
not by itself control finite anisotropic additions.

## 2. A genuine finite anisotropic material and its complete small-body solve

Fix a smooth solid ellipsoid K centered at0 with positive definite quadratic
form Q, chosen so RQ R^-1≠Q. For a finite group one may choose Q outside
the finitely many proper linear commuting subspaces, so no nonidentity
group member preserves K. No change to the fixed background D_1 is implied.
For each finite r, put the first added body at x+εK, x=-rd, and the second
at x+εRK. Both have positive volume when ε>0 and lie in genuine common
fluid for sufficiently small ε. They need not be disjoint from EACH OTHER:
they belong to two different physical problems. Each is separated from its
own old material. Their analytic quadric surfaces share no relatively open
patch, since such equality would make their defining quadrics proportional
and hence, with the common level1, identical.

Here is a full trace-space construction, retaining orientation and higher
multipoles. On ∂K let S_K be the Laplace single layer with kernel
1/(4π|ξ-η|). It is an isomorphism H^-1/2→H^1/2. A direct energy proof is
useful: a surface density μ defines a bounded functional on the homogeneous
energy space dot H¹(R³), by the trace theorem and local Sobolev inequality.
The energy solution V of -ΔV=μδ_∂K satisfies

    ⟨μ,S_K μ⟩=∫|∇V|².

For every boundary test f∈H^1/2 choose a compact H¹ extension with norm
bounded by C||f||_H1/2. The weak equation implies
||μ||_H^-1/2≤C||∇V||₂. This proves coercivity as well as boundedness of
S_K; Lax–Milgram on the density space gives its inverse. The energy
solution agrees with the Newton potential by uniqueness in dot H¹.
Set σ_K=S_K^-1(1) and

    C_K=⟨σ_K,1⟩>0.

The equality with the energy proves positivity. Rotations preserve S_K and
its energy, so C_RK=C_K. This convention has C_(unit ball)=4π and
classical Newtonian capacity Cap(εK)=εC_K.

For either actual background use its COMPLETE outgoing Dirichlet Green
kernel G_j(y,z)=Φ_k(y-z)+H_j(y,z). After scaling the new boundary, the
exact sphere-free equation on ∂K is

    (S_K+E_(j,ε,x))τ_j=U_j(x+ε·),                    (2.1)

with the appropriate rotated surface for member2. It represents the
correction by -ε∫_∂K G_j(y,x+εη)τ_j(η)dS_η. All old walls already
vanish because G_j does; (2.1) imposes the ENTIRE new wall.

The operator norm ||E||_(H^-1/2→H^1/2)≤Cε is paid as follows. The free
kernel difference is
(exp(ikε|ξ-η|)-1)/(4π|ξ-η|). Its value is O(ε) and its first derivatives
in either variable are bounded O(ε²), including the diagonal in the weak
Lipschitz sense. A kernel with these bounds maps L²→H¹ boundedly; the same
argument for its adjoint gives H^-1→L². Interpolation gives the required
H^-1/2→H^1/2 estimate. The old-wall term εH_j is smooth on the separated
body neighborhood and satisfies the same operator estimate.

These constants can be taken uniform along |x|≥R_0 for the fixed two old
materials and fixed K. Indeed the old-wall datum Φ_k(·-x) and each fixed
derivative are O(1/|x|) on the compact old wall. Its fixed outgoing solve,
evaluated back near x, is O(1/|x|²). The old incident-response derivatives
are uniformly bounded there. Take R_0 large enough to leave a fixed-size
body neighborhood in the actual fluid. No uniformity over changed old
geometries is asserted.

Choose ε_0>0 with ||S_K^-1 E||≤1/2 for 0<ε≤ε_0. Its exact Neumann
inverse, with EVERY surface mode, gives

    τ_j=U_j(x)σ_(K_j)+O_H^-1/2(ε).

Mixed reciprocity for the same full background kernel then gives the actual
far-field increment

    δF_j(θ)=-ε C_K U_j(x)U_j(x;-θ)+R_(j,ε,r)(θ),
    ||R_(j,ε,r)||₂≤C_2 ε².                           (2.2)

The proof of the remainder pairs the density estimate with the full smooth
far-field kernel U_j(x+εη;-θ). Its η derivatives are uniformly bounded:
derivatives of the incident plane in its spatial argument cost k, not r.
This gives the uniform L²/C⁰ bound along the remote ray. For angular C^m
norms a safe bound is C_m ε²(1+r)^m; no uniform stronger norm is inherited.
Thus (2.2) really includes all orientation-dependent and higher-multipole
responses. It does not replace them by freely chosen monopoles.

Exterior uniqueness identifies (2.1) with the actual physical solution.
Moreover the two complete finite configurations are R-related, so the
resulting exact fields retain covariance. Orientation does not cost a new
physical incident wave.

## 3. Leading capacity return and a strictly finite margin

Subtract (2.2) and use (1.1). With α=C_K/(4π)>0,

    F_detached,new=F-(αε/r)F+E,
    ||E||₂≤C_1 ε/r²+C_2 ε².                          (3.1)

The C_1 term comes from the full auxiliary pair; C_2 contains both actual
anisotropic-body remainders. Both are fixed-pair constants. In classical
capacity convention the leading term is -Cap(εK)F/(4πr). In the
radius-normalized convention cap=Cap/(4π), it is exactly -(cap/r)F.

Let N=||F||₂>0. Choose finite

    r≥max(R_0,4C_1/(αN)),
    0<ε≤min(ε_0, αN/(4(C_2+1)r), r/(4α)),
    t=αε/r.

Then 0<t≤1/4 and ||E||₂≤tN/2. Consequently

    (1-3t/2)N≤||F_detached,new||₂≤(1-t/2)N.           (3.2)

This is a nonzero finite legal detached margin, with the actual constants
and positivity requirements displayed. It is not a useful uniform gain,
near-root or a CB endpoint. The addition is still disconnected at this step.

## 4. R-related full connection paths and their actual cost

For a fixed finite configuration one can attach each ellipsoid to its old
material by one positive-radius smooth solid neck, taking the ENTIRE second
construction to be the R image of the first. The following geometric and
response requirements cannot be suppressed.

Choose an exposed old root off the rotation axis, an exposed bulb attachment
patch, and a compact embedded connecting arc in genuine fluid, with a positive
clearance from a fixed non-diagonal witness. Rotated arcs and their root
patches can be chosen disjoint outside the bulb neighborhood. One way is to
work in the unbounded exterior of the finite union of rotated old solids:
its exterior component is R-invariant and has an old-wall root patch on some
member. A local finite maximum of smooth supporting graphs has a patch on
one member (a finite closed cover of a disk has a member with interior);
rotating that member gives the desired D_1 root. Take the root off the axis.
Outside the compact obstacles this component connects to the remote bulb.
For a generic ellipsoid with no group symmetry an exposed outer-envelope
patch belongs strictly to one rotated bulb and, by rotation, to each one.
Use such a patch. A connecting arc can avoid the axis and the other finitely
many rotated arcs by small vertex perturbations in dimension3; the possible
bad intersections of two one-dimensional arcs impose positive codimension.
All separation margins are for the resulting fixed finite arcs. They may
shrink with ε or r.

Round the old-root and bulb-root joints in their actual wall charts, and
rotate that same construction for member2. Outside the disjoint joint
neighborhoods the new tubes are disjoint; the unaltered distinct quadric
bulb sheets share no open patch. The new curved roots need not retain an
old trace. This prevents a forced common OPEN NEW wall. If the fixed old
pair already had a common exposed patch, it is not silently removed: an
old exclusion can still apply to that selected background.

Each own material is its old CB material boundary-connected-summed with a
3-ball through one neck. Hence its material diffeomorphism type, connected
boundary and connected exterior persist; SC persists when present. A
protected closed-ball witness can be preserved by avoiding it and its
finite orbit. This is a finite topology statement, not a limiting topology.

The complete response estimate is the old C006/C068 cutoff argument on
each OWN exterior, valid for the fixed smooth ellipsoid exactly as for a
ball. A logarithmic cutoff around a fixed arc has H¹ error
O(1/sqrt(|log δ|)); near either root the detached field vanishes and is
O(distance), so removing the O(δ) rounding collar costs O(sqrt δ).
The exact outgoing DtN variational form and recovery tests give a fixed
finite-configuration inverse and the actual complete field estimate. Thus
the pair far-field connection error has a bound

    ||E_connection||₂≤C_(r,ε,K,arc)/sqrt(|log δ|).     (4.1)

Both old roots, new bulb walls and whole neck walls are in these physical
solves. R-covariance is exact for the connected pair, and their fields still
agree on the rotation axis in their common fluid. No field is inserted into
an opponent's solid.

Choose positive δ below every geometric threshold and so that (4.1)≤tN/4.
Then the finite connected pair satisfies

    (1-7t/4)N≤||F_connected,new||₂≤(1-t/4)N.           (4.2)

It is a strictly improving, still nonzero residual. A sufficient neck
choice requires |log δ|≥[4C_(r,ε,K,arc)/(tN)]². This is the old severe
connection cost, not a new strong-geometry estimate.

## 5. The natural anisotropic example is actually endpoint-excluded

Avoiding common open walls is insufficient. Here is a concrete selected
geometry test that uses the old complete contact lemma, not its verdict.
Take R to be the quarter-turn about d=e_z in coordinates aligned with the
UNCHANGED d, and take K={aX²+bY²+cZ²<1}, a,b,c>0, a≠b. This is only a
test of one permitted module, not a new chosen global root.

The two rotated bulbs have equations

    aX²+bY²+cZ²=1,   bX²+aY²+cZ²=1.

They have no common open boundary patch. At their rear pole
(X,Y,Z)=(0,0,-1/sqrt(c)), their outward normals coincide and the walls
do NOT coincide locally. Put the bulb far down the backward axis and keep
the roots and tubes away from this rear pole and its outward axial ray.
That ray reaches infinity in common fluid, so the pole is exposed.

The exact C033 contact dependency, read as the FULL selected statement and
proof in the C077 P.md appendix, says: if two actual same-plane full far
fields agree, any exposed same-normal contact of their smooth one-sided
Dirichlet walls must be local wall coincidence with the same side. Its
proof uses the true-side finite vanishing-order lemma, both signs of the
graph gap and accessible common fluid; no nonzero normal derivative is
assumed. All those hypotheses apply at this rear pole. Consequently no
distinct equality endpoint retaining this pole can exist, regardless of
how small the derivative residual is or how well the rest is controlled.

There is also an explicit transverse-angle check. On the intersection
X=Y=s, Z²=[1-(a+b)s²]/c, the outward-normal angle has cosine

    [c+(2ab-c(a+b))s²]/[c+(a²+b²-c(a+b))s²].          (5.1)

For 0<s<1/sqrt(a+b), this is nonconstant because a≠b. Preserve a rear
transverse subarc away from all attachments; it is exposed by radial paths
out of the remote bulbs. The same old dependency forces a rational constant
normal angle on every exposed transverse component of an equal-data pair.
Equation(5.1) violates that necessary condition even if one separately
modifies a pole but leaves this subarc. This is a second test of the SAME
actual geometry, not a generic claim about arbitrary sources.

Neither conclusion excludes all finite R, all anisotropic K, all rotated
CB pairs or a redesigned contact-free module. For a half-turn, for example,
this aligned ellipsoid is R-invariant and is not an allowed noninvariant
choice; a tilted body must be tested separately. Deleting or reshaping the
offending pole/arcs would change the actual field and needs a new paid
response analysis. No such repair or endpoint is claimed here.

## 6. Cumulative boundary: what the cancellation did not buy

The axis cancellation is exact after every R-related step. Nevertheless:

* C_1 is a norm of the complete paired auxiliary response. No estimate
  C_1≤C||F||₂ is available. Thus the sufficient radius in section3 may
  escape as the actual residual shrinks. The fixed-background constants
  cannot be carried unchanged through a sequence of updated materials.
* Small-body legality and the C_2ε² error constrain ε relative to N/r.
  The displayed positive t=αε/r has no proved useful lower bound through
  an iteration. A choice satisfying every finite step can still have
  summable gains, as in the already read C007 stalling test.
* R-related roots do not improve (4.1). In the C007 illuminated straight-neck
  subfamily the ACTUAL H¹ error is also at least
  c sqrt(length/log(r_0/δ)). A prescribed small H¹ tolerance then forces
  exponentially small thickness. This is an old necessary cost for that
  specified family, not a far-field lower bound for every connector.
  Its reach tends to zero and its curvature grows like1/δ.
* The explicit ellipsoid module has the stronger static endpoint exclusion
  in section5. Repeating it with that exposed contact retained cannot
  reach equality even if cumulative norms were otherwise paid.

Therefore the new specialization removes the leading oscillatory parasite,
and an anisotropic positive physical addition has a complete finite local
margin. It does NOT produce the terminal bridge. The actual first open
arrow is a contact-compatible R-related finite correction that both avoids
the selected exposed-contact obstruction and has useful cumulative support,
interaction and strong-root budgets for the recomputed actual responses.
This is one carrying arrow; the easy covariance or one-step descent is not
presented as its solution.

## 7. Exact prior scope and reproduction

The root prompt is provenance, not evidence. Small-body inversion, covariance
and thin-root response are standard/reused mechanisms. The general K proof
above supplies the orientation and whole-trace estimate needed here rather
than copying a ball coefficient without a remainder.

The directed finite-group comparison was read at its exact hypothesis level:
T002/authors/B/STATEMENT.md requires strict nesting, individual common cyclic
invariance, nonaxial incidence and a frequency-radius barrier. This pair is
instead rotation-related under axial incidence; distinct rotated equal-volume
materials cannot be strictly nested. That statement does not exclude this
whole specialization. C077/phase071/SUBMITTED_STATEMENT was read FULL: its
global character exclusion needs its specified circular jets plus nonaxial
incidence/access, with a separately specified common-aperture case. C076's
phase070 statement needs a full continuously rotational local collar and
specified quartic defect. None of these hypotheses is inferred merely from
D_2=RD_1. Their broader proofs are not imported here.

For the actual selected ellipsoid rejection, the COMPLETE needed C033
statement and proof were read at lines149–302 of staged blob
a2fc78519d74fbfade696186b20e9b9d1e6a9ed3. This includes the finite-order
boundary lemma and exposed same-normal/angle proofs. Its original-p PDE
hypotheses are exactly those used in section5. No historical acceptance or
unread public theorem is a premise.

Reproduce analytically from covariance, the energy-defined capacity,
equation(2.1)'s full inverse, the two norm choices in section3, the actual
cutoff estimate, and the explicit normals in section5. No floating-point
solve, scan, optimization, model test or external service was used. This
manuscript is author-only; fresh NOT_SUBMITTED and CB/SC UNRESOLVED.
