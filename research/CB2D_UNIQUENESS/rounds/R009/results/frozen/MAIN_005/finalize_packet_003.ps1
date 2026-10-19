$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$out='results/R009_MAIN'
$now=[DateTime]::UtcNow.ToString('o')
$utf8=New-Object Text.UTF8Encoding($false)
function E([string]$p,[string]$scope,[string]$use){
 $r=(Resolve-Path -LiteralPath $p).Path
 if(-not $r.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside cwd'}
 [ordered]@{path=$p;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $p).Length;scope=$scope;dependency_use=$use}
}
function Save([string]$p,[object]$v){
 if(Test-Path -LiteralPath $p){throw "Refuse overwrite $p"}
 [IO.File]::WriteAllText((Join-Path $root $p),($v|ConvertTo-Json -Depth 24),$utf8)
}
$full=@(
'AGENTS.md','input/RUN_CLOCK.json','input/PROJECT_BINDING.json','input/TASK.md','input/MATH_AND_SOURCES.md','data/cb2d/CB2D-R001-20261016.md',
'input/round3/INTERFACE_CANDIDATE_003.md','input/round3/COORDINATOR_SOURCE_SCREEN_002.md','input/round3/HISTORICAL_BINDING.json',
'input/round3/A_002/FROZEN_MANIFEST.json','input/round3/B_002/FROZEN_MANIFEST.json','input/round3/C_REVIEW_002/FROZEN_MANIFEST.json',
'input/round3/A_002/PERSONAL_DERIVATION_002.md','input/round3/A_002/SELF_CHECK_002.md','input/round3/A_002/RESULT_002.md','input/round3/A_002/DEPENDENCY_GRAPH_002.mmd',
'input/round3/B_002/PERSONAL_DERIVATION_002.md','input/round3/B_002/AUTHOR_SELF_CHECK_002.md','input/round3/B_002/WORKING_PAIRING_002.md','input/round3/B_002/RESULT_002.md','input/round3/B_002/DEPENDENCY_GRAPH_002.mmd',
'input/round3/C_REVIEW_002/FIRST_REPORT_002.md','input/round3/C_REVIEW_002/FIRST_REPORT_FREEZE_002.json','input/round3/C_REVIEW_002/FIRST_REPORT_SCOPE_NOTE_002.md','input/round3/C_REVIEW_002/PERSONAL_DERIVATION_002.md','input/round3/C_REVIEW_002/RESULT_002.md','input/round3/C_REVIEW_002/DEPENDENCY_GRAPH_002.mmd',
'input/round3/historical/MIXED_ACTION_FULL_SOURCE_001.md','input/round3/historical/C_MIXED_ACTION_CHECK_004.md','input/round3/historical/M_CURVED_REFLECTION_DEFECT_003.md','input/round3/historical/M_FAILED_PHYSICAL_JET_TRANSFER_004.md',
'results/R009_MAIN/PERSONAL_DERIVATION_002.md','results/R009_MAIN/ACTUAL_OVAL_COVARIANCE_002.md',
'data/cb2d/CB2D-R001-20261016.refs/RECOVERY/reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md',
'.agents/skills/direct-proving/SKILL.md','.agents/skills/identify-key-failures/SKILL.md'
)
$current=@(foreach($p in $full){
 $use='Exact author formula and scope; no acceptance inferred from hash.'
 if($p -like '*C_REVIEW*'){$use='A001 scoped nonauthor check; iff qualified by scope note; C9 is reviewer-author supplement only.'}
 if($p -like '*historical*'){$use='Full old proof; duplicate-route and scope comparison, not new R009 discovery.'}
 if($p -like '*FROZEN_MANIFEST*'){$use='Full metadata; every bound byte checked, not every proof read.'}
 E $p 'FULL_CURRENT_STAGE' $use
})
$prior=Get-Content "$out/READ_LEDGER_002.json" -Raw|ConvertFrom-Json
$priorUsed=@('results/R009_MAIN/PERSONAL_DERIVATION_001_v2.md',
'data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md',
'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md',
'data/cb2d/CB2D-R001-20261016.refs/R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md')
$priorUsed+=@($prior.prior_read_reuse|ForEach-Object {$_.path})
$reuse=@(foreach($p in $priorUsed|Select-Object -Unique){
 $old=@(@($prior.current_reads)+@($prior.prior_read_reuse)|Where-Object {$_.path -eq $p})[0]
 if(-not $old){throw "Missing prior evidence $p"}
 $e=E $p 'VERIFIED_PRIOR_FULL_READ_REUSE_NOT_CURRENT_FULL_READ' 'Exact prior scope only; no fresh audit of all ancestors.'
 if($e.sha256 -ne $old.sha256){throw "Changed source $p"}
 $e.prior_ledger='results/R009_MAIN/READ_LEDGER_002.json';$e.prior_scope=$old.scope
 if($p -like '*B002_SOURCE_REGULARITY_ATTACK*'){$e.current_partial_ranges='11-165 and 310-398, plus rg formula hits';$e.dependency_use='Fixed END derivative and exact local nondegenerate graph/density/two-phase physical continuation.'}
 $e
})
$meta=@(foreach($p in @('input/round3/A_002/READ_LEDGER_002.json','input/round3/B_002/READ_LEDGER_002.json','input/round3/C_REVIEW_002/READ_LEDGER_002.json')){
 E $p 'METADATA_PROPERTIES_ONLY' 'Top-level properties and hash inspected; not full ledger or referenced proofs.'
})
$checks=@()
foreach($r in @('input/round3/A_002','input/round3/B_002','input/round3/C_REVIEW_002')){
 $m=Get-Content "$r/FROZEN_MANIFEST.json" -Raw|ConvertFrom-Json
 foreach($f in $m.files){$p="$r/$($f.path)";$e=E $p 'HASH_ONLY_UNLESS_READ_ABOVE' 'Frozen identity';$e.match=($e.sha256 -eq $f.sha256 -and $e.bytes -eq $f.bytes);$checks+=$e}
}
foreach($f in (Get-Content input/round3/HISTORICAL_BINDING.json -Raw|ConvertFrom-Json)){
 $e=E $f.path 'FULL_CURRENT_STAGE' 'Historical fixed baseline';$e.match=($e.sha256 -eq $f.sha256 -and $e.bytes -eq $f.bytes);$checks+=$e
}
if(@($checks|Where-Object {-not $_.match}).Count){throw 'Input mismatch'}
$oldChecks=@()
foreach($stage in @('001','002')){
 $m=Get-Content "$out/MANIFEST_$stage.json" -Raw|ConvertFrom-Json
 foreach($f in $m.files){$p=$f.path;if(-not(Test-Path -LiteralPath $p)){$p="$out/$p"};$e=E $p 'HASH_ONLY' 'Prior output unchanged';$e.match=($e.sha256 -eq $f.sha256);$oldChecks+=$e}
}
if(@($oldChecks|Where-Object {-not $_.match}).Count){throw 'Old output mismatch'}
Save "$out/READ_LEDGER_003.json" ([ordered]@{
 recorded_utc=$now;round='R009';stage='MAIN003';current_reads=$current;prior_read_reuse=$reuse;metadata_only=$meta;
 prior_ledger_scope='READ_LEDGER_002 exposed current_reads, metadata_only and prior_read_reuse; no substitute for original proofs.';
 truncated_display_repair='Combined A-tail/B-tail/C-report output aggregate-truncated; B 276-end and self-check fully redisplayed, C reconstruction fully read separately, A RESULT redisplayed. A proof tail and C first report were visible in full blocks.';
 limits=@('No new R005 nineteen-antecedent review','No old acceptance promoted to MAIN003','No outside cwd reads','No native memory retry or write')
})
Save "$out/INPUT_AND_PRIOR_INTEGRITY_003.json" ([ordered]@{recorded_utc=$now;frozen_inputs=$checks;prior_outputs=$oldChecks;all_match=$true;hash_is_not_math_acceptance=$true})
Save "$out/STATE_DELTA_003.json" ([ordered]@{
 recorded_utc=$now;RH_MODE='RETHLAS_ONLY';RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation_id='CB2D-R009-20261019T044601Z-54288054';
 T0='2026-10-19T04:46:01.745453+00:00';HARD_END='2026-10-19T10:46:01.745453+00:00';stage='MAIN003';
 requested_model='gpt-6-astra';requested_effort='ultra';backend_weights='UNKNOWN';configuration_evidence='Current user authorization and local project binding; no server weights attestation';
 verdict='CHECKPOINT';grade='D';status='AUTHOR_RESEARCH';independent_review_of_new_proof='NOT_COVERED';
 paid=@('Finite actual dual-endpoint PDE and physical germ gluing','Both source endpoint terms recover normal data','Branchwise original-plane inner trace','Actual full-source skew-period representation');
 unpaid=@('Corrected inner trace zero','Global annulus coverage and single-valued H2','All root/history/cut/end control','Any ordinary original mu exclusion');
 first_open_arrow='Original fixed plane and two actual full-wall sources on the same S force incompatibility of explicit trace/period residuals for an actual nondegenerate mixed collar.';
 decision='Freeze this delta exclusion interface at D; retain paid local branch connection. This return does not close R009.';
 M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';CB2D='UNPROVED';R005_C='Inherited same-source/S/original-mu conditional positive Mixed only';
 native_memory_attempts=0;native_memory_success_claimed=$false;new_models=0;new_agents=0;verifier_calls=0;Goal_Git_service_operations=0;old_files_overwritten=$false
})
$proof=Get-Content "$out/PERSONAL_DERIVATION_003.md" -Raw
$qa=[ordered]@{recorded_utc=$now;display_math_open=([regex]::Matches($proof,'\\\[')).Count;display_math_close=([regex]::Matches($proof,'\\\]')).Count;control_chars=([regex]::Matches($proof,'[\x00-\x08\x0B\x0C\x0E-\x1F]')).Count;proof_checks='Analytic reconstruction in prose, not numerical or independent verification';first_script_creation_failure='JS template SyntaxError Unexpected identifier n before any file was written; corrected by using Environment.NewLine, no policy bypass or native retry.'}
if($qa.display_math_open -ne $qa.display_math_close -or $qa.control_chars){throw 'Artifact format failure'}
Save "$out/ARTIFACT_CHECK_003.json" $qa
$names=@('PERSONAL_DERIVATION_003.md','RESULT_003.md','DEPENDENCIES_003.md','DEPENDENCY_GRAPH_003.mmd','READ_LEDGER_003.json','STATE_DELTA_003.json','INPUT_AND_PRIOR_INTEGRITY_003.json','ARTIFACT_CHECK_003.json','finalize_packet_003.ps1')
$files=@(foreach($name in $names){E "$out/$name" 'OUTPUT' 'MAIN003 current artifact'})
Save "$out/MANIFEST_003.json" ([ordered]@{recorded_utc=$now;stage='MAIN003';grade='D';verdict='CHECKPOINT';files=$files;whole_round_closed=$false})
$lines=@(foreach($name in @($names)+@('MANIFEST_003.json')){((Get-FileHash -LiteralPath "$out/$name" -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$name)})
$cp="$out/CHECKSUMS_003.sha256"
if(Test-Path -LiteralPath $cp){throw 'Refuse overwrite checksum'}
[IO.File]::WriteAllText((Join-Path $root $cp),($lines -join [Environment]::NewLine)+[Environment]::NewLine,$utf8)
[ordered]@{recorded_utc=$now;frozen_files_checked=$checks.Count;prior_outputs_unchanged=$oldChecks.Count;current_full_reads=$current.Count;prior_reused=$reuse.Count;manifest_sha256=(Get-FileHash "$out/MANIFEST_003.json" -Algorithm SHA256).Hash.ToLowerInvariant();checksum_sha256=(Get-FileHash "$out/CHECKSUMS_003.sha256" -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json

