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
