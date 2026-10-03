$ErrorActionPreference = 'Stop'
function F([System.Numerics.BigInteger]$n, [System.Numerics.BigInteger]$d=1) {
    if ($d -eq 0) { throw 'Zero denominator' }
    if ($d -lt 0) { $n=-$n; $d=-$d }
    $g=[System.Numerics.BigInteger]::GreatestCommonDivisor([System.Numerics.BigInteger]::Abs($n),$d)
    return [pscustomobject]@{n=[System.Numerics.BigInteger]::Divide($n,$g);d=[System.Numerics.BigInteger]::Divide($d,$g)}
}
function AddF($x,$y) { F ($x.n*$y.d+$y.n*$x.d) ($x.d*$y.d) }
function MulF($x,$y) { F ($x.n*$y.n) ($x.d*$y.d) }
function DivF($x,$y) { F ($x.n*$y.d) ($x.d*$y.n) }
function PowF($x,[int]$n) { F ([System.Numerics.BigInteger]::Pow($x.n,$n)) ([System.Numerics.BigInteger]::Pow($x.d,$n)) }
function NegF($x) { F (-$x.n) $x.d }
function LessF($x,$y) { ($x.n*$y.d) -lt ($y.n*$x.d) }
function ShowF($x) { '{0}/{1}' -f $x.n,$x.d }
$rho=F 1 ([System.Numerics.BigInteger]::Pow(10,18))
$qp=F 21 200
$one=F 1
$den=MulF (F 1 32) (AddF $one (NegF (MulF (F 1001 1000) $rho)))
$rtop=AddF (F 4) (MulF (F 21 200) (PowF $qp 3))
$rtail=DivF $rtop $den
$stail=DivF (MulF (F 16) $rho) $den
if (-not (LessF $rtail (F 130))) {throw 'R tail failed'}
if (-not (LessF $stail (MulF (F 600) $rho))) {throw 'S tail failed'}
$qre=MulF (F 16 5) (AddF (AddF (MulF (F 63 800) (PowF $qp 3)) (PowF $qp 2)) (AddF (PowF $qp 4) (PowF $qp 6)))
$qtop=AddF (MulF $qre (AddF $one (MulF (F 9 5) $rho))) (AddF (MulF (F 256 5) $rho) (MulF (MulF (F 21 25) $rho) (PowF $qp 3)))
$qtail=DivF $qtop (AddF $one (NegF (MulF (F 2) $rho)))
if (-not (LessF $qtail (F 1 20))) {throw 'Extended tail failed'}
# Integral mu(P2+P3)^2: odd square terms vanish. Cross term
# 2 mu P2 P3=(15 mu^6-14 mu^4+3 mu^2)/2.
$cent=MulF (F 1 2) (AddF (AddF (F 30 7) (F -28 5)) (F 2))
if (($cent.n -ne 12) -or ($cent.d -ne 35)) {throw 'Center integral failed'}
$acc=MulF (F 9 2) $cent
$out=[ordered]@{
    scope='Exact BigInteger rational checks only; no physical state computed';
    centering_integral_for_P2_plus_P3=(ShowF $cent);
    minus_a_times_ell_acceleration=(ShowF $acc);
    R_tail_upper_exact=(ShowF $rtail);R_tail_less_than_130=$true;
    S_tail_upper_exact=(ShowF $stail);S_tail_less_than_600rho=$true;
    extended_seed_tail_upper_exact=(ShowF $qtail);extended_seed_tail_less_than_one_twentieth=$true;
    new_scattering_solves=0;old_certificate_replays=0;optimization_or_scan=0
}
$json=$out | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText((Join-Path $PSScriptRoot 'EXACT_CHECKS.json'),$json+[Environment]::NewLine,[System.Text.UTF8Encoding]::new($false))
$json
