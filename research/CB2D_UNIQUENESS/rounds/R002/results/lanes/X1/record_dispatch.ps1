param([Parameter(Mandatory=$true)][string]$DispatchPath,[Parameter(Mandatory=$true)][string]$DispatchId)
$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$resolvedDispatch = (Resolve-Path -LiteralPath $DispatchPath).Path
if (-not $resolvedDispatch.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar)) { throw 'Dispatch escapes workspace' }
$record = [ordered]@{dispatch_id=$DispatchId;role='X1';parent_run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';recipient='/root';actual_utc=[DateTime]::UtcNow.ToString('o');path=$DispatchPath;sha256=(Get-FileHash -LiteralPath $resolvedDispatch -Algorithm SHA256).Hash.ToLowerInvariant();RH_MODE='RETHLAS_ONLY'}
$line = ($record | ConvertTo-Json -Compress) + [Environment]::NewLine
$bytes = [Text.UTF8Encoding]::new($false).GetBytes($line)
$ledger = Join-Path $workspace 'runtime/DISPATCH_LEDGER.jsonl'
for ($tryIndex=0; $tryIndex -lt 50; $tryIndex++) {
  try { $stream = [IO.File]::Open($ledger,[IO.FileMode]::Append,[IO.FileAccess]::Write,[IO.FileShare]::Read); break } catch [IO.IOException] { Start-Sleep -Milliseconds 100 }
}
if (-not $stream) { throw 'Cannot acquire dispatch ledger append handle' }
try { $stream.Write($bytes,0,$bytes.Length); $stream.Flush($true) } finally { $stream.Dispose() }
$record | ConvertTo-Json -Compress
