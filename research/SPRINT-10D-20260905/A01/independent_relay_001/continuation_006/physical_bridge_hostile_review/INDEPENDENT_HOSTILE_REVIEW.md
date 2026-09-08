# Independent audit of the complete physical current bridge tests A–C

Date: 2026-09-09. Reviewer: finite_span_attack, Astra/ultra.
Status: complete independent mathematical review; no native verifier
was called by this reviewer. No prior PASS is a premise of this review.

**Finding:** no substantive mathematical gap was found in the attached
statement and complete blueprint at the hashes below. This finding is
an independent audit, not a native-verifier verdict and not a proof of
the unrestricted original inverse-obstacle Goal. All three assertions
are carefully scoped: A is conditional on a bounded nonzero component;
B and C concern actual single-obstacle physical fields, not a distinct
equal-far-field pair.

## 1. Exact input and reading boundary

The actual input directory was

    independent_relay_001/.runtime/generation/results/relay001/main/
        continuation_006/bridge_tests_v2/

The files were copied byte-for-byte into this review directory before
the review, with no modification of the source files:

- `statement.source.md`: SHA-256
  `79aa0d30a28dbfd11acfa22b10ad4e4b525431f8659da6cbaf21f0b8b82fd653`.
- `blueprint.source.md`: SHA-256
  `89d1934e5f0660ff421a7b972b2092160942febc0f7f123bd9d6a3fe6ec664d2`.

The complete statement and blueprint were read. The initial full-file
tool output truncated its middle; lines 163–365 and 401–456 were then
read explicitly, including every phase-form, cup-geometry and static
single-layer argument. The low-frequency perturbation, far estimate,
positivity, phase patching and scaling proofs were read in full.
Line references below refer to this immutable blueprint snapshot.

The physical class is exactly three real dimensions, fixed positive
wavenumber, one coefficient-one plane, bounded one-sided smooth
obstacles with connected individual exterior, and the complete
outgoing sound-soft total field. Smooth physical boundary regularity,
existence and uniqueness of that exterior Dirichlet solution are
explicit foundational premises of the problem. The review does not
replace them with a finite-source or finite-mode ansatz.

## 2. Part A: component geometry and the cutoff estimates

The arguments at lines 18–85 use only properties of a fixed physical
obstacle. Choose a large ball containing D and with |u^s|<1/2 outside.
Since the incident modulus equals one, the entire far region belongs
to a single nonzero component. Any bounded nonzero component Omega
therefore has compact closure in that ball.

Every boundary point of Omega in G_D is a zero of U: otherwise a
small connected nonzero ball meeting Omega would belong to the same
component. The remaining boundary points lie on the material boundary
and have zero trace. They cannot lie inside the open material D.
The smooth exterior trace and finitely many compact boundary charts
give a bound for |grad U| on the relevant bounded exterior set. No
uniform bound across different obstacles or components is claimed.

Thus rho=|U| is positive and smooth on Omega, continuous with value
zero at its entire boundary, and |grad rho|<=|grad U|. The cutoff
chi_epsilon=chi(rho/epsilon) has compact support inside Omega. Its
transition error is controlled by

    integral_{epsilon<rho<2epsilon} |grad U|^2 -> 0.        (2.1)

This follows from dominated convergence on Omega, since every point
there has strictly positive rho. No regularity of the nodal boundary,
finite component count, or capacity claim about critical zeros is
needed.

Here is the explicit H_0^1 approximation implicit in lines 169–191.
For z=rho f(q_0), with f smooth periodic and beta_0=beta/m,

    |z|<=C rho,
    |grad z|<=C(|grad rho|+rho|beta_0|)<=C_m |grad U|.

Hence z is H^1 on Omega. The functions z chi_epsilon are smooth
with compact support. The term (1-chi_epsilon)grad z tends to zero
in L^2 by dominated convergence, while

    integral |z grad chi_epsilon|^2
        <=C integral_{epsilon<rho<2epsilon}|grad U|^2 ->0.

The L^2 approximation is immediate from |z|<=C rho on a bounded
domain. Therefore z belongs to H_0^1(Omega), even when the nodal
boundary is highly singular. The same argument covers rho itself.
This supplies the precise derivative estimate behind the packet's
compressed H_0^1 statement; it requires no additional hypothesis.

