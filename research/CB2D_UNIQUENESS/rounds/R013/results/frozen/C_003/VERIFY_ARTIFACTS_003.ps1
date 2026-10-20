param([switch]$SaveStageReceipts)

# Default invocation is read-only. -SaveStageReceipts is for this unfrozen
# C_003 stage only: it writes 003 receipts and the 003 checksum manifest.
# This is an artifact audit, not a mathematical proof verifier.
$ErrorActionPreference = 'Stop'
$taskRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$taskPrefix = $taskRoot.TrimEnd('\', '/') + [IO.Path]::DirectorySeparatorChar
$hashChecks = [Collections.Generic.List[object]]::new()
$checks = [Collections.Generic.List[object]]::new()

function Resolve-TaskPath([string]$RelativePath) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $taskRoot $RelativePath))
    if (-not $resolved.StartsWith($taskPrefix, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Path leaves the isolated workspace: $RelativePath"
    }
    return $resolved
}

function Add-Check([string]$Name, [bool]$Passed, [object]$Detail) {
    $checks.Add([ordered]@{name=$Name; passed=$Passed; detail=$Detail})
}

function Test-PinnedHash([string]$RelativePath, [string]$Expected, [string]$Scope) {
    $actual = (Get-FileHash -LiteralPath (Resolve-TaskPath $RelativePath) -Algorithm SHA256).Hash.ToLowerInvariant()
    $hashChecks.Add([ordered]@{
        path=$RelativePath
        expected_sha256=$Expected
        actual_sha256=$actual
        matches=($actual -eq $Expected)
        scope=$Scope
    })
}

