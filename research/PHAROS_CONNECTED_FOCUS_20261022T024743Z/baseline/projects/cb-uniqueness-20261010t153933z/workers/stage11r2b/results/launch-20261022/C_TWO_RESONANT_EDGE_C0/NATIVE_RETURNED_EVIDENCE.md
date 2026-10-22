# Stage11r2b round30 complete author packet

AUTHOR_UNVERIFIED. No gate was authorized or called. The requested relative C1 interface remains open.


<!-- BEGIN S_P.md -->
# Two resonant ends: an actual C0 edge interface and the remaining C1 gap

stage11r2b, round30, 2026-10-22. Execution backend: PHAROS.

**AUTHOR_UNVERIFIED.** This is one integrated proof attempt. No gate is
authorized or called. The conclusion below is deliberately narrower than
TASK.md: uniform relative C0 control, an interval in the image of the full
actual real map, and a nonzero derivative at some parameter value. It does
**not** assert a relative C1 remainder, a prescribed regular parameter
value, or a uniform neighborhood for a real inverse. No assertion in this
packet is a fact-graph predecessor.

## Statement

### The fixed experiment and finite geometry

Fix k>0 and d in S2, and keep p(x)=exp(ik d.x) with coefficient one.
Geometry is specified first in dimensionless coordinates z=kx=(x1,y),
rho=|y|. All physical domains below are their dilates by k^(-1).
The housing is the ball of radius 4pi. The two closed reference chambers
are the balls C_- and C_+ of radius pi with centers -2pi e1 and 2pi e1.
The nominal inner passage has length 2pi; each nominal outer passage has
length pi. These dimensions are fixed before h tends to zero.

Let D be the unit two-dimensional disk, let (mu_n^2,chi_n) be its complete
orthonormal Dirichlet eigensystem, and take chi_1>0 and mu=mu_1.
For 0<h<1 sufficiently small and q in [-1,1], define

    lambda_h = sqrt(mu^2/h^2-1),
    B_h(q) = lambda_h + (3 log(1/h)+q)/(2pi),
    r_h(q) = mu/sqrt(1+B_h(q)^2).                         (S1)

Thus sqrt(mu^2/r_h(q)^2-1)*2pi
=2pi lambda_h+3 log(1/h)+q exactly. In particular r_h/h tends to one
uniformly, r_h-h=-(3/(2pi mu))h^2 log(1/h)+O(h^2), and
partial_q r_h=-h^2/(2pi mu)+o(h^2). The parameter q changes a genuine
inner radius. It is not a fitted radiation weight.

Choose a fixed smooth function theta:R->[0,1], equal to one on
[-3pi/2,3pi/2] and zero outside [-5pi/2,5pi/2]. Its transitions are
inside the two chambers. Put a(x1)=h+(r_h(q)-h)theta(x1). Define

    f0(z)=((4pi)^2-|z|^2)/(8pi),
    f_-(z)=(|z+2pi e1|^2-pi^2)/(2pi),
    f_+(z)=(|z-2pi e1|^2-pi^2)/(2pi),
    ft(z)=(rho^2-a(x1)^2)/(2a(x1)).                       (S2)

Fix a nonnegative even C-infinity mollifier on R4 supported in the unit
ball, of integral one. Let m_delta be the convolution of min(t0,t-,t+,tt)
with this mollifier at scale delta=h^4. The reference material is

    D_h(q,0)={z:m_delta(f0(z),f_-(z),f_+(z),ft(z))>0}.    (S3)

For real t=(t_-,t_+) near zero apply T_t=Id+t_-X_-+t_+X_+.
Here X_i are fixed smooth vector fields with disjoint supports in small
neighborhoods of equatorial patches of partial C_i, separated from all
four chamber poles and the housing wall. On the corresponding chamber
wall X_i.nu_i is nonnegative and not identically zero, with nu_i pointing
out of the chamber. Shrink the fixed t box so that T_t is a diffeomorphism.
The final material is T_t(D_h(q,0)). Both outer cylinders and every mouth
neighborhood are unchanged by t. Write C_i(t)=T_t(C_i).

For every sufficiently small positive h and every parameter in these
boxes, this is one bounded smooth one-sided material with connected
material, connected complete boundary of genus one, and connected complete
own fluid. In particular the two chambers, the inner passage, both outer
passages, and the exterior all belong to its actual fluid. The limiting
closed chambers have complete Dirichlet eigenspace at 1 equal to the
two-dimensional space of their positive normalized ground states.
After physical dilation the corresponding eigenvalue is k^2.

### Actual two-moment objects

Take the actual full outgoing problem, truncated at the physical sphere
of radius 8pi/k with its exact outgoing DtN map. Let psi_i(t) be the
positive physical L2-normalized ground state of the closed chamber C_i(t),
extended by zero. At t=0 these are the two modes just specified. The
ground eigenvalues at the eventual open-domain tuning need not equal k^2;
the statement about the closed eigenspace is the reference statement.
No higher or additional cavity mode is omitted from the complement.

For actual physical fields put ell_i(u)=int psi_i(t)u. Let V be the full
H1 zero-material space on the truncation ball and W=V intersect ker ell.
Use the complex bilinear form

    a(u,v)=int(grad u.grad v-k^2 uv)-<Lambda_out gamma u,gamma v>.

All form, matrix, and column norms in this packet are induced operator
norms; coefficient spaces carry their Euclidean norm. Define the actual
moment-normalized outgoing lifts z_i and original-load background v_d by

    ell_j(z_i)=delta_ij,    a(z_i,w)=0                 (w in W),
    ell(v_d)=0,            a(v_d,w)=L_d(w)             (w in W),
    L_d(w)=<(partial_r-Lambda_out)p,gamma w>,
    Z_ij=a(z_j,z_i),       b_i=L_d(z_i).                      (S4)

