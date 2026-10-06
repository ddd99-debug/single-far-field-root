$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$stage=[IO.Path]::GetFullPath((Join-Path $base 'results/c018_topology/T024'))
$prefix=$stage+[IO.Path]::DirectorySeparatorChar
function SaveNew([string]$relative,[string]$text) {
  $p=[IO.Path]::GetFullPath((Join-Path $stage $relative))
  if(-not $p.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)){throw 'Output escape'}
  if(Test-Path -LiteralPath $p){throw "Immutable output exists: $relative"}
  [IO.File]::WriteAllText($p,$text,[Text.UTF8Encoding]::new($false))
}
function Hash([string]$p) {(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
$manifest=Get-Content -Raw -LiteralPath (Join-Path $base 'INPUT_MANIFEST_C119.json')|ConvertFrom-Json
$inputRows=@(foreach($e in $manifest.entries){
 $p=[IO.Path]::GetFullPath((Join-Path $base $e.staged_path))
 if(-not $p.StartsWith($base+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Input escape'}
 $sha=Hash $p;$len=(Get-Item -LiteralPath $p).Length
 [ordered]@{path=$e.staged_path;sha256=$sha;bytes=$len;match=($sha -eq $e.sha256 -and $len -eq $e.bytes)}
})
if(@($inputRows|Where-Object {-not $_.match}).Count){throw 'Frozen input mismatch'}
SaveNew 'records/FINAL_INPUT_CHECK.json' ([ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');scope='Mechanical bytes only, not semantic audit';count=$inputRows.Count;matches=$inputRows.Count;manifest_sha256=(Hash (Join-Path $base 'INPUT_MANIFEST_C119.json'));rows=$inputRows}|ConvertTo-Json -Depth 5)
$authorRows=@(foreach($role in @('A','B','C')){
 $dir=Join-Path $stage "authors/$role"
 foreach($line in (Get-Content -LiteralPath (Join-Path $dir 'CHECKSUMS.sha256'))){
  if(-not $line.Trim()){continue}
  if($line -notmatch '^([0-9a-fA-F]{64})\s+(.+)$'){throw 'Bad author checksum syntax'}
  $expected=$Matches[1].ToLowerInvariant();$relative=$Matches[2]
  $p=[IO.Path]::GetFullPath((Join-Path $dir $relative))
  if(-not $p.StartsWith($dir+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Author path escape'}
  $sha=Hash $p
  [ordered]@{role=$role;path=$relative;sha256=$sha;match=($sha -eq $expected)}
 }
})
if(@($authorRows|Where-Object {-not $_.match}).Count){throw 'Author checksum mismatch'}
SaveNew 'records/AUTHOR_CHECKSUM_READBACK.json' ([ordered]@{scope='Mechanical checksum verification';rows=$authorRows}|ConvertTo-Json -Depth 5)
$requests=@(foreach($file in (Get-ChildItem -LiteralPath (Join-Path $stage 'prompt_lineage') -Filter '*args.json' -File|Sort-Object Name)){
 $retName=$file.Name -replace '(?i)_args.json$','_return.json'
 $retPath=Join-Path $file.DirectoryName $retName
 if(-not (Test-Path -LiteralPath $retPath)){throw "No actual return: $($file.Name)"}
 $a=Get-Content -Raw -LiteralPath $file.FullName|ConvertFrom-Json
 $rr=Get-Content -Raw -LiteralPath $retPath|ConvertFrom-Json
 $kind=if($file.Name -like 'spawn_*'){'spawn_agent'}elseif($file.Name -like 'wait*'){'wait_agent'}elseif($file.Name -like 'close_*'){'close_agent'}else{'send_input'}
 if($kind -eq 'spawn_agent' -and ($a.model -ne 'gpt-6-astra' -or $a.reasoning_effort -ne 'ultra' -or $a.fork_context -ne $false)){throw 'Requested model/effort/fork mismatch'}
 if($kind -eq 'close_agent' -and -not $rr.previous_status.PSObject.Properties['completed']){throw 'Close did not observe completed'}
 [ordered]@{tool=$kind;arguments=('prompt_lineage/'+$file.Name);arguments_sha256=(Hash $file.FullName);return=('prompt_lineage/'+$retName);return_sha256=(Hash $retPath);target=$a.target;status='RETURNED';pre_dispatch_argument_file_and_hash_observed=$true}
})
$counts=[ordered]@{spawn=@($requests|Where-Object {$_.tool -eq 'spawn_agent'}).Count;send=@($requests|Where-Object {$_.tool -eq 'send_input'}).Count;wait=@($requests|Where-Object {$_.tool -eq 'wait_agent'}).Count;close=@($requests|Where-Object {$_.tool -eq 'close_agent'}).Count}
if($counts.spawn -ne 3 -or $counts.close -ne 3){throw 'Role lifecycle count mismatch'}
SaveNew 'REQUEST_RECORD.json' ([ordered]@{scope='Current lead-owned native role requests only; hidden global UNKNOWN';counts=$counts;owned_service_issued=0;owned_service_pending=0;reviews=0;requests=$requests}|ConvertTo-Json -Depth 7)
$source=Join-Path $base 'data/c018_topology/T024/refs/ROOT_ANALYTIC_TEST_002.md'
$dest=Join-Path $stage 'prompt_lineage/ROOT_ANALYTIC_TEST_002.md'
if(Test-Path -LiteralPath $dest){throw 'Alias exists'}
[IO.File]::WriteAllBytes($dest,[IO.File]::ReadAllBytes($source))
SaveNew 'records/ROOT_NOTE002_BINDING.json' ([ordered]@{source='data/c018_topology/T024/refs/ROOT_ANALYTIC_TEST_002.md';alias='prompt_lineage/ROOT_ANALYTIC_TEST_002.md';sha256=(Hash $source);bytes=(Get-Item -LiteralPath $source).Length;status='AUTHOR_INPUT_NOT_INDEPENDENT_REVIEW';observed_utc=[DateTime]::UtcNow.ToString('o')}|ConvertTo-Json)
$required=@('ACTUAL_OBJECT_AND_SPACES.md','JOINT_FIELD_TRANSPORT_AND_FORCING.md','STRONG_RESPONSE_AND_FULL_TAIL.md','NONLINEAR_AND_GEOMETRY_BUDGET.md','NEAREST_PRIORS_AND_FAILURE_BOUNDARY.md','RESULT.md','RESUME.md','PAUSE.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','REQUEST_RECORD.json','COMPUTATION_ACCOUNT.md')
foreach($f in $required){if(-not(Test-Path -LiteralPath (Join-Path $stage $f))){throw "Missing required output $f"}}
$jsonCount=0
foreach($f in (Get-ChildItem -LiteralPath $stage -Recurse -File -Filter '*.json')){ $null=Get-Content -Raw -LiteralPath $f.FullName|ConvertFrom-Json;$jsonCount++ }
$summary=[ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');passed=$true;frozen_inputs=$inputRows.Count;input_matches=$inputRows.Count;author_checksums=$authorRows.Count;author_checksum_matches=$authorRows.Count;request_counts=$counts;json_parsed=$jsonCount;required_outputs=$required.Count;owned_children_completed_and_close_returned=3;owned_requests_pending=0;verification='NOT_SUBMITTED';reviews='NOT_DISPATCHED';mathematical_status='AUTHOR_RESEARCH_CHECKPOINT';backend_global_queues='UNKNOWN';goal_status='NOT_QUERIED_BY_MATH_ROLE'}
SaveNew 'records/FINAL_INTEGRITY_CHECK.json' ($summary|ConvertTo-Json -Depth 5)
$summary|ConvertTo-Json -Depth 5
