# Verification result

Terminal verdict: `PROVED`.
Native proof verdict: `correct`.
Run: `20260909T020023Z_09f6ad23641d`.
RH_MODE: `AUDIT_RH`.
Model policy: `gpt-6-astra / ultra` for the root verifier and both mathematical subauditors.

The submitted bounded-annular analytic realization theorem passes. There are no critical errors or gaps in the main argument or its required canonical seed and deterministic recursion dependencies. This is a scoped mathematical audit result; no repository claim ledger, canonical state, Git branch, publication, or original Goal was changed.

## Statement and hypotheses checked

At wavenumber one, a and b are the first two positive consecutive zeros of spherical j1. The base field is j1(r)(theta_x+i theta_y). The actual first, second and third total fields and graph coefficients are fixed. In particular U1=Wp-U0, the total U2 and U3 have zero regular degree-one coefficients, and the actual cubic h_R includes 2f_R g_R/R-(8/R^2-1)f_R^3/6.

For n>=4 the one fixed prefix recursion sets the outer graph coefficient to zero, the inner coefficient in the specified real five-dimensional Q, and the total regular degree-one field coefficient to zero. The whole formal boundary coefficients vanish. These facts were reconstructed from the accompanying proofs, not taken from earlier verdicts.

Under exactly these conditions, the proof establishes a unique local analytic beta(t)=O(t^4) and a nearby complex annular Dirichlet Helmholtz field with the exact prescribed Cauchy gauge. Its real and imaginary parts are independent. The base multiplicity is three, and the deformed multiplicity is at least two. Every graph coefficient and physical Eulerian coefficient is the fixed canonical coefficient. The material pullback is analytic in every fixed smooth norm; a fixed interior band has a common parameter radius for all fixed seminorms, while the physical radius on a general compact may depend on that compact.

The consecutive radii, the real Q restriction, complete whole-boundary identities, total-field normalization and exact gauge are all used. Entire/outgoing extensions are stronger than the spectral construction itself needs, but they establish the actual canonical seed and the validity of its finite moving-shell flux calculation. They are not hidden global analyticity assumptions.

## Main proof, in textual order

1. **Exact seed.** The incident/outgoing algebra gives (alpha+i beta)j-i beta h=alpha j+beta y. Thus zero regular total degree-one coefficients do not imply zero incident coefficients. The root radial ODE gives exactly the quadratic and cubic Taylor terms. The full cubic outer graph is retained even though its auxiliary eta_b is zero.

2. **Base eigenspace.** The positive finite Hankel-square polynomial strictly increases from degree one to each degree l>=2. Its reciprocal is the outgoing phase derivative. The degree-one phase advances pi between a and b, whereas every higher-degree phase advances strictly between zero and pi, excluding all additional resonances. The degree-zero determinant is nonzero because pi<b-a<3pi/2. The root Wronskian handles degree one. This proves the exact three-dimensional real kernel and its stated normalization.

3. **Analytic spectral frame.** Small real radial displacements give the actual closed-domain diffeomorphism. The Jacobian-weighted pullback produces the stated Dirichlet form. The fixed weak inverse is analytic; compact embedding gives compact C_z. A common L2 contour yields the rank-three Riesz projection. Its Gram matrix gives a real orthonormal analytic frame without selecting individual eigenvectors at a multiple eigenvalue.

   The common smooth-norm neighborhood is justified: choose one complex neighborhood with the weak inverse, strong ellipticity, Dirichlet boundary condition and isolated contour. At every point in it, regularity upgrades that same inverse to every fixed H^s. Local Banach analytic inverses in each norm agree with the common weak inverse, so they patch on the original neighborhood. The identity P_z=C_z^m R_(m,z), with the contour excluding zero, supplies arbitrary regularity. Bounds may depend on the spatial order. Real-parameter adjoints are extended by bilinear transposes, not conjugation of the parameter. The matrix B=(E* C E)^(-1)-2I has exactly (A-1)E=EB.

4. **Cauchy gauge.** The outward radial Wronskian pairing gives +1 on j1 Y_i and zero on y1 Y_i; other degrees are orthogonal. G_0=sqrt(4pi/3)/sqrt(H) I is invertible. The fixed identity band makes the off-constraint pairing analytic by fixed traces. Off-constraint frame columns need not solve scalar Helmholtz. Surface independence is used only after Bc=0; the cofactor formula also has the correct normal-area and gradient transformations.

5. **Moving coefficient plane.** A(t) uses the actual total seed, with its zero quadratic and cubic gauge terms. The coefficient c=G^(-1)A is analytic and has independent real and imaginary vectors. Real analytic Gram-Schmidt gives the two-plane and its oriented orthogonal frame.

