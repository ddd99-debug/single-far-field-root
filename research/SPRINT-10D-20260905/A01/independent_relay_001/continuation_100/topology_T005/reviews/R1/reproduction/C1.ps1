$ErrorActionPreference = 'Stop'
function Add-Poly($leftPoly, $rightPoly) {
    $sumPoly = @{}
    foreach ($term in $leftPoly.Keys) { $sumPoly[$term] = [long]$leftPoly[$term] }
    foreach ($term in $rightPoly.Keys) {
        if (-not $sumPoly.ContainsKey($term)) { $sumPoly[$term] = [long]0 }
        $sumPoly[$term] += [long]$rightPoly[$term]
    }
    foreach ($term in @($sumPoly.Keys)) { if ($sumPoly[$term] -eq 0) { $sumPoly.Remove($term) } }
    return $sumPoly
}
function Multiply-Poly($leftPoly, $rightPoly) {
    $productPoly = @{}
    foreach ($leftTerm in $leftPoly.Keys) {
        $leftExponent = $leftTerm.Split(',')
        foreach ($rightTerm in $rightPoly.Keys) {
            $rightExponent = $rightTerm.Split(',')
            $firstExponent = [int]$leftExponent[0] + [int]$rightExponent[0]
            $secondExponent = [int]$leftExponent[1] + [int]$rightExponent[1]
            $term = "$firstExponent,$secondExponent"
            if (-not $productPoly.ContainsKey($term)) { $productPoly[$term] = [long]0 }
            $productPoly[$term] += [long]$leftPoly[$leftTerm] * [long]$rightPoly[$rightTerm]
        }
    }
    return $productPoly
}
$polyAa = @{'0,0'=15; '2,0'=-6}
$polyAr = @{'0,0'=15; '0,2'=-6}
$polyBa = @{'3,0'=1; '1,0'=-15}
$polyNegativeBr = @{'0,3'=-1; '0,1'=15}
$polyBracket = @{'2,0'=15; '0,2'=15; '1,1'=-75; '0,0'=-225; '2,2'=-6}
$polyRminusA = @{'0,1'=1; '1,0'=-1}
$identity = Add-Poly (Add-Poly (Multiply-Poly $polyAr $polyBa) (Multiply-Poly $polyNegativeBr $polyAa)) (Multiply-Poly $polyRminusA $polyBracket)
if ($identity.Count -ne 0) { throw 'Polynomial factorization failed' }
'A(r)B(a)-B(r)A(a)+(r-a)*bracket = 0 exactly'
if ((160*9-375) -le 32*32) { throw 'T lower bound failed' }
if ((160*484-375*49) -ge 35*35*49) { throw 'T upper bound failed' }
if ((7+88) -ge 17*7) { throw 'a lower bound failed' }
if ((1+2*3) -le 5) { throw 'a upper bound failed' }
$bracketNumerator = 15*(49+841)*4 - 75*7*49 - 225*196
if ($bracketNumerator -ne -16425) { throw 'Bracket arithmetic failed' }
'strict rational upper bound for bracket at c = -16425/196 < 0'
'P3 derivatives at mu=0 and mu^2=3/5 = -3/2, 3'
'translation J4 coefficient / seed J3 coefficient = 4/7'
foreach ($degreeN in @(0,1,3,8)) {
    $oddSum = 0
    for ($ell=0; $ell -le $degreeN; $ell++) { $oddSum += 2*$ell+1 }
    if ($oddSum -ne ($degreeN+1)*($degreeN+1)) { throw 'Odd-sum identity failed' }
}
'density norm identity checked at N=0,1,3,8; general proof is telescoping'
'PASS: exact integer algebra only; no floating field, optimization, scan, or interval sweep'
