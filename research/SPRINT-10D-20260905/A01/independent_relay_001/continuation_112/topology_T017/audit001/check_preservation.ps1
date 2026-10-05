param([Parameter(Mandatory=$true)][string]$ReceiptName)
$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T017').Path
$audit=Join-Path $stage 'audit001'
if ($ReceiptName -notmatch '^[A-Za-z0-9_-]+\.json$') { throw 'Receipt must be a new simple filename in audit001' }
$target=Join-Path $audit $ReceiptName
if (Test-Path -LiteralPath $target) { throw 'Refusing to overwrite preservation receipt' }
$baseline=Get-Content -LiteralPath (Join-Path $audit 'ORIGINAL_SEAL_BASELINE.json') -Raw | ConvertFrom-Json
$old=@(foreach ($row in $baseline.old_rows) {
 $hash=(Get-FileHash -LiteralPath (Join-Path $stage $row.path) -Algorithm SHA256).Hash.ToLowerInvariant()
 [pscustomobject]@{path=$row.path;sha256=$hash;matches=($hash -eq $row.sha256)}
})
$packetPath=Join-Path $audit 'packet001'
$packet=Get-Content -LiteralPath (Join-Path $packetPath 'PACKET_BINDING.json') -Raw | ConvertFrom-Json
$packetRows=@(foreach ($row in $packet.packet_files) {
 $hash=(Get-FileHash -LiteralPath (Join-Path $packetPath $row.path) -Algorithm SHA256).Hash.ToLowerInvariant()
 [pscustomobject]@{path=$row.path;sha256=$hash;matches=($hash -eq $row.sha256)}
})
$sources=Get-Content -LiteralPath (Join-Path $packetPath 'SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$sourceRows=@(foreach ($row in $sources.sources) {
 $hash=(Get-FileHash -LiteralPath $row.path -Algorithm SHA256).Hash.ToLowerInvariant()
 [pscustomobject]@{path=$row.path;sha256=$hash;matches=($hash -eq $row.sha256)}
})
$oldMarker=(Get-FileHash -LiteralPath (Join-Path $stage 'FINAL_READY.json') -Algorithm SHA256).Hash.ToLowerInvariant()
$oldChecksums=(Get-FileHash -LiteralPath (Join-Path $stage 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()
$failed=@(@($old)+@($packetRows)+@($sourceRows) | Where-Object { -not $_.matches })
$receipt=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');scope='Read-only byte preservation, no mathematical verdict';old_files_checked=$old.Count;packet_files_checked=$packetRows.Count;source_files_checked=$sourceRows.Count;file_mismatches=$failed.Count;old_marker_unchanged=($oldMarker -eq $baseline.old_final_ready_sha256);old_checksum_unchanged=($oldChecksums -eq $baseline.old_checksums_sha256);old=$old;packet=$packetRows;sources=$sourceRows}
[IO.File]::WriteAllText($target,($receipt | ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
if ($failed.Count -or -not $receipt.old_marker_unchanged -or -not $receipt.old_checksum_unchanged) { throw 'Preservation mismatch' }
Write-Output "Preserved original $($old.Count), packet $($packetRows.Count), sources $($sourceRows.Count); mismatches0; original marker and checksum unchanged."
