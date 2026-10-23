# R41 — Actual inward housing migration and the unpaid physical source handoff

execution_backend: PHAROS. Worker stage11r2b, continuation R41.
AUTHOR_RESEARCH / UNVERIFIED. No native fact submission is authorized.
This packet is a finite geometric probe and a failed full-bridge account.
It does not assert H, a source-compensated migration, or an exact pair.

## Fixed instance and the region being tested

Fix the original k>0, d in S² and the sole physical plane
p(x)=exp(ik d·x), with coefficient one. Every physical field is the
complete outgoing sound-soft solution for that plane. Its scattered
far field uses FF4: s(rω)=exp(ikr)F(ω)/(4πr)+O(r^-2).

Use the LITERAL INITIAL state D_0=D_(h_*,τ=0) of accepted fact
affc6ad13adab66d. Its already chosen n, all n² existing channels, one
three-mode cavity, six actual tuning parameters, rounding and positive
h_* are frozen. Neither accepted updated state is silently substituted.
The unmodified accepted root at τ=0 is denoted u_*.

In the accepted coordinates, e3=d, let R=32/k, a=8/k,
ε_B be the accepted complete inward continuation width of U_B,
δ=min(ε_B/4,1/(2k)), b=a-δ, and

 S(x)=sqrt((sqrt(x1²+x2²)-R)²+x3²),
 B={S<a}, C={S<b}, Γ=∂C.

Thus S is distance to the core circle {(R cosφ,R sinφ,0)} and is
globally 1-Lipschitz. The accepted continuation W equals U_B on G_B
and is defined in the complete inward collar of width ε_B. The proof
of be009316fe50f7a8 establishes this collar before restricting it to
G_C. We use that proved collar, without claiming deeper continuation.

Retain the SAME certified closed nonzero ball of the geometric screen:

 V=closed Ball(x_V,r_V), x_V∈Γ, r_V>0, |W|≥m_V>0 on V.

It is not reselected or thinned in this packet. The supplied diagnostic
specifies such a ball existentially; it supplies no numerical center,
radius or lower bound. The construction below is valid for every such
fixed ball and uses its original r_V. If a future consumer names a more
general region instead of a ball, its geometry must be checked anew.
At the initial state, the exposed wall piece giving the screen has its
fluid side in the component containing G_C and infinity. The diagnostic
is AUTHOR only; P1 rebuilds the exclusion argument at its exact scope.

Keep the MASTER observations unchanged:

 X=H²({50/k<|x|<52/k};C) ⊕ H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) ⊕ H²(S²;C),

with squared-sum norms and the complete complex FF4 term. All physical
maps in the actual probe are supported inside |x|<40/k, hence inside
the required 44/k ball. The full weak-form sphere is 45/k.

## The actual path that is constructed

The positive lower bound on V forces r_V<δ. Define

 z_f=(δ+r_V)/2,       b_z=b-z,       C_z={S<b_z},
                         0≤z≤z_f.                         (S1)

Let χ be the explicitly specified smooth radial cutoff in P2. It is
zero for S≤11/(2k), one on 7/k≤S≤b+δ/4, and zero for S≥b+δ/2.
Its positive derivative is at most k; its negative derivative is paid
by the fixed δ-dependent cutoff bounds. In toroidal coordinates

 Y_s(θ,φ)=((R+s cosθ)cosφ,(R+s cosθ)sinφ,s sinθ)

define

 Φ_z(Y_s(θ,φ))=Y_(s-zχ(s))(θ,φ),     D_z=Φ_z(D_0).       (S2)

Outside this coordinate band Φ_z is the identity. This transports the
ENTIRE actual domain, including every channel wall, mouth and rounded
lip. It is not a replacement domain obtained by applying the old field
to new geometry. Its actual original-plane field U_(D_z) is solved at
every z.

The whole proof below gives the following partial conclusion.

1. Each Φ_z is a global smooth diffeomorphism. Its smallest singular
   value is at least 1/2. It maps C onto C_z and fixes B. The cavity
   core is fixed; the existing channels and all their rounding are
   transported, with no channel added or removed. All legal CB
   connectedness and topology conditions are preserved.

2. There are positive explicit finite bounds for channel thickness,
   complete reach, wall separation, every fixed C^j map/inverse/velocity
   cost, and a finite sequence of complete normal regraphs. They are
   given in P2–P4 and the ledger. In particular,

   dist(closure D_z,∂B)≥δ+z,
   dist(closure D_zf,V)≥z_f-r_V=(δ-r_V)/2>0.              (S3)

   The second inequality removes the entire complete wall from V. It
   is stronger than moving the old marked point or exposed chart.

3. The common outer fluid G_(C_z) is connected, lies in G_(D_z), and
   remains inside the SAME paid continuation of W, since

                  δ+z≤δ+z_f<2δ≤ε_B/2.                  (S4)

   It connects every exposed housing patch to infinity. No continuation
   through the deep cavity/channel fluid is asserted or needed for
   this common branch. Escape is not inferred from losing W.

4. The complete weak inverse and all actual fields/conormals have
   finite fixed-order bounds on this explicit compact physical path.
   P4 gives an exact full-operator quantity M_mig and a terminating
   finite-mesh recipe to bound it; it is not a 3-by-3 substitute.
   If e_0=||U_B-U_(D_0)||_X, then

   max_z ||U_B-U_(D_z)||_X
       ≤e_0+C_obs ||L_p|| B_1 M_mig² z_f.               (S5)

   Here L_p is the actual original-plane outer load, B_1 bounds the
   derivative of the full pulled-back form, and C_obs is the fixed
   complete exterior observation bound. All are defined in P4.
   The analogous Yplus bound is paid separately with its own C_obs.
   This is a priced finite forward bound, not a favorable amplification
   factor relative to e_0. It supplies no net reduction.

5. Actual q_z, surface area, transported supports and the unchanged
   original q_B are accounted for. The transported old chart need not
   remain an inverse chart for the NEW q_z. No preserved phase zero or
   source-compensated root equation is claimed for (S2).

## The source-tracking test and the exact failure to close

For the moving housing put V_z^bg=U_(C_z), g_z=W|∂C_z and let P_z
be its complete outgoing Poisson operator. Exactly

 W=V_z^bg+P_z g_z.                                      (S6)

P5 proves uniform ordinary housing-kernel bounds, independent target
phases and positive continuous three-column radiation Gram on the
whole interval (S1). These use only the known W and actual housings.
They do not constitute a normalized thin-channel transfer theorem.

P6 gives the necessary changing physical rows, cavity-entry directions,
route lengths, positive radii, rounding and six-root equation for a
source-compensated alternative. It also writes its exact endpoint
target law and a concrete finite correction test. This alternative
would be a DIFFERENT path from (S2); no properties of one are silently
assigned to the other.

For the frozen accepted h_*, the missing comparison is the uniform
physical defect and controller margin on the needed interval:

 E_mig(h_*;[0,z_f]) + source remainder
       ≤ the original-e_0 recovery and next-input tolerances,       (S7)

simultaneously with positive moving-entry/route/root and q-chart
margins. P7 spells out the normalized defect and tolerances. The
accepted bound at z=0, or even the entire accepted fixed-housing
strength box, does not imply (S7). A compact geometric parameter
interval alone does not imply a normalized transfer estimate.
No derivative of a C0 model error is taken.

The actual source reserve has NOT been shown smaller than the
required displacement. It has also NOT been shown to contain it.
The geometry and continuation comparisons pass. The specific full
bridge fails to be certified at the source/recovery/handoff comparison,
not at an alleged geometric prohibition or a t_h^-2 necessity bound.

