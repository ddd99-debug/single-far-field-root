$ErrorActionPreference='Stop'
$outDir=Join-Path (Get-Location) 'results/c018_topology/T036/authors/C'
$followPaths=@('results/c018_topology/T036/prompt_lineage/ROOT_STEER_001.md','results/c018_topology/T036/authors/A/HIDDEN_CUP_REFINEMENT_003.md','results/c018_topology/T036/authors/A/HIDDEN_CUP_OBJECT_002.md')
$reads=foreach($p in $followPaths){$i=Get-Item -LiteralPath $p;[ordered]@{path=$p;bytes=$i.Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLowerInvariant();read_scope='FULL';use='Author bounded followup, no verdict as premise'}}
[ordered]@{at=[DateTime]::UtcNow.ToString('o');reads=$reads;own_source_mutations='NONE';new_roles='NONE';unavailable_path_attempt='authors/A/A003_BURIED_SPHERICAL_SWITCH.md was an incorrect guessed filename; read failed; actual files then located and read';latest_summary='FOLLOWUP_AND_FINAL_BOUNDARY.md'}|ConvertTo-Json -Depth 6|Set-Content -LiteralPath (Join-Path $outDir 'FOLLOWUP_READ_SCOPE.json') -Encoding utf8
$events=@(
  @{event='Initial own task/object/baseline reads';scope='FULL';model_request='gpt-6-astra/ultra';backend='UNKNOWN'},
  @{event='First nonautomatic seam and one-survivor equations saved';path='FIRST_NONAUTOMATIC.md'},
  @{event='Bounded-cell row and trace-only seam corrections';path='C002_ACTUAL_AVAILABILITY_HANDOFF.md';old_record_preserved=$true},
  @{event='Concrete hidden edge and full first-crossing calibration';paths=@('C003_CONCRETE_HIDDEN_COMPONENT_TEST.md','C004_NO_FLUID_ENTRY.md');classification='OLD_METHOD_APPLICATION'},
  @{event='Targeted full lineage hashes checked';path='READ_SCOPE.json';all_ten_hashes_equal=$true;duplicate_appendices_equal=$true},
  @{event='Whole material and partial cut/paste scope assessment';path='C005_WHOLE_MATERIAL_AND_LINEAGE.md'},
  @{event='One bounded followup performed in same author context';paths=@('C006_A003_TRUE_SIDE_COUNTERTEST.md','C007_MULTIPLE_SURVIVOR_TEST.md');classification='OLD_APPLICATION';new_roles=0},
  @{event='Returned at researched boundary';first_open_arrow='Actual full source-normal dependence plus lawful different complete target';owned_pending_requests=@();descendants=@();verification='NOT_SUBMITTED'}
)
foreach($e in $events){($e|ConvertTo-Json -Compress -Depth 6)|Add-Content -LiteralPath (Join-Path $outDir 'EVENTS.jsonl') -Encoding utf8}
$needed=@('RESULT.md','STATEMENT.md','PROOF.md','GEOMETRY_AND_TOPOLOGY.md','ORIGINAL_PLANE_MATCHING.md','ATTEMPTS_AND_FAILURES.md','DEPENDENCY_SCOPE.md','RESUME.md','PAUSE.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','READ_SCOPE.json','FOLLOWUP_READ_SCOPE.json','FOLLOWUP_AND_FINAL_BOUNDARY.md')
foreach($name in $needed){if(-not(Test-Path -LiteralPath (Join-Path $outDir $name))){throw "Missing output $name"}}
Get-Content -Raw (Join-Path $outDir 'STATE_DELTA.json')|ConvertFrom-Json|Out-Null
Get-Content -Raw (Join-Path $outDir 'ROLE_REGISTRY.json')|ConvertFrom-Json|Out-Null
Get-Content -Raw (Join-Path $outDir 'READ_SCOPE.json')|ConvertFrom-Json|Out-Null
$files=@(Get-ChildItem -LiteralPath $outDir -File |Where-Object {$_.Name -ne 'CHECKSUMS.sha256' -and $_.Name -ne 'CLOSEOUT_CHECK.json'}|Sort-Object Name)
$sums=foreach($f in $files){(Get-FileHash -Algorithm SHA256 -LiteralPath $f.FullName).Hash.ToLowerInvariant()+'  '+$f.Name}
$sums|Set-Content -LiteralPath (Join-Path $outDir 'CHECKSUMS.sha256') -Encoding ascii
$check=[ordered]@{at=[DateTime]::UtcNow.ToString('o');required_outputs_present=$true;json_parse_pass=$true;bound_files=$files.Count;proof_bytes=(Get-Item -LiteralPath (Join-Path $outDir 'PROOF.md')).Length;verdict='CHECKPOINT';verification='NOT_SUBMITTED';new_main_coverage=$false;owned_pending_requests=@();owned_descendants=@();all_other_runtime='UNKNOWN';note='CHECKSUMS binds every payload except itself and this closeout check. This check is added to CHECKSUMS immediately after saving.'}
$check|ConvertTo-Json -Depth 6|Set-Content -LiteralPath (Join-Path $outDir 'CLOSEOUT_CHECK.json') -Encoding utf8
((Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $outDir 'CLOSEOUT_CHECK.json')).Hash.ToLowerInvariant()+'  CLOSEOUT_CHECK.json')|Add-Content -LiteralPath (Join-Path $outDir 'CHECKSUMS.sha256') -Encoding ascii
$check|ConvertTo-Json -Depth 6
