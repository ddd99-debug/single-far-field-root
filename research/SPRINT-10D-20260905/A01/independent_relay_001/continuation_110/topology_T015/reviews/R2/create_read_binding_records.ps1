$ErrorActionPreference='Stop'
$review='results/c018_topology/T015/reviews/R2'
$packet='results/c018_topology/T015/review_packet001'
$binding=Get-Content -Raw -LiteralPath (Join-Path $packet 'BINDING.json') | ConvertFrom-Json
$items=@($binding.files | ForEach-Object {
  $status='FULL'
  $detail='Complete text/data inspected; not merely hash-checked. Execution scope is recorded separately.'
  if($_.packet_path -eq 'dependencies/C105_PROOF.md'){
    $status='PARTIAL'
    $detail='FULL main proof lines 1-1440. Appended corpus not exhaustively read; heading-only searches and a few mathematical matches (including lines 3463,3488) only. Required C095 source files independently read in full as separate bound dependencies. No historical execution-verdict payload opened.'
  }
  [PSCustomObject]@{packet_path=$_.packet_path;source_path_from_binding=$_.source;sha256=$_.sha256;bytes=$_.bytes;read_scope=$status;details=$detail}
})
$extra=[PSCustomObject]@{
  path='results/c018_topology/T008/authors/A/downloads/Bierstone_Milman_1988.txt'
  sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath 'results/c018_topology/T008/authors/A/downloads/Bierstone_Milman_1988.txt').Hash.ToLowerInvariant()
  read_scope='PARTIAL'
  ranges=@('40-105','245-275','515-550','1180-1285')
  details='Theorem 0.2, relevant definitions, its proof and nearby dependency statements. Not a complete audit of the paper. LOCAL_ONLY; no fullpaper copy in review output.'
}
[PSCustomObject]@{packet=$packet;files=$items;additional_local_primary_source=$extra;prohibited_outcome_scope='UNREAD before FIRST_REPORT freeze';metadata_scope='BINDING.json and CHECKSUMS.sha256 fully consumed for all-entry hash/byte validation. All 55 entries matched.'} | ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $review 'READ_SCOPE.json')
$checks=@($binding.files | ForEach-Object {
  $file=Join-Path $packet $_.packet_path
  $h=(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
  [PSCustomObject]@{path=$_.packet_path;sha256=$h;unchanged=($h -eq $_.sha256);size_match=((Get-Item -LiteralPath $file).Length -eq $_.bytes)}
})
$checks | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $review 'PACKET_RECHECK.json')
$report=Join-Path $review 'FIRST_REPORT.md'
[PSCustomObject]@{
  report='FIRST_REPORT.md'
  sha256=(Get-FileHash -LiteralPath $report -Algorithm SHA256).Hash.ToLowerInvariant()
  bytes=(Get-Item -LiteralPath $report).Length
  report_write_utc=(Get-Item -LiteralPath $report).LastWriteTimeUtc.ToString('o')
  bound_at_utc=[DateTime]::UtcNow.ToString('o')
  terminal_verdict='AUDIT_FAILED'
  issue='R2-01 centered/uncentered barycenter frame'
  first_report_unedited_since_initial_write=$true
  packet_binding_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant()
  packet_checksums_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()
  packet_all_files_unchanged=(@($checks | Where-Object {-not $_.unchanged -or -not $_.size_match}).Count -eq 0)
  peer_or_verifier_outcome_seen_before_freeze=$false
} | ConvertTo-Json -Depth 5 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $review 'FIRST_REPORT_BINDING.json')
Get-Content -Raw -LiteralPath (Join-Path $review 'FIRST_REPORT_BINDING.json')

