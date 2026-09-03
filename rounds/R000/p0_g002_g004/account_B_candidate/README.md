# G-002--G-004 arbitrary-open-set bridge candidate

```text
TASK_ID = R000-P0-G002-G004-MANUAL-001
CLAIMS = G-002,G-003,G-004
DEVICE = B
ACCOUNT = yuezidd-eng
MODEL = gpt-5.6-sol
REASONING_LEVEL = HIGHEST
ROLE = G-002--G-004 bridge-repair mathematician
BASE_COMMIT = 7b0246d50e222c86b1e4ae468791a011ab559c4d
BRANCH = author/r000-p0-g002-g004-h01-v1
CANDIDATE_VERDICT = SUPPORTED_G002_G004_COMPLETE_DERIVATION
FIRST_UNPROVED_OR_FALSE_LINE = NONE
FIRST_GAP_CLASS = NONE
CANDIDATE_ONLY = TRUE
CANONICAL_PROMOTION_AUTHORIZED = FALSE
NEW_PROJECT_MATHEMATICS_ADVANCED = FALSE
```

## Outcome

This candidate closes exactly the first evidence break identified by Issue
#74 and then completes the already indicated elementary chain through G-004.
For every valid nonempty connected component

\[
G\subset A_i:=K^\circ\setminus\overline D_i,
\qquad K:=\mathbb R^3\setminus\Omega_\infty,
\]

with the side and index fixed as in ROUND009 Theorem 7.1, the physical total
field satisfies

\[
0\ne u_i|_G\in H_0^1(G;\mathbb C),\qquad
\int_G\nabla u_i\cdot\nabla\overline\phi
=k^2\int_Gu_i\overline\phi
\quad(\phi\in H_0^1(G;\mathbb C)).
\]

Moreover, `\(\Re(u_i|_G)\)` and `\(\Im(u_i|_G)\)` are independent real
weak Dirichlet eigenfunctions at `\(k^2\)`.  Consequently the corresponding
real and complex weak eigenspaces both have dimension at least two.

The repaired form-domain step is constructive.  It uses the distance to
`\(G^c\)`, a smooth distance cutoff, a boundary-layer estimate that remains
valid when `\(\partial G\)` has positive measure, mollification strictly
inside `\(G\)`, and a diagonal sequence.  No trace theorem or regularity of
`\(\partial G\)` is used.

## Statement audit

The fixed variables and hypotheses are:

- one `\(k>0\)` and one `\(d\in\mathbb S^2\)`;
- bounded smooth sound-soft obstacles `\(D_1,D_2\)` whose physical
  exteriors `\(X_i=\mathbb R^3\setminus\overline D_i\)` are connected;
- the same coefficient-one incident field `\(e^{ikx\cdot d}\)` and equal
  complete complex far fields;
- `\(\Omega_\infty\)` is only the unbounded connected component of
  `\(X_1\cap X_2\)`;
- `\(G\)` is a nonempty connected component of one specified physical side
  `\(A_i\)`, not an arbitrary component of a symmetric difference.

The merged G-001 candidate supplies `\(u_1=u_2\)` only in
`\(\Omega_\infty\)` and supplies connected-domain UCP.  Issue #74 accepts
the boundedness, boundary typing, zero continuous boundary values, and the
finite boundary/interior-cover construction of the zero extension.  This
candidate rechecks their exact use but does not broaden those passed gates.

Here `\(H_0^1(G;\mathbb F)\)` means the closure of
`\(C_c^\infty(G;\mathbb F)\)` in `\(H^1(G;\mathbb F)\)`, for
`\(\mathbb F=\mathbb R\)` or `\(\mathbb C\)`.  The notation
`\((-\Delta_G^D-k^2)z=0\)` is used only for the displayed weak form-domain
identity; no additional operator-domain regularity is imported.

## Proof-plan comparison

