# Verification result: 20260917T214214Z_25017aebc1fc

Terminal verdict: **AUDIT_FAILED**  
Required JSON verdict: `wrong`  
RH_MODE: `AUDIT_RH`  
Model policy: `gpt-6-astra`, reasoning effort `ultra` for the verifier and both mathematical helpers. Local configuration was checked and the helpers were explicitly configured.  
Allowed history: supplied statement/proof, local verification contract and skills, and independently retrieved primary literature. No historical mathematical verdict or unrelated state was used.

## Scope and hypotheses

The requested theorem consists only of A-C: the actual reflected ball Green-kernel countertest, the complete shifted-source expansion and its angular-jet equivalence, and the finite-dimensional obstruction for a strictly nested physical shell. Assumptions are fixed real k>0, coefficient-one incident plane waves, bounded smooth one-sided obstacles with connected exteriors, the admitted ball of radius 1/k in A, and compact containment of closure(A) in O with a nonempty shell in C. In B the incident-coefficient identities are identities for x throughout the unbounded common exterior, with uniformity on compact x-sets and bounded transverse offsets.

The target statement was not changed. The original full-class uniqueness problem remains ACTIVE/UNRESOLVED. This audit finds a local erroneous intermediate line, not a counterexample to A-C.

## First false line in the submitted proof

Section 2, immediately after (2.2), assigns the coefficient -2ik(n+1) to the next radial order obtained from the specified summand exp(ikr)r^(-n-1). This is an off-by-one error. Set f_n=exp(ikr)r^(-n-1). Direct calculation gives

```text
f_n' = exp(ikr)[ik r^(-n-1) - (n+1)r^(-n-2)],

(partial_r^2 + 2 partial_r/r + k^2) f_n
  = exp(ikr)[-2ik n r^(-n-2) + n(n+1)r^(-n-3)].
```

For n=0 the radial Helmholtz residual is zero. The coefficient asserted in the sentence is therefore literally false. The n+1 coefficient does occur when the **next** summand is collected at order exp(ikr)r^(-n-3):

```text
-2ik(n+1)a_(n+1) + [Delta_S+n(n+1)]a_n = 0.
```

Thus equation (2.2) is correct. Correcting the explanatory coefficient and stating the neighboring-index collection repairs this local error without changing the recurrence, hypotheses, or downstream results.

The required rule accepts only if every critical-error and gap list is empty. A false intermediate mathematical calculation is classified in its critical-error bucket, even though this instance is a readily repaired index typo. That classification does not assert a deep obstruction to the scoped theorem. There is one distinct mathematical finding and no additional mathematical gap detected. Root and helper records of this same sentence are consolidated into one finding in verification.json.

## Sequential checks and dependencies

| Proof location | Independently reconstructed deductions | Assessment |
| --- | --- | --- |
| Section 1 | Smooth boundary-source construction, cancellation of the free singularity, bilinear reciprocity, separate radiation, analytic incidence dependence through the fixed inverse | Pass, with foundations discharged in Appendix F |
| Section 2 | Actual free-kernel expansion in boundary norms, transfer through the fixed inverse, correct recurrence, exact first source correction, polynomial transverse degrees, polarization, analyticity and whole-sphere Rellich | Displayed formulas and substantive deductions pass; explanatory index error above |
| Section 3 | Frobenius and outgoing large-degree bounds, locally uniform full series, exact boundary trace, reflection reciprocity, l=1 projection, nonzero source far field and positive sphere mass | Pass |
| Section 4 | Compact shell embedding, finite eigenspace, complete differentiated boundary traces, injective incident-to-shell map, entire outgoing uniqueness, independent highest-degree jet polynomials | Pass |
| Section 5 | Primary-source attribution and distinction between a criticized lifting and an imported theorem | Pass after independent source checks |
| Section 6 | Separation of analytic carrying proof from finite arithmetic, explicit limitation to A-C | Pass for mathematical scope |
| Appendix F | Trace/compactness, coercive form, outgoing radial formula, Wronskian, B_l estimates, DtN analyticity and compactness, Fredholm inverse, positive flux, local elliptic regularity and Rellich | Pass |
| Appendix Q | Execution of the supplied nine-mode arithmetic check and comparison with displayed output | Pass; noncarrying |

