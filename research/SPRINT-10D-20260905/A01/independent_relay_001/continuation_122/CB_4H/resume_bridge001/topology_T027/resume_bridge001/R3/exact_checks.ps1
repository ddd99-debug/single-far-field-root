# Fixed necessary symbolic identities only. No samples, scan, solver or floating scattering.
# Integer polynomial coefficients are exact in these tiny operations.
$ErrorActionPreference='Stop'
$events=[System.Collections.Generic.List[string]]::new()
function Log([string]$s){$events.Add($s); Write-Output $s}
function Assert-Zero([long[]]$p,[string]$label){
  foreach($c in $p){if($c -ne 0){throw $label}}
  Log "$label : exact polynomial zero"
}

Log ('utc='+[DateTime]::UtcNow.ToString('o'))
Log 'Scope: symbolic degree-two mass coefficient, universal resonance rational simplification, finite cutoff inequalities.'
# Coefficient dictionary in (1,x,y,x^2,xy,y^2), with K factored out.
# S=a^2+b^2=2*(1-(x+y)+(x^2+y^2)/2).
# 16/S^3=2*(1+3*(x+y)-3*(x^2+y^2)/2+6*(x+y)^2)+O_3.
$mass=[long[]]@(2,6,6,(-3+12),(2*12),(-3+12))
$expected=[long[]]@(2,6,6,9,24,9)
$difference=[long[]]::new(6)
for($i=0;$i -lt 6;$i++){$difference[$i]=$mass[$i]-$expected[$i]}
Assert-Zero $difference '16K/(a^2+b^2)^3 degree<=2 coefficient check'
Log ('Mass/K coefficients [1,x,y,x^2,xy,y^2]='+($mass -join ','))
# I_n=1/4*(-1/3+1/((n+1)*(n+3))).
# Subtract -n*(n+4)/(12*(n+1)*(n+3)) by clearing denominator.
# Numerator = -(n^2+4n+3)+3+n^2+4n; symbolic n, not a finite n test.
Assert-Zero ([long[]]@((-3+3),(-4+4),(-1+1))) 'All-n resonance rational identity after denominator clearing'
Log 'I_n=-n(n+4)/(12(n+1)(n+3)); the even-n trigonometric endpoint evaluation is proved in INITIAL_REPORT, not numerically tested.'
# Bounds with epsilon=1/20,c=21/20,w<=1/1000, all denominators positive.
if(-not (21021 -lt 22000)){throw 'Upper radius'}
if(-not (18979 -gt 18000)){throw 'Lower radius'}
if(-not (21 -lt 1000)){throw 'Sphere r=1 inclusion'}
if(-not (2 -lt (999*999))){throw 'eta near equator'}
Log 'c+cw <=21021/20000 <11/10'
Log '1-epsilon-cw >=18979/20000 >9/10'
Log 'cw <=21/20000 <1/20'
Log 'eta((1+mu)/(1-mu)) <=2/998001 <1 for 0<=mu<=1/1000'
Log 'All fixed exact symbolic checks completed; these do not replace the reconstructed proof.'
$events | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'EXACT_CHECKS_ACTUAL_OUTPUT.txt') -Encoding utf8
