# max — continuation round 2 — finalization pending verifier

The original assignment C_W was already settled by the previous round's
accepted fact 20f9e688b3a33c06. This round recovered that state and did not
repeat the old proof or claim a second refutation. TASK.md still described
the initial assignment; its statements that the native graph was empty and
no report existed were historical. The previous report was read in full.

## New result awaiting the canonical verdict

For each preassigned k>0, incident direction d, and fixed S>0, the new candidate
constructs actual strictly nested smooth positive-curvature convex obstacles
D_L,Omega_L for every sufficiently large L, using the same coefficient-one
plane wave. All complete zero-weight phase matrices agree exactly. There is
a constant c>0 such that, for every unit spatial direction a and every real
0<tau<=S/L,

P_Omega_L(tau,a)-P_D_L(tau,a) >= c k^2 L^2 tau I_2.

Consequently every first pressure-moment matrix is strictly positive. The
result is uniform down to tau=0 after division by tau; it is not a finite
sample of weights, directions or phases. The reference bodies and constants
may depend on S. It does not cover S growing with L and makes no claim about
equality or inequality of the complete far fields.

Pending candidate: GM 1ad7a686cf85a573, local proof
workers/max/drafts/W5_positive_pressure_band.md. Native predecessor is
f6548348a72fbee7. Full-current references are the same inspected
ER06/ER09/DGS07 texts used in the prior round. The verifier verdict and fact
identifier must be inserted before this becomes the completed report.

## New mathematical mechanism

The outer model is an explicit support-function deformation of the unit disk:

H_r(theta)=1+r h(theta),
h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
0<=r<=1/1000.

It has positive curvature and contains the disk with a strict support gap.
Its complete geometric drag is exactly 4/3, lateral force zero, and front
radius one for every r. Unlike the previous negative-pressure construction,
this family has positive geometric pressure difference at every positive
weight and every direction. This is proved analytically, by differentiating
the radial Laplace force and integrating by parts to obtain an integral of a
positive spatial tensor T. With C=cos(theta),

det T=C^6 Q(C^2)/14400,
Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5.

Its exact degree-five Bernstein coefficients are
800,8000,2769/10,108051/10,94632/5,18676, all positive. The proof contains the
full tensor, vector primitive and polynomial identities. Thus no quadrature
or symbolic solver is a premise of the sign argument.

To transfer a fixed compact weight interval to physical sources, the inner
circle is perturbed by
rho_-=1+delta[sin(2theta)-(7/2)sin(4theta)]. Delta is chosen positive and small
depending on S. The geometric positive quotient gap persists on [0,S] times
the full direction circle. As in the earlier construction, only relative
scale and the two rotations vary; the two reference shapes stay fixed. The
limit map for force-x, force-y and backscatter modulus has Jacobian

[[4/3,0,0],[0,4epsilon,0],[1,0,12delta]],
determinant 64epsilon delta>0.

Uniform physical asymptotics and a local inverse plus Brouwer fixed point
solve these observables exactly. A bounded longitudinal translation aligns
complex backscatter, and f6548348a72fbee7 supplies the exact full zero phase
rows. The new transfer step is uniform C1 convergence in sigma=L tau.
Exact equality at sigma=0 then makes division by sigma legitimate uniformly
through zero. Scalar limiting phase matrices make the bounded phase
translation harmless in both the pressure and its weight derivative.

## Remaining arrow and route assessment

The statement does not refute the universal separator S_W: a witness weight
could satisfy L tau->infinity. It does rule out a separator guaranteed in a
fixed bounded rescaled interval for all the constructed pairs, and rules out
a universal nonpositive first-moment assertion. It does not prove that any
one actual pair passes every weight.

The first uncontrolled regime is the simultaneous large-scale and large
rescaled-weight limit, including glancing and shadow source terms and the
smallest phase-matrix eigenvalue. The original support argument can be
uniformized over spatial directions for each fixed actual pair, but no
L-uniform cutoff was proved. Author-only details are kept in
workers/max/drafts/W4_uniform_endpoint_notes.md and are not separate facts.

A concrete logical failure is recorded: sigma(1-sigma/L)(1-sigma/(2L)) is
positive on every fixed compact positive interval for large L and positive
again after 2L, while remaining negative between L and 2L. It is not a
physical example; it prevents an invalid interchange of quantifiers.

**Current route worth continuing: uncertain.** No further fixed-S or
first-moment construction is needed once this candidate is accepted. A
substantive next step must control the joint weight/scale regime or find an
independent full-source restriction. The original fixed-single-wave
uniqueness theorem remains open. No equal-data physical counterexample
construction or far-field discrepancy optimization was opened.

## Shared evidence and reproducibility

- Plan W4: GM 18444bad99fe8679.
- Plan W5: GM 9389553c6401dbbe.
- Complete submitted proof: GM 1ad7a686cf85a573.
- Precise unresolved arrow: GM 3fef841bf8fc0430.
- Pending-verification/status finding: GM 9d13cdf3b2515871.
- Exploratory script: computation/max_w5_pressure_variation.py.
- Exploratory output: computation/max_w5_pressure_variation.json.
- Private reasoning and events were appended in local_memory/.

The only computation used pharos compute in the default tier. The first run
finished its calculation but failed to write because the wrapper's cwd was
computation rather than the project root; the path was repaired to use the
script location and the second run exited zero. The finite quadrature had no
negative samples but is not a certificate. The symbolic tensor expansion was
replaced by the exact written Bernstein proof.

No helper agents were spawned. The updated 12:02UTC expansion guidance was
read: six research roles and eight total models supersede the old 2/4 budget.
The single-verifier rule remains, and this round used only max's authorized
slot. GM 0ff64aca6389e22d says main has prepared the successor S_W task and
awaits a completed report before assignment. Finish this round at the
verification boundary so main can read the actual result and reassign.
