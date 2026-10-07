# R1 result: static selection has a forced global branch cover

Terminal verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Requested/inherited model gpt-6-astra / ultra; effective backend UNVERIFIED. This is author research, not an independent audit or service verification. Original problem remains UNRESOLVED.

## Object and exact new result

The object is a hypothetical original distinct admissible same-data pair, with its two actual coefficient-one plane-wave fields. A candidate material A is separately assumed admissible, and its connected exterior G_A must be covered by the two true domains G_1 union G_2.

For O_j=G_A intersect G_j, a component is forced if it is unbounded or meets the actual original material D_(3-j). Let V_j be the union of these components. The complete proof in PROOF.md establishes:

1. V_1 union V_2=G_A. Every other true-domain component is a bounded containment leaf in exactly one forced opposite component.
2. Any homogeneous static selection of the two actual fields must equal U_j on V_j. Thus the candidate field is unique if it exists; choosing finite spatial labels supplies no additional field freedom.
3. Such a field exists exactly when every opposite forced overlap lies in an entire original common-fluid component on which U_1=U_2. Equality on a retained open part requires equality on that whole original component.
4. The physical sound-soft condition is exactly the separate complete trace test U_j=0 on partial A intersect closure(V_j). Together with the overlap criterion it is necessary and sufficient for a physical selected field with the original incident coefficient and exact same far field.
5. In a disagreement component H, every retained connected piece K must be a bounded full component of the rejected true-domain intersection. Its rejected access to infinity and to the other original material has been cut. Global connection can still pass through a smooth open patch of the rejected original wall, using the selected field.

This is a global accessibility and uniqueness classification for a fixed candidate A. It goes beyond a local fluid seam calculation without pretending to classify arbitrary original pairs.

## Complete wall and old-source accounting

PROOF.md includes all boundary points through S_j=partial A intersect closure(V_j), including junction points. It derives the whole-space identity

    (Delta+k^2)(1_(G_A)F - 1_(G_j)U_j)
      = (partial_nu_A F)delta_(partial A)
        - (partial_nu_j U_j)delta_(partial D_j).

Material faces require zero Dirichlet trace and retain their actual, generally nonzero normal sources. When an old wall is now fluid, the true other field is defined through it; either its genuine continuation cancels the old zero-extension source or it replaces a full neighborhood. No source is erased while keeping the old full field fixed.

## Exact hostile test and execution

HOSTILE_TEST.md constructs a local annular-cylinder model with nu=9/2 and fields r^nu cos(nu theta_j) exp(ikz). Two positive material wedges have equal fields on one common component and opposite fields on another. A third positive wedge cuts the latter into two pieces carrying opposite labels while the relative exterior stays connected. Every relative original and new wall face is exactly zero, with nonzero normal density +/- (9/2)r^(7/2)exp(ikz).

The example is explicitly auxiliary: its annular-cylinder cap traces are nonzero, its complete R^3 walls are absent, and it is not coefficient-one plane-wave scattering with outgoing correction. It refutes an overstrong local/topological separator exclusion, not original uniqueness.

The installed permitted Python interpreter executed exact_checks.py successfully with exit code 0. exact_checks.stdout.json records exact rational/trigonometric checks and all 2373 admissible finite cycle-cover assignments for sizes 3 through 9. All forced-cover and containment-leaf assertions passed. These checks are diagnostics, not a PDE numerical certificate.

## Scope, failures, and exactly one first open arrow

No assertion of a new actual physical obstacle, a new admissible same-data pair, original uniqueness, or a reduction of all original pairs has been proved. The endpoints A=D_1,D_2 remain valid selections and are not new counterexamples. Connected exterior alone does not make every true-domain intersection component forced; the local model exhibits its exact failure.

First open arrow:

    a hypothetical original same-data pair
      -> a nonendpoint admissible A satisfying the proved cover/matching/
         full-zero-wall criterion, or a contradiction intrinsic to that pair.

The next executable physical test is to specify a proposed A geometrically, compute its forced component cover before solving any seam problem, and then evaluate the actual U_j trace on every S_j. The angular test shows why closing or smoothing its walls without recomputing the physical response is not such a test.

## Reproducibility and provenance

Read PROOF.md, then HOSTILE_TEST.md. Run exact_checks.py with C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. Native memory records use branch C083_R1_static_accessibility under the original problem id. SEARCH_RAW_2.json preserves an actual native theorem-search response; its off-target results were not imported into the proof. No current other author's packet, Git, Goal, verifier, package installer, external model session or Device B was used.
