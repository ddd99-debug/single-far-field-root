PROVED

Scoped independent verification of run 20260917T124625Z_00b9e2e98b53. This lane verdict concerns only the submitted theorem (A)–(C). The verifier JSON verdict is correct. No canonical claim state is modified or promoted.

RH_MODE = AUDIT_RH. Mathematical reviewers: gpt-6-astra / ultra. Allowed visibility: the supplied statement/proof, current contract and skills, and independently retrieved primary sources. No predecessor verdict was used.

Theorem statement: Fix the original k>0,d and coefficient-one plane exp(ik x dot d). There exists c_*>0 such that, for the closed disk Gamma_a in x dot d=0 with 0<ka<c_*, its genuine finite-energy outgoing sound-soft total field has:
(A) Re U_a>0 on the entire exterior plane; nonzero scattered field; no smooth admissible solid compactly containing the disk has this field zero on its whole boundary or shares its full complex far field. The whole-wall constraint is integral_{(D intersect plane) minus Gamma_a} Re U_a=0.
(B) Actual zero-extended total fields of oblate spheroids E_e converge strongly in H1 on a containing ball to the screen field, with all exterior derivatives and full far fields, also for admissible incident fields converging to p on complex compact sets. This excludes nested two-whole-zero-wall pairs whose separated outer boundaries converge uniformly by embeddings to a smooth admissible boundary strictly enclosing the disk.
(C) F_0(rho)=1-(2/pi)arcsin(1/rho); partial_kappa F|_0=-(2i/pi)F_0. Compact-set analytic frequency dependence and whole-plane uniform continuity hold, but F_kappa-F_0 is not differentiable at0 in L-infinity of the exterior plane.
The original physical problem, all-frequency sign, and unrestricted global endpoint sequences remain unresolved.

Hypotheses and interpretation:

- Fixed original k>0 and incidence direction d (unit direction as required by the plane-wave Helmholtz setting).
- Coefficient-one plane exp(ik x dot d); circular closed disk in its perpendicular plane; dimensionless 0<ka<c_*.
- Screen field is finite-energy locally, outgoing scattered field, whole zero screen trace.
- Whole-wall exclusion concerns bounded open one-sided smooth admissible solids with screen compactly inside; far-field consequence uses connected exterior from original admissibility.
- Approximants are the specified oblate spheroids; varying incident fields are Helmholtz incident fields; outer boundaries assumed uniformly convergent by embeddings and separated.
- Frequency analyticity is local near zero on each fixed exterior compact; global uniform continuity is for real frequency approaching zero.

Proof and dependency audit, in submitted order:

Section 1, trace space and disk-edge capacity

1. The weighted one-dimensional inequality yields planar H^(1/2) trace after tangential Fourier integration.

2. Restriction to the open disk is continuous, so V_Gamma is closed; the H1 representative has matching two-sided traces.

3. The logarithmic tubular cutoff has energy O(1/log(1/delta)); Section 7 supplies the promised capacity/density details.

Section 1, equations (1)–(4): full sphere DtN operator

1. The factorial Hankel formula agrees with h_0=-i exp(iz)/z and h_1=-exp(iz)(1+i/z)/z; factoring the highest inverse power yields the stated B_l.

2. Each coefficient product is between 0 and 1, giving a common zero-free complex disk and uniform B_l, B_l' bounds.

3. The logarithmic derivative gives equation (2); uniformly bounded diagonal perturbations are bounded H^(1/2) to H^(-1/2), and uniform complex bounds give operator analyticity.

