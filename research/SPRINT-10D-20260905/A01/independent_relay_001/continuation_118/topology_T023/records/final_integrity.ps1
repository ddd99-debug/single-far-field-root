$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$stage=[IO.Path]::GetFullPath((Join-Path $base 'results/c018_topology/T023'))
function Save-New([string]$rel,$obj) {
  $dest=[IO.Path]::GetFullPath((Join-Path $stage $rel))
  if(-not $dest.StartsWith($stage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Output escape'}
  $bytes=[Text.UTF8Encoding]::new($false).GetBytes(($obj|ConvertTo-Json -Depth 14))
  $stream=[IO.File]::Open($dest,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
  try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
}
function Sha([string]$path){(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}
$manifestPath=Join-Path $base 'INPUT_MANIFEST_C118.json'
$manifest=Get-Content -Raw -LiteralPath $manifestPath|ConvertFrom-Json
$initial=Get-Content -Raw -LiteralPath (Join-Path $stage 'records/INPUT_BINDING_CHECK.json')|ConvertFrom-Json
$mismatch=@()
foreach($item in $manifest.entries){
  $path=[IO.Path]::GetFullPath((Join-Path $base $item.staged_path))
  if(-not $path.StartsWith($base+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Input escape'}
  if(-not (Test-Path -LiteralPath $path)){ $mismatch+=$item.staged_path;continue }
  if((Sha $path) -ne $item.sha256 -or (Get-Item -LiteralPath $path).Length -ne $item.bytes){$mismatch+=$item.staged_path}
}
$inputResult=[ordered]@{checked_utc=[DateTime]::UtcNow.ToString('o');manifest_sha256=(Sha $manifestPath);manifest_unchanged_since_initial=((Sha $manifestPath) -eq $initial.manifest_sha256);count=@($manifest.entries).Count;matches=@($manifest.entries).Count-$mismatch.Count;mismatches=$mismatch;scope='Byte and length audit only, not proof verification'}
Save-New 'records/FINAL_INPUT_BINDING_CHECK.json' $inputResult
if($mismatch.Count -gt 0 -or -not $inputResult.manifest_unchanged_since_initial){throw 'Frozen input mismatch'}
$authorChecks=@()
foreach($role in @('A','B','C')){
  $dir=Join-Path $stage ('authors/'+$role)
  $rows=@()
  foreach($line in Get-Content -LiteralPath (Join-Path $dir 'CHECKSUMS.sha256')){
    if(-not $line.Trim()){continue}
    if($line -notmatch '^([a-fA-F0-9]{64})\s+(.+)$'){throw 'Bad checksum row'}
    $want=$Matches[1].ToLowerInvariant();$rel=$Matches[2]
    $path=[IO.Path]::GetFullPath((Join-Path $dir $rel))
    if(-not $path.StartsWith($dir+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Author checksum escape'}
    $ok=(Test-Path -LiteralPath $path) -and ((Sha $path) -eq $want)
    $rows += [ordered]@{path=$rel;match=$ok}
  }
  $bad=@($rows|Where-Object {-not $_.match})
  $authorChecks += [ordered]@{role=$role;rows=$rows.Count;mismatches=$bad.Count}
  if($bad.Count){throw ('Author checksum mismatch '+$role)}
}
$promptDir=Join-Path $stage 'prompt_lineage'
$requests=@()
foreach($file in Get-ChildItem -LiteralPath $promptDir -Filter '*_args.json' -File|Sort-Object Name){
  $ret=Join-Path $promptDir ($file.Name -replace '_args.json$','_return.json')
  if(-not (Test-Path -LiteralPath $ret)){throw ('Missing return '+$file.Name)}
  $arg=Get-Content -Raw -LiteralPath $file.FullName|ConvertFrom-Json
  $return=Get-Content -Raw -LiteralPath $ret|ConvertFrom-Json
  $kind=if($file.Name.StartsWith('spawn_')){'spawn'}elseif($file.Name.StartsWith('close_')){'close'}elseif($file.Name.StartsWith('wait_')){'wait'}else{'send'}
  $requests += [ordered]@{kind=$kind;argument_path=('prompt_lineage/'+$file.Name);argument_sha256=(Sha $file.FullName);return_path=('prompt_lineage/'+[IO.Path]::GetFileName($ret));return_sha256=(Sha $ret);returned=$true}
}
$counts=[ordered]@{}
foreach($kind in @('spawn','send','wait','close')){$counts[$kind]=@($requests|Where-Object {$_.kind -eq $kind}).Count}
foreach($role in @('A','B','C')){
  $ret=Get-Content -Raw -LiteralPath (Join-Path $promptDir ('close_'+$role+'_return.json'))|ConvertFrom-Json
  if(-not $ret.actual_return.previous_status.PSObject.Properties['completed']){throw ('Not completed before close '+$role)}
}
Save-New 'records/REQUEST_LEDGER.json' ([ordered]@{recorded_utc=[DateTime]::UtcNow.ToString('o');counts=$counts;issued=$requests.Count;returned=$requests.Count;pending=0;requests=$requests;verification_issued=0;verification_pending=0;reviewers_dispatched=0;global_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';note='Native child lifecycle receipts only; filesystem tools synchronous. Wait timeout is not a proof-service rejection.'})
$all=Get-ChildItem -LiteralPath $stage -Recurse -File
$jsonCount=0
foreach($f in $all|Where-Object {$_.Extension -eq '.json'}){Get-Content -Raw -LiteralPath $f.FullName|ConvertFrom-Json|Out-Null;$jsonCount++}
$large=@($all|Where-Object {$_.Length -gt 1000000}|ForEach-Object {$_.FullName.Substring($stage.Length+1).Replace('\','/')})
$report=[ordered]@{checked_utc=[DateTime]::UtcNow.ToString('o');scope='Integrity/lifecycle only, not mathematics or Goal status';input_count=$inputResult.count;input_matches=$inputResult.matches;author_checksum_checks=$authorChecks;request_counts=$counts;request_pending=0;completed_then_closed_authors=3;json_files_parsed=$jsonCount;files_over_1000000_bytes=$large;reviewers=0;verifier_submissions=0;formalization='NOT_FORMALIZED';frozen_inputs_unchanged=$true;global_queue='UNKNOWN'}
Save-New 'records/FINAL_INTEGRITY_REPORT.json' $report
$checksum=Join-Path $stage 'CHECKSUMS.sha256'
if(Test-Path -LiteralPath $checksum){throw 'Stage checksum output exists'}
$lines=@(Get-ChildItem -LiteralPath $stage -Recurse -File|Where-Object {$_.FullName -ne $checksum -and $_.Name -ne 'FINAL_READY.json'}|Sort-Object FullName|ForEach-Object { (Sha $_.FullName)+'  '+$_.FullName.Substring($stage.Length+1).Replace('\','/') })
$stream=[IO.File]::Open($checksum,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try{$bytes=[Text.UTF8Encoding]::new($false).GetBytes(($lines -join "`n")+"`n");$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
[pscustomobject]@{input_count=$inputResult.count;input_matches=$inputResult.matches;author_checks=$authorChecks;request_counts=$counts;pending=0;checksum_rows=$lines.Count;checksum_sha256=(Sha $checksum);large_files=$large}|ConvertTo-Json -Depth 8
