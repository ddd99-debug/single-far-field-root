$ErrorActionPreference = 'Stop'
function Fraction([bigint]$n, [bigint]$d) {
    if ($d -eq 0) { throw 'zero denominator' }
    if ($d -lt 0) { $n = -$n; $d = -$d }
    $g = [bigint]::GreatestCommonDivisor([bigint]::Abs($n), $d)
    return ,@([bigint]::Divide($n,$g), [bigint]::Divide($d,$g))
}
function Add($x,$y) { return ,(Fraction ($x[0]*$y[1]+$y[0]*$x[1]) ($x[1]*$y[1])) }
function Subtract($x,$y) { return ,(Fraction ($x[0]*$y[1]-$y[0]*$x[1]) ($x[1]*$y[1])) }
function Check($label,$x,$n,$d) {
    $want = Fraction $n $d
    if (($x[0] -ne $want[0]) -or ($x[1] -ne $want[1])) { throw "failed: $label" }
    return "$label : $($x[0])/$($x[1]) PASS"
}
$lines = New-Object 'System.Collections.Generic.List[string]'
$lines.Add('Exact rational checks only. No scattering, model search, optimization or proof verification.')
$lines.Add((Check 'S/32 + S/48' (Add (Fraction 1 32) (Fraction 1 48)) 5 96))
$lines.Add((Check '203S/3840 - 5S/96' (Subtract (Fraction 203 3840) (Fraction 5 96)) 1 1280))
$lines.Add((Check '1 - 2/256' (Subtract (Fraction 1 1) (Fraction 2 256)) 127 128))
$lines.Add((Check '(3/2)^3 / (1/2)^2' (Fraction (3*3*3*2*2) (2*2*2)) 27 2))
$sum = Fraction 0 1
for ([int]$ell=1; $ell -le 64; $ell++) {
    [bigint]$l = $ell
    $term = Fraction (2*$l+1) ($l*$l*($l+1)*($l+1))
    $difference = Subtract (Fraction 1 ($l*$l)) (Fraction 1 (($l+1)*($l+1)))
    if ($term[0] -ne $difference[0] -or $term[1] -ne $difference[1]) { throw "telescoping summand $ell" }
    $sum = Add $sum $term
}
$lines.Add((Check 'first 64 telescoping summands' $sum 4224 4225))
$lines.Add('The infinite telescoping limit and spherical evaluation inequality are proved analytically in PROOF section 5; the finite check alone does not prove them.')
$taskRoot = Split-Path -Parent $PSScriptRoot
$logPath = Join-Path $taskRoot 'results/W9/EXACT_CHECKS.log'
[IO.File]::WriteAllLines($logPath,$lines,(New-Object Text.UTF8Encoding($false)))
$lines
