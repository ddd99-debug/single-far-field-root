# Tiny exact coefficient/rational check; no floating-point or scattering work.
$ErrorActionPreference = 'Stop'

# 16 P3((w+w^-1)/2) = 5(w+w^-1)^3 - 12(w+w^-1).
$laurent = @{}
foreach ($j in @(-1,1)) {
    foreach ($k in @(-1,1)) {
        foreach ($l in @(-1,1)) {
            $exponent = $j + $k + $l
            $laurent[$exponent] = [int]$laurent[$exponent] + 5
        }
    }
}
foreach ($j in @(-1,1)) { $laurent[$j] -= 12 }
if ($laurent[-3] -ne 5 -or $laurent[-1] -ne 3 -or
    $laurent[1] -ne 3 -or $laurent[3] -ne 5) {
    throw 'P3 Laurent coefficient identity failed'
}
'EXACT_P3_LAURENT_IDENTITY=PASS'

# Let x=exp(-sigma), A=|alpha|/beta. After multiplying by
# 5(1+A Q^3), lambda is Q^3 x^3 z^-3 times
# [A*16P3(mu_sigma) + 16P3(mu_H)]. Verify every exponent.
$actual = @{}
foreach ($p in @(-3,-1,1,3)) {
    $zPower = $p - 3
    $xPower = 3 - $p
    $actual["1,3,$xPower,$zPower"] = $laurent[$p]
    $qPower = 3 - $p
    $actual["0,$qPower,$xPower,$zPower"] = $laurent[$p]
}
$expected = @{
    '0,0,0,0'=5; '1,3,0,0'=5;
    '0,2,2,-2'=3; '1,3,2,-2'=3;
    '0,4,4,-4'=3; '1,3,4,-4'=3;
    '0,6,6,-6'=5; '1,3,6,-6'=5
}
if ($actual.Count -ne $expected.Count) { throw 'Term count failed' }
foreach ($key in $expected.Keys) {
    if (-not $actual.ContainsKey($key) -or $actual[$key] -ne $expected[$key]) {
        throw "Cleared Laurent identity failed at $key"
    }
}
'EXACT_CLEARED_LAMBDA_IDENTITY=PASS'
$actual.Keys | Sort-Object | ForEach-Object {
    "(A,Q,x,z) exponents ($_): $($actual[$_]) / [5(1+A Q^3)]"
}

[System.Numerics.BigInteger]$n = 21
[System.Numerics.BigInteger]$d = 200
[System.Numerics.BigInteger]$aBound = 21
[System.Numerics.BigInteger]$bBound = 800
[System.Numerics.BigInteger]$num = 3*$bBound*$n*$n*$d*$d*$d*$d +
    11*$aBound*$n*$n*$n*$d*$d*$d +
    3*$bBound*$n*$n*$n*$n*$d*$d +
    5*$bBound*$n*$n*$n*$n*$n*$n
[System.Numerics.BigInteger]$den = 5*$bBound*$d*$d*$d*$d*$d*$d
$gcd = [System.Numerics.BigInteger]::GreatestCommonDivisor($num,$den)
$num /= $gcd
$den /= $gcd
if ($num*1000 -ge $den*7) { throw 'Rational strict upper bound failed' }
"UNIFORM_OFF_CONSTANT_UPPER_BOUND=$num/$den"
"STRICT_COMPARISON=$num/$den < 7/1000 < 1"
'FLOATING_POINT_OPERATIONS=0'
