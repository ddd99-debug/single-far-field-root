# Independent scoped proof-verification result

Terminal verdict: PROVED

Run: `20260918T043956Z_6fdd3625f961`  
RH_MODE: `AUDIT_RH`  
Verification schema verdict: `correct`

## Theorem statement and frozen scope

The exact pa2 and pb3 coefficient records define the two radial wall pairs and the coefficient-one incident plane plus all 25 normalized outgoing Hankel terms. Parts (A), (B), and (C) of the submitted statement hold: the obstacle and field properties are valid, the two specified outer-wall trace values lie in the stated strict intervals, and zero extension retains both surface distributions with the displayed signs. Each specified finite field therefore fails its outer whole-zero-wall condition.

## Hypotheses

All coefficient strings are exact rational numbers. The logistic is the exact real function, k=1, d=e3, the Legendre normalization is P_l(1)=1, and the Hankel convention is explicitly fixed by its bases and recurrence. The complete frozen input is `candidate_inputs.json`; no optimizer or numerical convergence assertion is used. No obstacle-disjointness hypothesis is added.

## Dependencies and evidence

Dependencies are elementary analytic geometry, the explicitly checked radial/angular differential equations, exact interval inclusion and Taylor/exponential remainder estimates, and Green's identity. All 25 normalizing denominator intervals have strictly positive lower endpoints. `exact_trace.py` was reproduced using the installed Python 3.12.14 interpreter with assertions enabled. Every field of its JSON output equals the submitted certificate. `audit_reproduction.py` independently checks the four strict coarse inequalities by rational comparison and records each denominator interval in `audit_evidence.json`.

The independent reviewers were explicitly configured as gpt-6-astra / ultra. Their analytic and interval reviews found no error or gap; their agreement is not used as mathematical evidence in place of the deductions below. No external-paper theorem or definition is cited, so the required external-reference stage records no applicable searches.

## Certified trace values

| Case and outer-wall point | Radius enclosure | Real trace enclosure | Imaginary trace enclosure |
|---|---|---|---|
| pa2, mu=-1891/2048 | [8.479497452721, 8.479497452722] | [0.012272686039, 0.012272686040] | [-1.695385182027, -1.695385182026] |
| pb3, mu=-1913/2048 | [11.114025671049, 11.114025671050] | [-1.023076110280, -1.023076110279] | [1.571659915063, 1.571659915064] |

## Sequential deduction audit

### Statement / exact input convention

- The proof is nonempty and supplies both complete exact-rational input records, source code, and asserted certificate output.
- The frozen target is the scoped conjunction (A)-(C), not inverse-scattering uniqueness or the original Goal.
- Both records have M=24, N=6, side=1; two arrays of 25 complex coefficients and degree-at-most-six real f,g define the exact fields and walls.
- The selected mu are rational points inside (-1,1). The coefficient-one plane, unclipped logistic, and outgoing normalization h_l(3) are retained.
- No numerical optimizer, historical theorem, hidden solution existence, or convergence assumption is a premise.

Critical errors: none. Gaps: none.

### Lemma 1: the intended geometry

- For every finite real t, exp(-t)>0, so 0<sigma(t)<1; the denominator never vanishes on the real axis, proving real analyticity.
- Real f,g are finite polynomials. Their restrictions via omega_3 are analytic on S2, including its poles.
- The inequalities are 5<R_a<12, R_b-R_a=4/5+5sigma(g)>4/5, and R_b<12+4/5+5=89/5, for all real mu.
- The entire ball of radius 5 lies in D_R, so the union with {0} is open at the origin and nonempty. Continuity of R proves openness away from 0 and boundedness.
- The graph omega -> R(omega)omega is injective with injective tangent derivative because R>0; its inverse on the image is radial projection. This proves an embedded compact boundary.
- Near the boundary, |x|>0 and F(x)=|x|-R(x/|x|) is analytic; its derivative along a radial ray is 1, so the regular level set bounds exactly the local F<0 side.
- Radial outward paths remain in the exterior, and a sphere above both maximum radii joins any two such paths. The exterior is connected.
- Positive radial gap gives closure(D_a) subset D_b; both contain 0 and are distinct. The proof does not assume disjoint obstacle closures.

Critical errors: none. Gaps: none.

### Lemma 2: the complete field and radiation

