# Independent geometry and terminal-scope review of R4's C1 high-E return obstruction

CHECKPOINT

RH_MODE=RETHLAS_ONLY. History-aware NONAUTHOR review: this role did not author R4's proof. Its own hidden-pocket geometry elsewhere is not used here. This is an independent mathematical review, not the native verifier verdict and not original-problem completion.

## Frozen object

Reviewed in full: `phase_082/tasks/R4/TANGENT_RETURN_C1_HIGH_E_PRESERVED.md`.

SHA256: `03ffb608fa98e23af65213b9c23f228db4ce4eefcde756e1b09e720a8115e6de`.

The earlier simple-seed version was read first. Its unspecified incident-derivative topology and optional far-field-amplitude normalization were flagged to the author. Both were repaired in the frozen high-E version. This review binds only the frozen high-E text above; a later finite-order extension requires separate review.

## Exact statement reviewed

At fixed original k>0,d, use the explicitly specified concentric radii a=A/k,b=B/k, B-A=2pi and AB=(-15+sqrt(160pi^2-375))/4. Their common actual reference incidence is I0=sqrt(4pi)j0(kr), and the common outgoing scattered field is nonzero. The assertion excludes a right-C1 family of two real smooth normal-graph walls starting at this pair, with equal complete far fields for the common incidence (1-t)I0+t p_d. It also excludes C1 incident families with derivative beta p_d+Hg, beta nonzero, g smooth, in the stated local C^m topology. It imposes no symmetry on the two real wall velocities. This is a seed-and-path theorem, not a statement about arbitrary static original pairs.

## Independent reconstruction

1. **Actual seed.** Direct expansion gives U0=sqrt(4pi)e^(-iA)sin(kr-A)/(kr)=I0+s0 with the stated outgoing s0. Its singularity is inside both balls. The two zero spheres and both material-outward normal derivatives q_a=sqrt(4pi)e^(-iA)/a, q_b=sqrt(4pi)e^(-iA)/b are correct. Strict nesting persists under small normal graphs. No field is evaluated inside the inner material or analytically continued through it.

2. **High multiplicity.** Independently expanded h3=e^(it)[t^3+6it^2-15t-15i]/t^4. Exact polynomial multiplication gives Im(P(B)conjugate(P(A)))=-(B-A)[6(AB)^2+45AB+225-15(B-A)^2]. The selected AB makes this zero and e^(i(B-A))=1. The nonzero Wronskian proves a genuine degree-three radial shell mode; its seven real spherical harmonics and the radial mode give dimension at least eight. The text correctly avoids claiming these exhaust E. The independent standard-library polynomial script and rational bounds are preserved in `r4_high_e_check.py` and `.log`. They confirm B^2<56 under the explicit elementary pi bounds; no numerical eigenvalue fitting is used.

3. **Actual domain derivative.** Independently read Kirsch1993, Theorem2.1, its full proof in section2 and Remarks(a),(b), from the primary article extracted in the workspace. Its real-deformation Dirichlet formula and local exterior convergence apply to these smooth balls. Integrating over the compact sphere gives the radial Herglotz version; varying incidence contributes the actual response to I'_0 and has zero base-boundary trace. The repaired local C^m incident topology is sufficient. Therefore v_j=-h_j q_j on each reference wall and v_j=I'_0+s'_j with s'_j outgoing are genuine physical derivatives. Equality for every t can be differentiated on a fixed far annulus; continuation then identifies the two derivatives on r>b. The inner derivative is physically defined across r=b, justifying its second trace.

4. **No deletion of E.** Because both h_j are real and the base normal derivatives have the same constant phase, w=Im(e^(iA)v_1) has zero values on both walls. The radial energy inequality excludes every l>=7 from E. It does not exclude or project out the low nonradial modes. Each excluded coefficient vanishes throughout the shell, and the radial ODE extends that vanishing to all r>a. Thus w has finite angular support on the actual whole exterior and is O(1/r); no outgoing condition is imposed on this real field.

5. **Nonzero plane contradiction.** The actual derivative has w=Im(e^(iA)beta p_d)+O(1/r), because smooth Herglotz waves and the outgoing derivative decay as O(1/r). A sequence on the d-ray makes the leading term equal |beta|. This contradicts finite-angular O(1/r) decay. The optional all-mode divergence calculation independently has the correct parity condition; the revision correctly names its unnormalized amplitude a_infinity and F=4pi a_infinity, and projects each fixed degree before taking the far-radius limit.

No unsupported geometry, physical-source, quantifier or high-E implication was found in the frozen C1 proof.

## Old simple-E redundancy and precise increment

The original pi-gap seed has k^2 as the first simple full shell eigenvalue, not just a simple radial eigenvalue. This is stated and proved in `phase_066/SUBMITTED_PROOF_REQ2.md`, section1, using the interval Poincare inequality and positive angular potential. Its section6 explicitly identifies the old simple-shell constant-phase contradiction and its persistence in a small graph neighborhood. Therefore the earlier pi-gap C1 calibration should not be counted as the main mathematical increment.

The selected 2pi-gap high-E seed avoids that specific reduction: its shell contains a seven-dimensional degree-three sector, so E=1 cannot be used. The argument's distinct step is the finite angular support of the phase-imaginary physical derivative in the exact spherical shell, followed by its incompatible plane tail. This remains dependent on the radial constant-phase seed. It supplies neither a static uniqueness theorem for nearby arbitrary shapes nor a classification of all high-dimensional eigenspaces.

## Limitations and next review obligation

No original same-data pair is assumed reachable from this auxiliary seed. The theorem does not exclude flat activation, nondifferentiable motion, a different initial field, or a distant disconnected route. The actual incident field at the seed is not the original unit plane. A finite-order activation extension cannot cite first-order Kirsch alone: it needs C^N actual Eulerian field jets, boundary chain rules and a finite-angular induction. That extension is separately assigned and is not accepted by this report.

The first original open arrow remains an incidence-specific static exclusion or exact physical construction for an arbitrary unchanged admissible pair under the coefficient-one plane. This C1 return obstruction does not close it.

## Source and reproducibility

Primary source: Andreas Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems 9 (1993), 81–96, DOI 10.1088/0266-5611/9/1/005; paper_id Kirsch1993DomainDerivative; theorem_id Theorem2.1 and Remarks(a),(b); no arXiv id. Native theorem retrieval returned no applicable scalar improvement; its raw output is `R4_REVIEW_SEARCH_RAW.json`. Existing local primary PDF/text were read; no package or runtime was installed. The independent polynomial/rational script uses the prescribed existing Python interpreter. No verifier or formalization was invoked by this reviewer.