## 3. Part A: no unbounded-lift loophole and the rooted phase

The lift test with arctan(theta) at lines 48–71 is valid even if a
global real lift theta is unbounded near the zero boundary. A continuous
lift is smooth locally because it differs from a local smooth argument
by a locally constant multiple of 2pi. Testing div j=0 with
arctan(theta)chi_epsilon gives

    integral chi_epsilon rho^2 |grad theta|^2/(1+theta^2)
       =-integral arctan(theta) j dot grad chi_epsilon.

The right side tends to zero by (2.1), using
|j|<=rho|grad U| and rho/epsilon<=2 on the transition set. Fatou is
legitimate on the nonnegative left side and does not presume that
the uncut expression is integrable. It forces grad theta=0.

A constant phase on a nonempty open set is impossible for the actual
coefficient-one plane field. The real and imaginary parts are linearly
independent by analytic continuation in connected G_D and evaluation
on x=r d along sequences with plane phases zero and pi/2, where the
scattered part tends to zero. Thus a bounded Omega has a nonzero
phase period.

All loop periods of beta are multiples of 2pi, by continuation of
local arguments along the loop. They form a subgroup of Z: loops
can be moved to one base point along connecting paths, whose outgoing
and return integrals cancel, and then concatenated or reversed.
Every nonzero subgroup has the form mZ for a unique positive integer
m. A positive generator is realized by a loop, because finite
concatenations realize the required integer combinations.

Consequently

    q_0(x)=q_0(x_0) exp((i/m) integral_{x_0}^x beta),
    q_0(x_0)^m=q(x_0),                                    (3.1)

is well-defined independent of path. It is smooth, q_0^m=q, and its
phase differential is beta/m. There is no hidden assumption that
Omega is simply connected, or that q itself has a real lift. The
existence of a circle-valued root is exactly what the period subgroup
permits; a real-valued lift is what the previous argument excludes.

## 4. Part A: uniform pushforward, full form and exact indices

Put A_0=rho^2|beta_0|^2. The pointwise estimate
A_0<=|grad U|^2/m^2 shows finite energy. It is positive, since its
vanishing would give constant phase throughout connected Omega.

For periodic smooth F, testing j=m rho^2 beta_0 against
F(q_0)chi_epsilon and passing to the limit gives

    integral A_0 F'(q_0)=0.                               (4.1)

The cutoff estimate is again (2.1); the remaining integrand is
dominated by a constant times |grad U|^2. Every smooth zero-mean
periodic g is a periodic derivative, so (4.1) proves exactly

    integral A_0 g(q_0)=E_0/(2pi) integral_0^(2pi)g(t)dt.

No extra mixing, ergodicity or equidistribution premise is used.
The term “uniform pushforward” refers to this finite weighted
measure, not unweighted volume measure.

The local modulus equation is

    -Delta rho=(k^2-m^2|beta_0|^2)rho.

Multiplication by rho f(q_0)^2 chi_epsilon yields, after removal of
the cutoff,

    integral [f^2|grad rho|^2
       +2rho f f' grad rho dot beta_0
       +(m^2|beta_0|^2-k^2)rho^2f^2]=0.

