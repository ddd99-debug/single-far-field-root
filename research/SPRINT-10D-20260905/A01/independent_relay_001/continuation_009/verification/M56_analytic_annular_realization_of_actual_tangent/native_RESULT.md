# Independent verification result

Run: 20260909T002735Z_cc09b51f4648  
RH_MODE: AUDIT_RH  
Model policy: gpt-6-astra / ultra, inherited by both mathematical helpers.  
History visibility: original submitted packet, this run's existing independent audit records, and cited primary mathematical sources. Historical author/referee/native verdicts are not mathematical premises.

Terminal verdict: **PROVED**

This verdict is restricted to the submitted exact local annular realization and its stated hypotheses. The native proof-verification verdict is `correct`, written successfully by `write_verification_output` to [verification.json](verification.json). There are no detected critical errors or gaps in the adjudicated statement. This is completion of the same interrupted independent audit, not a newly initialized audit.

## Statement and hypotheses

Let a<b be the first two positive zeros of spherical j1. The generalized theorem assumes real-valued real analytic sphere functions f_a,f_b and a smooth complex Helmholtz field W1 on a neighborhood of the closed shell, with both complete traces W1(R theta)=-j1'(R)(theta_x+i theta_y)f_R(theta). It constructs the five specified inner-boundary corrections alpha_j(epsilon), analytic and vanishing through first order, while preserving the prescribed outer graph. The resulting actual annulus has an exact eigenvalue-one complex Dirichlet eigenfunction with independent real and imaginary parts, base field U0, and full Eulerian derivative W1.

The canonical instance uses precisely W1=Wp-U0=p+Vp-U0. No higher coefficient from the frozen quadratic or third-order paths is required to be preserved by the new spectral realization.

## Proof reconstruction

1. The canonical first-order proof supplies its exact all-degree commutator equations. Subtracting consecutive parity rows gives the stated tridiagonal operator H. Its two finite inverse blocks are certified by the independently executed 768-bit Arb/Acb source. The analytic bound on every tail row and both omitted finite-to-tail entries makes the full Neumann product smaller than one. This establishes a genuine bounded infinite inverse, including the low boundary rows recovered from vanishing parity residuals.

2. The actual solved-row estimate gives factorial angular decay for S,Y,BY and X. Dividing by the lower Hankel bound yields factorial-square outgoing coefficients. The complete Hankel and derivative estimates then prove smooth convergence on every compact annulus r>0. Thus the actual canonical field has the required inward collar. The polar trace reconstruction is a whole-sphere identity, with no division by the vanishing Psi.

3. The positive Hankel-square polynomial and the Wronskian show that all angular degrees l>=2 have phase increment strictly between zero and pi on [a,b]. Degree zero has nonzero sine determinant, and degree one has its single radial j1 mode. The base kernel is therefore exactly three-dimensional over the reals.

4. The explicit radial map gives fixed form domain H_0^1 and strong domain H^2 intersect H_0^1. Its coefficient power series have a valid complexification. The common small complex neighborhood retains ellipticity and the H1 inverse; Dirichlet regularity upgrades that same inverse to every fixed Sobolev order. The Riesz projection and its normalized rank-three frame are analytic in those norms. No multiparameter individual-eigenvector selection theorem is assumed.

5. Differentiating the physical frame and applying Green's identity produces the full Hadamard matrix. The inner shell normal is -theta, so inner radial displacement contributes positively. The five displayed spherical moments give an exactly invertible derivative, with determinant -2(4pi/3)(8pi/15)^4 gamma^5.

6. The actual W1 boundary equations imply B'_epsilon c0=0. Reality and symmetry eliminate all five first constraints. The difference W1-w_frame belongs to the complete base kernel. Its coefficient c1 is selected before solving the nonlinear equations. The Eulerian derivative includes both -V dot grad U0 and -(div V)U0/2.

7. Analytic Gram–Schmidt on the real and imaginary parts of c0+epsilon c1 preselects the moving kernel plane. Constraining the five entries of O^T B O gives alpha(0)=alpha'(0)=0 by the analytic implicit function theorem. The transformed matrix is exactly diag(0,0,beta), so the chosen coefficient vector is annihilated for every sufficiently small real epsilon. The resulting field has both entire boundaries zero and the exact derivative W1, including arbitrary third kernel components.

8. Sobolev analyticity, constant-coefficient interior analyticity, and compactness give all stated regularity and geometry conclusions. The result concerns a field on the annulus and its smooth closure.

## Accompanying groups and exact dependency scopes

The accompanying quadratic construction was checked with the interpolation correction g=h+f+f^2/R, entire regular coefficients, actual outgoing coefficients, and the nonzero cubic incident remainder for its endpoint-preserving polynomial.

