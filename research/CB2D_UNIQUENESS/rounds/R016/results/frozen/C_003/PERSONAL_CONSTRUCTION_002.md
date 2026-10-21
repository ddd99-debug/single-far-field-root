# C002: a finite resonant family and a concrete original-source zero event

Verdict: **CHECKPOINT**. Same C author, RH_MODE=RETHLAS_ONLY,
TERMINAL_DUAL_TRACK. Requested gpt-6-astra/ultra; backend weights UNKNOWN.
This is an author construction and discovery record, not independent
acceptance, a certified event, a near-root, or a terminal counterpair.
C001 and its first report remain byte-for-byte frozen. No whole verifier,
model delegation, memory service, Git, Goal, permission change, or external
store was used. The immutable round clock remains 01:27:25--07:27:25 UTC.

## 1. Fixed problem, new information, and what this stage actually attempts

The original fixed k>0, d and coefficient-one incident plane are unchanged.
Use y=k O^T x, Oe1=d, so p(y)=exp(iy1). All formulas below use these normalized
coordinates. Physical lengths divide by k; q multiplies by k; squared
wall L2 norms multiply by k. The project's complete complex far-field norm
is unchanged by this coordinate normalization. Both real phases are retained.

MAIN001 sections 5--8 and the coordinator's complete source variation were
read. The inner cos(3 theta) direction can decrease the complete source
projection residual and the coordinator's full physical series gives a
negative physical squared-norm derivative. This does not cross C001's
nonvanishing/winding barrier. R001's actual-source/graph-angle argument was
also read and reconstructed: if the outer wall is fixed, its actual q is
fixed, and for q_R perpendicular to N0,

    ||(I-P)q_R|| >= sqrt(1-||P-P0||^2) ||q_R||.

For a moving wall the unitary source transport contributes a separate term
delta_R, giving lower bound sqrt(1-||P-P0||^2)||q_R||-delta_R. These are
necessary constraints, not an event mechanism or a new accepted theorem.
The coordinator's supplied source/physical gradients remain author/discovery
inputs. No P draft or further history was read.

This stage therefore targets an ACTUAL ZERO OF q, not a decrease of
||q-P_Nq||. A source zero is necessary for one way of leaving C001's
component, but is not sufficient for matching two domains. The full
normal-pair alternative and possible extra eigenmodes are tracked below.

The full-space definitions throughout are

    K=ker_R(-Delta_A-1), N={partial_nuOmega phi:phi in K_C},
    G_ij=integral_Sigma psi_i psi_j ds,
    c=G^{-1}(integral_Sigma psi_i q ds)_i,
    e_red=q-sum_i c_i psi_i.

K is COMPLETE; its dimension is not assumed two at a crossing. On a radial
outer graph the unitary pullback into L2(b dtheta) is
sqrt(s(theta)/b) times the pulled-back function, with
s=sqrt(R^2+R_theta^2). Density pullback without this weight changes the norm.
Pointwise zeros and winding are unaffected by this positive weight. No Gram
coefficient is a physical control.

## 2. An exact finite resonant family, with quantitative geometry

### Statement and hypotheses

Put a=j_(1,1), b=j_(1,2) EXACTLY. For 0<=t<=T=161/100 set

    R_t(theta)=b-t cos(4 theta),
    Omega_t={r<R_t(theta)},
    S_(A,t)={A<r<R_t(theta), 0<theta<pi/2}.

On S_(A,t) impose Dirichlet conditions at r=A and r=R_t, Neumann at theta=0,
and Dirichlet at theta=pi/2. Let lambda_ND(A,t) be its lowest eigenvalue.
There exists a unique A(t) with

    lambda_ND(A(t),t)=1,
    3/2<A(t)<b-t-1/200.                         (2.1)

Moreover A(0)=a. Reflecting its positive ground state produces two linearly
independent real eigenfunctions on the COMPLETE annulus
Omega_t minus closure(B_A(t)). Their exact eigenvalue is 1 for every t in
the stated interval. This statement does NOT yet assert that no other
eigenfunction has eigenvalue 1. Section 3 treats the entire complement.

