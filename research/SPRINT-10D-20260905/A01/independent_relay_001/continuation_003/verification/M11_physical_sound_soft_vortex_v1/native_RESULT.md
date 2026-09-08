# Independent verification result

Terminal verdict: PROVED

Run: 20260908T143359Z_eb01fcf36175  
RH_MODE: AUDIT_RH  
Verification JSON verdict: correct  
History visibility: submitted statement and proof, current-run verification artifacts, and primary mathematical sources. No prior author verification or project claim status was used as mathematical evidence.

## Theorem and hypotheses

For each prescribed real k > 0 and unit direction d in R^3, there exists one bounded open obstacle with C-infinity one-sided boundary and connected exterior whose physical sound-soft total field, with incident exp(ik x dot d) of coefficient one, has a rank-two complex zero in the exterior. A sufficiently small oriented transverse loop has phase circulation +2pi. The cavity is connected to infinity through the two apertures.

The native input is the existing, unchanged `prompt.md`. Its SHA-256 is `92877f685d752adc1db679ecc7ffad035ecc0728ddfe4a7f80cdfb8e31460f1c`. The proof was checked in its own textual order.

## Audit outcome and evidence

No critical error or proof gap was identified. The verdict rests on the deductions recorded below, not on agreement between reviewers. Separate gpt-6-astra / ultra reviews reconstructed sections 1–3 and 6–8. The root verifier independently checked all eight sections and the source applications.

The two analytic limiting arguments are established in the submitted proof. Neither is accepted merely from a screen or resonator citation. The selection order is: fix directions and a small transverse disk; choose a nonresonant R near R_0; hold R fixed and choose epsilon; hold the screen fixed and choose eta. Constants may deteriorate near the pole without affecting this order.

## Sequential verification

### Statement and scope

The fixed hypotheses, conclusions and scope limitations were extracted before checking the proof. See statement_checks.json for the exact audit record.

Critical errors: none. Gaps: none.

### §1 — spherical interface operator

1. Nonresonant kR makes every j_l(kR) nonzero; the real-argument j_l,y_l Wronskian excludes Hankel zeros. Thus both Dirichlet extensions and their radial traces are defined.
2. Using the same increasing-r normal on both sides gives b_l=k(j_l'/j_l-h_l'/h_l). At k=0 the eigenvalues l/R and -(l+1)/R give (2l+1)/R.
3. The two order recurrences give the stated adjacent-order remainder with both minus signs. Fixed-argument ratios are O(1/l); finitely many nonresonant modes remain bounded. Thus E_R is L2-bounded for fixed R.
4. The interior Laplace kernel coefficient 1/(2pi), Kelvin relation Lambda_ext=-Lambda_int-1/R, and symmetrization give the coefficient 1/(2pi) in the B_0 double-integral energy. A degree-one check gives eigenvalue 3/R, consistent with the spectrum.
5. The kernel energy plus (1/R)L2 controls and is controlled by the H^(1/2) norm. Pairings are linear in their first entry. No bound uniform in resonant R is claimed.

Critical errors: none. Gaps: none.

### §2 — exact window equation and estimates

1. V_epsilon is closed in H^(1/2), with support confined to the separated geodesic disks. The matched h traces glue the interior and exterior solutions into a finite-energy field.
2. Equality of the increasing-r derivatives on windows is partial_r P_int h=g_R+partial_r P_ext h, exactly (2.2). The screen trace is zero and the coefficient-one incident plane is preserved.
3. For each x in a window, an annular set outside both windows has area at least c epsilon^2 and distance at most C epsilon; this yields q_0>=c epsilon^-1 ||h||_2^2 without an edge-distance assumption.
4. The bounded E_R term is at most C_R ||h||_2^2. The preceding estimate gives fixed-R coercivity for sufficiently small epsilon, hence complex Lax–Milgram applies.
5. ||g_R||_(L2(W))=O(epsilon). Testing against h and applying the support estimate gives q_0(h,h)^(1/2)=O(epsilon^(3/2)), hence q_0=O(epsilon^3), ||h||_2^2=O(epsilon^4), and ||h||_1=O(epsilon^3).
6. Homogeneous finite-energy uniqueness uses zero screen trace, outgoing flux/Rellich and continuation on the connected screen complement; §6 supplies density justifying global energy tests at edges.