A new jointly selected n,h before any H qualification could be tested
against the enlarged estimates, but it would be a new initial
qualification. This packet neither reduces the literal accepted h_*
nor substitutes that proposed initial choice for the frozen state.
There is no moving-B alternative here: fixed-B inward geometry has
not failed. No native fact, full H or exact pair is asserted.
# Whole R41 proof attempt and failed comparisons

AUTHOR_RESEARCH / UNVERIFIED. All new arguments are internal to this
packet. Accepted inputs are be009316fe50f7a8, affc6ad13adab66d,
0344a2af43a272ae and the stated complete-problem/shape scopes of
edce6d1507222d53 and 9c6765dbbdd8695f. R40, A42, diagnostics and helper
advice are not mathematical predecessors. No new external theorem is
needed: the actual continuation and complete exterior solver are
already proved in those accepted inputs.

## P1. The specified confinement, its scope, and its actual size comparison

The diagnostic supplied with this task describes a ball centered on an
exposed part of the old housing. It gives no particular center/radius
or numerical nonzero margin. We therefore retain its arbitrary fixed
certified closed ball V and prove a formula for that SAME ball. We do
not replace V by a smaller ball that happens to fit a source estimate.

The normal of Γ at x_V points in the increasing-S direction. Since
b+δ=a, x_V+δν_C(x_V) belongs to ∂B. W has zero trace there. If r_V≥δ,
this point lies in the closed certified ball, contradicting |W|≥m_V>0.
Consequently

                    0<r_V<δ.                            (1.1)

This comparison uses the actual zero wall of U_B. It is unrelated to
the tiny reach of the drilled inner boundary.

For reference, the exact exclusion used by the screen follows directly
from accepted complete exterior uniqueness. If another actual wall
has an open piece in V and its fluid side can be reached from infinity
inside the intersection of its own fluid and W's proved continuation
domain, equality of the full complex far fields makes the two fields
equal on the outer common exterior by the outgoing uniqueness theorem.
Unique continuation on the specified connected component takes the
equality to that fluid-side wall piece. Its Dirichlet trace is zero,
whereas |W|≥m_V. This is a contradiction. The component and trace
conditions are part of the assertion; continuation across unknown
material has not been used. This argument is rebuilt here, not imported
from the unaccepted diagnostics.

At the accepted D_0, G_C is a connected subset of G_(D_0), reaches
infinity, and reaches every exposed old housing patch from its fluid
side. The whole W collar was proved in be009 P1 before δ was selected.
Thus this is the actual branch of the original U_B, not an auxiliary
solution chosen to favor the migration.

An outward radius change s=b+z stays in the known exterior continuation
and moves Γ outward. That observation alone is not enough to remove
the COMPLETE inner wall from V: a channel from the cavity to the new
outer mouth can still cross V. A local cylinder through a ball, ending
at a plane outside the ball, demonstrates the gap in this inference.
The cylinder can be placed in a normal housing collar, with its center
line offset from x_V; x_V can remain an exposed point while the side
wall crosses V. Rounding its intersections preserves the side-wall
intersection. We do not claim that this happens for the frozen actual
routes. We choose the inward direction because containment then settles
the complete-wall question without any such assumption about them.

## P2. Explicit global inward compression of the literal accepted material

Choose a smooth nonnegative function η_in supported in
(11/(2k),7/k), with integral one and sup η_in≤k. Such a function is
obtained by smoothing a plateau of height strictly between 2k/3 and k
on this interval and normalizing its integral. Define
χ_in(s)=∫_(-∞)^s η_in(t)dt.

Choose a smooth nonincreasing χ_out equal to one for s≤b+δ/4 and
zero for s≥b+δ/2, with
||χ_out^(j)||∞≤c_j δ^-j. Fix this cutoff once. Put

                    χ=χ_in χ_out.                       (2.1)

The increasing and decreasing transition regions are disjoint. Hence
0≤χ≤1 and its positive derivative is at most k. For every fixed j≥1,

             ||χ^(j)||∞≤c_j(k^j+δ^-j).                  (2.2)

On the support of χ, toroidal coordinates are smooth: S≥11/(2k)
and cylindrical radius is at least R-(b+δ/2)>24/k. There is therefore
no singularity on the rotation axis or core circle. Let
T(x)=χ(S(x))ν_tor(x), with ν_tor the increasing-S unit vector, and
extend T by zero. Define Φ_z=I-zT. This is precisely (S2).

In the orthonormal radial, poloidal and azimuthal directions its three
singular values are the positive numbers

 1-zχ'(s),       (s-zχ(s))/s,
 [R+(s-zχ(s))cosθ]/[R+s cosθ].                            (2.3)

For 0≤z≤z_f<δ≤1/(2k), their lower bounds are respectively

                 1/2,       10/11,       47/48.          (2.4)

