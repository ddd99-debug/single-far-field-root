# Sources and exact roles

[S1] `sources/v025_RESULT.md` / `sources/v025_HANDOFF.md`: supplied round-12 complete statement,
finite 131-dimensional assembly, input basis, current endpoint distinction, and unresolved physical Schur obligations.

[S2] `sources/v024_RESULT_original.md`: supplied round-11 matched-domain geometry, original source and
moving-output formulas. Used under its original AUTHOR_CHECKED_PARTIAL_RESULT status, not independently audited.

[S3] `sources/R025_JORDAN_RESULT_original.md`: R025/v001_jordan_index, exact Git blob
`23346ddd8b1addb84dd835f9ceec8b86dc797ed3`. Its geometrically predefined Hardy space and J=P_+tau
isomorphism for each Sobolev order are reused. The quantitative half-order energy inequality in the current RESULT
is derived explicitly; it is not a claimed prior inverse bound for the PDE.

[EXT1] NIST DLMF §18.12, equation 18.12.11, Legendre generating function.
Official address: https://dlmf.nist.gov/18.12#E11
The source supports the generating identity. Splitting its two factors gives the exact Laurent coefficients
used in the present calculation. The annular coefficient formula, its zero row, and the full endpoint application
are derived in RESULT; the ordinary origin-centered Lagrange inversion theorem is not silently applied to a Laurent function.

All direct input bytes are locked by `INPUT_FILES.json`. The parent archive is
`WEB_B01_GOAL20_ROUND12_MATCHED_HEAD_ASSEMBLY.zip`, SHA256
`86f601421f7715363e5cea8db509f37e18d1e64d3c263a2425bd200558ef585f`.
Its CRC and 122 payload hashes were actually verified before use. The nested R025 source was additionally
checked against its exact Git blob. No missing physical operator estimate is replaced by a hash or a status label.