Critical errors: none. Gaps: none.

### §3 — flat profiles and epsilon^3 transmission

1. Under h(x_epsilon(y))=epsilon H(y), local fractional energy scales by epsilon^3 and L2 squared by epsilon^4. Fixed smooth charts give the uniform H^(1/2)(R2) bounds.
2. Because H vanishes outside D, the planar energy tail beyond radius M>2 is at most C||H||_2^2/M. This completes the global seminorm bound from local charts.
3. Contraction H(y/rho), rho<1, converges in H^(1/2)(R2) by continuity of dilation and has support strictly inside D; mollification proves the stated equality with the closure of C_c^infinity(D) at the critical index.
4. Testing with epsilon psi in one window gives the flat double-integral form after division by epsilon^3. Relative chart-kernel error is controlled by fractional Cauchy–Schwarz; fixed smooth-test pairing passes under weak convergence, followed by the uniform tail limit.
5. Separated-window cross terms are O(epsilon^6); fixed-distance far-sphere terms, the zero-order mass term, and E_R pairing are O(epsilon^4). These vanish upon normalization. Smooth g_R and Jacobians give the limiting forcing.
6. The coefficient 1/(2pi) in the flat double-integral form is the energy of 2(-Delta)^(1/2), not of (-Delta)^(1/2). The outside-support Poincare estimate supplies coercivity on V_D.
7. Real forcing and uniqueness give real psi_0; testing with psi_0 gives kappa=a_flat(psi_0,psi_0)>0 because the forcing functional is nonzero. Each weak limit is g_R(q_j)psi_0, so every integral moment converges for the full family.
8. Poisson kernels and all finite x derivatives are smooth on compact interior K and the windows. Their O(epsilon) source-point variation multiplied by ||h||_1=O(epsilon^3) gives uniform O(epsilon^4) error. Moment convergence proves (3.3) in each C^m(K), for fixed R only.

Critical errors: none. Gaps: none.

### §4 — isolated degree-one pole and non-collinear coefficients

1. The first positive j_1 root lies in (pi,3pi/2), obeys tan alpha=alpha and j_1'(alpha)=j_0(alpha)!=0. Degree zero has only multiples of pi; the radial Rayleigh quotient strictly raises the first eigenvalue for l>=2. The only pole at alpha is therefore the three-dimensional degree-one eigenspace.
2. Differentiating the closed-sphere expansion and using j_l' h_l-j_l h_l'=-i/z^2 yields exactly the coefficient -i/(kR^2) in (4.1). Reciprocal Hankel decay permits all stated local derivatives.
3. If all g values were in one real complex line, a constant-phase imaginary part would have zero Cauchy data on S_R0. Its zero extension is a weak Helmholtz solution across the sphere; the e^(kt) lift is weak harmonic and hence smooth and analytic. Continuation contradicts the plane-wave value 1+O(1/t_l) along the stated positive ray sequence.
4. Thus two g values have nonzero imaginary cross product. Openness of this condition permits nonparallel directions; these give linearly independent real direction vectors.
5. The addition formula with surface measure dS yields (4.3)'s 1/(4pi R^2). Isolating l=1 and bounding the remaining series geometrically on strictly smaller balls proves the C^m pole limit, including smooth extension at x=0.
6. Im(conj(c_1)c_2)!=0 and the independence of omega_1,omega_2 imply that Re A, Im A are independent and A·x is invertible from their real plane to C.
7. Since j_1(kr)/r tends to k/3>0, F has rank two at zero. On a sufficiently small transverse disk its restricted derivative remains invertible; its boundary winding is +1 with the selected orientation.

