$ErrorActionPreference='Stop'
$root=[IO.Path]::GetFullPath((Get-Location).Path)
$own=[IO.Path]::GetFullPath((Join-Path $root 'results/c018_topology/T015/reviews/R1'))
$packet=Join-Path $root 'results/c018_topology/T015/review_packet001'
if(-not $own.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Output outside workspace'}
$report=Join-Path $own 'FIRST_REPORT.md'
$reportHash=(Get-FileHash -LiteralPath $report -Algorithm SHA256).Hash.ToLowerInvariant()
$bind=Get-Content -Raw -LiteralPath "$packet/BINDING.json"|ConvertFrom-Json
$bad=@($bind.files|Where-Object {
 $p=Join-Path $packet $_.packet_path
 ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() -ne $_.sha256) -or ((Get-Item -LiteralPath $p).Length -ne $_.bytes)
})
$bh=(Get-FileHash -LiteralPath "$packet/BINDING.json" -Algorithm SHA256).Hash.ToLowerInvariant()
$ch=(Get-FileHash -LiteralPath "$packet/CHECKSUMS.sha256" -Algorithm SHA256).Hash.ToLowerInvariant()
if($bad.Count -ne 0 -or $bh -ne '2d6d2cb9dc51862f684173607da70a5311c0c9028041a285fab3ebb8d872753c' -or $ch -ne 'dd89964bf8b5f9aba09788f57d59e3ae52c5b5979b1e095ebf3cace63631a072'){throw 'Frozen packet changed'}
$rf=[ordered]@{frozen_utc=[DateTime]::UtcNow.ToString('o');report='FIRST_REPORT.md';sha256=$reportHash;bytes=(Get-Item -LiteralPath $report).Length;packet_binding_sha256=$bh;packet_checksums_sha256=$ch;first_report_before_peer_or_outcome_read=$true;no_mathematical_edits_after_freeze=$true;pending_requests=@();report_scope='Independent finite researched-boundary audit';terminal_verdict='CHECKPOINT'}
if(Test-Path -LiteralPath "$own/FIRST_REPORT_BINDING.json"){throw 'Do not overwrite first report binding'}
$rf|ConvertTo-Json -Depth 5|Set-Content -LiteralPath "$own/FIRST_REPORT_BINDING.json" -Encoding utf8
$scope=Get-Content -Raw -LiteralPath "$own/READ_SCOPE.json"|ConvertFrom-Json
$repro=Get-Content -Raw -LiteralPath "$own/reproduction001/REPRODUCTION_RECEIPT002.json"|ConvertFrom-Json
if(@($repro.comparisons.PSObject.Properties|Where-Object {-not $_.Value}).Count -gt 0){throw 'Reproduction comparison failed'}
$invalid=@()
Get-ChildItem -LiteralPath $own -File -Recurse -Filter '*.json'|ForEach-Object {try{$null=Get-Content -Raw -LiteralPath $_.FullName|ConvertFrom-Json -Depth 100}catch{$invalid+=$_.Exception.Message}}
if($invalid.Count -gt 0){throw ($invalid -join [Environment]::NewLine)}
$receipt=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');command="& 'results/c018_topology/T015/reviews/R1/freeze_and_finalize.ps1'";script='freeze_and_finalize.ps1';report_sha256=$reportHash;packet_files_checked=$bind.files.Count;packet_mismatches=$bad.Count;binding_matches=$true;checksums_binding_matches=$true;read_full=@($scope.packet_files|Where-Object scope -eq FULL).Count;read_partial=@($scope.packet_files|Where-Object scope -eq PARTIAL).Count;read_unread=@($scope.packet_files|Where-Object scope -eq UNREAD).Count;json_validation='all own JSON files parse';exact_source_comparisons='all true';optional_pencil='NOT_REPLAYED: child process EPERM; no retry';no_pending_requests=$true;no_descendants=$true;canonical_writes=$false;final_report_unchanged=$true;completion='Review lane finished; no next stage launched'}
$receipt|ConvertTo-Json -Depth 6|Set-Content -LiteralPath "$own/FINAL_CHECK_RECEIPT.json" -Encoding utf8
$checks=Get-ChildItem -LiteralPath $own -File -Recurse|Where-Object {$_.Name -ne 'CHECKSUMS.sha256'}|Sort-Object FullName|ForEach-Object {
 $rel=$_.FullName.Substring($own.Length+1).Replace('\','/')
 $hash=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 "$hash  $rel"
}
[IO.File]::WriteAllText((Join-Path $own 'CHECKSUMS.sha256'),($checks -join [string][char]10)+[char]10,[Text.UTF8Encoding]::new($false))
$after=(Get-FileHash -LiteralPath $report -Algorithm SHA256).Hash.ToLowerInvariant()
if($after -ne $reportHash){throw 'First report changed during packaging'}
[pscustomobject]@{report_sha256=$reportHash;report_bytes=(Get-Item -LiteralPath $report).Length;checksummed_files=$checks.Count;packet_unchanged=$true;pending=0;terminal_verdict='CHECKPOINT';completed_utc=[DateTime]::UtcNow.ToString('o')}