$pins = @(
    @('results/R013_C/FIRST_REPORT_003.md', 'cdba9cca24886a25a41f21971344f0aaf6ba3b9657b926355fb085fb2510dd1f', 'immutable first report'),
    @('results/R013_C/CHECKSUMS_001.sha256', '07bc66110006337b5b208b862a1f6f691d63d6722c161b1cd7849ff11eed32ef', 'frozen earlier manifest'),
    @('results/R013_C/CHECKSUMS_002.sha256', '0351df2c75faea285caac93c1f72991e800fd8bd2ec465ed365d533340245b2d', 'frozen earlier manifest'),
    @('input/inbox/B_002/PERSONAL_DERIVATION_002.md', '010d1643d97f72c323d33af2bef11ea7b7838085ff42a0a856fb4392cb2dd9aa', 'C003 full proof reading'),
    @('input/inbox/MAIN_002/PERSONAL_CONFLUENCE_002.md', '7e2308e8c48fc89308a53329821fe3b211259f79150c6ae2acc876d7a9e01f56', 'C003 full proof reading'),
    @('input/inbox/A_002/PERSONAL_DERIVATION_002.md', 'ede94ceea926ddbadd9005b789aeeac74c6123419857023141ea5acccf0df834', 'whole-file hash; only section 10 read'),
    @('input/coordinator/COORDINATOR_FIBER_TO_SINGLETON_TEST_005.md', 'f17d21c9e7ad5b3dcf86289229429b4d492c891392a8c2798966dc32ea8f531e', 'C003 full reading'),
    @('input/coordinator/COORDINATOR_ERRATUM_006.md', '746c1836e8f5dffc5ae3fc32541d1430f1dab5435b547354ccfcd762630552fb', 'C003 full reading'),
    @('input/targeted_history/R012/results/frozen/C_002/PERSONAL_DERIVATION_002.md', '9b63cdb58cbd5fcc411becd009fb60781648f2e327ca0a5b336873bfda972820', 'prior full read; C003 selected reread 197-241'),
    @('data/cb2d/CB2D-R001-20261016.md', '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876', 'original problem identity'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_FULL_SOURCE_RADIATION_001.md', '42581d79de390d9c30aa0583abb25eb2d320397f8790754397389ec161d8295a', 'prior full reading; C003 hash only'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_ERRATA_001.md', 'f6c99f92f12b675e4265ce6eaf3b80b22389a675ad343fcec34bc5ca1440bfb5', 'prior full reading; C003 hash only'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md', 'd64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e', 'prior full reading; C003 hash only'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/C/EXPOSED_GEOMETRY_DRAFT.md', '408e35a9fcea89f2db7d6999c027a0713424c014e6eedd6d007720970b0c77d3', 'prior full reading; C003 hash only'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/C/ACTIVE_FILLED_CELLS.md', 'a4fa7516f7641f013c7a6740c4af76efa4bd06ca3d348d31e3c5e717c5aed990', 'prior full reading; C003 hash only')
)
foreach ($pin in $pins) { Test-PinnedHash $pin[0] $pin[1] $pin[2] }

$earlierPayloadCount = 0
foreach ($stage in @('001', '002')) {
    $manifest = Resolve-TaskPath "results/R013_C/CHECKSUMS_$stage.sha256"
    foreach ($line in Get-Content -LiteralPath $manifest) {
        if ([string]::IsNullOrWhiteSpace($line)) { continue }
        if ($line -notmatch '^([0-9a-f]{64})\s+([^/\\]+)$') {
            throw "Unexpected frozen manifest syntax in $manifest"
        }
        $expected = $Matches[1]
        $name = $Matches[2].Trim()
        Test-PinnedHash "results/R013_C/$name" $expected "frozen $stage payload"
        $earlierPayloadCount++
    }
}
Add-Check 'all_pinned_hashes_match' (@($hashChecks | Where-Object { -not $_.matches }).Count -eq 0) $hashChecks.Count
Add-Check 'earlier_payload_count' ($earlierPayloadCount -eq 17) $earlierPayloadCount

$required = @(
    'FIRST_REPORT_003.md', 'CROSS_CHALLENGE_003.md', 'READ_LEDGER_003.md',
    'RESULT_003.md', 'STATE_DELTA_003.json', 'DEPENDENCY_GRAPH_003.mmd',
    'PROGRESS_003.md', 'VERIFY_ARTIFACTS_003.ps1'
)
foreach ($name in $required) {
    $path = Resolve-TaskPath "results/R013_C/$name"
    Add-Check "file_present:$name" ((Test-Path -LiteralPath $path -PathType Leaf) -and (Get-Item -LiteralPath $path).Length -gt 0) $name
}

$state = Get-Content -LiteralPath (Resolve-TaskPath 'results/R013_C/STATE_DELTA_003.json') -Raw | ConvertFrom-Json
$binding = Get-Content -LiteralPath (Resolve-TaskPath 'input/PROJECT_BINDING.json') -Raw | ConvertFrom-Json
$runClock = Get-Content -LiteralPath (Resolve-TaskPath 'input/RUN_CLOCK.json') -Raw | ConvertFrom-Json
$t0 = [DateTimeOffset]::FromUnixTimeSeconds([long]$runClock.t0_epoch)
$hardEnd = [DateTimeOffset]::FromUnixTimeSeconds([long]$runClock.hard_end_epoch)
$activation = 'CB2D-R013-20261020T074014Z-06ec3192'
Add-Check 'activation_binding' (($state.activation_id -eq $activation) -and ($binding.activation_id -eq $activation) -and ($runClock.activation_id -eq $activation)) $activation
Add-Check 'task_binding' (($state.task_commit -eq '0189b8a05b4befee0815f15774adde3c7fa23826') -and ($state.task_commit -eq $binding.fixed_task_commit)) $state.task_commit
Add-Check 'math_baseline_binding' (($state.math_baseline -eq '6712d3bcddee230a72b7e1b225fa08d716cb8745') -and ($state.math_baseline -eq $binding.baseline)) $state.math_baseline
Add-Check 'unchanged_original_clock' (($t0.ToString('yyyy-MM-ddTHH:mm:ssZ') -eq '2026-10-20T07:40:14Z') -and ($hardEnd.ToString('yyyy-MM-ddTHH:mm:ssZ') -eq '2026-10-20T13:40:14Z') -and ($runClock.max_seconds -eq 21600)) @{
    t0=$t0.ToString('o'); hard_end=$hardEnd.ToString('o')
}
Add-Check 'scoped_verdict' ($state.terminal_verdict -eq 'CHECKPOINT') $state.terminal_verdict
Add-Check 'participating_role_preserved' (($state.fresh_independent_reviewer -eq $false) -and ($state.fresh_review_reports_received_or_read -eq $false) -and ($state.finite_fiber_independently_accepted_by_this_role -eq $false)) 'Not either fresh nonauthor reviewer'
Add-Check 'original_branches_unproved' (@('M','N2','X2','X0','CB2D' | Where-Object { $state.original_branch_statuses.$_ -ne 'UNPROVED' }).Count -eq 0) $state.original_branch_statuses

foreach ($name in $required | Where-Object { $_.EndsWith('.md') }) {
    $body = Get-Content -LiteralPath (Resolve-TaskPath "results/R013_C/$name") -Raw
    $displayOpen = [regex]::Matches($body, [regex]::Escape('\[')).Count
    $displayClose = [regex]::Matches($body, [regex]::Escape('\]')).Count
    $inlineOpen = [regex]::Matches($body, [regex]::Escape('\(')).Count
    $inlineClose = [regex]::Matches($body, [regex]::Escape('\)')).Count
    Add-Check "math_delimiters:$name" (($displayOpen -eq $displayClose) -and ($inlineOpen -eq $inlineClose)) @{
        display_open=$displayOpen; display_close=$displayClose
        inline_open=$inlineOpen; inline_close=$inlineClose
    }
}

$firstInfo = Get-Item -LiteralPath (Resolve-TaskPath 'results/R013_C/FIRST_REPORT_003.md')
$challengeInfo = Get-Item -LiteralPath (Resolve-TaskPath 'results/R013_C/CROSS_CHALLENGE_003.md')
$ordering = [ordered]@{
    first_report_observed_save_utc='2026-10-20T09:06:39Z'
    first_report_creation_time_utc=$firstInfo.CreationTimeUtc.ToString('o')
    first_report_last_write_utc=$firstInfo.LastWriteTimeUtc.ToString('o')
    challenge_creation_time_utc=$challengeInfo.CreationTimeUtc.ToString('o')
    challenge_last_write_utc=$challengeInfo.LastWriteTimeUtc.ToString('o')
    limitation='Filesystem timestamps corroborate the recorded sequence; they are not a cryptographic proof of intellectual chronology.'
}
Add-Check 'first_report_precedes_challenge' ($firstInfo.LastWriteTimeUtc -le $challengeInfo.CreationTimeUtc) $ordering

$manifest003 = Resolve-TaskPath 'results/R013_C/CHECKSUMS_003.sha256'
if (-not $SaveStageReceipts -and (Test-Path -LiteralPath $manifest003)) {
    $manifestChecks = [Collections.Generic.List[object]]::new()
    foreach ($line in Get-Content -LiteralPath $manifest003) {
        if ([string]::IsNullOrWhiteSpace($line)) { continue }
        if ($line -notmatch '^([0-9a-f]{64})\s+([^/\\]+)$') { throw 'Unexpected C003 manifest syntax' }
        $expected = $Matches[1]
        $name = $Matches[2].Trim()
        $actual = (Get-FileHash -LiteralPath (Resolve-TaskPath "results/R013_C/$name") -Algorithm SHA256).Hash.ToLowerInvariant()
        $manifestChecks.Add([ordered]@{file=$name; matches=($expected -eq $actual)})
    }
    Add-Check 'current_stage_manifest' (@($manifestChecks | Where-Object { -not $_.matches }).Count -eq 0) $manifestChecks
}

$checkedAt = [DateTimeOffset]::UtcNow
if ($SaveStageReceipts) {
    Add-Check 'stage_receipts_saved_before_original_hard_end' ($checkedAt -lt $hardEnd) $checkedAt.ToString('o')
}
$failed = @($checks | Where-Object { -not $_.passed })
$validation = [ordered]@{
    stage='C_003'
    checked_at_utc=$checkedAt.ToString('o')
    status=$(if ($failed.Count -eq 0) { 'PASS' } else { 'FAIL' })
    purpose='Artifact integrity, fixed bindings and syntax only; not mathematical verification'
    role='same participating C role'
    saved_new_stage_receipts=[bool]$SaveStageReceipts
    earlier_C_payloads_checked=$earlierPayloadCount
    earlier_C_manifests_checked=2
    earlier_C_files_written=0
    pinned_hash_count=$hashChecks.Count
    check_count=$checks.Count
    failed_checks=$failed
    first_report_ordering=$ordering
    checks=$checks
}
if ($SaveStageReceipts) {
    $inputReceipt = [ordered]@{
        stage='C_003'
        checked_at_utc=$checkedAt.ToString('o')
        mode='read-only checking of inputs and frozen prior outputs'
        mathematical_reading_scope='See READ_LEDGER_003.md; hashing is not proof reading'
        fixed_activation=$activation
        hashes=$hashChecks
    }
    $inputReceipt | ConvertTo-Json -Depth 15 | Set-Content -LiteralPath (Resolve-TaskPath 'results/R013_C/INPUT_AND_FREEZE_CHECK_003.json') -Encoding utf8NoBOM
    $validation | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath (Resolve-TaskPath 'results/R013_C/VALIDATION_003.json') -Encoding utf8NoBOM
    if ($failed.Count -eq 0) {
        $lines = foreach ($file in Get-ChildItem -LiteralPath $PSScriptRoot -File -Filter '*_003.*' | Where-Object { $_.Name -ne 'CHECKSUMS_003.sha256' } | Sort-Object Name) {
            '{0}  {1}' -f (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant(), $file.Name
        }
        $lines | Set-Content -LiteralPath $manifest003 -Encoding utf8NoBOM
    }
}
[pscustomobject]$validation | Select-Object stage,checked_at_utc,status,purpose,saved_new_stage_receipts,earlier_C_payloads_checked,earlier_C_manifests_checked,pinned_hash_count,check_count,failed_checks | ConvertTo-Json -Depth 12
if ($failed.Count -gt 0) { throw 'Artifact validation failed; inspect listed checks.' }
