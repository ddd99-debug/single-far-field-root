# Independent verification: 20260917T132006Z_739feef0f56b

Terminal verdict: PROVED

This verdict applies only to the scoped statement A–C in the supplied proof. The verifier JSON uses the required verdict `correct`. It does not adjudicate original full fixed-frequency uniqueness.

RH_MODE: AUDIT_RH
Model policy: gpt-6-astra / ultra, inherited for the root and both bounded mathematical review roles.
Allowed history visibility: supplied statement/proof, explicit verification contract and skill instructions, current run artifacts, and the primary paper cited by the proof. No prior author verdict, old route result, or another workspace was a proof premise.

## Statement and hypotheses

For the homogeneous Dirichlet total-field model explicitly defined in Section 2, take the coefficient-one plane at fixed k>0 and unit direction d, with the stated exp(ikr)F/r far-field normalization. Obstacles are bounded, smooth and one-sided with connected exteriors; all frequency derivatives fix geometry and direction. Part A additionally assumes a strictly nested fixed pair with equal full far fields at k. Its conclusion is the exact positive shell identity and nonzero first derivative of their far-field difference. Part B refutes the scalar zero-set criterion using actual nested balls and restores the original k,d by scaling and rotation. Part C gives the exact squared-norm zero set and strict quadratic behavior.

## Dependency reconstruction

The sequential record in CHECK_DETAILS.json verifies the compactness/coercivity and analytic outgoing DtN construction, the Fredholm uniqueness argument and fixed-boundary parameter regularity, the Rellich identification of the actual common exterior, the homogeneous outgoing derivative at equality, both whole-wall Green identities, and the analytic consequences.

The sphere check separately reconstructs the full incident and outgoing expansions, the sign in the scalar formula, the positive Hankel amplitude recurrence, the complete infinite tail, the exact rational finite head and trigonometric remainders, the two necessary coefficient contradiction, and the scaling relation.

The sole paper reference was queried through native arXiv theorem search before primary-source comparison. Its actual PDF labels the matching identity Lemma 3.7; the search and HTML label it Lemma 13. The real Neumann-data spaces, nonresonance hypotheses and finite-dimensional restriction are correctly described and are not transferred to the fixed-plane obstacle problem. See [the primary v3 paper](https://arxiv.org/pdf/1709.08756), pages 12–13.

## Exact computation

The verbatim certificate was executed with the user-authorized installed interpreter:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe cert.py`

Working directory: `sphere_certificate_audit/`.

Exit code: 0. Stderr: empty. The emitted JSON equals the supplied output:
- 29.424643 < Z(5/2) < 29.424644;
- -6.849021 < Z(3) < -6.849020;
- the exact rational infinite-tail majorant is less than 10^-75.

These bounds concern the complete infinite sum, by the separately checked analytic tail argument. No floating residual, finite-mode equality, numerical root or model consensus is used as an exact theorem. The probe/NaN and historical WEB error were not used as evidence.

## First unsupported line and scope limitations

No false or unsupported implication was found within A–C. The proposed global step R=0 implies equality of full far fields is explicitly refuted by B. Outside the verified scope, the single first open arrow is: a hypothetical nested equality giving J(k)=0 and J''(k)>0 implies exclusion of that equality. The supplied proof correctly leaves that implication unproved.

Homogeneous Dirichlet scattering is the convention defined by the proof. Strict nesting excludes an equal empty pair. No different boundary condition or degenerate non-strict pair is part of this acceptance.

No canonical control, branch, device-B, Goal, or frozen-source changes were made. No runtime or package was installed, upgraded or replaced. This is an isolated verification result and no promotion of original full uniqueness.

## Reproducibility and evidence

- CHECK_DETAILS.json: complete persisted statement/reference checks.
- reference_search_raw.json: actual native theorem-search response.
- sphere_certificate_audit/cert.py: supplied exact source, preserved verbatim.
- sphere_certificate_audit/cert.json and stdout.log: independently regenerated output.
- sphere_certificate_audit/stderr.log and exit_code.txt: raw execution status.
- sphere_certificate_audit/RESULT.md: bounded independent mathematical reconstruction.
- verification.json: strict verifier output.
- DEPENDENCY_GRAPH.mmd: scope-aware proof dependency graph.
- CHECKSUMS.sha256: immutable run artifacts, excluding the live runtime log, input packet and checksum file itself.