The entire inverse on W is uniformly bounded for small h and the stated
parameters. There is a real root t_h(q)=O(h^3), uniform in q, at which

    Re Z_--=Re Z_++=0.                                       (S5)

The root is smooth in q for each positive h. No uniform derivative
estimate for t_h is claimed. All the remaining statements use this same
root and geometry.

Let F_i be the full FF4 far field of z_i, so
z_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^(-2)). Define

    s_i=||F_i||_L2(S2)>0,   S=diag(s_-,s_+),
    Fhat_i=F_i/s_i,         Zhat=S^(-1)ZS^(-1),
    bhat=S^(-1)b,          eta=k/(16pi^2).                    (S6)

These positive s_i are measured from the actual complete lift fields.
They are not independent parameters. Exactly,

    Z=Re Z-i eta F*F,       b_i=F_i(-d),
    U_D[p]=v_d+z Z^(-1)b.                                    (S7)

Every cross-Gram entry is retained. The actual volume and wall sources are

    (Delta+k^2)z_j = R_j-sum_i psi_i Z_ij,
    (Delta+k^2)v_d = R_bg+sum_i psi_i b_i,                    (S8)

where R_j and R_bg are the complete material-outward conormal
distributions on the entire actual material boundary. Thus the volume
terms cancel only at Z alpha=b.

### The narrower edge conclusion

The following constants use the frequency-one, dimensionless filled
housing ball. On its sphere let y_i= i 4pi e1, let P_i be the outgoing
Poisson field with boundary datum the surface delta at y_i, let P_i^F
be its FF4 far field, and put N_i=||P_i^F||_2. Both N_i are positive.
Let Lambda be the dimensionless filled-ball outgoing DtN, with normal
pointing from the housing into the exterior. Its off-diagonal kernel at
(y_-,y_+) is smooth and is denoted Lambda(y_-,y_+).

On the disk trace energy space let D0 have spectral multipliers mu_n
and let H0 be the positive half-space Dirichlet-to-Neumann operator of
the zero extension of a disk trace to the plane. Define

    f_in=(D0+H0)^(-1)1,       A=<f_in,chi_1>>0,
    Q=1/(sqrt(2) pi^2),       gamma=2 mu Q A^2,
    tau_h=h^3 exp(-pi lambda_h),
    K=k/(2 mu A^2 N_- N_+)>0,
    E=-k Re Lambda(y_-,y_+)/(N_- N_+).                        (S9)

Uniformly for q in [-1,1], at (S5),

    s_i/(sqrt(k) gamma N_i tau_h) -> 1,
    Fhat_i -> P_i^F/N_i,
    Psi_h(q):=Re Zhat_-+ = E-K exp(-q)+o(1).                (S10)

The far-field convergence is in every fixed C^m angular norm, hence also
in L2. On each fixed closed physical exterior collar the complete fields
z_i/s_i tend to k P_i(kx)/N_i, with all fixed derivatives. The o(1) in the last line
is **uniform C0 only**. E is the exterior real feedback, not a discarded
error. In particular the full normalized complex matrix converges to
the matrix with real diagonal zero, real off-diagonal E-K exp(-q), and
imaginary part -eta times the full Gram of the columns P_i^F/N_i.
The original normalized load converges to (P_i^F(-d)/N_i)_i.
The complementary background tends to the actual coefficient-one plane
field of the filled housing. Thus the limiting original response uses
this background, these same two columns, the displayed full matrix,
and this linked load; none is independently prescribed.

There is a precise comparison identifying the direct inner term. Eliminate
the actual protected inner cylinder by its full transverse DtN. In that
exact condensed form set only its off-diagonal csch blocks to zero,
retaining the diagonal blocks, both exterior passages, the entire
exterior, both moments, and the same t_h(q). Let Z^0 be the resulting
two-moment Schur form. This is a bookkeeping form, not a substitute
physical obstacle or a new boundary condition imposed on the actual body.
Then

    (Re Z_-+-Re Z^0_-+)/(s_-s_+)
                      =-K exp(-q)+o(1),
    Re Z^0_-+/(s_-s_+) -> E.                                (S11)

Consequently, if 0<epsilon<K(e-e^(-1))/2, the image of the full actual
map Psi_h contains

    [E-K e+epsilon, E-K/e-epsilon]                          (S12)

for all sufficiently small h. For each such h there is some q_h in
(-1,1) with

    Psi_h'(q_h) >= K sinh(1)/2>0.                           (S13)

This derivative is of the complete actual normalized map, including
the root t_h(q), the actual s_i, and the exterior feedback. Its proof is
the mean value theorem applied to (S10), not differentiation of an
uncontrolled asymptotic formula. There is no assertion that q_h converges,
or that its inverse-function neighborhood has a positive uniform radius.

## Proof attempt

### 1. All geometric and closed-spectrum claims

Concavity of min and the zero mean of the mollifier imply m_delta<=min
and |m_delta-min|<=delta. Its partial derivatives are nonnegative and sum
to one. Where one entry is smaller than the others by more than 2delta,
convolution agrees exactly with that entry.

Before rounding, the material is inside the housing and outside the two
balls and the axial variable-radius tunnel. In the transition region of
theta, the cross section of the containing chamber has radius at least
sqrt(3)pi/2, so the tunnel constraint is inactive on the material boundary.
Only one sphere and the cylindrical constraint can meet at a boundary
edge; all six circular edge neighborhoods are disjoint. The sphere normal
has an axial component bounded below there, whereas the cylinder normal
is transverse. Their scalar product is O(h). A convex combination of
these active gradients cannot vanish. These statements persist throughout
the delta neighborhoods, proving regularity of the whole level set (S3).
It is compact and has the specified material side.

