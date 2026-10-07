$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T031').ProviderPath
$prefix=$stage.TrimEnd('\','/')+[IO.Path]::DirectorySeparatorChar
$workspace=(Get-Location).ProviderPath
$encoding=New-Object System.Text.UTF8Encoding($false)
$manifest=Join-Path $stage 'CHECKSUMS.sha256'
$ready=Join-Path $stage 'FINAL_READY.json'
if((Test-Path -LiteralPath $manifest) -or (Test-Path -LiteralPath $ready)){throw 'Final seal already exists; append a separately bound correction instead'}
$required=@('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','DEPENDENCY_GRAPH_FINAL.mmd','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT.md','COMPUTATION_ACCOUNT.md','ARCHIVE_SCOPE.md','LOCAL_ONLY_INVENTORY_001.json','SOURCE_BINDING_001.json','PROMPT_REQUEST_RETURN_INVENTORY_001.json','FINAL_SCOPE_AND_CLOSURE.md')
foreach($name in $required){if(-not(Test-Path -LiteralPath (Join-Path $stage $name))){throw "Required file missing: $name"}}
$jsonCount=0;$jsonlRows=0
foreach($f in Get-ChildItem -LiteralPath $stage -Recurse -File) {
 if($f.Extension -eq '.json'){Get-Content -LiteralPath $f.FullName -Raw|ConvertFrom-Json|Out-Null;$jsonCount++}
 if($f.Extension -eq '.jsonl'){foreach($line in Get-Content -LiteralPath $f.FullName){if(-not [string]::IsNullOrWhiteSpace($line)){$line|ConvertFrom-Json|Out-Null;$jsonlRows++}}}
}
$roles=Get-Content -LiteralPath (Join-Path $stage 'ROLE_REGISTRY.json') -Raw|ConvertFrom-Json
if($roles.authors_normally_closed -ne 3 -or $roles.reviewers_spawned -ne 0){throw 'Unexpected role boundary'}
foreach($r in $roles.authors){
 $ret=Get-Content -LiteralPath (Join-Path $stage $r.close_receipt) -Raw|ConvertFrom-Json
 if(-not($ret.result.previous_status.PSObject.Properties.Name -contains 'completed')){throw 'Role close was not completed'}
}
$sources=Get-Content -LiteralPath (Join-Path $stage 'SOURCE_BINDING_001.json') -Raw|ConvertFrom-Json
foreach($s in $sources.sources){
 $p=Join-Path $workspace $s.path
 $hash=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
 if($hash -ne $s.sha256){throw "Input changed: $($s.path)"}
}
$inventory=Get-Content -LiteralPath (Join-Path $stage 'LOCAL_ONLY_INVENTORY_001.json') -Raw|ConvertFrom-Json
if(@($inventory.files).Count -ne 0){throw 'Unexpected local-only list; separate review needed'}
$validation=[ordered]@{utc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ');required_files=$required.Count;json_documents_parsed=$jsonCount;jsonl_rows_parsed=$jsonlRows;source_bindings_rechecked=@($sources.sources).Count;actual_completed_then_closed_authors=3;reviewers=0;verifier_issued=0;verifier_pending=0;failure_count=0;mathematical_verification=$false}
$vpath=Join-Path $stage 'audit/FINAL_METADATA_CHECK_001.json'
if(Test-Path -LiteralPath $vpath){throw 'Final metadata check already exists'}
[IO.File]::WriteAllText($vpath,(ConvertTo-Json -InputObject $validation -Depth 12)+[Environment]::NewLine,$encoding)
$files=@(Get-ChildItem -LiteralPath $stage -Recurse -File|Where-Object {$_.FullName -ne $manifest -and $_.FullName -ne $ready}|Sort-Object FullName)
$lines=@()
foreach($f in $files){
 if(-not $f.FullName.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)){throw 'File escaped stage'}
 $relative=$f.FullName.Substring($prefix.Length).Replace('\','/')
 $hash=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 $lines+=($hash+'  '+$relative)
}
[IO.File]::WriteAllLines($manifest,$lines,$encoding)
$verified=0
foreach($line in Get-Content -LiteralPath $manifest){
 if($line -notmatch '^([0-9a-f]{64})\s{2}(.+)$'){throw 'Malformed final checksum'}
 $expected=$Matches[1];$relative=$Matches[2]
 $actual=(Get-FileHash -LiteralPath (Join-Path $stage $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
 if($actual -ne $expected){throw "Final hash mismatch: $relative"}
 $verified++
}
[ordered]@{utc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ');manifest='CHECKSUMS.sha256';manifest_sha256=(Get-FileHash -LiteralPath $manifest -Algorithm SHA256).Hash.ToLowerInvariant();entries=$files.Count;entries_readback_verified=$verified;final_metadata_check=$validation;scope='Bytes and lifecycle only; not mathematical proof validation';excluded_self_and_final_ready=$true}|ConvertTo-Json -Depth 12

