$ErrorActionPreference='Stop'
$work=[IO.Path]::GetFullPath((Get-Location).Path)
$stage=[IO.Path]::GetFullPath((Join-Path $work 'results/c018_topology/T029'))
function GetT029Hash([string]$p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
function ReadT029Json([string]$p){Get-Content -LiteralPath $p -Raw|ConvertFrom-Json}
function SaveT029New([string]$rel,[object]$v){
 $p=[IO.Path]::GetFullPath((Join-Path $stage $rel))
 if(-not $p.StartsWith($stage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside stage'}
 if(Test-Path -LiteralPath $p){throw "Refusing overwrite $rel"}
 [IO.File]::WriteAllText($p,($v|ConvertTo-Json -Depth 30)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
}
function GetT029Payload([object]$v){
 if($v.PSObject.Properties['actual_return']){return $v.actual_return}
 if($v.PSObject.Properties['return']){return $v.return}
 return $v
}
$initial=ReadT029Json (Join-Path $stage 'INPUT_HASH_CHECK_001.json')
$src=@()
foreach($s in $initial.sources){
 $p=Join-Path $work $s.path;$hash=GetT029Hash $p
 if($hash -ne $s.expected){throw "Input changed $($s.path)"}
 $src+=[ordered]@{path=$s.path;sha256=$hash;bytes=(Get-Item -LiteralPath $p).Length;semantic_read='FULL per actual saved read scopes';truth_inferred=$false}
}
$task=Join-Path $work 'data/c018_topology/T029.refs/TASK.md'
if((GetT029Hash $task)-ne$initial.task_sha256){throw 'Task changed'}
$roles=@()
foreach($name in @('A','B','C')){
 $args=ReadT029Json (Join-Path $stage "prompt_lineage/$($name)_spawn_args.json")
 $sp=GetT029Payload (ReadT029Json (Join-Path $stage "prompt_lineage/$($name)_spawn_return.json"))
 $clpath=Join-Path $stage "prompt_lineage/$($name)_close01_return.json"
 $cl=GetT029Payload (ReadT029Json $clpath)
 if(-not $cl.previous_status.PSObject.Properties['completed']){throw "Not completed before close: $name"}
 if($args.model-ne'gpt-6-astra'-or$args.reasoning_effort-ne'max'-or$args.fork_context-ne$false){throw 'Role contract mismatch'}
 $roles+=[ordered]@{role=$name;kind='AUTHOR';uuid=$sp.agent_id;nickname=$sp.nickname;model_requested=$args.model;effort_requested=$args.reasoning_effort;fork_context=$false;backend='UNKNOWN';descendants=0;status='CLOSED_AFTER_ACTUAL_COMPLETED';close_receipt="prompt_lineage/$($name)_close01_return.json";sha256=(GetT029Hash $clpath)}
}
$requests=@()
foreach($f in (Get-ChildItem -LiteralPath (Join-Path $stage 'prompt_lineage') -File|Where-Object{$_.Name-match'^[ABC]_(spawn|steer[0-9]+|wait_final[0-9]+|close[0-9]+)_args.json$'}|Sort-Object Name)){
 $rn=$f.Name-replace'_args.json$','_return.json';$rp=Join-Path $f.DirectoryName $rn
 if(-not(Test-Path -LiteralPath $rp)){throw "Missing return $rn"}
 $kind=if($f.Name-match'_spawn_'){'spawn'}elseif($f.Name-match'_steer'){'send'}elseif($f.Name-match'_wait_'){'wait'}else{'close'}
 $ret=GetT029Payload (ReadT029Json $rp)
 $requests+=[ordered]@{kind=$kind;args="prompt_lineage/$($f.Name)";args_sha256=(GetT029Hash $f.FullName);return="prompt_lineage/$rn";return_sha256=(GetT029Hash $rp);status='RETURNED';timed_out=[bool]($ret.PSObject.Properties['timed_out']-and$ret.timed_out);submission_id=if($ret.PSObject.Properties['submission_id']){$ret.submission_id}else{$null}}
}
$counts=[ordered]@{spawn=@($requests|Where-Object kind -eq 'spawn').Count;send=@($requests|Where-Object kind -eq 'send').Count;wait=@($requests|Where-Object kind -eq 'wait').Count;close=@($requests|Where-Object kind -eq 'close').Count;issued=$requests.Count;returned=$requests.Count;pending_owned=0;timeouts=@($requests|Where-Object timed_out).Count}
if($counts.spawn-ne3-or$counts.send-ne18-or$counts.wait-ne4-or$counts.close-ne3){throw 'Unexpected visible native counts'}
SaveT029New 'ROLE_REGISTRY.json' ([ordered]@{problem_id='c018_topology/T029';same_goal_native_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';lead='EXISTING_ORIGINAL';authors=$roles;nonauthors=0;live_owned_children=0;peak_including_lead=4;goal_actions=0;goal_state='ROOT_REPORTED_PAUSED_NOT_QUERIED_BY_LEAD';main_turn='RETURNS_NORMALLY_AFTER_SAFE_SEAL';legacy34478='UNKNOWN_UNTOUCHED';hidden_backend_queue='UNKNOWN'})
SaveT029New 'REQUEST_RECORD.json' ([ordered]@{generated_utc=[DateTime]::UtcNow.ToString('o');visible_native_counts=$counts;requests=$requests;verifier=[ordered]@{status='NOT_SUBMITTED';issued=0;returned=0;pending=0};nonauthor_reviews='NOT_DISPATCHED';formalization='NOT_FORMALIZED';backend_request_count='UNKNOWN_NOT_INFERRED';known_denials_not_retried=$true;C_first_wait='TIMEOUT_NOT_COMPLETION';C_final_wait='COMPLETED_BEFORE_CLOSE'})

$pub=@()
foreach($n in @('query002_actual_return.json','primary_open001_actual_return.json','primary_open002_actual_return.json')){
 $rel="authors/A/sources/$n";$p=Join-Path $stage $rel
 $pub+=[ordered]@{path=$rel;bytes=(Get-Item -LiteralPath $p).Length;sha256=(GetT029Hash $p);scope='PUBLIC_RETRIEVAL_BODY_LOCAL_ONLY';archive=$false;read='Relevant A theorem/proof/setup FULL, whole paper PARTIAL; M no full primary read'}
}
SaveT029New 'LOCAL_ONLY_INVENTORY.json' ([ordered]@{excluded_public_bodies=$pub;first_web_raw_local_return='MISSING_NOT_RECONSTRUCTED';private_transcripts_exported=$false})
$ef=Join-Path $stage 'authors/A/sources/download_result.json';$et=Join-Path $stage 'evidence/PUBLIC_DOWNLOAD_ERROR_A001.json'
if(Test-Path -LiteralPath $et){throw 'Error alias already exists'}
[IO.File]::WriteAllBytes($et,[IO.File]::ReadAllBytes($ef))
SaveT029New 'evidence/PUBLIC_DOWNLOAD_ERROR_BINDING.json' ([ordered]@{source='authors/A/sources/download_result.json';alias='evidence/PUBLIC_DOWNLOAD_ERROR_A001.json';sha256=(GetT029Hash $ef);alias_equal=((GetT029Hash $ef)-eq(GetT029Hash $et));status='TOOL_FAILURE_NOT_MATH_REJECTION';retry=0})

$priors=@(
'results/c018_topology/T005/authors/C/NODAL_UNIQUENESS_ATTACK.md',
'inputs/c104_increment_002/C065_RESULT.md',
'inputs/c099/continuation_065/phase059/SUBMITTED_STATEMENT.md',
'inputs/c099/continuation_065/phase059/SUBMITTED_PROOF.md',
'inputs/c099/continuation_065/LITERATURE_COMPARISON.md',
'inputs/c107/corpus_text/6732cfb7aca00c08ed38d11fc765c205435104c2.txt',
'inputs/c107/corpus_text/410a80c53423ad8ed4c5d318f5c8fcfefba83ac3.txt',
'results/c018_topology/T013/lead/NEAR_COMMON_WALL_SCREEN_001.md',
'results/c018_topology/T013/authors/P2/REMOTE_NODE_FOLLOWTHROUGH_004.md',
'results/c018_topology/T013/PRIOR_COMPARISON.md'
)
$pr=@();foreach($rel in $priors){$p=Join-Path $work $rel;$pr+=[ordered]@{path=$rel;sha256=(GetT029Hash $p);bytes=(Get-Item -LiteralPath $p).Length;semantic_read='FULL';scope='Use qualified in read/claim records; wider ancestry not reaudited; no verdict premise'}}
SaveT029New 'SOURCE_BINDING_FINAL.json' ([ordered]@{task=[ordered]@{path='data/c018_topology/T029.refs/TASK.md';sha256=(GetT029Hash $task);read='FULL'};mandatory_sources=$src;targeted_prior_sources=$pr;read_records=@('evidence/READ_SCOPE_001.md','evidence/READ_SCOPE_002.md','evidence/READ_SCOPE_003.md');truth_from_hash=$false})
$checks=@()
foreach($rel in @('authors/A/CHECKSUMS.sha256','authors/B/CHECKSUMS.sha256','authors/C/CHECKSUMS.sha256','authors/C/CHECKSUMS_ADDENDUM_004.sha256')){
 $p=Join-Path $stage $rel;$dir=Split-Path -Parent $p;$n=0
 foreach($line in Get-Content -LiteralPath $p){
  if(-not$line.Trim()){continue}
  if($line-notmatch'^([0-9a-fA-F]{64})\s+(.+)$'){throw 'Bad author seal'}
  $h=$Matches[1].ToLowerInvariant();$f=[IO.Path]::GetFullPath((Join-Path $dir $Matches[2].Trim()))
  if(-not$f.StartsWith($stage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Seal outside stage'}
  if((GetT029Hash $f)-ne$h){throw "Author frozen bytes changed: $f"};$n++
 }
 $checks+=[ordered]@{manifest=$rel;entries=$n;unchanged=$true;sha256=(GetT029Hash $p)}
}
SaveT029New 'evidence/FINAL_INPUT_AND_AUTHOR_SEAL_CHECK.json' ([ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');mandatory_inputs_equal=$true;author_seals=$checks;mathematical_verdict=$false})
[ordered]@{visible_native_counts=$counts;author_seal_entries=($checks.entries|Measure-Object -Sum).Sum;mandatory_sources=$src.Count;local_only_public_files=$pub.Count;owned_closed=$roles.Count;integrity_only=$true}|ConvertTo-Json -Depth 8

