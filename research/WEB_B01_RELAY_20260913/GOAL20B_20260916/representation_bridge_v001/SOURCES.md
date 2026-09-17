# Sources and inherited-evidence boundary

## Exact direct mathematical inputs

The full paths, SHA256 and sizes are in INPUT_FILES.json. B1/B2/B3 are the three prior GOAL20B original versions,
not newly reviewed or promoted results. S24 is WEB-B01-R026/v024_goal20_same_phase_fredholm. S31 is
WEB-B01-R026/v031_goal20_schur_feedback. The actual 512-mode coefficient formula is also checked against S24's
original code and its bound coefficient inputs. The old 192x3 array is bound to S31's original input manifest
and its generating code. No original research main was run.

## Primary external normalizations checked in this reply

[EXT1] NIST Digital Library of Mathematical Functions, section 10.49, especially 10.49.6 and 10.49.17--18.
https://dlmf.nist.gov/10.49
This supplies the exact spherical-Hankel finite form and positive square-sum normalization. The bounds,
source cancellation and physical representation transfer are proved in RESULT; DLMF does not certify them.

[EXT2] NIST Digital Library of Mathematical Functions, section 18.12, equation 18.12.11.
https://dlmf.nist.gov/18.12
This supplies the Legendre generating function. The finite-Laurent positivity and derivative bounds used
here are derived from it in RESULT.

Both pages were read in this reply on 2026-09-16. No external claim of novelty or independent review is made.
All numerical quantities in the new acceptance raw are computed from immutable local inputs by the included
new program, not taken from the external webpages.
