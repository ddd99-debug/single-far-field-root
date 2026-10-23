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
