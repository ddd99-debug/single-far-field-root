# P002: actual current, zero-wall circulation, and source phase shear

Independent P author, CB2D-R016; RH_MODE=RETHLAS_ONLY;
TERMINAL_DUAL_TRACK. Stage verdict: **CHECKPOINT**.
This continues P001; it neither resets the clock nor ends R016.
The hard end remains 2026-10-21 07:27:25 UTC.
Requested model/effort: gpt-6-astra/ultra; backend weights UNKNOWN.

## 0. Scope, dependencies, and present deduplication

The physical problem is unchanged: the prescribed k>0 and d in S^1,
p(x)=exp(ik d·x) with coefficient exactly one, a nonempty bounded smooth
Jordan material D, its connected exterior G, the actual total field
U=p+s, full Dirichlet trace U=0, outgoing s, and complete complex far field F.
Every displayed boundary integral is over the indicated COMPLETE boundary
unless an individual arc is explicitly named. No kernel-rank hypothesis is
made. No new physical incident field is used.

Carrying local dependencies are the original problem and the complete
R001_BOUNDARY_ORDER, R001_GEOMETRY with ERRATA, R001_ACTIVE_CELLS, and
R001_FULL_SOURCE proofs read in P001. ACTIVE_CELLS and FULL_SOURCE were
reread in full in P002. Their exact paths/hashes and reconstruction scopes
are recorded in READING_LEDGER_002.json. In particular, a hypothetical
distinct same-data pair has either a complete strictly nested annulus or
the full finite simply connected Jordan cells Q_j=G_j\overline E. In the
latter case the cells have finitely many corners, and the actual U_j and
its derivatives used below are bounded to their boundary arcs. The common
field is equated only on the common UNBOUNDED fluid E. Hidden common fluid
remains in both Q_j with its own U_j. These are scoped dependencies, not
assumptions that the original inverse problem has been settled.

On 2026-10-21, in THIS stage, I read the newly supplied complete
input/inbox/P_SECOND_INPUT/R002_PLANE_GAUGE_COUNTEREXAMPLE.md, SHA256
9aa8f574665a9c5b868ebc22f5fa0ae600c34d53ec68c588d5f6d7a5415568bf.
It establishes that P001's actual radius-2/k disk gauge diagnostic duplicates
an earlier exact original-source result. I did not see this supplied note
before P001. This is present deduplication, not a retrospective reading
claim. Its separately referenced code/raw output was not supplied to or
replayed by this stage. No further disk certification is performed. The
P001 abstract unitary countermodel remains an abstract diagnostic only.

All results below are author derivations. There has been no independent
acceptance, whole-problem service verification, or formal verification.

## 1. First actual-plane input: current at infinity

Write U=u+iv and let J(x_1,x_2)=(-x_2,x_1). Define

    j=Im(conj(U) grad U)=u grad v-v grad u,
    rho^2=|U|^2.

The real Helmholtz equations give, pointwise,

    div j=0,
    curl j=2 det(grad u,grad v).                         (1.1)

These identities by themselves say nothing about the original source.
The FIRST nonautomatic input in this derivation is instead

    j(x)=k d+O(|x|^(-1/2)),                             (1.2)

uniformly in direction. Indeed U=p+s, grad p=ik d p,
|p|=1, and s,grad s=O(r^(-1/2)); substituting in j proves (1.2).
The constant current k d comes from the original coefficient-one plane.
It is not inferred from an arbitrary bounded-domain eigenfield, an L2
incoming density, a Gram matrix, or a freely chosen source.

