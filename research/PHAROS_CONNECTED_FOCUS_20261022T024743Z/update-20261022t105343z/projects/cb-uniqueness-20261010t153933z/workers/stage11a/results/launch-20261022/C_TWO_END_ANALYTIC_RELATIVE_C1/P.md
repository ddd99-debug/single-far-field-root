# Complete proof attempt

Status: AUTHOR_UNVERIFIED. This proof does not invoke d24a21d997b0ac61,
the rejected finite-multiplet submission, or an unverified worker lemma
as a predecessor. All two-end and parameter estimates used below are
included here. Symbols refer to the complete statement S.md.

## 1. Geometry and the full closed kernel

Work first at frequency one. The convolution defining (2) satisfies
m_delta<=min and |m_delta-min|<=delta, by concavity and the zero mean of
the mollifier. Each partial derivative is nonnegative and their sum is
one. If one entry is smaller than all others by more than 2delta, the
convolution equals that entry: the minimum on the entire convolution
support is then a fixed affine coordinate, whose convolution equals
itself. Thus only neighborhoods of the six sphere/tube intersection
circles are changed.

In the transition of theta, the chamber's transverse radius is bounded
below by sqrt(3)pi/2, whereas a0 tends to zero. The tube constraint is
therefore inactive on the material boundary there. At each of the six
intersection circles only one sphere and the cylinder are active. The
sphere gradient has axial component bounded away from zero; the cylinder
gradient is transverse. Their inner product is O(h). Every convex
combination of these gradients is consequently nonzero, with a uniform
lower bound in the relevant collars. This remains true in the h^4
rounding region. The level set has a compact embedded smooth boundary
and the specified material side.

Before rounding its meridian section is

    F(x1)<rho<H(x1), H(x1)=sqrt(16pi²-x1²),
    F=max{a0,sqrt((pi²-(x1+2pi)²)_+),
                 sqrt((pi²-(x1-2pi)²)_+)}.

It is a disk whose upper and lower graphs meet at the two outer exits;
its closure has positive distance from the axis for fixed h. Rotation
gives a disk times a circle and a connected torus boundary. For each
edge, use the two active constraint values as transverse coordinates.
Along lines in direction (1,1), both the minimum and its convolution
increase with derivative one. Their zero graphs differ by at most delta.
Translation between these graphs, interpolated to the identity outside
the collar, gives a homeomorphism of the two meridian sections. These
collars are disjoint. The rounded material thus has the same topology.
The axial open tunnel joins both chambers to the unbounded exterior.
The rounding only enlarges this fluid in attached edge collars; the
same local graph description excludes a detached fluid component.

The vector field Y_h vanishes unless -pi+M r0<x1<pi-M r0 and |y|<3r0.
On its support |Y_h|<=C r0 and ||DY_h||<=C. Each axial derivative
contributes r0^-1 but is multiplied by y=O(r0). From (1), uniformly on
the complex disk |q|<4,

    r0/h ->1, c_h(q)=O(h),
    ||c_h(q)Y_h||_infinity=O(h²),
    ||D(c_h(q)Y_h)||_infinity=O(h).                        (16)

The square roots defining r_h are holomorphic there for small h:
B_h(0) tends to positive infinity, and B_h(q)²+1 stays in a disk about
B_h(0)² of relative radius O(h), disjoint from zero and the negative
real axis. For real q, the Lipschitz norm in (16) is less than 1/2.
Consequently Phi_h(q) is injective, locally invertible, proper, and onto
R³, and has a smooth inverse. It fixes the stated mouth neighborhoods.
At the core wall beta=1 and xi_h=1; the radius is precisely r_h(q).
T_t is another ambient diffeomorphism for a fixed small real t box.
Their supports are disjoint. This proves all legal-geometry claims.

On a radius-pi ball the positive normalized first mode is

    phi(z)=sin(|z-c|)/(sqrt(2)pi |z-c|),
    partial_nu phi=-Q, Q=1/(sqrt(2)pi²).

Direct radial integration gives ||phi||_2=1. For compactly supported
smooth v, integration of the equation -Delta phi=phi yields

    integral(|grad v|²-|v|²)
               =integral phi² |grad(v/phi)|².

The identity and approximation give nonnegativity on H¹_0. Equality
forces v/phi to be constant in the interior and hence v to be a multiple
of phi. Compactness into L² gives a strictly positive spectral gap on
the orthogonal complement. The disjoint two-ball problem therefore has
exactly the two indicated modes at one; higher modes have not been
discarded. Small t preserves the simple ground states and their gaps.

For completeness, pull a closed chamber back by T_t. Its Dirichlet form
has coefficients J_t DT_t^-1 DT_t^-t and its mass has coefficient J_t,
where J_t=det DT_t. They are holomorphic in complex t near zero in
bounded-form norm. The eigenfunction equation, with the condition
integral psi_hat(t)² J_t=1, can be solved on the ground state's full
orthogonal complement by its gap. The derivative of the normalization
fixes its ground component. A Neumann series and the scalar eigenvalue
equation give a holomorphic normalized eigenpair on a fixed complex t
polydisk. On real t its branch is the positive ground state. Denote its
eigenvalue by lambda_i(t_i). Both its pullback H¹ norm and the derivatives
needed below are bounded on a smaller fixed polydisk. On fixed mouth
patches T_t is the identity, and elliptic estimates give the same
holomorphic bounds for the full local normal derivative. In particular
this derivative tends to -Q as t tends to zero.

## 2. Uniform inverse on the complete complement

