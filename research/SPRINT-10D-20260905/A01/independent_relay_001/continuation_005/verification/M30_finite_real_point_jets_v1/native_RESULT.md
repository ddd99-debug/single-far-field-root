# Independent proof verification

Terminal verdict: PROVED

Native JSON verdict: correct. RH_MODE = AUDIT_RH. Model policy: gpt-6-astra / ultra.

## Theorem statement and hypotheses

For every fixed k>0, real unit direction d, finite collection of distinct real centers, and finite constant-coefficient derivative arrays, the exact coefficient-one incident plane plus the outgoing Green derivatives has no nonempty embedded C1 two-dimensional zero patch away from the centers. Hence it cannot vanish on an entire nonempty compact smooth boundary disjoint from them.

The same full patch conclusion holds for the explicit amplitudes A_j in C[x-a_j,r_j,r_j^-1] that are analytic away from their own center and uniformly O(|x|^-1). The wider globally analytic Nash-amplitude lemma proves only exclusion of Nash patches.

## Audit boundary and inputs

The primary verifier checked the supplied proof in textual order and reconstructed its deductions. Two independent component reviewers checked geometry/regularization and slicing/synchronization. Their agreement is not a mathematical premise. No previous verdict, author-side verification, or original project history was used as a premise.

Input: prompt.md; SHA256: 50d093965d33c58124e1686e693f532c7e3a707d12f1ffbff802be3dba61a119

No canonical control state, Git branch, other workspace, Device B, installed runtime, or Goal status was changed. All generated artifacts are local to this verification run.

## Dependencies

The only explicitly cited non-elementary external theorem is Ax (SF): zero-constant one-variable complex formal series that are Q-linearly independent have transcendence degree at least m+1 when adjoined with their exponentials. The exact hypotheses, base field, and inequality were verified from printed p.483 of the original proceedings, after the required arXiv-first and web-search sequence.

[James Ax, Transcendence and differential algebraic geometry, ICM Nice 1970, volume 1, pp.483-485](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1970.1/ICM1970.1.ocr.pdf)

Ax defines dim_E F as the cardinality of a maximal E-algebraically independent subset, namely transcendence degree. His (SF) uses y_j in t C[[t]], Q-linear independence, base field C, and bound n+1. The scanned symbol is >=; OCR incorrectly gives >. The text directly identifies (SF) as a consequence of the following Theorem 1. The article distinguishes it from the numerical Schanuel conjecture (S).

For each fixed real slice the holomorphic germs f_j=h_j-h_j(0) have zero constant terms. Their field with exp(f_j) is a subfield of K(v) because h_j is in K, A_j is a nonzero element of K, and exp(f_j)=exp(-h_j(0))*v_j/A_j. Constants are in C. If Q-independent, (SF) gives >=N+1, contradicting <=N; rational dependence and then derivative constancy follow. No extra analytic rank, arithmetic, genericity or finite-fiber hypothesis is invoked.

Other standard tools used are real and holomorphic identity theorems, implicit and inverse function theorems, minimal polynomials of algebraic functions, compact normalization of a finite algebraic function field, and pole orders of meromorphic differentials. Their relevant assumptions are verified below.

## Sequential statement and proof checks

Early records marked conditional on source retrieval or computation were closed by the final primary-source verification and exact script execution; the original chronological memory is preserved.

### Input hypotheses and Section 1

- k>0 and real unit d are fixed; incident coefficient is exactly one.
- Centers are finite, distinct and real; all derivative orders are finite and coefficients are arbitrary complex constants.
- The larger full-theorem class has explicit Laurent amplitudes, each analytic away from its own center and uniformly O(|x|^-1). The separate general Nash-amplitude claim is only about Nash patches.
- A nonempty smooth boundary contains a regular two-dimensional C1 patch, so the boundary conclusion follows from the patch theorem.

Critical errors: none. Gaps: none.

### Section 2 — declared external theorem and conventions

- The exact imported statement requires zero constant terms and Q-linear independence of formal power series; its claimed conclusion is trdeg_C >= m+1.
- Subtracting constants will preserve field containment because C is the base field and exp of a constant is a nonzero complex scalar.
- All relevant Nash functions are used locally on semialgebraic charts or globally on punctured Euclidean space; their real and imaginary parts and conjugates have the stated algebraicity properties.

Critical errors: none. Gaps: none.

### Section 3 — all-order Green amplitudes

