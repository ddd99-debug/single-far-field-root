# Proof, §§1–3: the actual geometry, whole complement and linked Schur system

This is an internal part of one AUTHOR_UNVERIFIED proof candidate.
All definitions are those of S.md. Unverified earlier multiplet packets
are method provenance, not predecessors. The protected-control and
arbitrary finite routing arguments below are included in full.

## 1. Finite independent routing and a legal whole material

Work first in z=kx coordinates, in the fixed annulus
z_1<|z|<z_1+1. Start with short radial segments at the prescribed inner
and outer points. They can be made disjoint with disjoint endpoint
neighborhoods because the finite point lists have positive minimum
separation. Their lengths are fixed positive numbers, independent of h.

Join the remaining ends inductively by simple polygonal arcs in the
open annulus, avoiding previously chosen arcs and all protected endpoint
segments. To justify the avoidance, any two points of the annulus can
first be joined by a polygonal path with compact image there. Perturb its
finitely many vertices within small open balls. A pair of nonadjacent
segments meeting, or a segment meeting one of the finitely many existing
segments, imposes a proper lower-dimensional condition on these
vertices: two one-dimensional affine segments in three dimensions have
intersection condition of codimension at least one in their free
vertices. None of these finitely many conditions fills an open vertex
box. Choose vertices outside their union, also avoiding collinear
reversals. Subdivide existing smooth arcs before applying this argument,
or first choose all polygonal arcs and smooth them afterwards. This
constructs all the polygonal paths at once in general position.

There is a finite selection procedure if choices must be fixed:
enumerate finite rational vertex strings in the permitted open vertex
boxes and take the first string with positive clearance and the required
nonintersection properties. Density supplies a successful string. Keep
the prescribed endpoint segments as fixed nonrational data. Parameterize
each polygon by arclength, extend its ends straight, and convolve the
position with one fixed even smooth unit-mass kernel on a sufficiently
small interval. On each straight portion the position is unchanged.
Near a vertex the derivative is a convex combination of the two unit
directions, which never vanishes since reversals were excluded. A
sufficiently small convolution scale preserves separation and
embeddedness. Reparameterize by arclength. This gives γ_p and ℓ_p,
with fixed straight end collars and bounded derivatives of every fixed
order. One may take the first scale 1/n satisfying these strict
conditions. No algorithm is run and no numerical routing is assumed.

An embedded smooth compact curve, extended at its ends, has a positive
tubular radius: local normal charts are invertible by the inverse
function theorem, while compactness and injectivity exclude collisions
between nonneighboring parameter pieces. Take the minimum of these
radii, the finite intercurve distances, and the clearances outside the
endpoint collars. Therefore the normal radius r_(p,h) tubes are actual
disjoint Euclidean tubes for all sufficiently small h, uniformly on the
fixed compact β box. Since a_p=ℓ_p, their common leading action is μ/h.

Here is a precise smooth material construction. Use the material-side
functions

    G_in=(|z|²-z_1²)/(2z_1),
    G_out=((z_1+1)²-|z|²)/(2(z_1+1)).

In a fixed tubular neighborhood of the extended γ_p let
G_p=(dist(z,γ_p)²-r_(p,h)²)/(2r_(p,h)). Extend it smoothly as a strictly
positive function away from a smaller fixed tubular neighborhood. Such
an extension is made with a fixed cutoff in dist(z,γ_p)²; both formulas
are strictly positive on the cutoff support. Set the extension to a
fixed sufficiently large positive constant outside the larger
neighborhood. It cannot affect a boundary near the shell or another
channel. The extended γ_p passes through both spheres in its straight
normal collars, so its cap never becomes a spurious material wall.

Let m_δ be the minimum on R^(m+2) convolved with the product of one
fixed even C∞ nonnegative unit-mass density supported in (-δ,δ).
Define the dimensionless material by

    Dhat_h={m_(h²/100)(G_in,G_out,G_1,...,G_m)>0}.

The convolution is at most the minimum, differs from it by at most δ,
has nonnegative partial derivatives summing to one, and agrees with the
unique active coordinate when the gaps exceed 2δ. Only two coordinates
can be active near a zero: one spherical function and one channel
function. In the straight endpoint collars the channel gradient is
transverse to the axis and the sphere gradient has a uniformly nonzero
axial component. A nonnegative combination cannot vanish. At a single
active coordinate its gradient is nonzero. Thus the whole wall is
smooth, embedded and one-sided.

The unrounded wall consists of the two spheres with m disks deleted
from each, joined by the m tube-side annuli. It is connected, and its
Euler characteristic is 4-2m; hence its genus is m-1. Rounding preserves
this topology. Indeed, in a two-function corner chart the two active
function values are independent coordinates. Translation in their
(1,1) direction increases both their minimum and its convolution at
unit speed. The two zero graphs differ by at most δ. A cutoff
translation in this corner chart carries one to the other. The corner
charts are disjoint.

The material is nonempty for small h. Each of its possible open
components would have a nonempty disjoint wall component, since the
wall is an embedded compact one-sided manifold; the connected complete
wall therefore gives one material component. Open connected subsets of
R³ are path connected. The cavity, every positive tube and the exterior
are joined, so the own fluid is connected. This verifies all three
connectedness requirements on the actual body, including arbitrary
knotted routings. Knottedness does not alter the wall gluing calculation.

For the six controls, choose an open spherical disk whose closure misses
the finite inner endpoints. Its sufficiently thin radial collar misses
all channels as well. Choose χ supported there, positive on a smaller
open disk. The map

    T_u(rω)=[r+R χ_rad(r) f_u(ω)]ω,
    f_u=χ Σ_(α=1)^6 u_α Y^T T_αY,

has χ_rad=1 near R and compact support in that collar. It is identity
near the full tubes, both junctions and S_L. Its derivative is within
1/2 of the identity for small |u|; solving x=y-(T_u(x)-x) by contraction
shows it is a global diffeomorphism. All preceding topology is preserved.
The reference ball and housing do not depend on m; the retuned wall is
an O(h³) deformation of that reference ball at each fixed finite design.

## 2. Complete spectrum and full complementary inverse

