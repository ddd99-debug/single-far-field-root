# Reproducible byte/coverage check only. This script does not verify mathematics.
$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path.TrimEnd('\','/')
$expectedWorkspace = 'G:\CB2D-R001-20261016\research\CB2D_UNIQUENESS\rounds\R009\native\R2'
if (-not $workspace.Equals($expectedWorkspace,[StringComparison]::OrdinalIgnoreCase)) {
    throw 'Run only from the authorized R2 workspace.'
}
$prefix = $workspace + [IO.Path]::DirectorySeparatorChar
function In-Workspace([string]$relative) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $workspace $relative))
    if (-not $resolved.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)) {
        throw "Outside-workspace path rejected: $relative"
    }
    return $resolved
}
$artifactDir = In-Workspace 'results/R009_R2'
$utf8 = New-Object System.Text.UTF8Encoding($false)
function Write-Artifact([string]$name,[string]$body) {
    $resolved = In-Workspace ('results/R009_R2/' + $name)
    if ([IO.Path]::GetDirectoryName($resolved) -ne $artifactDir) { throw 'Nested or escaped output rejected.' }
    if ($name -in @('FIRST_REPORT_004.md','FIRST_REPORT_004.sha256','FIRST_REPORT_FREEZE_004.json')) {
        throw 'Frozen report outputs must never be overwritten.'
    }
    [IO.File]::WriteAllText($resolved,$body+[Environment]::NewLine,$utf8)
}
function Hash-File([string]$relative) {
    return (Get-FileHash -LiteralPath (In-Workspace $relative) -Algorithm SHA256).Hash.ToLower()
}
$binding = Get-Content -LiteralPath (In-Workspace 'input/FROZEN_REVIEW_BINDING.json') -Raw | ConvertFrom-Json
$bindingRows = @()
foreach ($entry in $binding) {
    $actual = Get-Item -LiteralPath (In-Workspace $entry.relative)
    $sha = Hash-File $entry.relative
    $ok = ($sha -eq $entry.sha256 -and $actual.Length -eq $entry.bytes)
    $bindingRows += [ordered]@{ path=$entry.relative; bytes=$actual.Length; sha256=$sha; expected_bytes=$entry.bytes; expected_sha256=$entry.sha256; match=$ok }
    if (-not $ok) { throw "Frozen input mismatch: $($entry.relative)" }
}
$firstExpected='2ac14033f638f028e78413ad7c5579bf22a7ee912681633def1b5f7211678d14'
$firstActual=Hash-File 'results/R009_R2/FIRST_REPORT_004.md'
if ($firstActual -ne $firstExpected) { throw 'Frozen first report changed.' }
$freeze=Get-Content -LiteralPath (In-Workspace 'results/R009_R2/FIRST_REPORT_FREEZE_004.json') -Raw | ConvertFrom-Json
$hashLine=(Get-Content -LiteralPath (In-Workspace 'results/R009_R2/FIRST_REPORT_004.sha256') -Raw).Trim()
if ($freeze.sha256 -ne $firstActual -or $hashLine -ne ($firstActual+'  FIRST_REPORT_004.md')) { throw 'First report binding mismatch.' }
$activation=Get-Content -LiteralPath (In-Workspace 'input/ACTIVATION_BINDING.json') -Raw | ConvertFrom-Json
$problemHash=Hash-File 'data/cb2d/CB2D-R001-20261016.md'
if ($problemHash -ne $activation.problem_sha256) { throw 'Problem binding mismatch.' }

