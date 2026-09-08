# Verification result

Terminal verdict: `AUDIT_FAILED`

Run: `20260908T170436Z_059762935d7e`  
RH_MODE: `AUDIT_RH`  
Model policy: `gpt-6-astra` / `ultra`  
Visibility: submitted V2 statement/proof, verifier contract and skills, and retrieved primary literature only.

The complete submitted markdown fails the strict verification rule because Section 8 attributes a stronger theorem to Albicker and Griesmaier than their primary text states. This is a reference-hypothesis mismatch. It is not a counterexample to the submitted radiation-range or shell conclusions.

## Frozen statement and hypotheses

At every prescribed fixed k>0, audit the phase-wrap example for a nonzero L2 Herglotz input; concentric-ball calibration for one coefficient-one plane wave; the radiation-range exclusion for all distributions on a nonempty bounded smooth obstacle with connected exterior; genuine complete Dirichlet shell constructions; the exact physical nested trace factorization on E'(S2); and the specified complex two-dimensional flux-span exclusion on one analytic shell with outer radius 2pi/k. The exact quantitative choices in Sections 6 and 9 were retained.

## First unsupported implication

Section 8: bare inclusion B subseteq D is asserted to imply Re(F_D) <=_fin -H_B^*H_B by the cited Theorem 5.3(a).

The actual source requires closure(B) subseteq D. Its reverse exclusion in part (b) applies when B is not a subset of D. Thus the source leaves boundary-contact cases outside the forward implication. Its proof uses the separation to obtain a compact trace-transfer operator. The submitted text neither states that restriction nor proves the stronger extension. This is the sole substantive failure detected.

