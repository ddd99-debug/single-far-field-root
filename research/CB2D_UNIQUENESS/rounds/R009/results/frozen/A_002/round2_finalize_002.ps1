$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$outDir=Join-Path $root 'results/R009_A'
$enc=[System.Text.UTF8Encoding]::new($false)
function LocalPath([string]$rel){
  $p=[System.IO.Path]::GetFullPath((Join-Path $root $rel))
  if(-not $p.StartsWith($root+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Path outside workspace'}
  return $p
}
function Hash([string]$rel){return (Get-FileHash -LiteralPath (LocalPath $rel) -Algorithm SHA256).Hash.ToLowerInvariant()}
function NewText([string]$name,[string]$body){
  if([System.IO.Path]::GetFileName($name) -ne $name){throw 'Output must be one filename'}
  $p=Join-Path $outDir $name
  $s=[System.IO.File]::Open($p,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
  $b=$enc.GetBytes($body)
  try{$s.Write($b,0,$b.Length)}finally{$s.Dispose()}
}
function NewJson([string]$name,$value){NewText $name ($value|ConvertTo-Json -Depth 30)}
$old=Get-Content -LiteralPath (LocalPath 'results/R009_A/READ_LEDGER_001.json') -Raw | ConvertFrom-Json
$reread=@('input/USER_INSTRUCTION.md','input/TASK.md','input/MATH_AND_SOURCES.md','input/PROJECT_BINDING.json','input/RUN_CLOCK.json','input/MEMORY_CONTINUITY_LIMIT.md','.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/construct-counterexamples/SKILL.md')
$records=@();$badOld=@()
foreach($e in $old.records){
  $actual=Hash $e.path
  if($actual -ne $e.sha256){$badOld+=$e.path}
  $action='HASH_VERIFIED_SCOPED_SAME_CONTEXT_REUSE'
  if($reread -contains $e.path){$action='ACTUAL_FULL_REREAD_SUBROUND_002'}
  $records+=[ordered]@{path=$e.path;sha256=$actual;bytes=(Get-Item -LiteralPath (LocalPath $e.path)).Length;action_this_subround=$action;prior_ledger='results/R009_A/READ_LEDGER_001.json';prior_read_mode=$e.read_mode;prior_covered_lines=$e.covered_lines;prior_purpose=$e.purpose;same_hash_as_prior=($actual -eq $e.sha256);prior_expected_binding=$e.expected_binding;not_an_independent_reaudit=$true}
}
if($badOld.Count -gt 0){throw 'Prior read input changed'}
$newReads=@(
  @('input/round2/MAIN_001/FROZEN_MANIFEST.json','FULL_METADATA_READ','Frozen source selection; source field is metadata only, never followed outside cwd'),
  @('input/round2/B_001/FROZEN_MANIFEST.json','FULL_METADATA_READ','Frozen source selection'),
  @('input/round2/C_001/FROZEN_MANIFEST.json','FULL_METADATA_READ','Index selection only; C proof and growth body not adopted'),
  @('input/round2/COORDINATOR_SOURCE_SCREEN_001.md','FULL_TEXT_INDEX_READ','Failure index only, not mathematical authority'),
  @('input/round2/MAIN_001/PERSONAL_DERIVATION_001_v2.md','FULL_NEW_PROOF_READ','All sections; homogeneous trace obstruction and forcing comparator'),
  @('input/round2/B_001/PERSONAL_DERIVATION_001.md','FULL_NEW_PROOF_READ','All sections; actual S path, source return and limitations'),
  @('input/round2/B_001/READ_LEDGER_001.json','FULL_METADATA_READ','Locate exact M004 and interface dependencies; not substitute for proof'),
  @('data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md','FULL_NEW_PROOF_READ','Original S/log source entrance; existing S assumed as frozen object, external references not newly certified'),
  @('data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/INTERFACE_CHECK.md','FULL_NEW_PROOF_READ','Signed-radius outer wall analyticity and physical annular conventions; no inner wall analyticity'),
  @('.agents/skills/direct-proving/SKILL.md','FULL_NEW_SKILL_READ','Direct screening applied; user prohibition supersedes native persistence and service retries'),
  @('results/R009_A/NATIVE_INTERFACE_LIMIT_001.json','FULL_REREAD_METADATA','Exact previous refusal; no retry'),
  @('results/R009_A/CHECKSUMS.sha256','FULL_REREAD_METADATA','Preserve all first-subround artifacts'),
  @('results/R009_A/READ_LEDGER_001.json','MACHINE_PARSED_FULL_AND_PARTIAL_DISPLAY','First 65 lines displayed; entire records parsed to rehash and preserve existing scopes; not a new full semantic reading'),
  @('results/R009_A/PERSONAL_DERIVATION_001.md','SAME_CONTEXT_AUTHORED_PROOF_REUSE','Previously fully authored/read; its full Phi budget not repeated as new work')
)
foreach($n in $newReads){
  $p=$n[0];$expected=$null;$match=$null
  if($p -eq 'input/round2/MAIN_001/PERSONAL_DERIVATION_001_v2.md'){$expected='9a69db98583dc87bf2c677fd6115ad1868b2f4785f07ec88f905224a5055ed3b'}
  if($p -eq 'input/round2/B_001/PERSONAL_DERIVATION_001.md'){$expected='f0f946691c356baeae926cb3a559457c2e04a8aeeffb60f5257df5e0c7564fe8'}
  if($p -eq 'data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md'){$expected='780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea'}
  $h=Hash $p;if($null -ne $expected){$match=($h -eq $expected);if(-not $match){throw 'Frozen proof hash mismatch'}}
  $records+=[ordered]@{path=$p;sha256=$h;bytes=(Get-Item -LiteralPath (LocalPath $p)).Length;read_mode=$n[1];coverage=$n[2];expected_sha256=$expected;binding_matches=$match;no_truncated_bearing_read=$true}
}
$oldArtifacts=@()
foreach($line in (Get-Content -LiteralPath (LocalPath 'results/R009_A/CHECKSUMS.sha256'))){
  if($line -match '^([0-9a-f]{64})  (.+)$'){
    $expected=$Matches[1];$name=$Matches[2];$h=Hash ('results/R009_A/'+$name)
    $oldArtifacts+=[ordered]@{file=$name;expected=$expected;actual=$h;unchanged=($expected -eq $h)}
  }
}
if(@($oldArtifacts|Where-Object {-not $_.unchanged}).Count -gt 0){throw 'First-subround artifact modified'}
$stamp=[DateTimeOffset]::UtcNow.ToString('o')
$ledger=[ordered]@{created_utc=$stamp;role='A';subround='002';activation_id='CB2D-R009-20261019T044601Z-54288054';workspace_root=$root;all_reads_within_cwd=$true;old_same_context_hash_checked=$old.records.Count;old_hash_mismatches=$badOld;records=$records;new_external_theorems_imported=@();C_growth_proof_read=$false;R005_nineteen_premises_reaudited=$false;R008_MAIN005_reused_scope='Only lines 1-220 of adjudication plus previously full ledger; not full adjudication reread';native_memory_success_claimed=$false;no_result_file_used_as_bearing_proof=$true}
NewJson 'READ_LEDGER_002.json' $ledger
$state=[ordered]@{
  created_utc=$stamp;terminal_verdict='CHECKPOINT';role='A';subround='002';RH_MODE='RETHLAS_ONLY';grade='D';evidence_status='AUTHOR_RESEARCH_ONLY';problem_id='cb2d/CB2D-R001-20261016';native_main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';goal='01a142a2-c65a-7932-8fcb-cc05c5f7674b';activation_id='CB2D-R009-20261019T044601Z-54288054';T0='2026-10-19T04:46:01.745453+00:00';HARD_END='2026-10-19T10:46:01.745453+00:00';clock_reset=$false;requested_model='gpt-6-astra';requested_reasoning_effort='ultra';actual_backend_weight_identity='UNKNOWN';baseline='a1d964c5e2ee721773036874f0d5c653997bcc5d';fixed_task_commit='73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0';original_problem_sha256=(Hash 'data/cb2d/CB2D-R001-20261016.md');
  new_author_calculations=@(
    [ordered]@{id='A002_PATH_CAUCHY';grade='D';proof='PERSONAL_DERIVATION_002.md sections 1-2';statement='Actual S Cauchy path integral is entire Helmholtz; its outer return is i B_plus/2 and its traces remain in the existing homogeneous annihilator';source_obligations_reduced=$false;first_failed_inference='Actual-component selection does not turn an entire homogeneous test into the prohibited isolated inner-arc trace'},
    [ordered]@{id='A002_PHYSICAL_REFLECTION_LIFT';grade='D';proof='PERSONAL_DERIVATION_002.md section 3';statement='Explicit V=chi[-s composed with actual outer reflection] has traces (0,p), full curvature/cutoff forcing, nonzero actual resonant projection, and a computed thin-collar compensation';source_obligations_reduced=$false;first_failed_inference='Reflection or small physical support does not make LV or its resonant projection vanish'},
    [ordered]@{id='A002_CORRECTED_CAUCHY_TRANSPORT';grade='D';proof='PERSONAL_DERIVATION_002.md section 4';statement='Exact homogeneous local correction transported along original S has mixed trace p; physical inner diagonal continuation and trace remain unpaid';source_obligations_reduced=$false;first_failed_inference='The mixed point (b,phi(b)) is not the physical point (b,bar b)'}
  );
  original_objects_preserved=@('fixed k,d and coefficient-one p','both whole actual walls and q/barq','E/Ec/J/log and regular source remainder','actual fixed END, integer and source cuts','all annular resonances','hidden fluid distinction','original S and disk angular mu');
  actual_use=[ordered]@{plane='Full-source derivative, reflected boundary p, nonzero curvature force, unit coefficient in force norm, Cauchy-reflected plane';second_wall='Complete q_plus return; both full source representations at reflected exterior points; annular projection';same_S='Actual alpha, source-log/endpoint transport, finite graph continuation to the mixed point only'};
  scope=[ordered]@{T=$false;S=$false;I=$false;D=$true;actual_arrival_classes_excluded=@();M='UNPROVED';general_N2='UNPROVED';X2='NOT_COVERED';original_CB2D='UNPROVED';original_mu_mass_removed=$false;finite_Delta_nonzero='NOT_EXCLUDED';Delta_zero_or_nonregular='NOT_EXCLUDED';corners='NO_NEW_EXCLUSION';infinity='NO_NEW_EXCLUSION'};
  first_open_arrow='Original fixed unit plane, both complete actual wall sources and original outer-to-collar S association imply incompatibility of an actual finite-layer Delta-nonzero mixed collar';
  next_executable_calculation='Evaluate the explicit fixed-plane Cauchy reflection (4.4) at the physical inner diagonal, first constructing the actual inverse-phi continuation path; retain its continuation defect and full inner trace. If only (4.8) results, stop this route.';
  inherited_scope_unchanged=@('R005 C original same-source/S/mu scope only','R008 conditional positive original mu lower bound','finite-base R bound is not proper/global finite degree','whole OPEN P_hist=0 not positive-measure zero set');
  operations=[ordered]@{native_memory_or_search_retried=$false;old_R008_memory_repair_attempted=$false;new_native_memory_success=$false;model_or_subagent_launched=$false;verifier_called=$false;Goal_Git_services_permissions_changed=$false;all_first_subround_checksums_unchanged=$true;new_math_files_only_under='results/R009_A/';whole_blueprint=$false;Rethlas_or_Lean_certification=$false;round_ended=$false;automatic_next_subround=$false}
}
NewJson 'STATE_DELTA_002.json' $state
$math=Get-Content -LiteralPath (LocalPath 'results/R009_A/MATH_CHECKS_RAW_002.json') -Raw | ConvertFrom-Json
if(-not $math.all_passed){throw 'Algebra checks failed'}
$required=@('PERSONAL_DERIVATION_002.md','RESULT_002.md','READ_LEDGER_002.json','STATE_DELTA_002.json','DEPENDENCY_GRAPH_002.mmd')
foreach($f in $required){if(-not (Test-Path -LiteralPath (Join-Path $outDir $f))){throw ('Missing '+$f)}}
$qa=[ordered]@{created_utc=$stamp;required_files=$required;required_files_present=$true;prior_artifacts=$oldArtifacts;prior_artifact_count=$oldArtifacts.Count;prior_artifact_mismatches=0;prior_read_source_hash_mismatches=0;new_read_records=$records.Count;exact_algebra_checks=$math.checks.Count;exact_algebra_checks_passed=$math.all_passed;initial_script_failure_preserved=$true;author_self_check='SELF_CHECK_002.md';independent_math_audit=$false;FIRST_REPORT_created=$false;reason='A is an author research role, not a fresh audit role';mathematical_certification=$false;checksums_self_excluded=$true;native_interfaces_not_retried=$true}
NewJson 'ARTIFACT_QA_002.json' $qa
$files=@('WORKLOG_002.md','PERSONAL_DERIVATION_002.md','RESULT_002.md','DEPENDENCY_GRAPH_002.mmd','SELF_CHECK_002.md','EXECUTION_LOG_002.json','MATH_CHECKS_RAW_002.json','round2_math_checks_002.ps1','round2_math_checks_002_v2.ps1','round2_finalize_002.ps1','READ_LEDGER_002.json','STATE_DELTA_002.json','ARTIFACT_QA_002.json')
$lines=@();foreach($f in ($files|Sort-Object)){$lines+=((Hash ('results/R009_A/'+$f))+'  '+$f)}
NewText 'CHECKSUMS_002.sha256' (($lines -join "`n")+"`n")
[ordered]@{required_files_present=$true;ledger_records=$records.Count;prior_artifacts_unchanged=$oldArtifacts.Count;exact_checks_passed=$math.checks.Count;new_checksum_entries=$files.Count;terminal_verdict='CHECKPOINT';grade='D'}|ConvertTo-Json
