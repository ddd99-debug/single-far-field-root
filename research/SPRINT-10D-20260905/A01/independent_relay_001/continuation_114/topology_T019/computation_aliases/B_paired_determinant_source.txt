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
$e=Atom 'e'; $l=Atom 'ell'; $da=Atom 'dA'; $db=Atom 'dB'
$fr=Atom 'fR'; $fi=Atom 'fI'
$a0r=Atom 'a0R'; $a0i=Atom 'a0I'; $apr=Atom 'aPR'; $api=Atom 'aPI'
$b0r=Atom 'b0R'; $b0i=Atom 'b0I'; $bpr=Atom 'bPR'; $bpi=Atom 'bPI'
$ar=AddPoly $a0r (MulPoly $l $apr); $ai=AddPoly $a0i (MulPoly $l $api)
$br=AddPoly $b0r (MulPoly $l $bpr); $bi=AddPoly $b0i (MulPoly $l $bpi)
$lr=AddPoly (ScalePoly (MulPoly $e $ar) -1) (MulPoly (MulPoly $l $da) $fr)
$li=AddPoly (ScalePoly (MulPoly $e $ai) -1) (MulPoly (MulPoly $l $da) $fi)
$rr=AddPoly $br (ScalePoly (MulPoly (MulPoly $l $db) $fr) -1)
$ri=AddPoly $bi (ScalePoly (MulPoly (MulPoly $l $db) $fi) -1)
$direct=Wedge $lr $li $rr $ri
$paired=ScalePoly (MulPoly $e (Wedge $ar $ai $br $bi)) -1
$paired=AddPoly $paired (MulPoly (MulPoly (MulPoly $l $e) $db) (Wedge $ar $ai $fr $fi))
$paired=AddPoly $paired (MulPoly (MulPoly $l $da) (Wedge $fr $fi $br $bi))
$difference=AddPoly $direct (ScalePoly $paired -1)
if ($difference.Count -ne 0) { throw 'Paired determinant identity failed' }
$d0=ScalePoly (MulPoly $e (Wedge $a0r $a0i $b0r $b0i)) -1
$d1=ScalePoly (MulPoly $e (AddPoly (Wedge $apr $api $b0r $b0i) (Wedge $a0r $a0i $bpr $bpi))) -1
$d1=AddPoly $d1 (MulPoly (MulPoly $e $db) (Wedge $a0r $a0i $fr $fi))
$d1=AddPoly $d1 (MulPoly $da (Wedge $fr $fi $b0r $b0i))
$d2=ScalePoly (MulPoly $e (Wedge $apr $api $bpr $bpi)) -1
$d2=AddPoly $d2 (MulPoly (MulPoly $e $db) (Wedge $apr $api $fr $fi))
$d2=AddPoly $d2 (MulPoly $da (Wedge $fr $fi $bpr $bpi))
$expanded=AddPoly (AddPoly $d0 (MulPoly $l $d1)) (MulPoly (MulPoly $l $l) $d2)
$difference2=AddPoly $direct (ScalePoly $expanded -1)
if ($difference2.Count -ne 0) { throw 'Ell expansion failed' }
$bothTransport=@($direct.Keys | Where-Object { $_.Split('*') -contains 'dA' -and $_.Split('*') -contains 'dB' })
if ($bothTransport.Count -ne 0) { throw 'Transport-transport cancellation failed' }
[ordered]@{
    computation='EXACT_INTEGER_POLYNOMIAL_IDENTITY_ONLY'
    direct_monomials=$direct.Count
    paired_difference_monomials=$difference.Count
    ell_expansion_difference_monomials=$difference2.Count
    surviving_transport_transport_monomials=$bothTransport.Count
    actual_field_evaluations=0
    numerical_scattering=0
    physical_lower_bound='NOT_COMPUTED'
} | ConvertTo-Json
