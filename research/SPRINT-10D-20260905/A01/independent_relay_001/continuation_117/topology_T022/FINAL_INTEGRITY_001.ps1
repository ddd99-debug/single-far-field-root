$ErrorActionPreference='Stop'
$taskWorkspace=[IO.Path]::GetFullPath((Get-Location).Path)
$taskStage=Join-Path $taskWorkspace 'results/c018_topology/T022'
$utf8=[Text.UTF8Encoding]::new($false)
function Write-NewJson($name,$obj){
  $target=Join-Path $taskStage $name
  if(Test-Path -LiteralPath $target){throw "Preserve existing file: $name"}
  [IO.File]::WriteAllText($target,($obj|ConvertTo-Json -Depth 16),$utf8)
}
function Rel($p){$p.Substring($taskWorkspace.Length+1).Replace('\','/')}
$manifest=Get-Content -Raw -LiteralPath (Join-Path $taskWorkspace 'INPUT_MANIFEST_C117.json')|ConvertFrom-Json
$initial=Get-Content -Raw -LiteralPath (Join-Path $taskStage 'INPUT_HASH_CHECK.json')|ConvertFrom-Json
$mismatches=@()
foreach($e in $manifest.entries){
  $p=[IO.Path]::GetFullPath((Join-Path $taskWorkspace $e.staged_path))
  if(-not $p.StartsWith($taskWorkspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Input outside workspace'}
  $h=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
  if($h -ne $e.sha256 -or (Get-Item -LiteralPath $p).Length -ne $e.bytes){$mismatches+=$e.staged_path}
}
if($mismatches.Count){throw 'Frozen input mismatch'}
$authorChecks=@()
foreach($f in Get-ChildItem -LiteralPath (Join-Path $taskStage 'authors') -Recurse -Filter CHECKSUMS.sha256){
  $count=0
  foreach($line in Get-Content -LiteralPath $f.FullName){
    if(-not $line.Trim()){continue}
    if($line -notmatch '^([a-fA-F0-9]{64})\s+(.+)$'){throw 'Bad author checksum line'}
    $expected=$Matches[1].ToLowerInvariant();$name=$Matches[2].TrimStart('*')
    $p=[IO.Path]::GetFullPath((Join-Path $f.DirectoryName $name))
    if(-not $p.StartsWith($taskStage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Author checksum path outside stage'}
    if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected){throw "Author checksum mismatch: $p"}
    $count++
  }
  $authorChecks+=[ordered]@{path=(Rel $f.FullName);entries=$count;matches=$true}
}
$lineage=Join-Path $taskStage 'prompt_lineage'
$spawns=@(Get-ChildItem -LiteralPath $lineage -Filter '*SPAWN*_ARGS.json')
foreach($s in $spawns){$a=Get-Content -Raw -LiteralPath $s.FullName|ConvertFrom-Json;if($a.model -ne 'gpt-6-astra' -or $a.reasoning_effort -ne 'ultra' -or $a.fork_context -ne $false){throw 'Role request contract mismatch'}}
$closes=@(Get-ChildItem -LiteralPath $lineage -Filter '*CLOSE*_RETURN.json')
if($closes.Count -ne 3){throw 'Expected three actual close returns'}
foreach($c in $closes){$a=Get-Content -Raw -LiteralPath $c.FullName|ConvertFrom-Json;if(-not $a.previous_status.completed){throw 'Close did not observe completed final'}}
$requests=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');author_spawns=$spawns.Count;author_spawn_returns=@(Get-ChildItem -LiteralPath $lineage -Filter '*SPAWN*_RETURN.json').Count;send_calls=@(Get-ChildItem -LiteralPath $lineage -Filter '*SEND*_ARGS.json').Count;send_returns=@(Get-ChildItem -LiteralPath $lineage -Filter '*SEND*_RETURN.json').Count;wait_calls=@(Get-ChildItem -LiteralPath $lineage -Filter '*WAIT*_ARGS.json').Count;wait_returns=@(Get-ChildItem -LiteralPath $lineage -Filter '*WAIT*_RETURN.json').Count;close_calls=@(Get-ChildItem -LiteralPath $lineage -Filter '*CLOSE*_ARGS.json').Count;close_returns=$closes.Count;owned_pending=0;reviewer_spawns=0;verification_service_issued=0;verification_service_returned=0;verification_service_pending=0;verification_status='NOT_SUBMITTED';native_memory_calls=0;memory_status='AUTHORIZED_LOCAL_APPEND_ONLY_NOT_MCP_INITIALIZED';hidden_backend='UNKNOWN';hidden_global_queue='UNKNOWN';legacy34478='UNKNOWN_UNPROBED';goal_api_calls=0;goal_status='ROOT_OWNED_NOT_ATTESTED';scope='Counts from exact current role argument/return artifacts, not inferred hidden backend model requests'}
Write-NewJson 'REQUEST_RECORD.json' $requests
$aliasDir=Join-Path $taskStage 'math_evidence'
New-Item -ItemType Directory -Path $aliasDir -Force|Out-Null
$src=Join-Path $taskStage 'authors/A/002B_FIXED_RATIONAL_CHECK_RESULT.json'
$dst=Join-Path $aliasDir 'A002B_FIXED_RATIONAL_CHECK_RESULT.txt'
if(Test-Path -LiteralPath $dst){throw 'Preserve mathematical alias'}
[IO.File]::WriteAllBytes($dst,[IO.File]::ReadAllBytes($src))
$sourceHash=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant()
$aliasHash=(Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToLowerInvariant()
if($sourceHash -ne $aliasHash){throw 'Mathematical alias not exact'}
Write-NewJson 'math_evidence/ALIAS_BINDING.json' ([ordered]@{source=(Rel $src);alias=(Rel $dst);source_sha256=$sourceHash;alias_sha256=$aliasHash;byte_exact=$true;scope='Twelve fixed author rational scalar comparisons only; not an all-mode physical certificate';reproduction_source='authors/A/002B_FIXED_RATIONAL_CHECK.js';original_failure_source='authors/A/002_FIXED_RATIONAL_CHECK.py';prior_failure_record='authors/A/004_SHORT_SEED_DIAGNOSTIC_AND_TOOL_RECORD.md';replayed_by_lead=$false;private_model_stream=$false})
$report=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');frozen_input_entries=@($manifest.entries).Count;initial_input_entries=$initial.count;input_mismatches=$mismatches;author_checksum_checks=$authorChecks;role_model_effort_and_fork_checked=$true;actual_completed_close_returns=3;owned_pending=0;mathematical_acceptance=$false;scope='Administrative byte/integrity check only'}
Write-NewJson 'FINAL_INTEGRITY_REPORT.json' $report
$memoryRoot=Join-Path $taskWorkspace 'memory/c018_topology/T022'
$memoryEntries=@(Get-ChildItem -LiteralPath $memoryRoot -Recurse -File|Sort-Object FullName|ForEach-Object{[ordered]@{path=(Rel $_.FullName);bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}})
Write-NewJson 'MEMORY_BINDING.json' ([ordered]@{scope='Current authorized append-only local problem artifacts, not MCP initialization or private thought transcripts';entries=$memoryEntries})
$logPath=Join-Path $taskStage 'FINAL_INTEGRITY_RUN.txt'
if(Test-Path -LiteralPath $logPath){throw 'Preserve integrity run output'}
$log=[ordered]@{utc=$report.utc;inputs_checked=$report.frozen_input_entries;input_mismatches=0;author_checksum_entries=($authorChecks|Measure-Object entries -Sum).Sum;author_closes=3;current_pending=0;math_alias_exact=$true;scope='Administrative checks only; no mathematical verification'}|ConvertTo-Json -Depth 5
[IO.File]::WriteAllText($logPath,$log,$utf8)
$checksumPath=Join-Path $taskStage 'CHECKSUMS.sha256'
if(Test-Path -LiteralPath $checksumPath){throw 'Preserve existing final checksum'}
$files=@(Get-ChildItem -LiteralPath $taskStage -Recurse -File|Where-Object{$_.FullName -ne $checksumPath -and $_.Name -ne 'FINAL_READY.json'})+@(Get-ChildItem -LiteralPath $memoryRoot -Recurse -File)
$lines=@($files|Sort-Object FullName|ForEach-Object{(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+(Rel $_.FullName)})
[IO.File]::WriteAllLines($checksumPath,$lines,$utf8)
$verified=0
foreach($line in Get-Content -LiteralPath $checksumPath){if($line -notmatch '^([a-f0-9]{64})\s+(.+)$'){throw 'Bad final checksum'};$h=$Matches[1];$p=Join-Path $taskWorkspace $Matches[2];if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() -ne $h){throw 'Final checksum mismatch'};$verified++}
$log
[ordered]@{checksums_verified=$verified;checksums_sha256=(Get-FileHash -LiteralPath $checksumPath -Algorithm SHA256).Hash.ToLowerInvariant();ready_marker_written=$false}|ConvertTo-Json
