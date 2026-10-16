# Initial-geometry and energy audit for the first-contact construction

AUTHOR_RESEARCH. This supplements, without changing, journals019-021.
It closes three concrete bookkeeping points before any packet freeze:
connected actual past-wall trace, a common initial foliation for source
geometry and the mixed problem, and the negative-mass/normal-order energy
construction. Coordinator026 was read completely; its generating-radius
calculation agrees with journal021's explicit order-by-order majorant.

## 1. Connectedness of the actual past-wall patch

Near Y_M=(z,b,b), write the wall as x=f(s,T), with f_s=-m/n and
f_T=ell/n<89/100 at Y. Shrink so |f_T|<9/10. For a past time lag tau>0
put s=b+tau w. The condition that the wall point belongs to the strict
past cone of Y is

    F(tau,w)=[(f(b+tau w,b-tau)-z)/tau]^2+w^2-1<0.     (A1)

The quotient extends analytically to tau=0, where

    F(0,w)=(f_s w-f_T)^2+w^2-1.

This strictly convex quadratic has negative minimum because
1+f_s^2-f_T^2=chi/n^2>0. For small tau, F_ww remains positive on |w|<=1,
the minimum remains negative, and its two endpoint zeros remain simple.
Thus each wall section inside the cone is one interval. Their smoothly
varying endpoints show that the small whole past-wall patch is connected.

It contains a paid zero germ. Start at Y(z_*-delta), hold its wall
coordinate s=b(z_*-delta) fixed, and move backward in T along x=f(s,T).
The spatial speed is <9/10. Its source-plane disks are therefore nested
strictly inside the initial source-free disk at that starting point.
The actual principal-root formula is paid along the whole wall path,
and its full zero restriction propagates from the known starting germ.
At T=b-tau, let delta tend to0. The endpoint tends to
(f(b,b-tau),b,b-tau), whose spatial distance from R is <(9/10)tau.
For delta sufficiently small the endpoint lies strictly inside the past
cone. Analytic identity on the connected wall patch just proved makes
the actual trace zero on that whole patch. This supplies the wall trace
used in the later energy-uniqueness comparison, not a future trace.

## 2. Use the Gaussian time slice itself as the initial surface

Journal020 used a physical-time disk because its rim formula is simple.
The same proof works on any sufficiently close spacelike slice: a rim
point on the past cone is still (1-h)Y+h a for a real circle point a,
with h>0 now depending on that point. The exact all-source identity

    q_((1-h)Y+h a)(v)=(1-h)q_Y(v)+h|a-v|^2             (A2)

and the uniform bad-source inequality P_M((1-h)Y+h a)<0 hold for EVERY
sufficiently small h, not just a fixed h. Thus the positive-q source
deformation pays the closed exterior patch on the new slice as well.

For specificity use the Gaussian normal chart Psi(r,theta,t) of
journal021, with X_N(theta,t)=(f(theta,t),theta,t). At Y its physical
time-coordinate differential is

    dt=[-n ell dx-m ell ds+(n^2+m^2)dT]/chi.            (A3)

This follows by evaluating dt on partial_r=(n,m,ell)/sqrt(chi),
partial_theta=(-m/n,1,0), and partial_t=(ell/n,0,1).
For a future unit-time causal vector (e1,e2,1), |e|<=1, put
r_N=sqrt(n^2+m^2). Then

    r_N/(r_N+ell) <=dt(e1,e2,1)<=r_N/(r_N-ell).        (A4)

The lower bound exceeds1/2. In a small fixed chart it may be weakened
to1/4, and the upper bound doubled. Hence t is a genuine time function.
The closed past-cone footprint on t=b-tau is compact, has diameter O(tau),
and every rim parameter satisfies 0<h<=4tau/b. Choosing tau so that
4tau/b obeys journal020(C11) and the chart margins pays its ENTIRE
exterior initial patch with precisely the same actual source deformation.
Its modified arguments have a positive compact distance from the cut.

This choice puts both the initial data and the analytic energy estimate
on the flat coordinate slice t=b-tau. The wall corners are paid as before.
The wall section has strict cone-interior points near each corner; this
also follows from transversality of a timelike wall with the null cone
on a nearby spacelike slice. In the graph description it follows from
the simple endpoint zeros in (A1). Full holomorphic zero restriction then
supplies every compatibility condition there.

Enlarge the paid initial patch by a positive collar. A sufficiently small
future target neighborhood of Y has its whole past initial footprint
inside that collar. This follows from compactness and continuity of the
spacelike-slice intersections of the causal cones; an escaping sequence
as the apex tends to Y would have a limit in the original compact patch.
The analytic energy region can therefore have a nonzero width around Y,
not a vanishing apex volume.

## 3. Smooth construction in a structure-preserving global cylinder

The Gaussian-coordinate principal part is

    partial_r^2+g^{tt}partial_t^2
                       +2g^{t theta}partial_t partial_theta
                       +g^{theta theta}partial_theta^2,           (A5)

with g^{tt}<0 and g^{theta theta}>0. The latter follows because partial_t
is timelike and the two-dimensional tangential metric is Lorentzian.
Extend its smooth coefficients outside the paid causal chart to a
cylinder 0<=r<=R with periodic theta, preserving these strict inequalities
and the CONSTANT normal coefficient1. Extend the lower coefficients
smoothly as well. There are no mixed normal principal terms. Dirichlet
conditions are imposed at r=0,R. The artificial face and periodic seam
can be chosen outside the entire causal lens.

