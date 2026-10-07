# C3 finite-wavelength toroidal realization: complete argument and failed repairs

RH_MODE=RETHLAS_ONLY. Exposure: HISTORY_AWARE; current other-agent drafts were not read. Configured role gpt-6-astra/ultra; effective backend identity is not independently verified. This is a support-lane research artifact, not a verified blueprint of the original alternatives.

## Exact selected scope

We attempt to construct two distinct actual smooth sound-soft obstacles for the fixed original k,d and coefficient-one plane, by producing a complete second zero wall of the first physical total field. The first explicit nonrotational intersecting torus family is excluded by a previously proved contact condition. A repaired separated nonrotational family is tested with a finite-wavelength response equation and actual numerical boundary solves. Its full matching is NOT proved.

The theorem-level deductions below are exact identities or a concrete application of an explicitly carried old theorem. All finite source computations are labeled uncertified. No numerical smallness or large mismatch is promoted to an exact physical theorem.

## Normalization and transformation back

Choose an orthogonal Q with Qe3=d, and y=k Q^T x. An obstacle D_y becomes D_x=k^(-1)Q D_y. If U_y=e^(iy3)+s_y solves the normalized problem, U_x(x)=U_y(kQ^T x) solves the original problem: the plane is exactly e^(ik x dot d), still with coefficient one, the Helmholtz equation acquires factor k^2, and outgoingness is preserved. With the scattered convention e^(ikr) f(hat x)/r, f_x(hat x)=k^(-1) f_y(Q^T hat x). Thus equality, inequality, distinctness, smoothness and connectedness all transport exactly. The geometry and computations below use k=1,d=e3; they do not alter the target.

## Rejected first geometry

The full exact construction and its rejection are in GEOMETRY_REJECTION.md. In tube coordinates

T(r,theta,phi)=((R+r cos theta)cos phi,(R+r cos theta)sin phi,r sin theta),

put a=3,R=6,epsilon=pi/2,

F=3theta+epsilon cos phi,
h=a cos F/sqrt(9+a^2 epsilon^2 sin^2 phi/(R+a cos theta)^2),
r_plus/minus=a plus/minus h.

Both boundaries are analytic nonrotational whole tori and intersect along six exposed orthogonal curves. On F=pi/2,

theta(phi)=epsilon(1-cos phi)/3,
v^2=a^2 theta_phi^2+(R+a cos theta)^2,
tau=-R theta_phi/v^2.

At phi=0, tau has a simple zero with tau_s'=-R epsilon/[3(R+a)^3]. Exact reflection in the actual normal plane exchanges the two walls and normal axes, so a3-b3=0.

OLD dependency, exact statement used: phase069/SUBMITTED_STATEMENT.md, part B2. For an actual equal-data pair with an exposed orthogonal contact germ, finite twist zero order ell>=1 forces delta=a3-b3 to have exact order ell-1 and

[delta]_(ell-1)/[tau]_ell=(m+ell/2)/(n0+1)>0,

where m>=0 is integer and n0>=2 is even. The pointwise first nonflat tangential Taylor coefficient is selected using finite physical boundary order. This is not an assumption that the globally first amplitude is nonzero.

The relevant complete derivation was read in phase069/SUBMITTED_PROOF.md through the sections “Actual common jets”, “Undivided equation and zero matching”, and “Physical finite-jet repair of the scalar flat-amplitude loophole”. It uses the old phase068 undivided polynomial identity, not its nowhere-zero period conclusion. Old finite boundary-order and true-side physical foundations are carried there, not newly proved by C3. The general simple-zero rule is OLD; only this explicit nonrotational family and exact coefficient calculation are new here.

Our delta(0)=0 and tau_s'(0)!=0 violate that exact necessary condition. Hence this first concrete pair cannot have equal full physical far fields. This is a scoped author-side application, not a new independent verifier acceptance.

## Repaired finite-wave family with no contact

Take R=7 and

h(theta,phi)=0.22 cos(3theta+0.6 sin phi)+0.15 sin(2phi) sin theta,
r1(theta,phi)=2+h(theta,phi),
r2(theta,phi)=2+pi+h(theta,phi).

