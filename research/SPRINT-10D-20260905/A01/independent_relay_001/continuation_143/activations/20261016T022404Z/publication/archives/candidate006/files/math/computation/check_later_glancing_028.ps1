$ErrorActionPreference = 'Stop'
# Exact rational arithmetic only. No sampling, root approximation or scattering.
function rat($a,$b=1) { [pscustomobject]@{n=[bigint]$a;d=[bigint]$b} }
function ra($a,$b) { rat ($a.n*$b.d+$b.n*$a.d) ($a.d*$b.d) }
function rs($a,$b) { rat ($a.n*$b.d-$b.n*$a.d) ($a.d*$b.d) }
function rm($a,$b) { rat ($a.n*$b.n) ($a.d*$b.d) }
function rd($a,$b) { if($b.n -le 0){throw 'Nonpositive divisor'}; rat ($a.n*$b.d) ($a.d*$b.n) }
function rp($a,[int]$m) { $v=rat 1; for($j=0;$j -lt $m;$j++){$v=rm $v $a}; $v }
function ck($label,$left,$right) {
  $gap=$right.n*$left.d-$left.n*$right.d
  [pscustomobject]@{label=$label;relation='left < right';passed=($gap -gt 0);exact_cross_product_gap=$gap.ToString()}
}
$blo=rat 133 100; $bhi=rat 267 200; $b3hi=rat 119 50
$slo=rat 2617 100; $shi=rat 1309 50
$tlo=rat 31 20; $thi=rat 79 50
$rlo=rat 6 5; $rhi=rat 61 50; $ehi=rat 29 50
$one=rat 1; $two=rat 2; $six=rat 6
$checks=@()
$checks+=ck 'b lower fourth power' (rp $blo 4) (rat 101 32)
$checks+=ck 'b upper fourth power' (rat 101 32) (rp $bhi 4)
$checks+=ck 'sqrt lower square' (rp $slo 2) (rat 685)
$checks+=ck 'sqrt upper square' (rat 685) (rp $shi 2)
$checks+=ck 'b cubed upper' (rp $bhi 3) $b3hi
$checks+=ck 't lower' $tlo (rd (ra (rat 33) $slo) (rm (rat 16) $b3hi))
$checks+=ck 't upper' (rd (ra (rat 33) $shi) (rm (rat 16) (rp $blo 3))) $thi
$checks+=ck 'negative r lower' $rlo (rd (rm (rm $two $blo) $thi) (ra $one (rp $thi 2)))
$checks+=ck 'negative r upper' (rd (rm (rm $two $bhi) $tlo) (ra $one (rp $tlo 2))) $rhi
$checks+=ck 'negative e upper' (rm $bhi (rd (rs (rp $thi 2) $one) (ra $one (rp $thi 2)))) $ehi
$checks+=ck 's upper' (rd (rm $two $bhi) (ra $one (rp $tlo 2))) (rat 4 5)
$pupper=rs (ra (ra (rp (rat 3 10) 2) (rp (rat 3 10) 4)) (ra (rp (rat 4 5) 2) (rm (rat 1 2) (rp (rat 4 5) 4)))) $one
if($pupper.n*(rat 10000).n -ne ([bigint]-571)*$pupper.d){throw 'P upper equality failed'}
$checks+=ck 'P upper negative' $pupper (rat 0)
$hlo=rs (rm (rat 27 2) (rp $rlo 2)) (rm (rm (rat 12) $b3hi) $ehi)
if($hlo.n*625 -ne ([bigint]1797)*$hlo.d){throw 'H lower equality failed'}
$jbound=ra (ra (ra (rm $six (rp $rhi 3)) (rm (rm $two (rat 27 20)) (rp $ehi 3))) (ra (rm (rm $six (rat 9 5)) (rp $ehi 2)) (rm (rm $six $b3hi) $ehi))) (rm $two (rat 16 5))
$kbound=ra (ra (rp $rhi 4) (rm (rat 1 2) (rp $ehi 4))) (ra (rm (rm (rat 3) (rat 9 5)) (rp $ehi 2)) (rat 8 5))
$checks+=ck 'J absolute upper' $jbound (rat 31)
$checks+=ck 'K4 absolute upper' $kbound (rat 6)
$checks+=ck 'uniform exterior h<=1/100' (rat 5 2) (rs (rs $hlo (rat 31 100)) (rat 6 10000))
$out=[pscustomobject]@{status='EXACT_RATIONAL_CHECK';utc=(Get-Date -AsUTC -Format o);claim_scope='Only rational inequalities in journal028; no actual source, continuation, same-data or uniqueness assertion';all_passed=(@($checks|Where-Object {-not $_.passed}).Count -eq 0);checks=$checks}
$out|ConvertTo-Json -Depth 7
if(-not $out.all_passed){exit 1}