4. The Wronskian sign is positive; Im(k h_l'/h_l)=1/(k R^2 |h_l|^2).

5. The product-error bound yields B_l=exp(-iz)+O(1/l) on compact z sets; radial factors then give exterior Sobolev convergence and factorial far-field smoothing.

6. Zero far field forces every spherical coefficient to vanish, followed by analytic continuation; the entire outgoing/static uniqueness arguments have the required boundary signs.

Section 1, equations (5)–(6): variational construction

1. The trace/right-inverse collar estimates and Poincare modulo constants establish coercivity on the whole H1 ball.

2. The a_0-relative perturbation has uniformly small norm on every closed subspace; its Neumann series gives uniform solvability and local frequency analyticity.

3. The right-hand functional is precisely partial_r p-Tp; hence the outgoing continuation is for U-p, not for U.

4. Testing away from Gamma yields Helmholtz and collar tests give the exact exterior DtN matching.

5. Fixed-domain elliptic estimates and the full radial expansion transfer H1 convergence to all derivatives on exterior compact sets.

Section 2: distributional source, outgoing representation, and symmetry

1. Since the total field solves Helmholtz off Gamma, its compactly supported distribution M lies in H^-1 and depends analytically on kappa.

2. With (Delta+kappa^2)G=-delta, the sign s=-G*M is correct; the residual is an entire outgoing homogeneous solution and vanishes.

3. The cutoff kernel has source-variable H1 norm O(1/|x|), uniformly on the real small-frequency interval; thus the tail estimate applies in every direction.

4. Rotational uniqueness implies axisymmetry. Subtracting the entire odd incident part i sin(kappa z) leaves the even-incidence problem, whose uniqueness forces an even scattered field.

5. Consequently partial_z U=i kappa on the exterior plane; this uses the actual field and retains its source.

Section 3: static normalization and disk source

1. The displayed oblate metric gives Delta f=((1+xi^2)f')'/(xi^2+eta^2); the proposed potential is harmonic, has trace one, and decays.

2. The square-root edge singularity is locally finite energy, allowing static uniqueness.

3. At z=0 and rho>1, xi=sqrt(rho^2-1), so arctan(1/xi)=arcsin(1/rho).

4. Expansion at rho=1+x gives the stated positive coefficient 2 sqrt(2)/pi.

5. The two normal derivatives of U_0 have opposite signs and jump 4/(pi sqrt(1-rho^2)); integrating over the unit disk gives mass 8, consistent with the far-potential coefficient 2/pi.

Section 4, equation (12): square-root edge chart

1. The map (b,c)->(rho,z)=(1+b^2-c^2,2bc) has conformal metric 4(b^2+c^2)I, and carries the two screen faces to b=0.

2. The cylindrical first-order term becomes grad r/r; conjugation by sqrt(r), with Delta r=0 and |grad r|^2=4(b^2+c^2), gives exactly the displayed smooth even potential.

3. Axisymmetric three-dimensional energy is equivalent to meridian energy near rho=1; conformal invariance controls transformed gradients.

4. Zero traces at both ends of each semicircle supply angular Poincare, giving unweighted L2 control and H1 convergence despite the degenerate Jacobian.

5. Odd reflection of a zero-trace H1 solution across b=0 satisfies the weak equation; local elliptic bootstrapping gives H3 and hence C1 convergence.

Section 4, equations (13)–(14): positive trace and edge bounds

1. The static expansion fixes partial_b w_0(0,0)=2 sqrt(2)/pi>0; C1 convergence gives a uniform positive real derivative on a short b-axis segment.

2. Integrating from the actual zero trace proves positivity arbitrarily close to the edge.

3. Compact-annulus convergence and the uniform far-plane bound cover the rest of the entire exterior plane.

4. The same decomposition proves global uniform continuity at zero for real frequency.

5. C1 regularity in the square-root chart gives |U|=O(sqrt(q)) and |grad U|=O(q^(-1/2)); thus the energy-flux product is uniformly bounded near the circular edge.

Section 5, equations (15)–(16): complete-wall flux

1. Positive regular heights avoid the screen and give a piecewise smooth domain for Green's identity.

2. The volume energy is real; the complete curved-boundary term is zero because the actual full trace vanishes there.

3. At points in the plane away from the boundary, set membership stabilizes. At limiting boundary points, the smooth zero field makes the product vanish regardless of membership.

4. On the disk interior the zero trace kills the limit; near the edge equation (14) gives a uniform integrable bound. Dominated convergence therefore survives tangent or planar boundary patches.

5. The exterior-plane normal derivative is i kappa, so the imaginary bottom flux equals -kappa Re U.

6. Compact inclusion of the disk in D supplies a positive-area planar neighborhood outside the disk; strict positivity contradicts the exact zero integral.

7. The same-far-field implication uses Rellich and the connected exterior required by original admissibility, and reaches every smooth boundary component accessible from that exterior. Nontrivial scattering follows from the nonzero incident disk trace.

Section 6, equations (17)–(19): first frequency derivative and uniform-norm obstruction

1. Differentiating the compact-source formula at fixed x gives -i M_0(1)/(4pi)-G_0*M'_0; the static source mass is 8.

2. Subtracting iz from U'_0 removes the derivative of the incident field. Adding (2i/pi)U_0 cancels the remaining constant at infinity.

3. The resulting H is a decaying finite-energy harmonic field with zero screen trace; static uniqueness forces H=0.

4. Restriction to z=0 gives F'_0=-(2i/pi)F_0.

5. Any L-infinity derivative must agree almost everywhere with the established compact-uniform derivative, as can be checked by integrating against compactly supported tests.

6. For each fixed positive kappa, the difference quotient tends to zero as rho tends to infinity, whereas the candidate derivative tends to -2i/pi. Continuity makes the lower bound 2/pi valid for essential supremum as well.

7. This establishes failure of differentiability without asserting failure of trace positivity at larger frequency.

Section 7: shrinking spheroids, density, Galerkin convergence, and outer walls

1. V_e is contained in V_Gamma because interior zero values force zero planar trace at every disk-interior point; weak limits remain in the closed screen space.

2. Truncation controls multiplication by the logarithmic edge cutoff; its squared gradient norm is O(1/log(1/delta)), while the removed region shrinks.

3. Away from the removed edge, zero extension of the two zero-trace half-domain restrictions is H1. Translating away from the plane and mollifying below that separation gives approximants vanishing near the remaining disk.

4. A finite partition with a component separated from Gamma preserves this property; compactness and shrinking E_e place each approximant in V_e eventually.

5. Uniform coercivity and the correctly oriented Galerkin orthogonality give the stated Cea estimate and strong H1 convergence of actual zero-extended fields.

6. Convergent Helmholtz incident fields on complex compact sets have convergent value/normal-derivative sphere data; uniform inverse bounds transfer the conclusion.

7. Local elliptic estimates and the full outgoing expansion give all exterior derivatives and full far fields.

8. Uniformly converging outer-boundary embeddings lie in one compact set separated from Gamma; eventually also separated from E_e. Uniform field convergence transfers each whole zero trace to the limiting forbidden wall.

Section 8: coarse no-wall antecedent and scope

1. The uniform tail bound and |p|=1 force every possible whole zero wall into one fixed ball.

2. A bounded open solid whose whole boundary lies in that ball also lies in the ball.

3. The field restricted inside that solid and extended by zero has zero solid boundary and zero screen trace, hence lies in H1_0 of the ball. Testing the weak equation against it retains the source but annihilates it by the zero screen trace.

4. The function is nonzero by unique continuation. The elementary cube Poincare bound excludes its energy equality at small kappa.

5. The original endpoint-sequence requirement and all-frequency positivity are explicitly outside the proved scope.

Section 9: logical role of primary-source grounding

1. The cited planar single-layer theorem is used only to identify a quadratic-form coercivity statement, not as a proof of pointwise positivity.

2. The Mosco citation is antecedent context; Section 7 supplies the specific approximation argument independently.

3. No predecessor verdict, phase028 criterion, or claimed earlier inspection supplies a premise for (A)–(C). Exact bibliographic and contextual verification follows in the reference phase.

This interim reference status was resolved by the subsequent Section 9 verification record.

Section 10: restoration of original scale and incidence

1. With unit direction d and orthogonal O e_z=d, x=a O y gives kappa=ka and exactly coefficient-one exp(ik x dot d).

2. The Laplacian, scattered outgoing amplitude, normal derivative, and planar measure scale by a^(-2), a, a^(-1), and a^2 respectively.

3. The flux constraint therefore contains physical k; rigid scaling preserves the actual obstacles, whole traces, and connected exteriors.

4. The zero-frequency test is dimensionless and is compatible with fixed original k by changing a.

Finite algebra code and repeated final scoped statement

1. The rational polynomial assertions encode Delta rho=0, |grad rho|^2=4(b^2+c^2), conformality, and determinant 4(b^2+c^2).

2. The displayed code does not computationally verify a field, a source mass, a positive c_*, or the frequency obstruction; the prose correctly places those conclusions in the analytic proof.

3. The repeated statement maps (A) to Sections 1–5, (B) to Section 7, (C) to Section 6, and physical scaling to Section 10 without enlarging scope.

Section 9: completed independent reference verification

1. All three cited theorem/lemma statements were queried through search_arxiv_theorems first.

2. Theorem 1.7 matched directly; the two retrieval misses were resolved by primary arXiv/publisher text, not treated as evidence of falsehood.

3. Exact formulas, hypotheses, function-space definitions, and the restricted downstream use all agree.

4. Claims about prior author inspection were not used as mathematical evidence.

Finite algebra check: independent rerun

1. The exact rational polynomial assertions pass. Gauged potential, mass, and edge derivative printed as strings are justified analytically, not certified by these assertions.


External dependencies:

Section 9: CWH2015 Theorem 3.1

The paper's screen is bounded and relatively open in the plane; phi is C_c^infinity on that open set. Use the open unit disk and its zero-extended densities; the physical obstacle is its closure. The outgoing square-root branch, unitary tangential Fourier convention, and conjugate-linear test pairing agree. Fourier potential multiplier and quadratic form agree exactly with the submitted formulas. These are not pointwise sign results; the proof does not infer positivity from them.

Source: [Section 9: CWH2015 Theorem 3.1](https://arxiv.org/html/1407.6863v2). Anchors: Section 2.1, equations (26), (29), definitions of H^s and Htilde^s; Theorem 3.1, equations (31), (33), (36), and proof.

Section 9: CWH2015 Theorem 1.7

k is positive and real. The form is on Htilde^(-1/2)(Gamma), the closure of C_c^infinity(Gamma) in ambient H^(-1/2); its k-norm uses (k^2+|xi|^2)^(-1/2). The dual target is restriction H^(1/2)(Gamma). The arXiv theorem-search result and primary text match the constant 1/(2 sqrt(2)) and all quantifiers. Splitting real evanescent and imaginary propagating contributions independently verifies the inequality. No all-frequency pointwise positivity or BVP-equivalence assertion is imported.

Source: [Section 9: CWH2015 Theorem 1.7](https://arxiv.org/html/1407.6863v2). Anchors: Theorem 1.7, equation (15); Proof of Theorem 1.7, equation (53).

Section 9: Chandler-Wilde–Hewett–Moiola–Besson 2021, Lemma 2.5

Closed linear subspaces of a Hilbert space converge by strong recovery sequences and weak subsequential limits. The continuous sesquilinear form is compactly perturbed coercive and invertible on the limit subspace; eventual uniform invertibility and strong convergence for fixed dual data follow. The cited Mosco stability mechanism exists with those assumptions. The submitted proof instead proves uniform coercivity on the whole ambient space and its own recovery sequence/Cea estimate, a stronger sufficient setting. No unsupported transfer from planar-screen approximation to solid obstacles is made.

Source: [Section 9: Chandler-Wilde–Hewett–Moiola–Besson 2021, Lemma 2.5](https://link.springer.com/article/10.1007/s00211-021-01182-y). Anchors: Definition 2.2; Lemma 2.5 and complete proof; Remark 2.6.


Independent review: one helper independently reconstructed Sections 1–4, and another Sections 5–8 and 10. Both reported empty critical-error and gap lists. The root verifier separately reconstructed the argument; agreement was not substituted for proof.

First unproved or false line within (A)–(C): none identified.

Scope limitations: the conclusion is a local mathematical audit of this small-frequency screen theorem. It does not create an admissible solid counterpair, an endpoint sequence, an explicit numerical c_*, a Lean certificate, or a theorem of all-frequency positivity. No prior phase claim was audited or promoted.

First open arrow for the original problem, retained as an out-of-scope boundary: construct an actual coefficient-free endpoint-approaching two-whole-wall sequence with the retained geometry required by the stated phase028 criterion. This audit does not assert such a sequence exists.

Reproducibility:

1. Read the frozen prompt.md and the complete statement_checks/reference_checks memory snapshots in this directory.
2. Repeat the theorem-search queries in arxiv_search_raw.json; compare exact statements, definitions, and proof passages at the primary-source links above. A retrieval miss alone is not a mathematical refutation.
3. Execute the existing interpreter only:

`& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260917T124625Z_00b9e2e98b53/submitted_check.py'`

The raw process output is check_stdout.log (exit code 0); check.json records the exact polynomial assertions. Printed claims about the gauged potential and static constants are analytically verified in the audit, not proved by the code.

4. Compare verification.json with the strict rule: correct iff both critical_errors and gaps are empty.
5. Validate each listed artifact against CHECKSUMS.sha256. No installs, runtime changes, Git changes, B-side mutations, publishing, merges, or Goal operations were performed.