The obstacles are the full solid radial tubes 0<=r<rj. Since |h|<=0.37,

1.63<=r1<=2.37,
4.7715...<=r2<=5.5116...<R.

The boundaries are embedded analytic tori, and their exteriors are connected. Each is ambiently isotopic to an ordinary solid torus by a radial cross-sectional deformation supported away from the core. The core is an interior set, so tube-coordinate singularity there is not a boundary singularity. D1 is strictly contained in D2 with radial gap exactly pi; all second-wall evaluation points lie in G_D1. No continuation into D1 is used. D2's exterior is precisely the unbounded common exterior.

This is not a small-body, isolated-mode, or closing-neck limit: major radius is seven and radial separation is half the wavelength. The nonrotational h is fixed at finite amplitude. Nesting is a construction choice only, not a reduction of arbitrary original pairs.

Narrow exclusion screen: both walls are disjoint, so the old contact and rotational-contact collar statements do not apply. The family is not a sphere/translation pair. Any containing domain for D2 contains a Euclidean ball of radius at least 2+pi-0.37, centered at a core point, so the small first/second containing-ball mechanisms do not apply at k=1. Any containing slab has width at least twice this radius, exceeding pi; any cylindrical projection contains a disk with that radius. The difference-volume is far above the local small-bracket threshold. These checks do not assert that every possible known criterion has been exhausted, nor that unexcluded geometry is physically realizable.

## Exact full response equation: coefficients are not free

Let Gamma_j be the complete current boundary, Phi(x,y)=e^(i|x-y|)/(4pi|x-y|), and define on that actual surface

S_j psi(x)=integral_Gamma_j Phi(x,y)psi(y)dS_y,
D_j psi(x)=integral_Gamma_j partial_(nu_y)Phi(x,y)psi(y)dS_y,
C_j=D_j-i S_j,
A_j=gamma_ext C_j=(1/2)I+K_j-i V_j.

The entire surface and every interaction between its points occur in these operators. The physical density is determined by

A_j psi_j=-p|Gamma_j,   p=e^(iz),                    (1)

and U_j=p+C_j psi_j in the actual exterior.

Here A_j is the standard combined-field Dirichlet operator. Its invertibility is part of the usual exact exterior boundary response, not a freely selectable matrix: injectivity follows by zero exterior Dirichlet uniqueness, the layer jumps, and the interior impedance Green identity; Fredholm index zero gives surjectivity. For clarity, if A_j psi=0, C_j psi vanishes outside. Its interior trace is -psi and its interior normal derivative satisfies partial_n w=i w. The imaginary Green identity forces its boundary trace to vanish, hence psi=0. The operators are on a compact smooth whole surface. The old project outgoing inverse foundations already supply the equivalent well-posed Dirichlet response; no new claim at an interior Dirichlet eigenvalue is needed.

For the separated family define the exact second-wall residual

F(theta,phi)=U_1(T(r2(theta,phi),theta,phi))
           =p|Gamma_2 + gamma_2 C_1[-A_1^(-1)p|Gamma_1].                 (2)

Let E_2 f=C_2 A_2^(-1)f be the actual outgoing Dirichlet extension from Gamma_2. In G_D2, the function W=U_1-U_2 is outgoing, solves Helmholtz, and has whole boundary trace F. Thus

W=E_2 F,
f_1-f_2=(E_2 F)^infinity.                              (3)

This retains BOTH physical response problems. If F=0, uniqueness gives equality. Conversely equality of the full far fields gives W=0 by Rellich, hence F=0. The far field of C_j psi is explicitly

B_j psi(hat x)=1/(4pi) integral_Gamma_j
 [-i hat x dot nu_y-i] e^(-i hat x dot y) psi(y)dS_y,

so (3) reads f_1-f_2=B_2 A_2^(-1) F, with no free Green, angular, or matrix coefficient. Equation (1), separately for both j, is required before treating a coefficient as a response.

## Exact finite-wavelength radial balance

The tube-coordinate metric is

dr^2+r^2 dtheta^2+(R+r cos theta)^2 dphi^2.

Its volume density is r(R+r cos theta). Directly applying the divergence formula yields