6. **Five constraints.** For real symmetric B the listed five entries of O^TBO vanish exactly when B kills the real and imaginary coefficient vectors. At the base all O derivatives are multiplied by B_0=0. Green's formula gives the negative normal-displacement Hadamard form; the inner normal makes the displayed radial contribution positive. The second/fourth spherical moments give exactly the invertible five-by-five matrix. The ordinary analytic IFT constructs the exact field and graph branch before any assertion about its higher Taylor coefficients.

7. **Difference-order uniqueness.** Green pairings force P1(Psi h)=0. The five projections are Psi, (2/5)bar(Psi), (2i/5)bar(Psi), (2/5)theta_z and (2i/5)theta_z. They are injective on the real Q. Thus h=0, and the base kernel plus zero Cauchy gauge forces V=0. This is a uniqueness lemma, not an assumption of solvability for arbitrary data. No polar division occurs.

8. **Every coefficient.** Finite material-to-Eulerian chain rules give smooth coefficient fields up to the reference boundary. At each difference order the only new trace terms are Uhat_n(R)+kappa_R Psi rhohat_(R,n); every other term uses the already matched prefix. The outer difference is zero and the inner difference belongs to Q at every order, including the first three. The lemma proves all coefficients agree and beta_1=beta_2=beta_3=0.

9. **Convergence and local uniqueness.** The analytic material series converges in every fixed norm. On the fixed middle band it is the physical series. For any other interior compact, narrower boundary collars leave a band containing that compact and the same gauge sphere fixed. Repeating the construction gives physical analyticity there. Any nearby exact eigenvalue-one field belongs to the original isolated cluster, and its gauge forces its coefficients. Original IFT uniqueness therefore identifies the different-cutoff germs. This proves the exact radius qualifications and the claimed local uniqueness.

10. **Scope.** No step requires exactly two eigenfunctions, global incident/outgoing analytic convergence, a coefficient-one plane wave at nonzero parameter, or continuation to parameter one.

The independent detailed second check is in [spectral_audit.md](spectral_audit.md). Its seed inputs have been discharged by the checks below; it is not left as a conditional final verdict.

## Canonical carrying dependencies

The finite-order companion was checked in its textual order: angular algebra and factorial coefficients; complete radial estimates and reverse finite-Hankel dominated convergence; all-degree determinant signs and tail bounds; entire/outgoing interpolation; the finite load and moving flux; the actual exterior error estimate; and each separate endpoint polynomial. It proves each fixed finite N with its own small interval and constants.

The direct cubic construction retains every cubic Taylor term, including the actual interpolation derivative Wp-U0 and the complete h_R. Its moving flux uses actual inward collars and its first nonzero trace order. The real rank-five correction includes both real m=0 components, while flux gives reality of delta_plus. The quadratic construction likewise retains g_R=h_R^(2)+f_R+f_R^2/R and distinguishes total from incident normalization.

The first-order M33 construction was checked from the exact angular commutator and its tridiagonal tail-sum reduction through the infinite inverse and polar reconstruction. The two low rows are recovered by residuals tending to zero. The finite block inverse and the all-tail bounds are distinct evidence: the analytic estimates include every omitted finite-to-tail entry and every infinite row, giving the actual convergent Neumann inverse.

A fresh execution of the supplied 768-bit Arb/Acb certificate passed. Its parsed output agrees with the submitted certificate, including all 128 inverse row-sum enclosures. The finite replay is not the proof of the infinite tail. The all-tail inequalities were verified separately in the written argument.

The physical fixed-domain form is invertible at the reference balls despite their interior eigenfrequencies. The shifted form, compact mass term, positive imaginary outgoing DtN multipliers, Cauchy uniqueness and small perturbation inverse give the uniform direct estimate. Rough-trace outgoing extensions and matching Cauchy traces justify the artificial-sphere gluing and strong Taylor remainders. The curved-incidence supplement correctly retains the generally nonzero -epsilon^3 v2 remainder of the endpoint-preserving cubic incident path.

M55 Sections 1-3 use precisely one recursion without a final-N parameter. They establish the single canonical jet and its actual field classes. Its later Borel-family theorem is not needed for the new analytic proof. Likewise the unrelated reflected-sector/Watson and older paired-block conclusions in preserved historical text are not dependencies or conclusions of this verification.

The detailed dependency audit and replay instructions are in [seed_audit.md](seed_audit.md).

## Accompanying nonlinear and linear diagnostics

