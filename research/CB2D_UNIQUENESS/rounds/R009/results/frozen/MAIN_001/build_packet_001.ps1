$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$out='results/R009_MAIN'
$ref='data/cb2d/CB2D-R001-20261016.refs'
$utf8=[Text.UTF8Encoding]::new($false)
function New-Json([string]$name,$value){
 $path=Join-Path $root ($out+'/'+$name)
 if(Test-Path -LiteralPath $path){throw "Refuse overwrite: $name"}
 [IO.File]::WriteAllText($path,($value|ConvertTo-Json -Depth 35),$utf8)
}
function Evidence([string]$path){
 $absolute=[IO.Path]::GetFullPath((Join-Path $root $path))
 if(-not $absolute.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside cwd'}
 [ordered]@{path=$path;sha256=(Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $absolute).Length}
}
$now=[DateTime]::UtcNow.ToString('o')
$clock=Get-Content input/RUN_CLOCK.json -Raw|ConvertFrom-Json
if([DateTimeOffset]::UtcNow -ge [DateTimeOffset]::Parse($clock.hard_end_utc)){throw 'Hard end reached'}
$binding=Get-Content input/PROJECT_BINDING.json -Raw|ConvertFrom-Json
$catalog=Get-Content input/R008_EXACT_INPUTS.json -Raw|ConvertFrom-Json
$index=@{}
foreach($e in $catalog.files){$index[($ref+'/'+$e.path).Replace('\','/')]=$e}
function Read-Record([string]$path,[string]$scope,[string]$use){
 $e=Evidence $path
 $expected=$index[$path.Replace('\','/')]
 $match=$null
 if($null -ne $expected){$match=($e.sha256 -eq $expected.sha256 -and $e.bytes -eq $expected.bytes);if(-not $match){throw "Baseline mismatch $path"}}
 [ordered]@{path=$path;sha256=$e.sha256;bytes=$e.bytes;scope=$scope;dependency_use=$use;catalog_match=$match}
}
$fresh=@()
foreach($p in @('AGENTS.md','input/USER_INSTRUCTION.md','input/TASK.md','input/MATH_AND_SOURCES.md','input/PROJECT_BINDING.json','input/RUN_CLOCK.json','input/MEMORY_CONTINUITY_LIMIT.md','input/MANIFEST.json','input/TASK_VERIFICATION.json','input/USER_INSTRUCTION_BINDING.json','data/cb2d/CB2D-R001-20261016.md')){
 $fresh+=Read-Record $p 'FULL' 'Current authority, exact target or fixed binding; historical clocks are not current.'
}
foreach($p in @('direct-proving','search-math-results','construct-counterexamples')){
 $fresh+=Read-Record ('.agents/skills/'+$p+'/SKILL.md') 'FULL' 'Direct proof/claim stress discipline; rejected native action is not retried or bypassed.'
}
foreach($p in @('R008/REPORT.md','R008/PROOF_INVENTORY.md','R008/results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md','R008/results/frozen/MAIN_005/FINAL_CLAIM_LEDGER_005.json')){
 $fresh+=Read-Record ($ref+'/'+$p) 'FULL' 'Exact prior scopes and failed approaches; old stop decisions superseded.'
}
$fresh+=Read-Record ($ref+'/R008/results/frozen/MAIN_001/PERSONAL_DERIVATION_001_v2.md') 'FULL' 'Same-S actual collar/original-mu event and complete two-wall pairing.'
$fresh+=Read-Record ($ref+'/R008/results/frozen/MAIN_002/PERSONAL_DERIVATION_002_v2.md') 'LINES_1_180' 'Full source return/reference/layer bookkeeping and stopping alternative.'
$fresh+=Read-Record ($ref+'/R008/results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md') 'LINES_177_END' 'Infinity attack and annular slit/endpoint/reference residual, sections3-7; earlier proof not newly read.'
$fresh+=Read-Record ($ref+'/R008/results/frozen/C_001/DIRECT_N2X2_001.md') 'LINES_1_88_AND_169_246' 'Physical difference, hidden-fluid limits, phase rank, stress/pressure comparison. Not a fresh full read or independent audit.'
$fresh+=Read-Record ($ref+'/R007/results/frozen/C_002/C002_ACTUAL_SOURCE_ATTACK.md') 'FULL' 'Existing off-shell quotient and coalescence failure; no novelty claim.'
$fresh+=Read-Record ($ref+'/R008/results/frozen/R1_MU_REVIEW_RESUME_004/REVIEW_SCOPE_001.md') 'FULL' 'Exact old conditional scope, no collar existence/nullity.'
$fresh+=Read-Record ($ref+'/R008/results/frozen/R2_AUDIT_CLOSE_003/ADDENDUM_002.md') 'FULL' 'Actual interruption/closure history and unchanged old scope.'
$priorPath=$ref+'/R008/results/frozen/MAIN_005/READ_LEDGER_005.json'
$prior=Get-Content -LiteralPath $priorPath -Raw|ConvertFrom-Json
$earlierPath=$ref+'/R008/results/frozen/MAIN_005/READ_LEDGER_003.json'
$earlier=Get-Content -LiteralPath $earlierPath -Raw|ConvertFrom-Json
$firstPath=$ref+'/R008/results/frozen/MAIN_001/READ_LEDGER_001.json'
$first=Get-Content -LiteralPath $firstPath -Raw|ConvertFrom-Json
function Reuse-Record([string]$path,[string]$hash,[string]$use,$entry,[string]$ledger){
 $e=Evidence $path
 if($e.sha256 -ne $hash){throw "Prior identity mismatch $path"}
 if($null -eq $entry){throw "Missing prior read evidence $path"}
 [ordered]@{path=$path;sha256=$e.sha256;bytes=$e.bytes;scope='REUSED_PRIOR_FULL_READ_NOT_NEWLY_FULL_READ';dependency_use=$use;prior_ledger=$ledger;prior_entry=$entry}
}
$reuse=@()
foreach($s in @(
 @('R005/results/PROOF.md','b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb'),
 @('R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md','5e7e8417010cb6f5faca4fa72978c58bfc3c60fcc57dd139e4d71fb431b94514'),
 @('R008/results/frozen/R1_MU_REVIEW_RESUME_004/FIRST_REPORT_001.md','795eb6bf4ebb48d54039ac9f224fff49de314e950877e30bdb7320d7a194cdad')
)){
 $entry=@($prior.prior_complete_reuse|Where-Object {$_.sha256 -eq $s[1]})|Select-Object -First 1
 $reuse+=Reuse-Record ($ref+'/'+$s[0]) $s[1] 'Keep exact old scoped finding only; no new full-chain audit.' $entry $priorPath
}
$r2hash='464672829cf034fd94a79f8bd839808f4b84583d79036e65a0a21efa1f862029'
$entry=@($earlier.fresh_reads|Where-Object {$_.sha256 -eq $r2hash})|Select-Object -First 1
$reuse+=Reuse-Record ($ref+'/R008/results/frozen/R2_AUDIT_CLOSE_003/FIRST_REPORT_001.md') $r2hash 'Prior full read in R2_MU_REVIEW_001 packet; this closure copy is identical, no backdating.' $entry $earlierPath
foreach($s in @(
 @('R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md','8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb'),
 @('R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md','5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b')
)){
 $entry=@($first.files|Where-Object {$_.sha256 -eq $s[1]})|Select-Object -First 1
 $reuse+=Reuse-Record ($ref+'/'+$s[0]) $s[1] 'Old nondegenerate local theorem and report behind actual collar; no new scope.' $entry $firstPath
}
$problem=Evidence 'data/cb2d/CB2D-R001-20261016.md'
if($problem.sha256 -ne '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'){throw 'Original target mismatch'}
New-Json 'READ_LEDGER_001.json' ([ordered]@{
 round='R009';stage='MAIN001';recorded_utc=$now;current_reads=$fresh;prior_full_read_reuse=$reuse;
 metadata_only=@('input/R008_EXACT_INPUTS.json indexed for hashes, not a proof read','Selected matching prior-ledger entries inspected, not all historical bodies newly read');
 limits=@('Combined initial TASK display truncated; standalone USER/TASK and MATH_AND_SOURCES fully repaired.','Old sources unmodified.','No external theorem imported.','Acquisition/hash is not mathematical endorsement.');
})
New-Json 'MEMORY_INIT_REQUEST_001.json' ([ordered]@{
 recorded_after_call=$true;description='Exact visible arguments, not a presaved dispatch or a successful receipt';
 request=[ordered]@{problem_id='cb2d/CB2D-R001-20261016';meta=[ordered]@{round='R009';activation='CB2D-R009-20261019T044601Z-54288054';run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';note='Same problem continuation. Do not reset historical channels. R008 failed final append remains uncompleted and is not retried.'}}
})
New-Json 'STATE_DELTA_001.json' ([ordered]@{
 recorded_utc=$now;RH_MODE='RETHLAS_ONLY';round='R009';stage='MAIN001';run_id=$binding.RUN_ID;problem_id=$binding.problem_id;activation=$binding.activation_id;
 requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_identity='UNKNOWN';configuration_evidence='Current authorization and supplied PROJECT_BINDING; no server-weight attestation';
 T0=$clock.t0_utc;HARD_END=$clock.hard_end_utc;round_ended=$false;stage_verdict='CHECKPOINT';
 new_work_grade='D';proof_status='AUTHOR_RESEARCH_NOT_INDEPENDENTLY_REVIEWED';
 attempts=@('Actual full-wall homogeneous test localization: positive source-specific trace-distance obstruction.','Forced compact-annulus dual: full source matrix derivative G>0 with complete volume and boundary terms; positive-kernel repair tested.');
 strongest_formula='E(lambda)=(lambda-k²)G+(lambda-k²)²Gcal(lambda), Eprime(k²)=G>0; not a zero source incompatibility.';
 first_open_arrow='Original complete fixed-plane two-wall source and same-S global arrival relation exclude the finite-layer nondegenerate collar with positive original mu.';
 next_decision='Continue R009 to frozen-author confluence; test new source relations on g_c and forced w_b with all complement/cut/volume terms. Not a round freeze.';
 M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';original_CB2D='UNPROVED';T='NOT_ACHIEVED';S='NOT_ACHIEVED';I='NOT_ESTABLISHED';D='TWO_EXECUTED_METHOD_TESTS';
 native_memory_init='REJECTED_NO_SUCCESS_RECEIPT';native_memory_append='NOT_ATTEMPTED_AFTER_INIT_REJECTION';theorem_search='REJECTED_REAL_RETURN_SAVED';
 retries=0;model_changes=0;new_agents=0;whole_verifier_calls=0;goal_git_service_permission_actions=@();old_R008_failed_append='NOT_RETRIED';
})
$v1=Evidence ($out+'/PERSONAL_DERIVATION_001.md')
$v2=Evidence ($out+'/PERSONAL_DERIVATION_001_v2.md')
$body=[IO.File]::ReadAllText((Join-Path $root $v2.path))
$opens=([regex]::Matches($body,'\\\[')).Count
$closes=([regex]::Matches($body,'\\\]')).Count
if($opens -ne $closes){throw 'Display math unbalanced'}
New-Json 'ARTIFACT_CHECK_001.json' ([ordered]@{
 recorded_utc=$now;scope='Byte identity and artifact consistency, not mathematical verification';version1=$v1;version2=$v2;
 display_pairs=$opens;fresh_read_count=$fresh.Count;prior_full_reuse_count=$reuse.Count;original_problem=$problem;
 mathematical_self_checks=@('Annular signs and sigma=(Delta+k²)V retained.','Test parameter changes no original k/d/q.','Resolvent by compact distribution convolution, no complex-frequency uniqueness assumption.','Eprime positive but E at original k² zero.','All full-wall/forcing terms retained.','Companion physical phase not declared outgoing.');
 operational_errors=@('Initial attempt to submit this builder as a JavaScript raw template failed with SyntaxError: missing ) after argument list; no file written by that failed call. Repaired template encoding, not an approval retry.','A literal Windows rg path with READ_LEDGER* failed (os error123); corrected with rg --glob inside the same cwd. Neither was a proof read or permission bypass.');
})
$files=@(Get-ChildItem -LiteralPath $out -File|Where-Object {$_.Name -notin @('MANIFEST_001.json','CHECKSUMS.sha256')}|ForEach-Object {Evidence ($out+'/'+$_.Name)})
New-Json 'MANIFEST_001.json' ([ordered]@{round='R009';stage='MAIN001';created_utc=$now;activation=$binding.activation_id;authoritative_proof='PERSONAL_DERIVATION_001_v2.md';status='CHECKPOINT_AUTHOR_RESEARCH_D_NOT_ROUND_CLOSE';files=$files;old_sources_modified=$false;full_target_verified=$false;})
$checks=@($files)+@((Evidence ($out+'/MANIFEST_001.json')))
$checksumPath=Join-Path $root ($out+'/CHECKSUMS.sha256')
if(Test-Path -LiteralPath $checksumPath){throw 'Refuse checksum overwrite'}
$lf=[string][char]10
[IO.File]::WriteAllText($checksumPath,(($checks|ForEach-Object {$_.sha256+'  '+$_.path}) -join $lf)+$lf,$utf8)
[ordered]@{utc=$now;files=$files.Count;current_reads=$fresh.Count;prior_reuse=$reuse.Count;proof=$v2;manifest=(Evidence ($out+'/MANIFEST_001.json'));checksums=(Evidence ($out+'/CHECKSUMS.sha256'))}|ConvertTo-Json -Depth 7