| Plan | Form-domain step | Disposition |
|---|---|---|
| A | Invoke the historical quasi-everywhere capacity characterization. | Rejected: Issue #74 identified this as the first unbound theorem. |
| B | Cut off by `\(\eta(\operatorname{dist}(x,G^c)/\varepsilon)\)`, estimate the interior boundary layer, mollify below the support distance, and diagonalize. | Selected and completed in `G002_H01_APPROXIMATION_LEMMA.md`. |
| C | Mollify the zero extension directly. | Rejected: convolution can cross `\(G^c\)` and does not by itself produce `\(C_c^\infty(G)\)`. |

After Plan B, the selected G-002--G-004 route is the weak Helmholtz identity,
merged connected-domain UCP in `\(X_i\)`, two explicit rayside sequences,
and separate real/imaginary-part analysis of a complex linear relation.

## Candidate artifact map

| Artifact | Exact role |
|---|---|
| `G002_H01_APPROXIMATION_LEMMA.md` | constructive arbitrary-open-set H01-SELF-001 proof |
| `G002_EIGENDOMAIN_CHAIN.md` | exact geometry instantiation, weak eigen-equation, and nonzeroity |
| `G003_G004_MULTIPLICITY_CHAIN.md` | real independence and real/complex multiplicity-two conclusions |
| `INSTANTIATION_MAP.md` | hypothesis-to-evidence and theorem-card map |
| `HOSTILE_SELF_AUDIT.md` | adversarial verification and stop-rule audit |
| `SOURCE_PROVENANCE.csv` | exact task, audit, and Git-byte provenance |
| `RESULT.json` | machine-readable candidate verdict and gate statuses |
| `SHA256SUMS.txt` | exact coverage of the other eight candidate files |

## Exact source-byte gate

The six repository sources named by Issue #75 were read from the exact Git
blobs at `BASE_COMMIT`; the hashes below are over Git bytes, not a platform's
line-ending-transformed worktree view.

| Source | Git-byte SHA-256 |
|---|---|
| `control/PROJECT_CHARTER.md` | `8620a7199ec5c8395bc38dc66311d8e4ff237ea02d2daf73dfe5b91bca9d2f16` |
| `rounds/R000/p0_g001/account_B_candidate/G001_EXACT_STATEMENT.md` | `b334b9f6dec67d3eb8b62708f710316d8c0a05ab831be0cae988338859f49f6b` |
| `rounds/R000/p0_g001/account_B_candidate/G001_UCP_COMPONENT.md` | `296b531cbe1530ff580ed243990fb114fa63ee9eccaf77ac4d6ffbe5c075c6aa` |
| `rounds/R000/p0_g001/account_B_candidate/RESULT.json` | `3a695246c3ac397871f59c0f2f45cdb1466d8527e2c6ea44a28e98d9d8a97893` |
| `evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET/evidence/ROUND009_MULTIAGENT_CAMPAIGN_MASTER_CN.md` | `b1881d62099e64ef49bd9a2db7eb17ef48e2117a2d5142f40b389539da679e93` |
| `rounds/R000/adjudication/account_A_root_result/files/R000_REPAIRED_CANDIDATE/CLAIM_LEDGER.csv` | `4c03983921dfa7df564ade38f6173a0ec08cef7200c50e0c5e3854e4c9daf991` |

No external source or web theorem is load-bearing.  Issue #74 is used as the
authorized audit decision and repair specification, not as a replacement for
the mathematical source bytes.

## Reproduction

Run from the repository root:

```bash
sha256sum -c rounds/R000/p0_g002_g004/account_B_candidate/SHA256SUMS.txt
python3 -m json.tool rounds/R000/p0_g002_g004/account_B_candidate/RESULT.json >/dev/null
python3 -m py_compile scripts/validate_pr_policy.py
python3 -m unittest -v tests/test_validate_pr_policy.py
git diff --check
```

Only the nine files in this directory belong to this candidate.  G-001 and
ROUND009 are unchanged.  No statement at G-005, UA-GLOBAL-001, OPEN-18.2, or
any later spectral or geometric consequence is begun or promoted.  A fresh
Device-A fixed-head audit is required before any canonical promotion.
