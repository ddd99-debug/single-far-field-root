$ErrorActionPreference='Stop'
$workRoot=(Get-Location).Path
$stage=Join-Path $workRoot 'results/c018_topology/T028'
$ready=Join-Path $stage 'FINAL_READY.json'
if(Test-Path -LiteralPath $ready){throw 'FINAL_READY already exists; no reseal'}
$utf8=New-Object System.Text.UTF8Encoding($false)
$checkPath=Join-Path $stage 'FINAL_INTEGRITY_CHECK.json'
$manifestPath=Join-Path $stage 'CHECKSUMS.sha256'
if((Test-Path -LiteralPath $checkPath) -or (Test-Path -LiteralPath $manifestPath)){throw 'Final seal artifacts already exist'}
$roleResults=@()
foreach($role in @('A','B','C','R1','R2')){
 $p=Join-Path $stage ('prompt_lineage/'+$role+'_close_return.json')
 $receipt=Get-Content -LiteralPath $p -Raw|ConvertFrom-Json
 $body=$receipt
 if($receipt.PSObject.Properties.Name -contains 'return'){$body=$receipt.return}
 if($receipt.PSObject.Properties.Name -contains 'actual_return'){$body=$receipt.actual_return}
 if(-not ($body.previous_status.PSObject.Properties.Name -contains 'completed')){throw ('Role not completed before close: '+$role)}
 $roleResults += [ordered]@{role=$role;close_receipt=$p.Substring($stage.Length+1);previous_status='completed';sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$nestedManifests=Get-ChildItem -LiteralPath $stage -Recurse -File -Filter '*.sha256'
$manifestReports=@()
foreach($mf in $nestedManifests){
 $rows=@()
 foreach($line in (Get-Content -LiteralPath $mf.FullName)){
  if(-not $line.Trim()){continue}
  if($line -notmatch '^([a-fA-F0-9]{64})\s+\*?(.+)$'){throw ('Invalid checksum line '+$mf.FullName)}
  $expected=$Matches[1].ToLowerInvariant()
  $rel=$Matches[2].Trim()
  $target=[IO.Path]::GetFullPath((Join-Path $mf.DirectoryName $rel))
  if(-not $target.StartsWith($stage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Nested hash target outside stage'}
  $actual=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
  if($actual -ne $expected){throw ('Nested hash mismatch '+$target)}
  $rows += $rel
 }
 $manifestReports += [ordered]@{manifest=$mf.FullName.Substring($stage.Length+1);entries=$rows.Count;all_equal=$true}
}
$sourceRows=@()
foreach($r in (Get-Content -LiteralPath (Join-Path $stage 'INPUT_HASH_CHECK_001.json') -Raw|ConvertFrom-Json)){
 $p=[IO.Path]::GetFullPath((Join-Path $workRoot $r.path))
 if(-not $p.StartsWith($workRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Source outside workspace'}
 $actual=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
 if($actual -ne $r.expected){throw ('Frozen source changed '+$r.path)}
 $sourceRows += [ordered]@{path=$r.path;sha256=$actual;equal=$true}
}
$expectedFixed=@{
 'review_packet001/PROOF.md'='71308fc90c6253aad65e2ec5389ddbb604f11d8a2d8eaa4b2e2a849857039592'
 'review_packet002/PROOF.md'='8c16c088f38d9b1939ae57feb896dcb47003ed04f30ac6f1d30ed129c30d41e3'
 'reviews/R1/INITIAL_REPORT.md'='ac7ca592679c7f5e5df27576e77d321f9acd45e2c8ab2ea8c3e566e57a4695a9'
 'reviews/R2/INITIAL_REPORT.md'='2570d9122aab1ac988ec6d0f30aedf725988295d03b740832ce289de948083f5'
}
foreach($rel in $expectedFixed.Keys){
 if((Get-FileHash -LiteralPath (Join-Path $stage $rel) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expectedFixed[$rel]){throw ('Fixed binding mismatch '+$rel)}
}
$change=Get-Content -LiteralPath (Join-Path $stage 'review_packet002/CHANGE_NOTE.json') -Raw|ConvertFrom-Json
$old=[IO.File]::ReadAllText((Join-Path $stage 'review_packet001/PROOF.md'))
$new=[IO.File]::ReadAllText((Join-Path $stage 'review_packet002/PROOF.md'))
if($old.Replace($change.exact_before,$change.exact_after) -cne $new){throw 'Packet002 differs beyond declared replacement'}
foreach($name in @('STATEMENT.md','DEPENDENCIES.md')){
 $a=(Get-FileHash -LiteralPath (Join-Path $stage ('review_packet001/'+$name)) -Algorithm SHA256).Hash
 $b=(Get-FileHash -LiteralPath (Join-Path $stage ('review_packet002/'+$name)) -Algorithm SHA256).Hash
 if($a -ne $b){throw ('Unexpected content change '+$name)}
}
$excluded=@('CHECKSUMS.sha256','FINAL_READY.json','FINAL_INTEGRITY_CHECK.json','evidence/SEAL_STAGE_RETURN.json')
$files=Get-ChildItem -LiteralPath $stage -Recurse -File|Sort-Object FullName
$lines=@()
foreach($f in $files){
 $rel=$f.FullName.Substring($stage.Length+1).Replace('\','/')
 if($excluded -contains $rel){continue}
 $lines += (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$rel
}
[IO.File]::WriteAllText($manifestPath,(($lines -join [char]10)+[char]10),$utf8)
foreach($line in $lines){
 if($line -notmatch '^([a-f0-9]{64})  (.+)$'){throw 'Internal manifest parse error'}
 if((Get-FileHash -LiteralPath (Join-Path $stage $Matches[2]) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $Matches[1]){throw 'Postwrite hash mismatch'}
}
$result=[ordered]@{
 at_utc=[DateTime]::UtcNow.ToString('o')
 kind='BYTE_AND_OWNED_LIFECYCLE_INTEGRITY_NOT_MATHEMATICAL_PROOF'
 all_checks_pass=$true
 owned_roles=$roleResults
 owned_open_roles=0
 owned_pending_services=0
 unknown_legacy34478='UNKNOWN_UNTOUCHED'
 hidden_backend_and_queue='UNKNOWN'
 nested_manifests=$manifestReports
 frozen_input_count=$sourceRows.Count
 frozen_inputs=$sourceRows
 fixed_bindings_preserved=$true
 packet002_only_declared_sentence_changed=$true
 top_manifest_entries=$lines.Count
 top_manifest_sha256=(Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant()
 explicit_manifest_exclusions=$excluded
 exclusion_binding='FINAL_READY binds final integrity record and actual seal return; self/FINAL_READY excluded to avoid circular hashing.'
}
[IO.File]::WriteAllText($checkPath,($result|ConvertTo-Json -Depth 12),$utf8)
$result|ConvertTo-Json -Depth 12