The elementary continuation and outgoing uniqueness used here can also
be reconstructed without importing a new paper. A Helmholtz solution
lifted as exp(kt)U(x) is harmonic in three dimensions. The Poisson formula
on a strictly smaller ball expands into a convergent power series, giving
interior real analyticity; overlapping balls propagate a zero open set.
Outside a circle containing the material, Fourier projection of an
outgoing Helmholtz solution gives radial modes a_m H_m^(1)(kr), with no
incoming Hankel term. The fixed-m outgoing Hankel asymptotic makes each
far-field Fourier coefficient a nonzero constant times a_m. A zero full
far field therefore sets every a_m to zero, and interior continuation
gives zero throughout the connected own exterior. No angular truncation
or assertion that the plane has an L2 incoming amplitude enters this
argument. Uniform asymptotics and their differentiated versions for the
actual smooth-wall field also follow directly from its compact boundary
source representation.

Also j cannot vanish identically on any nonempty fluid open set. Otherwise,
on a smaller ball where U is nonzero its phase is constant, so a nontrivial
real linear combination of u,v vanishes there. Interior unique continuation
propagates that combination through the connected own exterior G. Taking
x=c d+R e with e perpendicular to d and then R tending to infinity would
give sin(kc-alpha)=0 for every real c, an impossibility. This uses precisely
the original plane plus outgoing decay; it does not assert j is nowhere
zero or that an actual normal trace is nowhere zero.

## 2. Global stream functions and wall constants

With the convention j=J grad psi, its differential is

    d psi=j_2 dx_1-j_1 dx_2.                            (2.1)

It is closed by (1.1). There is a direct whole-plane construction that
does not assume the own exterior is simply connected. Extend j by zero
inside D as a mathematical vector field. The extension has distributional
divergence zero because j vanishes on the entire original wall. It is in
fact C^1: the zero trace and grad U=q nu make every first derivative of
Im(conj(U)grad U) vanish at the wall. With the extended components, define

    psi(x,y)=integral_0^x j_2(t,0)dt-integral_0^y j_1(x,s)ds.

Differentiating and using partial_x j_1=-partial_y j_2 gives
psi_x=j_2, psi_y=-j_1. Thus psi exists globally and is constant on D. This
does not introduce a physical interior wave or assert a homogeneous PDE
for the zero extension of U. Equivalently, the period around the material
is minus its total current flux, which is zero. Restricting this actual
stream function gives the required streams on annuli and full cells.

The stream function is constant on each complete connected zero wall.
This includes every point where q=partial_nu U=0. It follows directly from
j=0, not from division by q or from a local nonzero-phase assumption.
Integrating (1.2) along radial segments from a fixed large circle also gives

    psi(x)=-k (Jd)·x+O(sqrt(|x|)).                      (2.2)

The bounded initial values on that circle make the error uniform. Thus the
actual stream function is unbounded in both transverse directions at
infinity; no no-recirculation conclusion follows from this asymptotic.

Normalize the two own-exterior stream functions at one common point of E.
Since j_1=j_2 on E, psi_1=psi_2 there. In the NONNESTED case the accessible
wall intersection set X is nonempty. At an accessible intersection, the
limits from E and continuity to both original walls show that their two
wall constants are equal. This equality is DERIVED from actual contacts.
It does not identify fields or stream functions in hidden common fluid.
Every full simply connected cell has one connected boundary, and psi_j is
constant there.

In the STRICTLY NESTED case there is no accessible intersection. If A is
the full annulus, write c_in,c_out for its stream constants; their equality
has not been proved. In fact the exact missing circulation is visible as
follows. Let h be harmonic on A with h=0 at the inner wall and h=1 at the
outer wall. Its capacity is Cap(A)=integral_A |grad h|^2>0. Green's identity
gives the full-volume relation

    integral_A j·J grad h
      =integral_A grad psi·grad h
      =Cap(A)(c_out-c_in).                              (2.3)

Here the sum of the inner and outer normal derivatives of h is zero, and
the outer integral is Cap(A); neither boundary is deleted. For existence,
minimize the Dirichlet energy among H^1 functions with these fixed smooth
wall traces. Coercivity on H^1_0 and strict convexity give the minimizer,
its Euler equation gives harmonicity, and its nonconstant traces give
positive energy. Interior and smooth-wall regularity suffice for this
identity. Equation (2.3) has no sign supplied by div j=0. Conjugation flips
its sign for a local complex eigenfield, but conjugation does not preserve
the prescribed original incoming plane and is not a physical counterpair.

