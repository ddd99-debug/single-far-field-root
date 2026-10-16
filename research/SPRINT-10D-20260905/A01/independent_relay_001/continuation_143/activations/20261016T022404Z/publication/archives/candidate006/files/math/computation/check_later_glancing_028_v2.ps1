$ErrorActionPreference = 'Stop'
# Exact rational arithmetic only. No sampling, root approximation or scattering.
function c143Fraction($a,$b=1) { [pscustomobject]@{n=[bigint]$a;d=[bigint]$b} }
function c143Add($a,$b) { c143Fraction ($a.n*$b.d+$b.n*$a.d) ($a.d*$b.d) }
function c143Subtract($a,$b) { c143Fraction ($a.n*$b.d-$b.n*$a.d) ($a.d*$b.d) }
function c143Multiply($a,$b) { c143Fraction ($a.n*$b.n) ($a.d*$b.d) }
function c143Divide($a,$b) { if($b.n -le 0){throw 'Nonpositive divisor'}; c143Fraction ($a.n*$b.d) ($a.d*$b.n) }
function c143Power($a,[int]$m) { $v=c143Fraction 1; for($j=0;$j -lt $m;$j++){$v=c143Multiply $v $a}; $v }
function c143Check($label,$left,$right) {
  $gap=$right.n*$left.d-$left.n*$right.d
  [pscustomobject]@{label=$label;relation='left < right';passed=($gap -gt 0);exact_cross_product_gap=$gap.ToString()}
}
$blo=c143Fraction 133 100; $bhi=c143Fraction 267 200; $b3hi=c143Fraction 119 50
$slo=c143Fraction 2617 100; $shi=c143Fraction 1309 50
$tlo=c143Fraction 31 20; $thi=c143Fraction 79 50
$rlo=c143Fraction 6 5; $rhi=c143Fraction 61 50; $ehi=c143Fraction 29 50
$one=c143Fraction 1; $two=c143Fraction 2; $six=c143Fraction 6
$checks=@()
$checks+=c143Check 'b lower fourth power' (c143Power $blo 4) (c143Fraction 101 32)
$checks+=c143Check 'b upper fourth power' (c143Fraction 101 32) (c143Power $bhi 4)
$checks+=c143Check 'sqrt lower square' (c143Power $slo 2) (c143Fraction 685)
$checks+=c143Check 'sqrt upper square' (c143Fraction 685) (c143Power $shi 2)
$checks+=c143Check 'b cubed upper' (c143Power $bhi 3) $b3hi
$checks+=c143Check 't lower' $tlo (c143Divide (c143Add (c143Fraction 33) $slo) (c143Multiply (c143Fraction 16) $b3hi))
$checks+=c143Check 't upper' (c143Divide (c143Add (c143Fraction 33) $shi) (c143Multiply (c143Fraction 16) (c143Power $blo 3))) $thi
$checks+=c143Check 'negative r lower' $rlo (c143Divide (c143Multiply (c143Multiply $two $blo) $thi) (c143Add $one (c143Power $thi 2)))
$checks+=c143Check 'negative r upper' (c143Divide (c143Multiply (c143Multiply $two $bhi) $tlo) (c143Add $one (c143Power $tlo 2))) $rhi
$checks+=c143Check 'negative e upper' (c143Multiply $bhi (c143Divide (c143Subtract (c143Power $thi 2) $one) (c143Add $one (c143Power $thi 2)))) $ehi
$checks+=c143Check 's upper' (c143Divide (c143Multiply $two $bhi) (c143Add $one (c143Power $tlo 2))) (c143Fraction 4 5)
$pupper=c143Subtract (c143Add (c143Add (c143Power (c143Fraction 3 10) 2) (c143Power (c143Fraction 3 10) 4)) (c143Add (c143Power (c143Fraction 4 5) 2) (c143Multiply (c143Fraction 1 2) (c143Power (c143Fraction 4 5) 4)))) $one
if($pupper.n*(c143Fraction 10000).n -ne ([bigint]-571)*$pupper.d){throw 'P upper equality failed'}
$checks+=c143Check 'P upper negative' $pupper (c143Fraction 0)
$hlo=c143Subtract (c143Multiply (c143Fraction 27 2) (c143Power $rlo 2)) (c143Multiply (c143Multiply (c143Fraction 12) $b3hi) $ehi)
if($hlo.n*625 -ne ([bigint]1797)*$hlo.d){throw 'H lower equality failed'}
$jbound=c143Add (c143Add (c143Add (c143Multiply $six (c143Power $rhi 3)) (c143Multiply (c143Multiply $two (c143Fraction 27 20)) (c143Power $ehi 3))) (c143Add (c143Multiply (c143Multiply $six (c143Fraction 9 5)) (c143Power $ehi 2)) (c143Multiply (c143Multiply $six $b3hi) $ehi))) (c143Multiply $two (c143Fraction 16 5))
$kbound=c143Add (c143Add (c143Power $rhi 4) (c143Multiply (c143Fraction 1 2) (c143Power $ehi 4))) (c143Add (c143Multiply (c143Multiply (c143Fraction 3) (c143Fraction 9 5)) (c143Power $ehi 2)) (c143Fraction 8 5))
$checks+=c143Check 'J absolute upper' $jbound (c143Fraction 31)
$checks+=c143Check 'K4 absolute upper' $kbound (c143Fraction 6)
$checks+=c143Check 'uniform exterior h<=1/100' (c143Fraction 5 2) (c143Subtract (c143Subtract $hlo (c143Fraction 31 100)) (c143Fraction 6 10000))
$out=[pscustomobject]@{status='EXACT_RATIONAL_CHECK';utc=(Get-Date -AsUTC -Format o);claim_scope='Only rational inequalities in journal028; no actual source, continuation, same-data or uniqueness assertion';all_passed=(@($checks|Where-Object {-not $_.passed}).Count -eq 0);checks=$checks}
$out|ConvertTo-Json -Depth 7
if(-not $out.all_passed){exit 1}
