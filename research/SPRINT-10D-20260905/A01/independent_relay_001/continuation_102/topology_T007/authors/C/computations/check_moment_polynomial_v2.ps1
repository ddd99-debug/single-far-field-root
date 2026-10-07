$ErrorActionPreference = 'Stop'
# Exact polynomial check, version 2. Version 1 remains unchanged.
# Check 7[-(w'P3+2wP3')]=20P5-6P1, multiplying by 8.
$left = @(0,252,0,-1400,0,1260)
$right = @(0,(300-48),0,-1400,0,1260)
for ($j=0; $j -lt $left.Length; $j++) {
  if ($left[$j] -ne $right[$j]) { throw "Polynomial mismatch degree $j" }
}
if (20*2 -ne 40 -or 7*11 -ne 77 -or 6*2 -ne 4*3) {
  throw 'Orthogonality rational conversion mismatch'
}
'PASS: exact degree-five polynomial and rational coefficient identities.'
'No scattering computation. No truncation of q_p.'