The exact ball projection is -2ik[j_1(1)/h_1(1)]h_1(kr)h_1(k|y|)Y_1(yhat). Inserting the explicit h_1 yields precisely (3.3). The complete source far field has degree-one coefficient 2i[j_1(1)/h_1(1)]h_1(k|x|)Y_1(xhat), nonzero for x_1 nonzero. Infinite-tail convergence and outgoingness are justified through the geometric large-degree estimate and the actual larger-sphere outgoing representation, rather than a finite truncation.

For source order n, radial index m contributes transverse degree n-m. Only m=0 contributes degree n; polarization therefore recovers all angular jets. A fixed plane column supplies only the zero-order datum through observation-variable Rellich. The shell argument uses all boundary components; disconnected shells and eigenvalue multiplicities cause no difficulty. The incident polynomials have distinct highest homogeneous monomials, giving (N+1)(N+2)/2 independent images.

The analytical derivations, not agreement among helpers or the finite arithmetic check, are the evidence for these assessments. The original helper notes are preserved; the kernel/jet helper's addendum records the exact sentence missed in its initial blanket no-error statement.

## External references

The required arXiv theorem-search endpoint was queried first for each lifting statement. Both searches returned nonmatching theorems; those results were not treated as evidence of nonexistence or falsehood. Built-in web search was then used and both primary texts were read, including the relevant contextual definitions.

The [2016 author text](https://www.math.ksu.edu/~ramm/papers/661.pdf) assumes a connected C^2 boundary. Lemma 4 and (13)-(14) assert the fixed-incidence lifting described in the candidate. The [journal record](https://www.sciencedirect.com/science/article/pii/S0893965916300507) confirms the supplied DOI, volume and pages. The [2024 publisher text](https://www.technoskypub.com/wp-content/uploads/2024/09/5-P5-DOI-V7N3-Inverse-obstacle-scattering-1.pdf) assumes a connected C^{1,a} boundary and asserts (2.4) following (2.2)-(2.3). Its displacement is bounded and need not be transverse. The candidate's limited criticism matches those passages; neither paper's uniqueness claim is accepted as a premise.

Source-check details are in the run's reference_checks memory and reference_search_raw.json. No additional external theorem is needed to support A-C once the provided outgoing foundations are verified.

## Noncarrying editorial observations

Appendix F mentions an optional positive-amplitude identity in an absent section 5, but supplies the independent Wronskian argument that proves everything needed there. Section 6 mentions a printed numerical illustration of (3.3); the supplied Appendix Q script instead prints only radial and first-coefficient checks. The illustration is not part of a mathematical deduction. The script imports Fraction without using it; its finite integer-valued complex arithmetic stays within the exact binary64 integer range. These points were recorded separately and do not add mathematical errors or gaps to the verdict.

## First open arrow outside this audit's scope

`V(.,d)=0 => H=0` under the original two-obstacle constraints remains unproved by this candidate. This is the single original-route open arrow recorded here. The ball kernel is not a distinct-obstacle same-data pair, and finite shell dimension does not supply the missing higher jets.

## Reproduction and artifacts

Read the proof in its supplied textual order, then consult the ordered statement_checks memory and the two helper notes. Check the erroneous radial sentence by the displayed differentiation above or simply n=0. To rerun the exact supplied finite program, from this isolated verification workspace execute:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260917T214214Z_25017aebc1fc/appendix_q_supplied.py'
```

The actual rerun exited with code zero and reproduced all nine coefficient maxima and zero residuals. Its source, stdout log and check.json are preserved. It is not an all-mode certificate. No formalization, runtime modification, branch change, publication, canonical-state change, or Goal operation was performed.

Required artifacts are verification.json, this RESULT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd and CHECKSUMS.sha256. The checksum manifest excludes the live log.md and itself; it includes the supplied prompt and the final audit records. The submitted proof was not edited.

