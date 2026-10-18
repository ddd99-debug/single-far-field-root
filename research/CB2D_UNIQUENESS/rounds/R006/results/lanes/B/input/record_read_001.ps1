$ErrorActionPreference = 'Stop'
$lane = 'results/cb2d/CB2D-R001-20261016/lanes/B'
$paths = Get-Content -LiteralPath ($lane + '/input/READ_PATHS_001.json') -Raw | ConvertFrom-Json
$utf8 = New-Object System.Text.UTF8Encoding($false)
foreach ($item in $paths) {
    $resolved = (Resolve-Path -LiteralPath $item).Path
    $root = (Get-Location).Path.TrimEnd('\') + '\'
    if (-not $resolved.StartsWith($root, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
    $bytes = [System.IO.File]::ReadAllBytes($resolved)
    $body = [System.Text.Encoding]::UTF8.GetString($bytes)
    $entry = [ordered]@{ round='R006'; lane='B'; path=$item; sha256=(Get-FileHash -LiteralPath $item -Algorithm SHA256).Hash.ToLowerInvariant(); bytes=$bytes.Length; lines=($body -split "`n").Count; read_scope='Full body read in native exec output before this hash capture; R003 collar reread individually after combined-output truncation'; hash_capture_utc=[DateTime]::UtcNow.ToString('o') }
    [System.IO.File]::AppendAllText((Join-Path $root ($lane + '/READING_LEDGER.jsonl')), ($entry | ConvertTo-Json -Compress) + "`n", $utf8)
}
Write-Output ('Recorded full-body read evidence for ' + $paths.Count + ' files.')
