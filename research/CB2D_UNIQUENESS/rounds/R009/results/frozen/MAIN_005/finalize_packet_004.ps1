$ErrorActionPreference='Stop'
$root=[IO.Path]::GetFullPath((Get-Location).Path)
$out='results/R009_MAIN'
$utf8=[Text.UTF8Encoding]::new($false)
function InPath([string]$relative){
 $p=[IO.Path]::GetFullPath((Join-Path $root $relative))
 if(-not $p.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw "Outside cwd: $relative"}
 return $p
}
function Rec([string]$relative,[string]$scope,[string]$use){
 $p=InPath $relative
 [ordered]@{path=$relative;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower();bytes=(Get-Item -LiteralPath $p).Length;scope=$scope;dependency_use=$use}
}
function NewText([string]$relative,[string]$text){
 $p=InPath $relative
 $stream=[IO.File]::Open($p,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
 try{$bytes=$utf8.GetBytes($text);$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
}
function NewJson([string]$relative,$value){NewText $relative (($value|ConvertTo-Json -Depth 24)+[Environment]::NewLine)}
$at=[DateTime]::UtcNow.ToString('o')
$binding=Get-Content -Raw -LiteralPath (InPath 'input/confluence4/INPUT_BINDING.json')|ConvertFrom-Json
$checks=@(foreach($e in $binding){
 $r=Rec $e.delivered 'BYTE_CHECK_ONLY' 'Current delivery binding'
 [ordered]@{path=$e.delivered;sha256=$r.sha256;bytes=$r.bytes;expected_sha256=$e.sha256;expected_bytes=$e.bytes;match=($r.sha256 -eq $e.sha256 -and $r.bytes -eq $e.bytes)}
})
if(@($checks|Where-Object{-not $_.match}).Count){throw 'Current delivery mismatch'}
$roleChecks=@(foreach($role in @('A','B','C')){
 $m=Get-Content -Raw -LiteralPath (InPath "input/confluence4/$($role)_003/FROZEN_MANIFEST.json")|ConvertFrom-Json
 foreach($n in @('PERSONAL_DERIVATION_003.md','RESULT_003.md','READ_LEDGER_003.json')){
  $e=@($m.files|Where-Object{$_.path -eq $n})
  if($e.Count -ne 1){throw "Missing unique role manifest entry: $role $n"}
  $r=Rec "input/confluence4/$($role)_003/$n" 'BYTE_CHECK_ONLY' 'Delivered subset of original role manifest'
  [ordered]@{role=$role;path=$r.path;sha256=$r.sha256;match=($r.sha256 -eq $e[0].sha256 -and $r.bytes -eq $e[0].bytes)}
 }
})
if(@($roleChecks|Where-Object{-not $_.match}).Count){throw 'Role manifest mismatch'}
$oldChecks=@();$seen=@{}
foreach($stage in @('001','002','003')){
 $m=Get-Content -Raw -LiteralPath (InPath "$out/MANIFEST_$stage.json")|ConvertFrom-Json
 foreach($e in $m.files){
  if(-not $seen.ContainsKey($e.path)){
   $r=Rec $e.path 'UNCHANGED_PRIOR_OUTPUT' 'Prior artifact integrity only'
   $oldChecks+=[ordered]@{path=$e.path;sha256=$r.sha256;expected_sha256=$e.sha256;unchanged=($r.sha256 -eq $e.sha256)}
   $seen[$e.path]=$true
  }
 }
}
if(@($oldChecks|Where-Object{-not $_.unchanged}).Count){throw 'Old artifact changed'}
$currentReads=@()
foreach($p in @('AGENTS.md','input/RUN_CLOCK.json','input/PROJECT_BINDING.json',
'data/cb2d/CB2D-R001-20261016.md',
'.agents/skills/direct-proving/SKILL.md','.agents/skills/identify-key-failures/SKILL.md',
'results/R009_MAIN/PERSONAL_DERIVATION_003.md',
'results/R009_MAIN/ACTUAL_OVAL_COVARIANCE_002.md',
'data/cb2d/CB2D-R001-20261016.refs/R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md',
'input/confluence4/COORDINATOR_DERIVATION_003_PRELIM.md',
'input/confluence4/EXTERNAL_SCOPE_SCREEN_003.md')){
 $use=switch -Wildcard ($p){
  '*EXTERNAL_SCOPE*' {'Scope screen only; no external theorem or proof imported'}
  '*PRELIM*' {'Unreviewed proposal compared with calculation; not authority'}
  '*COVARIANCE*' {'D author single-source diagnostic; targeted report PENDING'}
  '*ROOT_FULL*' {'Full body reread; only complete-source/radiation constants used; other historical chains not imported'}
  '*PERSONAL_DERIVATION_003*' {'Entire MAIN003 rechecked; jump direction clarified in new004'}
  default {'Exact target, restrictions or local workflow; no memory action retried'}
 }
 $currentReads+=Rec $p 'FULL_CURRENT_STAGE_READ' $use
}
foreach($role in @('A','B','C')){
 $p="input/confluence4/$($role)_003/PERSONAL_DERIVATION_003.md"
 $r=Rec $p 'FULL_CURRENT_STAGE_NEW_PROOF_READ' 'Entire author body displayed in consecutive chunks; no independent acceptance inferred'
 $r.read_ranges=switch($role){'A'{@('1-270','271-515')};'B'{@('1-230','231-452')};'C'{@('1-255','256-493')}}
 $currentReads+=$r
 $currentReads+=Rec "input/confluence4/$($role)_003/RESULT_003.md" 'FULL_CURRENT_STAGE_SCOPE_READ' 'Read after bearing proof; not a substitute proof'
}
$metadata=@()
$metadata+=Rec 'input/confluence4/INPUT_BINDING.json' 'FULL_METADATA_AND_ALL_ENTRY_HASH_CHECK' '14 exact delivered bindings'
foreach($role in @('A','B','C')){
 $metadata+=Rec "input/confluence4/$($role)_003/FROZEN_MANIFEST.json" 'FULL_METADATA_READ' 'Whole manifest read; only delivered subset checked; outside source annotation not followed'
 $r=Rec "input/confluence4/$($role)_003/READ_LEDGER_003.json" 'STRUCTURED_METADATA_ALL_RECORD_SCOPE_INSPECTION' 'All record paths/hash/read-mode/coverage/use inspected; nested historic ledgers not newly read as proof'
 $r.raw_full_text_reread_claimed=$false
 $r.notes='Combined flattened A/B/C display truncated; B entries redisplayed separately. A/C flattened scopes visible. Original JSON parsed in full. No proof reading inherited from another role.'
 $metadata+=$r
}
$metadata+=Rec "$out/READ_LEDGER_003.json" 'STRUCTURED_PRIOR_LEDGER_SCOPE_CHECK' 'Entries parsed; head/tail displayed; not a new raw full read'
$prior=Get-Content -Raw -LiteralPath (InPath "$out/READ_LEDGER_003.json")|ConvertFrom-Json
$available=@($prior.current_reads)+@($prior.prior_read_reuse)
$patterns=@(
 '*R002/results/math/M_GLOBAL_LOG_LIFT_004.md',
 '*R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md',
 '*R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md',
 '*SOURCE_ENDPOINT_ERRATUM.md',
 '*R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md',
 '*R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md',
 '*R008/results/frozen/MAIN_001/PERSONAL_DERIVATION_001_v2.md',
 '*R008/results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md',
 '*R008/results/frozen/MAIN_005/FINAL_CLAIM_LEDGER_005.json',
 '*R008/results/frozen/R1_MU_REVIEW_RESUME_004/FIRST_REPORT_001.md',
 '*R008/results/frozen/R2_AUDIT_CLOSE_003/FIRST_REPORT_001.md',
 '*R005/results/PROOF.md',
 '*R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md',
 'input/round3/A_002/PERSONAL_DERIVATION_002.md',
 'input/round3/B_002/PERSONAL_DERIVATION_002.md',
 'input/round3/C_REVIEW_002/FIRST_REPORT_002.md',
 'input/round3/C_REVIEW_002/FIRST_REPORT_SCOPE_NOTE_002.md'
)
$reuse=@()
foreach($pattern in $patterns){
 foreach($e in @($available|Where-Object{$_.path -like $pattern})){
  if(@($reuse|Where-Object{$_.path -eq $e.path}).Count){continue}
  $r=Rec $e.path 'VERIFIED_PRIOR_FULL_READ_REUSE_NOT_CURRENT_FULL_READ' 'Precise prior clause/scope only; no new audit of all ancestors'
  $r.prior_ledger="$out/READ_LEDGER_003.json";$r.prior_scope=$e.scope
  $r.hash_matches_prior=($r.sha256 -eq $e.sha256)
  if(-not $r.hash_matches_prior){throw "Prior read hash changed: $($e.path)"}
  $reuse+=$r
 }
}
NewJson "$out/READ_LEDGER_004.json" ([ordered]@{
 recorded_utc=$at;round='R009';stage='MAIN004';main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';
 current_reads=$currentReads;prior_read_reuse=$reuse;metadata_only=$metadata;
 reading_not_hashing=$true;role_ledger_is_not_main_proof_read=$true;
 new_external_theorems=@();new_review_reports_received=@();
 targeted_covariance_report='PENDING_NOT_RECEIVED';targeted_B003_report='PENDING_NOT_RECEIVED';
 native_memory_actions=@();native_memory_success_claimed=$false;
 limitations=@('No new R005 nineteen-antecedent audit','No old scope promoted to004','No outside-cwd source path followed');
})
$open='原固定单位平面、两完整实际源及同 S 全历史，对已明确的真实校正迹与路径差给出超出自动分片预算、且与两壁不相容的约束，从而排除实际有限层非退化 collar。'
NewJson "$out/STATE_DELTA_004.json" ([ordered]@{
 recorded_utc=$at;round='R009';stage='MAIN004';activation_id='CB2D-R009-20261019T044601Z-54288054';
 native_main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';
 RH_MODE='RETHLAS_ONLY';requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_weights='UNKNOWN';
 T0='2026-10-19T04:46:01.745453+00:00';HARD_END='2026-10-19T10:46:01.745453+00:00';
 verdict='CHECKPOINT';grade='D';author_status='AUTHOR_RESEARCH';
 new_source_exclusion_classes=0;M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';CB2D='UNPROVED';
 new_relations=@('D_source-W_source=2U_phys on the same delta','Single physical gamma: D-W=i B_plus; reflected difference cancels','Explicit L-R Green sign and moving-root normal endpoints','Closed-period full-wall pairing is the original annihilator; local change balances interfaces');
 new_T=$false;new_S=$false;new_I=$false;first_open_arrow=$open;
 decision='Bounded freeze of this reflected-transport exclusion route at D; subturn does not close R009 or operate Goal';
 preserved_scopes=@('R005 C same-source/S/original-mu conditional positive Mixed only','R008 conditional mu/finite-base/whole OPEN unchanged','C_REVIEW002 only fixed A001; C9 author work');
 pending_reviews=@('MAIN002 actual-oval covariance targeted report','B003 targeted report');
 no_new_models=$true;no_control_or_publication_actions=$true;no_verifier_calls=$true;
 memory_actions=@();native_memory_saved=$false;prior_artifacts_overwritten=$false;
})
$proof=Get-Content -Raw -LiteralPath (InPath "$out/PERSONAL_CONFLUENCE_004.md")
$qa=[ordered]@{
 display_open=[regex]::Matches($proof,'\\\[').Count;display_close=[regex]::Matches($proof,'\\\]').Count;
 control_chars=[regex]::Matches($proof,'[\x00-\x08\x0b\x0c\x0e-\x1f]').Count;
 proof_hash=(Get-FileHash -LiteralPath (InPath "$out/PERSONAL_CONFLUENCE_004.md") -Algorithm SHA256).Hash.ToLower();
 mathematical_certification=$false;
 tool_composition_error='First functions.exec template had JavaScript ReferenceError role is not defined before any nested tool ran; no file was created by that failed attempt. Corrected literal PowerShell template then saved here.';
}
if($qa.display_open -ne $qa.display_close -or $qa.control_chars -ne 0){throw 'Markdown structural check failed'}
NewJson "$out/INPUT_AND_PRIOR_INTEGRITY_004.json" ([ordered]@{
 recorded_utc=$at;current_delivery_checks=$checks;role_manifest_subset_checks=$roleChecks;old_artifact_checks=$oldChecks;
 all_delivery_match=$true;all_role_bindings_match=$true;all_old_unchanged=$true;
 foreign_ledger_read_scope='Structured inspection only, not new reading of cited proofs';artifact_qa=$qa;
})
$names=@('PERSONAL_CONFLUENCE_004.md','RESULT_004.md','DEPENDENCIES_004.md','DEPENDENCY_GRAPH_004.mmd','READ_LEDGER_004.json','STATE_DELTA_004.json','INPUT_AND_PRIOR_INTEGRITY_004.json','finalize_packet_004.ps1')
$artifacts=@(foreach($name in $names){Rec "$out/$name" 'OUTPUT' 'Current004 artifact'})
NewJson "$out/MANIFEST_004.json" ([ordered]@{recorded_utc=$at;stage='MAIN004';verdict='CHECKPOINT';grade='D';files=$artifacts})
$entries=@($artifacts)+(Rec "$out/MANIFEST_004.json" 'OUTPUT_MANIFEST' 'Current artifact binding')
$lines=@($entries|ForEach-Object{$_.sha256+'  '+$_.path})
NewText "$out/CHECKSUMS_004.sha256" (($lines -join [Environment]::NewLine)+[Environment]::NewLine)
[ordered]@{at=$at;delivery_count=$checks.Count;role_binding_count=$roleChecks.Count;prior_unchanged_count=$oldChecks.Count;full_current_reads=$currentReads.Count;reused_records=$reuse.Count;artifact_count=$artifacts.Count;proof_sha256=$qa.proof_hash;display_pairs=$qa.display_open}|ConvertTo-Json -Compress