The direct third-order and fixed-third-seed finite-N proofs were checked in order. The exact cubic Taylor terms, all five real resonance corrections including complex m=0, actual inward-collar flux, induction beginning at n=4 with the fixed prefix, all-degree determinant bounds, normal convergence on all C3, and uniform true-graph boundary error estimate are valid. For each fixed N the outgoing error estimate produces the claimed full far-field order. Its interval and constants can depend on N; endpoint polynomials are separate for each N.

The nonlinear angular countertest was checked for all azimuthal modes, actual K_a,K_b nonvanishing, finite nonzero radius roots in C*, pole multiplicities, entire-incident noncancellation, and the real-latitude identity theorem. The log-radius points give the stated beyond-all-finite-order growth, and the exact weighted monomial norm gives zero Taylor radius for every fixed A,p>0. These statements concern the specified open product-domain formulation; they do not exclude a correlated exact solution family.

The linear diagnostic's four seminorm rescalings, normalized supergeometric entire/outgoing convergence, full angular multiplicity, complex-radius Hankel bound, beta/E correction, and merely analytic trace counterexample are valid. The entire conclusion includes the complex null cone through the solid-harmonic polynomial bounds. The outgoing holomorphic conclusion is scoped to C* times the complex quadric.

The packet explicitly imports M39 only for physical Sections 2–4 and its gluing/strong-Taylor supplements, and M45 only for Section 3's complete normalized J/U estimates. Those carrying arguments were checked. Their unrelated paired-block equivalence and reflected-sector/full-field assertions are not newly promoted and are not used as premises.

## Primary references

The required arXiv theorem search was performed first. Its returned statements did not match the cited results, so primary-source web fallback was used; absence from the search index was not treated as falsity.

- [El Soufi–Ilias, arXiv:0705.1263v1](https://arxiv.org/pdf/0705.1263v1), Corollary 2.1 and Lemmas 3.1–3.2, printed pp.5–10: the one-parameter analytic deformation and multiple-eigenvalue Hadamard form match the stated conventions. They are not used to infer multiparameter diagonalization.
- [Kirsch, 1993](https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf), Theorem 2.1 and its fixed-domain proof, printed pp.83–87: real C2 sound-soft domain derivative and H1 pullback convergence. The packet supplies the further smooth-topology and varying-incidence deductions.
- [DLMF 10.49](https://dlmf.nist.gov/10.49), [10.50](https://dlmf.nist.gov/10.50), [10.51](https://dlmf.nist.gov/10.51), and [10.53](https://dlmf.nist.gov/10.53): integer-order spherical identities, Wronskian, derivative recurrence and complete normalized series.
- [DLMF 14.7.8](https://dlmf.nist.gov/14.7.E8): the Ferrers/Condon–Shortley convention used in the angular formulas, distinguished from the off-cut associated Legendre convention.

## First unproved or false line

None was found in the adjudicated statement and its required carrying implications. The first additional arrow toward a physical result would be an appropriate global entire-incident plus outgoing realization of the nonzero-epsilon annular field; the submission does not assert or prove that arrow. The original fixed coefficient-one-plane uniqueness problem and an exact original obstacle pair remain unresolved.

## Reproducibility and preserved failures

The immutable input is [prompt.md](prompt.md); the original interrupted [log.md](log.md) is preserved. The independent source, raw replay log and full certificate are in [seed_audit](seed_audit/). The source was transcribed from the supplied code and executed with the already installed interpreter, without installing or changing a runtime. To reproduce, run that source with a NEW --output destination:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T002735Z_cc09b51f4648/seed_audit/certify_complex_dipole.py' --output 'results/20260909T002735Z_cc09b51f4648/seed_audit/new_replay_certificate.json'
```

The prior usage-limit/HTTP500 interruption, optional PDF-screenshot cache misses, and a resumed read-only snapshot-formatting TypeError are retained in the original log or append-only events. None is silently replaced by a success claim. The snapshot reader was corrected for legacy event shapes without changing any record. All mathematical error/gap collections are empty.

The 3366 supplied Fraction checks are transcription aids; their finite agreement is not evidence for any infinite tail, flux identity, convergence theorem or final mathematical verdict.

Detailed records are exported in statement_checks.final.json and reference_checks.final.json; the live append-only run memory remains authoritative for audit history. No source, prompt, original log, previous audit artifact, control state, Git branch, B workspace, Goal, or original target was edited.

## Completed outputs

- verification.json, written through the original native output tool.
- RESULT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd and CHECKSUMS.sha256.
- Read-only exports of completed sequential/reference/failed checks.
- Independent seed/certificate, main spectral, finite-N/third-order, and function-space/linear-diagnostic reports.