Use the ambient zero-material subspace of H¹(B_(8pi)). At h=0 this is
the sum of H¹_0(C_-), H¹_0(C_+), and the exterior-annulus space with zero
trace on S_(4pi). Every member of this limiting space is admissible in
the base h-domain. A bounded sequence in the h-spaces has a weak H¹
limit zero on every compact subset of limiting material away from the
three axial segments. These segments have volume zero. The ambient H¹
function therefore vanishes in the limiting material and has the zero
sphere traces required for that direct sum. Moments pass to the limit
by strong L² convergence. This also proves convergence of the moment
complements needed for the following argument.

Let Lambda_0 be the static outgoing map at S_(8pi), with multipliers
-(l+1)/(8pi). The positive reference energy is explicitly

    Q0(u)=integral |grad u|²
                 -<Lambda_0 gamma u,overline(gamma u)>.    (17)

It controls the ambient H¹ norm. Indeed the boundary term controls the
L² trace, and failure of the resulting Poincare estimate would produce
an L²-normalized sequence with gradients and outer traces tending to
zero. Compactness makes its limit a constant with zero trace, a
contradiction. The form defined by integral grad u·grad v minus the
static boundary term has its positive energy at (u,overline u), never
at (u,u).

The mass form is compact relative to (17). The difference of the outgoing
and static DtN maps is also compact in the trace-form topology: spherical
Hankel recurrences give multiplier difference O((l+1)^-1), while the
trace norm has weights comparable to l+1. Cutting off spherical modes
therefore approximates the difference in operator norm. Each restricted
form on the real moment kernel, complexified, is Fredholm of index zero.

The limiting chamber complements have no kernel by the full gap from
section 1. The limiting exterior has none either. Testing its homogeneous
equation by its conjugate gives zero imaginary outer flux. The Hankel
Wronskian makes every outgoing spherical multiplier's imaginary part
strictly positive, so all outer trace coefficients vanish. The outgoing
normal derivative then vanishes, and continuation of the Helmholtz
equation gives zero throughout that exterior component.

If the base complement inverses were unbounded, choose unit H¹ vectors
whose residuals in its full dual tend to zero. Their weak limit solves
the limiting complementary problem, by testing against the limiting
space just described, and is zero. The compact mass and DtN remainders
then tend to zero in their energy identity. The residual tested against
the conjugate vector and (17) contradict its unit norm. This proves a
uniform bound on the entire complement; it is not an inverse on the two
ground moments.

Pull (4) back to this same base space. Because the supports are disjoint
and remain separated under the small deformations, the real composition
T_t Phi_h(q) equals Id+c_h(q)Y_h+t_-X_-+t_+X_+ pointwise. This last
expression defines its complex continuation; no smooth spatial cutoff
is evaluated at a complex point. For complex q,t let J be the
determinant of its derivative and A be J times its inverse derivative
times its inverse transpose. The pulled bilinear form is

    integral(A grad u·grad v-Juv)
                    -<Lambda_out gamma u,gamma v>.        (18)

The outer sphere is fixed. From (16), the difference from the base form
is O(h+|t|) in H¹-to-dual operator norm, uniformly on |q|<4. The moments
are the integrals of the pulled ground states times the volume Jacobian
on the fixed chambers. They depend holomorphically only on t, since
Phi_h is the identity there. Let Psi_t denote the two ground-state
columns on the base domain and M_t the moment map. Their bilinear
normalization gives M_t Psi_t=I. The projection I-Psi_t M_t transports
the original moment kernel to the current one and is an isomorphism
on those kernels for a fixed small t polydisk. Its difference from the
identity is O(|t|), independently of h.

On a fixed sufficiently small complex t polydisk and |q|<4, the
transported operator differs by less than half the inverse margin of
the base operator. The Neumann series gives a holomorphic inverse with
norm at most twice the base bound. Replacing Lambda_out by its complex
conjugate gives the same statement: at real base parameters it follows
by conjugation, and the same perturbation estimate applies. This proves
the uniform complex complement margin, not merely fixed-h analyticity.

## 3. Small lifts and a holomorphic root of the two real equations

Write all objects on the base domain. The residual of a normalized
closed ground state against a zero-moment test consists only of its
normal derivative on its two exposed sphere caps. The eigenvalue term
is (lambda_i(t_i)-1)ell_i(w)=0. The cap areas are O(h²), and the fixed
sphere H¹-to-L⁴ trace estimate gives

    |a(Psi_i,w)|<=C h^(3/2)||w||_H¹.                     (19)

This holds uniformly for complex q,t in the above boxes. The q
deformation is disjoint from the chamber, and the t-deformation is the
identity on the caps. The coefficient on each cap is uniformly bounded
by the closed-chamber analytic estimates in section 1. The complete
inverse then yields

    z_i=Psi_i+w_i, ell(w_i)=0, ||w_i||_H¹<=C h^(3/2),
    Z_ij=delta_ij(lambda_i(t_i)-1)+O(h³).                  (20)

To see the improved second estimate, expand a(z_j,z_i), use
a(z_j,w_i)=0, and bound the remaining residual against w_i by (19).
There is no O(h^(3/2)) matrix remainder being substituted at an
exponential scale. The O(h³) remainder in (20) is holomorphic and
uniform on the fixed t polydisk, so its first t derivatives are O(h³)
on a smaller fixed polydisk by the Cauchy formula.

Define sharp on holomorphic coefficient functions by
f^sharp(q,t)=overline(f(overline q,overline t)), and set

    H_i(q,t)=(Z_ii(q,t)+Z_ii^sharp(q,t))/2.                (21)

This is holomorphic, and equals Re Z_ii on real parameters. The closed
eigenvalue is real for real t and hence equals its sharp. Differentiating
the normalized closed eigenvalue equation at zero and integrating by
parts gives

    lambda_i'(0)=-integral_(partial C_i)
                      (X_i·nu_i)(partial_nu_i phi_i)²<0. (22)

