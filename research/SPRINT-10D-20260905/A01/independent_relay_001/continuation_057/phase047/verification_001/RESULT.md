# Independent verification result

Terminal verdict: PROVED

Scope: the supplied standalone statement (A)-(E), not the original single-plane obstacle uniqueness problem.

Run_id: 20260918T020718Z_3dd19b98c5eb

RH_MODE: AUDIT_RH. Allowed history: the current user task packet, isolated verifier instructions, and checked primary mathematical literature. Two bounded independent review roles were explicitly requested as gpt-6-astra / ultra. No author history or prior acceptance was used.

## Statement and hypotheses

The exact submitted statement and proof are retained in the existing `prompt.md`. The verified statement is the global incidence-extraction test (A)-(E): exact physical conjugation and the scalar-orbit obstruction; the constant-coefficient differential obstruction; compact convergence and whole-wall failure of directional averaging; the explicitly constructed two-wall test and complete fixed-pair incidence classification; and remote homogeneous-field rigidity for pointwise normalization.

Hypotheses retained: k>0; d a real unit direction; unnormalized sphere area; far field exp(ikr)f/r; bounded one-sided smooth obstacles with connected actual exteriors; entire incidence; outgoing homogeneous scattered field; zero complete Dirichlet trace. The one-atom clauses require c nonzero and the stated nonzero smooth or continuous density. E additionally requires s not identically zero. D uses its separate two-atom incidence at k=1, d=e3, tau=1/1000; it is not an application of the single-atom premise.

## Dependencies and evidence

All necessary scattering consequences are independently reconstructed in sections 1-2. No extension of a field through a solid, full-angle-to-single-angle inference, atom-to-L2 identification, hidden spectral simplicity, or numerical-PDE certificate is needed. The exact arithmetic is auxiliary to uniform analytic bounds.

`AUDIT_RECORDS.json` preserves 20 sequential check records, with individual deduction checks, and 5 external-reference checks. `reference_search_raw.json` preserves the arXiv theorem-search outputs. The nonmatching results were rejected as reference matches, not treated as evidence of falsity. The cited primary source is archived as `Colton_MSRI47_2003.pdf`.

## Sequential verification

### Definitions and foundation boundary

- The target is explicitly the standalone A-E diagnostic, not full plane-incidence uniqueness. k>0, d in S2, unnormalized dS and exp(ikr)f/r normalization are fixed.
- Actual fields are smooth Helmholtz fields up to whole Dirichlet boundaries with connected exteriors. These assumptions supply legitimate traces, Green identities and continuation. No field equality through solids is a premise.
- The external Colton passage is contextual: the proof explicitly does not import full-angle uniqueness or an L2 operator extension to plane atoms. Its exact source is reserved for the external-reference check.

### Section 1, equations (1)-(2): exterior representation and asymptotics

- For L=Delta+k^2 and L Phi_+=-delta, the exterior representation with obstacle/sphere normal pointing toward the exterior is s partial_nu Phi_+-Phi_+ partial_nu s; its sign is correct.
- At the outer sphere the two ik leading terms cancel. A uniform o(r^-1) Sommerfeld derivative remainder times O(r^-1) and area O(r^2) gives o(1); the remaining O(r^-2) kernel remainder gives O(r^-1).
- The stated harmonic separation supplies O(r^-1): fixed-degree incoming radial terms are excluded by Sommerfeld; smooth data at an enclosing sphere and Hankel ratios give convergence on every strictly larger sphere. No field inside the original enclosing sphere is required.
- Expanding the kernel of (1) at infinity yields (2), with exactly 1/(4pi). The kernel is analytic in theta and differentiated fixed-sphere integrals yield all fixed-order O(r^-1) spatial bounds and the O(r^-2) radiation remainder.

### Section 1: Rellich, Dirichlet and entire-outgoing uniqueness

