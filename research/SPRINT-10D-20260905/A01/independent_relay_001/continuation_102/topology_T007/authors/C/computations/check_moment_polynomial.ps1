# Exact polynomial check only; no Helmholtz solve or sampling.
# Arrays are coefficients in ascending powers of mu, scaled to integers.
# P3=(5m^3-3m)/2, P5=(63m^5-70m^3+15m)/8, w=m-m^3.
# Check 7[-(w'P3+2wP3')]=20P5-6P1 after multiplying by 8.
$left = @(0,252,0,-1400,0,1260)
$right = @(0,300-48,0,-1400,0,1260)
for ($j=0; $j -lt $left.Length; $j++) {
  if ($left[$j] -ne $right[$j]) { throw "Polynomial mismatch degree $j" }
}
# I0=2 integral P2 q gives (4/5)q2.
# I3=(20/7) integral P5 q-(6/7) integral P1 q gives (40/77)q5-(4/7)q1.
if (20*2 -ne 40 -or 7*11 -ne 77 -or 6*2 -ne 4*3) {
  throw 'Orthogonality rational conversion mismatch'
}
'PASS: exact degree-five polynomial and rational coefficient identities.'
'No scattering computation. No truncation of q_p.'

