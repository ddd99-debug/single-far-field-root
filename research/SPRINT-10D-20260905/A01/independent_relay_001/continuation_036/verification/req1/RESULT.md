# Verification result

Run: `20260913T035943Z_0942146707ca`

Terminal verdict: **PROVED**, limited to the supplied scoped theorem. The required verification JSON verdict is `correct`: no critical errors or gaps were found.

RH_MODE: `AUDIT_RH`. History visibility was limited to the submitted statement and proof, verification instructions and skills, this run's records, and the cited primary source. The root and both supplemental mathematical auditors used the inherited `gpt-6-astra / ultra` configuration. The root reconstructed the argument independently; agreement between reviewers is not proof evidence.

## Statement and hypotheses

The audited theorem is **Exact physical compatibility space and a finite-control continuation test**. It identifies the entire continuous real annihilator of the actual two-wall derivative with the subspace Z_U of the complete shell Dirichlet eigenspace, proves injectivity and the finite real codimension of the range closure, establishes the stated phase and auxiliary-base applications, and proves nonclosedness and the finite-control obstruction to Fredholmness in the specified norms.

The hypotheses remain those submitted: k > 0; bounded, smooth, one-sided obstacles with connected exteriors and closure(D_a) contained in D_b; an actual nonzero total Helmholtz field U = q + s on the connected inner exterior, with entire q, outgoing s and zero values on both whole walls; real H^(1/2) wall velocities; complex L2(S2) Herglotz parameters; actual outgoing propagation and actual normal factors; and target H^(1/2)(Gamma_b; C) viewed as real. Components are allowed. Multiplicity two is imposed only in its conditional application. Im zeta is nonzero for the explicit auxiliary base.

## Sequential deductions and evidence

1. **Section 0.** The smooth normal factors are bounded Sobolev multipliers. The derivative signs agree with differentiation of the inner Dirichlet condition and outer evaluation. The use of a bounded extension to rough velocities does not assume these velocities themselves define nonlinear smooth obstacles.

2. **Section 1, radial foundations.** The series, Wronskian and spherical outgoing DtN eigenvalues have the stated signs and normalization. In particular, the imaginary part of each DtN eigenvalue is positive. For integer m >= 1, l >= 1, the lower bound m|2l-2m+1| >= l validates the large-degree y-series estimate. The logarithmic derivative remainder is O(1/l) on fixed positive compact intervals.

3. **Section 1, convergence and inverse.** The outgoing polynomial estimates yield a uniform geometric majorant C(R/R1)^l for the normalized far-field series when r >= R1 > R; fixed derivatives cost polynomial factors. The shifted coercive form and compact perturbations are valid in the stated trace spaces. The positive imaginary boundary form kills the homogeneous kernel, and continuation gives the actual exterior inverse without an interior nonresonance assumption.

4. **Section 1, regularity and topology.** Wall separation makes E smoothing at the outer wall; Herglotz integration and the same inverse make T smoothing. Both are compact into the target space. Compact Dirichlet resolvent and boundary regularity give finite-dimensional smooth V. Each shell component reaches an open outer-wall patch: otherwise it would form a bounded component of the connected inner exterior. Zero extension across a smooth patch with zero Cauchy data justifies continuation without an analytic-wall hypothesis.

5. **Section 2.** An H^(-1/2) surface density defines a continuous H1 test functional, so the established inverse constructs the required outgoing source. Its fixed-normal derivative jump is exterior minus shell = -g. Bilinear Green identity and the plane/outgoing Wronskian yield the stated positive far-field formula. Vanishing far field and connected outer exterior produce a shell eigenfunction with g = partial_nu_b psi. Conversely, its zero extension has exactly the required surface source. This proves the complete complex incident annihilator.

6. **Sections 2--3.** Complex incidence parameters turn real annihilation into complex annihilation, and conjugation preserves V. The inner shell normal is -nu_a, giving the equal signs in equation (10). Arbitrary independent real velocities impose exactly both pointwise whole-wall conditions. No normal factor is divided out. Zero outer Cauchy data establish injectivity componentwise, and real Hilbert separation gives the finite codimension of the closure. Finite harmonic sums mean the union of all finite sums, with no fixed angular cutoff; density of harmonic L2 densities proves the asserted closure equality.

7. **Section 3, flux.** The shell restriction of U is nonzero by continuation. Thus iU is a nonzero eigenspace element satisfying both real constraints. Its functional is the imaginary part of the stated actual surface pairing, consistent with the derivative of shell flux.

