param([string]$Mode,[string[]]$Paths,[string]$Target,[string]$Mechanism)
$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$lane = Join-Path $taskRoot 'results/cb2d/CB2D-R001-20261016/lanes/R004_A_SOURCE_CONSTANT'
$utf8 = New-Object System.Text.UTF8Encoding($false)
foreach ($item in $Paths) {
    $full = (Resolve-Path -LiteralPath $item).Path
    if (-not $full.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar)) { throw 'Outside workspace' }
    $bytes = [IO.File]::ReadAllBytes($full)
    $hash = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
    $row = [ordered]@{utc=[DateTime]::UtcNow.ToString('o');path=$item;sha256=$hash;utf8_bytes=$bytes.Length}
    if ($Mode -eq 'read') {
        $row['read_range']='FULL';$row['reader']='/root/r004_a'
        $row['qualification']='Full body read in preceding native tool return; no historical review status imported.'
        $dest=Join-Path $lane 'runtime/READING_LEDGER.jsonl'
    } elseif ($Mode -eq 'dispatch') {
        if (-not $full.StartsWith((Join-Path $lane 'input') + [IO.Path]::DirectorySeparatorChar)) { throw 'Dispatch outside lane input' }
        $row['target']=$Target;$row['parent']='/root';$row['sender']='/root/r004_a';$row['mechanism']=$Mechanism
        $row['message_text']=[Text.Encoding]::UTF8.GetString($bytes)
        $dest=Join-Path $lane 'runtime/DISPATCH_LEDGER.jsonl'
    } else {throw 'Unknown mode'}
    $json=$row | ConvertTo-Json -Compress -Depth 10
    [IO.File]::AppendAllText($dest,$json+[Environment]::NewLine,$utf8)
    $json
}