For the topology, the unrounded meridian section is

    F(x1)<rho<H(x1),
    H(x1)=sqrt((4pi)^2-x1^2),
    F(x1)=max{a(x1),sqrt((pi^2-(x1+2pi)^2)_+),
                         sqrt((pi^2-(x1-2pi)^2)_+)}.

It is nonempty precisely between the two outer tunnel exits and is a
topological disk, with its upper and lower graphs meeting only at those
ends. Its closure stays at positive distance from the axis for each h.
Rotating it identifies the material interior with a disk times S1 and
its boundary with a torus. In an edge collar the two active constraint
values are transverse coordinates. On lines parallel to (1,1), both min
and its smoothing increase at unit speed. Their unique zeros differ by
at most delta; interpolate their graph identification to the identity
outside the collar. This gives a local homeomorphism of the unrounded
material and its rounding. The collars are disjoint, so the global
material and boundary connectivity follow. The tunnel contains the
entire axis and meets each chamber and the exterior in open sets.
Rounding adds only collars attached to this fluid. It creates no separate
fluid component. Small T_t preserve all these assertions.

There are protected exact cylinders between cuts at distance M h, or
M r_h, from the corresponding poles, for any fixed M>4 and small h.
The gap from each cut to the rounded lip is comparable to h. The t
supports miss these cylinders and lips.

The normalized positive ground state on a dimensionless radius-pi ball is
phi(z)=sin(|z-c|)/(sqrt(2) pi |z-c|). Its outward derivative is -Q.
For compactly supported smooth v the ground-state identity is

    int(|grad v|^2-|v|^2)=int phi^2 |grad(v/phi)|^2.

Approximation proves nonnegativity on H1_0 and identifies equality as
the multiples of phi. Compactness of H1_0 into L2 gives a positive gap
on its orthogonal complement. Thus the two disjoint balls have exactly
the two asserted modes at 1, not two selected modes from a larger kernel.
The positive simple ground states and their gap persist under the fixed
small t deformations. Their normalized pullbacks depend smoothly on t:
solve the eigenfunction equation on the orthogonal complement using the
gap and impose norm one and positive scalar product with phi. This also
gives uniform fixed-order derivatives on patches away from the moved wall.
When differentiating, use ambient pullback by T_t; the pulled-back
moments include its volume Jacobian. Formula (P1) below includes that
Jacobian derivative as well as the ground-state derivative. Physical
ground states remain L2-normalized throughout.

### 2. Complete complement and the actual root

We give the argument at frequency one; physical dilation changes only
fixed constants. Extend zero-material functions to the fixed ball B_8pi.
At h=0 their space is the direct sum of H1_0(C_-), H1_0(C_+), and the
zero-inner-trace exterior annulus space. A bounded H1 sequence for h->0
has a weak limit in this space: every compact material subset away from
the three axial segments is eventually solid, and the segments have
volume zero. The ambient H1 condition supplies the limiting sphere
traces. Conversely every function of the limiting space is admissible
before the t deformation. Transport gives the corresponding assertion
for t->0. This proof is uniform in r_h/h in a fixed compact positive
interval, and therefore in q here.

On the truncation sphere replace Lambda_out by the static outgoing map
Lambda_0 with multipliers -(l+1)/(8pi). Gradient energy minus its boundary
form is coercive in H1 on the fixed ambient ball: failure would give a
constant L2 limit with zero outer trace. The mass form and
Lambda_out-Lambda_0 are compact relative to that form. For the latter
claim the spherical harmonic multipliers differ by O((l+1)^(-1)); the
outgoing Hankel Wronskian also gives strictly positive imaginary parts.
Consequently the restricted forms are Fredholm of index zero.

On the limiting moment complement the two chamber operators have no
kernel by the preceding full spectral gap. The exterior operator has
no kernel: imaginary Green's identity kills every outgoing spherical
coefficient, and unique continuation kills the remaining exterior
field. If the complete W inverses were unbounded, choose unit approximate
null vectors. Their weak limit solves this limiting restricted problem
and is zero. Testing the approximate equation against their conjugates
makes the compact terms tend to zero, contradicting the coercive static
reference form. This proves the uniform inverse, with every tube mode
included. A small fixed t ball follows by operator perturbation after
pullback and by transporting the two smooth moment functionals.

At t=0 the residual of phi_i is its fixed-sphere conormal integrated
only over its two aperture caps. These caps have area O(h^2). The fixed
sphere trace embedding H1->H^(1/2)->L4 gives

    |a(phi_i,w)|<=C h^(3/2)||w||_H1.

The full inverse gives ||z_i-phi_i||_H1<=C h^(3/2), and symmetry and
moment orthogonality give ||Z||<=C h^3. At t=O(h^3) the same bounds hold
with the current ground states and with an additional O(|t|) term.

At h=t=0 the derivative of the real diagonal map with respect to t_j is
diagonal with entries

    -int_(partial C_j) (X_j.nu_j)(partial_nu phi_j)^2 <0.

This follows by differentiating the Dirichlet energy of a normalized
ground eigenfunction; integration by parts leaves the displayed boundary
term. Ground-state derivative terms multiply its zero shifted eigenvalue.
For positive h these derivatives differ by O(h^(3/2)), and their second
derivatives are uniformly bounded: the shape fields are fixed and the
full complementary inverse has just been bounded. Terms due to changing
moments are included and are O(||Z||). The quantitative implicit-function
argument therefore gives the root (S5), |t_h|<=C h^3, uniformly in q.
Finite-h smooth dependence follows from the smooth regular level set,
smooth ground states, and the same invertible two-by-two diagonal
Jacobian. This gives no h-uniform q derivative bound by itself.