- Direct differentiation of h_0=-i exp(ir)/r gives h_0'=-h_1. Computing h_2 from the recurrence and differentiating h_1 gives h_1'=h_1/r-h_2, establishing the two induction bases.
- Differentiating the recurrence and using the identities at l,l-1 gives h_(l+1)'=h_l-(l+2)h_(l+1)/r. The next recurrence converts this into the identity at l+1.
- Differentiating h_l'=l h_l/r-h_(l+1) yields h_l''=(l(l-1)/r^2-1)h_l+2h_(l+1)/r; substituting h_(l+1)=l h_l/r-h_l' proves the radial ODE.
- Rodrigues' formula gives normalized polynomial P_l. Differentiating (mu^2-1)Q'=2l mu Q for Q=(mu^2-1)^l, l+1 times, gives (mu^2-1)Q^(l+2)+2mu Q^(l+1)-l(l+1)Q^l=0, the required Legendre equation.
- The spherical Laplacian on an axisymmetric function is the stated Legendre operator divided by r^2. Separation proves Helmholtz off the axis; analyticity of P_l(x3/|x|) and h_l(|x|) for |x|>0 extends it through the axis.
- The incident exp(ix3) has Laplacian -exp(ix3). Every outgoing summand is homogeneous away from 0 once the normalization is known nonzero.
- The recurrence preserves exp(ir)/r times a polynomial in 1/r. The constant terms obey a_(l+1)=-a_(l-1) with a_0=-i,a_1=-1, giving (-i)^(l+1).
- Differentiation shows (partial_r-i)h_l=O(r^-2). Finite polynomial angular factors are bounded on S2, so the finite scattered sum satisfies Sommerfeld uniformly.
- The nonzero normalization assertion is a forward dependency on the sound interval proof of Lemma 3 and successful denominator guards in the reproduced run; these dependencies are closed by subsequent checks. The singular origin is strictly inside both solids.

Critical errors: none. Gaps: none.

### Lemma 3: exact arithmetic enclosures / real and complex operations

- Q=2^256 is an exact positive integer; endpoint pairs denote closed intervals divided by Q. All supplied coefficients are parsed from strings by Fraction.
- Python // is floor division, and -((-a)//b) equals ceil(a/b) for every nonzero signed integer b. Rational conversion is therefore outward.
- Addition, negation, and subtraction correctly propagate endpoint bounds. Multiplication takes all four corner products with floor/ceiling by positive Q.
- On either positive or negative intervals avoiding zero, reciprocal is decreasing; endpoints Q^2/hi and Q^2/lo are rounded outward. The sign assertion excludes invalid division.
- Complex products and quotients are the ordinary algebraic formulas evaluated by enclosing real operations. Dependence between repeated factors can widen a range but cannot lose the represented exact value.
- Each complex division verifies a strictly positive lower bound for the interval enclosing Re(h_l(3))^2+Im(h_l(3))^2. The completed run checks this for all 25 l in each record.

Critical errors: none. Gaps: none.

### Lemma 3: exact arithmetic enclosures / trigonometry

- The guarded argument interval lies inside [-20,20]. xx=x*x encloses the exact argument square despite possible dependence overestimation.
- The recurrence computes the sine Taylor polynomial through degree 201 and cosine polynomial through degree 200 using 101 terms each, with outward arithmetic.
- Taylor's real remainder bound with derivatives at most 1 gives |R_sin|<=20^202/202! and |R_cos|<=20^201/201!, valid also for negative arguments.
- Ceilings of Q times these bounds are added symmetrically, so the intervals enclose complete sine/cosine rather than truncated replacement functions.

Critical errors: none. Gaps: none.

### Lemma 3: exact arithmetic enclosures / exponential and logistic

- For an interval in [0,101], the loop encloses every x^n/n!, n=0,...,500, by induction; these exact terms are nonnegative.
- From term 501 onward, ratios of successive terms are at most x/502 <=101/502<1. The omitted positive tail is bounded by term_501/(1-x/502); its interval denominator stays strictly positive.
- Adding tail.hi only to total.hi and retaining total.lo gives a valid outward exponential enclosure.
- For nonpositive arguments, reciprocal of exp_pos(-x) encloses exp(x). For a straddling interval with magnitude bound A, exp_pos([0,A]) has lower bound at least 1 and upper bound at least exp(A); reciprocal lower and positive upper enclose [exp(-A),exp(A)].
- For x>=100, 1-sigma(x)=1/(1+exp(x))<2^-100 because e>2; for x<=-100, sigma(x)<2^-100. The code includes these exact values in closed outward intervals.
- In the remaining branch, the magnitude guard ensures the exponential routine's hypotheses. Its reciprocal implements precisely 1/(1+exp(-x)). No clipping replaces the intended logistic.

Critical errors: none. Gaps: none.

### Lemma 3: exact arithmetic enclosures / complete field evaluation

- Fraction-valued Legendre recurrence computes exact rational P_l(mu), l=0,...,24; f,g use entries 0,...,6 as supplied.
- ra and rb use the specified constants 5,7,4/5,5 and interval sigmoid, so rr with side=1 encloses the intended exact outer radius.
- The real/imaginary h_0 values are sin(r)/r,-cos(r)/r; h_1 values are -cos(r)/r+sin(r)/r^2 and -sin(r)/r-cos(r)/r^2, matching the chosen outgoing convention.
- The higher h recurrence is evaluated at the radius and at exact 3. Division of the integer factor by interval r dispatches to interval reciprocal, with no binary floating-point conversion.
- The initial u=(cos(r mu),sin(r mu)) retains the complete coefficient-one plane. The loop enumerates all 25 supplied complex coefficients and adds c_l h_l(r)P_l(mu)/h_l(3).
- No missing infinite tail is a dependency: the fields being tested are defined as finite outgoing sums. Complete transcendental remainders are retained.

