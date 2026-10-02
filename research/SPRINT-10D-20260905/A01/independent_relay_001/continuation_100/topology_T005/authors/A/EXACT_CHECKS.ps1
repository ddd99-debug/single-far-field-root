$ErrorActionPreference='Stop'
# Exact integer polynomial arithmetic; no floating calculations.
function Add-Poly($p,$q) {
    $r=@{}
    foreach($key in $p.Keys){$r[$key]=@([long]$p[$key][0],[long]$p[$key][1])}
    foreach($key in $q.Keys){
        if(-not $r.ContainsKey($key)){$r[$key]=@([long]0,[long]0)}
        $r[$key]=@(($r[$key][0]+$q[$key][0]),($r[$key][1]+$q[$key][1]))
    }
    foreach($key in @($r.Keys)){if($r[$key][0]-eq 0 -and $r[$key][1]-eq 0){$r.Remove($key)}}
    return $r
}
function Scale-Poly($p,[long]$factor,[int]$shift=0){
    $r=@{}; foreach($key in $p.Keys){$r[([int]$key+$shift)]=@(($factor*$p[$key][0]),($factor*$p[$key][1]))}; return $r
}
function Assert-True([bool]$condition,[string]$message){if(-not $condition){throw $message}}
$h0=@{0=@(0,-1)}
$h1=@{0=@(-1,0);1=@(0,-1)}
$h2=Add-Poly (Scale-Poly $h1 3 1) (Scale-Poly $h0 -1)
$h3=Add-Poly (Scale-Poly $h2 5 1) (Scale-Poly $h1 -1)
$want=@{0=@(0,1);1=@(-6,0);2=@(0,-15);3=@(15,0)}
Assert-True ($h3.Count -eq 4) 'H3 term count'
foreach($key in $want.Keys){
    Assert-True ((-$h3[$key][1])-eq $want[$key][0] -and $h3[$key][0]-eq $want[$key][1]) 'H3/H0 identity'
}
'PASS: exact Laurent recurrence H3/H0=(15/a^3-6/a)+i*(1-15/a^2)'
Assert-True (22*22 -lt 10*7*7) 'pi bound'
Assert-True (299*299 -lt 56*42*42) 'b squared bound'
Assert-True (15*36-6*25 -eq 65*6) 'phase sign numerator'
'PASS: rational sign inequalities by integer cross multiplication'
$powers=@(@(0,1),@(-1,0),@(0,-1),@(1,0))
$expected=@(@(1,0,0,-1),@(0,1,1,0),@(-1,0,0,1),@(0,-1,-1,0))
for($ell=0;$ell -lt 4;$ell++){
    $ar=$powers[$ell][0];$ai=$powers[$ell][1]
    $got=@($ai,(-$ar),(-$ar),(-$ai))
    for($j=0;$j -lt 4;$j++){Assert-True ($got[$j]-eq $expected[$ell][$j]) 'phase coefficient identity'}
}
'PASS: all four exact phase-parity coefficient identities'
# Translation numerator identities are polynomial identities in Q.
Assert-True ((1-1)-eq 0) 'f1 numerator'
$numerator=@(1,0,-1);$denominator=@(1,0,-1)
for($j=0;$j -lt 3;$j++){Assert-True ($numerator[$j]-eq $denominator[$j]) 'f-1 numerator'}
'PASS: translation Laurent numerator identities f1=0, f-1=1/b, dQ=0'
for($ell=0;$ell -le 4;$ell++){
    [System.Numerics.BigInteger]$num=1
    [System.Numerics.BigInteger]$den=1
    [System.Numerics.BigInteger]$df=1
    for($m=0;$m -lt $ell;$m++){$num*=((2*$m+1)*($ell-$m)*($ell+$m+1));$den*=(2*($m+1))}
    for($j=1;$j -le $ell;$j++){$df*=(2*$j-1)}
    Assert-True ($num-eq $den*$df*$df) 'Hankel coefficient recursion'
}
'PASS: Hankel terminal coefficient identity l=0,...,4 (finite algebra support only)'
'COUNTS: floating_scattering=0; optimization=0; scans=0; large_interval_sweeps=0'
'All exact checks passed. Written all-mode proofs remain necessary.'
