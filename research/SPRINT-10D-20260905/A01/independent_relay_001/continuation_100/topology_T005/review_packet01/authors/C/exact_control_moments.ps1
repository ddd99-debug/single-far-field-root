$ErrorActionPreference = 'Stop'
function Multiply-Polynomial($aPolynomial, $bPolynomial) {
    $resultPolynomial = @{}
    foreach ($aDegree in $aPolynomial.Keys) {
        foreach ($bDegree in $bPolynomial.Keys) {
            $totalDegree = [int]$aDegree + [int]$bDegree
            if (-not $resultPolynomial.ContainsKey($totalDegree)) { $resultPolynomial[$totalDegree] = [long]0 }
            $resultPolynomial[$totalDegree] += [long]$aPolynomial[$aDegree]*[long]$bPolynomial[$bDegree]
        }
    }
    return $resultPolynomial
}
function Integrate-Scaled($polynomial) {
    # Returns exactly 27720 times the integral on [-1,1].
    $integralNumerator = [long]0
    foreach ($degree in $polynomial.Keys) {
        if (([int]$degree % 2) -eq 0) {
            $divisionRemainder = [long]0
            $factor = [Math]::DivRem([long]55440,[long]([int]$degree+1),[ref]$divisionRemainder)
            if ($divisionRemainder -ne 0) { throw 'Nonintegral common-denominator factor' }
            $integralNumerator += [long]$polynomial[$degree]*$factor
        }
    }
    return $integralNumerator
}
$polyB16=@{0=21;2=-105;4=315;6=-231} # 16(P0-P6)
$polyP3twice=@{1=-3;3=5}
$polyP2twice=@{0=-1;2=3}
$polyMu=@{1=1}
if ((Integrate-Scaled $polyB16) -ne 32*27720) { throw 'P0 moment failed' }
if ((Integrate-Scaled (Multiply-Polynomial $polyP3twice $polyB16)) -ne 0) { throw 'P3 moment failed' }
if ((Integrate-Scaled (Multiply-Polynomial $polyMu $polyB16)) -ne 0) { throw 'mu moment failed' }
if ((Integrate-Scaled (Multiply-Polynomial (Multiply-Polynomial $polyMu $polyP3twice) $polyB16)) -ne 0) { throw 'mu P3 moment failed' }
if ((Integrate-Scaled (Multiply-Polynomial $polyP2twice $polyB16)) -ne 0) { throw 'P2 moment failed' }
'Exact normalized spherical moments: P0=1, P3=0, mu=0, mu*P3=0, P2=0'
'Therefore: a0 pairing=1; Q1=Q2=0; R=(partial3-i)q0 pairing=-i; real R pairing=0'
'Endpoint plane pairing=0; affine slope p-q0 real pairing=-1'
'PASS: integer polynomial integrals only; no actual adjoint realizability inferred'