The cross term is integrable because rho|beta_0|<=|grad U|/m.
The differentiated-cutoff term contains rho/epsilon only on the
transition set and is bounded by (2.1). Subtraction from the exact
gradient-square expansion gives the asserted identity

    Q[rho f(q_0)]
       =E_0/(2pi) integral [(f')^2-m^2f^2].                (4.2)

Polarization supplies the mixed form. Uniform positive pushforward
applied to f^2 proves injectivity of f -> rho f(q_0).

The Fourier-index argument at lines 358–364 is complete. The real
constant mode and the two modes of every degree 1 through m-1 give
negative index 2m-1; the two degree-m modes give precisely the radical;
higher modes are positive. For an arbitrary nonpositive subspace,
projection to modes 0 through m is injective, since a nonzero vector
in its kernel would have strictly positive energy. This proves the
maximal nonpositive dimension 2m+1 without assuming finite-dimensional
support of the tested functions. The analogous projection to degrees
below m proves the negative-index upper bound. These are indices of
the form *restricted to this trial space*, as the statement correctly
says, not a classification of the full Dirichlet form on Omega.

The unrooted formula is the same calculation with phase differential
beta and energy E; its Fourier coefficient is n^2-1 regardless of
the original period multiplicity. Hence its indices are correctly
1,2,3. There is no inconsistent use of m between the two formulas.

## 5. Part B: exact smooth cup and connected exterior

All relevant geometric inequalities were checked directly against
lines 247–293. The smooth denominator of eta never vanishes: both
summands zero would require s>=4 and s<=1. Therefore eta is smooth,
equals one for s<=1, equals zero for s>=4, and lies in [0,1].
Dependence on r^2 ensures smoothness at the axis.

For r<=2,

    h(r)+B(r)=2B(r)-6eta(r^2)>=2sqrt(12)-6>0.               (5.1)

Thus the upper graph does not touch the lower sphere. At r=2, eta
and all its derivatives vanish on the outer side and match smoothly;
for r>=2 the obstacle is exactly the original radius-four ball.
The coordinate singularity of sqrt(16-r^2) at r=4 is therefore only
the usual graph singularity of an unchanged smooth sphere. This
establishes a compact embedded one-sided smooth boundary, rather
than merely a piecewise smooth cup with a rim edge.

Every fluid point inside the original ball is above the modified
upper graph. Its upward vertical ray stays in the fluid and exits
the ball. The outside of the ball is connected; hence the whole
individual exterior is connected. No convexity or simple-connectivity
condition is inserted.

The side r=2, -3<=z<=1 lies strictly in material since

    -sqrt(12)<-3<=z<=1<sqrt(12)=h(2).

The bottom z=-3, r<=2 lies strictly in material since

    -B(r)<=-sqrt(12)<-3<sqrt(12)-6<=h(r).

Both are compact, so each has a neighborhood in material. Finally
for r<1, eta=1 and h=B-6<=-2. Thus r<1, 0<z<1 is an actual open
fluid region connected to infinity through the mouth.

These strict bounds validate every side/bottom assertion used by
the flux proof; no assertion of zero field inside the fluid has
been substituted for material support.

## 6. Part B: exact aperture flux and two signs for every k

For the actual physical solution, j=Im(bar U grad U) is smooth on
the exterior side and zero on the entire material boundary because
U=0 there. Its zero extension J is continuous and distributionally
divergence-free on R^3. Integration by parts uses compactly supported
test functions, so no boundary term at infinity enters.

The cylinder r<2,-3<z<t has material side and bottom. Mollifying J
gives smooth divergence-free fields, whose ordinary flux identities
pass to the boundary of this fixed cylinder by uniform convergence.
It follows that

    integral_{r<2,z=t} J_z=0                               (6.1)

for every t in (-3,1), including top disks tangent to or crossing
the material boundary. No surface-transversality hypothesis is
required at the top disk.

If j_z were nonnegative throughout one open mouth slab, then J_z
would be nonnegative on every complete disk in that slab. Equation
(6.1) and continuity would force it to vanish there. In particular
j_z would vanish on the nonempty open fluid subcylinder r<1.
Analytic continuation in connected G_D would force j_z identically
zero, contrary to j_z=k+O(1/r) at infinity. The same argument with
the opposite sign supplies a positive point. Thus both strict signs
occur in every stated slab, for every positive k.

The proof asserts sign-changing points in every open slab, not
necessarily both signs on each individual slice; this distinction
is correctly maintained. The geometry is independent of k, and
rotation keeps the same one coefficient-one incident plane after
transforming d. This is an exact physical one-obstacle countertest
to a sign implication, with no approximation or additional incidence.

## 7. Part C: the static single-layer inverse is actually proved

The argument at lines 415–454 is specific to three dimensions,
where the homogeneous Sobolev embedding gives Hdot^1 subset L^6.
For a fixed compact smooth Gamma, the local H^1 estimate plus the
trace/right-inverse theorem gives a bounded trace map from Hdot^1
onto H^{1/2}(Gamma), with a compactly supported right inverse.
The flat multiplier exp(-|t|sqrt(1+|xi|^2)) is indeed an H^1 right
inverse, including across t=0, and the stated finite-chart patching
preserves the norms. Disconnected boundaries or handles do not
change this argument.

For sigma in H^{-1/2}, the variational solution W_sigma satisfies

    ||sigma||_{H^{-1/2}}<=C_E||grad W_sigma||_2,
    <sigma,bar(V sigma)>=||grad W_sigma||_2^2,
    V sigma=trace W_sigma.                                (7.1)

The first inequality follows by testing with the trace right inverse
of arbitrary boundary data and taking the dual norm. Polarization
of the energy identifies the form on density space; Lax–Milgram
therefore yields onto as well as one-to-one invertibility of V.
This is not merely the assertion that a positive operator has dense
range: the quantitative coercivity in (7.1) is the decisive step.

For smooth sigma the Newton single layer is bounded near Gamma and
O(1/r) at infinity, hence belongs to L^6. Its distributional Laplacian
equals that of W_sigma. Their difference is entire harmonic and L^6;
the mean-value/Hölder bound tends to zero as the averaging radius
increases. Thus they agree. Smooth-density approximation identifies
the general duality potential off Gamma and its trace. This closes
the possible gap between the energy-constructed operator and the
actual single layer without using an unproved jump formula.

## 8. Part C: negative-Sobolev perturbation and trace consistency

For the kernel difference, the exact integral Taylor remainder gives

    K_kappa=Phi_kappa-Phi_0=i kappa/(4pi)+R_kappa,
    |R_kappa|<=C kappa^2 r,
    |D R_kappa|<=C kappa^2,
    |D^2 R_kappa|<=C kappa^2/r.                            (8.1)

These estimates are used only on fixed bounded neighborhoods of
Gamma. The last estimate is locally integrable on a two-dimensional
smooth surface. Surface differentiation introduces curvature terms
in lower derivatives, which retain these bounds. There is no hidden
delta measure at the diagonal: the first derivatives are bounded
and the boundary terms around a deleted radius-epsilon disk vanish
with its boundary length. Thus the indicated second derivatives
are the weak kernel derivatives as well.

The decomposition sigma=f_0+div_Gamma F with L^2 norms controlled by
||sigma||_{H^{-1}} follows from (I-Delta_Gamma)v=sigma, f_0=v and
F=-grad_Gamma v. After integration by parts in y, one x derivative
of the output involves at most one x and one y derivative of K.
The surface Schur test for 1/r therefore gives exactly

    ||(V_kappa-V_0)sigma||_{H^1(Gamma)}
       <=C kappa||sigma||_{H^{-1}(Gamma)}.

The embeddings H^{-1/2} into H^{-1}, and H^1 into H^{1/2}, have the
directions needed for the claimed operator norm. This avoids the
incorrect inference that a mere sup norm bound on the kernel would
suffice on negative Sobolev densities.

For the off-surface potential, the same differentiated kernels are
bounded from surface L^2 into volume L^2 by the two-space Schur test.
Uniform surface integrability of 1/|x-y| holds also when x approaches
Gamma from either side, and the volume integral at fixed y is finite.
Hence the remainder maps H^{-1} densities into local H^1 volume
potentials. Approximate by smooth densities to identify this volume
trace with the separately controlled surface operator. This proves
the trace consistency required to call V_kappa a layer trace.

The Neumann series then gives a fixed small-frequency interval with
uniform inverse norm. No interior Helmholtz eigenvalue or topological
obstruction is omitted: invertibility on that interval follows from
the quantitative perturbation of the static isomorphism itself.

## 9. Part C: uniform far estimate, not a global low-frequency Taylor series

The incident boundary data have uniformly bounded H^{1/2} norm for
0<=kappa<=1 and all unit d, since their surface H^1 norms do. Thus

    sigma_kappa,d=-V_kappa^{-1}(p_kappa,d|Gamma)

is uniformly bounded in H^{-1/2}. Its outgoing potential has exactly
the required negative incident trace. Smooth boundary regularity and
exterior uniqueness identify it with the actual scattered field.
Pairing the differentiated outgoing far expansion with this fixed
Sobolev density proves radiation; the constants for that expansion
need only be fixed at each kappa>0.

The uniform magnitude estimate is obtained independently: for
|x|>=2R_D+1, the kernel and its first y derivatives are O(1/|x|),
uniformly for 0<=kappa<=1. Its H^{1/2}(Gamma) norm is bounded by the
surface H^1 norm, and duality yields

    |u_kappa,d^s(x)|<=C_far/|x|.                           (9.1)

This holds on the entire unbounded far region. The proof never
assumes kappa|x| small there and never applies a fixed-compact-set
Taylor expansion at arbitrarily large |x|. That is the essential
uniformity needed for global, rather than compact-set, nonvanishing.

## 10. Part C: positivity, possible disconnected truncations and the phase patch

Choose fixed R>2R_D+1 with C_far/R<1/4 and L=R+1. Then choose kappa
so small that kappa L<1/4 and the layer inverse is valid. The far
estimate gives |U|>3/4 for |x|>=R. On |x|=L,

    Re U>=cos(kappa x dot d)-|u^s|
          >=1-1/32-1/4=23/32>0.                          (10.1)

Inside B_L\bar D, v=Re U has zero material trace. Its negative part
has zero trace on the entire boundary and belongs to H_0^1. Testing
the weak Helmholtz equation and extending that test by zero into the
cube (-L,L)^3 gives

    ||grad v_-||_2^2=kappa^2||v_-||_2^2,
    ||v_-||_2^2<=4L^2||grad v_-||_2^2.

The chosen kappa makes the only possible negative part zero. The
argument does not improperly use a maximum principle for Delta+kappa^2
without a spectral condition. After v>=0 is proved, Delta v=-kappa^2v
<=0, so the ordinary strong minimum principle applies to v.

Even if one worried about connectivity of the truncated domain,
an interior zero would force v to vanish on a nonempty open component;
analytic continuation in the assumed connected full exterior would
then contradict (10.1). Thus no extra connected-truncation hypothesis
is needed. One obtains Re U>0 throughout G_D intersect B_L.

The inner principal phase is consequently smooth. In the outer region,

    w=exp(-i kappa x dot d)u^s,  |w|<1/4,
    theta_out=kappa x dot d+Arg(1+w).

This is a genuine smooth real phase there even though kappa x dot d
is unbounded. On the overlap R<|x|<L,

    |theta_out|<1/4+atan(1/3)<7/12<pi/2.

Both phases therefore lie in the same principal interval and have
the same exponential; they agree exactly, not only modulo an
unknown locally constant 2pi multiple. The two open sets cover all
of G_D. This proves the smooth global real lift without assuming
simple connectivity or vanishing periods in advance.

Every constant is allowed to depend on the fixed geometry D; the
construction of R,L and the final threshold is uniform in direction.
No uniform threshold over all smooth obstacles is asserted.

## 11. Exact return to the prescribed frequency and scope

With the cup fixed, choose any 0<kappa<kappa_*(D_cup), set a=kappa/k,
and choose R_d e_3=d. For x=a R_d y,

    exp(i kappa y_3)=exp(ik x dot d),
    Delta_x=a^(-2)Delta_y,
    j_x=a^(-1)R_d j_y.

The whole material boundary and the outgoing condition transform
exactly. The coefficient of the incident plane remains one. The
outgoing 1/r amplitude rescales by a, which is correct and does
not change radiation. Individual exterior connectedness and the
one-sided smooth boundary are invariant under this positive dilation
and rotation. Nonvanishing and the real global phase transfer by
composition; the strict current signs transfer by the positive
factor a^(-1).

The corresponding nonzero set is exactly the connected unbounded
exterior. Hence it has no bounded component and all phase periods
vanish. These examples rigorously refute the intermediate converses
“backflow forces a zero,” “backflow forces a bounded nonzero component,”
and “backflow forces a nonzero phase period.” They do not refute the
original inverse uniqueness statement and provide no equal-data
second obstacle.

The included circulation dependency never extends equal-field
continuation through a bounded common-exterior pocket: its matching
argument is restricted to the unbounded component. That distinction
remains intact in this packet.

## 12. Review result and verification boundary

No additional geometric, topological, finite-mode, finite-cell, analytic-
boundary or multiple-incidence assumption was found in the carrying
arguments. The critical Sobolev, cutoff and uniformity steps close
with the estimates explicitly recorded above. No counterexample to
A, B or C was found.

This is an independent hostile mathematical review of one frozen
candidate. The controller's already-running fresh native check is
separate; no outcome from it was read or used here. Standard
foundational functional analysis and the physical exterior solution
properties are exactly the explicit premises already listed in the
packet. No new literature theorem, numerical calculation, native
request, recursive worker, installation, publication or B action was
performed by this reviewer.
