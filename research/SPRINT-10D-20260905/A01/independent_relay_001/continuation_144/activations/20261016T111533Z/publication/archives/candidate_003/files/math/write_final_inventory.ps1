$ErrorActionPreference = 'Stop'
$inventoryRoot = $PSScriptRoot
$workspaceInventory = (Resolve-Path -LiteralPath (Join-Path $inventoryRoot '../..')).Path
$indexOutput = Join-Path $inventoryRoot 'FINAL_OBJECT_INDEX.json'
$checksumOutput = Join-Path $inventoryRoot 'CHECKSUMS.sha256'
$inventoryFiles = @(
    Get-ChildItem -LiteralPath $inventoryRoot -File -Recurse
    Get-Item -LiteralPath (Join-Path $workspaceInventory 'data/c144.md')
    Get-ChildItem -LiteralPath (Join-Path $workspaceInventory 'data/c144.refs') -File -Recurse
) | Where-Object { $_.FullName -ne $indexOutput -and $_.FullName -ne $checksumOutput } | Sort-Object FullName
$inventoryEntries = @($inventoryFiles | ForEach-Object {
    $relativeInventory = $_.FullName.Substring($workspaceInventory.Length+1).Replace('\','/')
    [ordered]@{
        path=$relativeInventory
        bytes=$_.Length
        sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
        reading_or_acceptance_inferred_from_presence=$false
    }
})
$inventoryObject = [ordered]@{
    activation='C144_20261016T111533Z'
    indexed_at_utc=[DateTime]::UtcNow.ToString('o')
    terminal_verdict='CHECKPOINT'
    target_status='UNRESOLVED'
    accepted_scoped_objects=@('T_RN_transverse','T_Q_closed_cone')
    pending_scoped_packet='review_003: T_actual_cycle_bound; no native verdict asserted by this inventory'
    scope='Local byte inventory, not proof acceptance or remote publication verification'
    excludes_self_and_root_checksum_file=$true
    files=$inventoryEntries
}
$inventoryUtf8 = [Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText($indexOutput,($inventoryObject | ConvertTo-Json -Depth 8)+[Environment]::NewLine,$inventoryUtf8)
$checksumLines = @($inventoryEntries | ForEach-Object { $_.sha256+'  '+$_.path })
$checksumLines += (Get-FileHash -LiteralPath $indexOutput -Algorithm SHA256).Hash.ToLowerInvariant()+'  results/c144/FINAL_OBJECT_INDEX.json'
[IO.File]::WriteAllText($checksumOutput,($checksumLines -join [Environment]::NewLine)+[Environment]::NewLine,$inventoryUtf8)
$inventoryMismatches = @($inventoryEntries | Where-Object { (Get-FileHash -LiteralPath (Join-Path $workspaceInventory $_.path) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $_.sha256 })
if ($inventoryMismatches.Count -gt 0) { throw 'Files changed during inventory; rerun the authorized local inventory' }
[ordered]@{files=$inventoryEntries.Count;checksum_lines=$checksumLines.Count;mismatch_count=$inventoryMismatches.Count;index_sha256=(Get-FileHash -LiteralPath $indexOutput -Algorithm SHA256).Hash.ToLowerInvariant()} | ConvertTo-Json -Compress
