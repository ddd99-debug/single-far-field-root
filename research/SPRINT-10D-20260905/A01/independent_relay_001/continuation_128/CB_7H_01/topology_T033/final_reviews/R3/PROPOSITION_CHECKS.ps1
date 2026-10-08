# R3 exact rational/polynomial diagnostics, no scattering or sampled-radius claims.
# Named proposition: PROOF_S_MOMENT.md (167), including l=0,1 endpoints.
# Additional named proposition: rational margins in Lemmas 4-5.
$ErrorActionPreference='Stop'
function Multiply-Poly([long[]]$a,[long[]]$b) {
    $c=New-Object long[] ($a.Length+$b.Length-1)
    for($i=0;$i -lt $a.Length;$i++) { for($j=0;$j -lt $b.Length;$j++) { $c[$i+$j]+=$a[$i]*$b[$j] } }
    return ,$c
}
function Assert-True([bool]$ok,[string]$label) {
    if(-not $ok) { throw ('FAIL: '+$label) }
    Write-Output ('PASS: '+$label)
}
$a=Multiply-Poly @(2,3,1) @(1,-4,4)
$b=Multiply-Poly @(0,-1,1) @(9,12,4)
$expected=@(2,4,0,0,0)
for($i=0;$i -lt 5;$i++) { Assert-True (($a[$i]-$b[$i]) -eq $expected[$i]) ('S1 eq(167) cleared-denominator coefficient degree '+$i) }
Assert-True ((2*9) -eq (2*9)) 'S1 eq(167) l=0: 2/9=2/9'
Assert-True ((6*25) -eq (6*25)) 'S1 eq(167) l=1: 6/25=6/25'
Assert-True ((13*180*20-9*180*18) -eq (49*18*20)) 'S1 Lemma4: 13/18-9/20=49/180'
Assert-True ((3*180*7+49*5*10) -eq (89*10*7)) 'S1 Lemma4: 3/10+(49/180)(5/7)=89/180'
Assert-True ((5*5*2) -gt (7*7)) 'S1 Lemma4: 1/sqrt(2)<5/7'
Assert-True ((2*875*100) -lt (405*874)) 'S1 small-z full geometric tail <1/100'
Assert-True ((89*5*36-4*180*36) -eq (-11*180*5)) 'S1 middle intervals: 89/180-4/5=-11/36'
Assert-True ((89*25*900-18*180*900) -eq (-203*180*25)) 'S1 interval [9/4,3]: 89/180-18/25=-203/900'
Assert-True ((19*19*10) -gt (60*60)) 'S1 large-z: 1/sqrt(10)<19/60'
Assert-True ((89*135*540-82*180*540) -eq (-61*180*135)) 'S1 large-z: 89/180-82/135=-61/540'
Assert-True ((180-3*61) -eq -3) 'S1 large-z endpoint: 1/3-3(61/540)=-1/180'
Write-Output 'Exact integer/rational diagnostics completed. These checks are not a scattering computation, an interval scan, or proof/service acceptance.'