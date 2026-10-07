# Exact integer checks for B001/B002/B004. No field solve or floating arithmetic.
$ErrorActionPreference = 'Stop'
$checks = [System.Collections.Generic.List[object]]::new()
function Assert-IntegerZero([string]$name, [bigint]$value) {
    if ($value -ne 0) { throw "Exact check failed: $name; residual=$value" }
    $checks.Add([pscustomobject]@{name=$name;exact_residual=$value.ToString();passed=$true})
}
function Assert-IntegerPositive([string]$name, [bigint]$value) {
    if ($value -le 0) { throw "Exact strict inequality failed: $name; numerator=$value" }
    $checks.Add([pscustomobject]@{name=$name;exact_positive_numerator=$value.ToString();passed=$true})
}

# cos(C_out)=1/2 when 4c=1 and r_out^2/a^2=3.
Assert-IntegerZero 'outer normal cosine 1/2, cross multiplied' ([bigint](2*(3-1)-(3+1)))
# In Q(sqrt(3)), (5-2s)(3-4s)=13(3-2s).
Assert-IntegerZero 'hidden cosine rationalization, constant coefficient' ([bigint](5*3+(-2)*(-4)*3-13*3))
Assert-IntegerZero 'hidden cosine rationalization, sqrt(3) coefficient' ([bigint](5*(-4)+(-2)*3-13*(-2)))
# x=(6-8s)/13: 13*x^2-12*x-12=0, after multiplication by 13^2.
Assert-IntegerZero 'hidden 2cos minimal polynomial, constant coefficient' ([bigint](13*(6*6+3*8*8)-12*13*6-12*13*13))
Assert-IntegerZero 'hidden 2cos minimal polynomial, sqrt(3) coefficient' ([bigint](13*2*6*(-8)-12*13*(-8)))
Assert-IntegerZero 'primitive coefficients gcd' ([System.Numerics.BigInteger]::GreatestCommonDivisor([bigint]13,[bigint]12)-1)
Assert-IntegerPositive '2-sqrt(3)>0 by squaring' ([bigint](4-3))
Assert-IntegerPositive 'sqrt(3)<7/4 by squaring' ([bigint](49-16*3))
Assert-IntegerPositive 'sqrt(5)<5/2 by squaring' ([bigint](25-4*5))
Assert-IntegerPositive 'lambda lower factor 36/25 exceeds one' ([bigint](36-25))
Assert-IntegerZero 'coercivity ratio (36-25)/(36+25)=11/61' ([bigint](61*(36-25)-11*(36+25)))
Assert-IntegerZero 'lifting factor 1+61/11=72/11' ([bigint](11+61-72))

[pscustomobject]@{
    status='EXACT_INTEGER_IDENTITIES_PASSED'
    scope='Algebra and constants only; no scattering computation, source estimate, or original-target proof'
    arithmetic='integer coefficient calculations in Q(sqrt(3)); no floating point'
    hidden_2cos_primitive_polynomial='13*x^2-12*x-12'
    hidden_2cos_conjugate_sum='12/13 (not an integer)'
    pi_bound_used_in_written_proof='pi>3, not numerically evaluated by this script'
    checks=$checks
} | ConvertTo-Json -Depth 5
