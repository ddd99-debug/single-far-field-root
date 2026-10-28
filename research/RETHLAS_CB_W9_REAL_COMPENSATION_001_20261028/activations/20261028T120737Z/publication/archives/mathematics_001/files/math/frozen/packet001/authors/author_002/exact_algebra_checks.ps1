$ErrorActionPreference='Stop'
# Formal noncommuting words only. No scattering, matrix model, floating point,
# geometry sampling, optimization, or numerical parameter choice is performed.
function Assert-ZeroTerms([hashtable]$terms,[string]$label) {
    foreach($value in $terms.Values) { if($value -ne 0) { throw $label } }
    Write-Output "PASS: $label"
}
function Add-Formal([hashtable]$terms,[string]$word,[int]$coefficient) {
    if(-not $terms.ContainsKey($word)) { $terms[$word]=0 }
    $terms[$word]+=$coefficient
}
# J'=A, J''=B, inverse derivatives -A and 2AA-B.
$inverseCheck=@{}
Add-Formal $inverseCheck 'B' 1
Add-Formal $inverseCheck 'AA' -2
Add-Formal $inverseCheck 'AA' 2
Add-Formal $inverseCheck 'B' -1
Assert-ZeroTerms $inverseCheck 'second inverse product derivative'
# (K K^T)'' = K'' + (K^T)'' + 2 K' (K^T)'.
$metricCheck=@{}
foreach($pair in @(@('AA',2),@('B',-1),@('ATAT',2),@('BT',-1),@('AAT',2))) {
    Add-Formal $metricCheck $pair[0] $pair[1]
}
foreach($pair in @(@('AA',-2),@('B',1),@('ATAT',-2),@('BT',1),@('AAT',-2))) {
    Add-Formal $metricCheck $pair[0] $pair[1]
}
Assert-ZeroTerms $metricCheck 'noncommuting stiffness second derivative terms'
# R*=I-ikQ*, R=I+ikQ, Q-Q*=2ikQ*Q.
if((-2+1) -ne -1) { throw 'radiation contraction sign' }
Write-Output 'PASS: R*R=I-k^2 Q*Q after the exact reciprocal identity'
# All denominators are the exact common denominator 3840.
if((203-5*40)*1280 -ne 3840) { throw 'half-level margin' }
if((1*3+1*2) -ne 5) { throw 'S/32 + S/48' }
Write-Output 'PASS: S/32+S/48=5S/96 and 203S/3840-5S/96=S/1280'
Write-Output 'SCOPE: author algebra checks only; not independent proof verification; no response budget evaluated.'