In pulled-back coordinates, if B_ij=(partial_q ell_i)(z_j) and prime
denotes the full variation, the precise envelope identity is

    Z' = a'[z,z]-B^t Z-Z B.                                (P1)

It follows by differentiating ell(z)=I and using a(z,w)=0 for w in W.
Along the tuned curve a' includes the two terms t_h,j' partial_tj a.
Thus neither varying moments nor the root is silently frozen.

### 3. Sources, Gram, and the original plane

Any test u decomposes as sum ell_i(u)z_i plus an element of W. Therefore
a(z_j,u)=sum Z_ij ell_i(u), and
a(v_d,u)=L_d(u)-sum b_i ell_i(u). These are exactly the fluid volume
equations in (S8). Extending by zero through material adds the full
material-outward conormal distributions shown there. There is no source
on the truncation sphere, whose outgoing or affine plane condition is
exact. The full field v_d+z alpha is homogeneous precisely when Z alpha=b.

If Z alpha=0, this combination is a homogeneous outgoing zero-wall
solution, hence zero by flux and unique continuation; its moments give
alpha=0. Thus Z is invertible. Green's formula on the outer sphere gives
b_i=F_i(-d) in FF4 normalization. The outgoing flux of z alpha is
k||F alpha||_2^2/(16pi^2). Also
a(z_j,conjugate(z_i))=a(z_j,z_i), since their moment vectors agree.
The imaginary energy identity consequently gives
-Im_H Z=eta F*F. Bilinear symmetry of Z makes this Gram real symmetric.
No cross term has been replaced by an individual width. This proves
(S7)--(S8) and fixes all signs and factors.

For the background statement, extend the filled-housing original total
field by zero inside the housing. It has zero chamber moments. Its
residual in the actual complementary equation is its smooth housing
conormal integrated over the two aperture caps. The same L4 trace
estimate bounds this residual by C h^(3/2). The full W inverse therefore
gives an O(h^(3/2)) H1 difference from v_d. Interior estimates and the
outgoing sphere map give the asserted complete exterior convergence.

### 4. The projected receiving estimate

Here is the replacement for an unprojected nonresonant receiver inverse.
Cut the inner passage and the first outer passage just beyond chamber -.
The receiving region contains chamber +, its complete outer passage,
the remaining passage pieces, and the whole exterior up to the outgoing
sphere. For arbitrary full traces at the cuts, solve its constrained
problem with ell_+(u)=0 and zero wall, testing all zero-cut vectors with
zero moment. Its PDE has a multiple of psi_+ as volume forcing; it is
not an unforced resonant receiver problem.

On this space of constrained solutions, uniformly for small h,

    Re a_rec(u,conjugate(u))>=c ||u||_H1(rec)^2.             (P2)

To prove it, extend across every cut by reflection over a strip of length
comparable to h and a cutoff over a further such strip. Transverse
Poincare controls the cutoff derivative. This supplies a uniform ambient
H1 extension and the static gradient/outer-trace coercivity. If (P2)
failed, normalize a sequence to norm one. The limit is supported in
chamber + and the filled-housing exterior, has zero chamber moment, and
solves the restricted homogeneous problem. Tests avoiding the limiting
mouth points suffice: a point in three dimensions can be removed with
a cutoff of squared gradient integral O(r), followed by smooth-test
density. The full chamber gap and exterior uniqueness make the limit
zero. Compact mass and outgoing-map remainders then contradict the
static coercivity, proving (P2).

Exactly the same argument applies to the exterior-only receiver after
both outer cylinders are cut. It also applies to any individual exterior
port used in the algebraic separation below. It never inverts the two
retained ground moments. An attempt to omit ell_+=0 would have the
nonzero limiting ground state as its kernel and would invalidate the
contradiction proof. This is where the two-moment projection is essential.

### 5. Local cells and actual outer leakage, with full mode control

The trace energy space on D is the completion of disk traces of zero-wall
finite-energy functions in a half-space joined to a half-cylinder. The
forms of D0 and H0 are positive and their sum is coercive on this space.
Both 1 and chi_1 are continuous functionals there. The entrance problem
has linear field -s on the chamber half-space s<0, finite-energy
correction, and decaying tube modes for s>0. Matching normal derivatives
gives (D0+H0)f_in=1. Testing its negative part and then the interior
maximum principle give A>0. For a unit growing first mode coming from
the tube into an exterior half-space the exit trace is

    f_out=(D0+H0)^(-1)(2mu chi_1),
    int_D f_out=2mu A.                                      (P3)

The last identity is self-adjointness, not a freely chosen coefficient.
The planar half-space Poisson kernel is s/(2pi(s^2+|y|^2)^(3/2)); hence
the integral in (P3) is precisely the mass multiplying the point Poisson
field after matching to the finite exterior.

Blow up an entrance about its chamber pole by its radius a, and divide
the lift by a. The zero-extended correction has Dirichlet norm squared
O(h^3), so after scaling it is bounded in D^(1,2), also in L6. The
spherical graph differs from the tangent plane by O(h) in C1 on fixed
scaled sets; the rounding width divided by a tends to zero. Compact
interior tests and zero-wall energy approximation identify every limit
as the entrance cell. The volume forcing in (S8), multiplied by the
scaling factors, tends to zero locally. For the matching moment the
limit is Q times the entrance field; for the other moment it is zero.
The positive normalized ground states at t_h change this slope by
O(h^3). Uniqueness of the cell removes subsequence choices. On any
fixed positive scaled cylindrical slice the full energy trace is bounded
and its first projection tends to Q A exp(-mu M).

