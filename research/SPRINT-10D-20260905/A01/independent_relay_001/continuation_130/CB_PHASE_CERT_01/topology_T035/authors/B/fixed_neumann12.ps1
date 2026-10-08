$ErrorActionPreference='Stop'
# Load only the exact rational function definitions from the saved script; execute no other calculations.
$source=Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'exact_bounds_v3.ps1')
$marker='$checks=@()'
Invoke-Expression $source.Substring(0,$source.IndexOf($marker))
function Interval($lo,$hi){[pscustomobject]@{lo=$lo;hi=$hi}}
function IAdd($x,$y){Interval (AddQ $x.lo $y.lo) (AddQ $x.hi $y.hi)}
function INeg($x){Interval (Q (-$x.hi.a) $x.hi.b) (Q (-$x.lo.a) $x.lo.b)}
function IScale($x,$r){if($r.a -ge 0){Interval (Mul $x.lo $r) (Mul $x.hi $r)}else{Interval (Mul $x.hi $r) (Mul $x.lo $r)}}
$rows=@()
foreach($x in @((Q 5 2),(Q 6))){
  $sin=Q 0;$cos=Q 0;$term=Q 1
  for($n=0;$n -lt 160;$n++){
    switch($n%4){0{$cos=AddQ $cos $term}1{$sin=AddQ $sin $term}2{$cos=SubQ $cos $term}3{$sin=SubQ $sin $term}}
    $term=Mul $term (DivQ $x (Q ($n+1)))
  }
  $s=Interval (SubQ $sin $term) (AddQ $sin $term)
  $c=Interval (SubQ $cos $term) (AddQ $cos $term)
  $y0=IScale $c (DivQ (Q -1) $x)
  $y1=IAdd (IScale $c (DivQ (Q -1) (PowQ $x 2))) (IScale $s (DivQ (Q -1) $x))
  for($l=1;$l -le 12;$l++){
    $next=IAdd (IScale $y1 (DivQ (Q (2*$l+1)) $x)) (INeg $y0)
    $y0=$y1;$y1=$next
  }
  $L12=DivQ (Q (DF 23)) (PowQ $x 13)
  $L13=DivQ (Q (DF 25)) (PowQ $x 14)
  $checks=@()
  $checks+=Assert (LT $y0.hi (Q (-$L12.a) $L12.b)) 'y12<-L12'
  $checks+=Assert (LT $y1.hi (Q (-$L13.a) $L13.b)) 'y13<-L13'
  $rows+=[pscustomobject]@{x=(Txt $x);y12=@((Txt $y0.lo),(Txt $y0.hi));y13=@((Txt $y1.lo),(Txt $y1.hi));checks=$checks}
}
[pscustomobject]@{arithmetic='exact BigInteger rational Taylor degree159 with Lagrange error x^160/160!';purpose='independent fixed n12,13 endpoint check; analytic all-n proof is separate';rows=$rows}|ConvertTo-Json -Depth 8
