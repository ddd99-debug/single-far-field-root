$ErrorActionPreference='Stop'
$stage='results/cb2d/CB2D-R001-20261016/MAIN002'
$base='input/inbox/CONFLUENCE_001/'
$now=[DateTime]::UtcNow.ToString('o')
$entries=[System.Collections.Generic.List[object]]::new()
function Record-Read([string]$path,[string]$scope,[string]$use,[string]$kind='CURRENT_STAGE_FULL_READ') {
  $f=Get-Item -LiteralPath $path
  $entries.Add([ordered]@{path=$path.Replace('\','/');sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();bytes=$f.Length;scope=$scope;reading_kind=$kind;use=$use;execution='NONE unless separately stated in administrative execution notes'})
}
Record-Read 'input/RUN_CLOCK.json' 'FULL' 'Unchanged current R017 clock'
Record-Read 'input/PROJECT_BINDING.json' 'FULL' 'Supplied original main/problem/activation binding; no external control claim'
Record-Read 'input/TASK.md' 'FULL' 'Current task, exact target and authority'
Record-Read 'input/MATH_TARGETS.md' 'FULL' 'All-geometry N2[2], complete kernel and physical conditions'
Record-Read 'input/USER_REQUEST.md' 'FULL' 'Current human authority'
Record-Read '.agents/skills/direct-proving/SKILL.md' 'FULL' 'Direct cross-draft screening; prohibited memory steps overridden'
Record-Read '.agents/skills/identify-key-failures/SKILL.md' 'FULL' 'Explicit failure synthesis in fixed files; prohibited memory steps overridden'

$full=@(
 @('P_001/P001/PERSONAL_DERIVATION.md','Complete P proof: translation matrix, full source measure, diagnostic, old analyticity and reflection scope'),
 @('P_001/P001/RESULT.md','P claim/limitation and stage boundary'),
 @('P_001/P001/AUTHOR_SELF_CHECK.md','Author self-check, not independent review'),
 @('P_001/P001/READ_LEDGER.md','Actual author reading limitations; does not substitute for main proof reading'),
 @('P_001/FROZEN_MANIFEST.json','Complete supplied byte binding'),
 @('C_001/C001/PERSONAL_DERIVATION.md','Complete C proof: conformal and shear body defects, scalar repair, geometry, physical response and open continuation'),
 @('C_001/C001/RESULT.md','C scope and numerical status'),
 @('C_001/C001/CLAIMS_AND_SCOPE.md','Exact C hypotheses and unproved gates'),
 @('C_001/C001/NUMERICAL_EVIDENCE.md','Complete numerical evidence explanation, error boundaries and all-mode limitations'),
 @('C_001/C001/FAILURES_AND_LIMITS.md','C failed paths and unproved continuum/inverse/spectrum'),
 @('C_001/C001/NUMERICAL_SUMMARY.json','Full supplied scalar comparison summary; not a validation'),
 @('C_001/C001/SOURCE_VERSION_HISTORY.md','Executed versus retrospectively reconstructed source versions'),
 @('C_001/C001/SOURCES.md','C source applicability and exact imported special-function scope; no external theorem newly imported by main'),
 @('C_001/C001/physical_probe.js','Full current numerical source read; not executed, no interval certificate inferred'),
 @('C_001/C001/physical_step.js','Full finite-step source read; correct actual two-field comparison and real controls; not executed'),
 @('C_001/C001/run_physical_step_2048.log','Full actual supplied run stdout, discovery only'),
 @('C_001/FROZEN_MANIFEST.json','Complete supplied byte binding'),
 @('R_001/R001/PERSONAL_DERIVATION.md','Complete R proof: full interface, local tests, corrected time reversal, nonphysical operator diagnostic'),
 @('R_001/R001/FIRST_REPORT.md','Actual first-report boundary; not self-acceptance of new R proof'),
 @('R_001/R001/RESULT.md','R conclusions and limitations'),
 @('R_001/R001/SOURCE_LOG.md','Actual external search and execution failures; no replay'),
 @('R_001/FROZEN_MANIFEST.json','Complete supplied byte binding'),
 @('R002/TARGETED_REVIEW.md','Complete actual narrow nonauthor reconstruction; read untruncated again after an earlier large batch'),
 @('R002/FIRST_REPORT.md','Actual frozen first verdict and scope'),
 @('R002/RESULT.md','Narrow final disposition and exclusions'),
 @('R002/TARGET_HASHES.json','Exact reviewed proposal and historical duplicate bindings'),
 @('R002/FAILURE_RECORD.json','No new computational replay; preserved missing/failed executions'),
 @('R002/READ_LEDGER.json','Exact reviewer proof-read versus earlier-hash boundaries'),
 @('R002/MANIFEST.json','Complete reviewer freeze metadata'),
 @('COORDINATOR_ANTIPODAL_SCREEN_001.md','Full exact screen; personal check plus R002 scope'),
 @('R016_SYMMETRY_RANK.md','Full historical duplicate-scope note; no extension to arbitrary geometry'),
 @('R002_INTERFACE_CHECK.md','Full old endpoint/source and outer-analyticity proof; P analyticity is duplicate'),
 @('COORDINATOR_FIXED_OUTER_DIAGNOSTIC_002.md','Full author diagnostic read; no second material and not a new carrying theorem')
)
foreach($item in $full){Record-Read ($base+$item[0]) 'FULL' $item[1]}
Record-Read ($base+'C_001/C001/raw_physical_step_2048.json') 'PARTIAL: top-level status,timestamp,N,beta,gamma,inclusion_margin,physical_before,physical_after,predicted_change,actual_change,full_source_error_bound,full_annular_kernel,GL2_source_residual,continuation_inverse_radius' 'Actual scalar evidence parsed from full frozen file; density/F arrays byte-bound only, not read or validated' 'CURRENT_PARTIAL_STRUCTURED_READ'

$old=Get-Content -Raw 'results/cb2d/CB2D-R001-20261016/READ_LEDGER_001.json' | ConvertFrom-Json
$reuse=@('AGENTS.md','data/cb2d/CB2D-R001-20261016.md','data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md','data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md','data/cb2d/CB2D-R001-20261016.refs/R015_MAIN004.md','data/cb2d/CB2D-R001-20261016.refs/R016_REPORT.md','data/cb2d/CB2D-R001-20261016.refs/R016_PROOF_INVENTORY.md','data/cb2d/CB2D-R001-20261016.refs/R016_REVIEW_SCOPE.md','.agents/skills/construct-counterexamples/SKILL.md')
foreach($path in $reuse){
  $prior=$old.files | Where-Object {$_.path -eq $path}
  $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  if(-not $prior -or $prior.sha256 -ne $hash){throw ('Prior read identity mismatch: '+$path)}
  $current=if($path -eq 'AGENTS.md'){'Last 26 lines current overlay read; earlier whole file reused'}else{'No new full body read'}
  Record-Read $path ('PRIOR_FULL_READING_REUSED_BY_EXACT_HASH. '+$current) ('MAIN001 ledger scope: '+$prior.dependency_use) 'VERIFIED_PRIOR_SESSION_READING_REUSE'
}
Record-Read 'results/cb2d/CB2D-R001-20261016/READ_LEDGER_001.json' 'FULL METADATA' 'Actual prior reading evidence and unchanged scope'
Record-Read 'results/cb2d/CB2D-R001-20261016/PERSONAL_DERIVATION_001.md' 'PRIOR_FULL_AUTHORED_BODY_REUSED_BY_HASH; current rg-displayed source/mass/optical context fragments within lines 218-410, NOT a contiguous full reread of that interval' 'Unchanged MAIN001 full derivation; full source/finite scaling closure, not independent acceptance' 'VERIFIED_PRIOR_AUTHORED_BODY_REUSE_WITH_TARGETED_REREAD'
$ledger=[ordered]@{stage='R017_MAIN002';recorded_utc=$now;problem_id='cb2d/CB2D-R001-20261016';entries=$entries;read_rule='FULL means actual text read, not byte acquisition. Raw arrays not counted as full reading. Manifests bind all supplied files separately.';limitations=@('An initial parallel three-proof output was truncated; each of P/C/R was individually fully read afterward.','A later aggregate review read was supplemented by complete untruncated TARGETED_REVIEW and FIRST_REPORT reads.','No external workspace, memory store or internal deliberation transcript read.','No C numerical source replay; no failed optional algebra command or historical EPERM replay.','No imported external theorem or new web retrieval in this stage.','Supplied author/reviewer reading claims do not become main reading by citation.','The remaining manifest-bound files are byte checks only, not claimed full reads.')}
$ledger | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath "$stage/READ_LEDGER.json" -Encoding utf8NoBOM

$state=[ordered]@{stage='R017_MAIN002';at_utc=$now;verdict='CHECKPOINT';main_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation='CB2D-R017-20261021T073820Z-74452e8e';hard_end='2026-10-21T13:38:20Z';requested_model='gpt-6-astra';requested_effort='ultra';backend_weights='UNKNOWN';new_main_claim_level='D_AUTHOR_RESEARCH';U='UNPROVED';B='NOT_CONSTRUCTED';N_certified_near_root='NONE';P_promotable_terminal_progress='NOT_CLAIMED';N2_rank2='UNPROVED outside limited scoped screens';N2='UNPROVED';X2='UNPROVED';X0='UNPROVED';M='UNPROVED';new_main_individual_pair_exclusions=0;strongest_relations=@('M_Sigma(h)=M_Gamma(h)-transpose(M_Gamma(-h)); actual zero extension and translated inner source retained','R_lambda=(lambda^2-k^2)W(lambda theta)-DeltaQ_D+DeltaQ_Omega; both recomputed complete original sources retained','Equation 5.7: exact compatibility of complete angular source changes with old mass/source budget');reviewed_scope_retained='Only coordinator common antipodal-isometry rank-at-least-four screen, with one R002 scoped nonauthor analytical review';incoming_C_numerics='AUTHOR_DISCOVERY, no continuum/source/spectral/inverse certificate';first_open_arrow='Exclude or realize original whole-wall GL2 source matching outside reviewed symmetry subclass; neither translating nor detuning permits deleting its exact compensation.';single_next_decision='Limited DROP of translation/detuning rank route as standalone terminal mechanism; next nonleading keep/drop challenge of exact compensation, not whole-round stop';native_memory='NOT_ATTEMPTED_PRIOR_DENIALS_PRESERVED';whole_verifier='NOT_INVOKED';control_actions='NONE';old_files='UNCHANGED';physical_invariants='Original fixed k,d, unit p, both phases, actual sources, complete walls/kernels/regular tails, normal zeros and hidden X2 fluids retained'}
$state | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath "$stage/STATE_DELTA.json" -Encoding utf8NoBOM

$fail=[ordered]@{at_utc=$now;stage='R017_MAIN002';mathematical_failures=@([ordered]@{id='translation_rank';attempt='Use positive finite translation matrix and complete rank-two kernel to force contradiction';first_unsupported_line='Place translated physical fields in fixed homogeneous Dirichlet kernel';paid_remainder='Both old inner traces plus translated q source sheet, equation 3.1';countertest='Distinct translates of one nonzero compact eigenfunction are linearly independent; they have changed supports/traces';scope='No original physical counterpair claimed'},[ordered]@{id='off_circle_to_dilation';attempt='Turn frozen source off-circle sign change into independent mismatch under finite physical scaling';first_unsupported_line='Set DeltaQ_D-DeltaQ_Omega to zero or give it an unproved sign';paid_remainder='Whole angular actual source update in 5.5, actual outer Cauchy and mass terms in 5.7';scope='Exact original physical deformation, no extra physical input'});tool_notes=@('verify_inputs.ps1 completed and saved actual hash JSON. Initial Select-Object on its ordered dictionary displayed null summary fields; reading back saved JSON correctly showed all_match=true, 103 bound files and unchanged MAIN001. This was formatting, not a denied action.','No numerical evaluator or independent certificate replay was run.','No current approval denial occurred. Historical EPERM and empty optional checker outputs remain unreplayed and are not recast as mathematical refutations.');no_goal_or_control_action=$true}
$fail | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath "$stage/FAILURES.json" -Encoding utf8NoBOM
[pscustomobject]@{utc=$now;read_entries=$entries.Count;state='CHECKPOINT';next='Limited route DROP; stage only'} | ConvertTo-Json