To transport this to the exterior, use the exact protected outer cylinders
and the exterior-only receiving estimate (P2). At an inlet cut the
rescaled elliptic estimate on a fixed cylinder and the O(h^(3/2)) H1
bound give boundary flux at most C_M h^3. Weight a field on each long
outer cylinder by exp(b_h s), with b_h=lambda_h-c0 for a fixed positive
c0, and use the constant terminal weight on the common exterior receiver.
In the weighted Green identity all conormal interface terms cancel.
Transverse Poincare leaves the positive margin

    mu^2/h^2-1-b_h^2=2c0 lambda_h-c0^2 >= c/h.

The receiver term is positive by (P2). Consequently

    ||z_i||_H1(receiver)<=C_M h^(3/2) exp(-pi lambda_h),
    ||gamma_(S_4pi) z_i||_L1<=C h^3 exp(-pi lambda_h).        (P4)

The finite factors from the M h end pieces are absorbed in C_M. Both
mouths and every mutual exterior interaction remain in this estimate.
The retuning is supported away from these cylinders and their ends.

For precision, on a cylinder of radius a and length L each complete
transverse block is

    kappa_n [[coth(kappa_n L),-csch(kappa_n L)],
             [-csch(kappa_n L),coth(kappa_n L)]],
    kappa_n=sqrt(mu_n^2/a^2-1).                              (P5)

It acts on the full energy-weighted sequence space. After removing the
first eigenspace, the transmission operator divided by the first
exponential has norm bounded by a fixed polynomial in h^(-1) times
exp(-(mu_2-mu)L/a). This tends to zero. This follows by dividing each
multiplier by its energy weight; the supremum over all remaining n is
bounded by the first available gap. Reflected modes are retained.

Normalize an outer receiving cell by h exp(-pi lambda_h). Estimate
(P4) bounds its whole rescaled finite-energy half-space part. The exact
mode equations, the entrance projection, and (P5) identify its sole
growing tube mode as Q A exp(-mu s)chi_1 for the matching lift, and zero
for the other. The difference of two possible limits is a zero-wall
finite-energy harmonic function on the joined cell; testing by cutoffs
makes it zero. Compact L2 traces on the scaled sphere and the L4 bound
on the shrinking rounded remainder then give, at both mouths,

    tau_h^(-1) int_(mouth j) gamma z_i -> gamma delta_ij.     (P6)

This argument establishes (P6) for the actual forced lifts, not for
independently imposed inlet data. Uniformity in q follows by applying
the compactness argument to arbitrary sequences h->0, q in [-1,1].

On any fixed exterior collar the Poisson kernel and all fixed derivatives
are smooth in its boundary variable. The L1 bound (P4), mouth diameter
O(h), and (P6) therefore give z_i/tau_h->gamma P_i, including full
far fields in every fixed C^m norm. Physical L2 lift normalization scales
z_phys(x)=k^(3/2)z_dim(kx), so Z_phys=k^2 Z_dim and
F_phys=sqrt(k) F_dim. This proves the first two lines of (S10), including
the actual positivity of s_i. Distinct surface deltas give independent
Poisson far fields: a zero combination has zero outgoing exterior field,
and taking its distributional boundary trace gives the same zero
combination of distinct deltas. Thus their full Gram is positive definite.

### 6. Inner transmission with both moments retained

Condense only the actual protected inner cylinder between cuts M r_h
from its two poles. On the remaining full domain the exact form is
a^0+E_h, where a^0 retains the diagonal blocks in (P5), and

    E_h(f,g)=-sum_n kappa_n csch(kappa_n L)
                   (f_-,n g_+,n+f_+,n g_-,n).              (P7)

The condensed energy norm uses the full remaining H1 energy and the
weights sum kappa_n |f_ends,n|^2. It is uniformly equivalent to the H1
norm of the cylinder extensions, because coth(kappa_n L) is bounded
above and below for small h. In this norm ||E_h||<=C exp(-kappa_1 L).
The previously proved full W inverse therefore persists when E_h is
removed. No inverse of a resonant receiving chamber is used.

Let u_i^0 be the two lifts for a^0 and let R_W be the inverse on W of
the actual condensed form. The exact resolvent identity is

    Z_ij-Z^0_ij
      = E_h(u_j^0,u_i^0)
        - E_h(u_i^0,R_W[E_h(u_j^0,.)]).                    (P8)

It follows by writing the actual lift as u_j^0 plus its zero-moment
correction -R_W E_h(u_j^0,.). On the cuts the lift energy is O(h^3),
since the reference closed ground functions vanish there. Thus the last
term in (P8) is bounded by

    C h^3 exp(-2 kappa_1 L).                               (P9)

This is a relative exponential remainder, not an absolute O(h^m)
substitution. All remaining geometry and exterior feedback are inside
R_W and u_i^0.

The difference between the actual and a^0 lifts has norm at most
C h^(3/2) exp(-kappa_1 L), so the entrance limits from section 5 hold
also for u_i^0. With transverse eigenfunctions normalized for area on
the physical radius-r disk, their matching first coefficients are

    r^2 Q A exp(-mu M)(1+o(1));

the opposite coefficients are o(r^2). The complete other coefficients
are bounded in the energy trace space. In (P7) use (P5) to discard their
transmission only after estimating its operator norm. Since
L=2pi-2Mr, the two exp(-mu M) factors cancel the displacement of the
cuts in the first csch exponential. It follows that

    Z_dim,-+-Z_dim,-+^0
      =-2mu Q^2 A^2 r^3 exp(-2pi sqrt(mu^2/r^2-1))(1+o(1)). (P10)