### Dependencies and proof of the two endpoint signs

The only numerical premises here are the inherited C001 author brackets

    7.01558<b<7.01559,
    3.14159<pi<3.14160.

C001 gave the power-series/root-counting proof of a and b and its interval
arithmetic; independent checking of that source remains R002's task. The
present inequalities are otherwise reproduced with EXACT BigInt rational
arithmetic by rational_budget_002.js. Their status is author proof with
explicit inherited premises, not independent certification.

For the lower inner radius A=3/2, the quarter annulus with outer radius
Rmin=b-t is contained in S_(A,t). The trial function

    u(r,theta)=r^(-1/2) sin(pi(r-A)/(Rmin-A)) cos(theta)

extended by zero beyond Rmin is an admissible H1 mixed-boundary trial.
Its Rayleigh quotient is at most

    pi^2/(Rmin-A)^2 + 3/(4A^2)
    <= (3.14160)^2/(5.40558-1.5)^2+1/3
    < 981/1000 < 1.                              (2.2)

For the upper inner radius A+=b-t-eps, eps=1/200, write v=sqrt(r)u.
Dirichlet values on both curved walls eliminate the radial integration
boundary terms. The exact quadratic form and mass become

    Q[u]=integral (|v_r|^2+r^(-2)|v_theta|^2-|v|^2/(4r^2)) dr dtheta,
    ||u||^2=integral |v|^2 dr dtheta.             (2.3)

The radial interval length is L(theta)=R_t(theta)-A+. Thus radial
Dirichlet Poincare gives pi^2/L(theta)^2, and the negative term in (2.3)
is bounded below by -1/(4A+^2). For 0<=t<=3/2, simply using
L(theta)<=2t+eps<=3.005 already gives a lower eigenvalue bound >1.08.

For 3/2<=t<=1.61 use x=theta-pi/4, ell=pi/4 and Lmax=2t+eps.
Because 1-cos(4x)>=32x^2/pi^2 for |x|<=pi/4,

    L(theta)=t(1+cos(4x))+eps,
    pi^2/L(theta)^2 >= pi^2/Lmax^2+C x^2,
    C=64t/Lmax^3.                                (2.4)

Extend v by zero to the rectangle A+<r<Rmax=b+t. This extension is H1:
the moving outer-wall trace is zero. In the angular energy one may use
h^2=1/Rmax^2 and relax both angular endpoints to Neumann. Define

    z=x^2/ell^2,
    f(x)=1-(3/2)z+(3/4)z^2.

Then 1/4<=f<=1, f'(-ell)=f'(ell)=0, and

    (-h^2 f''+C x^2 f)/f
      >= 3h^2/ell^2 + z(C ell^2-36h^2/ell^2).

