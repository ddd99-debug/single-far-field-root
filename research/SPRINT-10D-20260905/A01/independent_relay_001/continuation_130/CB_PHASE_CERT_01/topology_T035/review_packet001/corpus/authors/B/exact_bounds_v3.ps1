$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Numerics
function Q($a,$b=1) {
  $aa=[System.Numerics.BigInteger]::Parse([string]$a)
  $bb=[System.Numerics.BigInteger]::Parse([string]$b)
  if($bb -eq 0){throw 'zero denominator'}
  if($bb -lt 0){$aa=-$aa;$bb=-$bb}
  $g=[System.Numerics.BigInteger]::GreatestCommonDivisor([System.Numerics.BigInteger]::Abs($aa),$bb)
  [pscustomobject]@{a=$aa/$g;b=$bb/$g}
}
function Mul($x,$y){Q ($x.a*$y.a) ($x.b*$y.b)}
function AddQ($x,$y){Q ($x.a*$y.b+$y.a*$x.b) ($x.b*$y.b)}
function SubQ($x,$y){Q ($x.a*$y.b-$y.a*$x.b) ($x.b*$y.b)}
function DivQ($x,$y){Q ($x.a*$y.b) ($x.b*$y.a)}
function PowQ($x,[int]$n){Q ([System.Numerics.BigInteger]::Pow($x.a,$n)) ([System.Numerics.BigInteger]::Pow($x.b,$n))}
function LT($x,$y){($x.a*$y.b) -lt ($y.a*$x.b)}
function LE($x,$y){($x.a*$y.b) -le ($y.a*$x.b)}
function Txt($x){[string]$x.a+'/'+[string]$x.b}
function DF([int]$n){$p=[System.Numerics.BigInteger]::One;for($j=1;$j -le $n;$j+=2){$p*=$j};$p}
function Assert($ok,$label){if(-not $ok){throw "FAILED: $label"};[pscustomobject]@{check=$label;passed=$true}}
$checks=@()
$contam=Q (512*36) ((4*18-6)*(2*18-1)*(2*18-3))
$checks+=Assert (LT $contam (Q 1 4)) 'lower Neumann contamination < 1/4 for n>=18, z<=6'
$srel=AddQ (Q 1 66) (Q 4 70)
$checks+=Assert (LT $srel (Q 1 8)) 'sum abs off-diagonal angular coefficients < u_n/8'
$checks+=Assert (LE (Q 1) (Q (DF 15) ([System.Numerics.BigInteger]::Pow([System.Numerics.BigInteger]6,8)))) 'L8(6)>=L0(6)'
$checks+=Assert (LE (Q 1) (Q (DF 13) ([System.Numerics.BigInteger]::Pow([System.Numerics.BigInteger]6,6)))) 'L7(6)>=L1(6)'
# exp(6)<512 is certified by a finite rational Taylor sum plus its geometric tail.
$term=Q 1;$expSum=Q 1
for($m=1;$m -le 24;$m++){$term=Mul $term (Q 6 $m);$expSum=AddQ $expSum $term}
$expRemainder=DivQ (Mul $term (Q 6 25)) (SubQ (Q 1) (Q 6 26))
$expUpper=AddQ $expSum $expRemainder
$checks+=Assert (LT $expUpper (Q 512)) 'rational Taylor upper exp(6)<512'
$modal=@()
foreach($z in @((Q 5 2),(Q 6))){
  $t=DivQ (PowQ $z 19) (Q (DF 35))
  $sq=DivQ (Mul (Q 34848 49) (PowQ $t 2)) (SubQ (Q 1) (DivQ (PowQ $z 2) (Q (37*37))))
  $checks+=Assert (LT $sq (Q 1 100000000)) ('modal norm tail n>=18 <1/10000 at z='+ (Txt $z))
  $modal +=[pscustomobject]@{z=(Txt $z);squared_norm_upper=(Txt $sq);norm_upper='1/10000'}
}
# Ordinary Legendre tail after L=24 for each of the eighteen modes n<=17.
# Uniform lambda<=310. The parity-specific anchor alpha16 or alpha17 has modulus<=1.
$even=Q 1
foreach($l in @(18,20,22,24,26)){$even=Mul $even (Q 4 (3*($l*($l+1)-310)))}
$odd=Q 1
foreach($l in @(19,21,23,25)){$odd=Mul $odd (Q 4 (3*($l*($l+1)-310)))}
# Subsequent coefficient ratios <=1/24; geometric L2 factor <2.
$lowOut=Mul (Q (9*352*2)) (AddQ $even $odd)
$checks+=Assert (LT $lowOut (Q 1 40000)) 'all finite-mode ordinary output tail after24 <1/40000'
$total=AddQ (Q 1 10000) (Q 1 40000)
$checks+=Assert (LE $total (Q 1 8000)) 'full ordinary output epsilon_j,24 <=1/8000'
$mid=@()
$roundedMid=@()
$zi=0
foreach($z in @((Q 5 2),(Q 6))){
  $sumSq=Q 0
  $modeRows=@()
  for($n=12;$n -le 17;$n++){
    $delta=Q (512*$z.a*$z.a) (($z.b*$z.b)*(4*$n-6)*(2*$n-1)*(2*$n-3))
    $checks+=Assert (LT $delta (Q 1)) ('positive denominator at n='+$n+', z='+(Txt $z))
    $bl=DivQ (PowQ $z $n) (Q (DF (2*$n+1)))
    $low=Q 0;$uprod=Q 1
    for($l=$n-2;$l -ge 0;$l-=2){
      $uprod=DivQ $uprod (Q ($n*($n+1)-$l*($l+1)-4))
      $low=AddQ $low (Mul $uprod (DivQ (PowQ $z $l) (Q (DF (2*$l+1)))))
    }
    # |u_n|<=sqrt((2n+1)/2)<5; positive lower resolvent and upper Bessel majorant.
    $incident=Mul (Q 10) (AddQ $low (Mul (Q 100 99) $bl))
    $Ln=DivQ (Q (DF (2*$n-1))) (PowQ $z ($n+1))
    $f=DivQ (Mul (Q 99 7) $incident) (Mul (SubQ (Q 1) $delta) $Ln)
    $sumSq=AddQ $sumSq (PowQ $f 2)
    $modeRows +=[pscustomobject]@{n=$n;incident_upper=(Txt $incident);response_upper=(Txt $f)}
  }
  $tailParts=$modal[$zi].squared_norm_upper.Split('/')
  $fullSquared=AddQ $sumSq (Q $tailParts[0] $tailParts[1])
  if($zi -eq 0){$rounded=Q 1 100000000000}else{$rounded=Q 3 100}
  $checks+=Assert (LT $fullSquared (PowQ $rounded 2)) ('full omitted modal n>=12 norm below '+(Txt $rounded)+', z='+(Txt $z))
  $roundedMid +=[pscustomobject]@{z=(Txt $z);sum_squared_upper=(Txt $fullSquared);strict_norm_bound=(Txt $rounded)}
  $zi++
  $mid +=[pscustomobject]@{z=(Txt $z);modes=$modeRows;sum_squared_response_bounds=(Txt $sumSq)}
}
[pscustomobject]@{
  arithmetic='exact System.Numerics.BigInteger rational; no floating point scattering';
  geometry='J034/v1 c=2 a1=5/4 a2=3';
  dependency='lead M002 outgoing-series author proof read and reconstructed; no independent acceptance';
  contamination=(Txt $contam);off_angular_l1=(Txt $srel);exp6_upper=(Txt $expUpper);
  modal_tails=$modal;even_angular_product=(Txt $even);odd_angular_product=(Txt $odd);
  finite_modes_output_tail=(Txt $lowOut);full_output_tail=(Txt $total);modes12to17=$mid;full_omitted_modal_tail=$roundedMid;
  checks=$checks
}|ConvertTo-Json -Depth 8