## 3. Zero-wall jets without division by the normal trace

On a smooth zero-wall arc let nu point into the fluid, tau=Jnu, s denote
oriented arclength, and kappa=div nu. Thus nu_s=kappa tau and
tau_s=-kappa nu. Use fluid normal distance t with metric factor
h=1+kappa t. With q=partial_nu U, the Helmholtz equation gives

    U(s,t)=t q-(kappa/2)t^2 q
       +(t^3/6)[(2 kappa^2-k^2)q-q_ss]+O(t^4).          (3.1)

For clarity, the normal-coordinate Laplacian is

    partial_tt+(kappa/h)partial_t
       +h^(-2)partial_ss-t kappa_s h^(-3)partial_s.

Its constant and linear t coefficients respectively give the quadratic
and cubic coefficients in (3.1). Put

    omega=Im(conj(q) q_s).                              (3.2)

Direct multiplication, using omega_s=Im(conj(q)q_ss), yields

    j·tau=t^2 omega-2 kappa t^3 omega+O(t^4),
    j·nu=-(t^3/3)omega_s+O(t^4),
    psi=c_wall+(t^3/3)omega-(kappa t^4/2)omega+O(t^5).
                                                               (3.3)

These formulas remain valid at q=0; there omega=0 automatically. They are
smooth-arc statements. At comparison vertices the actual bounded jets and
q=0 are kept, and integral identities below use excision rather than an
invented smooth curvature at a corner.

Writing q=p Q on the ORIGINAL wall gives the exact source decomposition

    omega=Im(conj(Q) Q_s)+k(d·tau)|Q|^2.                (3.4)

The first term is the actual source phase term. It has not been assigned
a sign or discarded. The existence of the second, prescribed-plane term
does not license such a discard.

## 4. A genuine necessary consequence for every X2 cell

### Statement

Every nonempty complete simply connected comparison cell V carries a
closed regular current streamline on which U is nonzero and has nonzero
phase winding. The Jordan interior of that streamline lies in V and
contains a common zero of Re U and Im U. No restriction on the full kernel
dimension, isolation of zeros, or signs of all vortex indices is required.

### Proof

The smooth interior stream function is continuous on the compact closure,
constant c on the full boundary, and nonconstant by Section 1. It has an
interior value strictly above or strictly below c. Choose a regular value
a strictly between that value and c. Its level set is compactly contained
in V. It is a compact one-dimensional smooth manifold, hence a finite
union of smooth circles. Select one component gamma. The vector j is
nonzero and tangent on gamma, and U is nonzero there because U=0 implies
j=0. Orient gamma by j. Then

    integral_gamma Im(conj(U) dU)/|U|^2
      =integral_gamma |j|/|U|^2 ds
      =2 pi m,               m a positive integer.     (4.1)

The integer equality follows by selecting local continuous phases along
successive subarcs; their total increment on returning to the initial
nonzero value is 2 pi times an integer. Positivity proves m is not zero.
Because V is simply connected, the Jordan interior of gamma lies in V.
If U were nonzero throughout that interior, its phase differential would
be smooth and closed there, so Stokes' theorem would give zero in (4.1).
This is a contradiction. Thus a common zero lies inside. The orientation
by j need not be counterclockwise; the counterclockwise degree may have
either sign. No sum over isolated zeros is needed.

