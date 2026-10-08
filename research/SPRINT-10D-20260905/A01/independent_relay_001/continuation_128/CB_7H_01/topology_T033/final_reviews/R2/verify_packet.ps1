param([Parameter(Mandatory=$true)][string]$OutputName)
$ErrorActionPreference = 'Stop'
$reviewDir = $PSScriptRoot
$packetDir = [IO.Path]::GetFullPath((Join-Path $reviewDir '../../final_candidate002'))
$binding = Get-Content -LiteralPath (Join-Path $packetDir 'FROZEN_BINDING.json') -Raw | ConvertFrom-Json
$checks = @{}
foreach ($line in Get-Content -LiteralPath (Join-Path $packetDir 'CHECKSUMS.sha256')) {
  if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw "Invalid checksum line" }
  $checks[$Matches[2]] = $Matches[1]
}
$records = @(foreach ($item in Get-ChildItem -LiteralPath $packetDir -File | Sort-Object Name) {
  $expected = @($binding.files | Where-Object path -eq $item.Name)
  $actual = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  $lines = @(Get-Content -LiteralPath $item.FullName).Count
  [ordered]@{path=$item.Name; bytes=$item.Length; lines=$lines; sha256=$actual; binding_listed=($expected.Count -eq 1); binding_hash_ok=if($expected.Count -eq 1){$actual -eq $expected[0].sha256}else{$null}; binding_size_ok=if($expected.Count -eq 1){$item.Length -eq $expected[0].bytes}else{$null}; checksum_listed=$checks.ContainsKey($item.Name); checksum_ok=if($checks.ContainsKey($item.Name)){$actual -eq $checks[$item.Name]}else{$null}}
})
$missing = @($binding.files | Where-Object { -not (Test-Path -LiteralPath (Join-Path $packetDir $_.path) -PathType Leaf) } | ForEach-Object path)
$ok = ($missing.Count -eq 0) -and ($checks.Count -eq $binding.files.Count) -and -not (@($records | Where-Object {($_.binding_listed -and (-not $_.binding_hash_ok -or -not $_.binding_size_ok)) -or ($_.checksum_listed -and -not $_.checksum_ok)}).Count)
$report = [ordered]@{utc=[DateTime]::UtcNow.ToString('o');packet=$packetDir;all_declared_byte_checks_pass=$ok;missing=$missing;files=$records}
$json = $report | ConvertTo-Json -Depth 8
$outputPath = Join-Path $reviewDir $OutputName
$stream = [IO.File]::Open($outputPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try { $bytes=[Text.UTF8Encoding]::new($false).GetBytes($json); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
$json
if (-not $ok) { exit 2 }