For the last bound use R-s>24/k and |zχ cosθ|≤1/(2k).
An upper bound L for all three is the explicit finite number
max(2,1+δ||χ'||∞); increasing L if needed is harmless.
The scalar map s↦s-zχ(s) is strictly increasing, agrees with s near
both ends of its support, and maps [0,∞) bijectively to itself.
Together with unchanged θ,φ this proves a global smooth diffeomorphism,
not just a local inverse on the wall. Its inverse has Lipschitz norm
at most two. It is the identity on B's wall and outside |x|<40/k.

Because χ(b)=1, Φ_z(C)=C_z. This equality concerns whole solid tori.
Thus the actual material D_z=Φ_z(D_0) satisfies closure D_z⊂C_z.
The cavity core K0 is fixed, since S(x)≤|x-x0|≤z1/k<11/(2k) on K0.
Any original six-control support inside that fixed region stays fixed.
No assertion about a source-normalized root follows from this geometric
fact. Even without fixing a support, the actual material would still
be its complete image, not a domain with a wall omitted.

Every old channel, its two mouths and its rounded intersections is
transported by the SAME Φ_z. No change of h_*, channel count or cavity
count occurs. A transported section need not remain a round disk;
this is stated rather than identified with the circular-radius formula
of affc. It contains the image of its original transverse disk and has
positive inscribed thickness at least half the original one. One can
see this without choosing a normal plane: an ambient ball of radius r
contained in a channel is mapped to a set containing the ball of radius
r/2 about its image center, by the global inverse Lipschitz bound.
The corresponding metric thickness bound holds along every compact
interior channel segment. Mouth clearance and smoothing scales receive
the same positive distortion bound. A claim of exactly circular
cross-sections after compression is neither needed nor made.

Global diffeomorphism preserves nonemptiness, boundedness, path
connectedness of material, connectedness/compactness/embeddedness/
one-sidedness of the complete wall, and connectedness of the entire
own exterior. It also preserves connectedness of B\closure D because
B itself is fixed. Every hidden fluid component or channel is retained.

The distance function S is globally 1-Lipschitz. For d∈closure D_z,
S(d)≤b-z; for x∈∂B, S(x)=a. Hence

             dist(closure D_z,∂B)≥δ+z.                  (2.5)

For v∈V, S(v)≥S(x_V)-|v-x_V|≥b-r_V. At z_f this gives

       dist(closure D_zf,V)≥z_f-r_V=(δ-r_V)/2>0.          (2.6)

Equation (2.6) applies to the entire material and therefore to the
complete boundary, including every cavity wall, route side and mouth.
It does not require V to be disjoint from the old mouths. The housing
at every angular point moves by the same minor-radius decrement; no
obstructing old housing open patch is permanently fixed.

## P3. Full continuation, reach, area and all fixed geometry costs

The shell B\closure C_z has thickness δ+z<2δ≤ε_B/2, in the very
tubular coordinates used to construct W. Thus W remains defined on
all G_(C_z). This connected region is contained in G_(D_z), contains
G_B and reaches the fluid side of each exposed new housing patch.
No hidden-channel continuation is inferred. The test (2.6) removes
this one ball's intersection condition; it does not prove a zero wall,
remove every other possible nonzero region, or defeat every fixed-B
exact-endpoint obstruction.

Here are actual finite-cost formulas. Write

 T_j=max_(0≤l≤j)||D^lT||∞,
 F_j=max_(0≤z≤z_f)||D^jΦ_z||∞  (j≥1),
 I_1=2,  I_j=max_z||D^jΦ_z^-1||∞  (j≥2).

For j≥2, F_j≤z_f T_j, and F_1≤L. The derivatives in T_j are finite
explicit products of the fixed cutoffs, S, and ν_tor; (2.2) and the
positive coordinate denominators bound them. Repeated differentiation
of Φ_z∘Φ_z^-1=identity gives the recursion

 I_j≤2 Σ_(π partition of {1,...,j}, |π|≥2)
                F_|π| Π_(Q∈π) I_|Q|.                  (3.1)

Only lower I's occur on the right. The Eulerian velocity is

                  v_z=-T∘Φ_z^-1.                       (3.2)

The same partition rule bounds ||D^jv_z|| by the T_l and I_l. Its
integral over the interval is at most z_f times this bound. Cumulative
map/inverse and every fixed C^j velocity cost are thus paid on one
fixed physical reference domain, with no unspecified iteration.

Let r_0>0 be the accepted complete reach of ∂D_0, let
M_2=max_z||D²Φ_z||∞, and l=1/2. A concrete uniform complete reach is

             r_mig=l²/(L/r_0+M_2)>0.                   (3.3)

Here is a proof of the bound. On the old wall, the reach bound gives
|n(x)·(y-x)|≤|y-x|²/(2r_0). Its two signs follow from the two normal
balls of every radius less than r_0 being empty of the surface.
The new unit normal is Q^-T n/|Q^-T n|, Q=DΦ_z(x). Taylor's formula
and |Q^-T n|≥1/L give

 |n_new·(Φ_z(y)-Φ_z(x))|
       ≤(L/r_0+M_2)|y-x|²/2
       ≤(L/r_0+M_2)l^-2|Φ_z(y)-Φ_z(x)|²/2.

If a point at distance d<r_mig from the new compact wall had two
nearest points x',y', the normality of the nearest vector and equality
of distances would give |y'-x'|²=2d n_new(x')·(y'-x'), contradicting
the displayed strict inequality. The same inequality shows that each
normal segment of length <r_mig has its starting point as unique
nearest point. Smooth local normal coordinates then give (3.3).
This proves the needed reach estimate without equating it with an
arbitrary graph radius.

Any two originally disjoint compact pieces keep separation at least
half their old separation. The complete surface-area multiplier is

 J_Γ,z=det(Q)|Q^-T n_0|,      l²≤J_Γ,z≤L².              (3.4)

All its fixed derivatives and those of its reciprocal follow by the
product rule and differentiation of J_Γ,z J_Γ,z^-1=1. If a real
profile r_0 supported on an old chart has physical-area integral zero,
then

             r_z(Φ_z(y))=r_0(y)/J_Γ,z(y)                (3.5)

has exactly zero physical-area integral. This is support and mean
transport; it is not a statement about the new q_z inverse chart.

Let V_1 bound the C1 norm of (3.2). Divide [0,z_f] into intervals of
length at most min(r_mig/16,1/[16(1+V_1)]). Further reduce this fixed
length if needed by the explicit initial finite atlas comparison
constant. On each interval, displacement is below r_mig/8 and the
derivative differs sufficiently little from identity. The nearest
normal projection onto the starting complete wall has nonsingular
derivative. Its inverse is obtained from (3.1)'s inverse recursion.
This gives finitely many complete normal regraphs and every fixed
graph, inverse and composition cost. No assertion puts the entire
finite path inside one initial tiny normal graph.

## P4. Actual complete fields, full inverse and finite residual amplification

Fix the exterior weak sphere at 45/k. Let H be the zero-material H¹
space for D_0 on the truncated exterior. Pull scalar fields back by
Φ_z. With Q_z=DΦ_z and J_z=det Q_z, put

 A_z=J_z Q_z^-1 Q_z^-T,
 B_z(u,v)=∫[A_z∇u·∇conjugate(v)-k²J_z u conjugate(v)]
                  -<Λ_45 Tr u,conjugate(Tr v)> .         (4.1)

Λ_45 is the ENTIRE outgoing DtN. The fixed original load is
L_p(v)=<∂r p-Λ_45p,conjugate(Tr v)>; it is independent of z because
the maps are identity near the sphere. Let F_p=||L_p||_(H'). All
norms in this paragraph use this fixed pulled-back space.

For each z, the complete physical exterior Dirichlet problem is
uniquely solvable. Equivalently B_z is invertible. One can use the
complete solver in the accepted inputs, or its proof: adding the
positive Laplace exterior boundary form gives a coercive principal
form, while the mass and outgoing-minus-Laplace terms are compact.
The resulting Fredholm operator has index zero. Imaginary energy and
the complete outgoing far field make a homogeneous solution zero on
the outer exterior, then throughout the connected fluid. Its kernel
is therefore zero and the full operator is invertible.

The coefficients in (4.1) vary continuously in operator norm, so the
inverse is continuous on this compact z interval. Define the actual
complete-operator price

                M_mig=max_z ||B_z^-1|| <∞.               (4.2)

This is allowed as a physical price to be retained, not assigned a
favorable h-independent value. A finite certification recipe avoids
using the phrase 'compact family' as an unknown normalized estimate.
At dyadic meshes z_j, evaluate the full inverse norms M_j. For a
known bound B_1 on ||∂zB_z||, accept a mesh only when
meshwidth·B_1 max_j M_j≤1/4. The Neumann identity then bounds every
inverse between mesh points by (4/3)max_j M_j. Such a finite mesh
exists by (4.2). This recipe is a precise finite operator ledger; no
mesh computation was run and no small numerical M_mig is claimed.

All coefficients in B_1 are already explicit. Since Q'_z=-DT,
||Q^-1||≤2 and J≤L³, differentiating determinant and inverse matrices
gives, for example,

 ||∂z A_z||∞≤40L³||DT||∞,
 ||∂z J_z||∞≤6L³||DT||∞,
 B_1≤L³(40+6k²)||DT||∞.                                (4.3)

Increasing the last bound by the fixed norm-convention constant
handles any chosen equivalent H¹ norm. All higher z derivatives
have explicit finite product/inverse bounds B_j from the same
matrices. There is no deleted resonance or reduced radiation Gram
in (4.1)–(4.3).

The actual pulled-back total field is u_z=B_z^-1 L_p, hence

 ||u_z||_H≤M_mig F_p,
 ||∂z u_z||_H≤M_mig² B_1 F_p.                          (4.4)

At every fixed order r, use

 U_r≤M_mig Σ_(j=1)^r binom(r,j) B_j U_(r-j),
                           U_0=M_mig F_p,              (4.5)

to bound parameter derivatives. These are differentiated actual
equations. They are not derivatives of an asymptotic C0 error.

On an exterior annulus between 40/k and 45/k, all differences and
parameter derivatives are outgoing homogeneous Helmholtz fields.
Interior elliptic estimates there, followed by Green representation
on a fixed intermediate sphere, bound the H² norm on the MASTER
annulus and all FF4 angular derivatives through order two by C_obs
times the fixed H¹ norm. For the far field, derivatives hit the smooth
kernel exp(-ikω·y) and its normal derivative in that full sphere
formula; its trace pair is bounded in H^(1/2) and H^(-1/2). Thus the
estimate includes the whole complex sphere, not samples or an angular
truncation. Repeating it for the larger annulus gives C_obs,plus.
These constants depend on the fixed radii and k, not on h_*.

Because the maps are identity there, the physical and pulled-back
observations agree. Integration of (4.4) gives exactly (S5), and

 A_geom=1+C_obs F_p B_1 M_mig² z_f/e_0                  (4.6)

is a finite upper amplification bound relative to the actual original
e_0. Accepted affc supplies e_0≥(31/32)s²||L_0||_X>0, where s=2π/n
and L_0 is that fact's complete leading residual. Formula (4.6)
does not show A_geom q_rec<1 for any available recovery controller.
An upper bound above one does not prove actual increase or impossibility.

For completeness, on the complete wall the actual conormal pullback is

 q_z∘Φ_z= [n_0·Q_z^-1 Q_z^-T∇u_z]/|Q_z^-T n_0|.        (4.7)

Finite boundary elliptic regularity is applied on the full initial
atlas after pullback. The principal ellipticity, chart denominators,
cutoffs and all fixed coefficient derivatives are bounded by P2–P3.
Starting from (4.4), the local difference-quotient estimate controls
two derivatives; tangential differentiation controls successive
orders, and the equation solves for the highest normal derivative.
Iterating to H^(j+4), then taking (4.7) and Sobolev embedding on each
two-dimensional wall chart, yields finite C^j bounds for q_z. The
constants retain every actual small rounding/chart scale of D_0.
The same process after (4.5) handles fixed parameter orders. The
actual q_B and its complete exterior inverse stay unchanged.

These bounds do NOT bound an inverse of Dq_z away from infinity.
Transverse zeros can merge or disappear along a smooth family. Thus
transporting the old phase patch and its area via (3.5) does not
establish next-controller q eligibility. This is a substantive missing
condition, not a coordinate-change cost omitted from the ledger.

## P5. Actual source data on the moving housing are available

Write V_z^bg=U_(C_z), P_z for the complete Poisson map and
g_z(θ)=W(Y_(b-z)(θ,φ)). Axisymmetry makes g_z independent of φ.
The exact identity W=V_z^bg+P_z g_z follows from the full exterior
Dirichlet problem; it uses the actual original plane in V_z^bg.

The shell between C_z and B has thickness w_z=δ+z≤2δ≤1/k. In its
normal coordinates the volume factor is J(s,θ)=s(R+s cosθ). For
a-w_z≤s≤a,

 J_min/J_max≥[7·24]/[8·40]=21/40.                       (5.1)

The one-dimensional Dirichlet inequality along each normal interval,
with tangential energy retained as nonnegative, gives

 ∫shell |∇v|²≥(21/40)π² w_z^-2∫shell |v|²>k²∫|v|²      (5.2)

for zero trace on both walls. The corresponding inequality for only
the outer zero trace is

 ∫shell |∇v|²≥(21/40)π²/(4w_z²)∫shell |v|²
                                  ≥(21π²/160)k²∫|v|².  (5.3)

For (5.3), reflect each normal slice evenly at its free inner end;
the reflected function has zero values at both ends of an interval
of length 2w_z. Applying the Dirichlet inequality there and cancelling
the factor two proves the stated constant. Since 21π²/160>1, this is
strictly larger than k². This is a calculation about the ACTUAL thin
toroidal shell, not an assumption about arbitrary CB shells.

If Re g_z and Im g_z were dependent, a constant phase rotation of W
would have imaginary part zero on both shell walls. Equation (5.2)
and the Helmholtz energy identity make it zero throughout the shell.
Continuation to G_B then contradicts its asymptotic imaginary part
sin(kt-χ)+O(t^-1) along x=td. Thus the two phases are independent for
every z. In particular g_z is not identically zero. Similarly,
∂ν_(C_z)W cannot vanish identically on ∂C_z: the shell energy identity
with outer Dirichlet and inner Neumann data, together with (5.3),
would make W zero and give the same contradiction.

The moving housing itself has uniformly positive smooth geometry.
Pull its complete weak operator back to the initial torus by Φ_z.
The argument of P4 gives a finite inverse bound M_C for this ordinary
housing family. No exponentially normalized lift occurs here. For
real observer x separated from the housing, the exact kernel formula is

 P_(z,y)(x)=∂ν_y Φ_k(x-y)-Λ_(C_z)[Φ_k(x-·)](y),
                 Φ_k(x)=exp(ik|x|)/(4π|x|).              (5.4)

The source/observer separation is uniformly positive, including on
the full A_plus. The complete boundary elliptic estimates for the
moving torus and its finite coefficient derivatives give, for every
fixed j, finite uniform bounds for the physical source derivatives of
P_(z,y) into Yplus. The full FF4 formula replaces Φ_k in (5.4) by
exp(-ikω·y); its first two angular derivatives have the same positive
separation/trace bounds. Differentiating the ordinary fixed-space
operator identity, not a model error, also gives fixed z derivatives.

Let f_z=(Re g_z,Im g_z,cosφ), H_z^0=P_z f_z, F_z^0=(H_z^0)^∞ and
G_z^0=(F_z^0)*F_z^0. The first two profiles have azimuthal mode zero,
the last modes ±1. Their real independence implies complex
independence. Rellich and the actual trace then imply G_z^0>0.
Bilinear reciprocity and the full conjugated flux identity make this
Gram real symmetric, as in accepted be009 P2. Its least eigenvalue
has a positive minimum on the compact interval by continuity.

With c0=(1,i,0), b_z^0=4πF_z^0(-d), the shell flux of W gives

 Im(c0* b_z^0)+k c0*G_z^0 c0=0.                         (5.5)

This is the same physical load identity, not arbitrary illumination.
It retains all radiation directions and all three columns.

On the SAME product angular grid as the initial design, the raw rows

 v_p(z)=s² J_z(θ_p)(Re g_z(θ_p),Im g_z(θ_p),cosφ_p),
 J_z(θ)=(b-z)[R+(b-z)cosθ],                              (5.6)

have a uniform O(s^4) quadrature error into Yplus. To check the rate,
apply (1-∂θ²-∂φ²)² to the Yplus-valued kernel/profile product. The
four derivatives are uniformly bounded by (5.4) and W's collar.
Its Fourier coefficients are bounded by C(1+|l|²)^-2; the surviving
nonconstant grid frequencies l=nq have total norm O(n^-4). This is
the same positive periodic quadrature, with actual moving physical
area. It does not assert that the fixed n of affc meets every NEW
endpoint tolerance below.

Thus the ordinary target continuation, source kernels, continuum
passivity and a uniform raw quadrature bound are available. These
positive conclusions isolate the remaining physical transfer problem.

They also delimit the result. Every C_z still has nonzero analytic g_z.
Any exact candidate that retains an open exposed toroidal housing piece
has zero actual trace on that piece, whereas g_z is not identically zero
on it. The same common-fluid argument of P1 excludes exact matching
within that restricted toroidal-wall family. This is no obstruction to
the requested first finite bridge or its correction. It means that a
later full-wall controller is still necessary; exiting this one V has
not made the parallel-torus family a permanent root-containing class.

## P6. What source tracking actually changes physically

First test mere transport of the old finite row coefficients. Write
H_z^tr=Σ_p P_(z,y_p(z)) r_p(0)^T, with the old coefficients and normal
endpoint transport. Even at the continuum level its first-two-column
trace is g_0 J_0/J_z, not g_z. The outgoing discrepancy is exactly

     P_z[g_z-g_0 J_0/J_z].                               (6.1)

Since ∂z g_z=-∂ν W and ∂z J_z=-H_z^geom J_z, its derivative at zero is

       P_0[-∂ν W-H_0^geom g_0],
 H_z^geom=1/(b-z)+cosθ/[R+(b-z)cosθ].                     (6.2)

There is no derivative of a Poisson map in (6.2), because its argument
vanishes at zero. A changing passive scalar ρ adds its actual real
multiple of P_0g_0; that term cannot be dropped. Formula (6.2) alone
does not prove the resulting physical derivative nonzero or lower-bound
an optimized price. It does show exactly which target derivative a
frozen-row transport fails to track automatically.

For the actual target rows (5.6),

 v'_p=-H_z^geom v_p
       -s²J_z(Re ∂νW,Im ∂νW,0)|_(θ_p,φ_p).              (6.3)

A scalar strength can realize a prescribed row curve r_p(z) only if
r'_p is parallel to r_p. For the unperturbed target rows with nonzero
third component, (6.3) requires ∂νW at that node to vanish. P5 proves
that this does not hold identically on the whole housing. For the
actual perturbed finite list, the precise condition is the cross
product r_p×r'_p=0; it must be checked, not assumed. The conclusion
concerns this source-tracking architecture. A different correlated
target representation has not been ruled out.

To realize changing real rows, the existing cavity entry must move to

 ξ_p(z)=r_p(z)/|r_p(z)|,
 ξ'_p=(I-ξ_pξ_p^T)r'_p/|r_p|.                            (6.4)

This motion is absent from affc's fixed-direction radius path. The
feedback row, if changed to restore cancellation, also changes its
phase and hence its physical cavity entry. The first unpaid geometry
test is that all these entry paths remain distinct, avoid the six
control supports or move those supports with a paid new control
matrix, and admit compatible disjoint routes. A positive row norm
alone is insufficient; pairwise angular separation is also needed.

For any actual chosen disjoint route family γ_p(z), let ℓ_p(z) be its
dimensionless length. A candidate circular-channel implementation has

 β_p(z)=μ^-1 log(|r_p(z)|/[c_cell ℓ_p(z)^3]),
 a_p(z)=ℓ_p(z)h_*[1+h_*β_p(z)],
 β'_p=μ^-1[(r_p·r'_p)/|r_p|²-3ℓ'_p/ℓ_p],
 a'_p=h_*(1+h_*β_p)ℓ'_p+ℓ_p h_*²β'_p.                  (6.5)

Here c_cell=γ sqrt(3/(4π)) is the complete accepted entrance/exit cell
constant, and μ is the disk ground exponent. These formulas explicitly
pay length as well as strength changes. Keeping the old radius while
changing ℓ does not retain the accepted exponential transmission law.
Rounding is rebuilt with the same positive h_* at width h_*²/100;
all its moving-boundary costs must be included. Such a circular family
is not the noncircular transported path (S2).

For proposed columns H_z=ΣP_(z,y_p)r_p^T define the COMPLETE
G_z=F_z*F_z, b_z=4πF_z(-d), and
ρ_z=-Im(c0*b_z)/(k c0*G_zc0). Choose c_z=ρ_z c0. Its real symmetric
interpolation matrix is determined by

 A_z e1=Re(b_z/ρ_z+ikG_z c0),
 A_z e2=Im(b_z/ρ_z+ikG_z c0), A_33=0.                    (6.6)

The overlapping off-diagonal entries agree precisely by the definition
of ρ_z; symmetry determines the remaining entries. This is the
accepted interpolation formula at c_z, not a free complex control.
All six real entries must be implemented by the actual complete root

               Re Z(z,β(z),u(z))=t_*² A_z,
               t_*=h_*³ exp(-μ/h_*).                    (6.7)

The physical lifts and complementary field must then obey the exact
original-load identities at those SAME parameters. The six controls
are fully occupied by (6.7); no additional tuning direction is free.

Here is the endpoint source-compensated controller written without a
new near-seed assumption. At z=z_f select an actual housing point y_*
and existing feedback and balancing rows. Define α_p=r_p1+i r_p2 and
the actual complete kernels K_(z,y)=∂ν_xP_(z,y)(x). For strengths σ,
the two-real feedback equation is

 q_(C_z)(y_*)/ρ(H(σ))
   +Σ_(p≠fb) σ_p α_p K_(z,y_p)(y_*)
   +σ_fb ζ/(2πe_src³)=0.                                (6.8)

The Jacobian in two chosen balancing strengths has complex columns

 α_p K_(z,y_p)(y_*)-[q_(C_z)(y_*)/ρ²]∂_(σ_p)ρ.          (6.9)

Its real determinant, the positive-strength range, row directions,
physical support, and new q-source phase condition must all be paid.
Their old values at z=0 are not transported unchanged. If σ_w is the
far strength and x_±(σ_w) solve (6.8), the complete limiting target law is

 R_src(z,σ)=P_zg_z-ρ(H(σ))H(σ)c0,
 dR_src/dσ_w=-[ρ'(σ_w)H+ρ(H_w+x'_+H_++x'_-H_-)]c0.       (6.10)

Every receiver, passive-scalar and compensating contribution is kept.
Equations (6.5)–(6.10) specify physical controls to test; they do not
assert their interval of validity at the frozen accepted state.

## P7. The normalized error and the exact handoff comparison

For a successfully realized circular candidate, let w_h be its THREE
complete moment-normalized lifts and v_h its full complementary
original-plane field, evaluated at its actual six-root. Let

 H_h=t_h^-1 w_h|_(G_Cz),
 M_h=t_h^-2 Z_h=A_z-ik(F_h*F_h), F_h=H_h^∞,
 c_h=t_h α_h=M_h^-1[4πF_h(-d)],
 B_h=v_h|_(G_Cz)-V_z^bg.

Then the exact total field and defect are

 U_D=V_z^bg+H_h c_h+B_h,
 Δ_h=U_D-[V_z^bg+H_z c_z]
                =(H_h-H_z)c_h+H_z(c_h-c_z)+B_h.          (7.1)

Use the entire original load, all three coefficients, full Gram and
the complete background in this identity. The full weak volume
sources of the lifts and complement cancel in U_D as in accepted
be009; they have not been omitted from the definition of Δ_h.

The estimate actually needed on the selected interval and controller
box is

 E_mig(h)=sup_(z,σ) ||Δ_h(z,σ)||_Yplus,
 E_q(h)=sup_(z,σ) ||q_h-q_src||_C1(on required exposed charts).       (7.2)

For example, writing μ_h=t_h^-1 Tr_(all apertures)w_h dS, a sufficient
complete column bound would be

 ||H_h-H_z||≤K_0 e_mass(h)+K_1 d_ap(h)M_TV(h),            (7.3)

where e_mass is the sum of the errors of the THREE full aperture
masses from the actual rows, d_ap the largest physical aperture
diameter, and M_TV the complete normalized trace total variation.
The conormal counterpart uses the appropriate complete off-diagonal
kernel derivatives. On a uniformly separated chart this is direct
integration of the kernels against the whole aperture measures.
The missing premise is a uniform bound and small error for these
physical measures on the new moving-housing/entry/route family.

Accepted affc proves these estimates on its fixed housing, fixed
entries and routes, with the stated strength box. It proves no value
of (7.2) on the new interval. P5's ordinary smooth housing bounds do
not divide an absolute error by t_h, and cannot supply (7.2). Merely
saying the geometry is compact is not a proof of the relative cell,
receiver and root estimates. A complete proof would have to keep
uniform entrance energy, curved propagation action, all high modes,
the full coupled receiver, moving cell traces and the same-root
relative estimate. These are exactly where the new physical geometry
enters. We have not claimed them.

The original scale h_* was selected before any update to meet the
affc inequalities. Even if a future proof establishes E_mig(h)→0
uniformly for a newly fixed route family, that statement would not
show that this particular already chosen h_* is below the NEW
threshold. In particular

 E_affc(h_*)≤ε_0  does not imply  E_mig(h_*;[0,z_f])≤ε_1. (7.4)

There is no monotonic relation between these two errors in the
accepted inputs. Replacing h_* after migration would change the
physical design and is not an allowed repair.

One concrete independent endpoint test can be stated if the full
source calculation at z_f produces a nonzero leading field L_f and
a fixed finite strength interval, with a_rem=1-τ. Choose a positive
a_min BEFORE a correction, and require, on the whole controller box,

 ||R_h(z_f,τ)-a_rem s² L_f||_X≤η a_min s²||L_f||_X,
                         0<η≤1/32,                     (7.5)

together with (6.8)–(6.9), positive complete geometry, actual root
inverse, actual q-chart/support/area and full-operator bounds.
These are independent inequalities in the current actual data, not
the set of successful outputs. Under a proved physical law on that
whole box, the rule a_rem↦a_rem/4 gives

 e_next/e_current≤[a_rem/4+η a_min]/[a_rem-η a_min].        (7.6)

For a_rem≥4a_min it is a fixed contraction; for a first output to
have the SAME controller-input requirement a_rem≥4a_min, its input
must have a_rem≥16a_min. This is the exact finite return reserve,
not universal infinite invariance. Equation (7.5) has not been
established at the migrated actual material. A body with a q chart
alone would not satisfy it.

For a combined migration and recovery, the original-e_0 comparison
must be, for the actually selected endpoint value a_end,

 a_end s²||L_f||_X + source_remainder + E_mig(h_*)
                                      ≤q_H e_0,         (7.7)

with a_end≥4a_min and the tolerance in (7.5) also paid. The full path
maximum has to be charged, e.g. by a proved source bound plus (7.2),
or by (4.6) for the actual unretuned path if a recovery available at
ITS endpoint is proved. If this latter bound A_geom is used, an
actual q_rec must satisfy A_geom q_rec≤q_H<1. No such recovery at
the endpoint of (S2) has been supplied. One cannot combine the bound
for (S2) with an unproved different circular-source endpoint.

The initial n may also be too small for the new endpoint source and
phase tolerances. A possible JOINT AUGMENTED INITIAL selection would
first fix V and z_f, then construct the complete target/row/direction/
route/control family, select one n satisfying its uniform source
and endpoint reserve inequalities, and finally one positive h
satisfying all its normalized physical and geometric bounds. That
would require a new whole construction before H qualification. It
is not the literal accepted D_0 at h_*, and is not proved here.

## P8. Failed-proof audit and resulting decision

Three tempting shortcuts were tested.

* 'The housing surface left V, so the complete wall left V' is false
  without a channel-wall check. P1's cylinder example exposes that
  gap; the inward containment argument P2 resolves it for the actual
  entire transported material.
* 'The same finite rows can track g_z by positive scalar strengths'
  requires the parallelism conditions (6.3)–(6.4), which do not follow
  from the target data. The proposed repaired architecture changes
  physical cavity entry directions and routes, and must pay them.
* 'Uniform C0 model convergence can be differentiated' is invalid:
  f_ε(z)=ε sin(z/ε²) tends uniformly to zero on a compact interval but
  has derivative 1/ε at zero. This is a counterexample to the logical
  inference, not a model of the actual PDE. No such inference is used
  in P4 or asserted for (7.2).

The fixed-housing phase-gradient hypothesis of affc is also not a
global moving-housing guarantee. P5 supplies some good phase point
on each housing, because a nonconstant-phase analytic g_z has
Im(conjugate(g_z)∂θg_z) nonzero somewhere. It does not supply one
unchanged good point or a complete paid controller-chart transition
along the whole interval. A future bridge can explicitly choose
endpoint charts and permit an intermediate chart switch; that switch
must be part of its ledger rather than assumed by compactness.

The direct attempts therefore settle the geometric/continuation
comparison positively but stop before the physical source/controller
comparison. More precisely,

 required decrement:       z>r_V;
 selected decrement:       z_f=(δ+r_V)/2;
 paid geometric interval:  0≤z≤δ;
 paid continuation depth:  δ+z_f<2δ≤ε_B/2;
 paid normalized source/controller interval at frozen h_*:
                           NOT ESTABLISHED up to z_f.   (8.1)

It would be inaccurate to report 'required displacement exceeds the
continuation reserve', 'tiny reach prevents escape', 'all source
tracking fails', or 'the outer wall must move'. None follows. It
would also be inaccurate to call the genuine geometric exit an H
bridge: (7.2), (7.5) and (7.7) and the physical row/route/root
realization are still missing on one actual path.

Recommended continuation is the moving-housing source-compensated
path, with its physical direction/route changes and fixed-h test,
or an explicitly distinguished joint initial construction. This is
different from N52's fixed-housing radius derivatives and from the
outer-wall target probe. No moving-B alternative is proposed until
this actual source comparison has been tested. This packet makes no
mathematical exclusion of correlated paths and no claim of H or an
exact pair.
# Same-instance parameter and path ledger

AUTHOR_RESEARCH / UNVERIFIED. The ACTUAL path column refers only to
D_z=Φ_z(D_0). The source-compensated candidate is a different, incomplete
path. Its unpaid entries are not credited to the actual path.

| Quantity | Definition / order of choice | Actual path status |
|---|---|---|
| k,d,p | Preassigned k>0, d∈S², p=exp(ik d·x), coefficient one | Fixed exactly |
| Initial state | affc6ad13adab66d's D_0 at τ=0 and its already selected n,h_*,u_* | Literal starting state; no new selection |
| Cavity/channels | One existing cavity, three reference moments, all m=n² existing physical channels | Complete image under one ambient map; counts/topology unchanged |
| V | Original closed certified Ball(x_V,r_V), x_V∈∂C, |W|≥m_V>0 | Not shrunk, moved or redefined |
| δ,ε_B | Accepted δ=min(ε_B/4,1/(2k)) and actual whole inward collar width | Existing values retained |
| Required travel | Complete exit follows from z>r_V | Independent of reach and h_* |
| Comparison from U_B | r_V<δ, because the normal point at distance δ is on U_B's zero wall | Proved inline |
| Selected interval | 0≤z≤z_f=(δ+r_V)/2<δ | One finite nonzero interval |
| Housing | C_z={S<b-z} | Whole torus moves, every angular patch included |
| Ambient map | Φ_z=I-zχ(S)ν_tor with P2's fixed cutoff | Explicit; identity outside |x|<40/k and on B |
| Singular values | ≥1/2; upper bound L=max(2,1+δ||χ'||∞) | Proved from exact orthogonal toroidal factors |
| Map/inverse/velocity | P3 equations (3.1)–(3.2), cutoff derivatives (2.2) | Every fixed C^j and cumulative integral finite |
| Channel scale | Image inball thickness ≥ original thickness/2 | Positive at the same h_*; transformed sections not falsely called circular |
| Rounding | Full original rounded pieces transported by Φ_z | All lips/walls retained; no new smoothing limit |
| Complete reach | r_mig=(1/4)/(L/r_0+M_2)>0 | Two-sided chord proof in P3 |
| Other separations | At least half the corresponding original compact-piece separation | Global inverse Lipschitz bound |
| Outer gap | dist(closure D_z,∂B)≥δ+z | Improves along inward path |
| Escape | dist(closure D_zf,V)≥(δ-r_V)/2 | Entire material, not only housing, clears V |
| Common branch | G_Cz⊂G_Dz and same W domain; connected to G_B | Explicit toroidal exterior; no hidden-fluid crossing |
| Continuation depth | δ+z_f<2δ≤ε_B/2 | Positive existing reserve, not a new continuation theorem |
| Observer | X at 50–52/k; Yplus at 46–54/k; complete FF4 H² | Unchanged; maps supported inside 40/k |
| Complete inverse | Actual full B_z^-1, M_mig=max_z||B_z^-1|| | Finite by invertibility/continuity; finite mesh bound described, no numerical price asserted |
| Original load | L_p=∂rp-Λ_45p on sphere 45/k | Fixed physical load, no free illumination |
| Field derivatives | U_0≤M_mig F_p; U_r recursion (4.5) | Full form, all modes, actual equation |
| Full residual maximum | e_0+C_obs F_p B_1 M_mig² z_f | Explicit finite upper certificate; no net contraction |
| Actual q | Formula (4.7) and full-wall boundary regularity | Finite fixed C^j bounds; zeros may change |
| q inverse chart | Would need a positive actual Jacobian margin and image/support reserve at z_f | NOT certified; transported chart is not new q inverse |
| Physical area/mean | J_Γ=detQ|Q^-Tn|; r_z∘Φ_z=r_0/J_Γ | Exact and all fixed derivatives paid |
| Actual tuning | Original tuned geometry is transported; no new root equation imposed | Off-root actual physical state allowed; re-retuning would require work |
| B field/conormal | U_B,q_B and full inverse | Unchanged exactly |
| Finite regraph count | P3 mesh from r_mig,V_1 and initial atlas constants | Finite; no single initial-graph restriction |

## Source-compensated alternative: quantities that must be selected together

All the following would have to start at the literal original parameters.
No independently chosen final body is currently supplied.

| Quantity | Exact proposed definition / test | Current status |
|---|---|---|
| Actual moving target | g_z=W|∂C_z, V_z^bg=U_Cz, W=V_z^bg+P_zg_z | Proved in the actual old W domain |
| Ordinary kernel bounds | P5 complete housing inverse/Poisson/FF4 bounds into master Yplus | Proved at ordinary housing scale |
| Three target profiles | (Re g_z,Im g_z,cosφ) | Independent; full real Gram has a positive minimum |
| Raw finite source rule | Same angular product grid, physical J_z, rows (5.6) | Uniform O(s^4) quadrature; old n not automatically adequate for new margins |
| Row perturbations | Continue the exact original perturbations, preserving nonzero/distinct directions | No global physical path constructed |
| Cavity entry | ξ_p=r_p/|r_p| with derivative (6.4) | Must physically move whenever row direction changes |
| Entry/controller separation | min_(z,p≠q)|ξ_p-ξ_q|, distance to six support patches | Required positive lower bounds not supplied |
| Routes/lengths | Disjoint actual γ_p(z), ℓ_p(z)>0, matching both moving endpoints | Not supplied on the full interval |
| Positive radii | a_p=ℓ_p h_*(1+h_*β_p), β_p logarithm (6.5) | Candidate law only; 1+h_*β_p≥1/2 and all geometry must be checked |
| Six roots | ReZ(z,β,u)=t_*²A_z with all six actual entries (6.6) | Global branch/inverse not established for this moving geometry |
| Same-root normalized transfer | E_mig and E_q in (7.2), full masses/TV in (7.3) | Decisive missing estimate at the frozen h_* |
| Endpoint compensation | Exact equations (6.8)–(6.10) with actual new kernels and rows | Concrete test; determinant/phase interval not proved |
| Endpoint independent input | Source cone (7.5), full geometry/q/operator/root predicates | Defined as tests, membership not claimed |
| Next correction | Remaining source amplitude a_rem→a_rem/4 | Requires physical whole-box law; old affc law applies only at z=0 |
| Return reserve | Input a_rem≥16a_min if output must again have a_rem≥4a_min | Arithmetic specified; no invariant infinite update claimed |
| Original net comparison | (7.7), or actual A_end q_rec≤q_H<1 | NOT proved; A_geom merely finite is insufficient |

## Choice order and prohibited substitutions

For the actual geometric path the order is: accepted fixed instance →
original fixed V → z_f → one cutoff → full physical path → its actual
operator costs. Neither n nor h_* is changed.

For a future joint augmented INITIAL construction the order would be:
fixed original k,d,B,W and original nonzero region → full finite housing
interval → complete source/entry/route/control family and endpoint
source cones → uniform finite-grid inequalities → one n → joint full
physical error and geometry inequalities → one positive h. This is a
separate initial qualification and is NOT credited to the frozen affc
instance. A later reduction of h, extra channel/cavity, target reset,
new plane, or weaker observer cannot repair the current comparison.
# R41 result

AUTHOR_RESEARCH / UNVERIFIED. No fact submission, H, or exact pair.

The literal finite housing probe has a positive geometric outcome.
Starting at the accepted affc INITIAL D_0 with the SAME n and h_*,
an explicit inward minor-radius compression moves the complete material
away from the original certified nonzero ball V. It transports every
channel, mouth, rounded lip and cavity wall, preserves all CB conditions,
and supplies finite complete map/inverse/velocity/regraph costs.

The displacement is chosen from actual field geometry, not from reach:
r_V<δ because W=0 at the outer normal point on B. The choice
z_f=(δ+r_V)/2 yields dist(closure D_zf,V)≥(δ-r_V)/2>0. Its continuation
depth is δ+z_f<2δ≤ε_B/2, inside the already proved original W collar.
The common fluid G_Cz is explicit and connected to infinity. The
original V is not thinned. The diagnostic did not supply numerical
V data; the proof works for each fixed certified ball it describes.

The whole original-plane problem is solved along this actual path.
The full inverse and every fixed field/q derivative have finite prices,
with the unchanged master X/Yplus and all FF4 derivatives. The residual
maximum has the explicit upper certificate (S5). This proves neither
small amplification relative to the original e_0 nor an available
recovery from the endpoint. In particular, the old source root and q
inverse chart are NOT asserted to survive this ambient compression.

The ordinary moving-housing source data can be paid: the same W gives
g_z, all complete Poisson/FF4 kernels have uniform fixed-order bounds,
the actual three continuum profiles have positive full Gram, and the
same angular quadrature has uniform O(s^4) error. The remaining issue is
the PHYSICAL thin-channel implementation of those changing rows.

The full bridge is not certified. Scalar strength changes do not in
general track the new row phases/directions. The proposed repair must
move the existing cavity entries, continue disjoint actual routes,
recompute their lengths/radii/rounding, continue all six actual roots,
and bound the complete normalized aperture/source error at the already
frozen h_*. P6–P7 state those formulas and the endpoint's exact source
controller law. The necessary comparison is E_mig(h_*;[0,z_f]) plus
the source remainder against BOTH the original-e_0 net-recovery budget
and the independently declared next-input margin. It is unpaid.

This is not an exclusion: no proof shows the required displacement
exceeds actual source capacity. Geometry and continuation have passed
the screen; the source/controller interval has not been certified.
The complete source-compensated path is different from the actual
unretuned compression, so their endpoint and error bounds are not mixed.
Uniform C0 error is not differentiated, and a new smaller h is not used.

The finite-bridge advice was read in full on arrival. It proposes an
outward trial and warns that tubes may still cross V. The present inward
containment argument resolves that particular geometric issue, while
its full moving-junction transfer and endpoint-recovery warnings remain.
No moving-B alternative is warranted by the present geometric evidence.

Route worth continuing: YES, specifically the actual source-compensated
inward family, not another generic local-neighborhood estimate. The
next work should construct its moving physical row/entry/route family
and prove the same-root normalized transfer/endpoint cone on the entire
needed interval. If only a joint enlarged INITIAL selection works, state
that separately and choose all n,h bounds before any H qualification.
The already frozen affc and R40 bytes remain unchanged.
# R41 self-audit

This is an author self-audit, not independent verification. New mathematics
remains AUTHOR_RESEARCH. No native fact_submit was authorized or called.

1. **Starting body.** The actual path starts at affc's literal INITIAL
   D_0, τ=0, with its same finite n, routes and positive h_*. The first
   updated state is not renamed initial. No new initial selection is
   counted as a bridge of this state.
2. **Whole housing.** Every toroidal housing point moves inward. A
   global ambient map transports ALL physical boundary pieces, not
   merely an exposed q chart. The containment estimate removes even
   channel/cavity walls from the original ball.
3. **Original region.** The source documents give an existential ball
   V, not numerical data. We keep that fixed ball and prove a formula
   for every such original V. We do not choose its radius from a small
   source tolerance. The displacement comparison comes from U_B=0 on B.
4. **Actual W domain.** The complete ε_B collar is explicitly present
   in accepted be009's proof. The selected inward depth is below ε_B/2.
   We do not infer inward continuation just from the name G_C, and do
   not continue through deep hidden fluid. The actual common outer
   branch is exhibited.
5. **Geometry.** Singular values, full reach, all fixed C^j map/inverse/
   velocity and finite regraphs are proved for the one actual path.
   Transported channels need not be circular, and no accepted circular
   transmission formula is assigned to them.
6. **Original field and norm.** Every U_Dz solves the full original-plane
   problem. L_p and the full outer DtN are retained. Master X/Yplus,
   observer radii, full complex FF4 and its H² norm are unchanged.
7. **Actual operators.** M_mig is the full weak inverse. Its finite
   compact-path price and mesh certificate are different from an
   h-uniform normalized source estimate. No 3-by-3 inverse replaces it.
8. **Tuning.** The actual compression is allowed to be off the old root
   equation. The proposed source-compensated path would need a new
   continuously solved six-root branch; it has not been constructed.
   No extra control beyond the existing six is available for free.
9. **q and area.** Actual q has finite full-wall bounds and the exact
   pullback formula. Its inverse chart/zero is not inferred from area
   transport or old chart labels. Endpoint phase eligibility remains
   unproved. Physical mean transport is exact.
10. **Source test.** Changing g_z changes three-vector rows. The exact
    scalar-parallelism condition, direction derivative, length/radius
    law, passive scalar, real symmetric A and endpoint feedback/target
    derivative are all displayed. Scalar strengths are not silently
    used to rotate physical cavity entries.
11. **Normalized transfer.** All three lifts, full aperture TV/masses,
    load, Gram cross terms, coefficient vector and complementary
    background occur in (7.1)–(7.3). Their NEW uniform physical bound
    at h_* remains open. No derivative is taken of a C0 model error.
12. **Original net decrease.** The actual path's finite amplification
    bound is not called H. No q_rec is asserted at its endpoint; (7.7)
    and A_end q_rec≤q_H remain unpaid. The next-input cone is an
    independent test with explicit finite return reserve, not an
    output-defined class or an asserted invariant tail.
13. **Scope of exit.** Exiting one ball does not prove zero trace or
    evade every other obstruction. Parallel toroidal walls still have
    nonzero analytic g_z. No general fixed-B impossibility, arbitrary
    two-wall exclusion or target-price necessity follows.
14. **Advice and predecessors.** R40, diagnostics/A42, R24 and helper
    advice are not accepted premises. Whole finite-bridge advice was
    read and compared only as architecture input. Accepted fact status
    is taken from the fact API, not historical author headers.
15. **Operational boundary.** No additional actor, computation, new
    gate, native goal action, outer publication, protected edit, old
    result edit, or other worker private-memory access occurred. The
    round report and full global-memory evidence are required outputs.

Two proof attempts were carried through far enough to locate their
different failures: literal ambient compression gives actual escape and
finite forward costs but no recovery input; actual source tracking has
available continuum data and an exact proposed physical/controller law,
but no global moving-entry/route/root construction or normalized physical
error at the fixed h_*. Neither failure is an impossibility theorem.
# R41 source readings and status

No new external literature theorem is used. The needed physical
continuation, original source conventions and complete solver are in
the existing accepted graph; new geometry and comparisons are proved
inline at AUTHOR scope.

## Instructions and architecture

Read TASK.md first, the controlling current section of
../../expert_guidance/GUIDANCE.md, the complete current shared
INTERFACE.md, the pinned task's §§0–8 including §3.2 line93 and §4.1,
the full MATHEMATICAL_DIAGNOSTICS.md, and the geometry-scope advice.
The pinned task is the dc4f365a51aa19b283172bfefb050ddf2ba50858 copy.
These are instructions/diagnostics, not correctness sources.

GM 7c658be79465b3e5 was read in full: the prior line104-only checklist
does not discharge finite geometry. GM 6169fb1922ee1359 was read in
full for the current decomposition. Own R40 S/RESULT and own local
notes were recalled; their author status and fixed-h family boundary
were retained. No other worker's private memory was read.

On arrival, read the ENTIRE named shared advice artifact
../../subagents/sub67/FINITE_BRIDGE_ARCHITECTURE_ADVICE.md, located
through main's GM b79a8d26486e37b3. Earlier checks at the activation
path returned file-not-found; no claim of having read that absent
copy is made. This is the precise delivered file. Its proposed
outward corridor and the tube-intersection warning were compared
against the new inward construction, not imported as proof.

The advice's preferred source-tracking architecture is compatible
with the candidate tested here. The new point is inward containment:
it spends the already paid extra W collar and removes ALL of D from
V. The advice's moving-entry/mouth/route normalized-transfer and
actual endpoint-recovery warnings remain in force.

## Accepted mathematical inputs

| fact_id | Retrieved/read scope | Use and boundary |
|---|---|---|
| be009316fe50f7a8 | Native statement; proof P1–P2 and P5–P7 in detail | Whole actual ε_B collar; actual toroidal source/phase/Gram identities; full source/receiver/cell mechanism. No moving-geometry normalized estimate imported. |
| affc6ad13adab66d | Native statement in full; proof source construction/leading residual, compact parameter transfer, geometry/regraph/full inverse/floor scopes | Literal initial D_0,n,h_*; original e_0 lower bound; finite fixed-housing controller. No moving housing/entry/route theorem imported. |
| 0344a2af43a272ae | Native statement available from retrieval; exact kernel and exposed-zero scopes recalled through accepted affc P1 and source formulas | Complete off-diagonal conormal kernel/source convention and original feedback architecture. No new chart claimed by old continuity alone. |
| 9c6765dbbdd8695f | Native statement, especially finite ambient-family shape/conormal regularity | Actual fields under smooth deformations. Higher fixed-order path estimates are rebuilt from the full pulled-back form in P4. |
| edce6d1507222d53 | Native statement part1 and complete source/FF4 conventions | Original plane, all complete Green/radiation terms and actual exterior problem. No irrelevant two-wall jet theorem used. |

Some accepted native documents retain historical AUTHOR headings.
Their fact API membership is the status authority. The new R41
packet has no such accepted status.

## Retrieval, counterchecks and computation

Targeted fact_search and gm_search were used before proof work, including
verification memories. Searches found accepted source/forward facts and
the finite affc path, but no inspected accepted migration theorem. This
is not an exhaustive nonexistence claim about the graph.

Three self-contained checks are recorded in P8: complete channel walls
can remain in a ball after only the housing surface leaves; scalar row
strength cannot implement an arbitrary changing direction; and C0
model convergence cannot be differentiated. The last is an elementary
function counterexample, not a purported Helmholtz counterexample.

No mathematical computation, pharos compute, external web research,
native fact_submit, independent verifier or extra actor was used.
Shell operations only read/write this packet, recall own files, and
produce text/checksum/report artifacts.

