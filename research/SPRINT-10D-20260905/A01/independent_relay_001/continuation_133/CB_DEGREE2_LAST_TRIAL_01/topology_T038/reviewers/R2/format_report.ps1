$roleDir = Join-Path (Get-Location).Path 'results/c018_topology/T038/reviewers/R2'
$reportPath = Join-Path $roleDir 'INITIAL_REPORT.md'
$reportText = Get-Content -LiteralPath $reportPath -Raw
$reportText = $reportText.Replace('In the norm (4\pi','In the squared norm (4\pi')
$reportText = $reportText.Replace('(eta=', '(\eta=').Replace('(Phi)', '(\Phi)')
$reportText = $reportText.Replace('(lambda)', '(\lambda)').Replace('(lambda_s', '(\lambda_s')
$reportText = $reportText.Replace('(langle ', '(\langle ')
$reportText = $reportText.Replace('(G=(H_0,a(H_1+3H_0))\)', '(G=(H_0,a(H_1+3H_0)))')
$reportText = $reportText.Replace('(|f''\|', '(\|f''\|').Replace('(|L_Bf\|', '(\|L_Bf\|')
$reportText = $reportText.Replace('(|T-T_0|_{\rm coef}', '(\|T-T_0\|_{\rm coef}')
$reportText = $reportText.Replace('(|\partial_\nu e|_2', '(\|\partial_\nu e\|_2')
$reportText = $reportText.Replace('(|a^2\operatorname{Re}DK-\ell J_a|', '(\|a^2\operatorname{Re}DK-\ell J_a\|')
$reportText = $reportText.Replace('\partial_\nu e],dS.', '\partial_\nu e]\,dS.')
$lines = $reportText -split "\r?\n"
$inDisplay = $false
$outLines = foreach ($line in $lines) {
    if ($line.Trim() -eq '\[') { $inDisplay=$true; $line; continue }
    if ($line.Trim() -eq '\]') { $inDisplay=$false; $line; continue }
    if ($inDisplay -or $line.StartsWith('#') -or $line.StartsWith('|')) { $line; continue }
    $builder = [System.Text.StringBuilder]::new()
    $pos = 0
    while ($pos -lt $line.Length) {
        if ($line[$pos] -eq '\' -and $pos+1 -lt $line.Length -and $line[$pos+1] -eq '(') {
            $endEsc = $line.IndexOf('\)', $pos+2)
            if ($endEsc -ge 0) {
                [void]$builder.Append($line.Substring($pos, $endEsc+2-$pos))
                $pos=$endEsc+2
                continue
            }
        }
        if ($line[$pos] -eq '(' -and ($pos -eq 0 -or $line[$pos-1] -notmatch '[A-Za-z0-9_]')) {
            $depth=1
            $end=$pos+1
            while ($end -lt $line.Length -and $depth -gt 0) {
                if ($line[$end] -eq '(') { $depth++ }
                if ($line[$end] -eq ')') { $depth-- }
                $end++
            }
            if ($depth -eq 0) {
                $inside=$line.Substring($pos+1,$end-$pos-2)
                if ($inside -match '[\\_^=<>/+*]' -or $inside -match '^[A-Za-z][A-Za-z0-9'', -]{0,12}$') {
                    [void]$builder.Append('\('+$inside+'\)')
                    $pos=$end
                    continue
                }
            }
        }
        [void]$builder.Append($line[$pos])
        $pos++
    }
    $builder.ToString()
}
[System.IO.File]::WriteAllText($reportPath, ($outLines -join [Environment]::NewLine), [System.Text.UTF8Encoding]::new($false))
Write-Output 'Report notation formatted before INITIAL_BINDING; no candidate file changed.'
