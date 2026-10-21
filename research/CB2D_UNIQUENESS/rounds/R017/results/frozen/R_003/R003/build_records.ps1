$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outRelative = 'results/cb2d/CB2D-R001-20261016/R003'
$outDir = [IO.Path]::GetFullPath((Join-Path $workspace $outRelative))
if (-not $outDir.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output boundary failure' }
function Write-Record($name, $value) {
    $value | ConvertTo-Json -Depth 18 | Set-Content -LiteralPath (Join-Path $outDir $name) -Encoding utf8
}
function File-Record($relative) {
    $absolute = [IO.Path]::GetFullPath((Join-Path $workspace $relative))
    if (-not $absolute.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read boundary failure' }
    [ordered]@{path=$relative;sha256=(Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $absolute).Length;line_count=@(Get-Content -LiteralPath $absolute).Count}
}
$specs = @(
    @('AGENTS.md','FULL','Current local overlay and limits'),
    @('data/cb2d/CB2D-R001-20261016.md','FULL','Original complete physical problem; dual-track overrides direction only'),
    @('input/USER_REQUEST.md','FULL','Root request'),
    @('input/TASK.md','FULL','Current exact scope'),
    @('input/MATH_TARGETS.md','FULL','Full-kernel source interface and preserved quantifiers'),
    @('input/SOURCE_MAP.json','FULL','Reference scope map, not inherited proof acceptance'),
    @('input/MANIFEST.json','FULL','Input binding metadata'),
    @('input/PROJECT_BINDING.json','FULL','Supplied activation/project binding; no runtime service claim'),
    @('input/RUN_CLOCK.json','FULL','Original unique T0/hard end'),
    @('input/inbox/CHALLENGE_001/MAIN_002/MAIN002/PERSONAL_DERIVATION.md','FULL lines 1-432, reissued in untruncated ranges 1-210 and 211-end','Primary new target; initial combined output truncation not relied on'),
    @('input/inbox/CHALLENGE_001/MAIN_002/MAIN002/RESULT.md','FULL','Author scope/recommendation, independently tested'),
    @('input/inbox/CHALLENGE_001/P_002/P002/PERSONAL_DERIVATION.md','FULL lines 1-366, untruncated ranges 1-245 and 246-end','Primary new target; first range reread to confirm complete carrying body'),
    @('input/inbox/CHALLENGE_001/P_002/P002/RESULT.md','FULL','Author scope/recommendation, independently tested'),
    @('input/inbox/CHALLENGE_001/P_001/P001/PERSONAL_DERIVATION.md','PARTIAL lines 1-222 inclusive','Complete setting, Green pairings, finite translation/contact measure, off-circle sign proof and full-kernel nonphysical diagnostic; later reflection/analyticity body not a carrying dependency'),
    @('input/inbox/CHALLENGE_001/MAIN_001/PERSONAL_DERIVATION_001.md','PARTIAL lines 1-46 and 128-385 inclusive','Definitions/dependency claims, optical row, two-wall source, finite scaling and mass/optical closure, complete kernel and off-root residual scope'),
    @('input/inbox/CHALLENGE_001/PERSONAL_DERIVATION.md','FULL lines 1-229','C001 geometry, actual source/response definitions, narrow ansatz obstructions, finite geometry bounds; unneeded shell-only conformal classification not independently accepted'),
    @('input/inbox/CHALLENGE_001/NUMERICAL_EVIDENCE.md','FULL lines 1-139','C001 reported discovery numbers and complete error distinctions; raw programs/arrays not delivered in this packet or replayed'),
    @('input/inbox/CHALLENGE_001/R002_INTERFACE_CHECK.md','PARTIAL lines 1-89 inclusive','Older analytic zero-curve and full-kernel weak source interface; circular all-index subsection not needed/read'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md','FULL','Carrying two-dimensional full-source Green/optical signs reconstructed; unrelated strict Gram theorem not newly accepted'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md','FULL','Exact errata and source-attribution scope check'),
    @('input/inbox/CHALLENGE_001/P_002/P002/exact_checks.js','FULL SOURCE READ ONLY; NOT EXECUTED','BigInt polynomial/flux sanity-check scope'),
    @('input/inbox/CHALLENGE_001/P_002/P002/raw/exact_checks.stdout.json','FULL','Author raw algebra output inspected; no independent replay'),
    @('input/inbox/CHALLENGE_001/P_002/P002/raw/EXECUTION_LOG.json','FULL','Author reported execution record, not this role execution'),
    @('input/inbox/CHALLENGE_001/P_002/P002/FAILURES_AND_SOURCES.json','FULL','Preserved failures and no imported search theorem'),
    @('input/inbox/CHALLENGE_001/MAIN_002/MAIN002/FAILURES.json','FULL','Exact author failed-implication statements'),
    @('input/inbox/CHALLENGE_001/MAIN_002/MAIN002/READ_LEDGER.json','PARTIAL semantic read: first 35 lines plus selected entries for PERSONAL_DERIVATION, NUMERICAL_EVIDENCE and R002 paths; whole JSON parsed administratively','Cross-check delivered C document hashes and prior review provenance, not a reading of every source named in this ledger'),
    @('results/cb2d/CB2D-R001-20261016/R001/READ_LEDGER.json','PARTIAL first 35 lines; rest byte-hashed and line-counted only','Prior read provenance, not fresh historical proof reading'),
    @('results/cb2d/CB2D-R001-20261016/R002/RESULT.md','FULL','Own unchanged prior narrow review scope only'),
    @('results/cb2d/CB2D-R001-20261016/R001/CHECKSUMS.sha256','FULL metadata','Preservation baseline; no old executable replay'),
    @('results/cb2d/CB2D-R001-20261016/R002/CHECKSUMS.sha256','FULL metadata','Preservation baseline; no scope promotion')
)
$entries = foreach ($s in $specs) {
    $f=File-Record $s[0]
    $f.read_scope=$s[1]
    $f.purpose=$s[2]
    $f.stage_execution='NONE; reading and administrative hashing only'
    $f
}
$manifestBases = @('MAIN_002','P_002','P_001','MAIN_001')
$packetChecks = @()
foreach ($base in $manifestBases) {
    $relativeBase='input/inbox/CHALLENGE_001/'+$base
    $baseAbsolute=[IO.Path]::GetFullPath((Join-Path $workspace $relativeBase))
    $manifestRelative=$relativeBase+'/FROZEN_MANIFEST.json'
    $manifest=Get-Content -LiteralPath $manifestRelative -Raw | ConvertFrom-Json
    $f=File-Record $manifestRelative
    $f.read_scope='FULL JSON parsed for relative path/hash/size entries; source path strings never followed'
    $f.purpose='Frozen byte binding only, not semantic reading of every bound file'
    $f.stage_execution='Administrative hashing only'
    $entries += $f
    foreach ($item in $manifest.files) {
        if ([IO.Path]::IsPathRooted($item.path)) { throw 'Absolute manifest path rejected' }
        $absolute=[IO.Path]::GetFullPath((Join-Path $baseAbsolute $item.path))
        if (-not $absolute.StartsWith($baseAbsolute+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Manifest path escape rejected' }
        $actualHash=(Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
        $actualBytes=(Get-Item -LiteralPath $absolute).Length
        $packetChecks += [ordered]@{packet=$base;path=$relativeBase+'/'+$item.path;expected_sha256=$item.sha256;actual_sha256=$actualHash;expected_bytes=$item.bytes;actual_bytes=$actualBytes;match=($actualHash -eq $item.sha256 -and $actualBytes -eq $item.bytes);semantic_read='Only if explicitly listed in READ_LEDGER; otherwise HASH_ONLY'}
    }
}
Write-Record 'READ_LEDGER.json' ([ordered]@{recorded_utc=[DateTime]::UtcNow.ToString('o');stage='R017_R003';history_visibility='User-authorized packets and carrying local sources only';staged_is_not_read=$true;external_sources_imported=@();entries=@($entries)})
$targetPaths=@(
    'input/inbox/CHALLENGE_001/MAIN_002/MAIN002/PERSONAL_DERIVATION.md',
    'input/inbox/CHALLENGE_001/P_002/P002/PERSONAL_DERIVATION.md',
    'input/inbox/CHALLENGE_001/P_001/P001/PERSONAL_DERIVATION.md',
    'input/inbox/CHALLENGE_001/MAIN_001/PERSONAL_DERIVATION_001.md',
    'input/inbox/CHALLENGE_001/PERSONAL_DERIVATION.md',
    'input/inbox/CHALLENGE_001/NUMERICAL_EVIDENCE.md',
    'input/inbox/CHALLENGE_001/R002_INTERFACE_CHECK.md'
)
$targets=@($entries | Where-Object { $targetPaths -contains $_.path })
Write-Record 'TARGET_HASHES.json' ([ordered]@{recorded_utc=[DateTime]::UtcNow.ToString('o');targets=$targets;binding_does_not_accept_claims=$true})
$oldChecks=@()
foreach($oldStage in @('R001','R002')) {
    $oldBase='results/cb2d/CB2D-R001-20261016/'+$oldStage
    foreach($line in Get-Content -LiteralPath ($oldBase+'/CHECKSUMS.sha256')) {
        if($line -match '^([a-fA-F0-9]{64})\s{2}(.+)$') {
            $expected=$Matches[1].ToLowerInvariant()
            $relative=$oldBase+'/'+$Matches[2]
            $actual=File-Record $relative
            $oldChecks += [ordered]@{path=$relative;expected_sha256=$expected;actual_sha256=$actual.sha256;match=($expected -eq $actual.sha256);scope='PRESERVATION_HASH_ONLY unless separately listed as read'}
        } elseif($line.Trim()) { throw 'Unexpected old checksum format' }
    }
}
$cExpected=@{
    'input/inbox/CHALLENGE_001/PERSONAL_DERIVATION.md'='870c3093df8e098e0b7c485b31510d805572935785eb521a09fde457b54d91c0';
    'input/inbox/CHALLENGE_001/NUMERICAL_EVIDENCE.md'='97cac808a9436e2cd4a729390f4bb3eebc3f1c0d6548e8cf99b5637e4c57993d'
}
$cChecks=foreach($p in $cExpected.Keys){$f=File-Record $p;[ordered]@{path=$p;expected_sha256=$cExpected[$p];actual_sha256=$f.sha256;match=($cExpected[$p] -eq $f.sha256);expected_source='MAIN002 supplied read ledger; source bytes not numerical validation'}}
$first=File-Record ($outRelative+'/FIRST_REPORT.md')
$firstFreeze=Get-Content -LiteralPath (Join-Path $outDir 'FIRST_REPORT_FREEZE.json') -Raw | ConvertFrom-Json
$checks=[ordered]@{
    recorded_utc=[DateTime]::UtcNow.ToString('o');
    packet_file_count=$packetChecks.Count;
    packet_all_match=(@($packetChecks | Where-Object {-not $_.match}).Count -eq 0);
    prior_result_file_count=$oldChecks.Count;
    prior_results_all_match=(@($oldChecks | Where-Object {-not $_.match}).Count -eq 0);
    first_report_match=($first.sha256 -eq $firstFreeze.sha256);
    C_document_hash_checks=@($cChecks);
    packet_checks=$packetChecks;
    prior_results_preservation=$oldChecks;
    no_mathematical_computation_replayed=$true
}
Write-Record 'INPUT_AND_PRESERVATION_CHECK.json' $checks
if(-not $checks.packet_all_match -or -not $checks.prior_results_all_match -or -not $checks.first_report_match -or @($cChecks | Where-Object {-not $_.match}).Count) { throw 'Hash preservation failure' }
$failure=[ordered]@{
    stage='R017_R003';current_tool_failures=@(
        [ordered]@{id='R003_READ_PATH';classification='PATH_NOT_FOUND';command="Get-Content -LiteralPath 'input/inbox/CHALLENGE_001/C001/PERSONAL_DERIVATION.md'; Get-Content -LiteralPath 'input/inbox/CHALLENGE_001/C001/NUMERICAL_EVIDENCE.md'";exit_code=1;observed_output="Cannot find path 'input/inbox/CHALLENGE_001/C001/PERSONAL_DERIVATION.md' because it does not exist. Cannot find path 'input/inbox/CHALLENGE_001/C001/NUMERICAL_EVIDENCE.md' because it does not exist.";resolution='rg found both delivered C documents at CHALLENGE_001 top level; then read both fully';permissions_denial=$false},
        [ordered]@{id='R003_HASH_DISPLAY';classification='POWERSHELL_PARSE_ERROR';command_pattern='foreach($p in $paths){...} | ConvertTo-Json -Depth 4';exit_code=1;observed_output='ParserError: An empty pipe element is not allowed.';resolution='Captured foreach output in $rows, then piped $rows to ConvertTo-Json; no source file edit or mathematical computation';permissions_denial=$false},
        [ordered]@{id='R003_INITIAL_OUTPUT_TRUNCATION';classification='DISPLAY_TRUNCATION';resolution='Primary MAIN002 and P002 bodies reread in explicit untruncated ranges before full-read classification';missing_proof_body=$false}
    );mathematical_failed_implications=@(
        'Translated actual zero extensions belong to fixed zero-trace homogeneous kernel: false in general; sheet and wall terms retained',
        'Frozen off-circle source equals scaled physical response: unsupported; two actual source updates retained',
        'Positive dilation derivative excludes its hypothetical base root: false inference; isolated crossing allowed',
        'Outer support separation supplies opposite large-weight sign: wrong sign for every nested actual pair',
        'Outgoing plane-annihilated field has zero exponential cap: false for the same actual field',
        'Equal exterior caps imply equal weighted wall pressure: annular bulk omitted',
        'Finite approximate angular tail bounds actual density error or inverse: unsupported',
        'Specific conformal/common-amplitude obstruction excludes all corrected two-phase fields: unsupported'
    );historical_missing_evidence=@(
        'R016 C003 independent full replay MISSING after prelaunch EPERM; no retry through any path',
        'R001 Python checker/build attempts failed exit 1 with empty output; not replayed or relabeled',
        'Memory and theorem-search refusals preserved; no tools called or stores edited',
        'P001 reported Python/download failures remain historical, no replay or imported unseen paper proof'
    );current_permissions_escalations=0;new_numerical_executions=0;auxiliary_physical_solves=0;new_models_or_roles=0;whole_problem_verifiers=0;proof_assistant_executions=0;feedback_before_first_report='NONE';author_addendum='New R003 author derivation, not independently accepted';C_raw_evidence='Not delivered under CHALLENGE_001; reported numerical prose inspected only';hashes_are_not_math_verification=$true
}
Write-Record 'FAILURE_RECORD.json' $failure
$summary=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');command='Local R003 build_records.ps1';scope='Administrative hashes/read/failure records only';packet_file_count=$checks.packet_file_count;packet_all_match=$checks.packet_all_match;prior_result_file_count=$checks.prior_result_file_count;prior_results_all_match=$checks.prior_results_all_match;first_report_match=$checks.first_report_match;C_documents_all_match=(@($cChecks | Where-Object {-not $_.match}).Count -eq 0);exit_status='SUCCESS';no_numerical_replay=$true}
Write-Record 'ADMIN_RAW_OUTPUT.json' $summary
$summary | ConvertTo-Json -Depth 4
