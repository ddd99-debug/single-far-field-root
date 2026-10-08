$ErrorActionPreference = 'Stop'
$reviewDir = $PSScriptRoot
$packetDir = [IO.Path]::GetFullPath((Join-Path $reviewDir '../../review_packet001'))
$binding = Get-Content -LiteralPath (Join-Path $reviewDir 'BINDING.json') -Raw | ConvertFrom-Json
$checks = foreach ($item in $binding.files) {
    $path = Join-Path $packetDir $item.name
    $actual = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
    if ($actual -ne $item.sha256) { throw ('Packet changed: '+$item.name) }
    [pscustomobject]@{name=$item.name;sha256=$actual;match=$true}
}
$reportPath = Join-Path $reviewDir 'INITIAL_REPORT.md'
$reportHash = (Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLower()
$freeze = [ordered]@{
    role='R2'
    at_utc=(Get-Date -AsUTC -Format o)
    initial_report_sha256=$reportHash
    packet_recheck=$checks
    initial_report_frozen=$true
    audit_verdict='PROVED'
    first_gap='NONE'
    read_scope='FULL'
    owned_pending_requests=0
    mathematical_or_service_computations=0
    byte_changes_to_packet=0
}
$freeze | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $reviewDir 'REVIEW_FREEZE.json') -Encoding utf8
$rows = Get-ChildItem -LiteralPath $reviewDir -File | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object Name | ForEach-Object {
    (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()+'  '+$_.Name
}
$rows | Set-Content -LiteralPath (Join-Path $reviewDir 'CHECKSUMS.sha256') -Encoding utf8
[pscustomobject]@{packet_files_verified=$checks.Count;initial_report_sha256=$reportHash;files_bound=$rows.Count;utc=$freeze.at_utc;first_gap='NONE';pending=0} | ConvertTo-Json
