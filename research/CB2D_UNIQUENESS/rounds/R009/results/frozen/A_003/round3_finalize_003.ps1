$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$out=Join-Path $root 'results/R009_A'
$encoding=[System.Text.UTF8Encoding]::new($false)
function PathInWorkspace([string]$rel){
  $p=[System.IO.Path]::GetFullPath((Join-Path $root $rel))
  if(-not $p.StartsWith($root+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Outside workspace'}
  return $p
}
function Sha([string]$rel){return (Get-FileHash -LiteralPath (PathInWorkspace $rel) -Algorithm SHA256).Hash.ToLowerInvariant()}
function WriteNew([string]$name,[string]$text){
  if([System.IO.Path]::GetFileName($name) -ne $name){throw 'Invalid output name'}
  $b=$encoding.GetBytes($text)
  $stream=[System.IO.File]::Open((Join-Path $out $name),[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
  try{$stream.Write($b,0,$b.Length)}finally{$stream.Dispose()}
}
function WriteJson([string]$name,$obj){WriteNew $name ($obj|ConvertTo-Json -Depth 40)}
$stamp=[DateTimeOffset]::UtcNow.ToString('o')
$old=Get-Content -LiteralPath (PathInWorkspace 'results/R009_A/READ_LEDGER_002.json') -Raw | ConvertFrom-Json
$reuse=@();$bad=@()
foreach($e in $old.records){
  $actual=Sha $e.path
  if($actual -ne $e.sha256){$bad+=$e.path}
  $reuse+=[ordered]@{path=$e.path;sha256=$actual;action_003='HASH_CHECKED_PRIOR_SAME_CONTEXT_SCOPE_REUSE';new_full_read_claimed=$false;hash_matches_prior=($actual -eq $e.sha256);prior_ledger='results/R009_A/READ_LEDGER_002.json';prior_scope_record=$e}
}
if($bad.Count -gt 0){throw 'Prior read source changed'}
$priorOutputChecks=@()
foreach($manifest in @('CHECKSUMS.sha256','CHECKSUMS_002.sha256')){
  foreach($line in (Get-Content -LiteralPath (Join-Path $out $manifest))){
    if($line -match '^([0-9a-f]{64})  (.+)$'){
      $expected=$Matches[1];$name=$Matches[2];$actual=Sha ('results/R009_A/'+$name)
      $priorOutputChecks+=[ordered]@{manifest=$manifest;file=$name;expected_sha256=$expected;actual_sha256=$actual;unchanged=($expected -eq $actual)}
    }
  }
}
if(@($priorOutputChecks|Where-Object {-not $_.unchanged}).Count -gt 0){throw 'Old output changed'}
$historical=Get-Content -LiteralPath (PathInWorkspace 'input/round3/HISTORICAL_BINDING.json') -Raw | ConvertFrom-Json
$expected=@{}
foreach($e in $historical){$expected[$e.path]=$e.sha256}
foreach($pair in @(@('input/round3/B_002','PERSONAL_DERIVATION_002.md'),@('input/round3/MAIN_002','ACTUAL_OVAL_COVARIANCE_002.md'))){
  $m=Get-Content -LiteralPath (PathInWorkspace ($pair[0]+'/FROZEN_MANIFEST.json')) -Raw | ConvertFrom-Json
  $row=$m.files|Where-Object path -eq $pair[1]
  $expected[$pair[0]+'/'+$pair[1]]=$row.sha256
}
$expected['input/round3/C_REVIEW_002/FIRST_REPORT_002.md']='e77cc1cef833aa4a5dad73699836981c00434b4648115dc7eff5c8d6ec6d4095'
$newReads=@(
  @('input/round3/INTERFACE_CANDIDATE_003.md','FULL_NEW_READ','Unverified candidate, independently checked in A003'),
  @('input/round3/COORDINATOR_SOURCE_SCREEN_002.md','FULL_INDEX_READ','Old failure index only, not authority'),
  @('input/round3/HISTORICAL_BINDING.json','FULL_METADATA_READ','Exact fixed-baseline byte bindings, external source paths not followed'),
  @('input/round3/B_002/PERSONAL_DERIVATION_002.md','FULL_NEW_PROOF_READ','All sections, actual reflection/reference and complete source-scope limitations'),
  @('input/round3/B_002/FROZEN_MANIFEST.json','FULL_METADATA_READ','Frozen selected proof binding; source path remains metadata'),
  @('input/round3/MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md','FULL_NEW_PROOF_READ','Fixed-k actual single-source moment proof and D author scope; not an exclusion premise'),
  @('input/round3/MAIN_002/FROZEN_MANIFEST.json','FULL_METADATA_READ','Frozen selected proof binding'),
  @('input/round3/historical/MIXED_ACTION_FULL_SOURCE_001.md','FULL_NEW_PROOF_READ','Old complete quadratic source action, finite-path Fubini and automatic variation; not claimed new'),
  @('input/round3/historical/C_MIXED_ACTION_CHECK_004.md','FULL_NEW_SCOPE_PROOF_READ','Old author cross-check only, not full-target independent acceptance'),
  @('input/round3/historical/M_CURVED_REFLECTION_DEFECT_003.md','FULL_NEW_PROOF_READ','Old chain-rule/forced reflection diagnostic, not main A003 deliverable'),
  @('input/round3/historical/M_FAILED_PHYSICAL_JET_TRANSFER_004.md','FULL_NEW_PROOF_READ','Abstract characteristic-face countertest, explicitly not original physical instance'),
  @('input/round3/C_REVIEW_002/FIRST_REPORT_002.md','FULL_NEW_SCOPED_REPORT_READ','Only frozen A001 D local audit and exact restrictions'),
  @('input/round3/C_REVIEW_002/FIRST_REPORT_SCOPE_NOTE_002.md','FULL_NEW_SCOPE_NOTE_READ','Reviewer if-and-only-if wording corrected to sufficient condition; C9 not adopted')
)
$newRecords=@()
foreach($n in $newReads){
  $p=$n[0];$h=Sha $p;$exp=$null;$match=$null
  if($expected.ContainsKey($p)){$exp=$expected[$p];$match=($exp -eq $h);if(-not $match){throw ('New binding mismatch '+$p)}}
  $newRecords+=[ordered]@{path=$p;sha256=$h;bytes=(Get-Item -LiteralPath (PathInWorkspace $p)).Length;read_mode=$n[1];coverage='Complete displayed text; no omitted/truncated bearing body';purpose=$n[2];expected_sha256=$exp;binding_matches=$match}
}
$special=@(
  [ordered]@{path='results/R009_A/PERSONAL_DERIVATION_002.md';sha256=(Sha 'results/R009_A/PERSONAL_DERIVATION_002.md');read_mode='SAME_CONTEXT_FULL_AUTHOR_PROOF_REUSE';expected_sha256='ff66505a4bb1db22d7f806fb8f9a498123b631a667e17cbdf34595b08b10f253';purpose='A002 complete local Cauchy correction, full-source and unpaid endpoint scope';new_full_read_claimed=$false},
  [ordered]@{path='input/round3/B_002/PERSONAL_DERIVATION_001.md';sha256=(Sha 'input/round3/B_002/PERSONAL_DERIVATION_001.md');read_mode='IDENTICAL_ALIAS_OF_PRIOR_SAME_CONTEXT_FULL_READ';expected_sha256='f0f946691c356baeae926cb3a559457c2e04a8aeeffb60f5257df5e0c7564fe8';original_read_path='input/round2/B_001/PERSONAL_DERIVATION_001.md';purpose='Exact B001 actual paths, not a fresh full read';new_full_read_claimed=$false}
)
foreach($e in $special){if($e.sha256 -ne $e.expected_sha256){throw 'Same-context proof mismatch'}}
$ledger=[ordered]@{created_utc=$stamp;role='A';subround='003';activation_id='CB2D-R009-20261019T044601Z-54288054';workspace_root=$root;all_reads_within_cwd=$true;prior_same_context_scope_records=$reuse;new_full_read_records=$newRecords;additional_proof_reuse=$special;prior_read_hash_mismatches=$bad;all_new_expected_bindings_matched=$true;no_result_used_as_bearing_proof=$true;C9_adopted=$false;C_report_scope='A001 only, local D audit; corrected wording note respected';actual_oval_covariance_scope='Author D diagnostic, not independently accepted source exclusion';historical_comparison='Old quadratic action/curvature/characteristic diagnostics not new claims';native_memory_success=$false;new_external_theorem_imports=@()}
WriteJson 'READ_LEDGER_003.json' $ledger
$failures=@(
  [ordered]@{id='A003_ZERO_DATA_SOURCE_CLOSURE';scope='Actual original S, actual finite-layer nondegenerate collar';completed_formula='H_delta(b,bar b)=0; Qz=-Fz; Qw=-conjugate(Fother,z)';full_source_result='Exactly original physical inner-wall Sq=p and original q Cauchy traces';failed_extra_inference='These identities do not force a new source moment or q to vanish';retained_term='det(Qz,Fw)=i Delta/(2 tau), nonzero on the assumed actual collar';proof='PERSONAL_DERIVATION_003 sections 3-4; SELF_CHECK_003 section 3'},
  [ordered]@{id='A003_REFLECTED_PLANE_TRACE';scope='Specified physical continuation branch and selected actual inner arc';completed_formula='g_alpha=P_phys+integral_delta P J(eta dw-lambda dz), with full original source formulas';failed_extra_inference='Matched endpoints and branchwise physical trace do not imply zero inner trace, all-path period cancellation or global annular H2';retained_term='Pi=closed-path integral of Xi; dXi=P[-2 kappa J-(eta(W-w)+lambda(Z-z))Jprime] dz wedge dw';proof='PERSONAL_DERIVATION_003 section 5'}
)
WriteJson 'FAILURE_RECORDS_003.json' $failures
$state=[ordered]@{
  created_utc=$stamp;terminal_verdict='CHECKPOINT';grade='D';evidence_status='AUTHOR_RESEARCH_ONLY';role='A';subround='003';RH_MODE='RETHLAS_ONLY';problem_id='cb2d/CB2D-R001-20261016';native_main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';goal='01a142a2-c65a-7932-8fcb-cc05c5f7674b';activation_id='CB2D-R009-20261019T044601Z-54288054';T0='2026-10-19T04:46:01.745453+00:00';HARD_END='2026-10-19T10:46:01.745453+00:00';clock_reset=$false;requested_model='gpt-6-astra';requested_reasoning_effort='ultra';actual_backend_weight_identity='UNKNOWN';baseline='a1d964c5e2ee721773036874f0d5c653997bcc5d';task_commit='73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0';original_problem_sha256=(Sha 'data/cb2d/CB2D-R001-20261016.md');
  paid_branchwise_interfaces=@('Actual reflected endpoint sigma(s), using separate local w and z sections','Prefix-by-prefix analytic germ gluing along physical z(alpha) in G_-','Equality to original physical U, without assuming the target is in S','Finite actual collar endpoint limits and full-source finite-path Fubini','Original inner zero trace and q trace with both moving half terms','Path-labelled physical inner value for the original-plane Cauchy reflection');
  completed_source_calculations=@('Full E/Ec/J/log source substitution reduces zero-data relation to original Sq=p','Qz=-Fz and Qw=-conjugate(Fother,z), with actual END/integer/remote-arc histories','Tangential half terms cancel and normal half terms add to q','det(Qz,Fw)=i Delta/(2 tau) is nonzero on the assumed collar','Reflected inner-trace source formulas differ by exactly 2H_delta=0','Ordinary plane form entire closed; reflected difference form nonclosed with explicit path periods');
  unpaid=@('Global physical annular coverage of reflected-plane continuation','All relevant path periods vanish or have an adequate controlled value','Single-valued H2 reflected function on the full annulus','Inner reflected trace is zero or produces a new incompatible original-source relation');
  first_open_arrow='Original fixed unit plane, both full actual wall sources and same-S reflected endpoint association impose a new incompatible restriction on the computed actual inner reflected trace and path periods, excluding the actual finite-layer Delta-nonzero collar';
  next_executable_calculation='Construct actual comparison paths for g_alpha, compute the explicit period Pi and its q_- pairing, and pay coverage before whole-wall integration; merely reobtaining integral g*bar(q_-)=-conjugate(F(d)) is not exclusion.';
  physical_objects_preserved=@('fixed k,d,unit p and physical companion','both complete actual wall densities','full E/Ec/J/log regular source remainders','actual integer, END, source arcs and reflected references','all resonant modes','hidden fluid distinction','original S and original angular mu');
  old_scope_preserved=@('R005 C original limited same-source/S/mu conclusion','R008 finite-base R does not imply proper/global finite branch count','P_hist zero only on whole open interval','Conditional original mu positive lower bound unchanged','C review only A001 D scope, C9 not independently reviewed or adopted');
  case_status=[ordered]@{T=$false;S=$false;I=$false;D=$true;actual_classes_excluded=@();M='UNPROVED';general_N2='UNPROVED';X2='NOT_COVERED';original_CB2D='UNPROVED';Delta_nonzero_finite='NOT_EXCLUDED';Delta_zero_nonregular='NO_NEW_RESULT';corners='NO_NEW_EXCLUSION';infinity='NO_NEW_EXCLUSION';original_mu_changed=$false};
  operations=[ordered]@{new_outputs_only='results/R009_A/*003*';old_001_002_checksum_entries_unchanged=$priorOutputChecks.Count;models_or_subagents_started=$false;verifier_called=$false;Goal_Git_services_permissions_modified=$false;native_memory_init_search_retried=$false;old_R008_record_repaired=$false;native_persistence_success=$false;whole_problem_blueprint=$false;Rethlas_Lean_certification=$false;round_ended=$false;automatic_next_subround=$false}
}
WriteJson 'STATE_DELTA_003.json' $state
$required=@('PERSONAL_DERIVATION_003.md','RESULT_003.md','READ_LEDGER_003.json','STATE_DELTA_003.json','DEPENDENCY_GRAPH_003.mmd')
foreach($name in $required){if(-not (Test-Path -LiteralPath (Join-Path $out $name))){throw 'Missing required output'}}
$qa=[ordered]@{created_utc=$stamp;required_files_present=$true;required_files=$required;prior_read_records_rehashed=$reuse.Count;new_full_read_records=$newRecords.Count;special_proof_reuse_records=$special.Count;new_binding_mismatches=0;prior_output_checks=$priorOutputChecks;prior_output_mismatches=0;mathematical_claim_checks='Direct manuscript derivation and author self-check; no numerical or formal certification';physical_numeric_claims=$false;independent_audit=$false;FIRST_REPORT_created=$false;reason='Author role A, not a fresh audit role';new_native_attempts=0;checksum_self_excluded=$true}
WriteJson 'ARTIFACT_QA_003.json' $qa
$files=@('WORKLOG_003.md','PERSONAL_DERIVATION_003.md','SELF_CHECK_003.md','RESULT_003.md','DEPENDENCY_GRAPH_003.mmd','round3_finalize_003.ps1','READ_LEDGER_003.json','FAILURE_RECORDS_003.json','STATE_DELTA_003.json','ARTIFACT_QA_003.json')
$lines=@();foreach($name in ($files|Sort-Object)){$lines+=((Sha ('results/R009_A/'+$name))+'  '+$name)}
WriteNew 'CHECKSUMS_003.sha256' (($lines -join "`n")+"`n")
[ordered]@{terminal_verdict='CHECKPOINT';grade='D';prior_read_hash_checks=$reuse.Count;new_full_read_records=$newRecords.Count;old_outputs_unchanged=$priorOutputChecks.Count;new_checksum_entries=$files.Count;native_attempts=0}|ConvertTo-Json
