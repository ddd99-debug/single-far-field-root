$ErrorActionPreference = 'Stop'
# Tiny exact rational check for A003. No scattering, parameter scan or certificate replay.
[long]$seedNumerator = 71 * 71 * 181
[long]$boundNumerator = 960 * 960
[long]$commonDenominator = 1000000
[long]$positiveGap = $boundNumerator - $seedNumerator
if ($seedNumerator -ne 912421 -or $boundNumerator -ne 921600 -or $positiveGap -ne 9179) { throw 'Exact integer identity failed.' }
'A003 exact rational squared bound'
"seed upper square numerator = $seedNumerator"
"(24/25)^2 numerator = $boundNumerator"
"common denominator = $commonDenominator"
"strict positive numerator gap = $positiveGap"
'Only integer operations occurred. Physical seed identities are proved in A003; no actual-anchor flux bound was computed.'