- Each spherical-harmonic projection solves the radial ODE; outgoing solutions use a_lm h_l^(1)(kr), with far-field projection a_lm(-i)^(l+1)/k. Projecting a uniform far-field expansion at each fixed degree is legitimate.
- Zero far field therefore kills every coefficient. Completeness gives zero outside the enclosing sphere, and local analytic Green kernels plus connectedness give zero throughout the actual exterior.
- Green's energy identity has real volume integral and zero inner boundary term for whole Dirichlet trace. The limiting imaginary outer flux is k integral |f|^2, so f=0 and exterior uniqueness follows.
- The same flux argument without an inner boundary proves entire-outgoing uniqueness. Thus any entire/outgoing decomposition is unique, and an explicit candidate is actual without a separate existence theorem.

### Section 2: finite angular measures and injectivity

- Finite measure on compact S2 permits differentiation and locally uniform holomorphic extension of exp(ik theta.x), giving Helmholtz waves.
- The polar integral equals 4pi sin(kr)/(kr), including its removable value at r=0.
- Vanishing spatial derivatives at zero give all coordinate moments because k>0. Real polynomial restrictions separate sphere points and contain constants. Stone-Weierstrass and finite measure duality give mu=0.
- Real analyticity extends open-set equality globally before using injectivity. This argument covers atoms plus absolutely continuous densities without treating atoms as L2 functions.

### Section 2, equations (3)-(6): incoming-to-outgoing identity

- Phi_- - Phi_+=-i sin(kR)/(2pi R), equal to -ik/(8pi^2) times the unnormalized spherical integral. The identity and its y derivative have removable diagonal values.
- Conjugated exterior Cauchy data in the outgoing layer have far field conjugate(f(-theta)), by direct conjugation of (2) with theta replaced by -theta.
- Subtracting this layer from the incoming conjugate(s) gives H_h with h=-ik conjugate(f(-theta))/(2pi), including the correct sign.
- Defining w=conjugate(s)-H_h on each existing exterior extends a homogeneous expression already defined there. Its outgoing property is known outside the sphere, requiring no continuation through a solid.

### Section 3: physical conjugation and involution

- Jq+Js=conjugate(U) vanishes on each entire old boundary. Common original f yields common h and common reversed far field.
- All parts of the operation depend antilinearly on the original field. The second density is -ik f/(2pi); conjugation of the first Herglotz wave gives density +ik f/(2pi), so J^2=I.
- The simultaneous field collection therefore stays in span_C{U,conjugate(U)} under the permitted operations. Unique entire/outgoing decompositions give incidence span_C{q,Jq}; every such scalar combination remains actual on each old exterior.

### Section 3, equation (7): single-atom obstruction and local distance

- Conjugation reverses the plane atom d to -d and the density to conjugate(g(-theta)); the added h is smooth because the actual far field is smooth.
- In A q+B Jq=p_d, the -d atom forces B=0 since d and -d are distinct and c nonzero. The d atom forces A=1/c; the continuous density then forces g=0, a contradiction.
- The same two atoms show q,Jq are linearly independent on every nonempty open O after analytic continuation from L2 equality. They are bounded on bounded O, hence belong to L2(O).
- Their finite-dimensional span is closed. Since p_d is outside it, its L2 distance is strictly positive for the specified O and specified fields; no uniform estimate is inferred.

### Section 4: constant-coefficient filtering

- Every finite-order constant-coefficient operator is a polynomial in derivatives. Acting under the finite angular integral multiplies by P(ik theta).
- Measure equality forces P(ik theta)g(theta)=0 a.e. and c P(ik d)=1.
- Continuity and nonzero g give a nonempty relatively open patch where g does not vanish. The product is continuous, so its a.e. vanishing gives pointwise vanishing there.
- The polynomial restriction is real analytic on connected S2; vanishing on that patch forces vanishing everywhere, contradicting its value at d. Smoothness is unnecessary here.
- The same continuous-part argument excludes isolating any nonzero atom among finitely many. The proof does not extend the result to variable coefficients or separately filtered coupled combinations. The directional derivative trace formula follows from zero tangential derivatives on a Dirichlet wall.

### Section 5, equation (8): translation averages and old-wall traces