The differentiated eigenfunction contributes twice its pairing with
(-Delta-1)phi_i=0; the derivative of its norm cancels the eigenvalue
mass term, leaving exactly the displayed moving-wall term. Off-diagonal
t derivatives of the closed eigenvalues vanish because the supports
are disjoint.

Let l_i be the analytic local inverse of lambda_i(t_i)-1 near zero.
Writing (21) as its diagonal closed eigenvalue plus epsilon_i(q,t),
(20) gives |epsilon|+||D_t epsilon||<=C h³. The map

    t_i -> l_i(-epsilon_i(q,t))

is a contraction of a ball |t|<=C1 h³ into itself, with contraction
constant at most C2 h³<1/2, uniformly for |q|<4. Its iterates from zero
converge uniformly and holomorphically, giving t_h(q). Uniqueness and
sharp symmetry imply t_h(overline q)=overline(t_h(q)). For real q it
is therefore the actual root (8). Cauchy's formula on |q|<4 gives

    sup_|q|<=3 (|t_h|+|t_h'|)<=C h³.                     (23)

All remaining complex bounds follow this same branch, not separate
retunings of the auxiliary forms below.

For comparison, the old real family with r_h(q) substituted directly
into the mollified minimum has the same complement and (19)--(22),
uniformly for real q in a fixed bounded interval. Its t-deformations
have a uniform complex t extension even though no complex q extension
has been supplied. The real implicit-function argument gives its
smooth same-root t_h(q)=O(h³). This recovers that part of the old C⁰
candidate without differentiating its q-asymptotics.

## 4. Complete source, flux, and plane-load identities

For real parameters, decompose any test u as sum_i ell_i(u)z_i+w with
w in W. Symmetry of the bilinear form gives

    a(z_j,u)=sum_i Z_ij ell_i(u),
    a(v_d,u)=L_d(u)-sum_i b_i ell_i(u).                   (24)

Their fluid equations are Lz_j=-sum psi_i Z_ij and
Lv_d=sum psi_i b_i. Extending by zero through the material adds the
complete material-outward conormal distributions. Integration by parts
against compact ambient tests fixes their positive sign in (10).
The exact outgoing, respectively affine-plane, outer boundary condition
removes any artificial sphere source. For Z alpha=b the volume terms
cancel and v_d+z alpha is the original physical field.

If Z alpha=0, z alpha is an outgoing homogeneous zero-wall field on
the connected full fluid. Its outer flux vanishes, every outgoing
spherical coefficient vanishes, and continuation gives z alpha=0.
Its moment vector is alpha, so Z is invertible.

Since the moments are real, ell(overline z_i)=ell(z_i)=e_i. Thus
a(z_j,overline z_i)=Z_ij. Applying the conjugated Green identity to
z alpha gives

    -Im(alpha* Z alpha)=k ||F alpha||_2²/(16pi²).         (25)

The factor follows directly from z alpha=exp(ikR)F alpha/(4pi R)
and its radial derivative, integrated over R² d omega. Bilinear
symmetry Z=Z^t turns its Hermitian imaginary part into its entrywise
imaginary part. Hence F*F is real symmetric and (9) retains every
cross entry. Finally, integration of the bilinear Wronskian of z_i
and exp(ikd·x) on a large sphere gives

    L_d(z_i)=F_i(-d).                                    (26)

One way to evaluate the Wronskian without suppressing angular modes is
to expand the plane in the complete regular spherical waves and z_i in
the complete outgoing waves. Their radial Wronskians pair equal angular
indices, and the spherical addition expansion evaluates the sum at -d.
With the outgoing factor 1/(4pi R), the factor is exactly one. Equally,
the representation formula for an outgoing field outside a sphere gives
F_i(omega)=integral_sphere(z_i partial_r exp(-ik omega·x)
-exp(-ik omega·x)partial_r z_i); putting omega=-d gives (26).

These are derivations on the actual geometry. They agree with the
source conventions in accepted fact 5548e170a60211ff, parts 2--3; none
of that fact's matching-pair hypotheses or channel examples is imposed
here or used to infer this construction.

## 5. The receiving estimate with the conjugation retained

Cut the two outer tubes at fixed multiples of h from the housing poles.
The receiving region consists of the full exterior up to S_(8pi), the
two rounded exits, and their short tube pieces. For a solution with
arbitrary complete traces at the cuts, zero material wall, and the
outgoing condition, its real bilinear energy obeys

    Re a_rec(u,overline u)>=c ||u||_H¹(rec)²              (27)

for small h. The same assertion holds with only one exterior port.

Here is a compactness proof including arbitrary cut data. Reflect a
function over each cut into one additional strip of length comparable
to h and then cut it off over another such strip. The zero lateral
trace and disk Poincare estimate ||u||_L²<=C h||grad_y u||_L² bound
the cutoff cost. Zero extension through material then gives a bounded
H¹ extension into a fixed ball. The gradient/outer-static-trace energy
on the receiver controls its H¹ norm uniformly: the fixed exterior
annulus has the trace Poincare bound, and each short stub and lip is
controlled by that extension and the transverse estimate. If (27)
failed, choose unit receiver solutions with real energy tending to a
nonpositive number. Their extensions have a weak H¹ and strong L²
limit on the filled-housing exterior, with zero housing trace.
Their homogeneous equations can be tested away from the two mouth
points. A cutoff removing a ball of radius epsilon about such a point
has squared gradient integral O(epsilon); approximation of smooth tests
then removes the points from the weak equation. The limiting outgoing
zero-wall solution vanishes by the flux argument of section 2.
Compactness of the mass and outgoing-minus-static boundary terms now
makes them tend to zero, while the static energy retains a positive
multiple of the unit norm, contradicting the assumed energy values.

The projected receiver assertion in the old C⁰ proof is justified by
the same argument when the receiving region also contains the second
chamber and ell_+(u)=0. The limit on that chamber lies in its full
ground complement and solves the restricted homogeneous equation;
the spectral gap kills it. Without this moment condition the limiting
ground state would invalidate the argument. In the present proof the
inner interaction is treated by the full complementary resolvent in
section 8, so no inverse on an unprojected resonant receiver is used.

All receivers actually used to transport the outer columns in this
proof are geometrically fixed in q,t. Consequently (27) applies without
change to their complex input fields along the complex branch (23).
It is a Hermitian energy assertion about a real physical receiver, not
positivity of a complexified whole-domain form.

## 6. Full entrance and exit cells, and a relative outer bound

The trace norm X in S.md is the sum of the cylinder and half-space
Dirichlet energies. Their sum is coercive on its completion and has a
bounded inverse X' to X. The functional 1 is continuous there by the
trace Sobolev inequality; chi_1 is another such functional. In coordinates
with the chamber half-space s<0 and tube s>0, a unit incoming linear
field -s has trace f_in satisfying

    -1+H0 f_in=-D0 f_in.

This proves the definition in (7). The variational solution is real and
nonnegative: testing its negative part in the joined-domain energy
problem eliminates that part. The nonzero forcing and the interior
maximum principle then give A>0. At the opposite end, a unit growing
mode exp(-mu s)chi_1 in the tube s<0 has trace f_out satisfying

    (D0+H0)f_out=2mu chi_1,
    integral_D f_out=2mu A.                               (28)

The last identity follows by symmetry of the inverse, paired with 1.
These equations retain the full disk and half-space operators.

At a chamber entrance of radius a, rescale about its pole by a and
divide z_i by a. Section 3 gives a bounded Dirichlet-energy norm for
the rescaled correction (z_i-Psi_i)/a, because its squared unscaled
norm is O(h³) and a/h stays bounded above and below. The ground state
divided by a tends on bounded sets to Q(-s)_+ for the matching chamber,
and to zero for the other. The sphere becomes a plane in C¹ on bounded
scaled sets, and the rounding width divided by a tends to zero.
The new transition has scaled coefficients differing by O(h) from
those of a cylinder; it also disappears in the limit. The volume
forcing in (24), rescaled in the equation, tends to zero on these sets.

These observations give the entrance limit as a weak variational
solution in the joined half-space/half-cylinder. To justify testing
through the limiting lip, first remove an epsilon collar of its edge,
use smooth compact tests on the remaining Lipschitz pieces, and then
approximate an arbitrary finite-energy test in the joined Lipschitz
domain by such tests. Equivalently, flatten the two intersecting walls
away from their edge and use their zero trace; the h⁴ rounding changes
only a collar shrinking to that edge. The zero extensions are H¹-bounded,
so their limits vanish off the limiting fluid. The limiting joined
domain is Lipschitz, and its H¹ functions with zero extension outside
are exactly its zero-wall energy space. Compactly supported functions
inside it are admissible for small h, giving the converse test
approximation. The limit is therefore the whole cell solution.

Its finite-energy correction is unique: subtract two solutions, test
their harmonic difference by expanding compact cutoffs, and use the
finite Dirichlet norm and Sobolev L⁶ bound to pass to the limit. The
gradient norm is zero and the zero wall makes the constant zero. Thus
the matching entrance trace at a fixed positive scaled slice s=C
converges to Q exp(-C D0)f_in; the other trace converges to zero.
Convergence is strong in X at that slice. In fact a fixed cylinder
slab around it is away from the lip, has uniformly smooth lateral
boundary after scaling, and has uniformly elliptic coefficients.
Difference-quotient estimates and boundary flattening give a uniform
H² bound on a smaller slab. Compactness of its trace into H^(1/2)
with the zero lateral condition gives the claimed X convergence.

For complex q on |q|<3, the same rescaled trace is uniformly bounded
in X, by the H¹ correction estimate, the fixed smooth cylinder slab,
and the O(h) coefficient perturbation. No positivity of a complex
cell is assumed to obtain this bound. We will derive its parameter
convergence from its real limit in section 10.

To obtain a relative bound at the exits, consider both entire outer
cylinders between cuts C h from their chamber poles and C h from
their housing poles. Their common length is L_o=pi-2C h. Inlet
conormal work is bounded by C h³. Indeed z_i has H¹ norm O(h^(3/2))
on a cylinder slab about each inlet, where the reference ground state
vanishes. Transverse Poincare and rescaled interior estimates bound
the trace and conormal on its middle slice, and their dual product
scales as h³. This applies also to every complex q,t under consideration.

Choose b_h=lambda_h-c0 for a fixed c0>0. On the cylinders use the
weight exp(b_h s), and on the common receiver use the constant terminal
weight exp(b_h L_o). Test the homogeneous equation by this weight
squared times overline u. Every conormal interface term cancels.
Taking the real part gives the cylinder energy

    integral (|grad(exp(b_h s)u)|²
                          -(1+b_h²)|exp(b_h s)u|²)

plus exp(2b_h L_o)Re a_rec(u,overline u), equal to the inlet work.
The transverse energy has positive margin

    mu²/h²-1-b_h²=2c0 lambda_h-c0²>=c/h.

By (27) the receiver contribution controls its full H¹ norm. Hence

    ||z_i||_H¹(rec)<=C h^(3/2)exp(-pi lambda_h),
    ||g_j(z_i)||_L¹(S_(4pi))<=C tau_h.                    (29)

For the second inequality, extend across the receiver cuts as above,
take the fixed-sphere L⁴ trace, and use that each trace is supported
on a cap of area O(h²). Holder contributes h^(3/2); the first estimate
contributes the other h^(3/2). The exponential change from the C h end
pieces and c0 is bounded by a fixed constant. Both mouths and all
their mutual exterior interaction remain in (29).

The exact cylinder DtN, in its complete area-normalized transverse
basis, has blocks

    kappa_n [[coth(kappa_n L),-csch(kappa_n L)],
             [-csch(kappa_n L),coth(kappa_n L)]],
    kappa_n=sqrt(mu_n²/a²-1).                              (30)

The trace energy weights are comparable to kappa_n. After dividing
the transmission by the first-mode exponential, the operator norm on
the orthogonal transverse complement tends to zero: its multipliers
are bounded by a fixed power of h^-1 times
exp(-(mu_2-mu)L/a). Taking the supremum over all n>=2 proves the norm
bound, so the discarded transmission is estimated on the full space.
Reflected modes are not removed.

Rescale an exit by h and divide the field by h exp(-pi lambda_h).
Equation (29) bounds its complete half-space Dirichlet energy and L⁶
norm. On a finite tube segment the exact two-end solution of (30)
splits into the incident decaying-from-the-source part and the full
reflected part. The entrance limit and the preceding all-mode estimate
identify the incident part as Q A exp(-mu s)chi_1 for the matching
lift and zero for the other lift. The factors at the displaced cuts
cancel: exp(-mu C) at the inlet and exp(2mu C) from shortening the tube
give the value of exp(-mu s) at the exit cut s=-C. Terms due to the
exit value reflected back to the entrance are bounded by (29) times
another full transmission and vanish at this normalization.

Any two possible exit limits have the same incident mode; their
difference is a zero-wall finite-energy harmonic function on the
joined cell and is zero by the cutoff argument above. Its trace at
the aperture is thus Q A f_out for the matching lift and zero for
the other. In a fixed spherical chart z_j(h y) about each housing
pole, extend the scaled trace by zero to |y|<2. Its L⁴ norm is bounded
by (29) and the fixed-sphere trace bound. On compact subsets of the
unit disk away from the lip it converges by local elliptic estimates.
The annular remainder near the lip has arbitrarily small L² norm by
the uniform L⁴ bound and its arbitrarily small area. The traces
therefore converge in L²(|y|<2). The chart Jacobian divided by h²
tends to one. We obtain, uniformly for real bounded q,

    tau_h^-1 integral g_j(z_i) ->gamma0 delta_ij.          (31)

Uniformity follows by applying the same subsequence and uniqueness
argument to any real q_h in a compact interval. Nothing here is a
nonresonant-receiver theorem applied to the second ground state.

On each fixed exterior observation set, the filled-sphere Poisson
kernel and its spatial derivatives are smooth in the boundary variable.
Its far-field kernel and all fixed angular derivatives are also smooth.
The L¹ estimate (29), the diameter O(h) of the caps, and (31) give

    z_i/tau_h ->gamma0 P_i,
    F_i^dim/tau_h ->gamma0 P_i^F                         (32)

in all the asserted full exterior and angular C^m norms, for real q.
For complex |q|<3, those same normalized quantities are uniformly
bounded and holomorphic in those Banach spaces, by (29) and the fixed
Poisson representation. We have not inferred such a bound from an
absolute O(h^(3/2)) error.

## 7. Background and its original amplitude

Extend the filled-housing total field by zero inside the housing.
It has zero chamber moments for all t and is unchanged by the q,t
pullbacks. Its residual on W is exactly its smooth housing conormal
integrated on the two exposed caps. The fixed-sphere L⁴ argument
therefore bounds the residual by C h^(3/2). The complete complex
complement inverse proves, on the fixed base space,

    ||v_d-V_d^ball||_H¹<=C h^(3/2)                        (33)

uniformly for |q|<3 on the root. Exterior elliptic estimates give the
same convergence in every fixed exterior C^m norm. The functions are
holomorphic in q there. The plane on the outer sphere is unchanged;
there has been no choice or rescaling of an incident field.

## 8. The actual two-end interaction on its product scale

Cut the new inner core at x1=±(pi-C r0). Its length is
L_i=2pi-2C r0. In pulled coordinates the transverse scaling on this
core is the constant alpha=r_h(q)/r0. For complex q, separation in
the fixed disk basis gives (30) with kappa_n(q)=sqrt(mu_n²/r_h(q)²-1),
and the analytic area factors alpha on each endpoint coefficient.
Equivalently use moving area-normalized coefficients equal to alpha
times the fixed-base coefficients. This is an algebraic change of
coordinates, not evaluation of an eigenfunction at complex spatial
points. All its norms are uniformly equivalent since alpha=1+O(h).

The condensed form is a^0+E_h, where a^0 keeps the two full diagonal
coth blocks, and

    E_h(f,g)=-sum_n kappa_n csch(kappa_n L_i)
                 (f_-,n g_+,n+f_+,n g_-,n).              (34)

Use the norm consisting of the remaining H¹ energies and the endpoint
weights sum_n (mu_n/r0)|f_ends,n|². For real q it is equivalent to the
H¹ norm of the cylinder extensions; for complex q this equivalence
continues as a bound between the fixed trace norms. The explicit
blocks have Re kappa_n>=c mu_n/h, and their diagonal factors differ
from their real base factors by O(h) relatively. Their transmission
operator obeys

    ||E_h||<=C exp(-Re kappa_1 L_i)
                 <=C h³ exp(-2pi lambda_h),              (35)

uniformly for |q|<3. In the last step use the exact identity

    2pi kappa_1(q)=2pi lambda_h+3 log(1/h)+q

and boundedness of r0 kappa_1(q). The uniform complete complementary
inverse persists after E_h is removed, by its norm-small Neumann
series. Both moments remain retained.

Let u_i^0 be the moment lifts for a^0 at the same t_h(q), and R_W the
actual condensed complementary inverse. Solving the zero-moment
correction gives the exact identity

    Z_ij-Z^0_ij=E_h(u_j^0,u_i^0)
             -E_h(u_i^0,R_W[E_h(u_j^0,.)]).               (36)

The squared endpoint trace energy of u_i^0 is O(h³): its reference
ground state is zero near those cuts, (20) controls its correction,
and the cylinder-slab trace estimate controls the middle section.
It follows that

    |quadratic remainder in (36)|
                 <=C h³ exp(-2 Re kappa_1 L_i)=o(tau_h²), (37)
    |Z_-+-Z^0_-+|<=C tau_h²                              (38)

on the whole fixed complex disk. These are bounds at the product
scale, including the complete complement and exterior feedback.

For real q the matching first coefficients at the cuts are
r_h r0 Q A exp(-mu C)(1+o(1)); the opposite coefficients are o(h²).
This follows from the entrance trace limit on the fixed base disk;
r_h r0 is the conversion from field scale r0 to area-normalized
coefficients on radius r_h. All higher coefficients are bounded in
the full trace energy space. The operator estimate after (30) removes
their transmission only with a relative vanishing norm. Since
r0/r_h=1+O(h) and r0 kappa_1=mu+o(1), the two slice factors cancel
the shortening of L_i. Thus (36)--(37) give

    Z^dim_-+-Z^0,dim_-+
       =-2mu Q² A² r_h(q)³ exp(-2pi kappa_1(q))(1+o(1))
       =-2mu Q² A² tau_h² exp(-q)(1+o(1)).              (39)

The negative sign is the sign of the off-diagonal cylinder blocks.
The second equality uses
r_h³ exp(-2pi kappa_1)=tau_h²(r_h/h)³ exp(-q).

This also independently reconstructs the direct term of the old real
C⁰ family: there the cuts can be at C r_h from the poles, both
matching coefficients are r_h² Q A exp(-mu C), and the same cancellation
and (39) follow. The new transition regions have not been assigned
zero error; their rescaled coefficients converge to those of the same
cell, which is exactly what was used above.

## 9. Full exterior cross form at the same root

For a^0, cut at the filled housing sphere. Its trace is g_-+g_+,
supported on disjoint caps. Eliminating the whole exterior gives
-<Lambda(g_-+g_+),g_-+g_+>. Put each self term in its corresponding
local chamber/outer-tube form, retaining its diagonal inner-core
admittance. The remaining form is exactly

    J(u,v)=-<Lambda g_-(u),g_+(v)>
                         -<Lambda g_+(u),g_-(v)>.         (40)

The separated product energy and the original condensed norm are
uniformly equivalent. Fixed smooth sphere cutoffs separating the two
cap neighborhoods are bounded multipliers in H^(1/2); the filled-sphere
Poisson map sends their traces boundedly into H¹ on the fixed exterior
annulus. Thus each separated exterior field is bounded by the full
trace norm, while summing the two fields gives the reverse bound.
Interior pieces are disjoint and keep their full norms.

The off-diagonal Lambda kernel is smooth on these separated patches.
The fixed-sphere trace estimate gives
||g_i(u)||_1<=C h^(3/2)||u||_energy, so ||J||<=C h³.
Removing J from a^0 by the complete complement Neumann argument gives
the bounded direct sum of the two local complementary inverses. Let
v_i be their local moment-one lifts. They are never inverses on their
retained ground states. The entire outer receiving proof applies to
each one-port problem, because its self exterior term is precisely
the filled-sphere Poisson form for that cap. Consequently

    ||g_i(v_i)||_1<=C tau_h                              (41)

uniformly on the fixed complex q disk, and, for real q,
integral g_i(v_i)/tau_h ->gamma0. The resolvent identity analogous
to (36) has leading off-diagonal term
-<Lambda g_-(v_-),g_+(v_+)> and remainder bounded by
C h³ tau_h²: each functional J(v_i,.) has norm at most
C h^(3/2)tau_h. It follows both that |Z^0,dim_-+|<=C tau_h²
for complex q and that

    Z^0,dim_-+/tau_h² ->-gamma0² Lambda_-+                (42)

for real q. Kernel continuity and the actual L¹ bounds justify the
last limit. Its real and imaginary parts have both been retained.
No local real diagonal was retuned a second time. All local forms
are evaluated at the original root t_h(q).

Together (32), (39), and (42) reconstruct the complete old real C⁰
formula as well as that for the replacement family. In particular
the exterior contribution is not a power-small remainder relative
to the direct term. Its imaginary coefficient agrees with the full
Poisson flux identity, and its real coefficient is E in (7).

## 10. Why the holomorphic bounds actually yield relative derivatives

Here is the elementary Banach-valued argument used, with its uniformity
spelled out. Suppose f_h is holomorphic and uniformly bounded with
values in a complex Banach space X on |q|<3. Suppose f_h converges in
X at every real q in (-2,2) to the restriction of a holomorphic f.
Then convergence is uniform on every smaller compact complex set,
and the derivatives converge on each further smaller set.

To prove the convergence assertion, subtract f. If a sequence h_n
and points q_n in a compact set violated convergence, choose norm-one
linear functionals L_n by Hahn--Banach with
|L_n(f_hn(q_n)-f(q_n))| bounded below. The scalar holomorphic functions
L_n(f_hn-f) are uniformly bounded. Cauchy estimates and Arzela--Ascoli
give a locally uniformly convergent subsequence on the disk, by an
exhaustion with compact subdisks. At every real q in (-2,2) their limit
is zero by the assumed norm convergence. The scalar power-series
identity theorem makes the limit zero on the disk, a contradiction.
The uniform complex bound is indispensable: epsilon_h sin(q/epsilon_h²)
is entire and tends uniformly to zero on a real interval, while its
real derivative is unbounded. On every fixed nonreal neighborhood its
modulus is unbounded as epsilon_h tends to zero, so it fails exactly
the complex bound proved here at the physical leakage scale.
The derivative assertion follows by integrating the uniform error
on a circle of any fixed smaller radius. The same proof works for
matrices, full trace spaces, and full function spaces; no finite-mode
replacement of X occurs.

Apply this result along the branch (23) to the following holomorphic
quantities, using the complex bounds proved in sections 6--9 and the
real limits proved there:

* entrance cut traces divided by h or r0, on the fixed scaled disk,
  with X norm, including both columns and both inner ends;
* exit spherical-chart traces divided by h exp(-pi lambda_h), extended
  by zero to the fixed disk |y|<2, with L² norm, for both mouths;
* z_i/tau_h on any fixed exterior C^m region, and F_i^dim/tau_h in
  the full angular C^m norm;
* (Z_-+-Z^0_-+)/tau_h² and Z^0_-+/tau_h², including their full
  resolvent remainders and full exterior forms.

The entrance traces are holomorphic because they are bounded linear
trace maps of the pulled-back holomorphic solutions, with fixed
coordinate charts. On a core, the analytic area conversion is included.
The outer charts are fixed in q. The full trace bounds in section 6
give the needed Banach bounds for these first two entries. Their real
limits are the cell traces specified there and are q-independent.
The other entries have explicit holomorphic limits (32), (39), (42).
Thus all these errors tend to zero together with their q derivatives
on |q|<=2. In each indicated norm the derivative error is bounded by
the uniform complex error divided by a fixed Cauchy radius. This is
the derivative control of the entrance, exit, receiver-generated
columns, and exterior cross term. It is stronger than differentiating
the cylinder coefficient in isolation.

For any fixed rescaled compact subset strictly inside an entrance or
exit cell, the same assertion holds in H¹ and in fixed interior C^m
norms, by the uniform local estimates used in section 6. No convergence
in a global energy norm for an un-subtracted growing exit mode is
claimed. Such a mode has infinite tube energy; the full energy
estimates are the finite-energy corrections and the specified trace
norms. All transmitted and reflected modes remain covered by them.

Equation (33) and Cauchy's formula give its first q derivative with
the same O(h^(3/2)) bound in the fixed pulled-back H¹ space, and
convergence in exterior C^m. Equation (23) already controls the root
derivative. These are estimates on one fixed complex neighborhood,
not a neighborhood whose radius tends to zero with h.

## 11. Physical scaling and the actual positive norm branches

L² normalization of a chamber mode under z=kx gives

    z_phys(x)=k^(3/2) z_dim(kx),
    Z_phys=k² Z_dim, F_phys=sqrt(k) F_dim.                 (43)

It follows from (32) and section 10 that

    C_i(q):=F_i(q)/(sqrt(k)gamma0 tau_h) ->P_i^F          (44)

holomorphically and uniformly in every fixed angular C^m norm on
|q|<=2. Define the polarized scalar

    R_i(q)=integral_(S²) F_i(q) F_i^sharp(q),
    rho_i(q)=R_i(q)/(k gamma0² N_i² tau_h²).              (45)

This is a bilinear integral of holomorphic functions, not a norm
declared holomorphic. Equation (44) implies rho_i->1 uniformly on
|q|<=2. For small h, |rho_i-1|<1/2 there. The binomial power series
about one supplies a single nonzero holomorphic square root, positive
for real q. Put

    sigma_i=sqrt(k)gamma0 N_i tau_h sqrt(rho_i).

For real q, sigma_i is exactly the actual s_i. There are uniform
positive lower and upper bounds for |sigma_i|/tau_h on the complex
disk, and sigma_i/(sqrt(k)gamma0 N_i tau_h)->1 with its derivative.
This establishes the square-root margin rather than adding it as
a hypothesis. In particular s_i'/s_i=o(1) on I.

Divide (32), (39), and (42) by these branches and use (43). Their
constants become precisely K and E in (7). The two computations are

    k (2mu Q² A²)/(gamma0² N_-N_+)=K,
    -k Re Lambda_-+/(N_-N_+)=E.

The full angular columns tend to f_i^0; the physical exterior columns
tend to kP_i(kx)/N_i. Their Gram, with all cross entries, is positive
definite in the limit. Indeed, a linear combination of the two Poisson
far fields with zero far field gives a zero outgoing field outside
the housing by the full spherical expansion, and then everywhere in
its exterior by continuation. Its distributional boundary value is
the same combination of two deltas at distinct points, so both
coefficients are zero. Their Gram is real by the real-parameter
flux identity or its limit.

The exact identities (25)--(26), and their sharp versions, extend
holomorphically from real q. Along (21), the normalized diagonals
are exactly -i eta, and the normalized off-diagonal Hermitian
imaginary part is -eta times the full normalized Gram. This proves
the complete matrix and linked-load statements in (11)--(13), not
only the real off-diagonal formula.

## 12. Differentiated equations and the complete actual Jacobian

Let the dot denote differentiation in pulled-back coordinates along
(q,t_h(q)). Put B_ij=dot ell_i(z_j). Differentiating ell(z)=I gives
ell(dot z)=-B. Differentiating the bilinear envelope (24) then gives

    dot Z=a_dot[z,z]-B^t Z-ZB.                            (46)

Here a_dot=partial_q a+sum_j t_h,j' partial_tj a, and the pulled
moment derivative includes both the ground-state derivative and
the Jacobian derivative of its chamber volume integral. In this
family there is no direct q movement of the chambers, but their
root-dependent t movement is retained. In particular B=O(h³) by
(23) and the fixed chamber analytic bounds.

The differentiated root equations are

    D_t H(q,t_h(q)) t_h'(q)=-partial_q H(q,t_h(q)),        (47)

where H is (21). Its inverse margin is the fixed one derived from
(22) and the O(h³) derivative error; it is not an unspecified
Jacobian hypothesis. On real q, (47) is the derivative of both
actual real diagonal equations.

For the actual norm and normalized off-diagonal map the exact
expressions are

    s_i'/s_i=Re integral conjugate(F_i)F_i'/||F_i||_2²,
    Psi_h'=(Re Z_-+)'/(s_-s_+)
                          -Psi_h(s_-'/s_-+s_+'/s_+).     (48)

Sections 10--11 bound the first numerator at its tau_h² scale and
each column derivative at its tau_h scale. They also control the
two exact terms (36) and (40) and their remainders at those scales.
Thus (46)--(48) include all root, moment, receiver, cell, and exterior
terms. There is no estimate of a small absolute remainder followed
by unlicensed differentiation. The Cauchy estimates apply to the
complete holomorphic normalized objects and to the intermediate
trace/form errors explicitly listed in section 10. They give
Psi_h'=K exp(-q)+o(1), uniformly on I, as asserted.

## 13. Original response, inverse radius, and scope

For real q, -Im_H M(q)=eta G^0. If g_*=lambda_min G^0>0, then

    ||M(q)c|| |c|>=eta g_* |c|².

Hence ||M(q)^-1||<=1/(eta g_*), uniformly on I. The same holds
with, for example, twice that bound for the actual normalized matrices
by their full convergence. Matrix inversion and its derivative formula
then give (14) using the exact decomposition (9), the unchanged
background (33), and the full linked load (26). This avoids multiplying
an absolute column error by the large unnormalized coefficients.

If a complex inverse neighborhood is desired, it is also available
with a fixed margin: choose a strip about I so small that
||M(q)-M(Re q)||<eta g_*/4, using the explicit derivative of exp(-q).
For instance a sufficiently small width below
min(1/4,eta g_*/(16K e²)) works. Complex convergence then makes the
actual normalized matrices invertible on a smaller fixed strip.
This is a consequence of the proven limit and its Gram, not an extra
assumption about a complex resolvent on the retained moments.

From (12), Psi_h'>=K/(2e) for small h. Integration over intervals
of radius 1/4 about any q0 in [-1/2,1/2] proves (15), and the scalar
inverse derivative is at most 2e/K. There is one available real
off-diagonal control. The two chamber controls have already been
used by (8); no additional independent controls are inferred.

The old C⁰ family has also been reconstructed in sections 1--9:
its topology, full kernel and complement, same-root tuning, actual
sources and normalization, both cell constants, full edge identity,
and exterior interaction all enter those arguments. Its continuity
and its fixed-h smoothness give its image interval and moving MVT
regular point, precisely at the old scope. Sections 10--12 apply
only to the explicit fixed-mouth replacement (3)--(4).

No whole second zero wall or original equal-FF4 pair has been
constructed. In particular, the one-dimensional real inverse here
does not supply a right inverse onto the two real functions on a
complete candidate wall, or freedom to choose the two complete
exterior columns. Historical double-wall and far-illumination
mechanisms are not invoked as unproved closing steps. The complete
theorem candidate is ready for independent reading at this stated
scope; it has not passed the verifier and is not a fact.

## 14. A real control that acts on the original unit plane

The orientation choice in S.md is always available. Let V be the
dimensionless filled-ball total field for exp(id·z), and let
q_ball=partial_nu V on S_(4pi). If q_ball vanished identically, its
zero Dirichlet and Neumann data on the sphere would give V=0 in an
exterior collar and then in the connected exterior. This contradicts
the nonzero incident plane plus an outgoing decaying scattered field.
Thus this smooth conormal is nonzero at a point and on a neighborhood;
a fixed dense sequence of unit vectors contains a qualifying e1.

For an arbitrary smooth Dirichlet datum g on the filled sphere, let
u_g be its outgoing Poisson solution. The bilinear Wronskian with V
between the housing and a large sphere gives

    F_(u_g)(-d)=integral_(S_(4pi)) g q_ball.

Indeed V=0 on the housing, and its outgoing scattered part has zero
bilinear Wronskian with u_g at infinity; the incident-plane Wronskian
is (26). Approximate a surface delta at y by smooth g. The smooth
far-field kernel gives P_y^F(-d)=q_ball(y). The chosen positive pole
therefore makes the vector b0=(f_i^0(-d))_i nonzero. This is a linked
physical load produced by that same housing and orientation.

On any fixed observation region with nonempty interior, H^0 is an
injective map from C² to C^m(O): a zero combination on its interior
continues to a zero exterior Poisson field, and its two distributional
boundary deltas then force both coefficients to vanish. Its minimum
norm on the unit coefficient sphere is consequently a positive
constant sigma_O. Put J2=[[0,1],[1,0]]. The derivative of the limiting
original response is exactly

    -K exp(-q) H^0 M(q)^-1 J2 M(q)^-1 b0.

Since J2 preserves the Euclidean coefficient norm, its C^m(O) norm is
at least K exp(-q) sigma_O |b0|/||M(q)||². This has a positive minimum
on I. The C¹ convergence already proved transfers half this minimum
to the actual original-plane fields for small h. It gives one
nontrivial physical response curve, while still giving no inverse
onto a whole-wall function space or a second zero wall.
