$ErrorActionPreference = 'Stop'
$filePath = Join-Path $PSScriptRoot 'PERSONAL_DERIVATION_001.md'
$sourceLines = [System.IO.File]::ReadAllLines($filePath)
$insideDisplay = $false
$changed = 0
$outLines = foreach ($line in $sourceLines) {
    if ($line.Trim() -eq '\[') { $insideDisplay = $true; $line; continue }
    if ($line.Trim() -eq '\]') { $insideDisplay = $false; $line; continue }
    if ($insideDisplay) { $line; continue }
    $builder = [System.Text.StringBuilder]::new()
    $pos = 0
    while ($pos -lt $line.Length) {
        if ($line[$pos] -eq '$') {
            $mathEnd = $line.IndexOf('$', $pos + 1)
            if ($mathEnd -ge 0) {
                [void]$builder.Append($line.Substring($pos, $mathEnd - $pos + 1))
                $pos = $mathEnd + 1
                continue
            }
        }
        if ($line[$pos] -ne '(') {
            [void]$builder.Append($line[$pos])
            $pos++
            continue
        }
        $finish = $pos + 1
        $depth = 1
        while ($finish -lt $line.Length -and $depth -gt 0) {
            if ($line[$finish] -eq '(') { $depth++ }
            if ($line[$finish] -eq ')') { $depth-- }
            $finish++
        }
        if ($depth -ne 0) {
            [void]$builder.Append($line.Substring($pos))
            break
        }
        $inner = $line.Substring($pos + 1, $finish - $pos - 2)
        if ($inner -match '[\\=<>^_]' -or $inner -match '^[A-Za-z]{1,2}$') {
            [void]$builder.Append('$')
            [void]$builder.Append($inner)
            [void]$builder.Append('$')
            $changed++
        } else {
            [void]$builder.Append($line.Substring($pos, $finish - $pos))
        }
        $pos = $finish
    }
    $builder.ToString()
}
[System.IO.File]::WriteAllLines($filePath, $outLines, [System.Text.UTF8Encoding]::new($false))
Write-Output ("Converted inline mathematical parenthetical groups: " + $changed)
