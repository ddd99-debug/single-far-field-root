$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$outputRoot = Join-Path $workspaceRoot 'results/R015_P'
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne [IO.Path]::GetFullPath($outputRoot)) {
    throw 'Run from the P workspace; this script writes only its own result directory.'
}
function Get-Receipt([string]$relativePath) {
    $item = Get-Item -LiteralPath (Join-Path $workspaceRoot $relativePath)
    [ordered]@{path=$relativePath; bytes=$item.Length; sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $item.FullName).Hash.ToLowerInvariant()}
}

$oldManifest = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'CHECKSUMS_001.json') | ConvertFrom-Json
$preservation = @()
foreach ($entry in $oldManifest.files) {
    $receipt = Get-Receipt ('results/R015_P/' + $entry.path)
    $ok = $receipt.sha256 -eq $entry.sha256 -and $receipt.bytes -eq $entry.bytes
    $preservation += [ordered]@{path=$entry.path; expected_sha256=$entry.sha256; actual_sha256=$receipt.sha256; matches=$ok}
    if (-not $ok) { throw ('P001 preservation check failed: ' + $entry.path) }
}

$priorReads = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'READ_LEDGER_001.json') | ConvertFrom-Json
$samePacket = @()
foreach ($name in @('AGENTS.md','input/TASK.md','input/SOURCE_MAP.json')) {
    $old = $priorReads.local_reads | Where-Object path -eq $name
    $now = Get-Receipt $name
    $ok = $old.sha256 -eq $now.sha256
    $samePacket += [ordered]@{path=$name; unchanged_from_P001=$ok; sha256=$now.sha256}
    if (-not $ok) { throw ('An inherited contract changed and needs a fresh read: ' + $name) }
}

$freeze = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'FIRST_FREEZE_002.json') | ConvertFrom-Json
$draftReceipt = Get-Receipt 'results/R015_P/PERSONAL_DERIVATION_002.md'
if ($draftReceipt.sha256 -ne $freeze.sha256) { throw 'P002 frozen derivation changed.' }
$binding = Get-Content -Raw -LiteralPath (Join-Path $workspaceRoot 'input/PROJECT_BINDING.json') | ConvertFrom-Json
$problem = Get-Receipt 'data/cb2d/CB2D-R001-20261016.md'
if ($problem.sha256 -ne $binding.problem_sha256) { throw 'Problem hash binding failed.' }

$specs = @(
    @('AGENTS.md','complete in P001; unchanged hash verified in P002','Current contract also supplied in the user message; no new archival or service permissions inferred.',$false),
    @('input/USER_REQUEST.md','complete in P002','Current original-p authorization; no clock reset.',$false),
    @('input/TASK.md','complete in P001; partial repeat in P002','Repeated combined output was truncated; not claiming a new full read. Unchanged hash verified.',$false),
    @('input/MATH_AND_ASSESSMENT.md','complete in P002 and P001','Prior result scope and current nonlinear standards; no prior numerical result imported.',$false),
    @('input/PROJECT_BINDING.json','complete in P002','Original identity and problem hash; not a live Goal or Git readback.',$false),
    @('input/RUN_CLOCK.json','complete in P002','Unchanged six-hour deadline and original activation.',$false),
    @('input/SOURCE_MAP.json','complete in P001; unchanged hash verified in P002','Source provenance carried from prior stage; no whole archive rebuilt.',$false),
    @('data/cb2d/CB2D-R001-20261016.md','complete in P002','Authoritative physics and full geometric class; direction-only restriction superseded by current user.',$true),
    @('input/inbox/R_001/RESULT_001.md','complete in P002','Author status and exact scope; no independent acceptance inherited.',$false),
    @('input/inbox/R_001/FIRST_REPORT_001.md','complete in P002','First-freeze context and standard interface limitations.',$false),
    @('input/inbox/R_001/TARGETED_CHALLENGE_001.md','complete in P002','Read lines 1-207, 208-449, 450-737 and overlapping final 45 lines. Sections 5-8 carry only the optional exact Schur/source cross-connection. Other sections read for scope.',$true),
    @('results/R015_P/PERSONAL_DERIVATION_001.md','authored and frozen in P001; selected sections reread in P002','Section 7 completely reread, including the all-mode normalization and anti-linear phase formulas. Other P001 claims not promoted.',$true),
    @('results/R015_P/SCOPE_CLARIFICATION_001.md','complete in P002','No automatic incoming distribution growth, continuation, or l2 property for arbitrary kernel modes.',$true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_BOUNDARY_ORDER.md','complete in P002','Self-contained weighted frequency proof and planar Helmholtz lift; no need to rebuild its historical archive.',$true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_GEOMETRY.md','complete in P002','Sections 3-8: accessible transverse finite hull and strict nesting alternative; BO supplied by preceding file.',$true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_ACTIVE_CELLS.md','complete in P002','Complete Q_j and all hidden fluid; finite Lipschitz cells with angles in (0,pi); full hull source.',$true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md','complete in P002','Optical constant and source normalization carry; translation-rotation theorem not used as exclusion.',$true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md','complete in P002','Historical BO wording and real-phase scope correction.',$true),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md','complete in P002; previously used in P001','Direct-user ban overrides memory/search-service instructions; derivations saved in requested files.',$false),
    @('.agents/skills/construct-counterexamples/SKILL.md','complete in P002; previously used in P001','Used for incoming-sign and full radiation-kernel counterchecks; no original counterpair claimed.',$false),
    @('results/R015_P/READ_LEDGER_001.json','complete in P002','Prior complete reads and source scopes; no new mathematical authority from the ledger.',$false),
    @('results/R015_P/CHECKSUMS_001.json','complete in P002','All 11 listed prior artifact hashes checked; this old manifest itself was read only.',$false)
)
$reads = @()
foreach ($spec in $specs) {
    $receipt=Get-Receipt $spec[0]
    $reads += [ordered]@{path=$spec[0]; actual_read_status=$spec[1]; scope_and_use=$spec[2]; carrying=$spec[3]; bytes=$receipt.bytes; sha256=$receipt.sha256}
}
$ledger = [ordered]@{
    stage='P_002'; terminal_verdict='CHECKPOINT'; RH_MODE='RETHLAS_ONLY'; generated_at_utc=[DateTime]::UtcNow.ToString('o');
    problem_id=$binding.problem_id; problem_binding_verified=$true;
    requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; backend_weights='UNKNOWN';
    allowed_history='Own P001 plus supplied R001 author work and needed fixed local dependencies, all inside cwd.';
    current_R_author_draft_read=$true; current_C_draft_received_or_read=$false; total_blindness_claimed=$false;
    local_reads=$reads; inherited_packet_hash_checks=$samePacket;
    new_external_reads=@(); new_external_searches=@();
    previous_download_failure='Preserved in P001; not retried, bypassed, or reclassified.';
    no_new_external_theorem_imported=$true;
    deliberately_not_read_or_imported=@('Current C construction work','R014 MAIN005 mathematics','R014 seed executable certificate bodies','Other archive, outside files, Git, Goal, controller or service state');
    verification_scope='Exact local integer-polynomial replay only; no PDE verification, nonauthor rebuild, whole verifier, or Lean.';
    memory_services_or_nested_roles_used=$false; memory_persistence_claimed=$false
}
$ledger | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $outputRoot 'READ_LEDGER_002.json') -Encoding utf8