Critical errors: none. Gaps: none.

### §5 — sequential exact screen vortex

1. A compact transverse disk has positive boundary modulus and a positive lower singular-value bound. A sufficiently small C1 tolerance preserves boundary nonvanishing, its winding, and transverse derivative invertibility.
2. Winding +1 forces a zero in the disk by the degree/phase-lifting argument; invertible restricted derivative makes this a rank-two zero in three dimensions.
3. Choose K strictly inside R_0, then R close enough that K is inside R and the pole limit error is <tau/3; choose R nonresonant so j_1(kR)!=0.
4. Only after this R is fixed, choose epsilon by (3.3). The normalized exact screen field is within 2tau/3. This uses no interchanged limits or uniform fixed-R coercivity near the pole.
5. Multiplication by the nonzero spatial constant j_1(kR)epsilon^-3 preserves zeros, rank, winding and the phase one-form. The underlying screen solution still has incident plane coefficient one.

Critical errors: none. Gaps: none.

### §6 — smooth solid neighborhoods and energy-space convergence

1. Disjoint window closures imply exactly one negative f_j inside a window and both nonnegative on the screen; the other factor is positive at an edge. Thus F has the claimed signs and nonzero angular gradient on its compact zero level.
2. q is C-infinity, flat at zero, and strictly increasing from zero to infinity on positive arguments; the value b with q(b)=1 exists uniquely.
3. Equation (6.1) confines D_eta to the shell |r-R|<R eta, contains all of Sigma, and has boundary characterized by a smooth defining function on an annular neighborhood away from zero.
4. If r!=R its boundary gradient has nonzero radial component. If r=R the boundary level is F=-b eta with nonzero angular gradient for small eta. This proves a compact smooth one-sided boundary.
5. Only the O(eta) angular collars of the fixed window edges enter the shell, which proves (6.2). Radial intervals are centered at R; any exterior point can move inward or outward along its ray, and a window-center cone connects the inner region to infinity. Thus the entire exterior is connected.
6. K remains separated from Sigma and hence from D_eta for sufficiently small eta.
7. The zero extension of smooth-obstacle H1 fields gives V_eta. Both V_eta and the fixed trace-zero V_0 are closed. Weak H1 continuity of the sphere trace and Sigma subset D_eta prove the weak-limit condition (i).
8. A logarithmic transverse cutoff around each compact smooth edge curve has vanishing H1 capacity energy O(1/|log delta|). Bounded modulus truncation of v preserves zero trace and converges in H1; multiplying by these cutoffs converges in H1 by the L-infinity bound and absolute continuity of the energy integral.
9. Away from the edges, local zero trace on the smooth surface permits the one-dimensional normal Hardy inequality on each side. Normal cutoffs then remove a shrinking strip with error controlled by the integrable |v/t|^2 plus local energy.
10. A finite chart cover produces approximants vanishing in a neighborhood of the full compact screen; (6.2) places D_eta in that neighborhood eventually. A diagonal selection proves recovery condition (ii) without assuming edge regularity.

Critical errors: none. Gaps: none.

### §7 — exact DtN, scattering solvability and convergence