- The base case A_0=r^-1 is exact.
- Differentiating omega_nu yields r^-1(delta_lnu-omega_l omega_nu); therefore the tangential operator T_l is precisely the angular contribution.
- A prior r^-m P term contributes r^(-m-1)(T_l P-m omega_l P); exponential differentiation contributes ik omega_l P at the same radial order. This gives (3.4) for every finite multiindex.
- At m=0 the recursion gives P_alpha,0=(ik)^|alpha| omega^alpha.
- Substituting omega=xi/r gives explicit Laurent membership. Polynomial boundedness on the compact unit sphere gives uniform inverse-radius decay; finite sums and translated radii preserve it.
- The displayed first and second derivative formulas agree with the recurrence. Their trace is -k^2/r; Cartesian derivatives commute with Delta+k^2 away from the center.
- The finite algebraic expressions in R^-1 and smooth directions have differentiable asymptotic expansions, giving the claimed Sommerfeld remainder uniformly. This PDE fact is not used later.
- Combining coefficients at each center into its actual amplitude and removing identically zero amplitudes preserves the field, even for nonzero coefficient arrays in the Helmholtz annihilator. N=0 leaves the nonvanishing plane.

Critical errors: none. Gaps: none.

### Section 4 — analytic and Nash surface extraction

- A nonzero analytic function on a connected open domain cannot have infinite vanishing order at a point; otherwise its Taylor series and then the global analytic function vanish.
- The set of finite orders on the nonempty zero surface has a minimum m>=1 attained at a point. All derivatives of order <m vanish on the entire surface.
- Deleting one differentiation from a nonzero m-th derivative produces g vanishing on the surface with nonzero gradient at the selected point.
- The C1 surface inclusion into the regular analytic level has an invertible differential between two-dimensional tangent spaces. The inverse function theorem makes the original surface locally open in that level.
- For polynomial f the chosen g is polynomial and its local regular graph is analytic algebraic, hence Nash.
- A nonzero algebraic analytic function has a minimal polynomial with nonzero constant coefficient over R(x); clearing denominators yields a nonzero P0. The relation extends on the connected domain by analyticity, so zeros of the function lie in P0=0.

Critical errors: none. Gaps: none.

### Section 5 — algebraic-exponential independence

- For a finite family of nonzero analytic coefficients and nonconstant phase differences, a direction avoiding their leading homogeneous Taylor zero sets preserves nonzeroness/nonconstancy upon line restriction.
- For each algebraic germ, one nonzero polynomial coefficient in an algebraic equation can likewise be preserved on a generic line; hence the restricted germ remains algebraic in the line parameter.
- The finite collection of one-variable algebraic germs generates a finite extension of C(t), realized as meromorphic functions on the normalization of a connected compact algebraic curve.
- A relation with minimal support, divided by its last term, has form 1+sum b_j exp(g_j)=0 with every b_j nonzero and every g_j nonconstant modulo the last phase.
- Differentiation removes the constant term. If any new coefficient were nonzero it would give a relation with fewer terms over the same algebraic meromorphic field. Therefore db_j/b_j=-dg_j for all remaining terms.
- At a zero or pole of a meromorphic b_j its logarithmic differential has at most a simple pole. A nonconstant meromorphic g_j on a compact curve has a pole, and dg_j has order at least two there. The continued differential identity is impossible.
- Grouping equal phase classes incorporates the correct constant exponential factors, so each grouped coefficient must vanish.

Critical errors: none. Gaps: none.

### Section 6 — incident-phase paraboloid and distinct centers

- r-(z-a_parallel)>=0. Equality confines x to the forward axis ray, which cannot contain a surface patch.
- For gamma>0, squaring gives the claimed quadratic graph. On that graph the candidate positive square root is (|y-b|^2+gamma^2)/(2 gamma)>0, so there are no extraneous points.
- The graph is connected, unbounded and avoids its own center, since r>=gamma/2>0.
- A common C1 two-dimensional patch in two such regular graphs projects to an open planar set. Equality of the quadratic polynomials first gives gamma equality, then transverse center equality, then axial center equality.
- Thus at most one distinct real center belongs to the incident phase class on a surface patch.

Critical errors: none. Gaps: none.

### Section 7 — wide Nash-amplitude finishing lemma

- On a local Nash chart, coordinates, positive distances and Nash amplitudes have holomorphic algebraic germs; restricting to a small connected chart is legitimate.
- Terms with identically zero restricted amplitude can be deleted on the chart. Algebraic-exponential independence forces the incident class coefficient, whose incident term is one, to vanish.
- Its index set is nonempty; real phase differences give real beta_j. Section 6 makes the index set a singleton.
- For its single center j, A_j=-exp(-ik beta_j) on an open portion of the incident paraboloid.
- A_j is real analytic on the entire connected paraboloid because the only excluded point of its domain is its own center and the paraboloid avoids that center. Other source centers do not obstruct this single amplitude.
- The real analytic identity theorem continues that same nonzero constant over the complete paraboloid; its unboundedness then contradicts the uniform decay.
- The conclusion is precisely exclusion of Nash patches for the wider globally analytic Nash-amplitude class, without extending the later slicing theorem.

