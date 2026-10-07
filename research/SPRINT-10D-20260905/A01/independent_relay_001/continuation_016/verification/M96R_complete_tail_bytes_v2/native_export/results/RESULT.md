# Fresh complete verification result

Terminal verdict: AUDIT_FAILED

The required `verification.json` has verdict `wrong`, with zero critical errors and three proof-completeness gaps. This is rejection of the complete submitted proof under the required zero-gap rule, not a counterexample to its formulas or to the original obstacle conjecture.

RH_MODE=AUDIT_RH. Allowed history: the current supplied task packet and fresh verifier deductions only. Requested/configured roles: gpt-6-astra / ultra; effective backend identity UNVERIFIED. No prior verdict was imported. No installation, new dispatcher, runtime replacement, branch/control change, publication, merge, Goal manipulation or Lean claim occurred.

The unchanged source was decoded to 8666 bytes with SHA-256 `6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94`. Its fresh M02 run reproduced the complete 125460-byte certificate, SHA-256 `c5de86f8fd92cb81f6098a220d0b34c9ee13ebd0ea9713f9cb53aa033e55da8f`, byte for byte. All nested values, source hash, line endings and interpreter metadata agree. `certificate_comparison.json` records the comparison; unchanged code and raw logs are in `reproduction_02/`. The initial verifier wrapper's terminal-newline extraction failure and its files remain preserved; that attempt never executed the author program.

The infinite linear inverse and reconstruction, both block joins, low modes, smooth outgoing convergence and polar factors were checked separately from the finite computation. The uniform radial estimates, controlled differentiated remainders, first-field coefficient asymptotics, exact radiation correction order 1/3 and type, and directional noncancellation lower bound were checked. The exact commutator and source algebra are valid for the displayed source. The necessary growth calculation has the correct constant sqrt(2ab), conditional on the actual-scalar identification. METHOD's auxiliary inference counterexamples are valid. Diagnostic summaries were not used as proof or independently re-created without their diagnostic source files.

The three gaps are: the second-order wall derivation identifying the displayed quadratic source; the identification of the quotient s_l with the imaginary outgoing coefficient and original trace/QTAIL condition; and the separate proof that y_l(a) is nonzero in the low degrees used by (35). The determinant argument does not prove the last prerequisite. Concrete repairs are in `verification.json` and `source_qtail_audit.md`; they have not been inserted into the author proof.

First unsupported implication in the submitted proof: the selected first-order wall relation implies that the displayed g is the original quadratic wall source (Proposition 5, immediately before (31)).

No original fixed-k,d coefficient-one obstacle alternative is resolved. The stated research open problem remains the nonlinear two-wall mismatch lower bound after exact cancellations; QTAIL and the distinct QTAIL4 remain undecided. No canonical mathematical claim is promoted.

## Evidence and reproduction

- `linear_certificate_audit.md`: exact arithmetic, roots, M02 matrix, infinite inverse and complete wall reconstruction.
- `asymptotic_audit.md`: uniform constants, remainders, all-degree radiation asymptotics and exact growth upper/lower bounds.
- `source_qtail_audit.md`: commutator, conditional scalar analysis, ground-state and flux arguments, all three gaps and explicit repairs, METHOD checks.
- `memory_snapshot/`: persisted statement/reference/error/event/report records used in synthesis.
- `DEPENDENCY_GRAPH.mmd`: proof dependencies and missing bridges.
- `STATE_DELTA.json`: audit-local outcome only, with no control-state changes.
- `CHECKSUMS.sha256`: hashes of all regular files in this run directory except itself and the live runtime `log.md`.

Re-run the stored unchanged source with argument `02` under the permitted installed interpreter in another newly created reproduction root, retaining its relative source/log directory layout. The source resolves its output from `parents[3]`. Do not overwrite the preserved run. No environment installation is needed.

The only named external background reference, [DLMF 10.19](https://dlmf.nist.gov/10.19), was checked after the required arXiv theorem-search attempt. It is not a premise for the author's uniform remainders or sharp tails. All bounds actually used were reconstructed from the supplied formulas.