- Boundedness of K and of the obstacle guarantees that x+sd lies beyond an enclosing sphere for all x near K and s in [L,2L] when L is large.
- The plane term is exactly c p_d. Fubini is valid for the finite angular measure and finite s interval.
- For theta!=d the frequency k(theta.d-1) is nonzero, so the averaged exponential tends to zero, while |K_L|<=1. The exceptional singleton has dS-measure zero.
- Dominated convergence gives ||K_L g||_L1->0 for continuous, hence integrable, g. Each fixed spatial derivative only contributes bounded (ik theta)^beta, yielding uniform C^m convergence.
- Translated outgoing derivatives are O(1/(L-sup_K|x|)), and their weighted averages tend to zero. A compact neighborhood can contain every old boundary, so normalization by nonzero c gives uniform modulus at least 1/2 there for sufficiently large L.

### Section 5, equation (9): complete source and finite-L radiation

- With obstacle normal nu and exterior inner normal -nu, distributional integration gives integral_boundary phi partial_nu U; the U partial_nu phi term vanishes by the whole Dirichlet trace. The plus sign is correct.
- For U(x+sd), the translated source is on partial(D-sd), with the complete translated normal density and the exp(-iks) averaging weight. No normal source is omitted.
- All translated sources leave a fixed compact for large L, explaining local homogeneous convergence without implying the old wall conditions.
- At finite L, the incidence is entire and the scattered average is outgoing outside an enclosing ball of the compact translated-obstacle union. Uniform asymptotics over a finite translation interval justify the outgoing average. No zero-wall geometry is inferred for that union.

### Section 6, equation (10): actual auxiliary fields

- The identity q_tau+s_tau=sin(r)/r+tau cos z+tau cos(r)/r is exact, since the i tau sin(r)/r terms cancel.
- The power series in x.x proves entire holomorphic regularity of sin(r)/r; the radial Helmholtz ODE and cosine equation show q_tau is an entire incidence.
- s_tau=tau exp(ir)/r is homogeneous away from zero, outgoing with constant nonzero far field tau and radiation residual -tau exp(ir)/r^2. Placing zero inside both radial interiors makes it an actual exterior field.

### Section 6, equation (11): both complete analytic walls

- On both intervals, 0<r<2(22/7)+1/10=447/70<32/5. Thus |W-sin r|<=tau(1+32/5)=37/5000.
- W_r=cos r-tau sin r+tau cos(r mu)-tau r mu sin(r mu). Since |sin r|<=1/10 and |mu|<=1, its deviation from cos r is at most 3/400.
- The endpoint magnitude lower bound sin(1/10)>=599/6000 exceeds 37/5000; |cos r|>=199/200 has negative sign on I1 and positive sign on I2.
- Consequently opposite signs at endpoints and a derivative of fixed sign with magnitude >=79/80 give exactly one root per direction in each open band. Analytic IFT and uniqueness glue the local root functions globally, including the poles.
- Positive analytic radial graphs bound star-shaped sets containing zero; radial escape gives connected exteriors. The disjoint bands give strict nesting and radius below 7. W=0 enforces both entire Dirichlet boundaries, and exterior uniqueness proves the explicit fields are actual.

### Section 6: shell positivity and equation (12)

- In the remaining endpoint-band portions of the shell the monotonicity signs make W<0. In the middle interval sin r<=-sin(1/10) dominates the same perturbation bound, so V<0 throughout the shell.
- The shell is connected: radial interpolation identifies it with S2 times an open interval. v=-V is positive in it, smooth on its closure, zero on its boundary and satisfies -Delta v=v.
- For compact smooth complex f=vw, the expansion uses |w|^2 and real v; integrating grad v dot grad(v|w|^2) gives integral v^2|w|^2. This proves the ground-state identity.
- For weak H0^1 eigenfunction phi at eigenvalue 1, testing with phi gives zero quadratic form. H1-density gives compact smooth f_j with form values tending to zero.
- On each compact subdomain v is smooth and bounded below. Division is continuous in H1 there; nonnegative global weighted energies tending to zero force grad(phi/v)=0 locally. Connectedness then gives a single complex scalar. No spectral-gap assumption is required.

### Section 6: complete common-incidence classification

