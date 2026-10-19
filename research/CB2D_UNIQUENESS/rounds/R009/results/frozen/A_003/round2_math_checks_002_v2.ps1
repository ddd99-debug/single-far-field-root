$ErrorActionPreference='Stop'
# Exact algebra checks only. No scattering solve, fitted density or numerical certificate.
function Rat([bigint]$n,[bigint]$d) {
  if($d -eq 0){throw 'zero denominator'}
  if($d -lt 0){$n=-$n;$d=-$d}
  $g=[bigint]::GreatestCommonDivisor([bigint]::Abs($n),$d)
  return [pscustomobject]@{n=($n/$g);d=($d/$g)}
}
function AddRat($a,$b){return (Rat ($a.n*$b.d+$b.n*$a.d) ($a.d*$b.d))}
function MulRat($a,$b){return (Rat ($a.n*$b.n) ($a.d*$b.d))}
function RatText($a){return ($a.n.ToString()+'/'+$a.d.ToString())}
function Integrate01($p){
  $v=Rat 0 1
  for($j=0;$j -lt $p.Count;$j++){$v=AddRat $v (Rat ([bigint]$p[$j]) ([bigint]($j+1)))}
  return $v
}
function PolyMul($a,$b){
  $c=New-Object 'System.Numerics.BigInteger[]' ($a.Count+$b.Count-1)
  for($i=0;$i -lt $a.Count;$i++){for($j=0;$j -lt $b.Count;$j++){$c[$i+$j]+=[bigint]$a[$i]*[bigint]$b[$j]}}
  return ,$c
}
$rows=@()
$jcoef=New-Object 'System.Numerics.BigInteger[]' 9
for($n=0;$n -le 8;$n++){
  $v=[bigint](($n+1)*($n+2)*($n+3)/6)
  if($n % 2 -eq 1){$v=-$v};$jcoef[$n]=$v
}
$product=PolyMul $jcoef @([bigint]1,4,6,4,1)
$ok=($product[0] -eq 1)
for($n=1;$n -le 8;$n++){$ok=$ok -and ($product[$n] -eq 0)}
$rows+=[pscustomobject]@{name='circle_local_conformal_factor';identity='(1+r)^4 * j(r) = 1 through degree 8';coefficients=@($jcoef|ForEach-Object {$_.ToString()});passed=$ok;scope='Local algebra for sigma(z)=1/z; not an original nested scattering instance'}
$psi2=@([bigint]0,60,-180,120)
$moment=Integrate01 (PolyMul @([bigint]-2,1) $psi2)
$norm=MulRat (Rat 8 1) (Integrate01 (PolyMul $psi2 $psi2))
$rows+=[pscustomobject]@{name='cutoff_compensation';identity='integral[-1,0] s psi_second(s) ds = -1';exact=(RatText $moment);passed=($moment.n -eq -$moment.d);scope='Quintic transition on [-1,-1/2], constant extension elsewhere; C2 profile is enough for H2 diagnostic; general smooth identity proved by integration by parts'}
$rows+=[pscustomobject]@{name='cutoff_force_squared_coefficient';identity='integral[-1,0] psi_second(s)^2 ds = 960/7';exact=(RatText $norm);passed=($norm.n -eq 960 -and $norm.d -eq 7);scope='Exact coefficient check only, no physical approximation'}
$normalCorrection=Rat -2 3
$rows+=[pscustomobject]@{name='reflected_scattered_field_correction';identity='d2/dr2[(-2/3) r^3] = -4 r';exact_linear_coefficient=(RatText (MulRat (Rat 6 1) $normalCorrection));passed=((MulRat (Rat 6 1) $normalCorrection).n -eq -4);scope='Coefficient multiplies actual k^2*c*p; not a free-density model'}
$complexCorrection=MulRat (Rat -1 12) (Rat 8 1)
$rows+=[pscustomobject]@{name='complex_to_physical_reflection_jet';identity='circle phi_prime=-1, phi_second=2: kappa*phi_second/(6*phi_prime^3)*v^3, v=2r+O(r^2), gives -(2/3)*k^2*r^3';exact=(RatText $complexCorrection);passed=($complexCorrection.n -eq -2 -and $complexCorrection.d -eq 3);scope='Local chain-rule coefficient; does not assert an actual circle pair exists'}
$cc=@();$factorial=[bigint]1
for($m=0;$m -le 9;$m++){
  if($m -gt 0){$factorial*=$m};$numer=[bigint]1;if($m%2 -eq 1){$numer=-$numer}
  $cc+=,(Rat $numer ($factorial*$factorial))
}
$res=@();$ok=$true
for($m=0;$m -le 8;$m++){
  $rr=AddRat (MulRat (Rat (($m+1)*($m+1)) 1) $cc[$m+1]) $cc[$m]
  $res+=(RatText $rr);$ok=$ok -and ($rr.n -eq 0)
}
$rows+=[pscustomobject]@{name='Riemann_kernel_recurrence';identity='(m+1)^2*c_(m+1)+c_m=0 after factoring kappa^(m+1)';residuals=$res;passed=$ok;scope='Exact finite coefficient checks supplement the infinite series proof, not a truncation of the physical kernel'}
$all=(@($rows|Where-Object {-not $_.passed}).Count -eq 0)
$out=[ordered]@{created_utc=[DateTimeOffset]::UtcNow.ToString('o');role='A';subround='002';exact_arithmetic='System.Numerics.BigInteger rational';no_external_runtime=$true;no_native_service=$true;checks=$rows;all_passed=$all;mathematical_certificate=$false;physical_pair_computed=$false}
$target=Join-Path $PSScriptRoot 'MATH_CHECKS_RAW_002.json'
$bytes=[System.Text.UTF8Encoding]::new($false).GetBytes(($out|ConvertTo-Json -Depth 12))
$stream=[System.IO.File]::Open($target,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
$out|ConvertTo-Json -Depth 12
if(-not $all){exit 1}
