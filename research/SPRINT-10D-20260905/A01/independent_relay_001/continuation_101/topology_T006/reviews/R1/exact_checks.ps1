$ErrorActionPreference = 'Stop'
# R1 exact integer-polynomial checks. Run from the generation workspace.
# No numerical scattering, scans, external packages, or service calls.
function Poly-Add($x,$y) {
    $r=@{}
    foreach($key in $x.Keys){ $r[$key]=[long]$x[$key] }
    foreach($key in $y.Keys){ $r[$key]=[long]$r[$key]+[long]$y[$key] }
    foreach($key in @($r.Keys)){ if($r[$key] -eq 0){ $r.Remove($key) } }
    return $r
}
function Poly-Scale($x,[long]$c) {
    $r=@{}
    foreach($key in $x.Keys){ if($x[$key]*$c -ne 0){ $r[$key]=[long]$x[$key]*$c } }
    return $r
}
function Poly-Mul($x,$y) {
    $r=@{}
    foreach($ix in $x.Keys){ foreach($iy in $y.Keys){
        $ex=$ix.Split(','); $ey=$iy.Split(',')
        $key=([int]$ex[0]+[int]$ey[0]).ToString()+','+([int]$ex[1]+[int]$ey[1]).ToString()
        $r[$key]=[long]$r[$key]+[long]$x[$ix]*[long]$y[$iy]
    } }
    foreach($key in @($r.Keys)){ if($r[$key] -eq 0){ $r.Remove($key) } }
    return $r
}
function Poly-Eq($x,$y) { return (Poly-Add $x (Poly-Scale $y -1)).Count -eq 0 }
$one=@{'0,0'=1}; $a=@{'1,0'=1}; $b=@{'0,1'=1}
$a2=Poly-Mul $a $a; $b2=Poly-Mul $b $b
$a3=Poly-Mul $a2 $a; $b3=Poly-Mul $b2 $b
$polyAB=Poly-Mul $a $b; $amb=Poly-Add $a (Poly-Scale $b -1)
$Aa=Poly-Add (Poly-Scale $one 15) (Poly-Scale $a2 -6)
$Ab=Poly-Add (Poly-Scale $one 15) (Poly-Scale $b2 -6)
$Ba=Poly-Add $a3 (Poly-Scale $a -15)
$Bb=Poly-Add $b3 (Poly-Scale $b -15)
$det=Poly-Add (Poly-Mul $Ab $Ba) (Poly-Scale (Poly-Mul $Bb $Aa) -1)
$factor=Poly-Add (Poly-Scale (Poly-Add $a2 $b2) 15) (Poly-Scale $polyAB -75)
$factor=Poly-Add $factor (Poly-Scale $one -225)
$factor=Poly-Add $factor (Poly-Scale (Poly-Mul $a2 $b2) -6)
$checks=[ordered]@{}
$checks.degree_3_determinant_factor=Poly-Eq $det (Poly-Mul $amb $factor)
# In this next identity use a=T, b=pi^2 after substitution.
$sub=Poly-Add (Poly-Scale $b 60) (Poly-Scale $a -45)
$sub=Poly-Add $sub (Poly-Add (Poly-Scale $one -225) (Poly-Scale $a2 -6))
$quadratic=Poly-Add (Poly-Scale $a2 2) (Poly-Scale $a 15)
$quadratic=Poly-Add $quadratic (Poly-Add (Poly-Scale $one 75) (Poly-Scale $b -20))
$checks.determinant_reduction_to_T_quadratic=Poly-Eq $sub (Poly-Scale $quadratic -3)
# Numerators of imaginary parts, after clearing ab and a^2 b^2 respectively.
$q1=Poly-Add (Poly-Mul $one $a) (Poly-Scale (Poly-Mul $b $one) -1)
$checks.Q1_cleared_imaginary_numerator=Poly-Eq $q1 $amb
$q2=Poly-Add (Poly-Scale (Poly-Mul $b (Poly-Add $a2 (Poly-Scale $one -3))) 3) (Poly-Scale (Poly-Mul $a (Poly-Add $b2 (Poly-Scale $one -3))) -3)
$checks.Q2_cleared_imaginary_numerator=Poly-Eq $q2 (Poly-Scale (Poly-Mul $amb (Poly-Add $polyAB (Poly-Scale $one 3))) 3)
$base='results/c018_topology/T006'
$expected=[ordered]@{
 'submission01/STATEMENT.md'='a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518'
 'submission01/PROOF.md'='3cb5e977e341f56b6f0f4065f07dfd2ffc75738646d34520a35c2e4054d98c23'
 'submission01/DEPENDENCIES.json'='0458330cae1b2ee50378cc1d082a1de2de0b69a9f92ae74f37a057e1ed38d137'
 'submission01/FREEZE_BINDING.json'='f857e9b89a59bd59f0bf219a1d18aacf79666f614c66cfd8f1df30bed24b9d40'
 'authors/C/downloads/Bierstone_Milman_1988.pdf'='86068c3ac3705b112ceae30e5bad401cc9bd02affa18eade7de4286231407c38'
 'authors/C/downloads/Bierstone_Milman_1988.txt'='740a6252efb6c14752ac8920dba19ed6d8cd11832f01bd083c77eacf863faead'
}
$bindings=@(foreach($name in $expected.Keys){
    $p=$base+'/'+$name; $actual=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
    [ordered]@{path=$p;bytes=(Get-Item -LiteralPath $p).Length;sha256=$actual;matches_expected=($actual -eq $expected[$name])}
})
$statement=Get-Content -LiteralPath ($base+'/submission01/STATEMENT.md') -Raw
$proof=Get-Content -LiteralPath ($base+'/submission01/PROOF.md') -Raw
$body=$statement.Substring($statement.IndexOf("`n")+1).Trim()
$tail=$proof.Substring($proof.IndexOf('# theorem O:'))
$tail=$tail.Substring($tail.IndexOf('## statement')+'## statement'.Length)
$theorem=$tail.Substring(0,$tail.IndexOf('## proof')).Trim()
$checks.theorem_statement_exact_text_match=($body -ceq $theorem)
$checks.theorem_statement_match_after_markdown_backslash_normalization=($body.Replace('\\','\') -ceq $theorem.Replace('\\','\'))
foreach($name in $checks.Keys){ if($name -ne 'theorem_statement_exact_text_match' -and -not $checks[$name]){ throw "Exact check failed: $name" } }
foreach($binding in $bindings){ if(-not $binding.matches_expected){ throw "Binding mismatch: $($binding.path)" } }
[ordered]@{arithmetic='Exact integer polynomial identities; no sampled parameter values';checks=$checks;bindings=$bindings} | ConvertTo-Json -Depth 8