Delta=partial_r^2+B partial_r+L_ang,

B=1/r+cos theta/(R+r cos theta),

L_ang=r^(-2)partial_theta^2
      -sin theta/[r(R+r cos theta)] partial_theta
      +(R+r cos theta)^(-2)partial_phi^2.               (4)

All angular derivatives here are at fixed r; the fact that r1 depends on theta,phi does not remove them. Fix a particular angular pair and set r0=r1(theta,phi). Along that actual exterior ray, Helmholtz gives

U_rr+U= -B U_r-L_ang U.

Variation of constants in the one-dimensional variable r gives, exactly,

U(r0+s)=U(r0)cos s+U_r(r0)sin s
 -integral_0^s sin(s-t)[B U_r+L_ang U](r0+t)dt.          (5)

There is no approximation or spectral normalization in (5). For the physical U_1, U(r0)=0, so at the proposed whole second wall s=pi,

F(theta,phi)=
 -integral_0^pi sin t [B U_r+L_ang U](r0+t)dt.           (6)

The unit-plane loading and every obstacle interaction are present through the complete actual solution U_1 from (1). A half-wave standing-profile argument that drops the right side of (6) is false as a derivation: radial propagation is driven by curvature AND all angular feedback. Equation (6) specifies the missing cancellation pointwise on the WHOLE second wall.

For a finite-source approximation with nonzero inner trace, (5) remains exact for that Helmholtz field; the comparison identity is F=-U(r0)-I_curvature-I_angular. Our computation retains that inner residual instead of treating it as zero.

## Real geometric control and its phase obstruction

For fixed D1, moving the candidate outer radial wall by a REAL displacement zeta changes F to first order by zeta q_r, with q_r=partial_r U_1 evaluated at the current second wall. Where q_r!=0 the minimizing real linear correction is

zeta_lin=-Re(F conjugate(q_r))/|q_r|^2.                 (7)

The uncancellable component has magnitude

|Im(F conjugate(q_r))|/|q_r|.                          (8)

Equations (7)-(8) are elementary projection in the two-dimensional real plane C. They do not claim that one real displacement can cancel two independent components. No hypothesis that the normal derivative is everywhere nonzero is adopted.

If both obstacles are allowed to move, let h_j be the true real normal velocities and q_j=partial_(nu_j)U_j. The outgoing shape derivative solves the full current boundary problem with trace -h_j q_j, so the coupled first variation of f1-f2 is

-B_1 A_1^(-1)(h_1 q_1)+B_2 A_2^(-1)(h_2 q_2).         (9)

This is the old physical response mechanism applied at these actual finite geometries. It is recorded to expose the unresolved real-control equation, not counted as a new theorem or an established range estimate.

The executable smooth repair avoids clipping and division by a possibly zero q_r. Starting at b(theta,phi)=r2, define

r^(0)=b,
r^(j+1)=b+1.4 tanh((r^(j)-b
 -Re(U_1 conjugate(U_1,r))/(|U_1,r|^2+0.01))/1.4).       (10)

In computation U_1 is the saved MFS field. Every resulting radius is a smooth periodic function because the denominator is strictly positive. The exact bounds |r^(j)-b|<1.4 give radial clearance >pi-1.4 from D1 and upper radius <2+pi+0.37+1.4<7. Thus the candidate whole walls remain embedded smooth tori with connected exteriors. The rule does not merely propose grid points. It does not prove convergence or physical matching.

The earlier clipped one-step diagnostic is preserved in the original output; clipping alone need not preserve smoothness, so it is NOT presented as an admissible endpoint. Equation (10) was subsequently executed as the repair.

## Actual computation and scope of its evidence

The authorized Python interpreter had no numpy, scipy, sympy or mpmath. The saved scripts use its standard library only; no software was installed.

For each actual discrete obstacle, source points are strictly inside that same solid tube, at radial factor eta of its own boundary radius. With x_i on the whole collocation boundary and y_l the interior sources, all coefficients are determined by the FULL dense system

sum_l Phi(x_i,y_l)c_l=-exp(i z_i),                     (11)