Here is the elementary regular-value justification used above, so no
unread external Sard theorem is being carried. On a compact interior set,
partition critical points of a C^3 scalar function into those with some
nonzero Hessian entry and those with zero Hessian. Near a point of the
first type, a component of its gradient has a nonzero first derivative,
so its zero set is a C^2 graph. The restriction of the function to this
graph has derivative zero at the critical points. In one dimension the
image of a set where a C^1 derivative vanishes has length zero: cover it
by open intervals where the derivative has modulus below any given delta
and use the mean-value estimate, then let delta tend to zero. Countably
many such graphs suffice. For the second type, cubes of side ell meeting
that set have oscillation O(ell^3) from a critical point, by Taylor's
formula. There are O(ell^-2) cubes in a fixed compact set, so their critical
values have total covering length O(ell), tending to zero. A compact
exhaustion proves that critical values have measure zero. The interval
between c and the selected interior value therefore contains a regular
value. The local graph assertion is the elementary implicit function
theorem at a nonzero derivative; no inverse scattering conclusion enters.

### Limits of this necessary relation

For an annulus a regular loop may be essential, so its Jordan interior
need not lie in the fluid. Also c_in and c_out need not coincide. The
argument is therefore a full X2-CELL necessity, not a general N2 exclusion.
It proves neither that the necessary zeros are impossible nor that their
indices have a prescribed sign in the original exterior.

## 5. Exact regularized index balance, including walls and infinity

For epsilon>0 define the smooth one-form

    alpha_epsilon=(j_1 dx_1+j_2 dx_2)/(rho^2+epsilon^2).

Differentiating its quotient, with j=u grad v-v grad u, gives exactly

    d alpha_epsilon=K_epsilon dx_1 wedge dx_2,
    K_epsilon=2 epsilon^2 det(grad u,grad v)
                         /(rho^2+epsilon^2)^2.          (5.1)

This retains all zeros, including nonisolated zeros and normal zeros. Its
density is signed. For every bounded piecewise smooth domain O on whose
closure the actual field and required traces are defined, Stokes gives

    integral_O K_epsilon
       =integral_partialO j·tau/(rho^2+epsilon^2) ds.    (5.2)

On a COMPLETE zero-boundary cell V the right side is exactly zero for
each fixed epsilon. At corners remove small circles first; bounded j and
the positive denominator make their contributions vanish. Thus

    integral_V K_epsilon=0 for every epsilon>0.        (5.3)

On the own exterior cut off by a sufficiently large physical circle C_R,
the complete inner wall contributes zero but the OUTER term remains:

    integral_(G intersect B_R) K_epsilon
        =integral_C_R alpha_epsilon.                  (5.4)

For all sufficiently large R, |s|<1 there. The explicit homotopy p+t s,
0<=t<=1, is nonzero on C_R, so U has the same winding as p, namely zero.
Consequently, at each such FIXED R,

    limit_(epsilon down to 0) integral_(G intersect B_R) K_epsilon=0.
                                                               (5.5)

No exchange of epsilon and R limits, absolute integrability at infinity,
or deletion of the finite-epsilon outer-circle term is asserted. This is
where the actual original plane controls a global phase degree, while
retaining its full scattered tail.

For a regular loop from Section 4, (5.2) over its Jordan interior tends
to 2 pi times its signed counterclockwise degree. Equation (5.3) then
requires the complementary portion of the cell to balance it. The FIRST
attempted topological exclusion would claim that this requires an
oppositely indexed interior vortex, or that no such balance is possible.
That implication is false without controlling concentration at the entire
zero wall. The next section gives an exact example, not just an absence
of a proof.

## 6. Exact local test: one vortex and boundary concentration

This diagnostic is a bounded-cell Helmholtz field, NOT an original-plane
scattering realization and NOT a candidate counterpair. It is unrelated
to the disk certificate and is not a further disk computation.

On (0,pi)^2 at k^2=5 set

    u=sin x sin(2y),       v=sin(2x) sin y,
    w=u+iv=2 sin x sin y (cos y+i cos x).               (6.1)