Critical errors: none. Gaps: none.

### Section 8 — analytic graph and nonvanishing amplitudes

- The finite punctured domain is connected. On a transverse ray z=0, Re U tends to one by uniform decay, so it is nonzero as an analytic function.
- Section 4 extracts a chart contained in the original zero surface, not merely in Re U=0; thus both real and imaginary zero identities persist.
- If a retained globally nonzero A_j vanished identically on that chart, the nonzero real Nash function |A_j|^2 would force a Nash zero subpatch through Section 4, contradicting Section 7.
- The product of finitely many nonzero analytic functions on connected O is nonzero as an analytic function; choosing a nonzero point and shrinking yields simultaneous nonvanishing.
- For N=1, taking moduli gives |A_1|^2-1=0. This Nash function is globally nonzero by its limit -1 at infinity, and Sections 4 and 7 give the contradiction.

Critical errors: none. Gaps: none.

### Section 9 — fixed planar slices and Ax specialization

- Reality of k,r,z gives conjugate(exp(h_j))=exp(-h_j); hence conjugating sum v_j=-1 yields sum b_j/v_j=-1 when every A_j is nonzero.
- The fixed intervals ensure |s|<a/4 and |lambda s+b|<a/2, so every complete slice stays in O. Its first graph coordinate has derivative one, proving regularity.
- K0=C(s,F(s,lambda s+b)) has at most two transcendence generators. Every squared distance is in K0, so adjoining all positive-distance germs is algebraic and trdeg_C K<=2.
- The explicit Laurent amplitude and its expression with conjugated fixed coefficients both lie in K. On the real slice the latter equals the actual conjugate; its holomorphic continuation provides the second germ identity with no conjugation of the parameter.
- Eliminating v_N and multiplying by the nonzero product of phase values gives (9.6). Its top part is -(sum T_j) product T_j; b terms have degree at most N-1. The coefficient of T_1^2 T_2...T_(N-1) is -1, also for N=2.
- One nonzero polynomial relation among N-1 generators gives trdeg_K K(v)<=N-2. Addition of transcendence degrees yields trdeg_C K(v)<=N.
- All h_j and exp(h_j) are in K(v), using amplitude nonvanishing. Subtracting h_j(0) and multiplying their exponentials by the inverse constant factors preserves this containment.
- Assuming Ax (2.1), Q independence of the N zero-constant holomorphic Taylor series would yield transcendence degree >=N+1, a contradiction. Thus a nonzero rational q makes their sum zero as a germ, equivalently the phase sum is constant.
- The derivative identity extends from the germ throughout connected I by real analytic continuation.

Critical errors: none. Gaps: none.

### Section 10 — rational relation synchronization

- For fixed lambda, the countably many sets B_q cover the uncountable real interval B. One set is uncountable.
- A countable compact exhaustion of the open interval shows that this same B_q has an accumulation point in B.
- For each fixed s the analytic function of b vanishes on that same B_q, so it vanishes on all B. This yields a derivative identity on the open image of (s,b)->(s,lambda s+b).
- Analytic continuation on connected O extends the directional derivative identity over O.
- The uncountable slope interval is covered by countably many rational vectors; one fixed nonzero q works for two distinct slopes.
- Subtracting these two directional identities gives both partial derivatives of H_q equal to zero. Connectedness makes H_q constant.
- Dividing by nonzero ik gives a real constant B0 on the real chart. No uniform rational vector was assumed at the slice stage.

Critical errors: none. Gaps: none.

### Section 11 — cusp nontriviality and final contradiction

- B=sum q_j r_j-(sum q_j)z-B0 is a global real analytic Nash function on the connected complement of the centers and vanishes on the chart.
- Choose j with q_j!=0 and a ball around a_j avoiding the other distinct real centers. The other distances and the linear term extend real analytically across a_j.
- If B vanished identically, continuity would identify q_j |x-a_j| with an analytic function on the whole ball, contradicting nondifferentiability at the center.
- The nonzero minimal-polynomial constant coefficient from Section 4 gives a nonzero spatial polynomial vanishing on the chart.
- Polynomial minimum-order regularization gives a Nash subpatch of the actual zero surface, contradicting Section 7. Together with N=0 and N=1, this proves all finite N in the explicit class and thus all finite point jets.

