# Nonlocal real C4 resonance support at the candidate source-event scale

2026-10-21, original R016 window. COORDINATOR AUTHOR_RESEARCH, not independently reviewed. This is a real nonlinear variational construction, not a claim that the full kernel is exactly two at the candidate event. The distinction at the end is essential. No original-source zero or same-data pair is asserted.

Normalize the fixed k,d by a rigid rotation and lengths 1/k, keeping p=exp(i x1) with coefficient one. Let b=j_(1,2), and, for 0<=t<=41/25, set

\[
 R_t(\theta)=b-t\cos4\theta,\quad
 \Omega_t=\{r<R_t(\theta)\},\quad D_a=\{r<a\},\quad 0<a<b-t.
\]

Both walls are C-infinity Jordan curves, the outer radius is positive, and D_a is strictly inside Omega_t. This family has exactly the original outer source q_Omega_t, independent of a. C002's candidate outer-source event near t=1.60394 lies in this parameter range, but its numerical location is not a premise of the argument.

## A complete mixed variational eigenproblem, not a finite spectral fit

On W_(a,t)={a<r<R_t(theta), 0<theta<pi/2}, impose Dirichlet on both curved walls and theta=0, and Neumann on theta=pi/2. Let lambda_DN(a,t) be the lowest eigenvalue of this full quadratic form. It is simple with a strictly positive interior eigenfunction. Odd reflection across theta=0 and even reflection across theta=pi/2 extend it to a real Dirichlet eigenfunction of the whole annulus. A rotation by pi/2 gives another eigenfunction with the opposite pair of axial parities. They are linearly independent. Thus if lambda_DN=1, the COMPLETE real annular kernel contains these two modes. No complementary mode has been thrown away in defining lambda_DN.

For fixed t, lambda_DN is continuous and strictly increases with a. One can embed all form domains by zero extension across the inner disk into a fixed larger quarter domain. Variational monotonicity follows. Strictness follows either from unique continuation if equality held in domain monotonicity, or from the positive inner-boundary Hadamard integral of the ground mode. The radial Dirichlet boundary is moved by a real material displacement.

As a tends to zero, the quarter domain contains the quarter disk of radius b-t. Its DN ground trial is the angular sin(theta) mode with radial first J1 zero. Cutting this trial off near r=0 changes its energy and norm by a quantity tending to zero, because that trial is O(r). Consequently

\[
 \lim_{a\downarrow0}\lambda_{DN}(a,t)
 \le j_{1,1}^2/(b-t)^2<1,
\]

using j_(1,1)<4 and b-t>7-41/25=134/25>4.

As a increases to b-t, the two axial boundary segments shrink to points. The decreasing form spaces converge to the all-Dirichlet lobe

\[
 L_t=\{b-t<r<b-t\cos4\theta,\ 0<\theta<\pi/2\}.
\]

For t>0 it is a connected cusp-ended lobe. A possible Neumann condition on an endpoint has no H1 capacity in two dimensions: logarithmic cutoffs remove that point with vanishing energy, first for bounded form functions and then by truncation. Zero extension and monotone form convergence therefore give the all-Dirichlet limiting ground eigenvalue, not a residual Neumann-side mode. Compactness inside a fixed bounded domain gives convergence of the variational eigenvalues.

Its exact area is

\[
 |L_t|=\frac\pi2 bt-\frac\pi8t^2.
\]

The planar area bound lambda_1(L)>=pi j_(0,1)^2/|L| applies also to this lobe. The needed Rayleigh-quotient proof is the usual coarea/symmetrization argument: for compactly supported smooth trial u, Cauchy--Schwarz on each regular level and the planar isoperimetric inequality make symmetric decreasing rearrangement preserve integral |u|^2 while not increasing integral |grad u|^2. Taking infima gives the disk comparison; density extends it to H0^1 of the cusp lobe. The positive radial disk ground is J0 with first zero j_(0,1). This is a standard variational tool, not a new estimate for the original source.

The elementary exact scalar bounds are

\[
 b<351/50,\quad j_{0,1}>12/5,\quad
 |L_t|/\pi<27101/5000<144/25.
\]

The last upper bound uses that bt/2-t^2/8 increases throughout 0<=t<=41/25. The accompanying rational script checks a lower odd partial sum of J1(351/50), with the decreasing alternating tail, and the J0(12/5) lower sum through index five. The already reconstructed J1 positivity on (0,3] makes J0 strictly decreasing up to 12/5, so this sign puts its first zero beyond 12/5. J1(7)<0, the known first-zero bracket and zero spacing >pi identify b as the second root below 351/50. Hence

\[
 \lim_{a\uparrow b-t}\lambda_{DN}(a,t)
 \ge\lambda_1(L_t)>28800/27101>1.
\]

For t=0 the shrinking circular radial width instead makes the eigenvalue diverge, by one-dimensional radial Poincare. Thus the intermediate value theorem gives, for EVERY t in the displayed nonlocal interval, a unique real radius a_*(t) strictly between zero and b-t with lambda_DN=1. At t=0 it is j_(1,1), since b is the consecutive second J1 root and the DN angular ground is m=1.

Ground-state simplicity and the nonzero inner-radius derivative give a locally smooth (indeed analytic for these finite analytic geometry parameters) radius a_*(t). Such local solutions patch by uniqueness. On any compact parameter subinterval, continuity gives strictly positive inner radius and strictly positive wall separation. This is qualitative but genuine geometry protection, not a rounded numerical eigenvalue. No decimal value of a_* is certified here.

## What this does and does not pay

It pays a real separated C-infinity annulus with at least two exactly resonant real modes at every outer geometry in the candidate-event range. The SAME original outer q is unaffected by the inner radius choice. It is therefore more than a local IFT neighborhood of the circle or an adjustment of representation coefficients.

It DOES NOT prove that no other representation or higher mode is at eigenvalue one. The complete kernel may contain extra modes at some parameters. A finite reduced spectral residual, such as the C002 N31 shell fit with a substantial whole-wall defect, cannot certify their absence or provide the actual a_*. All kernels must still be retained. No rank-two winding theorem or rank-two compensation chart may be applied at a distant point until this missing full-cluster condition is paid. Nothing here extends the local rank-two spectral gap to the entire interval.

It DOES NOT certify the actual q-zero or nonzero winding observed in C002's noninterval boundary-integral computation. A rigorous uniform original-source error and parameter-degree calculation remain required. It does not control the whole q-to-conormal residual at these geometries, and it proves no near-root or original counterpair. After breaking C4 symmetry, the doublet need not stay degenerate without real compensating geometry; the local connection in note 007 only applies at a fully verified rank-two base.

The immediate new mathematical input is this nonlocal exact-at-least-double resonance existence coupled to an unchanged actual outer source. The first remaining conjunction is a certified original-source event/nonzero winding together with the COMPLETE resonant space on the same actual annulus, followed by full source compatibility. It is not automatically satisfied by the variational construction. U/B/general N2/X2/X0/M remain open.
