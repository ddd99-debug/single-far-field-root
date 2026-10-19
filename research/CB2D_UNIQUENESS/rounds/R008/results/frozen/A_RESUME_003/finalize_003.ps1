$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path.TrimEnd([IO.Path]::DirectorySeparatorChar)
$outRel = 'results/R008_A'
$refRel = 'data/cb2d/CB2D-R001-20261016.refs/'
$utf8 = New-Object System.Text.UTF8Encoding($false)
function SafePath([string]$rel) {
  $p = [IO.Path]::GetFullPath((Join-Path $taskRoot $rel))
  if (-not $p.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $rel" }
  return $p
}
function SaveNew([string]$rel,[string]$content) {
  $p=SafePath $rel
  if (Test-Path -LiteralPath $p) { throw "Refusing overwrite: $rel" }
  $stream=[IO.File]::Open($p,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
  try { $bytes=$utf8.GetBytes($content); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
function HashOf([string]$rel) { return (Get-FileHash -LiteralPath (SafePath $rel) -Algorithm SHA256).Hash.ToLower() }
function JsonNew([string]$rel,$obj) { SaveNew $rel (($obj | ConvertTo-Json -Depth 30) + "`n") }
$stamp=[DateTime]::UtcNow.ToString('o')
$oldLedger=Get-Content -LiteralPath (SafePath "$outRel/READ_LEDGER_001.json") -Raw | ConvertFrom-Json
$index=Get-Content -LiteralPath (SafePath 'input/R007_EXACT_INPUTS.json') -Raw | ConvertFrom-Json
$binding=Get-Content -LiteralPath (SafePath 'input/PROJECT_BINDING.json') -Raw | ConvertFrom-Json
$clock=Get-Content -LiteralPath (SafePath 'input/RUN_CLOCK.json') -Raw | ConvertFrom-Json
if ($binding.activation_id -ne 'CB2D-R008-20261019T012024Z-5719b519') { throw 'Activation mismatch' }
if ($binding.problem_sha256 -ne (HashOf 'data/cb2d/CB2D-R001-20261016.md')) { throw 'Problem hash mismatch' }
if ($clock.hard_end_epoch -ne 1792394424.343136) { throw 'Clock changed' }

$items=@(
  @('input/RESUMPTION_AUTHORIZATION_001.md','full_read_resumption','operational authorization; no mathematical premise'),
  @('input/NEXT_TASK.md','full_read_resumption','task; later user instruction controls operations'),
  @('input/PROJECT_BINDING.json','full_read_resumption','same activation/problem binding'),
  @('input/RUN_CLOCK.json','full_read_resumption','unchanged absolute clock'),
  @('data/cb2d/CB2D-R001-20261016.md','full_read_resumption','exact original theorem and source normalization'),
  @(($refRel+'R007/REPORT.md'),'full_read_same_A003_before_interruption','fixed R007 result scope'),
  @(($refRel+'R007/PROOF_INVENTORY.md'),'full_read_same_A003_before_interruption','inventory only; no label replaces proof'),
  @(($refRel+'R007/REVIEW_SCOPE.md'),'full_read_same_A003_before_interruption','exact prior review boundaries'),
  @(($refRel+'R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md'),'full_read_same_A003_before_interruption_with_targeted_resumption_recheck','bearing Delta!=0 full-history theorem and actual densities'),
  @(($refRel+'R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md'),'full_read_same_A003_before_interruption','actual first report covers exact frozen B002 only'),
  @(($refRel+'R007/results/frozen/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md'),'full_read_same_A003_before_interruption_with_targeted_resumption_recheck','bearing explicitly open-arc P!=0 theorem only'),
  @(($refRel+'R007/results/frozen/C_SINGULAR_004/FIRST_REPORT_004.md'),'full_read_same_A003_before_interruption_with_targeted_resumption_recheck','actual first report covers exact frozen R007 A004 only'),
  @(($refRel+'R007/results/frozen/B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md'),'full_read_same_A003_before_interruption_with_targeted_resumption_recheck','bearing complete source splitting and smooth trace proof; no inherited C005 label'),
  @(($refRel+'R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md'),'full_read_A003_and_resumption','bearing exact source jumps and all reference terms'),
  @(($refRel+'R002/results/math/M_GLOBAL_LOG_LIFT_004.md'),'full_read_A003_and_resumption','bearing original S, R, determinant and ambient compact properness'),
  @(($refRel+'R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md'),'prior_same_session_full_read_hash_reused','bearing original complete source normalization'),
  @(($refRel+'R002/results/lanes/I/INTERFACE_CHECK.md'),'prior_same_session_full_read_hash_reused','bearing original source/outer-wall interface'),
  @(($refRel+'R005/results/reviews/corner_scope/frozen/DEPENDENCIES.md'),'prior_same_session_full_read_hash_reused','scope fence; no positive-mass premise in A004-R'),
  @(($refRel+'R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md'),'prior_same_session_full_read_hash_reused','scope fence only; not new acceptance'),
  @(($refRel+'R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md'),'prior_same_session_full_read_hash_reused','same-source/S/original-mu scope retained; not new layer-bound premise'),
  @('results/R008_A/A002_GLOBAL_DEFECT_CORRECTION.md','full_read_same_A003_before_interruption','previous author corner constraints; withdrawn A001 claims remain withdrawn'),
  @('results/R008_A/RESULT_002.md','full_read_same_A003_before_interruption','previous checkpoint scope'),
  @('results/R008_A/A003_FULL_DERIVATION.md','full_read_resumption','interrupted author manuscript, corrected only in new A004'),
  @('results/R008_A/A003_PHASE_LOCKING_CHECK.md','full_read_resumption','conditional actual endpoint source constraint'),
  @('results/R008_A/A003_RESEARCH_LOG.md','full_read_resumption','historical live route and failure; overstrong forcing wording corrected by A004'),
  @('.agents/skills/direct-proving/SKILL.md','full_read_A003_and_resumption','local workflow only'),
  @('.agents/skills/construct-counterexamples/SKILL.md','full_read_A003_and_resumption','local workflow only'),
  @('.agents/skills/obtain-immediate-conclusions/SKILL.md','prior_same_session_full_read_hash_reused','local workflow only'),
  @('.agents/skills/search-math-results/SKILL.md','prior_same_session_full_read_hash_reused','local workflow only'),
  @('input/R007_EXACT_INPUTS.json','machine_metadata_read','fixed input index, not a proof-body read'),
  @('results/R008_A/READ_LEDGER_001.json','machine_metadata_read','earlier full-read provenance; not new blanket historical reading')
)
$entries=@()
foreach($it in $items) {
  $rel=[string]$it[0]; $p=SafePath $rel
  $actual=HashOf $rel; $expected=$null; $commit=$null
  if ($rel.StartsWith($refRel+'R007/')) {
    $short=$rel.Substring($refRel.Length)
    $found=@($index.files | Where-Object { $_.path -eq $short })
    if($found.Count -ne 1){throw "Missing exact R007 index: $short"}
    $expected=$found[0].sha256; $commit=$found[0].fixed_commit
    if((Get-Item -LiteralPath $p).Length -ne $found[0].bytes){throw "Fixed byte-count mismatch: $rel"}
  } else {
    $prior=@($oldLedger.entries | Where-Object { $_.path -eq $rel })
    if($prior.Count -eq 1){$expected=$prior[0].sha256}
  }
  if($expected -and $actual -ne $expected){throw "Input hash mismatch: $rel"}
  if($it[1] -eq 'prior_same_session_full_read_hash_reused') {
    if($prior.Count -ne 1 -or $prior[0].read_mode -ne 'full_body_read'){throw "Unpaid prior full read: $rel"}
  }
  $lineCount=[IO.File]::ReadAllLines($p).Length
  $ranges=@(); if($it[1] -ne 'machine_metadata_read'){$ranges=@(1,$lineCount)}
  $entries += [ordered]@{path=$rel;bytes=(Get-Item -LiteralPath $p).Length;lines=$lineCount;sha256=$actual;read_mode=$it[1];full_body_ranges=$ranges;purpose=$it[2];expected_sha256=$expected;fixed_commit=$commit;hash_match=($null -eq $expected -or $actual -eq $expected)}
}

$oldPreservation=@()
foreach($line in [IO.File]::ReadAllLines((SafePath "$outRel/CHECKSUMS.sha256"))) {
  if($line -match '^([0-9a-f]{64})\s+(.+)$') {
    $expected=$Matches[1]; $rel=$Matches[2].Replace('\','/')
    if($rel.StartsWith('results/R008_A/')) {
      $actual=HashOf $rel
      $oldPreservation += [ordered]@{path=$rel;expected_sha256=$expected;actual_sha256=$actual;unchanged=($actual -eq $expected)}
      if($actual -ne $expected){throw "Historical result modified: $rel"}
    }
  }
}
if((HashOf "$outRel/A003_FULL_DERIVATION.md") -ne '76ad878d1b7f8d359877ca699b010336d44c785a932b3af3ad9377d6eb77578f'){throw 'Interrupted A003 body modified'}
$interruptedHashes=@()
foreach($rel in @("$outRel/A003_FULL_DERIVATION.md","$outRel/A003_PHASE_LOCKING_CHECK.md","$outRel/A003_RESEARCH_LOG.md","$outRel/SEARCH_A003_WEB_RAW.json")) {
  $interruptedHashes += [ordered]@{path=$rel;bytes=(Get-Item -LiteralPath (SafePath $rel)).Length;sha256=(HashOf $rel);no_write_performed_by_resumption=$true}
}

$ledger=[ordered]@{round='R008';role='A';problem_id=$binding.problem_id;recorded_utc=$stamp;baseline=$binding.baseline;activation_id=$binding.activation_id;current_result="$outRel/RESULT_003.md";current_manuscript="$outRel/A004_FULL_DERIVATION.md";entries=$entries;scope_notes=@(
  'Prior whole bodies are reused only where a same-session full read and matching hash are recorded. No new blanket historical reread.',
  'Initial combined outputs occasionally truncated; complete A003 pre-interruption chunk reads paid the full B002/R1, R007 A004/C004 and B003 bodies. Resumption targeted reads are checks, not substitutes for those complete reads.',
  'The interrupted attempted call at about 02:25 did not read its intended files and contributes no read claim.',
  'MAIN005 was read in A001 but is not a premise of this result. R005 C is retained only in its old same-source/S/original-mu scope; no new full independent re-audit is asserted.',
  'Old first reports cover their exact old bodies, not A003/A004 or the new confluence.',
  'No outside-cwd read, no new external theorem imported, and no verifier submitted. All source densities are original actual densities.'
)}
JsonNew "$outRel/READ_LEDGER_003.json" $ledger

$state=[ordered]@{terminal_verdict='CHECKPOINT';round='R008';role='A';RH_MODE='RETHLAS_ONLY';problem_id=$binding.problem_id;activation_id=$binding.activation_id;T0_utc=$binding.T0_utc;HARD_END_utc=$binding.HARD_END_utc;recorded_utc=$stamp;requested_model='gpt-6-astra';requested_reasoning='ultra';backend_identity='UNKNOWN';current_result="$outRel/RESULT_003.md";manuscript_revision='A004';current_manuscript="$outRel/A004_FULL_DERIVATION.md";self_check="$outRel/SELF_CHECK_003.md";dependency_graph="$outRel/DEPENDENCY_GRAPH_003.mmd";canonical_state_modified=$false;old_bytes_preserved=$true;interrupted_draft_accepted=$false;independent_acceptance=$false;proposed_claims=@(
  [ordered]@{id='A004-R';status='AUTHOR_DERIVATION_PENDING_ORIGINAL_MAIN';statement='Under the original hypothetical strictly nested pair and same S, no actual interior sequence has a finite corner base limit, unbounded |R| and H_z H_w nonzero.';dependencies='Exact source proofs, same-S first exit, one-coordinate comparison, Delta fork, fixed-unit-plane phase and explicitly open-arc P!=0 continuation';scope='Regular finite-corner high-layer accumulation only'},
  [ordered]@{id='A004-PHASE';status='AUTHOR_CONDITIONAL_CONSEQUENCE';statement='On the interval forced by the alleged high-layer family, q H#_w-barq H_w=0 and hence q h_ent=barq on the shared H-zero branch.';scope='Not arbitrary endpoints, not second-endpoint cancellation, not all original mu'}
);corrections=@([ordered]@{old='A003 Sections 1,9 and live-log categorical wording';issue='Unproved universal nonzero-forcing assertion';new='Retained exact forcing; neither vanishing nor universal nonvanishing established. Frozen originals preserved; A004 corrects scope.'});failed_routes=@([ordered]@{id='FAIL-003-PDE';first_unsupported_line='W=0 on a common zero branch implies homogeneous Helmholtz equation and zero Cauchy data';status='DERIVATION_BLOCKED_NOT_ORIGINAL_SOURCE_REFUTATION'});new_domain_join='Fix one analytic t* and its radius before selecting a tail of the original sequence. Nonempty open overlaps O_j need no common size; identity is used before common-w comparison.';first_open_arrow='Complete original two-wall source and actual same-S return/cut/layer relations imply zero ORIGINAL mu mass of regular mixed Delta!=0 arrivals.';four_layers=[ordered]@{M='UNPROVED';N2='UNPROVED';X2='UNPROVED';original_problem='UNPROVED'};retained_alternatives=@('bounded-layer actual mixed collars','critical finite corners','singular/nonregular arrivals','coordinate infinity','all actual cuts, returns and integers','resonant kernels and hidden fluid');whole_target_blueprint=$false;whole_target_verifier_called=$false;new_models_or_agents=$false;Goal_or_Git_or_service_or_config_actions=$false;mathematical_rejection=$false;R008_closed=$false;operational_provenance='Resumption and outer Goal restoration are user-reported and locally authorized; A did not inspect outside-workspace interruption logs or operate controls.'}
JsonNew "$outRel/STATE_DELTA_003.json" $state

$rawLines=New-Object System.Collections.Generic.List[string]
$memoryFiles=@('events.jsonl','proof_steps.jsonl','failed_paths.jsonl','counterexamples.jsonl','subgoals.jsonl','branch_states.jsonl')
foreach($name in $memoryFiles) {
  $p=SafePath ('memory/cb2d/CB2D-R001-20261016/'+$name)
  foreach($line in [IO.File]::ReadLines($p)) {
    if($line -match 'R008_A00[34]' -or ($line -match 'A004_FULL_DERIVATION.md' -and $line -match 'R008_A_original_mu')) {
      $null=$line | ConvertFrom-Json
      $rawLines.Add($line)
    }
  }
}
SaveNew "$outRel/NATIVE_MEMORY_SNAPSHOT_003.jsonl" (($rawLines -join "`n")+"`n")
$search=[ordered]@{recorded_utc=$stamp;purpose='General mathematics grounding only; no private proof sent and no external result imported';native_query='Solutions of two variable Helmholtz equation common noncharacteristic nodal curve quotient equation boundary Cauchy data unique continuation smooth domain';native_result_ids=@('arXiv:1911.10192, Corollary 2.1','arXiv:2110.02205, Theorem 8.2','arXiv:2207.10554, Theorem 1.11');native_raw_saved=$false;native_scope='Returned topics did not supply an applicable complete original-source theorem; this is a descriptive retrieval log, not fabricated raw output';web_raw='results/R008_A/SEARCH_A003_WEB_RAW.json';web_query='Helmholtz equation analytic boundary Cauchy data analytic continuation nodal curves';imported_theorems=@();publications_used_as_black_boxes=@();external_downloads_this_segment=@()}
JsonNew "$outRel/SEARCH_LOG_003.json" $search
$integrity=[ordered]@{recorded_utc=$stamp;workspace=$taskRoot;all_paths_inside_workspace=$true;fixed_R007_read_inputs_match=$true;old_result_manifest_checks=$oldPreservation;interrupted_originals=$interruptedHashes;old_native_memory_manifest_note='Native memory was legitimately appended. Old mutable-channel hashes are historical snapshots and are not expected to equal current hashes. NATIVE_MEMORY_SNAPSHOT_003 is a new immutable selection of actual native envelopes.';native_selected_records=$rawLines.Count;scope='File/metadata integrity only, not mathematical verification';current_manuscript_sha256=(HashOf "$outRel/A004_FULL_DERIVATION.md");old_A003_sha256=(HashOf "$outRel/A003_FULL_DERIVATION.md")}
JsonNew "$outRel/INTEGRITY_003.json" $integrity

$manifestFiles=@(
  "$outRel/A003_FULL_DERIVATION.md", "$outRel/A003_PHASE_LOCKING_CHECK.md", "$outRel/A003_RESEARCH_LOG.md",
  "$outRel/A004_FULL_DERIVATION.md", "$outRel/RESULT_003.md", "$outRel/SELF_CHECK_003.md",
  "$outRel/READ_LEDGER_003.json", "$outRel/STATE_DELTA_003.json", "$outRel/DEPENDENCY_GRAPH_003.mmd",
  "$outRel/NATIVE_MEMORY_SNAPSHOT_003.jsonl", "$outRel/SEARCH_LOG_003.json", "$outRel/SEARCH_A003_WEB_RAW.json",
  "$outRel/INTEGRITY_003.json", "$outRel/write_A004_revision.ps1", "$outRel/finalize_003.ps1"
)
$manifest=@(); foreach($rel in $manifestFiles){$manifest += ((HashOf $rel)+'  '+$rel)}
SaveNew "$outRel/CHECKSUMS_003.sha256" (($manifest -join "`n")+"`n")
foreach($rel in @("$outRel/READ_LEDGER_003.json","$outRel/STATE_DELTA_003.json","$outRel/INTEGRITY_003.json","$outRel/SEARCH_LOG_003.json")) { $null=Get-Content -LiteralPath (SafePath $rel) -Raw | ConvertFrom-Json }
foreach($line in $manifest){if($line -match '^([0-9a-f]{64})\s+(.+)$'){if((HashOf $Matches[2]) -ne $Matches[1]){throw 'New manifest readback mismatch'}}}
[ordered]@{result='PASS';recorded_utc=$stamp;ledger_entries=$entries.Count;old_result_files_preserved=$oldPreservation.Count;native_selected_records=$rawLines.Count;manifest_entries=$manifestFiles.Count;manifest_sha256=(HashOf "$outRel/CHECKSUMS_003.sha256");manuscript_sha256=(HashOf "$outRel/A004_FULL_DERIVATION.md");terminal_verdict='CHECKPOINT'} | ConvertTo-Json