Critical errors: none. Gaps: none.

### Section 12 and accompanying exact computation — scope audit

- The stated differences do not introduce an additional theorem or use any prior verifier as a premise.
- Explicit Laurent membership, rather than arbitrary Nash specialization on a non-Nash curve, is exactly what Section 9 uses.
- The single-amplitude continuation does not require continuing the total field through another center.
- The supplied finite integer checks concern orders at most four only. They cannot prove Ax, the analytic slicing argument, or the general inverse-obstacle goal; the manuscript explicitly preserves these limitations.
- The all-order proof is the symbolic induction of Section 3, independently of finite checking.

Critical errors: none. Gaps: none.

### Accompanying check_green_amplitudes.py and GREEN_AMPLITUDE_OUTPUT.txt

- Executed the exact code extracted from the user input using the authorized installed Python interpreter.
- Script exit code 0; no stderr; all sparse-integer assertions passed for all 35 multiindices through total order four.
- First/second derivatives, trace, leading coefficients and alternative paths modulo the sphere relation pass.
- Stdout and generated output match the supplied output after ignoring only trailing line terminators from the Markdown fence.
- No floating-point samples, package installation, model substitution or runtime change was used.
- The all-order mathematical induction and analytic theorem remain separately audited; finite computation is not their premise.

Critical errors: none. Gaps: none.

### Final dependency closure and hypotheses audit

- The independent primary-source inspection discharges the Ax dependency in Sections 2 and 9; all prior conditional checks are now unconditional relative to this standard imported theorem.
- Reality of k and spatial variables gives the conjugate phase identity; k!=0 allows division by ik. The proof establishes exactly the stated k>0 case without changing k or d.
- The real unit direction gives transverse rays and the paraboloid coordinates; finite distinct real centers support finite algebraic extensions, finite countability arguments and the isolatable real cusp.
- Fixed finite derivative orders ensure the explicit amplitudes and uniform far-field bounds. Arbitrary complex coefficients are permitted, including zero exterior contributions.
- Own-center-only analyticity and uniform global decay are both used in continuing a single amplitude across the full incident paraboloid and contradicting its constant nonzero value.
- No Helmholtz or outgoing uniqueness theorem is used in the explicit-amplitude surface proof; these are additional verified properties for the finite Green jets.
- The only executable evidence is exact finite-order algebraic checking; no numeric residual, plot, consensus, prior verdict, hidden formal axiom or surrogate target is used.
- No unsupported implication remains inside the stated theorem and auxiliary lemmas. The original inverse-obstacle extension is outside scope and remains open.

Critical errors: none. Gaps: none.

## Exact computation and reproducibility

The exact accompanying source was extracted from its explicitly labeled Markdown code fence without editing its logic. Its assertions all passed for 35 multiindices through order four. Stdout and the generated output match the supplied text, ignoring only trailing newline characters associated with the Markdown fence. This is a finite algebraic check, not the all-order proof or the analytic theorem.

Run from the verification workspace in PowerShell:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260908T174121Z_06eadecb60bb/audit_artifacts/reproduce_computation.py'
```

Raw source, stdout, stderr, generated output, expected text and execution metadata are in audit_artifacts/. The first comparison wrapper counted an extra blank line in the supplied output fence. That wrapper and its result are preserved as v1; only the wrapper newline comparison was corrected. The supplied mathematical script passed both executions. The resolved harness issue is recorded in failed_checks and is not a proof error or gap.

To independently inspect the citation, use installed pdftotext or pdftoppm on physical PDF pages 521-523 (printed 483-485). The original PDF, extracted text, page renders and source manifest are retained.

## First unproved or false line

None within the stated theorem and auxiliary mathematical conclusions. No missing source evidence remains.

## Scope limitations

No conclusion is established for arbitrary global Nash amplitudes on C1 surfaces, continuous densities, infinite multipole expansions, complex source centers, smooth limits of finite fields, or arbitrary physical scattered fields. The original inverse-obstacle goal remains open. Its passage beyond the finite-source model is outside this audit's accepted theorem.

No Lean formalization or axiom audit was performed or claimed. This result is an independent mathematical proof audit, not a formal certificate.

## Output and evidence integrity

verification.json is the validated native output. STATE_DELTA.json is a local scoped result, not an applied canonical-state mutation. DEPENDENCY_GRAPH.mmd shows the mathematical dependencies. CHECKSUMS.sha256 covers the immutable input, outputs and archived evidence; the live launcher log.md is excluded because it can continue changing after this task.
