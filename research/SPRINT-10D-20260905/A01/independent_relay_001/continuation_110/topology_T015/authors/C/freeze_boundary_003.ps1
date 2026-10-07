$ErrorActionPreference='Stop'
$taskOutput='G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T015/authors/C'
$finalHashes=Join-Path $taskOutput 'CHECKSUMS_FINAL_003.sha256'
$receipt=Join-Path $taskOutput 'BOUNDARY_FREEZE_RECEIPT_003.json'
if((Test-Path -LiteralPath $finalHashes) -or (Test-Path -LiteralPath $receipt)){throw 'Append-only final freeze already exists'}
$oldLines=Get-Content -LiteralPath (Join-Path $taskOutput 'CHECKSUMS.sha256')
$checked=0
foreach($line in $oldLines){
  if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Malformed old checksum line'}
  $expected=$Matches[1]
  $name=$Matches[2]
  $actual=(Get-FileHash -LiteralPath (Join-Path $taskOutput $name) -Algorithm SHA256).Hash.ToLowerInvariant()
  if($actual -ne $expected){throw ('Prior file changed: '+$name)}
  $checked++
}
foreach($file in (Get-ChildItem -LiteralPath $taskOutput -Filter '*.json' -File)){
  $null=Get-Content -LiteralPath $file.FullName -Raw | ConvertFrom-Json
}
$payload=[ordered]@{
  recorded_utc=[DateTime]::UtcNow.ToString('o')
  operation='New author boundary packet snapshot; no older record modified'
  exact_command="& 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T015/authors/C/freeze_boundary_003.ps1'"
  prior_checksum_entries_checked=$checked
  prior_checksum_mismatches=0
  mathematical_verification=$false
  author_verdict='CHECKPOINT'
  owning_role='AUTHOR_C'
  no_owned_pending_requests=$true
  final_manifest='CHECKSUMS_FINAL_003.sha256'
  final_manifest_self_hash_excluded=$true
}
[IO.File]::WriteAllText($receipt,($payload|ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false))
$files=@(Get-ChildItem -LiteralPath $taskOutput -File | Where-Object {$_.Name -ne 'CHECKSUMS_FINAL_003.sha256'} | Sort-Object Name)
$lines=@(foreach($file in $files){'{0}  {1}' -f (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant(),$file.Name})
[IO.File]::WriteAllLines($finalHashes,$lines,[Text.UTF8Encoding]::new($false))
[ordered]@{prior_files_unchanged=$checked;final_files_hashed=$files.Count;pending_owned_requests=0;verdict='CHECKPOINT';meaning='BYTE_CHECK_ONLY_NOT_MATH_ACCEPTANCE'}|ConvertTo-Json -Compress
