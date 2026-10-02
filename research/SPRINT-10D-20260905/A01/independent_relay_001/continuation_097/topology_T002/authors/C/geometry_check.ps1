$ErrorActionPreference = 'Stop'
# Exact rational arithmetic with .NET BigInteger; no floating-point scattering.
function New-Rational($numerator, $denominator) {
    [System.Numerics.BigInteger]$num = $numerator
    [System.Numerics.BigInteger]$den = $denominator
    if ($den -eq 0) { throw 'zero denominator' }
    if ($den -lt 0) { $num = -$num; $den = -$den }
    $divisor = [System.Numerics.BigInteger]::GreatestCommonDivisor([System.Numerics.BigInteger]::Abs($num), $den)
    return [pscustomobject]@{n=$num/$divisor; d=$den/$divisor}
}
function Add-Rational($left, $right) { New-Rational ($left.n*$right.d+$right.n*$left.d) ($left.d*$right.d) }
function Multiply-Rational($left, $right) { New-Rational ($left.n*$right.n) ($left.d*$right.d) }
function Format-Rational($value) { if ($value.d -eq 1) { "$($value.n)" } else { "$($value.n)/$($value.d)" } }
function Assert-Rational($value, $expected) {
    if ((Format-Rational $value) -ne $expected) { throw "expected $expected, received $(Format-Rational $value)" }
}

$eigenvalues = @((New-Rational 1 4), (New-Rational 4 1), (New-Rational 4 9))
$squaredPoints = @(
    @((New-Rational 4 5), (New-Rational 1 5), (New-Rational 0 1)),
    @((New-Rational 0 1), (New-Rational 5 32), (New-Rational 27 32))
)
$rows = @()
foreach ($point in $squaredPoints) {
    $norm = New-Rational 0 1
    $form = New-Rational 0 1
    $normalNorm = New-Rational 0 1
    for ($index=0; $index -lt 3; $index++) {
        $norm = Add-Rational $norm $point[$index]
        $form = Add-Rational $form (Multiply-Rational $eigenvalues[$index] $point[$index])
        $normalNorm = Add-Rational $normalNorm (Multiply-Rational (Multiply-Rational $eigenvalues[$index] $eigenvalues[$index]) $point[$index])
    }
    Assert-Rational $norm '1'
    Assert-Rational $form '1'
    $rows += [ordered]@{
        coordinates_squared_over_a_squared=@($point | ForEach-Object { Format-Rational $_ })
        sphere_form=(Format-Rational $norm)
        ellipsoid_form=(Format-Rational $form)
        normal_norm_squared_over_a_squared=(Format-Rational $normalNorm)
        cos_normal_angle_squared=(Format-Rational (New-Rational $normalNorm.d $normalNorm.n))
    }
}
if ($rows[0].normal_norm_squared_over_a_squared -ne '13/4') { throw 'first endpoint failed' }
if ($rows[1].normal_norm_squared_over_a_squared -ne '8/3') { throw 'second endpoint failed' }
Assert-Rational (Add-Rational (New-Rational 13 4) (New-Rational -8 3)) '7/12'
foreach ($eigenvalue in $eigenvalues) { if ($eigenvalue.n -eq $eigenvalue.d) { throw 'eigenvalue one' } }
$witnessOne = Multiply-Rational (New-Rational 3 2) (New-Rational 3 2)
$witnessTwo = Multiply-Rational (New-Rational 3 4) (New-Rational 3 4)
Assert-Rational (Multiply-Rational $eigenvalues[0] $witnessOne) '9/16'
Assert-Rational (Multiply-Rational $eigenvalues[1] $witnessTwo) '9/4'

[ordered]@{
    method='PowerShell .NET BigInteger exact rational arithmetic; no floating point'
    diagonal_A=@($eigenvalues | ForEach-Object { Format-Rational $_ })
    endpoints=$rows
    entire_arc_sphere_and_ellipsoid_forms='cos(t)^2+sin(t)^2=1'
    entire_arc_normal_norm_squared='(13/4)*cos(t)^2+(8/3)*sin(t)^2'
    strict_endpoint_gap='7/12'
    no_eigenvalue_one=$true
    nonnesting_witnesses_checked=$true
    all_assertions_passed=$true
    scope='Finite exact rational geometry only; the PDE proof is analytic'
} | ConvertTo-Json -Depth 8