Choose W as in journal021, now with the initial time t0=b-tau flat. On
the local wall the actual initial germ is divisible by r; extend this
quotient smoothly to construct W=0 at r=0,R. It agrees with the actual
analytic initial germ in a full neighborhood of the compact initial
patch. Let chi(t) be1 near t0 and0 a little later, with its transition
inside the initial slab where LW=0 on the causal lens. Solve

    LZ=(chi-1)LW, Z(t0)=Z_t(t0)=0, Z|_(r=0,R)=0.

The forcing is identically zero near t0. Use finite Fourier modes in
theta and sine modes in r. Tangential derivatives preserve these spaces
and both Dirichlet faces. The Galerkin mass matrix -g^{tt} is positive.
Multiplication by bar(Z_t) gives a coercive energy with the positive
spatial coefficients1 and g^{theta theta}; the mixed time-theta term is
integrated by parts periodically. Its contribution has only bounded
coefficient derivatives. All lower terms are treated by Cauchy-Schwarz
and the added positive ||Z||^2 term.

For higher tangential derivatives the EXACT commutator has the form
(E7). In particular it has no second normal term, even in this merely
smooth global extension. Every fixed tangential order is controlled by
its own first-derivative energy and lower orders, with finite C^m
coefficient/forcing norms. These estimates are uniform in the Galerkin
dimension because Fourier projection commutes with the tangential
derivatives, and test functions stay in the projected space. A weak limit
has all these tangential derivatives and one normal derivative in L2.
The distributional equation then recovers all higher normal derivatives
inductively, using its constant normal coefficient1. Thus the limit is
C-infinity up to the wall. Energy uniqueness removes the subsequence
choice. This supplies the smooth solution used by the analytic estimate
without an unprovided analytic mixed-problem theorem.

U=W+Z solves LU=chi LW, which is zero on a full neighborhood of the
causal lens, and has zero Dirichlet trace. Its initial field and all PDE
jets there are the actual holomorphic ones. The extensions outside the
lens are smooth construction devices only; they do not supply analytical
data or alter the actual incoming-germ comparison.

## 4. Exact causal flux and the negative mass

Use the physical signature (-,+,+) with coordinates (T,x,s), and for a
complex scalar v define the positive-mass stress tensor

    T_mn=Re(partial_m v conjugate(partial_n v))
       -(1/2)eta_mn[eta^ab partial_a v conjugate(partial_b v)+|v|^2]. (A6)

This is an ENERGY device; it does not change the PDE. Its divergence is

    partial^m T_mn=Re[(Box v-v)conjugate(partial_n v)]. (A7)

For the actual commuted equation (Box+kappa^2)v=F, the right side is
Re[(F-(kappa^2+1)v)conjugate(partial_n v)]. The extra term is bounded by
a fixed multiple of the positive energy. The Wick equation has therefore
kept its negative mass in v_TT-Delta v-kappa^2 v=0 exactly.

Contract (A6) with V=partial_t of the Gaussian chart. This is future
timelike and tangent to the wall. On the wall v=0 makes all tangential
derivatives zero, so grad v is normal and T(n,V)=0. On a null lateral
boundary the flux has the nonnegative outgoing sign: in an orthonormal
frame its quadratic part is a sum of squared null/tangential derivatives
and the nonnegative |v|^2 contribution, paired with a future timelike V.
The same positivity gives coercivity on each spacelike t slice. The
deformation tensor of V contributes only bounded coefficient multiples
of the energy. Integration of (A7) is therefore the localized inequality
used in (E8), with NO analytic cutoff and no loss in the causal speed.

This calculation also proves uniqueness/domain of dependence on the
actual Minkowski lens. The artificial global extension cannot introduce
incoming influence through its null boundary. It is applied separately
to every tangentially commuted field, which still has zero wall trace.

## 5. Factorial and normal-order checks

The leading coefficient-derivative term in (E7), |beta|=1, has total
order m+1 but is a first derivative of tangential order m. It is bounded
by mE_m, not E_(m+1). This confirms the crucial indexing of (E8).
For |beta|=j>=2 it is E_(m-j+1). The exact ratio (E11) and geometric
sum prove a positive exponentially decreasing analytic radius for any
positive initial radius, however thin the supplied source collar is.

The normal recovery induction uses all mixed coefficient derivatives,
not just pure normal ones. At total order N the coefficient splittings
sum by Vandermonde to binom(N-2,k). The factor
binom(N-2,k)k!(N-k)!/N! is at most1. An extra weight a per normal
derivative absorbs the principal tangential coefficients. This is a
factorial, not Gevrey, estimate. The H2-to-sup step is on one FIXED
three-dimensional half-box inside the larger lens, with a constant
independent of derivative order. Taylor remainders on its convex
half-box yield an actual analytic extension across r=0.

No external analytic reflection theorem is imported in this construction.
Schapira's full paper remains a checked alternative source with an
unpaid trace application in the earlier route, not a black box hidden in
the energy lemma. The proposed actual local continuation now has a
complete analytic estimate and initial-patch mechanism to put before an
independent scoped review. It is not accepted until such a response.

The subsequent open arrow remains the global source-cycle/branch law
after this local crossing. Neither a future principal-root formula nor
a fixed compact full-trace cycle has been established by this audit.
