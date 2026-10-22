# C081 C4: toroidal normal-trace winding and the exact correction boundary

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE bounded support. All model-backed reasoning uses the inherited gpt-6-astra/ultra setting; hidden provider identity UNVERIFIED. No verifier was called. This is a proof-and-test report, not a proof of original alternative A or B.

## Exact original scope

The original target is the complete statement in data/c018_original/C018_NATIVE_LEAD_001.md. The fixed incident field is coefficient-one exp(ik x dot d), k>0 fixed, and every obstacle must be bounded open, one-sided smooth, with connected exterior. The only terminal endpoints are full-class uniqueness or an exact distinct admissible same-full-complex-far-field pair. No endpoint is asserted here.

## Exposure and duplicate attempts, preserved in order

1. Read the exact original and phase_075/COMMON_INPUT.md, initialized native memory, and saved INITIAL_JUDGMENT.md before prior mathematical proofs.
2. Independently derived the bounded-chamber phase-lift cutoff argument. The lead identified phase_013/S.md, complete P.md, and ATTACK.md; these were then read completely. Their Section 6 already proves the stronger period conclusion allowing arbitrary critical zero sets. The independent derivation is a REDISCOVERY, not new progress.
3. Independently proposed a toroidal doublet plus two correcting Hadamard directions and scaling. The lead identified phase_064. Read SUBMITTED_PROOF_REQ1.md sections 1--6 (the initial full-file tool output was truncated; no claim of reading its entire appended dependency corpus), and complete ADDITIVE_REPAIR_TEST.md. Its exact spectral matrix/Riesz/IFT mechanism already covers the proposed repair. This is a DUPLICATE mechanism, not a new construction.
4. Read staged_comparison/B/RESUME.md and both exact audits after the saved initial judgment. They are historical author material, not premises.
5. No current sibling draft was read.

## 1. Exact geometry of the physical direct problems tested

Set the normalized wavenumber to 1 temporarily. Let R>a(1+1.6 epsilon), 0<=epsilon<5/8, and put

 h(phi,theta)=1+epsilon[sin(phi)+(37/100)sin(2phi+theta)+(23/100)cos(3phi-2theta)],
 X(phi,theta)=((R+a h cos(theta))cos(phi),(R+a h cos(theta))sin(phi),a h sin(theta)).

The solid D is the tubular solid about the circle rho=R,z=0 whose cross-section in each half-plane phi is the radial region 0<=r<a h(phi,theta). Since h>=1-1.6epsilon>0 and R-a max(h)>0, every cross-section is strictly star-shaped about its center and stays away from the rotation axis. X is a real-analytic embedded torus. Indeed the azimuth angle is recovered uniquely from x1,x2, then the polar angle and radius are recovered from (rho-R,z). The meridional and azimuth tangents are independent: the meridional derivative is nonzero, while the azimuth derivative has the nonzero angular component rho. Thus D is bounded, open, and one-sided real analytic.

The radial map in each tubular fiber, with a smooth interpolation to the identity inside a slightly larger tubular neighborhood of radius less than R, gives an ambient isotopy from a standard solid torus to D. The standard solid torus has connected exterior, and the diffeomorphism preserves connectedness. All tested parameter choices satisfy the displayed strict inequalities. No obstacle is a shell with an enclosed fluid cavity.

The normalized incident direction is d_beta=(sin(beta),0,cos(beta)). For the originally fixed k,d choose a rotation Q with Q d_beta=d and set x=Qy/k. The obstacle is QD/k, and U(x)=U_normalized(k Q^T x) has incident exp(i d_beta dot k Q^T x)=exp(ik d dot x), coefficient exactly one. Its scattered field remains outgoing; an e^{i|y|}F(yhat)/|y| term becomes e^{ik|x|}F(Q^T xhat)/(k|x|). All these are legitimate exact physical direct-problem geometries at the fixed target parameters. Only their numerical solutions below are approximate.

## 2. The exact physical correction identity

Let D be any one of these obstacles. Let y_j be source points strictly inside D and let c_j be any complex numbers. Define

 Phi(x,y)=exp(i|x-y|)/(4pi|x-y|),
 V_N(x)=exp(i d_beta dot x)+sum_j c_j Phi(x,y_j).

V_N is an EXACT homogeneous Helmholtz solution in the whole exterior G_D, with EXACT coefficient-one prescribed incident plane and an EXACT outgoing scattered part. Its boundary residual is the complete smooth function r_N=V_N|boundary(D); collocation does not set that function identically to zero.

