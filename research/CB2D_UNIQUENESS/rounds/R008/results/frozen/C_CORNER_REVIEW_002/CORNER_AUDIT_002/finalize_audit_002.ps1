$ErrorActionPreference = 'Stop'
$auditRoot = (Get-Location).Path
$auditRel = 'results/R008_C/CORNER_AUDIT_002'
$auditDir = Join-Path $auditRoot $auditRel
$utf8 = New-Object System.Text.UTF8Encoding($false)
function Write-NewJson([string]$Name, $Value) {
    $target = Join-Path $auditDir $Name
    if (Test-Path -LiteralPath $target) { throw "Append-only collision: $Name" }
    [IO.File]::WriteAllText($target, ($Value | ConvertTo-Json -Depth 30), $utf8)
}
function File-Record([string]$Rel) {
    $full = [IO.Path]::GetFullPath((Join-Path $auditRoot $Rel))
    if (-not $full.StartsWith($auditRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $Rel" }
    $item = Get-Item -LiteralPath $full
    [pscustomobject]@{path=$Rel; bytes=$item.Length; sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLower()}
}

$freezeNames = @('FIRST_REPORT_002.md','REVIEW_SCOPE_002.md','BINDING_002.json','INDEPENDENT_RECONSTRUCTION_002.md')
$freezeRecords = @($freezeNames | ForEach-Object { File-Record "$auditRel/$_" })
Write-NewJson 'FIRST_REPORT_FREEZE_002.json' ([ordered]@{
    frozen_at_utc=(Get-Date).ToUniversalTime().ToString('o')
    evidence_level='AUDIT_FINDING_ONLY'
    role='same original C, nonauthor of the new R008 A004'
    before_any_author_response_or_other_new_review=$true
    immutable=$true
    files=$freezeRecords
})

$manifest = Get-Content -Raw input/frozen_A004_R008/FROZEN_MANIFEST.json | ConvertFrom-Json
$manifestRows = @(foreach ($entry in $manifest.files) {
    $actual = File-Record ('input/frozen_A004_R008/' + $entry.path)
    [pscustomobject]@{path=$actual.path; expected_sha256=$entry.sha256; actual_sha256=$actual.sha256; expected_bytes=$entry.bytes; actual_bytes=$actual.bytes; match=($actual.sha256 -eq $entry.sha256 -and $actual.bytes -eq $entry.bytes)}
})
if (@($manifestRows | Where-Object {-not $_.match}).Count) { throw 'Frozen input mismatch' }
Write-NewJson 'FROZEN_INPUT_CHECK_002.json' ([ordered]@{at_utc=(Get-Date).ToUniversalTime().ToString('o'); count=$manifestRows.Count; mismatches=0; metadata_is_not_proof_read=$true; records=$manifestRows})

$prior = Get-Content -Raw results/R008_C/READ_LEDGER_001.json | ConvertFrom-Json
$priorRows = @(foreach ($entry in $prior.read_entries) {
    $actual = File-Record $entry.path
    [pscustomobject]@{path=$entry.path; expected_sha256=$entry.sha256; actual_sha256=$actual.sha256; match=($actual.sha256 -eq $entry.sha256)}
})
if (@($priorRows | Where-Object {-not $_.match}).Count) { throw 'Prior reading hash changed' }
Write-NewJson 'PRIOR_READ_CHECK_002.json' ([ordered]@{at_utc=(Get-Date).ToUniversalTime().ToString('o'); count=$priorRows.Count; mismatches=0; records=$priorRows})

$ref = 'data/cb2d/CB2D-R001-20261016.refs/'
$packet = 'input/frozen_A004_R008/'
$spec = @(
    @('input/RESUMPTION_AUTHORIZATION_001.md','full_instruction_current','Operational correction only; unchanged T0 and deadline'),
    @('input/NEXT_TASK.md','full_instruction_current','Latest user instruction overrides old workflow and stop wording'),
    @('input/PROJECT_BINDING.json','full_metadata_current','Same activation, main and problem'),
    @('input/RUN_CLOCK.json','full_metadata_current','No reset or extension'),
    @('data/cb2d/CB2D-R001-20261016.md','full_body_current_and_prior','Exact original target and source normalization'),
    @(($packet+'FROZEN_MANIFEST.json'),'parsed_all_entries_current','All 36 hashes and bytes checked; source provenance paths not accessed'),
    @(($packet+'A004_FULL_DERIVATION.md'),'full_body_current','All 406 lines; initial truncated tail completed by dedicated ranges'),
    @(($packet+'RESULT_003.md'),'full_body_current','Author result and scope, not proof authority'),
    @(($packet+'SELF_CHECK_003.md'),'full_body_current','Author self-check, not prior acceptance'),
    @(($packet+'READ_LEDGER_003.json'),'full_metadata_current','Author dependency map; not borrowed as C read history'),
    @(($packet+'DEPENDENCY_GRAPH_003.mmd'),'full_metadata_current','Author dependency graph'),
    @(($packet+'A002_GLOBAL_DEFECT_CORRECTION.md'),'full_body_current','Only Sections 4-5 regular graph orientation/shared branch are bearing; other results not audited'),
    @(($packet+'A003_FULL_DERIVATION.md'),'selected_revision_ranges_only','Lines 1-35, 316-327, 335-362 and targeted search hits; truncated 328-334 not counted as full read; no historical acceptance'),
    @(($packet+'A003_PHASE_LOCKING_CHECK.md'),'full_body_current','Conditional phase-locking claim audited under same alleged family'),
    @(($packet+'A003_RESEARCH_LOG.md'),'full_body_current','Historical failed route; nonhomogeneity overclaim not adopted'),
    @(($ref+'R007/REPORT.md'),'own_prior_full_read_hash_reused','Background scope only; 29-entry own ledger hash check'),
    @(($ref+'R007/PROOF_INVENTORY.md'),'own_prior_full_read_hash_reused','Exact old version map'),
    @(($ref+'R007/REVIEW_SCOPE.md'),'own_prior_full_read_hash_reused','Old audit boundaries'),
    @(($ref+'R007/DEPENDENCIES.md'),'own_prior_full_read_hash_reused','Exact dependency interface'),
    @(($ref+'R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md'),'own_prior_full_read_hash_reused','Original actual source and radiation conventions; external provenance paths not accessed'),
    @(($ref+'R002/results/math/M_GLOBAL_LOG_LIFT_004.md'),'full_body_current','Actual D, S, H pairing, canonical R and ambient compact properness; no end theorem imported'),
    @(($ref+'R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md'),'full_body_current','Complete E/J/log and fixed plane; source normalization'),
    @(($ref+'R002/results/lanes/I/INTERFACE_CHECK.md'),'full_body_current','Outer analytic zero germ and smooth-wall Cauchy uniqueness; spectral parts read but not used to remove kernels'),
    @(($ref+'R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md'),'full_body_current_and_prior','All full jumps, corner formulas and source derivatives'),
    @(($ref+'R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md'),'full_body_current','Section 1 one-sided product regularity only; primitive/cubic claims not adopted'),
    @(($ref+'R007/results/frozen/A_002/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md'),'own_prior_full_read_hash_reused','Actual fixed reference domain; new argument reconstructed through full B003 splitting'),
    @(($ref+'R007/results/frozen/B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md'),'own_prior_full_read_hash_reused_with_current_bearing_reread','Current lines 79-280 completely rechecked; complete source splitting and uniform entire-coordinate traces; no C005 label used'),
    @(($ref+'R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md'),'own_prior_full_read_hash_reused_with_current_bearing_reread','Current lines 181-425 completely rechecked; full bounded history, boundary matching and actual densities reconstructed'),
    @(($ref+'R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md'),'own_prior_full_read_hash_reused_with_targeted_search','Exact B002 first report; current search is not a new full-body read'),
    @(($ref+'R007/results/frozen/R1_B_CONTINUATION_003/REVIEW_SCOPE_003.md'),'own_prior_full_read_hash_reused','Exact B002 first-report scope'),
    @(($ref+'R007/results/frozen/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md'),'full_body_current','All lines 1-740 read in consecutive complete chunks; only OPEN/P!=0 sector used'),
    @(($ref+'R007/results/frozen/C_SINGULAR_004/FIRST_REPORT_004.md'),'full_actual_first_report_current','All lines 1-549; exact old review read independently of author label'),
    @(($ref+'R007/results/frozen/C_SINGULAR_004/REVIEW_SCOPE_004.md'),'full_scope_current','Exact old first report boundary'),
    @('results/R008_C/READ_LEDGER_001.json','parsed_metadata_current','C own earlier exact full-reading evidence; no C proof used'),
    @('.agents/skills/direct-proving/SKILL.md','full_skill_prior_and_current','Local direct chain screening; no recursive agents invoked'),
    @('.agents/skills/construct-counterexamples/SKILL.md','full_skill_prior_and_current','Pure abstract falsification tests only'),
    @('.agents/skills/search-math-results/SKILL.md','own_prior_full_read_hash_reused','General mathematics only; no private text sent')
)
$readRows = @(foreach ($s in $spec) {
    $actual = File-Record $s[0]
    $reuse = $s[1] -like '*prior*'
    $oldEntry = @($prior.read_entries | Where-Object {$_.path -eq $s[0]})
    if ($reuse -and ($oldEntry.Count -ne 1 -or $oldEntry[0].sha256 -ne $actual.sha256)) { throw "Missing exact own prior reading: $($s[0])" }
    [pscustomobject]@{path=$actual.path;bytes=$actual.bytes;sha256=$actual.sha256;lines=@(Get-Content -LiteralPath $actual.path).Count;read_mode=$s[1];purpose=$s[2];own_prior_read_sha256=$(if($reuse){$oldEntry[0].sha256}else{$null});individual_read_timestamp=$null;timestamp_note='No invented per-file read times; tool transcript supplies ordering'}
})
Write-NewJson 'READ_LEDGER_002.json' ([ordered]@{
    role='original C'; RH_MODE='AUDIT_RH'; problem_id='cb2d/CB2D-R001-20261016'
    activation_id='CB2D-R008-20261019T012024Z-5719b519'; recorded_utc=(Get-Date).ToUniversalTime().ToString('o')
    requested_model='gpt-6-astra'; requested_effort='ultra'; backend_identity='UNKNOWN'
    own_prior_ledger='results/R008_C/READ_LEDGER_001.json'; own_prior_ledger_sha256='ab6d508f96f2620e94fd902cae4e30e2c905b7c693f1adace86ef4578b537483'
    source_hash_checks_are_not_read_claims=$true; entries=$readRows
    not_used=@('R005 C positive-mixed result and nineteen premises','C own old jet report or direct N2X2 author notes','MAIN005 jets','main new corner proof','other new independent reviews','A001 weighted support','R008 A002 weighted moment/support claims','old R007 A004 measurable exceptional/P=0 sectors','M004 historical C138/C139 texts; local normalization fact instead reconstructed in current two-complex-variable setting')
    external_scope='Only general mathematics; native search had no imported result; primary DLMF source identities rechecked, no new analytic regularity theorem or downloaded paper used'
    corrections='A003 was selectively read only for revisions/failures. No retrospective acceptance. No post-freeze author response or new review read.'
})

$initialSnapshotNames=@('events','proof_steps','failed_paths','counterexamples')
$memoryRows=@(foreach($channel in $initialSnapshotNames){File-Record "memory/cb2d/CB2D-R001-20261016/$channel.jsonl"})
Write-NewJson 'MEMORY_SNAPSHOT_BINDING_002.json' ([ordered]@{at_utc=(Get-Date).ToUniversalTime().ToString('o');append_only=$true;historical_snapshot_not_future_immutability=$true;actual_tool_returns='NATIVE_MEMORY_RETURNS_002.json';files=$memoryRows})

[pscustomobject]@{freeze_files=$freezeRecords.Count; frozen_inputs=$manifestRows.Count; prior_reads_rehashed=$priorRows.Count; read_ledger_entries=$readRows.Count; mismatches=0} | ConvertTo-Json
