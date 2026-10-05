$ErrorActionPreference = 'Stop'
# Exact integer polynomial identity only. Symbols refer to B003's actual
# evaluated field quadratures; no physical value or sign is computed.
function Atom([string]$s) { return ,@{ $s = [long]1 } }
function AddPoly($a, $b) {
    $r = @{}
    foreach ($k in $a.Keys) { $r[$k] = [long]$a[$k] }
    foreach ($k in $b.Keys) {
        if (-not $r.ContainsKey($k)) { $r[$k] = [long]0 }
        $r[$k] = [long]$r[$k] + [long]$b[$k]
        if ($r[$k] -eq 0) { $r.Remove($k) }
    }
    return ,$r
}
function ScalePoly($a, [long]$c) {
    $r = @{}
    foreach ($k in $a.Keys) { if ($c -ne 0) { $r[$k] = [long]$a[$k] * $c } }
    return ,$r
}
function MulPoly($a, $b) {
    $r = @{}
    foreach ($ka in $a.Keys) { foreach ($kb in $b.Keys) {
        $parts = @()
        if ($ka) { $parts += $ka.Split('*') }
        if ($kb) { $parts += $kb.Split('*') }
        $key = ($parts | Sort-Object) -join '*'
        if (-not $r.ContainsKey($key)) { $r[$key] = [long]0 }
        $r[$key] = [long]$r[$key] + [long]$a[$ka] * [long]$b[$kb]
        if ($r[$key] -eq 0) { $r.Remove($key) }
    } }
    return ,$r
}
function Wedge($ar, $ai, $br, $bi) {
    return ,(AddPoly (MulPoly $ar $bi) (ScalePoly (MulPoly $ai $br) -1))
}
# A second distinct exact identity, B005.2. pR,pI are the quadratures
# of the SAME plane at B; nR,nI and tR,tI are scattered derivatives.
$pr=Atom 'pR'; $pi=Atom 'pI'; $nu=Atom 'nu'; $z=Atom 'Zprime'
$nr=Atom 'nR'; $ni=Atom 'nI'; $tr=Atom 'tR'; $ti=Atom 'tI'
$br=AddPoly (ScalePoly (MulPoly $nu $pi) -1) $nr
$bi=AddPoly (MulPoly $nu $pr) $ni
$fr=AddPoly (ScalePoly (MulPoly $z $pi) -1) $tr
$fi=AddPoly (MulPoly $z $pr) $ti
$direct=Wedge $br $bi $fr $fi
$rhs=MulPoly $z (AddPoly (MulPoly $nr $pr) (MulPoly $ni $pi))
$rhs=AddPoly $rhs (ScalePoly (MulPoly $nu (AddPoly (MulPoly $pr $tr) (MulPoly $pi $ti))) -1)
$rhs=AddPoly $rhs (Wedge $nr $ni $tr $ti)
$diff=AddPoly $direct (ScalePoly $rhs -1)
if ($diff.Count -ne 0) { throw 'Plane-scattered sign identity failed' }
$purePlane=@($direct.Keys | Where-Object { ($_ -notmatch 'nR|nI|tR|tI') })
if ($purePlane.Count -ne 0) { throw 'Pure plane term survived' }
# The meridian determinant underlying B005.3, without division by L:
# L sn=Zprime srho-rhoprime sz; smu=rhoprime srho+Zprime sz.
$rr=Atom 'rhoR'; $ri=Atom 'rhoI'; $zr=Atom 'zR'; $zi=Atom 'zI'; $rp=Atom 'rhoprime'
$lnr=AddPoly (MulPoly $z $rr) (ScalePoly (MulPoly $rp $zr) -1)
$lni=AddPoly (MulPoly $z $ri) (ScalePoly (MulPoly $rp $zi) -1)
$mur=AddPoly (MulPoly $rp $rr) (MulPoly $z $zr)
$mui=AddPoly (MulPoly $rp $ri) (MulPoly $z $zi)
$jacDirect=Wedge $lnr $lni $mur $mui
$jacRhs=MulPoly (AddPoly (MulPoly $z $z) (MulPoly $rp $rp)) (Wedge $rr $ri $zr $zi)
$jacDiff=AddPoly $jacDirect (ScalePoly $jacRhs -1)
if ($jacDiff.Count -ne 0) { throw 'Meridian transverse wedge identity failed' }
[ordered]@{
    computation='EXACT_INTEGER_POLYNOMIAL_IDENTITIES_ONLY'
    plane_scattered_difference_monomials=$diff.Count
    pure_plane_monomials=$purePlane.Count
    transverse_jacobian_difference_monomials=$jacDiff.Count
    actual_field_evaluations=0
    analytic_coefficient_bound='NOT_EVALUATED'
    full_J1_lower_bound='NOT_ESTABLISHED'
} | ConvertTo-Json