$coverage = @(
    @{path='data/cb2d/CB2D-R001-20261016.md';mode='FULL_TEXT';used='Original problem and exact scope; no whole-target conclusion.'},
    @{path='input/FROZEN_REVIEW_BINDING.json';mode='FULL_METADATA';used='Exact supplied-byte binding, all 17 supplied entries checked.'},
    @{path='input/TASK.md';mode='FULL_TEXT_CONTEXT';used='Round context only; current narrower user R2 instruction controls.'},
    @{path='input/ACTIVATION_BINDING.json';mode='FULL_METADATA';used='Activation, original identifiers, problem hash. No live service query.'},
    @{path='input/RUN_CLOCK.json';mode='FULL_METADATA';used='Original absolute deadline; no reset.'},
    @{path='input/frozen_B_003/PERSONAL_DERIVATION_003.md';mode='FULL_TEXT';used='Sole frozen author target, lines 1-452; initial output truncation remedied by separate 288-452 read.'},
    @{path='input/frozen_B_003/RESULT_003.md';mode='HASH_ONLY';used='Not read as mathematical evidence; no content acceptance.'},
    @{path='input/frozen_B_003/READ_LEDGER_003.json';mode='HASH_ONLY';used='Not reused as proof or as this fresh reviewer reading record.'},
    @{path='input/frozen_B_003/FROZEN_MANIFEST.json';mode='FULL_METADATA';used='Target metadata checked; files merely named in this manifest were not thereby read or hashed.'},
    @{path='input/frozen_A_002/PERSONAL_DERIVATION_002.md';mode='FULL_TEXT';used='All 522 lines read; bearing source/Cauchy/corrected-germ sections reconstructed; other sections not accepted by this audit.'},
    @{path='input/frozen_A_002/FROZEN_MANIFEST.json';mode='FULL_METADATA';used='Supplied A002 target metadata; no assertion about all other listed artifacts.'},
    @{path='input/historical/R002/results/math/M_GLOBAL_LOG_LIFT_004.md';mode='FULL_TEXT_INTERFACE';used='All 143 lines read; original S/R/full-source definitions and interface checked; S existence inherited, not new acceptance of full historical chain.'},
    @{path='input/historical/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md';mode='FULL_TEXT_INTERFACE';used='All 134 lines read; complete E/J/log source, normalized ratio logarithms, domain, actual deck action. Growth/end claims not imported.'},
    @{path='input/historical/R002/results/lanes/I/INTERFACE_CHECK.md';mode='FULL_TEXT_INTERFACE';used='All 137 lines read; signed-radius outer-wall analyticity and source conventions used; spectral/DtN claims not newly audited.'},
    @{path='input/historical/R003/results/math/M_ANGULAR_ARRIVALS_001.md';mode='FULL_TEXT_INTERFACE';used='All 103 lines read; original S/R and sigma interface checked. No new disk/measure/uniformization acceptance.'},
    @{path='input/historical/R003/results/math/M_MIXED_COLLAR_004.md';mode='FULL_TEXT_INTERFACE';used='All 95 lines read; same-S regular one-sided graph, noncritical sections and fixed actual integer matched. Collar existence expressly given.'},
    @{path='input/historical/R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md';mode='FULL_TEXT_INHERITED_PREMISE';used='All 500 lines read in two chunks 1-290 and 291-500. Complete history, determinant, fixed spaces, boundary-initial reflection, density/full-phase continuation and END terms checked for interface fit. Earlier dependency chain not newly accepted.'},
    @{path='input/historical/R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md';mode='FULL_TEXT_SCOPE';used='All 390 lines read in two chunks 1-250 and 251-390. Exact old local audit scope and target hash checked; old AUDIT label not used as mathematical proof.'},
    @{path='input/historical/R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.sha256';mode='FULL_METADATA';used='Hash line explicitly read and compared to actual first-report bytes.'},
    @{path='.agents/skills/obtain-immediate-conclusions/SKILL.md';mode='FULL_WORKFLOW';used='Local definition/immediate consequence workflow; no external retrieval or model launch.'},
    @{path='.agents/skills/construct-counterexamples/SKILL.md';mode='FULL_WORKFLOW';used='Scope stress tests using actual source/path hypotheses; no original-problem counterexample construction.'}
)
$reads=@()
foreach($item in $coverage) {
    $resolved=In-Workspace $item.path
    $info=Get-Item -LiteralPath $resolved
    $lineCount=$null
    $ranges=@()
    if ($item.mode -ne 'HASH_ONLY') {
        $lineCount=@(Get-Content -LiteralPath $resolved).Count
        $ranges=@([ordered]@{from_line=1;to_line=$lineCount})
    }
    $reads += [ordered]@{
        path=$item.path;mode=$item.mode;bytes=$info.Length;sha256=(Hash-File $item.path);
        full_text_read=($item.mode -like 'FULL_TEXT*');read_ranges=$ranges;total_lines_if_text_read=$lineCount;
        mathematical_use=$item.used;fresh_read_this_review=$true;prior_session_full_read_reuse=$false
    }
}
$ledger=[ordered]@{
    problem_id='cb2d/CB2D-R001-20261016';activation_id=$activation.activation_id;role='fresh nonauthor R2';
    RH_MODE='AUDIT_RH';generated_at_utc=[DateTime]::UtcNow.ToString('o');
    read_boundary='Only own cwd. User supplied AGENTS instructions read in prompt, not fetched externally.';
    all_supplied_binding_entries_match=$true;supplied_binding_entry_count=$bindingRows.Count;
    first_report_sha256=$firstActual;entries=$reads;
    unread_nonbearing_citations=@('B001/B002 R009 author predecessors','R004 action/curvature/characteristic diagnostics','MAIN ACTUAL_OVAL_COVARIANCE_002','R008 finite-base and mass chain','R005 C and its nineteen dependencies','Earlier R007 A001/A002 full bodies and N2b not supplied here');
    interpretation='Reading an old body checks the expressly used interface and hypotheses; it does not newly accept the full old dependency chain. No author reading ledger is substituted for fresh reading.';
    external_search_performed=$false;new_external_results_imported=@()
}
Write-Artifact 'READ_LEDGER_004.json' ($ledger | ConvertTo-Json -Depth 12)

