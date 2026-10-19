# Exact rational checks using the existing PowerShell/.NET runtime.
# Variant 002 preserves the unexecuted Python source after python.exe returned
# exit 1 with no stdout. No environment installation or external-path search.
$ErrorActionPreference = 'Stop'
function New-Rat([bigint]$Numerator,[bigint]$Denominator) {
    if ($Denominator -eq 0) { throw 'Zero denominator' }
    if ($Denominator -lt 0) { $Numerator=-$Numerator; $Denominator=-$Denominator }
    $divisor=[bigint]::GreatestCommonDivisor([bigint]::Abs($Numerator),$Denominator)
    return @{ n=($Numerator/$divisor); d=($Denominator/$divisor) }
}
function Add-Rat($Left,$Right) { New-Rat ($Left.n*$Right.d+$Right.n*$Left.d) ($Left.d*$Right.d) }
function Scale-Rat($Value,[bigint]$Scalar) { New-Rat ($Value.n*$Scalar) $Value.d }
function Equal-Rat($Left,$Right) { return ($Left.n*$Right.d -eq $Right.n*$Left.d) }
function Add-Poly($Left,$Right) {
    $sum=@{}
    foreach ($key in $Left.Keys) { $sum[$key]=$Left[$key] }
    foreach ($key in $Right.Keys) {
        if ($sum.ContainsKey($key)) { $sum[$key]+=$Right[$key] } else { $sum[$key]=$Right[$key] }
    }
    return $sum
}
$harmonic=New-Rat 0 1
$factorial=[bigint]1
for ($index=0; $index -lt 16; $index++) {
    $harmonicNext=Add-Rat $harmonic (New-Rat 1 ($index+1))
    $factorialNext=$factorial*($index+1)
    $sign=if ($index%2 -eq 0) { 1 } else { -1 }
    # All coefficients are divided by the symbolic common factor kappa^(n+1)/(2pi).
    $leftOne=New-Rat (-$sign*($index+1)*($index+1)*$harmonicNext.n) ($factorialNext*$factorialNext*$harmonicNext.d)
    $leftTwo=New-Rat ($sign*$harmonic.n) ($factorial*$factorial*$harmonic.d)
    $left=Add-Rat $leftOne $leftTwo
    $right=New-Rat (-$sign*($index+1)) ($factorialNext*$factorialNext)
    if (-not (Equal-Rat $left $right)) { throw "E coefficient mismatch at $index" }
    $harmonic=$harmonicNext
    $factorial=$factorialNext
}
# Scaled independent symbols c=i*C/2, u=U/2, mm=i*M_-/2,
# mp=i*M_+/2, n=i*nu*B/2. Substitute u=-c+mm-mp-n.
$referenceWithoutU=@{c=-1;mm=1;mp=-1;n=-1}
$negativeSolvedU=@{c=1;mm=-1;mp=1;n=1}
$residual=Add-Poly $referenceWithoutU $negativeSolvedU
if (@($residual.Values | Where-Object { $_ -ne 0 }).Count -ne 0) { throw 'Reference conversion mismatch' }
# The full-kernel defect budget: -deltaI + f - c - u, deltaI=-c-u.
$budget=Add-Poly @{c=1;u=1;f=1} @{c=-1;u=-1}
if ($budget.f -ne 1 -or $budget.c -ne 0 -or $budget.u -ne 0) { throw 'Kernel budget mismatch' }
if (-not (Equal-Rat (Scale-Rat (New-Rat 1 4) 2) (New-Rat 1 2))) { throw 'Endpoint coefficient mismatch' }
$report=[ordered]@{
    kind='EXACT_ALGEBRA_SANITY_CHECKS'
    executed_source='math_checks_002.ps1'
    arithmetic='System.Numerics.BigInteger rational arithmetic; no floating point'
    checks=@(
        @{id='E_series_inhomogeneity';coefficient_indices=@(0,15);passed=$true;limitation='Finite checks; all-index recurrence is proved in the markdown'},
        @{id='source_cut_reference_and_layer_sign';passed=$true},
        @{id='full_kernel_defect_budget_is_identity';passed=$true},
        @{id='single_characteristic_endpoint_coefficient';passed=$true;limitation='Geometric limit estimates are in the markdown'}
    )
    original_theorem_verified=$false
    independent_review=$false
    numeric_certificate=$false
}
$outputFile=Join-Path (Get-Location).Path 'results/R009_A/MATH_CHECKS_RAW_001.json'
$outputDirectory=[IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'results/R009_A'))
if (-not ([IO.Path]::GetFullPath($outputFile).StartsWith($outputDirectory+[IO.Path]::DirectorySeparatorChar))) { throw 'Outside output directory' }
$content=$report|ConvertTo-Json -Depth 10
$stream=[IO.File]::Open($outputFile,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try { $bytes=[Text.UTF8Encoding]::new($false).GetBytes($content+"`n");$stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
$content