This fixes the negative sign from the actual bilinear form and positive
ground bases. It is not a sign assigned to an edge of a graph. Formula
(P9) is negligible relative to (P10). By (S1),

    r^3 exp(-2pi sqrt(mu^2/r^2-1))
                       =tau_h^2 (r/h)^3 exp(-q).            (P11)

Together with the actual column normalizations already proved, this is
the first line of (S11), with the displayed constant K. The logarithmic
radius correction pays the three missing powers of h explicitly.

### 7. The same-order real exterior feedback

We justify its coefficient rather than place it in the error. Work with
a^0 from section 6 and cut at the filled housing sphere. Its trace is
g_-+g_+, supported on the two disjoint aperture caps. Exact elimination
of the full exterior contributes

    -<Lambda(g_-+g_+),g_-+g_+>.

Put the two self terms into the respective complete one-chamber forms,
retaining the diagonal inner-cylinder admittance in each. Their remaining
cross form is

    J(u,v)=-<Lambda g_-(u),g_+(v)>
           -<Lambda g_+(u),g_-(v)>.                        (P12)

The separated product energy norm and the original condensed energy
norm are uniformly equivalent. To check the only nonlocal part, separate
the two exterior traces with fixed smooth sphere cutoffs supported in
disjoint neighborhoods of y_- and y_+. Multiplication by these fixed
cutoffs is bounded on H^(1/2), independently of h, and the filled-sphere
Poisson map is bounded into H1 on the fixed truncated exterior. Conversely
the sum of the two exterior fields has norm bounded by their product
norm. Interior parts already have disjoint supports. This justifies
using the previously bounded inverse in this product space.

The two patches have fixed positive separation. The off-diagonal
Lambda kernel and its derivatives are bounded on these patches. The
fixed-sphere L4 trace estimate gives ||g_i(u)||_1<=C h^(3/2)||u||_energy.
Hence ||J||<=C h^3 in the full energy norm. The two separated local
complement inverses are uniformly bounded: remove J from a^0 by the
norm-small Neumann argument. The resulting operator is their direct
sum, so the bound holds for each. This reasoning does not assume a
receiver inverse at its ground resonance.

Let v_i be its local moment-one lift. The outer argument of section 5
applies to each local form, since its exterior self form is exactly
the filled-ball Poisson energy for that single patch. It gives

    ||g_i(v_i)||_1<=C tau_h,
    int g_i(v_i)=gamma tau_h(1+o(1)).                       (P13)

The identity analogous to (P8), now with J, has leading off-diagonal
entry -<Lambda g_-(v_-),g_+(v_+)>. Its remainder is bounded by
C h^3 tau_h^2: each functional J(v_i,.) has norm at most
C h^(3/2)tau_h, and the complete inverse is bounded. Kernel continuity,
the actual L1 bounds, and (P13) identify the leading term as

    Z_dim,-+^0=-gamma^2 tau_h^2 Lambda(y_-,y_+)+o(tau_h^2). (P14)

This includes the full outgoing real and imaginary interaction. Local
self reactions and their real diagonal retuning have not been discarded;
they are in the local forms and in the same t_h(q). Division by the
actual s_-s_+, followed by the physical scaling, proves the second line
of (S11) and (S10). The imaginary part of (P14) agrees with (S7) by the
full outgoing Poisson flux identity, which is an additional normalization
check rather than an independent fitted Gram.

The limiting Gram is positive definite by the distinct-delta argument
in section 5. Therefore the normalized outgoing matrices have a uniformly
bounded inverse on the q interval: for any vector c, the imaginary
quadratic form bounds ||Zhat c|| |c| below by
eta lambda_min(Fhat*Fhat)|c|^2. This proves the stated convergence of the
original response with its same linked load and complementary background.

### 8. The finite-h real image and the exact missing derivative

Uniform C0 convergence in (S10) gives the two endpoint values. Continuity
gives (S12). Since each fixed-h family and root is smooth and s_i>0,
the mean value theorem gives a point with derivative
[Psi_h(1)-Psi_h(-1)]/2=K sinh(1)+o(1), proving (S13).

For comparison, a direct differentiation must instead control

    Psi_h'=(Re Z_-+)'/(s_-s_+)
                    -Psi_h(s_-'/s_-+s_+'/s_+),
    s_i'/s_i=Re<F_i,F_i'>/||F_i||_2^2,                    (P15)

with (P1) and the differentiated diagonal equations determining t_h'.
Sections 5--7 used compactness, uniqueness of cell limits, and complete
operator bounds to obtain uniform C0 errors. They did not bound their
q derivatives after normalization. The smoothing profile depends on
q, the two chamber ground moment functionals move at the tuning root,
and the exact exterior terms in (P12) move with the associated traces.
The first unresolved physical assertion is that all these normalized
derivatives have the limits required by

    ||Psi_h-(E-K exp(-q))||_C1([-1,1]) -> 0,               (GAP)

together with the corresponding relative column derivatives. Nothing
in this packet asserts (GAP).

The logical inference C0=>C1 is false: adding
epsilon_h sin(q/epsilon_h^2), epsilon_h->0, preserves uniform C0
convergence and makes the derivative error unbounded. This is a test of
the implication, not a counterexample built from the present obstacles.
No physical counterexample to (GAP) has been produced. Exact passage
algebra and the MVT conclusion do not supply the missing uniform
derivative estimate or an inverse radius.

## Scope and first consumer