$graph = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'DEPENDENCY_GRAPH_002.json') | ConvertFrom-Json
$nodeIds=@($graph.nodes | ForEach-Object id)
foreach ($edge in $graph.edges) { if ($edge[0] -notin $nodeIds -or $edge[1] -notin $nodeIds) { throw 'Dependency graph has an unknown node.' } }
$replay = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'ALGEBRA_OUTPUT_002.json') | ConvertFrom-Json
if (-not $replay.all_passed) { throw 'Exact algebra replay reported a failure.' }
$required=@('PERSONAL_DERIVATION_002.md','RESULT_002.md','STATE_DELTA_002.md','DEPENDENCY_GRAPH_002.json','READ_LEDGER_002.json')
foreach ($name in $required) { if (-not (Test-Path -LiteralPath (Join-Path $outputRoot $name))) { throw ('Required file missing: '+$name) } }

$files=@()
$jsonChecks=@()
foreach ($item in (Get-ChildItem -LiteralPath $outputRoot -File | Where-Object { $_.Name -match '_002\.' -and $_.Name -ne 'CHECKSUMS_002.json' } | Sort-Object Name)) {
    if ($item.Extension -eq '.json') { $null=Get-Content -Raw -LiteralPath $item.FullName | ConvertFrom-Json; $jsonChecks += $item.Name }
    $files += [ordered]@{path=$item.Name; bytes=$item.Length; sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $item.FullName).Hash.ToLowerInvariant()}
}
$manifest=[ordered]@{
    stage='P_002'; terminal_verdict='CHECKPOINT'; generated_at_utc=[DateTime]::UtcNow.ToString('o'); algorithm='SHA256';
    base_directory='results/R015_P'; excludes=@('CHECKSUMS_002.json itself: no self-referential digest');
    frozen_derivation_unchanged=$true; original_problem_binding_verified=$true;
    P001_listed_artifacts_unchanged=$true; P001_preservation_checks=$preservation;
    old_checksum_manifest_read_only_receipt=(Get-Receipt 'results/R015_P/CHECKSUMS_001.json');
    inherited_packet_hash_checks=$samePacket; json_parse_checks=$jsonChecks;
    dependency_graph_nodes=$nodeIds.Count; dependency_graph_edges=$graph.edges.Count;
    algebra_predicates_passed=$replay.predicate_count;
    mathematics_verification='Author-only derivations; checksum, graph and polynomial checks are not mathematical acceptance.';
    stage_end_is_not_round_end=$true; hard_end_utc='2026-10-21T01:14:23Z'; files=$files
}
$manifest | ConvertTo-Json -Depth 14 | Set-Content -LiteralPath (Join-Path $outputRoot 'CHECKSUMS_002.json') -Encoding utf8
[ordered]@{stage='P_002'; stage_files_hashed=$files.Count; P001_files_preserved=$preservation.Count; read_records=$reads.Count; graph_edges=$graph.edges.Count; exact_algebra_predicates=$replay.predicate_count; first_freeze_unchanged=$true; problem_binding_verified=$true; final_verdict='CHECKPOINT'} | ConvertTo-Json