Critical errors: none. Gaps: none.

### Lemma 4: interpretation of the actual output

- The supplied source was executed unchanged mathematically with the permitted installed Python interpreter, normal assertions enabled; process exit code was 0.
- All displayed integer interval endpoints and metadata reproduce those in the submitted certificate.
- pa2 radius lies in [8.479497452721,8.479497452722], real trace in [0.012272686039,0.012272686040], imaginary trace in [-1.695385182027,-1.695385182026].
- pb3 radius lies in [11.114025671049,11.114025671050], real trace in [-1.023076110280,-1.023076110279], imaginary trace in [1.571659915063,1.571659915064].
- Floor of scaled lower endpoints and ceiling of scaled upper endpoints produce outward decimal displays even for negative endpoints. These lie strictly inside each claimed coarser open interval.
- The half-unit assertion uses max(lo,-hi,0), a valid lower bound on absolute value for each real interval; it succeeds for each trial.
- A nonzero value at one point refutes identically zero whole-wall trace. Smoothness implies nonzero trace on a relatively open patch. No assertion of constant sign on the whole wall is made.

Critical errors: none. Gaps: none.

### Lemma 5: retained surface distributions

- For either wall the exterior excludes the singular origin; U is smooth in a full neighborhood of the wall and solves (Delta+1)U=0 throughout the exterior.
- Pairing the zero extension against (Delta+1)phi is an integral over G. Compact support allows truncation at a sphere with phi and its derivatives zero there.
- Green's identity gives integral_boundaryG (U partial_nG phi-phi partial_nG U). On the inner wall nG=-n, yielding phi partial_n U-U partial_n phi.
- Surface divergence distribution div(U n delta) acts by -integral U partial_n phi. Thus both sign and presence of the two stated terms are correct; the identity is complex-linear and has no hidden conjugation.
- In signed-distance tubular coordinates a test of the form t eta(t)psi(s) has zero wall value and arbitrary compactly supported normal derivative psi.
- On a patch where U is nonzero this second functional is nonzero: choose a compactly supported bump and the conjugate trace (or choose a fixed phase and a smaller patch). The first surface term vanishes on these tests.
- Part (B) establishes the needed nonzero patch for each field's own outer wall. The general distribution formula does not require a zero trace on either wall and does not identify U with a physical sound-soft solution.

Critical errors: none. Gaps: none.

### Conclusion and first unsupported physical implication

- The proof's dependencies establish exactly parts (A)-(C) for the two complete fixed inputs.
- Rejection concerns the two specified finite common-field proposals because their outer traces are nonzero; it does not rule out a different field or infinite correction on the same geometries.
- No implication to unequal actual Dirichlet far fields, a physical sequence, full-class uniqueness, or global impossibility is used.
- The stated first unsupported exploratory implication—from finite optimized trace conditions to a common field with two exact zero traces—is outside the proved target, not a missing premise of this scoped audit.

Critical errors: none. Gaps: none.

### Reproduction and appended complete definitions/program/output

- The source and coefficient data are self-contained standard-library artifacts. No external runtime or package was installed.
- The numerical display is derived from exact integer intervals, not floating point residuals, quadrature or an optimizer.
- Input metadata N=6 is not used by the evaluator because the array lengths explicitly supply seven coefficients; this is harmless for the frozen records and does not weaken the claim.
- The two fixed points are nonzero witnesses, not claims to locate extrema. The parameters of historical optimizers play no role.
- The final audit will preserve source, input, raw stdout, exact JSON certificate, structured checks, dependency graph and checksums under the current run directory.

Critical errors: none. Gaps: none.

## Scope limitations and first unsupported line

There is no unsupported line within the scoped statement after closing the forward certificate dependency. The first unsupported implication outside this scope is the proposed passage from optimized finite trace equations to an actual common outgoing field with both exact whole-wall zero traces. These two fixed fields already fail the outer-wall requirement.

This audit does not reject every possible field on the geometries, exclude an infinite outgoing correction, compare the actual sound-soft far fields, or settle the original uniqueness problem. The original Goal remains unresolved. No control state, branch, other workspace, publication state, or Goal status was changed. Only the current isolated verification run and its memory were written.

## Reproduction

From this run directory in PowerShell:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B './exact_trace.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' -B './audit_reproduction.py'
```

Use assertions enabled, as above. Both scripts require only the installed Python standard library. `execution.log` and `audit_execution.log` preserve complete process output. `audit_execution.partial.log` preserves the earlier truncated display capture, not a failed proof version. `CHECKSUMS.sha256` covers the fixed verifier-created artifacts; it excludes itself and the runtime-managed live `log.md`, which remains locked by its owning process. The structured checks and final report are also persisted in the run's memory channels.

## Completion

The declared verification task is complete when the checked JSON report is successfully written. No first open arrow remains for this scoped verification.