This attempt supplies a finite two-chamber geometry and a C0 actual
two-end response, keeping the original plane, all complement modes,
actual leakage normalization, exact real diagonal root, and the exterior
reaction. Its new two-end step is (P8)--(P10), which uses the complete
two-moment inverse and actual entrance fields. The exterior term is
paid at its own product scale in (P12)--(P14).

The narrower image interval and moving regular point do not settle the
TASK.md relative C1 interface. They do not imply arbitrary Sym3 control,
a signed three-cycle, an infinite packing, spatial approximation of a
whole reference field, a whole real second zero wall, or two original
obstacles with equal FF4. The full original target is still open here.

The next mathematical obligation is (GAP), with actual differentiated
trace/receiver estimates on this fixed radius family and with all terms
in (P15). It must be proved before using a uniform local real inverse.
The current packet is public author evidence only, pending independent
checking; no accepted fact is claimed.

<!-- END S_P.md -->


<!-- BEGIN RESULT.md -->
# Round30 result

**AUTHOR_UNVERIFIED; no fact_submit.**

The integrated S/P proposes a narrower actual two-cavity theorem:

* One explicit finite smooth genus-one CB material contains two reference
  ground-state balls, one protected inner passage, and both real outer
  passages. Their complete closed eigenspace at k^2 has dimension two.
* The full two-moment complement has a uniform inverse, and two remote
  real chamber deformations retune the actual Schur diagonals exactly.
* A genuine inner-radius law pays the missing polynomial powers:
  `2pi kappa(r_h)=2pi kappa(h)+3 log(1/h)+q`.
* With `s_i=||F_i||_2` from the actual FF4 lift columns, the proposed
  uniform C0 conclusion is
  `Re Z_12/(s_1 s_2)=E-K exp(-q)+o(1)`, `K>0`.
  E is the retained full exterior real reaction. The original load,
  every Gram cross term with k/(16pi^2), and wall/volume sources remain.
* The full actual map consequently attains a fixed interval and has a
  nonzero derivative at some q_h. This uses its endpoint values and the
  mean value theorem, not formal differentiation of the prefactor.

The new proposed two-end step is the exact condensed-form resolvent
identity (P8): both resonant moments remain, and the complete complement
controls a quadratic exponential remainder. The separate exterior
coupling calculation (P12)--(P14) pays its same-order feedback.

**The assignment's relative C1 conclusion remains unproved.** The packet
does not control differentiated cell errors, the moving normalization,
and the diagonal-root terms uniformly after division by s_1 s_2. A moving
regular point has no demonstrated uniform inverse neighborhood. There is
no physical counterexample to the C1 claim, and no second zero wall or
original equal-FF4 pair.

Route worth continuing: **yes**, subject first to independent checking of
the complete C0 proof attempt. The next exact obligation is (GAP) in S_P,
including all terms of (P1) and (P15). No automatic successor is launched.


<!-- END RESULT.md -->


<!-- BEGIN SOURCE_SCOPE.md -->
# Sources, reading scope, and status

All claims in S_P.md are **author proof attempts**, not accepted facts.
The new argument is written internally; it does not cite an unverified
worker lemma as an accepted predecessor. No external theorem is invoked
as a black box to obtain the two-resonant-end assertion.

## Current task and internal materials

* TASK.md was read in full. Its current C3 assignment supersedes the
  completed U1 task and explicitly forbids gate calls and private memory
  reads. Neither private local memory nor other workers' private memory
  was accessed. There was no new actor, mathematical computation, root
  strategy edit, fact edit, or external message/publication.
* C_MULTICAVITY_EXPONENTIAL_COUPLING_SOURCE_MAP.md: all 158 lines read.
  It supplies the nonresonant-receiver warning and action/power ledger,
  not a theorem used without proof.
* C_GLOBAL_FAILURE_SYNTHESIS_0115.md: the construction/scope material was
  read, with lines 95--150 reread to repair the truncated middle of the
  initial output. No historical proof-reading credit is inherited from it.
* C_SMOOTH_SOURCE_SEED_RESOLUTION_ARCHITECTURE.md: all 204 lines read.
  The finite spatial resolution and real second-wall costs remain unpaid.
* Native gm_search recalled n27 535eeb81ecc5d821 and n32
  8ff0b1033bc06564 as unverified source attempts. The n31 rejection remains
  a rejection; no claim is made about C1's current independent audit.
* N32 carrying/N27_P_CORRECTED.md was read at lines 1--330, 367--872,
  with 721--800 reread to repair a display truncation. These include the
  topology, full complement, tuning, source/Gram equations, complete cells,
  full transfer problem, receiving estimate, and relative outer-column
  argument. N27_S_CORRECTED.md lines 1--115 were read for its actual
  normalization and scope. Its single-cavity multiplet theorem is not
  claimed as an accepted input or duplicated here. The two-end complement
  and new geometry are reconstructed in S_P; the fixed-beta theorem is
  not extended by assertion to beta of logarithmic size.
* fact_search was run before proving. Native fact_get returned accepted
  5548e170a60211ff; its exact actual lift/load/source conventions were
  consulted. The actual-pair hypotheses of that fact are not asserted
  for this one-obstacle construction, and its abstract diagnostic is not
  a construction premise. No fact graph node is created in this round.

## Primary literature actually checked