- For equal far fields, the difference of outgoing scattered fields vanishes on the connected outer exterior by Rellich. Because the incidences are the same, total fields coincide there.
- The inner total field is smooth across the outer wall, which lies in its actual exterior, so outer zero trace transfers. Together with its own zero trace and smoothness on the bounded shell closure this gives H0^1(shell).
- Shell simplicity gives U1=aV there. Both are homogeneous on the connected exterior of D1, with their only monopole singularity at zero inside D1. Analytic continuation therefore gives equality on that exterior.
- q-a q_tau=a s_tau-s1 is entire and outgoing outside a ball. Entire-outgoing uniqueness forces q=a q_tau. Conversely scalar multiples are already actual shared solutions.
- This classification never passes through an obstacle and handles all entire incidences, not merely Herglotz L2 densities.

### Section 6, equations (13)-(14): reversal, whole-ball bound and corrections

- The measure is exactly (1-i tau)/(4pi)dS+(tau/2)(delta_e3+delta_-e3). Its distinct nonzero atoms prevent proportionality to the single unit-plane atom.
- The constant far field tau gives h=-i tau/(2pi), H_h=-2i tau sin(r)/r, and bar(q_tau)+H_h=q_tau, consistent with the plus sign in the earlier definition of J.
- For |x|<=7, r_s>=L-7. Radial terms are bounded by (1+tau)/(L-7). Splitting tau cos(z+s) gives the desired tau/2 plane plus a counterpropagating term whose integrated phase has modulus at most 1.
- Multiplying by 2/tau gives exactly (14). Both bound terms decrease for L>7; the rational value at L=10000 is 20029993/99930000<1/2, uniformly on both whole old walls.
- For every L>1, K_L(e3)=1 and |K_L(-e3)|<=1/L<1. The two nonzero atoms therefore forbid A_L q_tau=a q_tau. The complete fixed-pair classification then forbids a common outgoing correction; separately corrected old-wall fields cannot have equal far fields.
- The pure plane is excluded by the same classification. Scaling and rotation preserve the auxiliary argument and change lengths by 1/k; no statement about a new coupled pair of walls or original admissible plane pair is inferred.

### Section 7: smooth-density decay and remote normalization

- A smooth extension G on the closed ball exists by a radial cutoff that is identically zero near zero and identically one near radius one.
- In the latitude average, subtracting DG(t omega) in the e_phi term is valid because its circle average is zero. The mean value bound cancels the square-root denominator and bounds M'_omega uniformly, including the endpoints by continuity.
- The latitude measure is exactly dS=dphi dt. Its Lipschitz average permits one integration by parts, yielding uniform H_g=O(r^-1). The identical argument applies to each smooth derivative density (ik theta)^beta g.
- With c nonzero and |p_d|=1, c+exp(-ikd.x)H_g is bounded below by |c|/2 remotely. Thus q has no remote zeros, m=c^-1+O(r^-1), and grad m=O(r^-1) by the differentiated decay estimates.

### Section 7, equation (15): radiation rigidity

- For w=ms, the field and radial-derivative product rules give w=exp(ikr)f/(cr)+O(r^-2) and (partial_r-ik)w=O(r^-2), without presupposing a homogeneous equation for w.
- If V is homogeneous on some remote exterior, so is w=V-p_d. Then w-c^-1s is homogeneous, outgoing and has identically zero far field there; Rellich makes it zero.
- Nonzero s on the connected actual exterior cannot vanish identically on the remote exterior by analytic continuation. Continuity therefore gives a nonempty remote open set with s nonzero.
- On that set m=c^-1, so H_g=q-c p_d=0. Entire analyticity and finite-measure injectivity force g=0. Both nonzero c and nonzero s are used essentially; smoothness of g supplies the uniform decay estimate.

### Section 7, equation (16): actual volume residual

- The product rule and the homogeneous equation for U give U Delta m+2 grad m dot grad U.
- Since mq=p_d and both q,p_d solve Helmholtz, q Delta m+2 grad q dot grad m=0. Subtracting gives the displayed residual in s and then 2 grad m dot(grad s-s grad q/q).
- All dot products are complex bilinear, as required by the differential product rule. For g and s nonzero, identically vanishing residual on any remote exterior would contradict the preceding rigidity argument.
- Old zero traces are preserved only wherever the factor is regular. The proof claims no cancellation of the volume residual or replacement coupled physical geometry.

