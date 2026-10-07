$ErrorActionPreference = 'Stop'
$workspacePath = (Get-Location).ProviderPath
$stagePath = (Resolve-Path -LiteralPath 'results/c018_topology/T031').ProviderPath
$stagePrefix = $stagePath.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar
$workspacePrefix = $workspacePath.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar
$encoding = New-Object System.Text.UTF8Encoding($false)
function Assert-StagePath([string]$p) {
  $resolved = [IO.Path]::GetFullPath($p)
  if (-not $resolved.StartsWith($stagePrefix,[StringComparison]::OrdinalIgnoreCase)) { throw "Output outside current stage: $resolved" }
  return $resolved
}
function Save-NewJson([string]$name,$value) {
  $p=Assert-StagePath (Join-Path $stagePath $name)
  if(Test-Path -LiteralPath $p){throw "Refusing to overwrite $name"}
  $parent=[IO.Path]::GetDirectoryName($p)
  [IO.Directory]::CreateDirectory($parent) | Out-Null
  $body=ConvertTo-Json -InputObject $value -Depth 40
  [IO.File]::WriteAllText($p,$body+[Environment]::NewLine,$encoding)
}
function Sha([string]$p) { return (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
function Rel([string]$p) { return $p.Substring($stagePrefix.Length).Replace('\','/') }
$roles=@()
$authorHashes=@()
foreach($role in @('A','B','C')) {
  $spawnArgPath=Join-Path $stagePath ('prompt_lineage/'+$role+'_spawn_args.json')
  $spawnRetPath=Join-Path $stagePath ('prompt_lineage/'+$role+'_spawn_return.json')
  $sa=Get-Content -LiteralPath $spawnArgPath -Raw | ConvertFrom-Json
  $sr=Get-Content -LiteralPath $spawnRetPath -Raw | ConvertFrom-Json
  if($sa.model -ne 'gpt-6-astra' -or $sa.reasoning_effort -ne 'max' -or $sa.fork_context -ne $false){throw "Unexpected role request $role"}
  $id=$sr.actual_return.agent_id
  $closePath=Join-Path $stagePath ('prompt_lineage/'+$role+'_close001_return.json')
  $cr=Get-Content -LiteralPath $closePath -Raw | ConvertFrom-Json
  if(-not ($cr.result.previous_status.PSObject.Properties.Name -contains 'completed')){throw "Close was not completed for $role"}
  $waitPath=Join-Path $stagePath 'prompt_lineage/final_wait001_return.json'
  $wr=Get-Content -LiteralPath $waitPath -Raw | ConvertFrom-Json
  $ws=$wr.result.status.PSObject.Properties[$id].Value
  if(-not ($ws.PSObject.Properties.Name -contains 'completed')){throw "Completion not observed for $role"}
  $roles += [ordered]@{role=$role;kind='AUTHOR';id=$id;nickname=$sr.actual_return.nickname;requested_model=$sa.model;requested_effort=$sa.reasoning_effort;fork_context=$sa.fork_context;spawn_utc=$sr.issued_utc;spawn_argument=Rel $spawnArgPath;spawn_argument_sha256=Sha $spawnArgPath;spawn_return=Rel $spawnRetPath;spawn_return_sha256=Sha $spawnRetPath;actual_backend='UNKNOWN';completion_receipt=Rel $waitPath;close_receipt=Rel $closePath;close_receipt_sha256=Sha $closePath;close_previous_status='completed';close_return_utc=$cr.returned_utc;current_owned_status='NORMALLY_CLOSED_AFTER_COMPLETION';new_descendants=0}
  $authorPath=Join-Path $stagePath ('authors/'+$role)
  $manifestPath=Join-Path $authorPath 'CHECKSUMS.sha256'
  $n=0
  foreach($line in Get-Content -LiteralPath $manifestPath) {
    if([string]::IsNullOrWhiteSpace($line)){continue}
    if($line -notmatch '^([0-9a-fA-F]{64})\s{2}(.+?)\s*$'){throw "Bad checksum line in $role"}
    $expected=$Matches[1].ToLowerInvariant();$name=$Matches[2]
    $full=Assert-StagePath (Join-Path $authorPath $name)
    $actual=Sha $full
    if($expected -ne $actual){throw "Author checksum mismatch $role/$name"}
    $n++
  }
  $authorHashes += [ordered]@{role=$role;manifest=Rel $manifestPath;manifest_sha256=Sha $manifestPath;entries_verified=$n;failures=0}
}
Save-NewJson 'ROLE_REGISTRY.json' ([ordered]@{problem_id='c018_topology/T031';same_main_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';original_requested_model='gpt-6-astra';original_requested_effort='max';backend='UNKNOWN';authors=$roles;authors_spawned=3;authors_normally_closed=3;reviewers_spawned=0;observed_peak_context_cap=4;resume_same_ids=3;resume_return='interrupted, not completed; followups subsequently completed';Goal_action='NONE';legacy34478='UNKNOWN_UNTOUCHED';global_queue='UNKNOWN'})
$requests=@()
foreach($f in Get-ChildItem -LiteralPath (Join-Path $stagePath 'prompt_lineage') -File -Filter '*_args.json' | Sort-Object Name) {
  $retName=$f.Name -replace '_args\.json$','_return.json'
  $retPath=Join-Path $f.DirectoryName $retName
  if(-not (Test-Path -LiteralPath $retPath)){throw "Missing return $retName"}
  $kind=if($f.Name -match '_spawn_'){'spawn_agent'}elseif($f.Name -match '_steer' -or $f.Name -match '_followup_'){'send_input'}elseif($f.Name -match '_resume'){'resume_agent'}elseif($f.Name -match '_close'){'close_agent'}elseif($f.Name -match 'wait'){'wait_agent'}else{'UNKNOWN'}
  $requests += [ordered]@{kind=$kind;argument=Rel $f.FullName;argument_sha256=Sha $f.FullName;argument_bytes=$f.Length;return=Rel $retPath;return_sha256=Sha $retPath;return_bytes=(Get-Item -LiteralPath $retPath).Length}
}
$counts=[ordered]@{}
foreach($kind in @('spawn_agent','send_input','resume_agent','wait_agent','close_agent','UNKNOWN')){$counts[$kind]=@($requests|Where-Object {$_.kind -eq $kind}).Count}
Save-NewJson 'REQUEST_RECORD.json' ([ordered]@{scope='Actual saved native role-control calls; not hidden backend request counts';records=$requests;recorded_counts=$counts;review_requests=0;verifier_issued=0;verifier_returned=0;verifier_pending=0;denied_service_retries=0;owned_unified_exec_pending=0;hidden_global_queue='UNKNOWN';raw_public_search_capture='PARTIAL; see computation and author retrieval ledgers'})
$promptInventory=@(Get-ChildItem -LiteralPath (Join-Path $stagePath 'prompt_lineage') -File | Sort-Object Name | ForEach-Object {[ordered]@{path=Rel $_.FullName;bytes=$_.Length;sha256=Sha $_.FullName}})
Save-NewJson 'PROMPT_REQUEST_RETURN_INVENTORY_001.json' ([ordered]@{scope='Visible current-stage task prompts, steering, actual role-tool arguments/returns and explicit corrections; no hidden transcript';files=$promptInventory})
$declared=@('authors/A/LOCAL_ONLY.json','authors/B/LOCAL_ONLY_MANIFEST.json','authors/B/LOCAL_ONLY_009.json','authors/C/LOCAL_ONLY.json')
$localOnlyDeclarations=@()
foreach($name in $declared){
  $p=Join-Path $stagePath $name
  $j=Get-Content -LiteralPath $p -Raw|ConvertFrom-Json
  $items=@()
  if($null -ne $j.files){$items+=@($j.files)}
  if($null -ne $j.LOCAL_ONLY_files){$items+=@($j.LOCAL_ONLY_files)}
  if($items.Count -ne 0){throw "Nonempty LOCAL_ONLY requires exact-path review: $name"}
  $localOnlyDeclarations += [ordered]@{path=$name;bytes=(Get-Item -LiteralPath $p).Length;sha256=Sha $p;declared_files=@()}
}
Save-NewJson 'LOCAL_ONLY_INVENTORY_001.json' ([ordered]@{scope='New output files under T031 only';files=@();declarations=$localOnlyDeclarations;lead_new_local_only_files=@();public_full_bodies_saved=0;note='Empty newly-produced-file list does not authorize old corpora, hidden instructions, account/configuration data, raw private streams or credentials. Sources remain intact locally.'})
$sources=@()
$aReads=Get-Content -LiteralPath (Join-Path $stagePath 'authors/A/READ_LOG_001.json') -Raw|ConvertFrom-Json
foreach($r in $aReads){
  if($r.path.StartsWith('data/c018_topology/T031') -and $r.status -eq 'FULL'){
    $p=[IO.Path]::GetFullPath((Join-Path $workspacePath $r.path))
    if(-not $p.StartsWith($workspacePrefix,[StringComparison]::OrdinalIgnoreCase)){throw 'Source escaped workspace'}
    $h=Sha $p
    if($h -ne $r.sha256){throw "Mandatory source binding changed: $($r.path)"}
    $sources += [ordered]@{path=$r.path;bytes=(Get-Item -LiteralPath $p).Length;sha256=$h;lead_semantic_scope='FULL, separately recorded in READ_SCOPE_001';hash_check='MATCHES_EARLIER_READ_BINDING'}
  }
}
$m8='inputs/c107/corpus_text/083a535a13a2be4d6a36b41c146d9ede5e465a24.txt'
$m8Path=Join-Path $workspacePath $m8
$m8Hash=Sha $m8Path
if($m8Hash -ne 'ffbc6491469fb5447a5f9bc38dd1fe83ac77fab82b9fe3ecf0705684f611b6f5'){throw 'M8 source mismatch'}
$sources += [ordered]@{path=$m8;bytes=(Get-Item -LiteralPath $m8Path).Length;sha256=$m8Hash;lead_semantic_scope='FULL e3368f; old phase REUSE only';hash_check='MATCHES_EXACT_DIRECTED_SOURCE'}
Save-NewJson 'SOURCE_BINDING_001.json' ([ordered]@{scope='Mandatory exact read sources plus directed M8; no transitive proof-audit claim';sources=$sources;other_scopes='SOURCE_SCOPE_002-004 and individual author ledgers';hash_is_not_semantic_read=$true})
Save-NewJson 'audit/METADATA_VALIDATION_001.json' ([ordered]@{utc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ');author_manifests=$authorHashes;mandatory_source_hash_mismatches=0;normal_completed_closes=3;request_counts=$counts;mathematical_verification=$false;failure_count=0})
[ordered]@{author_manifests=$authorHashes;source_bindings=$sources.Count;request_counts=$counts;roles_complete_closed=3;local_only_files=0;failure_count=0}|ConvertTo-Json -Depth 8