8. **Section 4.** At complex multiplicity two, the real and imaginary parts of U form the real eigenspace basis. Expansion gives exactly equation (12). A constant projective normal direction on any open patch would give a nonzero real combination with zero Cauchy data, contradicting continuation in the connected inner exterior. The quadratic therefore vanishes identically, giving precisely real multiples of iU. A coefficient-one or nonzero-amplitude plane cannot have constant phase: its order-one oscillation along the incidence ray cannot be canceled by the outgoing field or finitely many regular multipoles, all O(1/r).

9. **Section 5, physical base.** The quadratic for T0, identities ab = T0 and b-a = 2*pi, and l=3 determinant are exact. The displayed decomposition into entire and outgoing fields is correct; j0(a) > 0 makes the scattered field nonzero. Both complete spherical boundaries vanish. The common radial derivative is -1/a^2. The k=1 normalization scales back to radii a/k and b/k for the fixed original k.

10. **Section 5, complete spectrum.** For every l >= 1, positivity of the centrifugal potential forces each nodal interval at eigenvalue one to exceed pi in length. On an interval of length 2*pi a resonance therefore has no interior zero and is the first radial eigenvalue. Strict potential comparison excludes all l > 3; comparison and the same nodal argument exclude l = 1,2. The l=0 mode is radial index two. Spherical-harmonic completeness then gives exactly one plus seven complex dimensions.

11. **Section 5, full annihilator.** Parity separates equation (14) into (15). The highest harmonic part of P3*K can vanish only if the homogeneous polynomial product is divisible by x^2+y^2+z^2. That quadratic is prime over C[x,y,z] and divides no nonzero homogeneous harmonic polynomial, so K = 0. With Im zeta nonzero, the remaining equations force c0 = i*c and H = i*c*zeta*P3. Thus all nonaxisymmetric tests also give precisely Z_U = R*iU.

12. **Section 6.** The localized oscillatory densities have bounded nonzero H^(-1/2) norm and converge weakly to zero. Multiplication by i*gamma_b on a nonvanishing patch preserves these properties after normalization, while the real outer-wall pairing vanishes exactly. The two actual compact terms make the adjoint images tend to zero. The finite-dimensional adjoint kernel from Sections 2--3 contradicts the closed-range estimate. Replacing incidence variations by any finite family remains compact; assuming Fredholmness would supply the same finite-dimensional-kernel and closed-range contradiction.

13. **Section 7 and the main theorem.** All mathematical conclusions follow with the submitted hypotheses and scope. No result about a particular residual's membership in the exact range follows from the nonclosedness proof, and none is asserted.

## External reference

The required theorem search was run first with the complete cited statement; its five results did not match. Built-in web search then located the primary article. The proposition, contextual restriction-space norm, and its proof were checked directly in [Salo and Shahgholian, Proposition 3.4](https://link.springer.com/article/10.1007/s40687-021-00294-z). The citation matches. Its density result is expressly not applied to the holed shell; Section 2 constructs the actual obstacle source duality independently. The retrieval miss is not a false-reference finding.

## Dependencies and limitations

The proof uses standard Hilbert-space duality, trace theory, compact Sobolev embeddings, smooth elliptic regularity, unique continuation, spherical-harmonic completeness, the one-dimensional variational principle, and polynomial harmonic decomposition, with the supplied local constructions and exact calculations. The dependency graph records their role. No numerical residual, finite spectral certificate, old verdict, formal build, or model consensus supplies an omitted mathematical step.

There is no first unsupported or false line within the scoped theorem. Exactly one first open arrow for the original continuation route remains:

**The verified auxiliary derivative structure -> an actual admissible whole-wall continuation reaching the coefficient-free original plane endpoint.**

The original full-class uniqueness goal remains unresolved. This is not its final nonauthor audit. Historical novelty claims and the separate phase020 inverse are not independently established here and are not dependencies of the accepted theorem.

## Reproduction and artifacts

Read the submitted proof in order and the 18 detailed statement-check records, then the two reference-check records in this run's memory. Repeat the exact determinant, nodal-interval, harmonic-product and dual-sequence deductions above; no numerical cutoff or new runtime is needed. The required `verification.json` is produced with `write_verification_output` after schema validation. Copies of the memory records are included as audit logs. `CHECKSUMS.sha256` covers the four authored result files and the copied memory records; the manifest itself and the still-open runner-owned `log.md` are excluded. There are no new computational mathematical claims requiring executable numerical source.

No canonical control files, branches, other workspaces, installations, publication state, or Goal status were changed.
