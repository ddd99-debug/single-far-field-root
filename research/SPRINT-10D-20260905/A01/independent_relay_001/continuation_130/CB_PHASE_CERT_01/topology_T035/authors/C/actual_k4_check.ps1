$ErrorActionPreference='Stop'
function Q($numerator,$denominator=1) {
  $a=[System.Numerics.BigInteger]::Parse([string]$numerator)
  $b=[System.Numerics.BigInteger]::Parse([string]$denominator)
  if($b -le 0){throw 'nonpositive denominator'}
  $g=[System.Numerics.BigInteger]::GreatestCommonDivisor([System.Numerics.BigInteger]::Abs($a),$b)
  [pscustomobject]@{a=$a/$g;b=$b/$g}
}
function Times($x,$y){Q ($x.a*$y.a) ($x.b*$y.b)}
function Plus($x,$y){Q ($x.a*$y.b+$y.a*$x.b) ($x.b*$y.b)}
function FracText($x){$x.a.ToString()+'/'+$x.b.ToString()}
$df=[System.Numerics.BigInteger]::One
for($j=1;$j -le 35;$j+=2){$df*=$j}
$tailReturns=@()
foreach($z in @((Q 5 2),(Q 6))) {
  $zn=[System.Numerics.BigInteger]::Pow($z.a,19)
  $zd=[System.Numerics.BigInteger]::Pow($z.b,19)*$df
  $tail=Times (Q 34848 49) (Q ($zn*$zn) ($zd*$zd))
  $tail=Times $tail (Q (1369*$z.b*$z.b) (1369*$z.b*$z.b-$z.a*$z.a))
  $ok=($tail.a*100000000 -lt $tail.b)
  if(-not $ok){throw 'actual modal tail bound failed'}
  $tailReturns +=[ordered]@{z=(FracText $z);squared_norm_bound=(FracText $tail);strictly_below='1/100000000';passed=$ok}
}
$sum=[System.Numerics.BigInteger]::Zero
for($n=0;$n -le 17;$n++) { $term=[System.Numerics.BigInteger]($n*($n+1)+9);$sum+=$term*$term }
$M2=Plus (Times (Q 30976 49) (Q $sum)) (Q 1 100000000)
$K=Times (Q 33 14) $M2
if($K.a -ge 1000000000*$K.b){throw 'rounded quartic bound failed'}
$result=[ordered]@{
  arithmetic='exact BigInteger rational only';
  physical_object='same J034/v1; all actual spheroidal angular modes';
  high_modal_tail_checks=$tailReturns;
  low_endpoint_square_sum=$sum.ToString();
  actual_axial_response_norm_squared_upper=(FracText $M2);
  actual_K4_upper=(FracText $K);
  convenient_strict_K4_upper='1000000000';
  Theta_sign='NOT_COMPUTED';
  dependencies='C005 proof; actual M002 outgoing representation and B001 full analytic high-mode denominator reconstructed; no verdict premise'
}
$json=$result|ConvertTo-Json -Depth 8
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'actual_k4_check.return.json'),$json,[System.Text.UTF8Encoding]::new($false))
$json