Both phases solve (Delta+5)w=0 and vanish on every wall. Direct
differentiation gives

    j_x=-4 sin^3 x sin^2 y cos y,
    j_y= 4 sin^2 x sin^3 y cos x,
    psi=(4/3) sin^3 x sin^3 y.                         (6.2)

Thus j=J grad psi and psi=0 on the complete boundary. Its interior maximum
is at the center. The only interior zero of w is (pi/2,pi/2); there

    (u_x,u_y)=(0,-2),   (v_x,v_y)=(-2,0),
    det(grad u,grad v)=-4.                             (6.3)

It is a simple vortex of counterclockwise degree -1. Regular positive
stream levels run clockwise around it; oriented by j their degree is +1,
as in (4.1). There is NO oppositely indexed interior zero.

Nevertheless (5.3) is exactly zero for every epsilon. On any fixed smooth
interior subdomain enclosing the center and no boundary zero, (5.2)
tends to -2 pi. Its complement consequently tends to +2 pi. On compact
subsets avoiding the center and boundary, K_epsilon tends uniformly to
zero, so this positive compensation concentrates at the zero boundary.
This verifies the specific failure of a proposed interior-only index sum.

For the originally fixed arbitrary k, replace x,y by kx/sqrt(5),ky/sqrt(5)
and use side length pi sqrt(5)/k; all conclusions scale exactly. The local
cell has right-angle corners, which are within the available cell angle
class. It is not an original smooth Jordan material, and no claim is made
that it can occur as an actual comparison cell of two plane-wave
scatterers. No exact-two-dimensional kernel hypothesis was used: the two
displayed functions are a diagnostic field, not a deletion of other modes.

The first route is therefore BLOCKED at a specifically invalid wall-to-
interior index inference. A different use of the ORIGINAL SOURCE follows;
it does not try to repair that inference by asserting all indices positive.

## 7. Actual-source cross-connection: the full normal-phase shear tensor

### Statement

For every actual original smooth Jordan obstacle, let nu point from
material into fluid, tau=Jnu, q=partial_nu U, and
omega=Im(conj(q) partial_tau q). With sym(a tensor b)=(ab^T+ba^T)/2,

    S_D := integral_Gamma sym(nu tensor tau) omega ds
       = k^2/(8 pi) integral_S1 (theta theta^T-d d^T)|F(theta)|^2 dtheta.
                                                               (7.1)

All actual source values, normal zeros, angular modes and both phases are
retained. In particular, for a unit e perpendicular to d,

    integral_Gamma (e·nu)(e·tau) omega ds
        = k^2/(8 pi) integral_S1 (e·theta)^2 |F(theta)|^2 dtheta >0.
                                                               (7.2)

This is a source restriction on the cubic stream jet, since
partial_t^3 psi|Gamma=2 omega. It is not an inverse/existence theorem and
is not claimed to be a new exclusion or a literature novelty claim.

### The precise source step

For any real constant vector e define the DERIVED field

    v_e=(e·grad-ik(e·d))U=(e·grad-ik(e·d))s.             (7.3)

The equality is the exact point where the fixed original plane supplies
information unavailable to an arbitrary bounded eigenfield. The
operator annihilates p and commutes with Helmholtz, so v_e is homogeneous
AND outgoing in the own exterior. It is not a second physical illumination.
Its complete far field is

    F_e(theta)=ik[e·(theta-d)]F(theta).                 (7.4)

With the original normalization

    s(r theta)=e^(i pi/4)/sqrt(8 pi k) * e^(ikr)/sqrt(r) * F(theta)
                  +O(r^(-3/2)),

the imaginary Green identity for an outgoing field gives

    Im integral_Gamma conj(f_e) g_e ds
          =1/(8 pi) integral_S1 |F_e|^2,              (7.5)

where f_e and g_e are its actual trace and material-to-fluid conormal.
To verify the sign, the inner boundary normal of G intersect B_R is -nu.
The imaginary integral of conj(v_e)(Delta+k^2)v_e is zero, so the inner
flux with nu equals the outer flux. The latter tends to
k |e^(i pi/4)/sqrt(8 pi k)|^2 integral |F_e|^2, which is exactly (7.5).