Let E_D[f] denote the complete outgoing homogeneous exterior Dirichlet response with boundary value f. The actual physical field is exactly

 U_D=V_N+E_D[-r_N],
 q_D=partial_nu U_D=q_N+partial_nu E_D[-r_N].              (2.1)

Proof: the right side solves the equation throughout the actual exterior, has zero whole boundary trace, the correct incident field, and an outgoing scattered part. Exterior Dirichlet uniqueness identifies it with U_D. No source is deleted, and E_D[-r_N] is forced by the full residual rather than being a freely selectable complex control. This identity uses the complete exterior solution operator, whose carrying construction is in phase_013/P.md Section 1 (there at small parameters) and the complete outgoing foundation appended to phase_064/SUBMITTED_PROOF_REQ1.md. For the present fixed smooth geometries, the standard exact-sphere-DtN Fredholm proof uses injectivity by outgoing flux and connected-exterior continuation; no global uniform geometry bound is asserted.

For an oriented closed loop gamma on the wall, suppose q_N has a positive minimum m_N on the WHOLE loop. If

 ||partial_nu E_D[-r_N]||_(C0(gamma)) < m_N,               (2.2)

then q_D is nonzero on gamma and has exactly the same integer winding as q_N. Proof: q_N+s partial_nu E_D[-r_N] never vanishes for 0<=s<=1, by the strict triangle inequality, so this is a homotopy in C minus {0}. The integral of d arg is invariant under this homotopy.

FIRST UNPROVED COMPUTATIONAL ARROW: a sampled small r_N does not establish (2.2). It requires a complete wall residual bound and a validated boundary-to-normal response bound, plus roundoff and loop coverage. None has been supplied. No numerical winding in this report is therefore promoted to a theorem about q_D.

## 3. Exact topology test for a hypothetical whole-wall match

Let A be a strictly nested smooth solid torus inside B, with smooth shell Omega=B minus closure(A), diffeomorphic to T^2 times (0,1). Suppose an exact local complex Helmholtz eigenfield w vanishes on both complete walls. Suppose additionally that w is nonzero throughout Omega and that its outer normal derivative g is nonzero on the complete outer wall.

In a collar, with t the distance into Omega, w=-t g+O(t^2). Compactness and min|g|>0 imply that the phase of w on each sufficiently close parallel torus is homotopic to the phase of g. The minus sign contributes a constant phase and does not change periods. Since every parallel torus is a deformation retract of this shell, the two integer periods of w equal the corresponding two periods of g.

If the actual full-complex far fields for A and B agreed, then the field U_A restricted to Omega would be such a w and its normal data on B would equal q_B=partial_nu U_B (both using the same normal into the exterior of B). This uses equality in the unbounded common exterior only and smooth trace matching at the whole B wall; it does not continue through B's solid. Thus q_B must carry exactly the same phase class as the eigenfield normal data. For a toroidal first angular doublet, that class is nonzero.

If q_B vanishes at a boundary point, it cannot equal any nowhere-vanishing doublet normal trace there. If q_B is everywhere nonzero but has zero phase class, it likewise cannot match the nonzero class. These are exact FULL CAUCHY obstructions conditional on their expressly stated hypotheses. They neither establish those properties for arbitrary physical q_B nor cover shells with interior zeros or critical normal traces.

The phase_013 period theorem says a physical bounded chamber cannot have a phase lift. It does not prove any universal normal-trace class restriction on arbitrary toroidal obstacles. The precise attempted NEW bridge was:

  H: whenever the actual physical q_B is nowhere zero on a toroidal wall,
     its longitude phase degree must be zero.

H is NOT proved here. The probes test nearby stronger variants that omit the global nonvanishing hypothesis. A difference of longitude degrees at two theta values would force a zero of q_B between those loops, by homotopy invariance. Such a finding would NOT refute H itself.

## 4. Strongest local hostile model, with its physical failure explicit

For reference only, take the meridional annulus
 A_R={ (rho,z): a<sqrt((rho-R)^2+z^2)<b }, R>b.
For integer m>=1 minimize
 integral_A_R [rho |grad v|^2+(m^2/rho)|v|^2] /
 integral_A_R rho |v|^2
over nonzero real H1_0(A_R) functions. Compactness gives a minimizer v; replacing it by |v| preserves the quotient. The Euler equation is
 -v_rhorho-rho^(-1)v_rho-v_zz+(m^2/rho^2)v=lambda v.
After shifting the zeroth-order coefficient, the strong maximum principle gives v>0. Boundary elliptic regularity and Hopf's boundary lemma give a nonzero normal derivative on each smooth annular boundary. Hence

 w(rho,phi,z)=exp(i m phi)v(rho,z)