solved by complex Gaussian elimination with partial pivoting. No diagonal, independent-mode, small-body, free-charge or prescribed-response replacement is used. The resulting field p+sum c_l Phi(x,y_l) satisfies Helmholtz throughout the actual exterior and exact outgoingness; its boundary is only approximately zero. Both baseline obstacles are solved independently. Off-grid whole-wall samples and increasingly fine source grids test that error.

The far field of the finite-source scattered field is evaluated at all quadrature directions as

f_MFS(hat x)=1/(4pi)sum_l c_l exp(-i hat x dot y_l).

The sphere norm uses midpoint quadrature in mu=cos(theta_observation),phi, with factor 4pi. These finite quadratures and boundary samples are NOT interval certificates or proofs of continuum error bounds.

Saved N=240, N=800 (two source depths), N=1344 and N=2048 responses show a stable order-one candidate-wall defect while own-wall errors decrease. The N=2048 response completed: inner/outer own-wall RMS errors are .00140534/.000695935, whereas the second-wall sampled RMS is1.02445563 and the far-field norm diagnostic is28.5671505. These remain uncertified. Complete source coordinates and complex charges for the refined solves are retained in separate state JSON.

The exact balance (5) is checked using analytic first and second Cartesian derivatives of every source term, not finite differences. L_ang U is evaluated through the exact Helmholtz identity -U-U_rr-BU_r. Simpson grids 128 and 256 verify the integral bookkeeping; this tests the formula for the finite-source field, not its physical error. At theta=0,phi=0.37 in the N=1344 run, the angular integral is approximately -1.81546+0.09456i and the curvature integral 0.37489-0.02496i; their retained sum explains the large second trace 1.43631-0.06770i. The small identity residual is not a small wall residual.

Six smooth repairs (10) reduced sampled trace RMS from about 1.02439 to about 0.61744, while the final maximum remained about 1.58638. The noncancelled phase component remained order one on parts of the wall. This is a failed attempt to close the entire wall, not a proof that all real joint corrections fail.

An additional actual outer boundary solve on the six-times-repaired geometry is executed separately, so the change in outer scattered field is not inferred from a fixed-field trace alone. Its own validation determines whether its far-field diagnostic is usable. See repaired_response_20x40.json; no claimed exact equality follows in either event.

## Dependency and exposure audit

Read first: original problem, phase075 COMMON_INPUT, local direct-proving/construct-counterexamples/search-math-results skills, reference assignment. INITIAL_JUDGMENT.md was saved and native memory initialized before the staged B historical documents. Later read: root optional note; all three designated B documents; phase074 permitted family screen; exact phase068,069,070 statements. Relevant carrying proof sections were read as recorded above; truncated output is not falsely called a complete read.

The local phase069 contact theorem is an old dependency. No old verifier verdict is a premise. No peer's current C081 draft was read. No descendant, model launch, verifier call, Git/Goal/service mutation or other workspace read was performed.

Actual arXiv theorem searches returned no directly applicable physical theorem; raw results are saved. Primary web search found the Serranho numerical reconstruction paper, but the allowed PDF download failed with an EOF transport error. Its unread proof is NOT used. The mathematical derivations (2)-(8) and (10) above are direct, while standard physical response foundations are explicitly identified.

## First unmet physical condition and terminal effect

One first open arrow remains for this construction:

There is no proved real admissible joint deformation of the two full finite-wave walls that makes the complete complex residual (2) identically zero, with the actual response (1) on both walls and certified continuum control.

The fixed-inner half-wave attempt and its six smooth repairs did not find such a wall. The exact intersecting candidate was excluded earlier. Neither statement excludes arbitrary smooth physical pairs or constructs an original admissible equal-far-field counterpair.

No complete proof of original alternative A or B has been assembled, and no verification request is authorized from this support lane. The original target remains UNRESOLVED.

## Reproducibility

Use only the installed interpreter identified in REPRO.md. Run finite_wave_diagnostic.py for the saved parameter grids, radial_balance.py against saved states, smooth_wall_repair.py against those same states, and repaired_response.py for the independent changed-outer response. Scripts, raw JSON, failed coarse runs, source states and the exact geometric rejection are retained in tasks/C3. No packages or network are needed for these computations.