Evidence: [exact cited preprint](https://publikationen.bibliothek.kit.edu/1000117730/100668100), printed pp.12-13, PDF pp.14-15. The rendered pages in references/ preserve the closure bar that plain text extraction omits. The published version agrees. A further locator typo calls the unnumbered definition before Remark 5.1 'Definition 5.1'; the definition and Lemma 5.2 themselves match.

## Sequential mathematical checks

### Section 1: setting and exact targets

- k>0 fixed throughout; D is nonempty, bounded, open with smooth compact boundary and connected exterior.
- The material-to-exterior normal convention matches all later radial derivatives.
- Incoming DtN is the conjugate of outgoing DtN on real data; reciprocal bilinear symmetry gives its Sobolev adjoint. Thus (T+ - T-)/(2i) is real on real data.
- Conclusions concern scoped intermediate implications; neither arbitrary-obstacle single-plane-wave uniqueness nor exact full eigenspace dimension is asserted.

### Section 2: physical phase wrap

- The constant angular density 1/(4pi) is a nonzero L2 Herglotz input and integrates to j0(kr).
- Substituting j0(z)=sin(z)/z and h0^(1)(z)=-i exp(iz)/z gives (2.1) exactly; boundary vanishing and outgoing scattered term identify the physical field.
- Both factors acquire minus signs at R2=R1+pi/k, so exterior total and scattered fields agree.
- 1-2 j0/h0=exp(-2ikR), whose continuous phase derivative is -2k and whose endpoint values agree after -2pi.
- The shell restriction is nonzero and has both Dirichlet traces zero; no claim for a plane-wave input follows.

### Section 3: concentric-ball plane-wave calibration

- Partial-wave scattered expansion and the far-field factor i/k have the correct phases.
- Legendre orthogonality forces equality degree by degree.
- Fixed-positive-argument large-order Bessel asymptotics give j_l/h_l^(1)=i z^(2l+1)/((2l+1)!!(2l-1)!!)(1+o(1)); large-l coefficients are nonzero.
- The ratio for unequal radii grows as (R2/R1)^(2l+1), contradicting equality; common-center translation phases cancel.

### Section 4.1: real local Poisson operator

- A compact smooth boundary has a uniform exterior tubular collar, possibly disconnected.
- Fiberwise Dirichlet Poincare bounds place the first collar Dirichlet eigenvalue above fixed k^2 for sufficiently small width.
- The nonresonant real Dirichlet Green operator defines Q on all boundary distributions by transposition and gives real Q for real data.
- Off-diagonal kernel smoothness controls every derivative on fixed compact sets separated from the rough inner boundary.

### Section 4.2: cutoff, outgoing correction, and smoothing J

- The commutator source is supported on a fixed compact set strictly inside the exterior, where Qmu is smooth; there is no artificial support-edge term.
- Fixed-real-frequency outgoing exterior Dirichlet solvability with smooth compact source yields a smooth zero-boundary correction wmu.
- P+mu=chi Qmu+wmu has homogeneous equation, prescribed generalized trace and outgoing behavior; for smooth data exterior uniqueness matches the classical solution.
- For real mu, fmu and chi Qmu are real; Im wmu is therefore a smooth homogeneous Helmholtz solution with zero Dirichlet boundary value.
- The normal trace Im wmu is the classical J on smooth real data and yields a complex-linear extension H^-s to H^m for every s,m.
- Smooth approximation in a sufficiently negative Sobolev norm proves independence and uniqueness of this smoothing extension.
- Outside a large ball P+mu equals the smooth outgoing wmu and has uniform O(1/r) decay.

### Section 5.1: H^(1/2) radiation-range exclusion

- The real kernel of J permits taking Re mu when the target is real.
- The constructed Z is a real Helmholtz solution with zero Dirichlet and Neumann traces.
- Zero extension across a nonempty smooth boundary patch is weakly homogeneous; interior unique continuation and exterior connectedness force Z=0 throughout G_D.
- Both outgoing scattered fields decay uniformly as O(1/r); sin(kt_n+alpha)=1 along exterior ray points contradicts this decay.

### Section 5.2: distributional exclusion and empty obstacle

- Every boundary distribution has finite Sobolev order on compact Gamma; Section 4 makes Im P+mu smooth with classical zero Dirichlet trace and normal derivative Jmu.
- The same zero-Cauchy and far-field contradiction therefore applies to all complex distributions after real reduction.
- The nonempty assumption supplies a boundary patch; the empty-boundary exception is explicitly excluded.
- For a hypothetical empty/nonempty equal-plane-wave pair, Rellich and the nowhere-zero complex exponential contradict the nonempty Dirichlet condition.

### Section 6: (6.1)-(6.4) radial normalization

- All constants are positive for any prescribed k>0 and a+b<R.
- The spherical Wronskian yields phi_l(R)=0 and phi_l'(R)=1 exactly.
- For l=0, phi_0=R sin(k(r-R))/(kr), and its inner zero has derivative -R/a=-(1+pi).

### Section 6.1: full differentiated convergence

- The defining j_l series bounds every fixed derivative by its factorial leading size times a polynomial in l.
- In the finite Hankel expansion the term ratio is at most M^t/t!, so its absolute sum and all fixed derivatives have the claimed y_l bound.
- Products in phi_l cancel double factorials to 1/(2l+1); remaining growth is bounded by a polynomial times (R/r)^l+(r/R)^l.
- Throughout I the radial geometric base is <9<16, and angular derivatives have polynomial bounds by elliptic estimates.
- Every differentiated series converges uniformly; termwise Helmholtz and analytic elliptic regularity hold on the open annulus containing both future boundaries.
- Outer value and first radial derivative can be taken termwise.

### Section 6.2: complete inner boundary and eigenfunction

- M0,M1 are finite exact suprema; the specified eta is strictly positive and gives perturbation bounds at most Z0 b/8 and Z0/8.
- In (6.13), the displayed elementary bounds give phi_0' strictly below -Z0/2 throughout the interval.
- Endpoint signs and a uniform negative radial derivative give one inner zero on every sphere ray.
- Analytic implicit functions glue by uniqueness into a positive analytic radial graph; its obstacle has connected exterior and lies strictly inside H.
- Both complete boundary components are zeros of W; termwise PDE holds near the entire closed shell.
- The outer flux is >=1-eta/15>0, proving nonzero W and genuine H_0^1 shell eigenfunction membership.

### Section 6.3: all-distribution outer-flux obstruction

- With material-to-exterior normal, Im(k h_l'/h_l)=1/(kR^2 |h_l|^2)>0.
- The unit-sphere pullback gives q_l0=eta 16^-l sqrt(4pi/(2l+1)).
- Smoothing continuity extends the diagonal multiplier identity to distributions, so any preimage must have the coefficients in (6.19).
- Fixed-argument Hankel asymptotics and Stirling give log |mu_l0|=2l log l+O(l).
- Finite distribution order on the compact sphere forces polynomial harmonic coefficient growth, a contradiction also for complex distributions.

### Section 7: physical nested trace factorization on E'(S2)

- A finite-order angular distribution applied to the plane-wave kernel defines a smooth entire Helmholtz incident field; its obstacle traces are smooth.
- D subset H ensures G_H subset G_D; smooth-up-to-boundary fields restrict to partial H even at contact/shared boundary points.
- U_H^f-U_D^f is outgoing on G_H with boundary value -T_D,H f and far field (F_H-F_D)f, giving the negative-sign factorization.
- Rellich plus exterior uniqueness makes the Dirichlet-to-far-field map injective; hence the kernel equality holds on the entire angular distribution space.
- The delta input is exactly the coefficient-one plane wave. Under strict compact inclusion a zero full trace gives the complete shell Dirichlet equations.
- A shell flux counterexample alone excludes only the universal shell-to-range implication; the proof explicitly retains the additional global plane-wave constraint as unproved.

### Section 8: scope deductions, pending external primary texts

- A comparison restricted to V-perp in L2 cannot automatically be evaluated at delta_d.
- L2 cap approximations to a delta have diverging L2 norms and need not annihilate V.
- Even for smooth exceptional modes, subtracting their projection generally changes the limiting distribution, and a zero on delta does not imply a zero on the changed input.
- Frequency phase monotonicity and obstacle-size phase winding are distinct; the direct Section 2 countertest does not transfer a frequency example.

### Section 9.1: transverse inner zero

- At kR=2pi, substitution of explicit j1,y1 into (6.2) gives (9.2) and the two exact opposite signs (9.3).
- The smallest zero in the stated compact interval exists and lies strictly inside it.
- ODE uniqueness rules out a double positive zero, and positivity to its left forces phi_1'(a)<0.
- The specified b_* and b are positive; the mean-value bound gives derivative <=-3c/4 and the endpoint margins (9.6).

### Section 9.2: differentiated and analytic convergence through the poles

- Since a>pi/(2k), the radial geometric maximum on the stated interval is strictly below 8, so base 9 is available.
- Repeated Markov inequalities give polynomial bounds for every fixed derivative of P_l and prove smooth convergence of B.
- The Legendre integral on the Bernstein ellipse has base a convex combination of w and w^-1, giving |P_l|<=s^l; Cauchy's estimate gives (9.9).
- Both Hankel finite formulas and the j_l entire series extend the radial estimates to a small complex neighborhood away from r=0, with base 9 retained.
- Normal convergence in both complex variables follows from 9*(3/2)/16=27/32<1, giving analyticity beyond t=+-1.
- The functions (omega_1+i omega_2)P_l'(omega_3) are the smooth degree-l m=1 harmonics; their polynomial expression defines them smoothly at the poles with no division.

### Section 9.3: one complete analytic shell for two modes

- All three suprema are finite, and the specified positive eta yields both endpoint margins, a uniformly negative radial derivative, and a positive outer bracket.
- Analytic implicit solutions give a unique a_eta(t) extending beyond the closed interval; uniqueness glues the local branches.
- The positive radial graph a_eta(omega_3) is globally analytic on S2, including both poles, and bounds a star-shaped smooth obstacle strictly inside B_(2pi/k).
- Each summand of W_c+i W_s has the correctly matched radial degree and smooth m=1 harmonic; the normally convergent series solves Helmholtz near the entire closed shell.
- The complete inner and outer boundaries have zero traces for both real eigenfunctions.
- Their outer derivatives are q_c,q_s in (9.18), and equatorial evaluation proves independence over both R and C.

### Section 9.4: disjoint complex two-dimensional flux span

- The stated associated-Legendre integral and azimuthal norms yield N_l exactly as written.
- omega_1 P_l'=-Y_l^c/N_l and omega_2 P_l'=-Y_l^s/N_l give every coefficient in (9.20).
- For any nonzero complex (alpha,beta), at least one independent harmonic channel survives at every l>=2.
- Dividing that channel by the positive scalar radiation multiplier forces (9.21).
- N_l^-1 grows as a constant times sqrt(l); fixed-argument Hankel asymptotics therefore give 2l log l+O(l) logarithmic preimage growth.
- This contradicts the finite-order distribution coefficient bound. The result is exactly the specified complex span intersection {0}, with no assertion about full eigenspace dimension or a physical plane-wave pair.

## Dependencies and scope

The less routine distributional argument was reconstructed from a real nonresonant collar Green/Poisson operator, the smooth compact-source outgoing Dirichlet solution, boundary regularity, and unique continuation. No smooth classical trace of the full rough Poisson field is assumed. The shell arguments use exact spherical Bessel formulas and Wronskians, fixed-argument large-order estimates, analytic convergence, transverse roots and the polynomial coefficient bound for distributions. The spherical-function sources are matched to DLMF 10.19, 10.47, 10.49 and 10.50. See reference_checks.jsonl for exact contexts.

No critical error or gap was detected in the self-contained deductions of Sections 2-7 or 9. In particular, Section 9 establishes the claimed analytic polar regularity and complex two-dimensional range exclusion by its written argument. These scoped checks do not establish prescribed-plane-wave same-data shells, the dimension of the full eigenspace, or arbitrary-obstacle one-plane-wave uniqueness. The full-markdown acceptance rule prevents an overall 'correct' verdict while the Section 8 reference mismatch remains.

## Repair

Replace the overstated biconditional by the source's two separate implications, retaining all source domain hypotheses: closure(B) subseteq D gives the finite-order inequality; B not-subseteq D gives its failure. Do not replace the biconditional by one with closure(B) on the left: the two source directions have different assumptions. If boundary-contact cases are desired, prove that additional statement separately. Correct the unnumbered-definition locator. Preserve the distinction between L2 comparisons and a delta input.

## Reproduction and evidence

Read the submitted proof in the listed order. Consult audit_logs/statement_checks.jsonl and audit_logs/reference_checks.jsonl. For the decisive check, compare the rendered Theorem 5.3 pages with the exact preprint PDF; do not rely solely on its text extraction. Validate verification.json against the required three-field contract. CHECKSUMS.sha256 records the immutable output packet, excluding itself and the runtime-owned log.md, which is actively written and locked by the native runner. The audit_logs snapshots are included. No numerical computation is a premise, and no formal proof build is claimed. Frozen sources, branches, control state, Device B and Goal status were not modified.
