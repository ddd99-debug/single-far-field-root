# Independent analysis review: selected width-four departure

Reviewer C089 ANALYSIS, nonauthor. RH_MODE=RETHLAS_ONLY. Review of the exact final compact packet; the older first-step review does not automatically certify these new coefficients.

Manifest SHA256: 704f243a01ae9599d541f58e6d2fecb3a509fd19364cb3b92449b5d17e11e9e6.

Selected foundation SHA256: 4a2fd4bb9b7fd624a10627e97f1b22a8b39d5d7d38ee9428fa69471b36012b27.

Final departure proof SHA256: 1e533f2eecfc3b8505eebe60dbef90a6e2aa075edaf4b5e81133462ecd3b2d50.

## Exact object and dependencies

This is the current retained endpoint4 to endpoint5 in A2, with the same coefficient-one incidence, original k,d, complete radial solids and exact rational coefficient difference. I independently checked every current/new primal coefficient and control against the retained A2 fixture, and all 97 complex selected W coefficients on each side against the exact sums of nine original derivative columns. The smaller fixture is not a rounded reconstruction. All 26 final carrying hashes and sizes are checked in WIDTH4_MANIFEST_REVIEW.json. Selected foundation sections2–4 are exact copies of the previously independently reconstructed mathematical sections.

## Continuous reconstruction

The real Euler source is -h*q=-eta*partial_r U on the actual current complete wall. For e=U-V, the trial trace is not zero: partial_r e=(omega.nu)*partial_nu e-omega_T.grad_Gamma b. Hence ||partial_r e||2<=9G+7q0 follows from the full outgoing DtN bound 8G+7q0. The retained tangential term is essential.

The selected derivative error has complete trace norm at most T=sqrt(512*pi)*d0+||eta||infinity*(9G+7q0). Each reciprocal complete testing field has normal trace norm <=16sqrt(512*pi). This supplies both the point error 16sqrt(512*pi)*T and L2 error 16sqrt(4*pi*512*pi)*T. The same T, with the separately proved rotation-derivative response constant 5862, supplies H2 error. The H2 estimate is not inferred from an arbitrary L2 error.

Whole-wall source jets cover both poles and all meridians on 512 cells at P512, order20 and Cauchy radius1/64. The integrands here are analytic scalar functions of mu: outgoing finite Hankel sums in nonzero r(mu), Legendre polynomials and the exact incident exponential. The Cauchy majorant retains the radial derivative of every outgoing term and the exact polynomial eta. There is no branch-chart obstruction here and no unbounded omitted field tail. All finite outgoing trials have their singular center inside their own solid.

The primal fields at both endpoints are separately certified on their actual complete walls. The new wall is never used as if it carried the old exact normal derivative, and no exact old field is continued through its solid. The finite remainder is the difference of three complete far fields, not an assertion of a uniform Taylor remainder.

## Exact arithmetic and angular content

WIDTH4_EXACT_ENCLOSURES_REVIEW.json independently recombines the complete source transfer with Fraction arithmetic, an independent Machin enclosure of pi and integer-square-root enclosures. It validates all side errors, all actual norm/point/slope/remainder intervals, every rational PartB outer box, and the ratio <.992722. It does not use the author's interval class for that aggregation.

The exact all-angle integrals retain exp(plusminus2i(1-mu)); the local unit incident phases cancel only in single-wall norm estimates. The actual common variation C uses these same two real controls. The optical consistency check uses a separately bounded forward point, not an L2 embedding.

For H2 I independently reconstructed the zonal (I-Delta) expression, including s=-2i on the plus polynomial and s=+2i on the minus polynomial. The transformed polynomial degree is98 and the code extends every required exponential moment through degree196. Truncating the translation exponential at degree M produces a genuine global polynomial of degree96+M; its uniform remainder is bounded by 8*2^(M+1)/(M+1)!. The orthogonal angular projection therefore has no larger error. Adding the source-derived H2 error divided by 1+(L+1)(L+2) bounds every omitted actual physical mode. The finite local expansion is never promoted to exact band limitation of the actual response.

## Computation completion record

The independent exact all-angle and endpoint programs completed with byte-identical outputs. The full selected source replay completed in 1087.0294642448425 seconds on both 512-cell walls. Every mathematical field matches the author output; only elapsed time and relocated input provenance differ. The subsequent physical, optical and H2/tail programs also match every mathematical field; the optical output is byte-identical. WIDTH4_REPLAYS_REVIEW.json records the exact hashes and differing metadata fields. Its independent Fraction checks also verify the stated H2, global-degree128 tail and optical outer bounds.

## Scope and first unsupported implication

No unsupported implication was found in the frozen selected proof, its exact error transfer, and completed numerical comparisons. The statement proves one selected first-order descent, actual endpoint decrease, real C, complete point/H2/tail bounds and one full-step remainder. It does not prove an inverse estimate, approximate cancellation, a uniform nonlinear neighborhood or continued descent.

The first open continuation arrow is uniform realization of further residual-decreasing real controls with bounded higher-order cost and a useful complete second remainder on a nondegenerate neighborhood. This is not supplied by the positive finite-step certificate or contradicted by the separate weak-norm obstruction.

## Reproduction

Run check_width4_binding.py, prepare_width4_replays.py, the copied source/directional/endpoint programs under independent_width4, then the copied physical, optical and angular programs. Run check_width4_exact_enclosures.py, check_width4_manifest.py and check_width4_replays.py. Full source, exact JSON, stdout and stderr remain under this review directory. Operational failures and repaired review-script assumptions are disclosed in OPERATIONAL_SCOPE.md.