### Complete wall calculation

At U=0, grad U=q nu. The Hessian identities are

    Hess U(nu,nu)=-kappa q,
    Hess U(tau,nu)=q_s,

because the tangential second derivative of the zero trace is zero and
Delta U=0 on the wall. Thus

    f_e=(e·nu)q,
    g_e=(e·tau)q_s-kappa(e·nu)q-ik(e·d)q.              (7.6)

Equations (7.4)-(7.6) give the exact full-wall relation

    integral_Gamma (e·nu)(e·tau)omega ds
       -k(e·d) e·Q_D
      = k^2/(8 pi) integral_S1 [e·(theta-d)]^2 |F|^2,
    Q_D=integral_Gamma nu |q|^2 ds.                    (7.7)

There is no sign assigned to the first integrand. The curvature term
drops only because it is real in this imaginary identity, not because
wall curvature has a prescribed sign.

For completeness, reconstruct the carrying full-source force identity.
For any outgoing v of wall trace f and far field F_v, Green's identity
with the ACTUAL U yields

    integral_Gamma f conj(q)
      =F_v(d)-i/(4 pi) integral_S1 F_v conj(F).         (7.8)

The plane contribution is the evaluation F_v(d), not an L2 incoming
inner product. The outgoing cross-flux coefficient is i/(4 pi), twice
that in (7.5). Taking v=s and using
F(d)=-integral_Gamma conj(p)q gives
Im F(d)=||F||^2/(8 pi). Next take v=e·grad s. Its trace is
(e·nu)q-ik(e·d)p and its far field is ik(e·theta)F. Substitution in (7.8)
gives

    e·Q_D+ik(e·d)conj(F(d))
      =ik(e·d)F(d)+k/(4 pi)integral_S1(e·theta)|F|^2,

and hence, using the optical identity,

    Q_D=k/(4 pi)integral_S1(theta-d)|F|^2.              (7.9)

This reconstructs the relevant R001_FULL_SOURCE constants and signs.
Inserting (7.9) into (7.7) reduces its scalar integrand to

    [e·(theta-d)]^2+2(e·d)[e·(theta-d)]
       =(e·theta)^2-(e·d)^2.

Equality for all real e proves the symmetric tensor identity (7.1).
Its trace is zero. For e perpendicular to d, the right side of (7.2) is
strictly positive: F is smooth and nonzero, since F=0 would give s=0 by
outgoing Rellich and then p=0 on the nonempty original wall. A nonzero
smooth function cannot be supported on the two zeros of e·theta. The
longitudinal diagonal entry is correspondingly strictly negative.

This is the promised concrete cross-connection. The local stream
calculation supplies omega; the exact original-source derivative and
complete radiation flux supply a nonzero weighted moment of omega.

## 8. Challenge the attempted exclusion on COMPLETE comparison cells

The source information in (7.1) must now be paid against BOTH walls, all
cells and the body. For a complete bounded zero-boundary cell V, let n
be its outward normal, t=Jn, q_V=partial_n U, and
omega_V=Im(conj(q_V)partial_t q_V). Define S_V with those orientations.
The stress tensor

    T_ab=2 Re(partial_a conj(U) partial_b U)
                  -( |grad U|^2-k^2|U|^2 )delta_ab

has divergence zero by the real Helmholtz equation. On a zero wall
Tn=n|q_V|^2. Therefore the COMPLETE bounded-cell force is

    integral_partialV n|q_V|^2=0.                      (8.1)

Apply the imaginary Green identity to the same derived field (7.3), now
inside V. There is no radiation boundary at infinity. Its full volume
imaginary part is zero, so the exact analogue of (7.7) has zero right side.
Using (8.1) proves

    S_V=integral_partialV sym(n tensor t)omega_V=0.     (8.2)