### Final deduction and exact arithmetic source

- The dependencies supplied above establish A-E in their stated scopes. The explicit q_tau has two atoms, so its treatment is through the separate classification in D; the proof does not incorrectly apply the single-atom premise of A/B/E to it.
- The exact certificate uses only rational arithmetic for the stated margins, not a numerical PDE solution. Source and output are scheduled for independent execution using the already installed authorized interpreter.
- No original full-class uniqueness, original same-plane counterpair, physical continuation, or formal proof is asserted. The first open arrow for the original program is a source-free coupled construction or uniqueness argument beyond these tested fixed-field/fixed-wall operations.

## Reference verification

- Definitions and foundation boundary; Section 1 equations (1)-(2): Kernel, signs, complete Dirichlet condition and far-field normalization match exactly. Source pages: 71-72 (PDF pages 4-5, zero based).

- Definitions and foundation boundary; Section 1 uniqueness; Sections 6-7: Exact theorem and contextual radiation condition match; no through-solid or inaccessible-component implication is made. Source pages: 80 (PDF page 13).

- Definitions and foundation boundary: contextual Theorem 3.2: The theorem exists as described. Retrieved Herglotz trace operators on a ball, elasticity operators and periodic Maxwell operators are not matches. The finite-measure atom argument is independently proved instead of extending this theorem. Source pages: 81 (PDF page 14).

- Definitions and foundation boundary: Lemma 3.3, Theorem 3.4 and scattering operator: Signs and 2pi normalization match. Number 3.3 is labeled Lemma, rather than Theorem, in the source; this harmless collective-label imprecision does not misidentify or misuse any result. None of the unrelated arXiv returns has been substituted. Source pages: 81-83 (PDF pages 14-16).

- Definitions and foundation boundary: explicit non-use of Theorem 3.5: The submission correctly excludes this theorem from its premise set; A-E do not use it. Source pages: 83-84 (PDF pages 16-17).

Primary source: [David Colton, MSRI 47 (2003)](https://library.slmath.org/books/Book47/files/colton.pdf). The source labels item 3.3 as a lemma; the collective label in the submission is a harmless bibliographic imprecision, not a mathematical error or dependency gap.

## Exact computation and reproducibility

The submitted Fraction-based program was reproduced in `verify_arithmetic.py` and executed using the existing authorized interpreter. Exit code: 0. `CERT.json` and `arithmetic_run.log` contain the complete exact output, matching every submitted value. In particular, derivative_lower=79/80, opposite_endpoint_margin=2773/30000, and average_error_at_L10000=20029993/99930000<1/2.

From the isolated verification workspace, reproduce with:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260918T020718Z_3dd19b98c5eb/verify_arithmetic.py'
```

To reconstruct the mathematical audit, read `prompt.md` in order, compare the numbered records in `AUDIT_RECORDS.json`, and inspect Colton's printed pages 71-72 and 80-84 for the normalization and contextual statements. The certificate checks rational arithmetic only.

## Findings, limitations, and first open arrow

No critical errors and no mathematical gaps were detected. There is no first unsupported line inside the scoped statement. The bounded reviewers' packet-only questions were resolved from the full proof: J uses the required plus sign, and physical fields are explicitly smooth up to the complete boundary.

Exactly one unproved implication outside the accepted scope is: this scoped extraction test (A)-(E) => the original full-class single-plane uniqueness theorem. The proof does not claim that implication. Original goal: ACTIVE_UNRESOLVED. No original admissible same-plane pair, physical continuation, new geometry construction, or formalization is established.

## State and artifact discipline

`STATE_DELTA.json` is an audit-only record and requests no canonical updates. No control file, frozen source, branch, other workspace, or Goal status was changed. `verification.json` uses the required correct/wrong verifier schema; this report uses the repository terminal vocabulary. `CHECKSUMS.sha256` covers the completed audit artifacts and the input packet, excluding itself and the live runtime `log.md`.