1. The outer-sphere form and forcing follow from partial_r(U-p)=T(U-p). Both are independent of eta; the same coefficient-one plane appears in f.
2. The finite outgoing Hankel expansion has the displayed phases. Q_l=|z h_l|^2 is real even with constant coefficient one. Differentiating the radial ODE gives Q_l'''+4(1-l(l+1)/z^2)Q_l'+4l(l+1)Q_l/z^3=0.
3. Matching powers yields A_(j+1)=(2j+1)(l-j)(l+j+1)A_j/(2(j+1)), and the factorial formula has exactly this ratio. All coefficients are positive.
4. The logarithmic modulus derivative gives Re t_l=-(1/L)(1+weighted mean of j), and the Wronskian gives Im t_l=k/Q_l. Thus the real part lies in [-(l+1)/L,-1/L] and 0<Im t_l<=k.
5. These eigenvalue bounds establish T:H^(1/2)->H^(-1/2) continuity and nonpositive real quadratic form. Adding (k^2+1)||v||_2^2 to Re a(v,v) gives at least ||v||_H1^2.
6. On each V_eta and V_0, the coercively shifted operator is invertible by Lax–Milgram and the L2 perturbation is compact. The Fredholm alternative applies on the closed subspace.
7. Zero trace and the outgoing flux identity imply homogeneous far-field vanishing, then exterior Rellich and continuation on the connected complement give uniqueness. Section 6 density removes an edge-test ambiguity for V_0. Thus the variational solutions exist uniquely and are physical.
8. If norms diverged, unit-H1 normalized solutions would have a weak-H1/strong-L2 limit in V_0. Recovery of every test passes the equation to the homogeneous limiting problem. Its zero solution and Gårding applied to normalized tests contradict unit norms.
9. Bounded actual solutions have only the screen solution as possible weak limit. Compactness yields strong L2 convergence for the full family.
10. With a strongly convergent V_eta recovery v_eta for U_screen, e_eta=U_eta-v_eta lies in V_eta, converges weakly to zero, and satisfies the displayed energy identity. The right side tends to zero by strong-first/weak-second continuity, while ||e_eta||_2 tends to zero. Gårding proves strong H1 convergence.
11. Fixed neighborhoods of compact sets away from Sigma are obstacle-free for small eta. Homogeneous Helmholtz interior estimates upgrade L2/H1 convergence to arbitrary finite C^m convergence. A larger fixed outer ball treats larger compact sets; no limit order is exchanged.

Critical errors: none. Gaps: none.

### §8 — physical vortex, phase integral, and frozen scope

1. For the already fixed nonresonant R and small epsilon, choose eta by the proved C1 limit to make the additional normalized error <tau/3. Strict errors total <tau, giving the exact smooth-obstacle field a rank-two zero.
2. Boundary winding +1 is preserved. On any nonzero loop, Im(conj(U)dU)/|U|^2 is the angular differential, whose integral is 2pi times the integer degree.
3. A fixed nonzero complex multiplier cancels from numerator and denominator, preserving the phase form; normalizing for comparison does not replace the physical coefficient-one solution.
4. Rank two yields a local smooth one-dimensional zero manifold by the real implicit function theorem. Restriction to a sufficiently small transverse disk centered at the zero has local degree +/-1; orient its boundary to obtain a once-linking loop with period +2pi.
5. D_eta is admissible and has connected exterior containing the cavity and the vortex disk. The full boundary has zero Dirichlet trace, and smooth-boundary elliptic regularity gives the physical smooth boundary condition.
6. The conclusion is the stated quantified one-obstacle existence result. It gives neither a second equal-data obstacle nor an entire additional zero boundary, and makes no global closed-vortex or uniqueness claim.

Critical errors: none. Gaps: none.

### Primary-source/dependency audit — remaining standard results and scope

1. Complex Lax–Milgram applies to bounded sesquilinear forms with positive real coercivity. Equivalently apply the real-Hilbert theorem to Re a and recover the imaginary equation by testing with iv; thus no real/complex mismatch is assumed.
2. The compact-perturbation Fredholm assertion follows from the coercively shifted isomorphism on each closed V and the compact L2 inclusion; it does not require V=H1_0.
3. The real implicit function and disk winding arguments operate on a rank-two map into R2; all comparison constants are nonzero and spatially fixed.
4. The background resonator/screen references are expressly excluded as proof dependencies. No scope extension to an equal-data pair is made.

Critical errors: none. Gaps: none.

## External references and exact application boundaries

The prescribed arXiv theorem search was used first for every imported source family. When it did not return the cited item, built-in web search and the supplied primary document were checked. Raw arXiv queries and returned statements are retained in `raw/arxiv_theorem_searches.json`. Full application records are in `reference_checks.json`.

- Spherical definitions and the nonnegative-integer degree convention match [DLMF 10.47](https://dlmf.nist.gov/10.47). The derivative/order identities match [DLMF 10.51](https://dlmf.nist.gov/10.51). [DLMF 10.19(i)](https://dlmf.nist.gov/10.19) concerns fixed nonzero argument and increasing order; the proof uses precisely that regime, supplementing it with its stated compact-argument power-series remainder argument.
- In [Hunter's notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorem 2.10 requires a classical harmonic function; weak regularity is supplied before analyticity is invoked. Corollary 2.11 requires connectedness and equality of all derivatives at a point; vanishing on an open set supplies the latter. Chapter 3 gives the fixed smooth-domain trace and compactness facts.
- Bibliographic precision note: Hunter 4.28, printed p.114, is the direct interior regularity estimate. Theorems 4.30–4.31, printed pp.115–116, require smooth bounded domains and zero Dirichlet trace. The main proof uses standard interior estimates on compact neighborhoods away from the screen. Equivalently, smooth cutoffs put the difference into H1_0 on an auxiliary ball; the cutoff equation and iteration justify that localization. Thus there is no application of a global zero-boundary theorem to an uncut physical field with nonzero outer trace. The numbering note does not create a mathematical gap.
- The initial step of the [Stefanov–Uhlmann Proposition 1 proof, p.3](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) is the claimed Rellich/continuation implication. Its separate volume-dependent uniqueness conclusion is not used.
- The [Chandler-Wilde–Hewett paper](https://arxiv.org/pdf/1407.6863) treats planar screens. The [Gadyl'shin publication list](https://gadylshin.narod.ru/publications.html) and [resonator manuscript](https://cris.unibo.it/retrieve/e1dcb338-9216-7715-e053-1705fe0a6cc9/DuMa2016-165.pdf) are background. The candidate explicitly excludes their specialized results as bridges in the construction; this exclusion is respected.

## First unproved or false line

None identified within the submitted one-obstacle theorem and its two asserted intermediate limits.

Outside this theorem's scope, the first open arrow remains: a physical exterior vortex does not supply an entire additional zero boundary that yields a second admissible equal-data obstacle. That further claim is neither assumed nor certified here.

## Scope limitations

This is an analytical markdown-proof audit. No numerical radius, root certificate, floating-point residual, Lean artifact, axiom audit or original-problem completion is claimed. A local smooth vortex curve is proved; a globally closed vortex curve is not asserted. The result concerns one obstacle, with no second equal-data obstacle and no entire additional closed zero surface.

This isolated verifier has not modified canonical control files, branches, other workspaces, or frozen author sources. Any project-level claim promotion remains a separate root-adjudication action.

## Reproducibility

1. Check the unchanged native `prompt.md` against its input hash above.
2. Read `statement_checks.json` in order alongside the proof's sections 1–8. Each item records the exact hypotheses and deduction checks.
3. Read `reference_checks.json` and the raw arXiv query log; inspect the linked primary sources at the equation/theorem locations stated above.
4. Follow `DEPENDENCY_GRAPH.mmd`, paying particular attention to the fixed-R epsilon limit and the fixed-screen eta limit.
5. Inspect `verification.json` and `validation.json`; acceptance is exactly the conjunction of empty critical-error and gap arrays.
6. Recompute SHA-256 for each path in `CHECKSUMS.sha256` using the installed PowerShell `Get-FileHash`. The native streaming `log.md` is deliberately excluded from this immutable output manifest.

No mathematical computational claim was used, so there is no numerical program or computational raw log to reproduce. The retained retrieval log is source-search evidence.