For finite corners, excise small disks. The actual field and the required
derivatives are bounded, so the stress and Green boundary terms on their
arcs tend to zero. No normal zero or vertex is divided out.

For a nested annulus the outer contribution in (8.2) is S_outer. At the
inner wall n=-nu, t=-tau and q_V=-q; hence omega_V=-omega, while
sym(n tensor t)=sym(nu tensor tau). Consequently (8.2) says exactly

    S_outer-S_inner=0.                                (8.3)

Both original exterior fields have the same complete F, so (7.1) gives
the SAME strictly positive transverse moment on the two walls. This is
consistent with (8.3). It is not a contradiction.

For nonnested X2, sum (8.2) over EVERY component of Q_j. A complete inner
original-wall part contributes with the reversed sign above; an exposed
outer-hull arc contributes with its original material-to-fluid sign.
The exposed own-wall arcs absent from partial Q_j are identical on the
hull and original wall, so restoring them to both sides gives

    S_hull-S_j=0.                                     (8.4)

The source and its tangential derivative on each hull open arc are those
of the corresponding original field. Its vertices have q=0 and bounded
one-sided derivatives. Excision again leaves no point term. The hull's
actual exterior is E with exactly the same plane and F, so the proof of
(7.1) applies arcwise to that full boundary as well and agrees with (8.4).
There is no assertion that the nonsmooth hull is a new admissible original
material. Hidden common fluid stays in the full Q_j integrals; U_1 and U_2
are never equated there.

The first unsupported implication for this SECOND attack would be

    zero complete-cell tensor S_V
       ==> zero or nonpositive tensor on an individual original wall. (8.5)

Equation (8.3) displays exactly the missing, equally nonzero other-wall
term. Equation (8.4) displays the same issue for the complete nonnested
geometry. Thus (8.5) is not licensed by the derivation. This is not a
positive-Gram exclusion, a free-source construction, a kernel-distance
redefinition, or a rerun of spectral/source compensation to claim progress.
The surviving scoped information is (4.1) and the wall-stream/source
relation (7.1); the all-wall cancellation is the explicit obstruction to
promoting either into U, N2 or X2.

## 9. Status, first open arrow, and one next decision

| Target | P002 status |
|---|---|
| U | OPEN; no general uniqueness proof |
| B | OPEN; no exact original-plane counterpair |
| certified near-root | NONE |
| general N2 | OPEN; capacity term and both wall tensors remain |
| general X2 | OPEN; current-loop/common-zero necessity only |
| X0 | UNCHANGED; no new completion asserted |
| M | UNCHANGED; no new completion asserted |

**One first open arrow:** obtain a valid source-specific restriction on
the individual zero-wall contributions that survives the exact complete-
cell cancellation (8.3)-(8.4). In particular, (8.5) is unsupported, and
replacing it by an interior-only vortex count is explicitly defeated by
Section 6. The original problem remains unpaid at that arrow.

**One evidence-based next decision:** close the standalone current-index
exclusion route for this stage and preserve (4.1), (5.1)-(5.5), and (7.1)
as scoped interfaces only. Do not spend the next stage strengthening a
sign or deleting a wall term without a new actual-source/geometric premise.
This is an allocation decision for P's method, not a decision to end R016.

Reproduction requires differentiating (3.1), (5.1), and (6.1), checking
the orientation and 1/(8 pi) flux in (7.5), reconstructing (7.8)-(7.9),
then reversing BOTH normal and tangent on the inner wall in (8.3).
All claims here are analytic; no numerical fitting, truncated spectrum,
new computational certificate, or uninspected external theorem is used.
The full R001 geometry remains a carrying dependency rather than being
silently re-proved by these current calculations. Two fresh nonauthor
full-chain rebuilds would be required for any later complete general or
terminal candidate; this document is not such a candidate.
