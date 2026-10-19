$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$utf8=[Text.UTF8Encoding]::new($false)
function Info($p){
 $full=[IO.Path]::GetFullPath((Join-Path $root $p))
 if(-not $full.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside cwd'}
 $i=Get-Item -LiteralPath $full
 [ordered]@{path=$p;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant();bytes=$i.Length}
}
function SaveNew($p,$x){
 if(Test-Path -LiteralPath $p){throw "Refuse overwrite $p"}
 [IO.File]::WriteAllText((Join-Path $root $p),($x|ConvertTo-Json -Depth 16),$utf8)
}
function ReadEntry($p,$scope,$use){
 $x=Info $p;$x.scope=$scope;$x.use=$use;$x
}
$r1='input/inbox/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/'
$r2='input/inbox/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/'
$fresh=@()
foreach($p in @('AGENTS.md','input/PROJECT_BINDING.json','input/RESUMPTION_AUTHORIZATION_001.md','input/RUN_CLOCK.json','data/cb2d/CB2D-R001-20261016.md','.agents/skills/query-memory/SKILL.md')){
 $fresh+=ReadEntry $p 'FULL' 'Current original contract/binding/clock or exact target; native memory retrieval discipline.'
}
foreach($f in @('FIRST_REPORT_002.md','REVIEW_SCOPE_002.md','BINDING_002.json','FREEZE_RECEIPT_002.json','DELIVERY_INDEX_002.md','RESULT_002.md','OPERATIONS_LOG_002.json')){
 $fresh+=ReadEntry ($r1+$f) 'FULL' 'Exact late finite-base report, scope, freeze/provenance and limits.'
}
$fresh+=ReadEntry ($r1+'INDEPENDENT_RECONSTRUCTION_002.md') 'FULL: lines 1-310 and 311-end in definitive untruncated reads' 'Complete full-source to regular corner/density, repeated-factor critical set, same-S/n first exit and original B+1 arrival transfer; no blanket infinity audit.'
$fresh+=ReadEntry ($r1+'READ_LEDGER_002.json') 'FULL_READING_ASSERTIONS_AND_SCOPE; package inventory fully parsed as metadata' 'All 43 reading entries/ranges/hashes/uses, 3 excluded truncated events and scope notes read through complete compact JSON; 74 inventory items only metadata, not underlying source reads.'
foreach($f in @('FIRST_REPORT_002.md','REVIEW_SCOPE_002.md','BINDING_002.json','INDEPENDENT_RECONSTRUCTION_002.md','RECONSTRUCTION_002_A.md','RECONSTRUCTION_002_B.md','RECONSTRUCTION_002_C.md','RESULT.md','ARCHIVE_INFO_002.json','FREEZE_RETURN_002.json','FREEZE_RETURN_003.json','FREEZE_RETURN_004.json')){
 $fresh+=ReadEntry ($r2+$f) 'FULL' 'Exact local P-zero theorem, full-state residual, frozen scope/binding/actual archive evidence. First report reread standalone after combined output truncation.'
}
$fresh+=ReadEntry ($r2+'READ_LEDGER_002.json') 'FULL_STRUCTURED_READING_LEDGER' 'All 35 source-reading entries with current/prior ranges and provenance, policy, exclusions and operational notes read via complete compact JSON; these are reviewer evidence, not my historical full reads.'
$fresh+=ReadEntry 'results/R008_MAIN/PERSONAL_DERIVATION_003.md' 'CURRENT_LINES_126_180; prior complete author calculation reused by unchanged hash' 'Critical repeated-factor set, first exit and exact weighted consequence.'
$fresh+=ReadEntry 'results/R008_MAIN/LATE_INPUT_ADJUDICATION_003.md' 'CURRENT_LINES_46_115; prior complete author calculation reused by unchanged hash' 'Full-density supplement, actual finite-base and historical pending boundaries.'
$fresh+=ReadEntry 'results/R008_MAIN/PERSONAL_SYNTHESIS_004.md' 'CURRENT_LINES_119_208 and exact line-search; prior complete author calculation reused by unchanged hash' 'Actual u (not nu), compact P_hat subscript, whole actual singular residual and coefficient one.'
foreach($p in @('input/inbox/R1_FINITE_REVIEW_005/FROZEN_MANIFEST.json','input/inbox/R2_PZERO_REVIEW_004/FROZEN_MANIFEST.json')){
 $fresh+=ReadEntry $p 'METADATA_FULL_PARSED_AND_ALL_BOUND_BYTES_HASHED' 'Packet integrity only; no reading credit for unlisted bodies or author memory snapshots.'
}
$l4=Get-Content -Raw results/R008_MAIN/READ_LEDGER_004.json | ConvertFrom-Json
$reuse=@()
$all4=@($l4.current_full_and_partial_reads)+@($l4.verified_prior_full_reuse)+@($l4.verified_prior_own_complete_calculations)
foreach($e in $all4){
 if($e.path -notmatch 'R005/results|M_GLOBAL_LOG|M_ANGULAR|M_MIXED_COLLAR|M_HARMONIC_DEFECT|R007/results|A_RESUME_003/A004|B_SINGULAR_002/(OPEN_P|SINGULAR_REACH|ANTECEDENTS)|R1_MU_REVIEW_RESUME_004/(FIRST_REPORT|REVIEW_SCOPE)|PERSONAL_DERIVATION_|LATE_INPUT_ADJUDICATION'){continue}
 if($reuse.path -contains $e.path){continue}
 if($e.scope -like 'LINES_*' -and $e.path -notmatch 'A_DEGENERATE'){continue}
 $x=Info $e.path
 if($x.sha256 -ne $e.sha256){throw "Changed prior input $($e.path)"}
 $x.scope='REUSED_PRIOR_FULL_OR_OWN_COMPLETE';$x.use=$e.dependency_use
 if(-not $x.use){$x.use=$e.use}
 $x.prior_ledger='results/R008_MAIN/READ_LEDGER_004.json';$x.prior_scope=$e.scope
 if($e.prior_read_evidence){$x.prior_full_chain=$e.prior_read_evidence}
 $reuse+=$x
}
$l3v=Get-Content -Raw results/R008_MAIN/READ_LEDGER_003_v2.json|ConvertFrom-Json
foreach($e in $l3v.current_fresh_reads){
 if($e.scope -ne 'FULL' -or $e.path -notmatch 'R2_AUDIT_CLOSE_003/(FIRST_REPORT_001|REVIEW_SCOPE_001|ADDENDUM_002)'){continue}
 $x=Info $e.path;if($x.sha256 -ne $e.sha256){throw 'Old R2 bytes changed'}
 $x.scope='REUSED_PRIOR_FULL';$x.use='Exact old MAIN001 audit scope and later closure, not new branch acceptance';$x.prior_ledger='results/R008_MAIN/READ_LEDGER_003_v2.json';$reuse+=$x
}
$l3=Get-Content -Raw results/R008_MAIN/READ_LEDGER_003.json|ConvertFrom-Json
foreach($e in $l3.reused_prior_full_reads){
 if($e.path -notmatch 'input/inbox/C_001/(DIRECT_N2X2_001|FIRST_REPORT_001)'){continue}
 $x=Info $e.path;if($x.sha256 -ne $e.sha256){throw 'Old C bytes changed'}
 $x.scope='REUSED_PRIOR_FULL';$x.use='Separate C physical-domain author attempts from old MAIN005 jet scoped report';$x.prior_ledger='results/R008_MAIN/READ_LEDGER_003.json';$x.earlier_full_ledger=$e.prior_read_ledger;$reuse+=$x
}
foreach($p in @('results/R008_MAIN/PERSONAL_SYNTHESIS_004.md','results/R008_MAIN/CURRENT_MATHEMATICAL_DECISION_004.md')){
 $x=Info $p;$x.scope='REUSED_OWN_COMPLETE_AUTHOR_CALCULATION';$x.use='Prior main full derivation/decision; not a new independent audit';$x.prior_evidence='results/R008_MAIN/MANIFEST_004.json and CHECKSUMS_004.sha256';$reuse+=$x
}
SaveNew 'results/R008_MAIN/READ_LEDGER_005.json' ([ordered]@{
 stage='MAIN005_LATE_REVIEW_ADJUDICATION';recorded_utc=[DateTime]::UtcNow.ToString('o');
 current_reads=$fresh;prior_complete_reuse=$reuse;
 limits=@('No path in reviewer source metadata was read outside current cwd.','Other-role reading assertions do not become my own source readings.','Combined R1/R2 display truncation repaired by full R1 lines 1-310/311-end and standalone complete R2 first report.','Initial verbose metadata display truncation not credited; complete reading-entry arrays and scope metadata were subsequently displayed untruncated.','Missing local rg path R1_MU_REVIEW_001 yielded no content; actual existing R1_MU_REVIEW_RESUME_004 used from previous ledger.','All earlier PENDING and failed attempt bytes preserved.')
})
$proofs=@(Info 'results/R008_MAIN/PERSONAL_DERIVATION_003.md';Info 'results/R008_MAIN/LATE_INPUT_ADJUDICATION_003.md';Info 'input/inbox/A_RESUME_003/A004_FULL_DERIVATION.md')
$p0proofs=@(Info 'input/inbox/B_SINGULAR_002/OPEN_P_ZERO_THEOREM_002.md';Info 'input/inbox/B_SINGULAR_002/SINGULAR_REACH_RESIDUAL_002.md';Info 'input/inbox/B_SINGULAR_002/ANTECEDENTS_AND_SCOPE_002.md')
$reviews=@{
 R1=@(Info ($r1+'FIRST_REPORT_002.md');Info ($r1+'REVIEW_SCOPE_002.md');Info ($r1+'BINDING_002.json');Info ($r1+'INDEPENDENT_RECONSTRUCTION_002.md'))
 R2=@(Info ($r2+'FIRST_REPORT_002.md');Info ($r2+'REVIEW_SCOPE_002.md');Info ($r2+'BINDING_002.json');Info ($r2+'RECONSTRUCTION_002_A.md');Info ($r2+'RECONSTRUCTION_002_B.md');Info ($r2+'RECONSTRUCTION_002_C.md'))
}
if($reviews.R1[0].sha256 -ne 'a1ba2014bde2f08f702e260c6dd563bc4330ba45b64d9f1b7e8e205d56002e13' -or $reviews.R2[0].sha256 -ne '49f545ff0b1249347d1717a5d156852af88dff77ce975d41e5c438beb863564b'){throw 'User expected report mismatch'}
$claims=@(
 [ordered]@{id='FINITE_BASE_F';status='AUDIT_FINDING_ONLY';statement='Under hypothetical original strict N2 pair, for every finite B>=0 exists C_B such that every original s in S with max(|z|,|w|)<=B has |R(s)|<=C_B.';hypotheses='Original fixed k,d, unit p, actual two full walls/sources, selected original S/canonical R; constants depend on pair and B.';author_proofs=$proofs;independent_review=$reviews.R1;required_reviewer_repairs=@();not_inferred=@('global proper coordinate projection','global finite sheet number','M','N2','ordinary corner nullity');first_gap_inside_scoped_chain='NONE_IDENTIFIED'}
 [ordered]@{id='FINITE_BASE_W';status='AUDIT_FINDING_ONLY';statement='Original good-arrival f_t integral on bounded base <= C_(B+1)^2/t ->0.';dependencies=@('FINITE_BASE_F','original angular limits');independent_review=$reviews.R1;not_inferred=@('global infinity tail zero','existence of a new weak limit','ordinary mixed mass zero');standard_consequence_not_new_source_estimate=$true}
 [ordered]@{id='OPEN_P_ZERO_LOCAL';status='AUDIT_FINDING_ONLY';statement='For each actual smooth regular mixed collar with both full phase zeros on a whole interval, P identically zero there and q,A,v,rho nonzero at the selected point, local analytic wall/same graph/full histories/densities/mixed fields and correctly transported physical field continue.';author_proofs=$p0proofs;independent_review=$reviews.R2;new_scope='Full two-row matrix removes extra whole-open Delta/h-prime conditions of old R007 A004. Fixed-END second derivative and standard continuation steps reused.';required_reviewer_repairs=@();first_gap_inside_scoped_chain='NONE_IDENTIFIED';not_inferred=@('open interval from positive measure','general singular uniqueness','original mu class nullity','M','N2')}
 [ordered]@{id='GENERAL_SINGULAR_RESIDUAL';status='AUDIT_FINDING_ONLY';statement='At actual stationary P=dotP=0 with stated nonzero factors: M dotY=r+(0,dot barP), second phase R2+(delta/s)dot barP=0, N=delta Q trace-only, Dchi[Hcal]=1.';author_proofs=@($p0proofs[1]);independent_review=$reviews.R2;unpaid='Whole-interval homogeneous source control for barP or equivalent actual-state matching';failure_not_refutation=$true}
 [ordered]@{id='MAIN001_CONDITIONAL_MU';status='AUDIT_FINDING_ONLY_PRIOR_SCOPE';proof=(Info 'results/R008_MAIN/PERSONAL_DERIVATION_001_v2.md');reports=@(Info 'input/inbox/R1_MU_REVIEW_RESUME_004/FIRST_REPORT_001.md';Info 'input/inbox/R2_AUDIT_CLOSE_003/FIRST_REPORT_001.md');statement='Specified paid actual collar gives a conditional positive original-disk-mu lower bound, with exact full-source identities.';not_inferred='No nullity/exclusion; current new P0-premise combination does not inherit these reviews.'}
 [ordered]@{id='C_REGULAR_CORNER';status='AUDIT_FINDING_ONLY_PRIOR_SCOPE';report=(Info 'input/inbox/C_CORNER_REVIEW_002/CORNER_AUDIT_002/FIRST_REPORT_002.md');statement='A004-R regular finite-corner chain and qualified phase/PDE only';not_inferred='Not another full critical/finite-base or M review.'}
 [ordered]@{id='C_PHYSICAL_DOMAIN_ATTEMPTS';status='AUTHOR_RESEARCH';proof=(Info 'input/inbox/C_001/DIRECT_N2X2_001.md');statement='Complete-cell weak-space, phase/spectral/area and stress attempts retained with their gaps.';review='NOT_COVERED_BY_C_JET_FIRST_REPORT_OR_NEW_R1_R2';scope='No complete N2 or X2 exclusion'}
 [ordered]@{id='C_OLD_JET_AUDIT';status='AUDIT_FINDING_ONLY_PRIOR_SCOPE';report=(Info 'input/inbox/C_001/FIRST_REPORT_001.md');statement='Exact old MAIN005 jet recursion/actual-trace qualifications only';not_inferred='Does not audit C own physical-domain author work'}
 [ordered]@{id='R005_C';status='AUDIT_FINDING_ONLY_PRIOR_SCOPE';proof=(Info 'data/cb2d/CB2D-R001-20261016.refs/R005/results/PROOF.md');root_audit=(Info 'data/cb2d/CB2D-R001-20261016.refs/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md');statement='Under hypothetical original N2, same actual source/S/original mu forces positive Mixed.';not_inferred=@('corner nullity','M','N2','X2','original CB2D');nineteen_antecedents_reaudited_now=$false}
 [ordered]@{id='MAIN004_MEASURE_SYNTHESIS';status='AUTHOR_SYNTHESIS';proof=(Info 'results/R008_MAIN/PERSONAL_SYNTHESIS_004.md');statement='Positive bounded mixed ordinary mass has vanishing f_t contribution; generic defect may vanish. These are reused-measure combinations, not new source bounds.';current_notation_clarification='u=M^-1 r; P_hat is first component first field derivative, not a second derivative';new_independent_review='NONE';necessary_mathematical_repair=$false}
 [ordered]@{id='GLOBAL_SOURCE_ATTACKS';status='AUTHOR_RESEARCH_FAILURES_PRESERVED';proofs=@(Info 'results/R008_MAIN/PERSONAL_DERIVATION_001_v2.md';Info 'results/R008_MAIN/PERSONAL_DERIVATION_002_v2.md';Info 'results/R008_MAIN/PERSONAL_DERIVATION_003.md');residuals=@('equal complete angular source pairing on two walls','i(1+m_w)B/2 without actual root/germ return','full two-plane growth lower bound for n','annular C_gamma-M_-+M_++nB and cutoff volume');no_blanket_new_review=$true}
 [ordered]@{id='INFINITY_WEIGHTED_TAIL';status='UNPROVED';statement='Original complete-source weighted infinity upper bound';finite_base_result_does_not_supply_it=$true;ordinary_mu_infinity_nullity_not_sufficient=$true}
 [ordered]@{id='M';status='UNPROVED';statement='Original actual angular measure mu(Mixed)=0'}
 [ordered]@{id='GENERAL_N2';status='UNPROVED';statement='General strictly nested original obstacle pair exclusion'}
 [ordered]@{id='X2';status='NOT_COVERED';statement='Full nonnested realizable system exclusion';historical_author_attempts_retained=$true}
 [ordered]@{id='ORIGINAL_CB2D';status='UNPROVED';problem=(Info 'data/cb2d/CB2D-R001-20261016.md');whole_blueprint=$false;rethlas_verified=$false;horizon_lean_verified=$false}
)
$first='完整原固定单位平面两壁源及同一实际历史，排除原 S 上有限层 Delta!=0 混合 collar 及其条件正原 mu 见证。'
$next='有限冻结 R008 数学研究包，交外层实际收尾；不自动下一轮。'
SaveNew 'results/R008_MAIN/FINAL_CLAIM_LEDGER_005.json' ([ordered]@{
 recorded_utc=[DateTime]::UtcNow.ToString('o');round='R008';stage='MAIN005';terminal_verdict='CHECKPOINT';RH_MODE='RETHLAS_ONLY';run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation='CB2D-R008-20261019T012024Z-5719b519';hard_end='2026-10-19T07:20:24.343136Z';
 claims=$claims;first_open_arrow=$first;single_next_decision=$next;full_branch_two_reviews_obtained=$false;
 old_pending_records_unchanged=$true;no_goal_git_service_or_control_action=$true;round_control_close_not_claimed=$true
})
SaveNew 'results/R008_MAIN/STATE_DELTA_005.json' ([ordered]@{
 recorded_utc=[DateTime]::UtcNow.ToString('o');stage='MAIN005';run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation='CB2D-R008-20261019T012024Z-5719b519';
 RH_MODE='RETHLAS_ONLY';requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_identity='UNKNOWN';
 change='Actual late R1 finite-base and R2 open-P reports now fully read/adjudicated at exact AUDIT_FINDING_ONLY scope; earlier pending bytes unchanged.';
 necessary_reviewer_repairs=@();main004_notation='No u/nu mismatch in exact bytes; compact P_hat subscript expanded in new addendum, no math repair.';
 first_open_arrow=$first;single_next_decision=$next;M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';CB2D='UNPROVED';
 round_control_closed=$false;whole_verification='NOT_COVERED';hard_end='2026-10-19T07:20:24.343136Z'
})
SaveNew 'runtime/STATUS_005.json' ([ordered]@{utc=[DateTime]::UtcNow.ToString('o');phase='FINAL_MATHEMATICAL_CHECKPOINT_RECOMMENDATION';active_role='Same main; no new role launched';new_paid_scope='Finite-base full chain and whole-open-P local continuation at exact scoped audit level';first_open_arrow=$first;next_decision=$next;control_actions='NONE';hard_end='2026-10-19T07:20:24.343136Z';backend_identity='UNKNOWN'})
[pscustomobject]@{fresh_read_entries=$fresh.Count;prior_reuse=$reuse.Count;claims=$claims.Count;reviewer_repairs=0;status='CHECKPOINT'}|ConvertTo-Json
