# R1 finite algebra reproduction

A.ps1, B.ps1, C1.ps1 and C2.ps1 are byte-identical copies of the four frozen packet sources, made before execution. SOURCE_MANIFEST.json records their source paths and hashes. All were run only here and returned exit 0.

These are weak finite algebra checks. B's seed-ratio assertion is tautological. C1 prints the P3 derivative values and translation coefficient without testing them. A's translation tests are substituted numerator identities, and its Hankel test covers only l=0,...,4. B's scalar determinant is a printed consequence. A PASS line does not certify an all-mode tail, analytic inverse, geometry, actual field or boundary adjoint. The independent mathematical assessment is in ../REPORT.md.

EXEC_RESPONSES.json preserves the exact exposed command response objects. The .output.txt aliases preserve their output strings in UTF-8 with the returned CRLF line endings. RUN_MANIFEST.json binds the copies and outputs and records comparison with the frozen exposed output (for C, the JSON output member).

To reproduce only these finite checks, invoke each copied .ps1 in a fresh PowerShell process and retain the resulting output separately. Do not overwrite the frozen packet, current receipt, or current output aliases. No other code or dependency installation is needed for the supplied checks.

