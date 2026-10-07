$ErrorActionPreference = 'Stop'
function AddPoly($a, $b) {
    $c = @{}
    foreach ($m in $a.Keys) { $c[$m] = [System.Numerics.BigInteger]$a[$m] }
    foreach ($m in $b.Keys) {
        if (-not $c.ContainsKey($m)) { $c[$m] = [System.Numerics.BigInteger]0 }
        $c[$m] += [System.Numerics.BigInteger]$b[$m]
        if ($c[$m] -eq 0) { $c.Remove($m) }
    }
    return ,$c
}
function MulPoly($a, $b) {
    $c = @{}
    foreach ($m in $a.Keys) {
        foreach ($n in $b.Keys) {
            $mp = $m.Split(','); $np = $n.Split(',')
            $parts = for ($i=0; $i -lt $mp.Length; $i++) { [int]$mp[$i]+[int]$np[$i] }
            $mn = $parts -join ','
            if (-not $c.ContainsKey($mn)) { $c[$mn] = [System.Numerics.BigInteger]0 }
            $c[$mn] += ([System.Numerics.BigInteger]$a[$m])*([System.Numerics.BigInteger]$b[$n])
        }
    }
    return ,$c
}
function EqPoly($a,$b) {
    $neg = @{}
    foreach ($m in $b.Keys) { $neg[$m] = -[System.Numerics.BigInteger]$b[$m] }
    return (AddPoly $a $neg).Count -eq 0
}
$x=@{'1,0,0,0'=1}; $y=@{'0,1,0,0'=1}; $u=@{'0,0,1,0'=1}; $v=@{'0,0,0,1'=1}
$den=AddPoly (MulPoly $u $u) (MulPoly $v $v)
$xy=AddPoly $x (MulPoly $u $y)
$vy=MulPoly $v $y
$left=MulPoly $den (AddPoly (MulPoly $xy $xy) (MulPoly $vy $vy))
$rr=AddPoly (MulPoly $den $y) (MulPoly $u $x)
$right=AddPoly (MulPoly $rr $rr) (MulPoly (MulPoly $v $v) (MulPoly $x $x))
if (-not (EqPoly $left $right)) { throw 'quadratic identity failed' }
$ep=@{'0'=1;'2'=1}; $em=@{'0'=-1;'2'=1}; $tw=@{'1'=2}
$tn=MulPoly $tw $tw; $neg=@{}; foreach($m in $tn.Keys){$neg[$m]=-$tn[$m]}
if (-not (EqPoly (AddPoly (MulPoly $ep $ep) $neg) (MulPoly $em $em))) { throw 'hyperbolic identity failed' }
# (1/100)/(81/10000+1/100)=100/181 is checked by integer cross multiplication.
if ([System.Numerics.BigInteger]10000*181 -ne [System.Numerics.BigInteger]100*181*100) { throw 'rational check failed' }
# At e=0, s=2/3, q=7/5, a=21/10,b=0: s*a=q and det=-4/9.
if ([System.Numerics.BigInteger]2*21*5 -ne [System.Numerics.BigInteger]3*10*7) { throw 'scalar diagnostic failed' }
[ordered]@{
    quadratic_identity='PASS: cleared-denominator zero polynomial'
    uniform_seed_ratio_squared='100/181'
    hyperbolic_identity='PASS: T^2-S^2=K^2 in formal E=exp(KL)'
    scalar_diagnostic='PASS: a=21/10, b=0, determinant=-4/9; algebra only'
    scattering_calls=0; optimization_calls=0; parameter_scans=0
    scope='No physical field, geometry, infinite tail, eigenvalue or inverse certified by this script'
} | ConvertTo-Json
