$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outputDir = Join-Path $taskRoot 'results/cb2d/CB2D-R001-20261016/R001'
$referenceDir = 'data/cb2d/CB2D-R001-20261016.refs/'
$taskPrefix = [System.IO.Path]::GetFullPath($taskRoot).TrimEnd([char[]]'\/') + [System.IO.Path]::DirectorySeparatorChar

function Read-FileRecord([string]$RelativePath) {
    $resolved = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $RelativePath))
    if (-not $resolved.StartsWith($taskPrefix, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Outside-workspace input refused' }
    $item = Get-Item -LiteralPath $resolved
    [ordered]@{
        path = $RelativePath
        bytes = $item.Length
        sha256 = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
        line_count = @(Get-Content -LiteralPath $resolved).Count
    }
}

function Save-Record([string]$Name, $Value) {
    $destination = [System.IO.Path]::GetFullPath((Join-Path $outputDir $Name))
    $outPrefix = [System.IO.Path]::GetFullPath($outputDir).TrimEnd([char[]]'\/') + [System.IO.Path]::DirectorySeparatorChar
    if (-not $destination.StartsWith($outPrefix, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Outside-results write refused' }
    $Value | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $destination -Encoding utf8
}

$full = [ordered]@{
    'AGENTS.md' = 'Current local contract including the overriding R017 overlay'
    'data/cb2d/CB2D-R001-20261016.md' = 'Authoritative physical statement; only authorized direction changes'
    'input/USER_REQUEST.md' = 'Current root request'
    'input/TASK.md' = 'Exact role and mathematical task'
    'input/MATH_TARGETS.md' = 'N2[2] scope and explicit screens'
    'input/SOURCE_MAP.json' = 'Source provenance and read limits'
    'input/MANIFEST.json' = 'Expected task hashes'
    'input/PROJECT_BINDING.json' = 'Supplied binding only; no live service/Git/Goal verification'
    'input/RUN_CLOCK.json' = 'Unique T0 and hard end'
    'input/EXACT_INPUTS.json' = 'Staged byte metadata; not mathematical reading by itself'
    'input/INPUT_BINDING.json' = 'Supplied exact input binding'
    '.agents/skills/obtain-immediate-conclusions/SKILL.md' = 'Local skill with current fixed-file override'
    '.agents/skills/construct-counterexamples/SKILL.md' = 'Local skill with current fixed-file override'
    '.agents/skills/search-math-results/SKILL.md' = 'Local skill; no refused theorem or memory calls'
}
$refPurposes = [ordered]@{
    'R001_FULL_SOURCE.md' = 'Full source and flux proof; one-material Gram scope'
    'R001_ERRATA.md' = 'Full errata; no acceptance inherited'
    'R001_GEOMETRY.md' = 'Full exposed-geometry proof; hidden-fluid scope preserved'
    'R001_BOUNDARY_ORDER.md' = 'Full boundary-order proof; not a carrying premise of selected probe'
    'R016_REPORT.md' = 'Full report and historical failures'
    'R016_PROOF_INVENTORY.md' = 'Full inventory; labels not proof premises'
    'R016_REVIEW_SCOPE.md' = 'Full scope; missing EPERM replay retained'
    'R016_C001.md' = 'Full text in two untruncated ranges after initial truncation; no code replay'
    'R016_MAIN003.md' = 'Full text in two untruncated ranges after initial truncation; no code replay'
    'R015_MAIN004.md' = 'Full text in two untruncated ranges; signed body and conormal accounting'
}
foreach ($entry in $refPurposes.GetEnumerator()) { $full[$referenceDir + $entry.Key] = $entry.Value }
$readEntries = @()
foreach ($entry in $full.GetEnumerator()) {
    $record = Read-FileRecord $entry.Key
    $record['read_scope'] = 'FULL_TEXT_INSPECTED'
    $record['purpose'] = $entry.Value
    $readEntries += $record
}
foreach ($name in @('R016_R004.md','R016_R005.md','R016_SOURCE_FLOOR.md','R016_P002.md')) {
    $record = Read-FileRecord ($referenceDir + $name)
    $record['read_scope'] = 'METADATA_LINE_COUNT_AND_HASH_ONLY'
    $record['purpose'] = 'Body not mathematically inspected or used; separate summary/scope reading does not count as full body reading'
    $readEntries += $record
}
$recordedAt = [DateTime]::UtcNow.ToString('o')
Save-Record 'READ_LEDGER.json' ([ordered]@{
    recorded_at_utc = $recordedAt
    generation = 'Native PowerShell administrative record; not a successful Python replay'
    history_visibility = 'Current root packet and explicitly staged historical references; no current author feedback'
    entries = $readEntries
    truncation_note = 'Initial combined output truncated. Carrying C001, MAIN003 and review scopes were subsequently read completely in untruncated outputs.'
    not_read = @('outside-workspace files','global skills','current R017 author drafts','unstaged historical programs or certificates')
})

$manifest = Get-Content -LiteralPath input/MANIFEST.json -Raw | ConvertFrom-Json
$exactInputs = Get-Content -LiteralPath input/EXACT_INPUTS.json -Raw | ConvertFrom-Json
$binding = Get-Content -LiteralPath input/PROJECT_BINDING.json -Raw | ConvertFrom-Json
$inputChecks = @()
foreach ($item in $manifest.files) {
    $record = Read-FileRecord ('input/' + $item.path)
    $record['expected_sha256'] = $item.sha256
    $record['match'] = ($record.sha256 -eq $item.sha256 -and $record.bytes -eq $item.bytes)
    $inputChecks += $record
}
foreach ($item in $exactInputs.files) {
    $record = Read-FileRecord ($referenceDir + $item.id + '.md')
    $record['expected_sha256'] = $item.sha256
    $record['match'] = ($record.sha256 -eq $item.sha256 -and $record.bytes -eq $item.bytes)
    $record['staged_local_field_remap'] = $item.local
    $inputChecks += $record
}
$record = Read-FileRecord 'data/cb2d/CB2D-R001-20261016.md'
$record['expected_sha256'] = $binding.problem_sha256
$record['match'] = ($record.sha256 -eq $binding.problem_sha256)
$inputChecks += $record
$allMatch = @($inputChecks | Where-Object { -not $_.match }).Count -eq 0
Save-Record 'INPUT_CHECK.json' ([ordered]@{recorded_at_utc=$recordedAt; checks=$inputChecks; all_match=$allMatch; live_service_binding_claimed=$false})
if (-not $allMatch) { throw 'Input hash mismatch; preserve INPUT_CHECK and inspect' }

$freezePath = Join-Path $outputDir 'FIRST_REPORT_FREEZE.json'
if (-not (Test-Path -LiteralPath $freezePath)) {
    Save-Record 'FIRST_REPORT_FREEZE.json' ([ordered]@{
        recorded_at_utc = $recordedAt
        first_report = (Read-FileRecord 'results/cb2d/CB2D-R001-20261016/R001/FIRST_REPORT.md')
        prompt_visible_text = (Read-FileRecord 'results/cb2d/CB2D-R001-20261016/R001/PROMPT_R001.txt')
        prompt_encoding = 'Visible UTF-8 text, not original transport bytes'
        current_author_feedback_received = $false
        current_author_drafts_read = $false
    })
}
[ordered]@{input_hash_checks=$inputChecks.Count; all_match=$allMatch; read_entries=$readEntries.Count; recorded_at_utc=$recordedAt} | ConvertTo-Json