The radial transform v(r)=r u_l(r) turns the angular degree-l Dirichlet
problem into -v''+l(l+1)r^-2 v=λv on (0,R), with the regular zero
condition at zero and v(R)=0. For l=0 the eigenvalues are (nπ/R)².
Since j_1(z)=(sin z-z cos z)/z², its first positive zero z_1 lies in
(π,3π/2), is simple, and is the only zero in that interval.
There are no zeros before π: tan z=z has none in (0,π/2), and the
remaining sign intervals give none. Its radial first eigenfunction is
positive before z_1.

The minimum of the l>=2 radial form is strictly larger than the l=1
minimum, because the potential increment
[l(l+1)-2]/r² is strictly positive. Higher l=1 radial eigenvalues are
strictly larger by the one-dimensional Dirichlet Sturm problem, whose
eigenfunctions with fixed regular initial behavior are determined by
their value of λ. For l=0 the first eigenvalue is smaller and the second
is larger since π<z_1<2π. Thus the entire k² eigenspace is exactly the
three φ_a. Compact Dirichlet resolvent gives a strictly positive
distance from k² to the rest of the spectrum. Equivalently, the inverse
on the orthogonal complement is bounded from its H^-1 form dual to H¹.
No claim of a gap uniform in another angular degree is used.

For completeness the outgoing truncation has an elementary coercive
reference form. Its Laplace multipliers are -(j+1)/T, whereas the
Helmholtz multipliers are k(h_j^(1))'(kT)/h_j^(1)(kT).
The j_j,y_j Wronskian makes all real denominators nonzero and gives

    Im[k(h_j^(1))'(kT)/h_j^(1)(kT)]
                            =1/(kT²|h_j^(1)(kT)|²)>0.

The finite formula

    h_j^(1)(z)=(-i)^(j+1)exp(iz)z^-1
                  Σ_(n=0)^j (j+n)!/[n!(j-n)!](i/(2z))^n

follows by substitution in the radial equation. Factoring the highest
inverse power gives the large-j multiplier
-(j+1)/T+O((j+1)^-1). The remaining polynomial, after factoring, has
coefficients (-iz)^a/a! times
Π_(b=0)^(a-1)2(j-b)/(2j-b); it converges to exp(-iz), with O(1/j)
error on fixed compact complex z sets. Taylor tails and
|1-Π factors|<=C a²/j for a<=j/2 prove the assertion; the factorial
tail covers the remaining a. Cauchy's formula gives fixed derivatives.

Thus Λ_T minus its Laplace version is compact H^(1/2)→H^(-1/2).
The form Q(v)=∫|∇v|²-<Λ_Lap v,bar v> controls H¹(B_T):
a sequence violating this has vanishing gradient and outer trace and,
by compact L² embedding, converges to the zero constant. Mass and the
DtN correction are compact perturbations. On each closed zero-material
space the Helmholtz form is Fredholm of index zero. An outgoing
homogeneous zero-wall solution has zero far field by its imaginary
energy identity, then vanishes outside B_T by the complete spherical
expansion and everywhere in its connected fluid by unique continuation.
This proves the fixed complete exterior inverse for the filled C and
the actual bodies, without an interior-eigenvalue exclusion.

At h=0 the zero-material space is the direct sum of the cavity
H¹_0(B_R) and the zero-S_L-trace exterior space up to B_T.
It is a subspace of every V_h because smoothing only enlarges the
fluid. Any H¹-bounded sequence in V_h has a weak limit zero on the
whole annulus: away from the finite limiting arcs it is eventually
zero, and the arcs have volume zero. Ambient H¹ membership enforces
the limiting zero traces. Its three moments pass to the weak limit.
The restricted form on W_0 is invertible by the just-proved complete
cavity complement and complete exterior inverse.

If inverses on W_h were unbounded, choose unit approximate null vectors.
Their weak limit lies in W_0; tests in W_0 show it is zero. Testing the
approximate equation against the conjugated vector then contradicts
the positive Q bound, since the compact mass and boundary corrections
converge to zero. This supplies a uniform W_h'→W_h inverse for all
small h. A form-norm Neumann series extends it to a fixed small complex
u ball. These are fixed-space complex coefficients, not complex bodies.

At u=0, integration by parts in the reference cavity gives

    B_0(φ_a,t)=∫_(S_R) q Y_a t.

The trace is supported on m caps of total area O(h²). The full fixed
sphere trace estimate H¹→H^(1/2)→L⁴ gives a dual bound Ch^(3/2).
The entire complement inverse implies

    ||w_a-φ_a||_H¹<=C h^(3/2),          ||Z(h,0)||_F<=C h³.

On |u|<=c h² the corresponding bound is still Ch^(3/2), since its
general bound is C(h^(3/2)+|u|).

Differentiating the lift equations uses zero moments of the
derivatives and gives exactly

    D_u Z_ab[v]=(D_u B_u[v])(w_a,w_b).

All second derivatives on a fixed ball are bounded. At zero, replacing
the two lifts by φ_a,φ_b costs O(h^(3/2)). The derivative of the
pullback energy for Helmholtz fields is the divergence of

    V(∇φ_a·∇φ_b-k²φ_aφ_b)
           -(V·∇φ_a)∇φ_b-(V·∇φ_b)∇φ_a.

Its zero-wall boundary flux is -(V·ν)∂νφ_a∂νφ_b. Therefore the
derivative in our six coordinates is, up to O(h^(3/2)),

    u↦-R³q² ∫_(S²) f_u(ω)Y(ω)Y(ω)^T dω.

In the basis T_α its Gram is
-R³q²(∫χ (Y^T T_αY)(Y^T T_βY)). This is invertible: a real quadratic
form vanishing on an open piece of the sphere vanishes identically
there by analyticity, hence everywhere; evaluating on coordinate axes
and their pairwise sums shows the symmetric matrix is zero.
Thus the real derivative stays invertible with a finite fixed bound.
A contraction on a ball |u|<=C_A h³ solves
Re Z(h,u)=t_h²A, because Re Z(h,0)=O(h³), the remainder is O(|u|²)
and t_h²A=o(h³). The same ball works for each fixed bounded A set.
This is the actual outgoing Schur tuning, without a second closed
eigenvalue condition.

## 3. Exact original load, volume forcing, full radiation and background

Every v∈V_h decomposes uniquely as Σ_aℓ_a(v)w_a+t with t∈W_h.
Consequently

    B_u(w_a,v)=Σ_b Z_ba ℓ_b(v).

For real u its physical version is exactly the volume-forcing equation
in S.md. Applying the actual plane load to this decomposition gives
U_D=w^phys α_h+v_h^phys and Zα_h=b_h with
b_(h,a)=L_p(w_a). A bilinear exterior Wronskian of the lift with p
gives L_p(w_a)=4π(F_h)_a(-d). This computation takes place outside all
material and forcing, where the lift is homogeneous outgoing; its
interior volume forcing has not been suppressed.

For clarity the normalization follows from the outgoing Green kernel
exp(ik|x-y|)/(4π|x-y|), whose far field is exp(-ikθ·y)/(4π).
The bilinear Green identity applied on the exterior truncation evaluates
the outgoing coefficient against the sole plane exp(ikd·x) at θ=-d.
The boundary form subtracts the outgoing DtN, so its Wronskian is 4π
times the ordinary far field. No additional physical incident source
is introduced by this identity.

For a complex vector z, the moments of Σ_a z_a w_a are z. Test the
preceding exact form equation against its complex conjugate. Imaginary
energy at the outer sphere is k times the complete squared far-field
norm. Since Z is complex symmetric by bilinear reciprocity, its
Hermitian imaginary part is its entrywise imaginary part. It follows,
for every z, that

    Im Z=-kF_h*F_h.

Thus G_h is real symmetric, and Z=Re Z-ikG_h. All off-diagonal Gram
terms are present. If G_h is positive definite, the coefficient inverse
satisfies ||(A-ikG_h)^-1||_op<=1/(kλ_min G_h), by taking imaginary
parts of the Euclidean Hermitian pairing. No Frobenius inverse bound
with the same constant is used.

The filled-housing total field V, extended by zero inside C, belongs
to W_0⊂W_h. T_u is identity on its support. Its complete residual in
the complementary equation is the outer-cap functional
∫_(S_L)(∂r V)t, and has norm O(h^(3/2)). Hence

    ||v_h^phys-V||_H¹(B_T)<=C h^(3/2),
    ||Tr_(S_L)v_h^phys||_L¹<=C h³.

The second bound uses the same cap-area and L⁴ trace estimate.
Outside S_L this difference is the complete outgoing Poisson extension
of that trace, so its X norm is at most C K_0 h³. This controls the
whole background rather than only finitely many moments.
# Proof, §§4–6: relative transmission through the actual curved tubes

This is the new physical part of the AUTHOR_UNVERIFIED candidate.
The argument is for each fixed finite routing and compact β box.
It proves an exponentially normalized statement; an absolute
norm-resolvent approximation is not used in its place.

## 4. A common exponential estimate with the complete receiver

Use dimensionless z=kx, so the homogeneous channel equation is
(Δ_z+1)w=0. Constants can depend on fixed k and on all finite geometry.
Write r_p=a_p h(1+β_p h). Fix M>4. For small h, cut each tube at
s=M r_p and s=ℓ_p-M r_p, inside its protected straight end collars.
The receiver consists of ALL outer stubs, all rounded outer junctions,
and the complete exterior of the housing up to the outgoing sphere.
It is one receiver, so inter-mouth exterior interactions are included.

For every actual homogeneous outgoing receiver solution with arbitrary
admissible traces on these cuts and zero material trace,

    Re a_rec(u,u)>=c ||u||_H¹(receiver)².                    (4.1)

Here a_rec includes the complete outer DtN and has no imposed condition
on the artificial inlet cuts. This assertion is about the solution
subspace, not the whole receiver H¹ space. To prove it, reflect the
field across each cut into an additional strip of length r_p and cut
it off in the next such strip. Transverse Dirichlet Poincare gives
r_p^-2∫|u|²<=C∫|∇u|² on these strips, so the ambient extension has
a uniform H¹ bound. The gradient-plus-outer-trace reference energy
controls that norm, as in §2.

If (4.1) failed, normalize receiver solutions to H¹ norm one and take
a weak ambient limit. It is supported outside the filled housing, has
zero housing trace, and solves the homogeneous outgoing problem away
from the finitely many limiting mouth points. A cutoff excluding a
ball of radius ε about a point has gradient squared integral O(ε);
first apply this to smooth tests and then use H¹ density. Thus the
weak equation extends through every mouth point. The limit is zero
by the complete exterior uniqueness proved in §2. Compact mass and
DtN correction forms vanish along the normalized sequence, contrary
to the positive reference energy. This proves (4.1), uniformly for
the finite receiver family as h→0.

The inlet fluxes of each lift on |u|<=c h² have magnitude O(h³).
Indeed, outside the cavity φ_a=0 and
||w_a-φ_a||_H¹<=C h^(3/2). Rescale an inlet strip by r_p and values by
r_p. Transverse Poincare bounds its full scaled H¹ norm; local
homogeneous elliptic estimates, including the smooth zero side wall,
bound H² on a smaller strip. The trace flux therefore scales as r_p³.
Every transverse mode is included in this estimate. The pullback
coefficients are exactly Euclidean in these strips, since controls
are supported away from all channels.

On tube p put

    B_h=μ/h-C_*,
    b_(p,h)=B_h/(ℓ_p-2M r_p),
    weight_p(s)=exp(b_(p,h)(s-M r_p)).

Use the common terminal weight exp(B_h) on the entire receiver.
The weights equal one at all inlet cuts and match at all receiver
interfaces. The constant C_* is fixed sufficiently large, depending
on M, the finite curves and β box. Since a_p=ℓ_p,

    b_(p,h)=μ/r_p-O(1),
    μ/r_p-b_(p,h)>=c_*>0,                                 (4.2)

where c_* can be made large enough to dominate the fixed curvature
constants. Both bounds hold uniformly on the β box.

In a relatively parallel normal frame the tube metric is
diag(g_p²,r_p²,r_p²), with

    g_p(s,t)=1-r_p c_p(s)·t,       |t|<1,

where c_p is the two-component curvature. Such a frame is obtained by
solving E_i'=-(γ''·E_i)γ'; it is orthonormal by differentiation of its
inner products and exists on the whole finite interval. The disk
cross section is invariant under frame rotation. Hence no torsion
or twisting coefficient is dropped.

Test the homogeneous equation with weight² times the conjugated
field on every tube and receiver. Conormals cancel at every common
cut. With U=weight u the axial part becomes

    g_p^-1 |∂s U|² - b_(p,h)² g_p^-1 |U|².

The transverse and mass parts are
g_p r_p^-2|∇_t U|²-g_p|U|². Since g_p=1+O(r_p), transverse Poincare
and (4.2) give

    a positive axial term + c h^-1 |U|²,

after retaining the nonnegative transverse excess above its first
eigenvalue. The O(r_p) metric error in the transverse threshold is
O(1/h), which is paid by C_*, without any exp(ε/h) loss.
The entire receiver contributes (4.1) times exp(2B_h). The sum of
inlet flux bounds supplies the right-hand side. Therefore

    Σ_p ||weight_p w_a||²_L²(tube p) <= C h^4,
    ||w_a||_H¹(receiver) <= C h^(3/2) exp(-μ/h),
    ||Tr_(S_L)w_a||_L¹ <= C h³ exp(-μ/h).                  (4.3)

The last bound uses an ambient receiver extension, the fixed-sphere
L⁴ trace estimate, and total aperture area O(h²). Constants include
exp(C_*), which is fixed before h. All finite exterior interactions
and all rounded terminal pieces occur inside this same estimate.

These estimates hold on the complex tuning ball |u|<=c h²: the
geometry and coefficients on every channel and on the receiver are
unchanged by those controls. Only the previously bounded inlet flux
depends on u. There is no assertion that a complex u is a physical
material.

## 5. Curvature transport, including its prefactor and the entire tail

Fix a tube and write r=r_p, ℓ=ℓ_p, c=c_p, g=1-r c(s)·t.
For a field w in tube coordinates put U=g^(1/2)w. Direct
differentiation of

    -Δ_z=-g^-1∂s(g^-1∂s)
                         -r^-2 g^-1 div_t(g∇_t)

gives the conjugated operator

    H_r=-∂s g^-2∂s-r^-2Δ_t+V_r,
    V_r=-|c|²/(4g²)-r(c''·t)/(2g³)
                         -5r²(c'·t)²/(4g^4).              (5.1)

The omitted constant factor r in the unitary map changes no equation
or Green identity. V_r and its needed fixed s derivatives are bounded
because this curve is fixed and smooth. It vanishes where the curve
is straight. The geometry here is the embedded Euclidean tube; (5.1)
is only a coordinate expression for its actual Laplacian.

Let L_⊥=-Δ_D-μ² restricted to ψ_1^⊥ in L²(D).
It has a positive inverse, with norm at most (λ_2-μ²)^-1. The disk
ground state is radial: rotations preserve its positive normalized
eigenfunction and simplicity follows from the variational ground
state and the strong maximum principle. Therefore

    <ψ_1,(c·t)ψ_1>=0.

Define the full transverse correction

    χ(s,t)=2μ² L_⊥^-1[(c(s)·t)ψ_1(t)],
    κ_r=sqrt(μ²/r²-1),
    V_+(s,t)=exp(κ_r s)[ψ_1(t)+rχ(s,t)].                   (5.2)

The inverse in (5.2) includes every transverse eigenfunction in the
orthogonal complement. Its right side is orthogonal to ψ_1.
Elliptic Dirichlet regularity on the disk bounds χ in H², and its
fixed s derivatives, by the corresponding curvature bounds. χ
vanishes on the disk boundary and is zero on the straight end collars.

Substitute (5.2) in (H_r-1)V_+. The terms of order r^-1 are exactly

    exp(κ_r s) r^-1
             [L_⊥χ-2μ²(c·t)ψ_1],

and cancel. To check that the remaining error is bounded, use
g^-2=1+2r c·t+O(r²), κ_r²=μ²/r²-1,
∂s(g^-2)=O(r), and rκ_r=O(1). Terms from χ_s and χ_ss, from V_r,
and from the O(r²) metric remainder are all O(1) after the
exponential is removed. Thus

    R_r=(H_r-1)V_+,
    ||exp(-κ_r s)R_r||_L²((0,ℓ)×D)<=C.                    (5.3)

R_r is supported away from the straight end collars. This explicit
cancellation is why curvature produces no unknown order-one
transmission multiplier. Merely writing g=1+O(h) would not give that
conclusion at an exponentially small scale.

Apply the bilinear Green identity to U and V_+ between the two
straight cuts. U solves (H_r-1)U=0. By (4.2) the exponential
exp(κ_r s) differs from the energy weight by a bounded factor
on this fixed interval. Since physical tube measure is comparable
to r² ds dt, (4.3) implies

    ||exp(κ_r s)U||_L²(ds dt)<=C h.

Multiplying (5.3) by this bound and by r² shows that the residual
term in the Green identity is O(h³). At either cut g=1 and χ=0.
Expand the ACTUAL field there in the complete disk basis. The
Wronskian with exp(κ_r s)ψ_1 extracts precisely the first coefficient
decaying in the positive s direction, and annihilates its reflected
coefficient and every other transverse mode.

Write A_inlet for that decaying coefficient referenced to s=0,
and A_out for the incoming-to-exit coefficient referenced to s=ℓ.
The endpoint Wronskians differ by

    -2κ_r r²[A_out exp(κ_rℓ)-A_inlet].

Since κ_r r² is bounded above and below by positive multiples of h,
we have proved

    A_out exp(κ_rℓ)=A_inlet+O(h²).                         (5.4)

This proof controls the whole field U in the residual pairing. It
does not presume that the actual solution equals its first mode.
If the leading inlet coefficient is zero, (5.4) remains an absolute
normalized estimate; no division by a possibly zero Y_a(ξ_p) occurs.

The high incoming modes at the exit must also be controlled.
Choose a fixed positive length s_0 of straight tube in the protected
outer collar. On that interval the complete modal solutions are
A_j exp(-κ_j(s-ℓ))+B_j exp(κ_j(s-ℓ)), with
κ_j=sqrt(λ_j/r²-1). The two-end DtN blocks, on the full energy trace
sequence space, are

    κ_j [[coth(κ_j s_0),-csch(κ_j s_0)],
          [-csch(κ_j s_0),coth(κ_j s_0)]].

At interior cuts, scaled elliptic trace estimates following (4.3)
bound the complete endpoint trace and conormal sequences by the same
first-mode exponential times a fixed power of h^-1. Solving these
two equations yields the incoming high-mode sequence from the
upstream trace with exp(-κ_j s_0), and from the downstream trace
with a round-trip exp(-2κ_j s_0). After division by the first-mode
exponential, all j>=2 together have norm at most

    C h^-N exp[-(sqrt(λ_2)-μ)s_0/(2r)]                    (5.5)

in the natural H^(1/2) trace norm at any fixed scaled exit slice.
To obtain the single operator bound, use csch(x)<=C exp(-x) for x>=1;
the remaining powers of κ_j are absorbed by half of the exponential.
The supremum over ALL j is then bounded by the displayed spectral gap.
The factor 1/2 permits fixed shifts of the slice and endpoints.
Thus (5.5) tends to zero. The reflected B_j at the exit are retained
and will form the full exit cell, rather than being discarded.

Finally, with a_p=ℓ_p and r_p=a_p h(1+β_p h),

    κ_(p,h)ℓ_p=μ/h-μβ_p+O(h),                             (5.6)

uniformly on the finite β box. Equations (5.4) and (5.6) pay both the
action and amplitude comparison. Curvature contributes a bounded
O(h) relative transport correction when the leading inlet is nonzero.
The known factor a_p³ below is an endpoint scale factor; equal leading
actions alone would not have supplied it.

## 6. Complete entrance/exit cells and the SAME positive-h root

Define the disk energy space E exactly as in S.md. Its first
summand is the energy of the decaying extension into a straight
semi-infinite tube; the second is the energy of the zero-extended
trace in a half-space. The functionals 1 and ψ_1 are bounded by
its L² control. Thus D_0+Λ_half is coercive E→E' and invertible.

For the entrance, attach the lower half-space to the positive tube
and use the lower-half-space background -t_3. Its trace equation is

    -1+Λ_half f_in=-D_0 f_in.

Its harmonic solution is nonnegative. Indeed its negative part,
after cutoffs, is an admissible finite-energy test: the background
is nonnegative in the lower half-space, and the correction is in
the homogeneous Sobolev energy class with its L^6 bound. Testing
gives zero negative-part energy. The nonzero background and the
strong maximum principle give a positive interior trace. Therefore
A_in=<f_in,ψ_1>>0.

For the exit, the negative tube is attached to the upper half-space.
Prescribe the growing component exp(-μ t_3)ψ_1 in the negative tube.
The complete trace equation is

    D_0 f_out-2μψ_1=-Λ_half f_out.

Symmetry of the full energy inverse gives

    ∫_D f_out=2μ<ψ_1,(D_0+Λ_half)^-1 1>=2μ A_in.          (6.1)

These cells include all transverse modes. Their finite-energy
corrections are unique: the difference has zero wall, no prescribed
linear or growing part, and lies in the energy class; cutoff energy
testing makes it zero.

At u=0, extend w_a-φ_a through material by zero and beyond the fixed
outer sphere with a bounded cutoff extension. Its gradient squared
norm is O(h³). Blow up an inner endpoint by its radius r_p in z
coordinates and divide values by r_p. This is bounded in the
homogeneous H¹ energy class and in L^6 on the rescaled R³. The
sphere tends to its tangent plane and the rounding width relative
to the radius tends to zero. In these coordinates

    φ_a/r_p → (q/k)Y_a(ξ_p) min(t_3,0).

The scaled Helmholtz mass term tends to zero. The lift's full volume
forcing is O(h³) times the cavity functions and also tends to zero
after this local scaling. No other mouth is at finite scaled distance.
Interior tests identify every weak limit with the entrance problem
and the displayed linear background. Zero-extension energy membership
preserves the zero side-wall condition. Compact tests and density in
the limiting Lipschitz cell avoid any unproved uniform corner estimate.
Energy uniqueness identifies the whole limit.

On any fixed positive scaled tube slice, compact trace convergence
and local elliptic estimates therefore identify the first decaying
coefficient, using its value and derivative projections, as

    A_inlet/r_p → -(q/k)Y_a(ξ_p)A_in.                     (6.2)

This projection cancels the reflected coefficient exactly. There is
no need to identify an inlet value alone with a one-way amplitude.
The local argument applies simultaneously to all three moments.

Combine (6.2), (5.4) and (5.6), then divide the outer receiver field
near mouth p by r_p exp(-κ_(p,h)ℓ_p). The receiver estimate (4.3)
gives bounded local energy extensions. After blowup, the limiting
half-space part has finite energy. Its negative-tube incoming part
is exactly

    -(q/k)Y_a(ξ_p) A_in exp(-μ t_3)ψ_1.

Every other incoming transverse mode vanishes by (5.5). On a fixed
negative slice, the remaining complete trace is in E; its modal
extension decays toward negative infinity and has finite energy.
Subtracting the displayed growing part leaves precisely the exit
cell's correction class. The other physical mouths escape to
infinity under this blowup; the full receiver energy and L^6
extension prevent an additional constant or non-energy background.
Energy uniqueness gives the complete exit cell limit.

Compact L² trace convergence holds on each fixed rescaled disk.
The true sphere is a C¹-small graph there. The rounded fringe has
vanishing rescaled area and bounded L⁴ trace, so its L¹ contribution
vanishes. Restoring physical area r_p²/k² and using (6.1) proves

    ∫_(aperture p)Tr w_a^phys dS
       =[-qη/k³] r_p³ exp(-κ_(p,h)ℓ_p)Y_a(ξ_p)
                           +o(h³ exp(-μ/h)).              (6.3)

Here an o term is asserted per entry; when Y_a(ξ_p)=0 its normalized
limit is zero. Since the system is finite, (6.3) is an operator
statement on C³, uniformly on compact β boxes. Together with (4.3),
it gives the total-variation bound and the entire mass law at u=0.
It retains the same exterior interactions used to prove (4.3);
none have been replaced by an independent terminal impedance.

The trace in (4.3) is Banach-valued holomorphic on |u|<=c h², with
L¹ norm at most C t_h. Cauchy's estimate in each of the six fixed
coordinates gives

    ||D_u Tr_(S_L)w_a||_(R^6→L¹)<=C t_h/h²

on the half-sized complex ball. The actual real tuning root from
§2 has |u_h(A)|<=C_A h³, inside that ball. Hence

    ||Tr w_a(u_h(A))-Tr w_a(0)||_L¹<=C_A h t_h.            (6.4)

This transfers the whole mass and variation estimates to the SAME
real root. An absolute O(h³) error would not suffice at this step.

For completeness, let μ_(h,a)=t_h^-1 Tr w_a(u_h)dS,
let d_h be the largest physical aperture distance from its center,
and put

    e_mass(h)=max_a Σ_p |μ_(h,a)(aperture p)
                       -γ a_p³ exp(μβ_p)Y_a(ξ_p)|,
    M_TV=sup_(small h) max_a ||μ_(h,a)||_TV.

Then d_h=O(h), e_mass(h)→0, and the exact exterior Poisson
representation yields

    ||t_h^-1 w^phys-H||_(C³→X)
          <=sqrt(3)[K_0 e_mass(h)+K_1 d_h M_TV].            (6.5)

The identical bound with K_(∞,0),K_(∞,1) holds into C^0(S²)
for ordinary far fields, and with their fixed derivative analogues
into C^j. This uses weak concentration with a bounded variation
norm, not convergence of a smooth trace to a Dirac mass in total
variation. It controls the whole field, including all angular
orders, on the fixed complex collar.

If G=F*F>0, write g=λ_min G,
δ_G=||t_h^-2G_h-G||_op and δ_b=||t_h^-1b_h-b||_2.
For δ_G<=g/2 and (A-ikG)c=b, the exact system at u_h(A) gives

    ||t_h α_h-c||_2
           <=2/(kg)[δ_b+kδ_G||c||_2]=e_c(h).               (6.6)

If e_H is the right side of (6.5), the complete field bound is

    ||U_D-(V+Hc)||_X
        <=C K_0 h³+e_H||c||_2+(||H||_(C³→X)+e_H)e_c(h).    (6.7)

The same exact far-field columns define b_h,G_h and their limits.
In particular δ_G can be bounded by
(2||F||+||t_h^-1F_h-F||)||t_h^-1F_h-F|| in L² operator norm,
and δ_b by 4π times the C^0 operator error. All Gram cross terms
survive. This completes the physical transfer part of the candidate.
# Proof, §§7–9: complete target approximation, passive repair and final scope

This finishes the one AUTHOR_UNVERIFIED candidate. No intermediate
assertion in this proof is promoted to a fact or used in a later,
separate theorem. The whole candidate remains subject to verification.

## 7. Whole-field topology and an actual two-phase target

The complete Poisson series in S.md follows by expanding an arbitrary
sphere trace in spherical harmonics, solving each outgoing radial ODE,
and using the nonzero Hankel denominators from §2. Evaluation at a
Dirac trace uses the sphere's addition formula and physical area L²dω.
The far-field formula follows from
h_j^(1)(kr)=(-i)^(j+1)exp(ikr)/(kr)+O(r^-2) at each fixed j; the
factorial decay of 1/h_j^(1)(kL) permits passage through the full sum.

Here are full convergence estimates, including the complex observation
domain. For ω=u+iv∈Q_σ one has u·v=0 and |u|²-|v|²=1.
The addition formula, continued polynomially in its two arguments,
gives

    Σ_n |Y_(j,n)(ω)|²
       =(2j+1)P_j(ω·bar ω)/(4π)
       <=(2j+1)exp(2σj)/(4π).

The last inequality follows from
P_j(cosh t)=π^-1∫_0^π(cosh t+sinh t cos θ)^j dθ<=exp(jt),
with t<2σ. For real ξ the corresponding norm is
sqrt((2j+1)/(4π)), and its tangential derivative has squared summed
norm j(j+1)(2j+1)/(4π). Applying Cauchy–Schwarz to each finite
degree yields precisely K_0 and K_1 in S.md.

The factored finite Hankel formula in §2 implies, uniformly on the
compact closure of D_(I,Δ),

    M_j<=C (L/a_*)^(j+1).

One can slightly enlarge the disk before applying this bound; the
strict inequality exp(σ)L<a_* remains available. Thus both complete
series converge. The far-field series has reciprocal factorial
decay, which pays every fixed angular derivative and y derivative.
These facts prove the asserted measure-to-X and measure-to-C^0
operator bounds. They prove bounded holomorphic extensions, not merely
real-axis smooth convergence. Real radial derivatives or analytic
wall charts strictly inside the same larger domain are controlled
by Cauchy's estimates with their explicit distance to its boundary.

For the fixed target B=B_(A_*), accepted fact c9b870abbc056ca4 supplies
the complete actual sphere continuation

    W(rω)=Σ_(j=0)^∞(2j+1)i^j
       [j_j(kr)-j_j(kA_*)h_j^(1)(kr)/h_j^(1)(kA_*)]
                                                       P_j(d·ω).

It is the actual same-p total field outside B and is homogeneous
Helmholtz on every punctured inner collar. The accepted statement
supplies its holomorphic realization and complete finite-derivative
convergence there. Thus g=W|S_L is a known complete target trace; it
is not defined by an unknown equal-data inner obstacle.
The difference W-V is outgoing outside C, and exterior Dirichlet
uniqueness gives W=V+Pg there. This also holds in the specified
complex observation domain by analytic continuation. That domain
has positive fixed radial and angular margins and contains the
entire S_(A_*), independent of m and h.

The collar Ω={L<|x|<A_*} is nonresonant at k². Indeed, putting
v(r,ω)=r u(r,ω) for u∈H¹_0(Ω) and integrating by parts in r gives

    ∫_L^(A_*) r²|∂r u|² dr =∫_L^(A_*) |∂r v|² dr
                       >=(π/δ)²∫_L^(A_*) |v|² dr.

Angular energy is nonnegative. Since δ=π/(2k), the full first
Dirichlet eigenvalue is at least 4k².

Suppose Re g and Im g were real-linearly dependent. Then g=e^(iθ)f
for a real trace f, including the zero-trace case. The real, unique
Dirichlet solution in Ω with data f on S_L and zero on S_(A_*)
makes e^(-iθ)W real throughout Ω. Its imaginary part is a real
Helmholtz solution on R³\{0}, so unique continuation makes it zero
in the exterior as well. But W=p+O(1/r) there. Along x=t d with
t_n=(θ+π/2+2πn)/k→∞ its imaginary part after that rotation tends to
one. This contradiction proves two-phase independence without a
genericity or phase assumption.

Both f_1=Re g and f_2=Im g are axisymmetric about d. The third
profile f_3(y)=e·y/L, with e⊥d, is a nonzero transverse degree-one
harmonic. It is orthogonal to all axisymmetric data under the
complete spherical Poisson far-field map. For any real profiles
f_a, their Gram has the complete expression

    G_ab=Σ_(j,n) f_(a;j,n) f_(b;j,n)
                           /[k²|h_j^(1)(kL)|²],           (7.1)

where f_(a;j,n)=∫_(S²)f_a(Lω)Y_(j,n)(ω)dω. This proves that it is
real symmetric. The far-field map is injective, since every
multiplier in (7.1) is positive; equivalently all its vanishing
coefficients force all trace coefficients to vanish.
Independence of f_1,f_2 therefore gives a positive two-by-two Gram.
The third row is orthogonal to it, with

    G^0_33=4π/[3k²|h_1^(1)(kL)|²].

For a positive two-by-two matrix its smaller eigenvalue is at least
determinant divided by trace. This proves the explicit positive
margin g_* in S.md, as well as E_0>0. These constants are fixed
before discretization. They can be small; no favorable uniform bound
over frequency or different targets is claimed.

The exact linked load for any real density f is

    4π(Pf)^∞(-d)=∫_(S_L) f ∂r V dS.                       (7.2)

One can check the normalization directly: the plane's degree-j
coefficient is 4πi^jY_(j,n)(d), and
j_j' h_j^(1)-j_j(h_j^(1))'=-i/(kL)². The derivative at S_L of
p-P(p|S_L) therefore has coefficients
4π(-i)i^jY_(j,n)(d)/(kL²h_j^(1)(kL)), exactly 4πP_y^∞(-d).
This proves (7.2) with physical area and the original unit plane.

Green's identity in the real collar Ω, where W is zero on the
outer sphere, gives

    Im∫_(S_L) bar g ∂r W dS=0.

Since ∂r W=∂r V+Λ_out g and the exterior flux identity is
Im∫bar g Λ_out g=k||(Pg)^∞||², this is

    Im((c^0)*b^0)+k(c^0)*G^0c^0=0.                        (7.3)

Every term comes from the SAME W, V and outgoing Poisson map.
No free illumination, arbitrary Neumann trace, or independent load
has been substituted. Nonresonance was used to prove the phase
independence; (7.3) itself follows from the actual full collar field.

## 8. Finite rows, independent endpoints, and the passive correction

Use the Banach kernel K(y)=(P_y,P_y^∞) with values in
Y=X⊕C^0(S²). Its physical Lipschitz constant is at most
K_1^Y=max(K_1,K_(∞,1)), and its supremum bound is
K_0^Y=max(K_0,K_(∞,0)).

Partition S_L into finitely many measurable cells of geodesic
diameter at most τ, with boundaries of area zero, and choose distinct
representatives y_p. Such partitions follow from a finite coordinate
atlas and small coordinate rectangles, assigning overlaps to the first
chart; further subdividing and retaining the positive-area cells gives
the desired finite partition. Define vector masses, not sampled values,

    v_p=∫_(cell p)(f_1,f_2,f_3)(y)dS_y.

For any c∈C³ of norm one, the kernel Lipschitz bound gives

    ||Σ_p K(y_p)(v_p·c)-∫K(y)(f(y)·c)dS||
                               <=K_1^Y τ∫|f(y)|_2 dS.    (8.1)

This is a complete-field and complete-far-field norm estimate.
No comparison of the source densities and Dirac measures in L²
or in total variation is asserted.

Perturb v_p to r_p with arbitrarily small Σ_p|r_p-v_p|_2 so that
every r_p is nonzero and their directions r_p/|r_p| are distinct.
For each successive p the forbidden set is the origin and finitely
many rays in R³; it has empty interior. Choosing a point in an
arbitrarily small ball outside it constructs the perturbation.
The added Y operator error is at most
K_0^Y Σ_p|r_p-v_p|_2. Therefore H^m_a=Σ_p r_(p,a)P_(y_p)
approximates H^0 in Y operator norm to any requested accuracy.

Route ξ_p=r_p/|r_p| to the already chosen y_p by §1. After their
finite lengths a_p=ℓ_p are fixed, choose

    β_p=μ^-1 log(|r_p|/[γ sqrt(3/(4π))a_p³]).

All quantities inside this formula have already been defined and
proved positive where required. The logarithms are finite. Choosing
any fixed compact box about these β_p, then taking h small, gives
positive radii. By (6.3) the normalized physical row is exactly r_p.
The a_p³ factor is retained, and γ is the proved common cell factor.
Thus the weights are set by an explicit geometric formula after the
paths are known. They are not fitted to unspecified transmission
coefficients, and the inner and outer directions are independent.
For this finite system all point separations are positive, even
when they are very small as the requested accuracy changes.

Let δ_b=||b^m-b^0||_2, δ_G=||G^m-G^0||_op and
δ_H=||H^m-H^0||_(C³→X). They tend to zero by (8.1) and the
perturbation bound: point evaluation at -d is continuous on C^0,
and C^0(S²) embeds in L²(S²) with norm sqrt(4π), so

    ||b^m-b^0||_2<=4π ||F^m-F^0||_(C³→C^0),
    ||G^m-G^0||_op
       <=(2||F^0||_(C³→L²)+||F^m-F^0||_(C³→L²))
                                ||F^m-F^0||_(C³→L²).      (8.2)

There are no discarded cross terms in (8.2).

For E_m=(c^0)*G^m c^0 we have |E_m-E_0|<=2δ_G.
Take quadrature fine enough that δ_G<min(g_*/2,E_0/4) and

    sqrt(2)δ_b+2kδ_G<kE_0/4.

Then G^m>=g_*I/2, E_m>=E_0/2, and the scalar

    ρ_m=-Im((c^0)*b^m)/(kE_m)

obeys, by (7.3),

    |ρ_m-1|<=2[sqrt(2)δ_b+2kδ_G]/(kE_0)<1/2.             (8.3)

The vector c^m=ρ_m(1,i,0)^T is still real-rank two. It satisfies
the optical identity with the SAME finite b^m,G^m exactly.
The radial optical function

    Φ_m(ρc^0)=ρ Im((c^0)*b^m)+kρ²E_m

has derivative kρ_m E_m>=kE_0/4 at its new root. This is an
independent nonzero passive-correction margin; in particular the
quadrature optical residual is not silently ignored.

Here is the full symmetric interpolation, included internally.
For any real-rank-two c=x+iy and b=u+iv with real symmetric G,
the equation (A-ikG)c=b for real symmetric A is equivalent to

    A X=Y,       X=[x,y],       Y=[u-kGy,v+kGx].

Necessity gives X^TY symmetric. Its off-diagonal equality is exactly
Im(c*b)+kc*Gc=0. Conversely, let
Q=X(X^TX)^-1/2, R=Y(X^TX)^-1/2. Then Q^TQ=I and Q^TR is
symmetric. The matrix

    A=RQ^T+QR^T-Q(Q^TR)Q^T

is real symmetric and satisfies AQ=R, hence AX=Y. Its operator
norm is at most 3||Y||_op/σ_min(X). This proves sufficiency in
rank two. For our X_m, σ_min(X_m)=ρ_m>=1/2. No dependence-phase
case or rank-one sufficiency has been used. The third coordinate
remains in A_m, G^m, b^m and the whole complement.

This yields the finite actual target matrix A_m. It is bounded for
all sufficiently accurate quadratures in its Euclidean operator norm,
and therefore also in Frobenius norm, since the dimension is fixed
at three. The six physical control functions may have small
geometric margins as m grows; no uniform bound on their inverse
or aperture threshold is inferred from this matrix bound.

Finally,

    ||H^m c^m-Pg||_X
        <=ρ_m sqrt(2)δ_H+|ρ_m-1| ||Pg||_X →0.              (8.4)

All terms in (8.4) use the complete target, not sampled wall values.
This overcomes the fixed-image rank objection by changing the
three-dimensional image with the chosen target. It does not make
one fixed three-column image dense in a full function space.

## 9. Order of choices, complete consumer and exact-root countertests

Given ε>0, first choose the finite partition and row perturbations
so that (8.4) is below ε/2 and all the displayed Gram and passive
margins hold. This fixes m, ξ_p, y_p and H^m,b^m,G^m,c^m,A_m.
Route the finite endpoint lists and fix their lengths, β values,
protected controls and compact parameter box. They define an actual
finite smooth geometric family in the SAME fixed housing and around
the SAME fixed degree-one reference cavity.

Only now take h>0 sufficiently small to pay all fixed geometry
thresholds, the full complementary inverse, real Schur contraction,
cell and curvature estimates, same-root analytic estimate, and
(6.7)<ε/2 with c=c^m. Combining (6.7) and (8.4) proves

    ||U_(D_(h,u_h(A_m)))-W||_X<ε.

The bound holds for all sufficiently small positive h for this
finite design. No interchange of limits in h and m has been made.
All legal material, boundary and own-fluid conditions are checked
before the scattering calculation. Full volume forcing, wall
sources, high cavity modes, high tube modes, original-plane
reciprocity and the entire real radiation Gram have been retained.

The abstract extension in S.md has exact requirements: on the fixed
spherical housing one must supply the complete actual same-p W on
all of G_C; its trace and three real profiles must give the stated
positive Gram and rank-two optical margins in the fixed observation
space. The concrete concentric spherical target above pays every
one of those conditions internally. For an arbitrary nonspherical
or toroidal housing, its full Poisson mapping spaces, target
continuation and compatible embedded cavity are separate obligations;
this proof does not relabel them as already solved.

For the actual original CB-pair consumer one still needs a fixed
finite m, a strictly positive h and a distinct legal enclosing B'
with positive separation for which the ACTUAL field

    U_(D_(h,u_h(A_m)))|_(∂B')=0

on the ENTIRE wall. Only that premise gives exact equal full complex
FF4 by exterior uniqueness. This packet supplies no real wall
phase inverse or residual-specific nonlinear correction establishing
that premise. An arbitrarily small X residual does not establish it.

In fact, for the chosen spherical B it cannot occur: every
D_(h,u_h) is contained in C compactly inside B and is distinct
from B, while accepted c9b870abbc056ca4 gives a singleton full CB
fiber for the sphere. An exact zero would contradict that accepted
fact. The same diagnostic applies at the exact hypotheses of
accepted 536348d713ad1b11 and c20a00c4648e849b for their respective
strong-analytic prolate and oblate neighborhoods. These tests do
not impose a uniform positive lower bound on all approximate
residuals over degenerating aperture families.

The sequence is not a legal-limit construction: openings shrink,
the reference closed cavity disconnects from the exterior, and
the limiting material has two wall components. Its resonant
response need not be continuous under that singular limiting
operation. No compactness or exact-root inference is made from it.

This ends the candidate proof. Its independent mathematical
correctness remains unverified; no native gate was called.