$required=@('FIRST_REPORT_004.md','FIRST_REPORT_004.sha256','FIRST_REPORT_FREEZE_004.json','PERSONAL_RECONSTRUCTION_004.md','REVIEWER_SUPPLEMENT_004.md','RESULT_004.md','READ_LEDGER_004.json','STATE_DELTA_004.json','DEPENDENCY_GRAPH_004.mmd','MEMORY_INIT_004.json','BINDING_CHECK_004.json','finalize_004.ps1')
$artifactRows=@()
foreach($name in $required) {
    $info=Get-Item -LiteralPath (In-Workspace ('results/R009_R2/'+$name))
    if ($info.Length -eq 0) { throw "Empty artifact: $name" }
    $artifactRows += [ordered]@{name=$name;bytes=$info.Length;sha256=(Hash-File ('results/R009_R2/'+$name))}
}
$qa=[ordered]@{
    checked_at_utc=[DateTime]::UtcNow.ToString('o');workspace=$workspace;
    check_type='Byte integrity and artifact presence only; not a proof verifier or mathematical computation certificate.';
    frozen_inputs=$bindingRows;problem_sha256=$problemHash;problem_binding_match=$true;
    first_report_expected_sha256=$firstExpected;first_report_actual_sha256=$firstActual;first_report_unchanged=$true;
    first_report_frozen_at_utc=$freeze.frozen_at_utc;
    required_artifacts=$artifactRows;all_checks_pass=$true;
    models_agents_verifiers_started=0;goal_git_service_shared_config_operations=0;
    conclusions='AUDIT_FINDING_ONLY for scoped conditional fixed-branch D claim; CHECKPOINT; R009 continues.'
}
Write-Artifact 'INTEGRITY_RAW_004.json' ($qa | ConvertTo-Json -Depth 12)

$checksumLines=@()
$files=Get-ChildItem -LiteralPath $artifactDir -File | Where-Object { $_.Name -ne 'CHECKSUMS_004.sha256' } | Sort-Object Name
foreach($file in $files) {
    $sha=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLower()
    $checksumLines += $sha+'  '+$file.Name
}
Write-Artifact 'CHECKSUMS_004.sha256' ($checksumLines -join [Environment]::NewLine)
[ordered]@{
    checked_at_utc=$qa.checked_at_utc;
    supplied_frozen_files_verified=$bindingRows.Count;
    reading_entries=$reads.Count;
    first_report_unchanged=($firstActual -eq $firstExpected);
    checksummed_artifacts=$checksumLines.Count;
    all_integrity_checks_pass=$true
} | ConvertTo-Json -Depth 4
