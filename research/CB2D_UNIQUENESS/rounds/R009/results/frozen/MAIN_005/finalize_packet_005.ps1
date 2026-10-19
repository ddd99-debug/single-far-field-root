$ErrorActionPreference='Stop'
$root=[IO.Path]::GetFullPath((Get-Location).Path)
$out='results/R009_MAIN'
$enc=[Text.UTF8Encoding]::new($false)
function Safe([string]$relative){
 $p=[IO.Path]::GetFullPath((Join-Path $root $relative))
 if(-not $p.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw "Outside cwd refused: $relative"}
 return $p
}
function Entry([string]$relative,[string]$mode,[string]$use){
 $p=Safe $relative
 [ordered]@{path=$relative;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower();bytes=(Get-Item -LiteralPath $p).Length;read_scope=$mode;dependency_use=$use}
}
function NewFile([string]$relative,[string]$value){
 $s=[IO.File]::Open((Safe $relative),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
 try{$b=$enc.GetBytes($value);$s.Write($b,0,$b.Length)}finally{$s.Dispose()}
}
function NewJson([string]$relative,$value){NewFile $relative (($value|ConvertTo-Json -Depth 25)+[Environment]::NewLine)}
$now=[DateTime]::UtcNow.ToString('o')
$bind=Get-Content -Raw -LiteralPath (Safe 'input/adjudication5/INPUT_BINDING.json')|ConvertFrom-Json
$checks=@(foreach($e in $bind){
 $r=Entry $e.delivered 'BOUND_INPUT' 'Current coordinator-delivered exact bytes'
 [ordered]@{path=$e.delivered;sha256=$r.sha256;bytes=$r.bytes;expected_sha256=$e.sha256;expected_bytes=$e.bytes;match=($r.sha256 -eq $e.sha256 -and $r.bytes -eq $e.bytes)}
})
if(@($checks|Where-Object{-not $_.match}).Count){throw 'Input mismatch'}
$manifestChecks=@()
foreach($role in @('R1_COVARIANCE_REVIEW_004','R2_TRANSPORT_REVIEW_004')){
 $m=Get-Content -Raw -LiteralPath (Safe "input/adjudication5/$role/FROZEN_MANIFEST.json")|ConvertFrom-Json
 $delivered=@($bind|Where-Object{$_.delivered -like "input/adjudication5/$role/*" -and $_.delivered -notlike '*/FROZEN_MANIFEST.json'})
 foreach($e in $delivered){
  $name=Split-Path -Leaf $e.delivered
  $mf=@($m.files|Where-Object{$_.path -eq $name})
  $ok=($mf.Count -eq 1 -and $mf[0].sha256 -eq $e.sha256 -and $mf[0].bytes -eq $e.bytes)
  $manifestChecks+=[ordered]@{path=$e.delivered;role=$role;matches_role_manifest=$ok}
 }
}
if(@($manifestChecks|Where-Object{-not $_.matches_role_manifest}).Count){throw 'Manifest mismatch'}
$priorChecks=@();$seen=@{}
foreach($num in @('001','002','003','004')){
 $p="$out/MANIFEST_$num.json"
 $m=Get-Content -Raw -LiteralPath (Safe $p)|ConvertFrom-Json
 foreach($e in $m.files){
  if($seen.ContainsKey($e.path)){continue}
  $r=Entry $e.path 'HASH_ONLY_OLD_OUTPUT' 'No mutation or new proof read asserted'
  $priorChecks+=[ordered]@{path=$e.path;sha256=$r.sha256;expected=$e.sha256;unchanged=($r.sha256 -eq $e.sha256)}
  $seen[$e.path]=$true
 }
}
if(@($priorChecks|Where-Object{-not $_.unchanged}).Count){throw 'Prior frozen artifact changed'}
$reads=@()
foreach($p in @('AGENTS.md','input/RUN_CLOCK.json','input/PROJECT_BINDING.json','input/TASK.md','input/MATH_AND_SOURCES.md','input/adjudication5/INPUT_BINDING.json')){
 $reads+=Entry $p 'FULL_CURRENT_STAGE' 'Current contract/clock/binding or exact task grading; current user instruction overrides old execution and memory rules'
}
foreach($e in $bind){
 $p=$e.delivered
 $mode=if($p -like '*.md'){'FULL_CURRENT_STAGE'}else{'FULL_CURRENT_STAGE_METADATA'}
 $use=switch -Wildcard ($p){
  '*/FIRST_REPORT_004.md' {'Actual first report, exact original target and initial qualifications; no later supplement retroactively accepted'}
  '*/PERSONAL_RECONSTRUCTION_004.md' {'Entire independent reconstruction newly read and author-side recomputed; not a whole-M/N2 audit'}
  '*/REVIEWER_SUPPLEMENT_004.md' {'Entire reviewer-created different-root formula and transverse-path scope test; AUTHOR_ADDITION_NOT_INDEPENDENTLY_RECHECKED'}
  '*/RESULT_004.md' {'Final exact finding read after first report; bearing reconstruction also fully read'}
  '*/READ_LEDGER_004.json' {'Entire reviewer ledger; cited bodies not automatically counted as main new reads'}
  '*/FROZEN_MANIFEST.json' {'Entire manifest; delivered subset checked; outside source field not followed; undelivered freeze receipts not read'}
 }
 $r=Entry $p $mode $use
 if($p -like '*R1_COVARIANCE*/PERSONAL_RECONSTRUCTION_004.md'){$r.actual_ranges=@('1-255','256-end')}
 if($p -like '*R2_TRANSPORT*/PERSONAL_RECONSTRUCTION_004.md'){$r.actual_ranges=@('1-260','261-end')}
 $reads+=$r
}
$oldLedger=Get-Content -Raw -LiteralPath (Safe "$out/READ_LEDGER_004.json")|ConvertFrom-Json
$oldReadEntries=@($oldLedger.current_reads)+@($oldLedger.prior_read_reuse)
$reuse=@()
foreach($e in $oldReadEntries){
 $p=$e.path
 if($p -like '*.ps1' -or (Split-Path -Leaf $p) -like 'RESULT_*' -or $p -like '*confluence4*' -or $p -eq 'AGENTS.md' -or $p -like 'input/*'){continue}
 $r=Entry $p 'PRIOR_SAME_CONTEXT_SCOPE_REUSE_HASH_VERIFIED' 'Only previously read bearing clauses or original limited scope; not newly reread or newly audited'
 $r.prior_ledger="$out/READ_LEDGER_004.json"
 $r.prior_scope=$e.scope
 $r.hash_matches_prior=($r.sha256 -eq $e.sha256)
 if(-not $r.hash_matches_prior){throw "Prior read mismatch: $p"}
 $reuse+=$r
}
$special=@(
 @{path="$out/PERSONAL_CONFLUENCE_004.md";hash='953f8f8eb560e452212afdf0370a0071662a9711f2105e4e4585e6e42d2625a5';use='Entire own004 derivation in this same context reused; current review comparison does not independently certify it'},
 @{path="$out/PERSONAL_DERIVATION_001_v2.md";hash='9a69db98583dc87bf2c677fd6115ad1868b2f4785f07ec88f905224a5055ed3b';use='Prior full author proof reused; current rg snippets for trace distance, forced Gram and failure arrows'},
 @{path="$out/PERSONAL_DERIVATION_002.md";hash='7b5a15e13f2ebdb42d4c1f02e25ed624f6482af15d6d8638f5c7e7593b266e6e';use='Prior full author proof reused; current rg snippets for product forcing and explicitly nonphysical operator test'},
 @{path='input/confluence4/B_003/PERSONAL_DERIVATION_003.md';hash='d07164cb06cc4fd94f4f27d7e6bffdc66e770d22c3d0b9d50d723cdf7de6cffe';use='Full read in MAIN004 reused unchanged; sole R2 audit target; fixed-root scope retained'}
)
foreach($e in $special){
 $r=Entry $e.path 'PRIOR_FULL_READ_REUSE_WITH_CURRENT_HASH_CHECK' $e.use
 $r.expected_sha256=$e.hash;$r.hash_matches_prior=($r.sha256 -eq $e.hash)
 if(-not $r.hash_matches_prior){throw "Special proof hash mismatch: $($e.path)"}
 $reuse+=$r
}
$authorTarget=Entry "$out/ACTUAL_OVAL_COVARIANCE_002.md" 'HASH_CHECKED_REUSED_FULL_PROOF' 'Sole R1 target; exact support limited to C.1-C.11'
if($authorTarget.sha256 -ne '73ef64814e30d31e43618bdf614f9533acff63ee6ae8e40a88335428f5a64827'){throw 'Covariance target mismatch'}
$proof=Get-Content -Raw -LiteralPath (Safe "$out/FINAL_MATHEMATICAL_ADJUDICATION_005.md")
$qa=[ordered]@{display_open=[regex]::Matches($proof,'\\\[').Count;display_close=[regex]::Matches($proof,'\\\]').Count;control_chars=[regex]::Matches($proof,'[\x00-\x08\x0b\x0c\x0e-\x1f]').Count}
if($qa.display_open -ne $qa.display_close -or $qa.control_chars -ne 0){throw 'Formatting structure failed'}
NewJson "$out/READ_LEDGER_005.json" ([ordered]@{
 recorded_utc=$now;round='R009';stage='MAIN005';main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';
 new_reads=$reads;verified_prior_read_reuse=$reuse;R1_target_binding=$authorTarget;
 actual_input_checks=$checks;role_manifest_subset_checks=$manifestChecks;prior_output_integrity=$priorChecks;
 no_proof_from_metadata_only=$true;undelivered_freeze_receipts='Hashes seen in manifests only; content and precise first-freeze timestamps not newly read';
 reviewer_new_proofs='Not promoted to independent second acceptance by main confluence';
 native_memory_calls=@();search_calls=@();native_memory_success_claimed=$false;
 output_structure_check=$qa;
})
$firstOpen='原固定单位平面、两完整实际源及同一S全历史，对真实校正迹和路径差给出超出完整自动预算、且与两壁不相容的限制，从而排除实际有限层非退化collar。'
NewJson "$out/STATE_DELTA_005.json" ([ordered]@{
 recorded_utc=$now;round='R009';stage='MAIN005_FINAL_MATHEMATICAL_ADJUDICATION';
 main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';goal_thread_id='01a142a2-c65a-7932-8fcb-cc05c5f7674b';
 activation_id='CB2D-R009-20261019T044601Z-54288054';T0='2026-10-19T04:46:01.745453+00:00';HARD_END='2026-10-19T10:46:01.745453+00:00';
 RH_MODE='RETHLAS_ONLY';requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_weights='UNKNOWN';
 verdict='CHECKPOINT';T='NOT_ACHIEVED';S='NOT_ACHIEVED';I='NOT_ACHIEVED';D='TWO_DISTINCT_SCOPED_AUDIT_FINDINGS_PLUS_AUTHOR_DIAGNOSTICS';
 excluded_actual_classes=0;M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';CB2D='UNPROVED';
 R1=[ordered]@{status='AUDIT_FINDING_ONLY';target_sha256='73ef64814e30d31e43618bdf614f9533acff63ee6ae8e40a88335428f5a64827';first_report_sha256='86d9c7e6c47edc3aec2d17a895661de533f9332c3f96c3012d3df7dbeddbc90f';scope='Fixed-k original-source covariance C.1-C.11, compact smooth cutoff and full remainder estimates';grade='D'};
 R2=[ordered]@{status='AUDIT_FINDING_ONLY';target_sha256='d07164cb06cc4fd94f4f27d7e6bffdc66e770d22c3d0b9d50d723cdf7de6cffe';first_report_sha256='2ac14033f638f028e78413ad7c5579bf22a7ee912681633def1b5f7211678d14';scope='Given original S and exact inherited nondegenerate continuation; selected root, compact transverse family, same-root return';grade='D'};
 two_full_chain_reviews=$false;
 reviewer_supplement_status='AUTHOR_ADDITION_NOT_INDEPENDENTLY_RECHECKED';
 current_adjudication_status='AUTHOR_ADJUDICATION_NOT_RECHECKED';
 prior_MAIN004_pending_record_preserved=$true;
 mathematical_critical_error_found_in_exact_audited_claims=$false;
 qualifications=@('Compactly supported pure-log cutoff only; full Hankel remainder not rapidly decaying','K2(x,y)=conjugate K1(y,x)','Transverse compact path family required','Same-root period formula does not cover moving different-root sections');
 first_open_arrow=$firstOpen;
 decision='Freeze R009 mathematical conclusion as CHECKPOINT, based on executed distinct attacks and explicit compatible residuals; no control action';
 resume_anchor='FINAL_MATHEMATICAL_ADJUDICATION_005.md equation (25), with all cut/end/coverage terms of (21)';
 remaining_classes=@('Finite-layer nondegenerate actual collars','Finite-layer singular and nonregular mixed arrivals','Nonisolated/critical arrivals without a paid collar','Corner coexistence','Coordinate-infinity and weighted tails','X2 hidden-fluid comparison');
 preserved_old_scope=@('R005 C same q/S/original mu conditional positive Mixed only','R008 finite-base R bound, whole-open P_hist and conditional original-mu lower bound not enlarged');
 memory_or_search_retries=0;native_memory_saved=$false;new_models_or_agents=0;verifier_calls=0;Goal_operations=0;Git_operations=0;
 Goal_current_status_queried=$false;publication_or_pause_claimed_complete=$false;automatic_next_round=$false;
})
$names=@('FINAL_MATHEMATICAL_ADJUDICATION_005.md','RESULT_005.md','READ_LEDGER_005.json','STATE_DELTA_005.json','finalize_packet_005.ps1')
$files=@(foreach($n in $names){Entry "$out/$n" 'OUTPUT' 'Current005 artifact'})
$lines=@($files|ForEach-Object{$_.sha256+'  '+$_.path})
NewFile "$out/CHECKSUMS_005.sha256" (($lines -join [Environment]::NewLine)+[Environment]::NewLine)
[ordered]@{recorded_utc=$now;new_inputs=$checks.Count;matched_role_entries=$manifestChecks.Count;unchanged_prior_outputs=$priorChecks.Count;new_read_records=$reads.Count;reused_records=$reuse.Count;output_count=$files.Count;display_pairs=$qa.display_open;adjudication_sha256=$files[0].sha256}|ConvertTo-Json -Compress