The condition C ell^4 Rmax^2>=36 holds uniformly: the exact rational lower
bound used in the code is >78. For any angular test w the identity

    integral [h^2|w'|^2+C x^2|w|^2]
      = integral h^2 f^2 |(w/f)'|^2
        + integral [(-h^2 f''+C x^2 f)/f] |w|^2

has zero boundary term, so the angular lower bound is 3h^2/ell^2.
Combining this with (2.3)--(2.4) proves

    lambda_ND(A+,t)
      >= pi^2/(2t+eps)^2 - 1/(4A+^2)
         + 48/[pi^2(b+t)^2]
      > 1005/1000 > 1.                           (2.5)

The final comparisons are exact rational cross-products, not floating
eigenvalue calculations. In particular the proof reaches past t=1.60394.

The mixed ground state is positive and simple. For completeness, a
Rayleigh minimizer can be replaced by its absolute value; interior
positivity follows by the elliptic strong maximum principle/Harnack
argument, and the ground-state quotient identity forces two positive
minimizers to be proportional. Compactness on the bounded quarter domain
gives existence and discrete spectrum. The mixed radial corners are right
angles; reflection gives the corresponding smooth full-annulus functions.
Increasing A removes a nonempty open collar and strictly increases the
ground eigenvalue: equality in the domain-monotonic variational inequality
would extend a ground minimizer by zero through an open collar, contrary
to interior positivity/continuation. Continuity under this smooth radial
change plus (2.2),(2.5) proves unique (2.1).

At t=0, -J1(r)cos(theta) is positive in the quarter annulus a<r<b and has
the required mixed conditions. Therefore lambda_ND(a,0)=1 and A(0)=a.
The simple mixed ground eigenvalue is analytic in A,t: pulling the form
to a fixed rectangle gives analytic coefficients; its isolated one-dimensional
spectral projection follows by the convergent resolvent series and contour
integration. Its A derivative is the positive inner-wall Hadamard square
integral. It is strictly positive by Hopf on an inner open arc. The ordinary
real implicit-function argument therefore makes A(t) analytic locally;
uniqueness joins these local definitions over [0,T]. This analytic statement
is not being used to assign a numerical inverse radius.

### Positive geometry and what is not paid

The exact family has wall separation >.005, contains core B_1.5, and is
supported in B_8.62559. Each outer wall is an analytic radial Jordan curve;
each inner wall is a circle. Both material exteriors are connected. The
outer radial cumulative C0,C1,C2 costs through T are at most
1.61, 6.44, 25.76, respectively. The inner radius remains in the explicit
interval (2.1); its total variation is finite by analyticity on a compact
parameter interval, but no numerical upper bound for that variation has
been proved. No iterative correction budget is inferred from its bounded
range.

Here is a direct uniform outer reach estimate, including nonlocal pairs.
For gamma(theta)=R_t(theta)e_theta,

    |gamma(theta)-gamma(phi)| >= (2 Rmin/pi)|theta-phi|

when the angular difference is the shorter one, at most pi. Also
||gamma''||<=M=Rmax+16T+8T<47.26559. Taylor's formula and
nu(theta).gamma'(theta)=0 give

    |nu(theta).(gamma(phi)-gamma(theta))|<=M |theta-phi|^2/2.

Thus every chord has squared length divided by twice its normal component
at least 4Rmin^2/(pi^2 M)>1/4. To see why this gives a reach lower bound,
two distinct nearest boundary points to a point at distance rho satisfy
|chord|^2=2 rho |nu.chord|; a limiting focal pair satisfies the same
limiting inequality. Consequently neither loss of uniqueness can occur
below 1/4. The inner reach is A(t)>1.5. The reach of the union of the two
walls is at least min(1/4,1.5,.005/2)=.0025. These constants divide by k
in physical coordinates. No nonsmooth limit endpoint is introduced.

## 3. Complete spectral complement and a precise normal-zero obstruction

Reflection in both coordinate axes decomposes the full real Dirichlet
space into four mutually orthogonal parity sectors. Restriction to the
quarter annulus gives NN, ND, DN and DD on the two straight sides. This is
a complete decomposition, not an angular truncation. All radial and
angular modes within each sector remain.

At A(t):

* The ND and DN ground eigenvalues are exactly 1 and simple; all their
  higher eigenvalues exceed 1. Rotation by pi/2 identifies the two sectors.
* The entire DD spectrum exceeds 1. Its lowest eigenvalue is strictly
  greater than the ND ground value by imposing the additional Dirichlet
  side and using positivity/strict domain-form monotonicity.
* The NN ground eigenvalue is strictly below 1, by the reverse comparison.
  Every other NN eigenvalue is RETAINED. An NN eigenvalue at 1 would add
  an actual kernel function and change the complete resonant cluster.

At t=0 the full annular comparison of C001 excludes such an NN resonance.
For the analytic family just defined, the NN operator at energy 1 is an
analytic Fredholm family. The possible crossings on the compact interval
are discrete and hence finite; no locations or spectral gap are certified
here. One can justify this statement without replacing the complement:
near any parameter split off the finite spectral subspace in a small
energy window, invert its complete complement by a resolvent Neumann
series, and form the finite analytic Schur matrix. Its determinant has
isolated zeros unless identically zero. The meromorphic inverses from
overlapping neighborhoods continue the invertible NN operator at t=0,
so the identically-zero alternative cannot occur along this connected
parameter interval. The family extends a little beyond both endpoints,
so an endpoint accumulation is also excluded.

Therefore the complete kernel is exactly the constructed doublet OFF this
explicitly retained finite exceptional set. This does not certify that the
numerical source-event location avoids that set. A crossing would itself
be one of the user's permitted escape events, but this report has not
located or reconstructed one numerically.

There is a useful exact normal-pair result on the whole symmetric family.
Choose phi_c positive in the first quadrant, even in y and odd in x;
choose phi_s its rotated counterpart, positive in the first quadrant,
odd in y and even in x. Positivity of the quarter-domain ground state and
reflection show that their ONLY interior nodal arcs are, respectively,
the two vertical radial segments and the two horizontal radial segments.
This assertion concerns these two chosen eigenfunctions, not every real
linear combination or additional NN eigenfunction.

On an outer open quadrant, Hopf gives both outward derivatives strictly
negative. At a coordinate axis one selected derivative is zero by odd
parity, while the other is nonzero by reflection followed by Hopf. Thus

    Psi=(partial_nu phi_c,partial_nu phi_s) != (0,0)

at every outer-wall point for every t in [0,T]. Its quadrant signs are
those of -(cos theta,sin theta). Straight homotopy within those quadrants
gives winding(Psi)=1. This is a genuine scoped exclusion of the simultaneous
selected-normal zero mechanism, based on full ground-state positivity;
it is NOT unique continuation at a point. If the complete kernel has rank
two it is exactly the full normal-pair statement. At an NN crossing the
full normal space has higher rank and the two-dimensional winding test
must not be applied to the omitted additional modes.

The symmetric family is root-free whenever the complete even real kernel
is one-dimensional: the actual fixed plane and total field are even in y,
so a matched shell field would be one complex multiple of phi_c; one fixed
real phase would then vanish on an open shell, contradicting the unit
plane at infinity. In particular this excludes the rank-two portions.
No source zero in this symmetric family is advertised as a counterpair.

## 4. Why the first tangent solve was not an event

At the exact outer circle,

    q_n=-2i i^|n|/[pi b H_|n|^(1)(b)], n in Z,
    qdot[g]=-Lambda_out(gq)-gq/b.                (4.1)

This is the material, unweighted derivative. The unitary L2 pullback has
-gq/(2b) instead of -gq/b. Using the latter for a pointwise material source
test would mix two different quantities. At first order outer harmonics
other than 0 and 2 satisfy all three full Schur tangent constraints at the
circle; inner 0/2 controls can be reserved as three higher-order compensators.

event_tangent_002.js uses the complete circular series formula and reports
an UNENCLOSED numerical derivative, with N=60 in its evaluation. At the
circle's small source minimum theta≈.15493206,

    q≈(.004763893,-.006371358),
    q_theta≈(-.121077965,-.090563277).

A weighted real solve using outer harmonics 1,3,...,10 cancels this two-real
vector in its linear prediction. Its coefficient-sum costs are
C0≈2.59686, C1≈7.34424, C2≈29.96006; the crude reference-map strain bound
is ≈3.41006. The paid C001 complement-inverse sufficient strain was .004.
These values are not comparable evidence of a payable event. The derivative
covariance determinant is only 8.35e-11 in the chosen weights.

There is an exact reason part of this control is ineffective. Translating
the actual outer obstacle by z gives q_translated(x+z)=exp(i z1) q(x).
Its zeros and minimum modulus do not change. The normal part of a
translation produces harmonic 1 on a circle, but the material derivative
also changes the location parameter and phase. A rank-two fixed-point
Jacobian can therefore spend most of its apparent control on these two
motions. No local surjectivity or linear cancellation is promoted to an
event. This failed tangent calculation is preserved separately.

## 5. The actual original source on the fourfold and unfolded walls

Now use

    R_(t,eta)(theta)=b-t cos(4 theta)+eta sin(3 theta). (5.1)

For eta=0, section 2 defines the exact finite resonant family. For eta!=0,
(5.1) remains a legal analytic outer wall for the sampled parameters, but
the computations DO NOT certify an inner wall locking the complete
spectrum. The inner adjustments and actual outer-source deformation are
kept separate: changing the inner obstacle cannot change q_Omega.

Let V be the single-layer trace with kernel Phi=(i/4)H0^(1)(|x-y|), and K'
the average normal derivative at x, all integrals carrying ds_y. From the
original representation U=p-Sq and the exterior jump

    partial_nu^+ S q=(-.5 I+K')q

one obtains Vq=p and (.5 I+K')q=partial_nu p. Consequently the COMPLETE
combined equation is

    A q := (.5 I+K'-iV)q = partial_nu p-i p.     (5.2)

Its sign can be checked by the interior single-layer derivative
partial_nu^- S q=(.5 I+K')q. If A q=0, w=Sq in the material satisfies
partial_nu w-iw=0. The imaginary part of Green's identity forces w=0 on
the entire wall; both Cauchy data vanish, so w=0 inside. Exterior outgoing
Dirichlet uniqueness then gives w=0 outside, and the derivative jump
gives q=0. On a smooth wall V and K' are compact in the usual continuous
or Sobolev realization, so .5I plus these compact terms is Fredholm of
index zero. Injectivity proves invertibility. Applying it to the actual
source proves that its unique solution is the original q, including at
an interior Dirichlet resonance. No extra incident wave was used.

For reproducibility, the code implements the complete logarithmic kernel
split before discretizing. With X=gamma(theta), Y=gamma(s), r=|X-Y|,
d=(X-Y).nu_X, and speed_s=|gamma'(s)|, the logarithmic coefficients for
log(4 sin^2((theta-s)/2)) are

    A_V=-J0(r) speed_s/(4pi),
    A_K= J1(r) d speed_s/(4pi r).

On the diagonal the regular parts are

    B_V= speed[-(log(speed/2)+gamma_E)/(2pi)+i/4],
    B_K=-curvature*speed/(4pi).

For even N the log-product weight is

    W_N(delta)=-(4pi/N) sum_(m=1)^(N/2-1) cos(m delta)/m
               -(4pi/N^2) cos(N delta/2).

These weights follow by integrating the Fourier coefficients -1/|m| of
the logarithm against the trigonometric interpolant. The remaining smooth
kernel uses the periodic trapezoidal rule. Both normal direction and
arclength factors are those of the changed wall in (5.1):

    nu=(R cos theta+R_theta sin theta,
        R sin theta-R_theta cos theta)/sqrt(R^2+R_theta^2).

The exact equation is full dimensional. Its finite Nyström solution is
ONLY a numerical approximation to that equation. No quadrature, inverse,
or source C0 error enclosure is claimed by the code. The separately
checked quantities V q_N-p and A q_N-rhs on shifted nodes are diagnostics,
not a theorem about the inverse norm or between-node extrema.

## 6. Nonlinear event evidence and preserved failures

All numbers in this section are ordinary floating discovery. The code
evaluates both phases together and recomputes the exterior response on
every changed outer geometry.

First, the centered outgoing Hankel least-squares trial was inadequate at
the event scale. At t=1 its full-wall maximum trace samples were .0389,
.00329 and .000293 at degrees 24,40,56. The source minimum itself is only
about .00239 there. At t=1.5 the corresponding degree-56 trace defect is
.01094. A low source value or sampled winding from those trials is not
credible event evidence. All runs remain in the package; the method was
replaced by (5.2), not retrospectively repaired into a certificate.

The boundary-integral method agrees with the independent complete circle
source series to maximum sampled difference 1.32e-11 at N=192. For the
changed symmetric geometry it locates

    t_* ≈ 1.603939303,
    theta_* ≈ .306698093,
    q(t_*,theta_*,0) ≈ 0.                       (6.1)

N=192 Newton residual was approximately 6.0e-12; N=256 at the same rounded
point gave 3.44e-11. Neither is an actual certified source zero. Reflection
gives a simultaneous candidate at -theta_*. The two-real Jacobian at the
positive point is approximately

    D_(t,theta) q = [ -.0043806,  .0148852
                      .0052681, -.0896631 ],
    determinant ≈ 3.1436e-4.                    (6.2)

The mixed perturbation eta sin(3 theta) breaks both the relevant reflection
and the fourfold rotation. Differentiating the numerically recomputed
source, rather than a freely adjusted coefficient vector, gives

    dt_event/deta ≈ -.43002 at +theta_*,
    dt_event/deta ≈  .43003 at -theta_*.

At eta=.05 the two computations give:

| quantity | N=192 | N=256 |
|---|---:|---:|
| first zero t | 1.5846394175 | 1.5846394240 |
| first zero theta | .3103719406 | .3103719408 |
| second zero t | 1.6278509362 | 1.6278509379 |
| second zero theta | -.3031009036 | -.3031009034 |
| source winding between events | 1.0000000000 | 1.0000000000 |

Before the first and after the second event the computed winding is zero.
Here first and second refer to this tracked reflected pair; absence of
other source events on the full path has not been certified.
At midpoint t≈1.60624518 the N=256 sampled source minimum is .00011583,
the full-wall source norm is approximately 7.61414058, the shifted-node
single-layer trace defect is about 1e-10, and the shifted-node combined
equation defect is about 1.3e-10. This is a concrete candidate for leaving
the degree-zero source component. Agreement of these runs does not bound
the inverse, unsampled errors, omitted source modes, or actual winding.

The finite-shell continuation was also explicitly attempted and rejected.
It keeps the inner circular trace exact and solves a finite outer Schur
condition using all odd angular modes up to a specified degree. Near the
symmetric event its scalar root is A≈4.50155656. However:

| highest angular degree | scalar residual | maximum outer wall defect |
|---|---:|---:|
| 31 | 3.2e-13 | .2003835 |
| 63 | 3.4e-13 | 5.3559734 |

The apparent radius agreement is deceptive. The actual outer trace gets
worse, and the apparent Gram/normal quantities become unusable. This is
NOT an approximate geometry that may be declared exactly locked. It is a
failed finite-complement diagnostic. The exact radius in section 2 remains
the variationally defined A(t), not this decimal root. No further degree
escalation or finite-mode residual optimization is justified here.

The useful mechanism is therefore the nonlocal geometric branch plus a
source event, not the finite Schur solve. The complete spectral complement
is carried by section 3's parity decomposition and its retained NN sector.

## 7. A concrete event certificate target and its first unpaid inequality

Let F(t,theta)=(Re q_(t,0)(theta),Im q_(t,0)(theta)). Freeze the rational
decimal matrix

    J=[-.0043806, .0148852; .0052681,-.0896631]

and the rectangle centered at (t0,theta0)=(1.603939303,.306698093), with
half widths .001 and .0001. The following SINGLE uniform inequality would
prove an actual original-source zero inside this rectangle:

    sup_rectangle ||F(t,theta)-J(t-t0,theta-theta0)||_infinity
       < 2e-7.                                  (7.1)

Indeed the row sums of |J^{-1}| are below 334 and 32, respectively. Hence
the two components of J^{-1}F differ from (t-t0,theta-theta0) by less than
6.68e-5 and 6.4e-6. They have opposite strict signs on the corresponding
opposite rectangle faces. Straight homotopy to the identity displacement
has no boundary zero, so its boundary degree is one. If F had no interior
zero its normalized boundary map would extend over the rectangle, forcing
degree zero; this contradiction proves existence. Uniqueness would require
an additional derivative enclosure and is not needed for an escape event.

Nine diagnostic points in event_checks_output_002.json have linearization
remainders of component size at most about 1.92e-8. THIS DOES NOT PROVE
(7.1). A valid certificate must combine a uniform forward-source C0 error
bound with a uniform parameter/wall-location remainder bound. A usable
allocation is 1e-7 for each. Neither allocation has been paid. A small
equation residual times an unbounded or unverified inverse cannot pay the
first allocation; point samples cannot pay the second.

The geometry in this rectangle belongs to the exact family of section 2,
since t0+.001<1.61. Thus an exact (7.1) would produce a legal actual q zero
on an exact resonant geometry without requiring a numerical value of A(t).
It would still not prove complete rank two at that parameter, nor a
counterpair. If an NN crossing occurs along the preceding path, that full
cluster event must be reconstructed instead of being ignored.

### Three real compensators after a paid symmetric event

Suppose a parameter near the event is separately certified to have complete
kernel span(phi_c,phi_s). On its inner circle let alpha_i=partial_nuD phi_i.
Use real inner normal controls proportional to

    h0=alpha_c^2+alpha_s^2,
    h1=alpha_c^2-alpha_s^2,
    h2=2 alpha_c alpha_s.                        (7.2)

Their Hadamard map onto the three entries of the symmetric cluster matrix
is a real Gram map of these three products, up to an invertible change of
coordinates. That Gram is positive definite. If a nonzero quadratic
polynomial in (alpha_c,alpha_s) vanished on an inner open arc, its ratio
would take finitely many values wherever alpha_s!=0 and therefore be
constant on a subarc. The corresponding linear eigenfunction combination
would have both zero trace and zero normal on that open arc; zero extension
and interior continuation would contradict independence. Analyticity near
the inner circle excludes a piecewise escape through accumulating zeros.
Thus the three products are independent and the full Schur derivative is
onto when its COMPLETE complement is invertible.

This supplies a valid local choice of THREE REAL compensators, all on the
inner wall. It does not pay eta=.05. Its inverse norm, the full complement
gap, nonlinear remainder and shape cost must be enclosed before any such
finite asymmetric geometry is called locked. Inner-only compensation leaves
the outer source exactly unchanged; outer deformations in (5.1) change it.
The simultaneous source/physical small descents supplied by MAIN001 are
not being used to bypass this event or these costs.

## 8. Full physical response, tails, lifts and remaining residual

For any actual inner circle A and the outer wall (5.1), the ORIGINAL complete
complex far-field difference is exactly

    R(phi)=4i sum_(n in Z) J_|n|(A)/H_|n|^(1)(A) exp(in phi)
           + integral_0^(2pi) exp[-i hat x(phi).gamma(theta)]
                              q(theta) s(theta) dtheta. (8.1)

This retains every output angle and both phases. It also applies to the
implicit exact A(t); no numerical evaluation at a false locked radius is
substituted for that statement. At t=1.60624518, eta=.05, the numerical
full-response diagnostic for the DECLARED ACTUAL unlocked circle A=a is
||R||≈26.61893623; for the separately declared actual circle A=4.5 it is
≈27.28938913. These circles are legal inside the changed wall. Neither is
claimed to be A(t) or a locked asymmetric inner wall. The output remains
large. The outer far-field norm alone is ≈28.97077926. These are finite
quadrature diagnostics of (8.1), with no enclosed full physical error.

The equation and all tails have not been redefined by the computation.
The separately declared asymmetric sample geometries also have positive
geometric margins: for 0<=t<=1.64 and |eta|<=.05,
Rmin>5.32558, Rmax<8.70559, |R_theta|<=6.71 and
|R_thetatheta|<=26.69. The same chord argument gives outer reach>.23.
With inner circle 4.5 their wall separation exceeds .82558; with the
original a it exceeds 1.49387. These facts make the sample pairs legal;
they do not lock their spectra. Their normalized outer C0/C1/C2 displacement
budgets from the base circle are 1.69/6.71/26.69.

For example, the exact outer Fourier coefficients satisfy the general
bound, for n>=0 and Rmax enclosing the wall,

    |(F_Omega)_n| <= ||q||_L1(ds) (Rmax/2)^n/n!
                     exp[Rmax^2/(4(n+1))].       (8.2)

This follows directly by integrating the plane's full Fourier-Bessel
series and bounding the J_n series term by term, using
(n+1)...(n+l)>=(n+1)^l. It is a full-tail bound once the ACTUAL source L1
norm is bounded. A bound on a finite numerical density is not a bound on
the actual source. Likewise the full discrepancy caused by a source error
is at most sqrt(2pi)||q-q_N||_L1(ds), plus any quadrature error. These missing
terms are explicitly retained; convergence of two node counts does not
set them to zero.

No full Gram residual on the large exact family was certified. The failed
shell basis cannot be used for its projection. At an exactly locked
complete kernel, f=0 and e_aug=-e_red, with the original full Gram. For an
approximate shell trial with nonzero boundary trace r, choose a legitimate
collar lift ell of r and set u=trial-ell. Then

    f=(Delta+1)u=-(Delta+1)ell,
    e_aug=partial_nu trial-partial_nu ell-q.

The reconstructed original gluing identity is

    R=-R_D,vol^infinity f+R_D,surf^infinity e_aug.

Thus the .2004 or 5.356 wall defects above generate lift/body terms; they
cannot be replaced by f=0. Under further geometry changes the full operator
transport (K_new-K_old)E_old also remains. Fixed-geometry representation
coefficient changes satisfy K_V A_V=0 and cannot improve the physical
residual. These sign and transport statements are the C001 reconstruction
of the author-only MAIN004 interface, not inherited acceptance of it.

## 9. Concrete go/no-go and scope

**GO:** a focused certificate attempt for the actual q-zero rectangle (7.1).
There is now substantial nonlinear event evidence, a concrete complete
forward equation, a paid finite legal resonant family reaching that
rectangle, and a precise uniform error tolerance. This is a different
disposition from repeatedly optimizing within the old nonvanishing
component. The first unpaid arrow is exactly the uniform actual-source
bound (7.1), including its forward inverse and parameter remainders.

**NO-GO:** no counterpair search on the fourfold symmetric rank-two family;
its symmetry exclusion persists even at an isolated source zero. No use
of the finite shell scalar roots as exact geometries. No promotion of
the eta=.05 samples to locked geometry, winding certification or near-root.
If the source event is certified, the asymmetric branch requires complete
NN isolation and a quantified three-real-control neighborhood. If instead
an NN mode reaches 1 first, reconstruct that full cluster and change the
projection dimension before further source work.

U: unresolved. B: unresolved. Certified near-root: none. Finite advance:
author-proved nonlocal mixed-doublet continuation with explicit legal
geometry; complete-rank-two status is conditional on the retained NN
sector. Diagnostics: strong but nonvalidated source-zero and winding
transition evidence; two preserved failed finite spectral/forward methods.
General N2/X2/X0/M: no new complete general result. The normal-pair lemma
is scoped to this symmetric ground-doublet family only.

No full original-problem blueprint is offered and no verifier was called.
This stage ends with a reviewable mathematical draft; it does not close
CB2D-R016 or reset its clock.

## 10. Reproducibility and evidence boundary

Run the standalone Node scripts from this results directory. No packages
or installation are required. The commands and raw returns are in
FAILURES_AND_SCOPE_002.md and the *_raw_002.log files. The C001 math module
is imported read-only; its main-program writes are guarded and not invoked.
The current read ledger records precise carried input versions. BigInt
rational inequalities are separated from double-precision discoveries.
CHECKSUMS_002.sha256 covers only this stage's artifacts; the frozen original
manifest is checked separately in PACKAGE_VALIDATION_002.json.

No new external theorem or web result is imported in this stage. The
variational, reflection, layer-jump and topological arguments used above
are expanded here. Their author status and the stated inherited C001
premises remain visible for independent reconstruction.
