# Sources and precise scope

All mathematical inputs retain their existing author-candidate status. No independent audit was run.

S1 — `sources/R002_SOURCE_original.md`: frozen exact a,b; source normalization; the exact auxiliary
sphere zero identities, Wronskian and isolated axisymmetric double spectrum. Repository path and
commit/blob are in INPUT.json. No old root or spectral computation was rerun.

S2 — `sources/R026_COMPLETE_GRAPH_original.md`: Theorem A, full augmented PDE graph and moving-domain
analytic convergence, especially §§4–6. Exact original blob `1ccf6ebbe2dfa763ef396b3cddd9e6b765dc868e`
was verified against the mounted original. This is the load-bearing nonlinear input. Its hypotheses
at the NEW root are checked in RESULT §§6–7. We did not independently audit its entire ancestry.
The original 24-file graph ZIP is preserved unchanged in dependencies/; its four full proof sources
are additionally readable in dependencies/graph_sources/. Those old codes were not executed.

S3 — `sources/R026_MODAL_original.md`: the attached v011 complete Legendre/P3 matrix and source
normalization. The present proof writes every matrix entry and verifies the whole operator, not just
its fourteen-coefficient necessary tests. This attachment is not the different remote source-compactification draft.

E1 — NIST DLMF §10.49, equations 10.49.1, 10.49.6, 10.49.17–18: exact terminating spherical Hankel
formula and the positive coefficient sum of squares. The sharpened bound exp(x²/(n+1)) is derived
in RESULT, not quoted as an undocumented numerical asymptotic.
`https://dlmf.nist.gov/10.49`

E2 — NIST DLMF §10.53, equation 10.53.1: complete spherical Bessel power series. The verifier encloses
its whole remainder by an explicit eventual term ratio; no fixed angular truncation is accepted.
`https://dlmf.nist.gov/10.53`

E3 — NIST DLMF §10.60, equation 10.60.7: full plane-wave Legendre expansion.
`https://dlmf.nist.gov/10.60`

The user contract is preserved in `sources/GOAL20_START_original.md`; it is an execution instruction,
not mathematical evidence. It supersedes the earlier four-reply method/budget but not old proofs.

Current remote root state was read at `c5e6f368e4612fa9abfa6153613478e22c569c47`. Its latest v013
is background only for this new branch proof, not a replacement for S2. No mathematical claim is
inferred from a PR body, status flag, hash alone, or an uninspected transcript.
