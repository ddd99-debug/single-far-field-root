$ErrorActionPreference='Stop'
$taskWorkspace=(Get-Location).Path
$taskStage=(Resolve-Path -LiteralPath 'results/c018_topology/T032').Path
if(-not $taskStage.StartsWith($taskWorkspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Stage outside workspace'}
$utf8=[Text.UTF8Encoding]::new($false)
function RelativeStage([string]$path){[IO.Path]::GetRelativePath($taskStage,$path).Replace('\','/')}
function Info([string]$path){
  $f=Get-Item -LiteralPath $path
  [ordered]@{path=(RelativeStage $f.FullName);bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
}
function WriteNewJson([string]$name,$obj){
  $path=Join-Path $taskStage $name
  if(Test-Path -LiteralPath $path){throw "Refuse overwrite: $name"}
  [IO.File]::WriteAllText($path,(ConvertTo-Json -InputObject $obj -Depth 30)+[Environment]::NewLine,$utf8)
}
$candidateChecks=@()
foreach($c in @('candidate001','candidate002')){
  $manifest=Get-Content -LiteralPath (Join-Path $taskStage "$c/FROZEN_BINDING.json") -Raw | ConvertFrom-Json
  foreach($entry in $manifest.files){
    $f=Get-Item -LiteralPath $entry.path
    $hash=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $ok=($hash -eq $entry.sha256 -and $f.Length -eq $entry.bytes)
    $candidateChecks += [ordered]@{candidate=$c;path=$entry.path;sha256=$hash;bytes=$f.Length;matches_frozen=$ok}
    if(-not $ok){throw "Frozen candidate mismatch: $($entry.path)"}
  }
}
$reviewChecks=@()
foreach($r in @('R1','R2')){
  foreach($checksumName in @('CHECKSUMS.sha256','ADDENDUM_001_CHECKSUMS.sha256')){
    $dir=Join-Path $taskStage "reviews/$r"
    foreach($line in (Get-Content -LiteralPath (Join-Path $dir $checksumName))){
      if([string]::IsNullOrWhiteSpace($line)){continue}
      if($line -notmatch '^([a-fA-F0-9]{64})\s+(.+)$'){throw "Malformed checksum line: $r $checksumName"}
      $expected=$Matches[1].ToLowerInvariant()
      $name=$Matches[2]
      $fi=Info (Join-Path $dir $name)
      $ok=($fi.sha256 -eq $expected)
      $reviewChecks += [ordered]@{reviewer=$r;checksum_file=$checksumName;file=$fi;matches=$ok}
      if(-not $ok){throw "Review checksum mismatch: $r $name"}
    }
  }
}
$roleIds=[ordered]@{A='01a11792-bcb1-7b20-a4e0-2b1b52574f8e';B='01a11792-c0b2-7a22-8d7b-85cd8a350ab5';C='01a11792-c48d-7d93-8b37-d783154b04a7';R1='01a117c1-d846-7a50-95ea-772fad2a5836';R2='01a117c1-dc31-7142-a62d-49bda52c95aa'}
$roles=@()
foreach($role in $roleIds.Keys){
  $spawnPath=Join-Path $taskStage "prompt_lineage/$($role)_spawn_args.json"
  $roleArgs=Get-Content -LiteralPath $spawnPath -Raw | ConvertFrom-Json
  if($roleArgs.model -ne 'gpt-6-astra' -or $roleArgs.reasoning_effort -ne 'max' -or $roleArgs.fork_context -ne $false){throw "Role settings mismatch: $role"}
  $closePath=Join-Path $taskStage "prompt_lineage/$($role)_close_return.json"
  $rec=Get-Content -LiteralPath $closePath -Raw | ConvertFrom-Json
  $ret=if($null -ne $rec.actual_return){$rec.actual_return}elseif($null -ne $rec.result){$rec.result}else{$rec.return}
  if($null -eq $ret.previous_status.completed){throw "Not completed-status closure: $role"}
  $roles += [ordered]@{role=$role;id=$roleIds[$role];kind=$(if($role -like 'R*'){'NONAUTHOR'}else{'AUTHOR'});model_request=$roleArgs.model;effort_request=$roleArgs.reasoning_effort;fork_context=$roleArgs.fork_context;backend_identity='UNKNOWN';completed_observed=$true;normally_closed=$true;actual_close_return=$ret;spawn_args=(Info $spawnPath);spawn_return=(Info (Join-Path $taskStage "prompt_lineage/$($role)_spawn_return.json"));close_args=(Info (Join-Path $taskStage "prompt_lineage/$($role)_close_args.json"));close_return=(Info $closePath)}
}
$calls=@()
foreach($arg in (Get-ChildItem -LiteralPath (Join-Path $taskStage 'prompt_lineage') -Filter '*_args.json' -File | Sort-Object Name)){
  $kind=if($arg.Name -match '_spawn_'){'spawn'}elseif($arg.Name -match '_close_'){'close'}elseif($arg.Name -match '^wait'){'wait'}else{'send_input'}
  $returnPath=Join-Path $arg.DirectoryName ($arg.Name -replace '_args.json$','_return.json')
  if(-not (Test-Path -LiteralPath $returnPath)){throw "Missing actual return for $($arg.Name)"}
  $null=Get-Content -LiteralPath $arg.FullName -Raw | ConvertFrom-Json
  $null=Get-Content -LiteralPath $returnPath -Raw | ConvertFrom-Json
  $calls += [ordered]@{kind=$kind;args=(Info $arg.FullName);actual_return=(Info $returnPath);returned=$true}
}
$counts=[ordered]@{}
foreach($kind in @('spawn','send_input','wait','close')){$counts[$kind]=@($calls | Where-Object {$_.kind -eq $kind}).Count}
if($counts.spawn -ne 5 -or $counts.send_input -ne 16 -or $counts.wait -ne 14 -or $counts.close -ne 5){throw 'Unexpected local lifecycle call counts'}
$visibleInventory=@(Get-ChildItem -LiteralPath (Join-Path $taskStage 'prompt_lineage') -File | Sort-Object Name | ForEach-Object {Info $_.FullName})
WriteNewJson 'REQUEST_RECORD.json' ([ordered]@{problem_id='c018_topology/T032';recorded_utc=[DateTime]::UtcNow.ToString('o');scope='Visible stage prompts/steers and actual native arguments/returns only; no hidden instructions, private reasoning or app transcript';calls=$calls;call_counts_issued=$counts;call_counts_returned=$counts;owned_pending=0;visible_prompt_and_receipt_inventory=$visibleInventory;backend_request_count='UNKNOWN';fresh_calls_issued=0;fresh_calls_returned=0;fresh_calls_pending=0;fresh_status='NOT_SUBMITTED'})
WriteNewJson 'ROLE_REGISTRY.json' ([ordered]@{problem_id='c018_topology/T032';observed_utc=[DateTime]::UtcNow.ToString('o');lead_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';goal_control='ROOT-reported paused; no Goal APIs used by M';finite_main_turn='Running to normal final handoff; no Goal resume or completion claimed';roles=$roles;authors_completed_closed_before_review_dispatch=$true;author_gate=(Info (Join-Path $taskStage 'prompt_lineage/AUTHOR_CLOSURE_GATE.json'));owned_live_roles=0;owned_pending_requests=0;local_native_calls=$counts;fresh='NOT_SUBMITTED';formalization='NOT_FORMALIZED';legacy34478='UNKNOWN_UNTOUCHED';global_queue='UNKNOWN';backend_identity='UNKNOWN';no_next_batch=$true})
$local=@()
foreach($f in (Get-ChildItem -LiteralPath (Join-Path $taskStage 'authors/A') -File -Recurse | Sort-Object FullName)){
  $i=Info $f.FullName;$i.reason='Honor author broad LOCAL_ONLY_AUTHOR_ARTIFACTS flag and ROOT conservative instruction';$local+=$i
}
foreach($dir in @('local_only','authors/C/LOCAL_ONLY')){
  foreach($f in (Get-ChildItem -LiteralPath (Join-Path $taskStage $dir) -File -Recurse | Sort-Object FullName)){
    $i=Info $f.FullName;$i.reason='Raw public navigation/source-body return or its companion request kept LOCAL_ONLY';$local+=$i
  }
}
foreach($name in @('reviews/R1/READ_TOOL_LOG.json','reviews/R1/ADDENDUM_001_TOOL_LOG.json')){
  $i=Info (Join-Path $taskStage $name);$i.reason='Raw proof/source-read corpus; scoped reports/read/hash summaries separately archived';$local+=$i
}
WriteNewJson 'LOCAL_ONLY_INVENTORY_001.json' ([ordered]@{recorded_utc=[DateTime]::UtcNow.ToString('o');root='results/c018_topology/T032';policy='Do not export listed originals; no deletion or content change. ROOT alone curates/private-archives';count=$local.Count;entries=$local;failed_download_files_obtained=0;full_public_papers_read='NONE; C partial section only';integrity_not_semantic_read_or_truth=$true})
WriteNewJson 'FINAL_INTEGRITY_AUDIT_002.json' ([ordered]@{recorded_utc=[DateTime]::UtcNow.ToString('o');candidate_checks=$candidateChecks;review_checksum_checks=$reviewChecks;candidate_mismatch_count=0;review_mismatch_count=0;all_owned_roles_completed_closed=$true;actual_call_counts=$counts;owned_pending=0;not_a_mathematical_verdict=$true;old_baseline_check='input_binding/BASELINE_INTEGRITY_READBACK_001.json; eleven entries unchanged at its recorded observation'})
[ordered]@{candidate_entries_checked=$candidateChecks.Count;review_entries_checked=$reviewChecks.Count;local_only_files=$local.Count;visible_receipts=$visibleInventory.Count;counts=$counts;owned_closed=$roles.Count;owned_pending=0;status='INTEGRITY_AND_LIFECYCLE_CHECKS_PASSED_NOT_A_MATH_VERDICT'} | ConvertTo-Json -Depth 5