The nonlinear angular countertest also passes within its stated scope. Full angular multiplicity is included in the addition-formula proof that A1 data extend holomorphically to the complex quadric. Neither canonical K_R is identically zero, by the full first-order equations and a large-degree contradiction. The explicit C* latitude curve gives finite nonzero roots of the additive radius. Their true pole multiplicities cannot be canceled by an entire incident composition, and the real-latitude identity theorem prevents a different global holomorphic extension.

The exponential-radius composition is holomorphic but its exact selected points give R^(-1)exp(R exp(x)-x) with angular norm O(x). This exceeds every finite order/type bound. The zonal Taylor coefficients and the exact weighted monomial norm show zero radius for every fixed finite A,p>0. These are failures of the stated open product-domain maps or norms, and do not imply nonexistence of a constrained solution manifold.

The separate linear diagnostic passes as well. The four normalized rescalings are T/b, Ta/b^2, Ta and Ta^2/b. Finite compatible modes contribute bounded finite-dimensional terms. Supergeometric data give supergeometric alpha/E and beta D, and beta/E=(beta D)/(D E) is controlled too. The complex-radius outgoing bound follows from the exact finite Hankel polynomial, independently of the real-axis square-modulus identity. Full angular multiplicity is harmless under these supergeometric estimates.

The real analytic shell counterexample has F_a=0 and F_b coefficients eta^l for l!=1. Its alpha_l/E_l is eventually positive and asymptotic to (eta/b)^l. Uniqueness of the entire/outgoing radial split forces incident alpha_l+i beta_l. On a fixed real sphere r>b/eta those coefficients fail even to tend to zero, contradicting continuity of a putative entire incident. This does not claim A1 is necessary for global entire extension.

These detailed checks are persisted in [statement_checks_snapshot.json](statement_checks_snapshot.json). The submitted 3366 finite rational checks are reproducibility material, not substitutes for the analytic arguments, and were not used as infinite evidence.

## External references

For each cited formula or external theorem actually used, the required arXiv theorem search was performed first. The returned statements did not match; this was treated as a retrieval nonmatch, not as evidence that the cited result was false. Built-in web checking then matched the primary sources and compared their conventions and assumptions.

- The spherical Hankel coefficient identity and initial formulas agree with [DLMF 10.49](https://dlmf.nist.gov/10.49). Its algebraic square formula is used as a modulus square only on the positive real axis.
- The outward radial gauge and root identity use the sign in [DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1).
- The derivative recurrences agree with [DLMF 10.51](https://dlmf.nist.gov/10.51), and the complete regular/singular power series agree with [DLMF 10.53](https://dlmf.nist.gov/10.53).
- The associated-Legendre signs were checked against the Ferrers convention in [DLMF 14.7.8](https://dlmf.nist.gov/14.7.E8).
- [Kirsch, Theorem 2.1](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf), printed pp.83-87, supplies the sound-soft first boundary derivative under real C2 deformations. The supplied smooth radial maps meet those hypotheses. The proof's extra incident variation and stronger smooth-norm conclusions are justified by its explicit fixed-domain arguments and addenda.

The full reference comparisons, including the original queries and rejected retrieval matches, are in [reference_checks_snapshot.json](reference_checks_snapshot.json) and [arxiv_reference_search.json](arxiv_reference_search.json).

## First unsupported line and limitations

First unsupported implication within the submitted annular theorem and the audited required dependencies: none.

The analytic annular field is not thereby decomposed into incident and outgoing families with a common global analytic parameter radius. No exact original fixed-plane scattering pair, endpoint continuation, or unrestricted inverse-obstacle uniqueness result follows. Those additional statements are outside the theorem and remain unresolved.

## Reproduction and output boundary

The exact submitted packet is [prompt.md](prompt.md), with its hash included in CHECKSUMS.sha256. Read the main Sections 1-10 in order and reconstruct its dependencies from the accompanying sources, using the supplied coefficients rather than earlier verdict labels.

Replay the finite certificate with the already installed interpreter and a fresh output path:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T020023Z_09f6ad23641d/seed_certify_complex_dipole.py' --output 'results/20260909T020023Z_09f6ad23641d/seed_certificate_replay_repeat.json'
```

The completed replay is preserved as seed_certificate_replay.json, with raw process output in seed_certificate_replay.log and the parsed comparison in seed_replay_comparison.json. No runtime or package was installed, replaced or upgraded.

There are 28 persisted statement-check records, six matched external-reference records and zero failed-check records at synthesis. The native JSON is verification.json. STATE_DELTA.json records only this isolated audit; DEPENDENCY_GRAPH.mmd records the proof dependencies. Checksums cover completed artifacts and the exact input, excluding the live native log and the checksum file itself.