Laura Abatangelo, Veronica Felli, Susanna Terracini,
*Singularity of eigenfunctions at the junction of shrinking tubes, Part II*,
[arXiv:1302.2865v1](https://arxiv.org/abs/1302.2865v1), 2013.
The arXiv version page was checked and lists only v1. The already saved
text was read at lines 1--260, 312--350, 635--682, and 1145--1200;
85--108 was reread after a display truncation. This is a selective reading,
not the entire 24-page proof.

Theorem 1.3 concerns two half-spaces joined by a length-one shrinking tube,
the weighted equation -Delta u=lambda p_w u, a simple source eigenvalue
and a source eigenfunction with a first-order zero at the junction.
Its conditions include absence of that eigenvalue from the receiving
half-space weighted spectrum. It gives the relative, prefactor-resolved
limit epsilon^(-N) exp(sqrt(lambda_1(Sigma))/epsilon) u_epsilon in the
stated exterior energy spaces and fixed receiving annuli. Its constants
come from its entrance and exit cells. It is not a fixed-real-k,
two-resonant-cavity, parameter-C1 theorem for the present obstacle.

The exact limitation checked here is condition (4), the statement of
Lemma 2.6 (whose proof is omitted there), and the end of the Lemma 3.1
proof, which contradicts condition (4) by producing a receiver eigenmode.
S_P section 4 supplies a projected argument instead; it does not claim
the cited theorem already allows that replacement.

A targeted native theorem search for a two-resonant-cavity relative
interaction theorem returned unrelated geodesic-beam, small-hole Robin,
and metric-graph results. None was adopted. This is not evidence of
literature nonexistence. The task's DGM and BHM descriptions were used
only through the source card: no new reading of those full papers is
claimed, and no BHM theorem is assumed.

The current guidance and its Do not cite / superseded section were
checked. No forbidden historical scope or old control limit is used.

## Skill use

query-memory and obtain-immediate-conclusions supplied the initial recall
and normalization audit. direct-proving was used for the finite geometry,
projected inverse, edge elimination, and exterior feedback decomposition.
search-math-results supplied the narrow primary check. The
construct-counterexamples procedure tested the attempted C0-to-C1
inference; the explicit scalar oscillatory remainder refutes that
inference only, and is not a physical counterexample.

## Input byte bindings

```
a236b2f103277c9a2180e882e3cc1c44bbc1347b3f5e3ca878bb141b9bc3838b  TASK.md
013f54836c8a7ff23e87de87fdd98ea409b54168af41061ac67fdc99be71e337  C_MULTICAVITY_EXPONENTIAL_COUPLING_SOURCE_MAP.md
842068ce1ffc81a45431cd875fa74754aaa43307341d1c305fb39507803116b1  C_GLOBAL_FAILURE_SYNTHESIS_0115.md
fb5a91bf2b152a908640cca0b931fa4eadf81d725169c11ccf38d86a6591fd09  C_SMOOTH_SOURCE_SEED_RESOLUTION_ARCHITECTURE.md
225e92f15e3b5695962bb2b2f920e1d09034070b5e695d4c351b6e23426322b2  N27_P_CORRECTED.md
711f62207e0a252b7654af4b630afcc92b1e15ef897506ec32431539564aa4ba  N27_S_CORRECTED.md
2e7aaaf00f23fea5f7e74d4b355dd46bde09a9942b18b1ada7530f890212db39  literature/papers/1302.2865.txt
```


<!-- END SOURCE_SCOPE.md -->


<!-- BEGIN SELF_AUDIT.md -->
# Whole-packet self-audit

This is an author audit, not verifier acceptance or a peer review.

| Obligation | Location and current status |
|---|---|
| One finite Euclidean material, actual complete smooth wall and all connectivity | S1--S3 and proof section 1; proposed proof gives a solid-torus material and connected complete fluid |
| Complete two-dimensional closed reference kernel | Explicit positive radius-pi ground states and ground-state identity, section 1 |
| Every resonant moment and full complementary inverse | S4 and section 2; no inverse on the entire resonant space |
| Actual same-root diagonal tuning | S5 and section 2; moment derivatives retained in P1 |
| Actual positive leakage weights | S6 and P4--P6; s_i is the norm of the complete actual FF4 column |
| Power/action correction | S1 and P11; an h^2 log(1/h) inner-radius correction, not a borrowed compact beta estimate |
| Direct edge sign and all modes | P7--P10; negative sign follows from the actual cylinder form and positive bases; complete trace norms control higher modes |
| Resonant receiving end | P2 and P8 use the full two-moment projection; no nonresonant-receiver theorem is applied to a resonant receiver |
| Complete exterior real feedback | P12--P14; smooth separated-mouth cross kernel retained at tau_h^2 scale |
| Normalization and physical dilation | Z_phys=k^2 Z_dim; F_phys=sqrt(k) F_dim; eta=k/(16pi^2) |
| Same original load and complete sources | S7--S8 and section 3; both wall and volume sources retained, coefficient-one p fixed |
| Actual Jacobian rather than prefactor derivative | S13 follows from the full actual map's endpoint difference, with q_h allowed to move |
| Requested relative C1 and uniform inverse neighborhood | **Unproved.** P15 and GAP identify the complete missing assertion |
| Original pair / second wall / Sym3 / packing | None claimed |

Two direct attempts were separated. An unprojected receiver estimate
fails because its limiting kernel contains the receiving ground state.
The projected complete-form argument replaces that step. A second attempt
to obtain the requested derivative by differentiating the C0 cell limits
fails as a logical implication; an explicit oscillatory scalar remainder
tests that failure. Neither observation refutes the actual C1 conjecture.

The most important remaining independent checks of this author packet
are the full transfer normalization in section 5 and the separated
exterior form estimate in section 7. Their statements are not treated
as facts merely because a detailed argument has been written.

No mathematical computation, numerical experiment, gate, new actor,
private-memory read, external message, or publication was used.


<!-- END SELF_AUDIT.md -->