solves (Delta+lambda)w=0 on the complete toroidal shell, vanishes on BOTH full boundary tori, is nonzero inside, and has longitude winding m. Scaling by sqrt(lambda)/k puts its eigenvalue at the original k^2. The real and imaginary parts are independent. The absence of interior complex zeros therefore does not by itself yield a phase lift; topology carries the winding.

This is a LOCAL/AUXILIARY field, not an original physical pair. Its exact physical failure in the symmetric geometry is immediate: with the axis parallel to d, the actual unit-plane solution for the outer solid torus is rotationally invariant by exterior uniqueness, so its normal trace has angular mode zero. The local doublet has modes plus/minus m and cannot match it unless it is zero. Nonzero boundary normal data rule out zero. This is a full Cauchy mismatch, not a defect of either local wall.

Breaking the symmetry while preserving the doublet is a real possibility already treated by phase_064's exact Hadamard/Riesz/IFT machinery. It does NOT prove a match. No duplicate symmetry-breaking construction is submitted here.

## 5. Executed hostile direct-problem probes

The code uses only the installed allowed Python and its standard library. The first NumPy/SciPy version failed at import; torus_scan.py and torus_scan.log retain that failure. torus_scan_stdlib.py is the actual repaired executable.

The source points have the same phi/theta labels on the interior torus obtained by replacing a by sigma a, with sigma=.65 or .4. They lie strictly inside D because each lies on the same radial fiber at a smaller positive radius. Every auxiliary scattered field is therefore outgoing and homogeneous on the entire physical exterior. Coefficients are found by partial-pivot complex Gaussian elimination so that the sampled Dirichlet traces cancel the coefficient-one plane.

The derivative used is exact:
 partial_nu Phi=Phi(i-1/r)[(x-y) dot nu]/r.
Surface normals are obtained from exact analytic parameter derivatives, not finite differences.

Full finite coefficient data for the strongest candidate are saved in torus_candidate.json; all scans preserve raw JSON and logs. The 'oversampled residual' is the maximum at a shifted tensor grid, NOT a certified supremum on the wall. The winding is a sum of principal phase increments at loop samples, NOT a certified integral or an actual-field invariant. These distinctions remain even when the printed number is close to an integer.

The strongest initially selected parameter choice is
 R=3, a=4/5, epsilon=3/20, beta=7/10, sigma=2/5.
At resolutions (nphi,ntheta)=(32,12),(48,16),(64,20), the shifted-grid trace residuals were respectively
 0.023894243447425915,
 0.002358538865418608,
 0.0002827168640837517.
On theta=pi/2 the sampled q_N winding remained +1, with sampled minimum moduli
 .002627101066851536, .0027343104988174997, .0028991138442758194.
Other reported longitude loops gave zero. These numbers are exploratory floating-point outputs, not interval bounds. Their actual raw records and source code, rather than these rounded prose values, are the reproduction source.

The coarse .65-depth 16x8 and 32x12 probes had large whole-wall sample residuals, sometimes catastrophic conditioning (residuals above100 despite tiny collocation residuals). Their apparent high winding integers are REJECTED. They remain preserved as failed attempts. Increasing the collocation order is not itself a proof of convergence.

## 6. Scope and one remaining physical arrow

No exact admissible pair has been produced. No universal normal-trace topology theorem has been proved. The computations identify a concrete original-class direct problem in which a proposed longitude-winding simplification deserves a rigorous hostile test, but they do not complete that test.

For the selected numerical test, the first unsupported line is (2.2). Even establishing it would produce at most a one-obstacle normal-trace countertest; unequal longitude classes at different theta would signal boundary critical zeros and would not realize the nonvanishing toroidal doublet.

For the original problem, the first open physical arrow remains: realize or exclude a second distinct admissible COMPLETE zero wall for one actual prescribed-plane field with full outgoing continuation. Local toroidal eigenfields, exact spectral degeneracy, phase periods, collocation residuals, and author consensus do not close it.

## Reproducibility

Run each listed script with the allowed existing interpreter:
 C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe.
No package is needed by the standard-library scripts. torus_scan_stdlib.py makes the36 coarse probes; torus_refine.py makes the36 32x12 probes; torus_deep.py refines three selected epsilon values at three resolutions and saves the exact derived source; torus_candidate.py saves complete source coefficients for the strongest selected candidate and scans nearby longitude loops. Log stdout/stderr to the correspondingly named .log files. Do not treat floating-point output as certified numerical evidence.
