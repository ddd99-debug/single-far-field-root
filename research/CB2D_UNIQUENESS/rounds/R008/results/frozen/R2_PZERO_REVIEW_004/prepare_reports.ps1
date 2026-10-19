$ErrorActionPreference = 'Stop'
$base = Join-Path (Get-Location).Path 'results/R008_R2'
$utf8 = New-Object System.Text.UTF8Encoding($false)
$lf = [string][char]10
$draft = [IO.File]::ReadAllText((Join-Path $base 'REPORT_DRAFT_001.md'))
$draft = $draft.Replace(([string][char]8 + 'ar'), '\bar')
$draft = [regex]::Replace($draft, '(?<![\\A-Za-z])qquad\b', '\qquad')
$draft = [regex]::Replace($draft, '(?<![\\A-Za-z])quad\b', '\quad')
$draft = $draft.Replace('(mu)', '(\mu)').Replace('(overline B', '(\overline B').Replace('\)', ')')
$lines = $draft -split '\r?\n'
$inDisplay = $false
$fixed = foreach ($line in $lines) {
    if ($line.Trim() -eq '\[') { $inDisplay = $true; $line; continue }
    if ($line.Trim() -eq '\]') { $inDisplay = $false; $line; continue }
    if ($inDisplay) { $line; continue }
    $builder = New-Object System.Text.StringBuilder
    $cursor = 0
    while ($cursor -lt $line.Length) {
        if ($line[$cursor] -ne '(') { [void]$builder.Append($line[$cursor]); $cursor++; continue }
        $start = $cursor
        $depth = 1
        $cursor++
        while ($cursor -lt $line.Length -and $depth -gt 0) {
            if ($line[$cursor] -eq '(') { $depth++ }
            if ($line[$cursor] -eq ')') { $depth-- }
            $cursor++
        }
        if ($depth -ne 0) { [void]$builder.Append($line.Substring($start)); break }
        $inside = $line.Substring($start+1, $cursor-$start-2)
        if ($inside -notmatch '[\u4e00-\u9fff]' -and $inside -notmatch '^\d+(\.\d+)+$') {
            [void]$builder.Append('$' + $inside + '$')
        } else { [void]$builder.Append($line.Substring($start,$cursor-$start)) }
    }
    $builder.ToString()
}
$part1 = ($fixed -join $lf).TrimEnd() + $lf
[IO.File]::WriteAllText((Join-Path $base 'REPORT_PART1_READY_001.md'), $part1, $utf8)
$part2 = [IO.File]::ReadAllText((Join-Path $base 'REPORT_PART2_001.md'))
$combined = $part1 + $lf + $part2.TrimStart()
if ($combined.ToCharArray() | Where-Object { [int]$_ -lt 32 -and [int]$_ -notin @(9,10,13) }) { throw 'Unexpected control character' }
[IO.File]::WriteAllText((Join-Path $base 'REPORT_READY_001.md'), $combined, $utf8)
[pscustomobject]@{
  ReportBytes = $utf8.GetByteCount($combined)
  DisplayOpen = ([regex]::Matches($combined,'(?m)^\\\[$')).Count
  DisplayClose = ([regex]::Matches($combined,'(?m)^\\\]$')).Count
  InlineDollarCount = ([regex]::Matches($combined,'(?<!\\)\$')).Count
} | ConvertTo-Json
