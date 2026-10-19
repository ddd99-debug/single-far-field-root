$ErrorActionPreference = 'Stop'
$taskRoot = (Resolve-Path -LiteralPath '.').Path
$packetRoot = Join-Path $taskRoot 'results/R008_B'
$referenceRoot = 'data/cb2d/CB2D-R001-20261016.refs'
function Resolve-TaskFile([string]$relative) {
    $resolved = (Resolve-Path -LiteralPath $relative).Path
    if (-not $resolved.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $relative" }
    return $resolved
}
function Get-TaskHash([string]$relative) {
    return (Get-FileHash -LiteralPath (Resolve-TaskFile $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Write-NewJson([string]$name, $object) {
    $target = Join-Path $packetRoot $name
    if (Test-Path -LiteralPath $target) { throw "Immutable output exists: $name" }
    [IO.File]::WriteAllText($target, ($object | ConvertTo-Json -Depth 20) + [Environment]::NewLine, [Text.UTF8Encoding]::new($false))
}
$oldChecks = foreach ($line in Get-Content -LiteralPath (Join-Path $packetRoot 'CHECKSUMS.sha256')) {
    if ($line -notmatch '^([0-9a-fA-F]{64})  (.+)$') { throw 'Malformed old checksum line' }
    $expectedHash = $Matches[1].ToLowerInvariant()
    $relative = 'results/R008_B/' + $Matches[2]
    $actualHash = Get-TaskHash $relative
    [ordered]@{path=$relative;expected_sha256=$expectedHash;sha256=$actualHash;match=($actualHash -eq $expectedHash)}
}
if (@($oldChecks | Where-Object { -not $_.match }).Count) { throw 'Old 001 artifact changed' }
$oldManifestHash = Get-TaskHash 'results/R008_B/CHECKSUMS.sha256'
if ($oldManifestHash -ne '0e9391a4d39a2932f570c66c38324742f7750365ad1a371d3ca78bd608959ce6') { throw 'Old checksum manifest changed' }
$index = Get-Content -Raw -LiteralPath 'input/R007_EXACT_INPUTS.json' | ConvertFrom-Json
$bindingMap = @{}
$indexedChecks = foreach ($entry in $index.files) {
    $relative = "$referenceRoot/$($entry.path)".Replace('\','/')
    $file = Get-Item -LiteralPath (Resolve-TaskFile $relative)
    $hash = Get-TaskHash $relative
    $bindingMap[$relative] = $entry
    [ordered]@{path=$relative;bytes=$file.Length;sha256=$hash;expected_sha256=$entry.sha256;match=($hash -eq $entry.sha256 -and $file.Length -eq $entry.bytes)}
}
if (@($indexedChecks | Where-Object { -not $_.match }).Count) { throw 'Fixed R007 input mismatch' }
$supplement = Get-Content -Raw -LiteralPath 'input/SOURCE_SUPPLEMENT_002.json' | ConvertFrom-Json
$supplementChecks = foreach ($entry in $supplement.files) {
    $relative = $entry.delivered_path.Replace('\','/')
    $file = Get-Item -LiteralPath (Resolve-TaskFile $relative)
    $hash = Get-TaskHash $relative
    $bindingMap[$relative] = $entry
    [ordered]@{path=$relative;bytes=$file.Length;sha256=$hash;expected_sha256=$entry.sha256;match=($hash -eq $entry.sha256 -and $file.Length -eq $entry.bytes)}
}
if (@($supplementChecks | Where-Object { -not $_.match }).Count) { throw 'Supplement mismatch' }
$candidateHash = Get-TaskHash 'input/P_ZERO_OPEN_ARC_HISTORY_CANDIDATE_001.md'
if ($candidateHash -ne '7fcde2ce32a7ea6e03d15cf5f342f6fbf4fb52ff929822535ea0da9c4ae6fe3d') { throw 'Candidate mismatch' }
$priorLedger = Get-Content -Raw -LiteralPath 'results/R008_B/READ_LEDGER_001.json' | ConvertFrom-Json
$reused = foreach ($entry in $priorLedger.full_reads) {
    $hash = Get-TaskHash $entry.path
    if ($hash -ne $entry.sha256) { throw "Prior full-read bytes changed: $($entry.path)" }
    [ordered]@{path=$entry.path;sha256=$hash;bytes=(Get-Item -LiteralPath $entry.path).Length;read_mode='prior_full_read_reused_after_exact_hash';prior_ledger='results/R008_B/READ_LEDGER_001.json';scope=$entry.scope;fresh_independent_acceptance=$false}
}
$newBodies = @(
    'input/RESUMPTION_AUTHORIZATION_001.md',
    'input/NEXT_TASK.md',
    'input/PROJECT_BINDING.json',
    'input/RUN_CLOCK.json',
    'input/P_ZERO_OPEN_ARC_HISTORY_CANDIDATE_001.md',
    'data/cb2d/CB2D-R001-20261016.md',
    "$referenceRoot/R007/PROOF_INVENTORY.md",
    "$referenceRoot/R007/results/frozen/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md",
    "$referenceRoot/R007/results/frozen/A_002/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md",
    "$referenceRoot/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md",
    "$referenceRoot/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md",
    "$referenceRoot/R007/results/frozen/R1_B_CONTINUATION_003/REVIEW_SCOPE_003.md",
    "$referenceRoot/R007/results/frozen/C_SINGULAR_004/REVIEW_SCOPE_004.md",
    "$referenceRoot/R007/results/frozen/R1_CONTACT_001/FIRST_REPORT.md",
    "$referenceRoot/R007/results/frozen/R1_CONTACT_001/REVIEW_SCOPE.md",
    "$referenceRoot/R007/results/frozen/C_REFERENCE_003/SOURCE_THEOREM_FIRST_REPORT_003.md",
    "$referenceRoot/R007/results/frozen/C_REFERENCE_003/REVIEW_SCOPE_003.md'
)
$newBodies[-1] = "$referenceRoot/R007/results/frozen/C_REFERENCE_003/REVIEW_SCOPE_003.md"
$newReads = foreach ($relative in $newBodies) {
    $relative=$relative.Replace('\','/')
    $file=Get-Item -LiteralPath (Resolve-TaskFile $relative)
    $hash=Get-TaskHash $relative
    $bind=$bindingMap[$relative]
    $matched=$null
    if ($null -ne $bind) { $matched=($hash -eq $bind.sha256 -and $file.Length -eq $bind.bytes) }
    $scope='Complete text read; source/context only, not new independent acceptance.'
    if ($relative -like '*FIRST_REPORT*' -or $relative -like '*REVIEW_SCOPE*') { $scope='Complete exact old report/scope; covers only its frozen original object, never the new R008 matrix or residual.' }
    [ordered]@{path=$relative;bytes=$file.Length;sha256=$hash;line_count=@(Get-Content -LiteralPath $relative).Count;read_mode='full_text_this_subround';expected_index_or_supplement_match=$matched;scope=$scope}
}
$metadataPaths=@(
    'input/R007_EXACT_INPUTS.json','input/SOURCE_SUPPLEMENT_002.json',
    'results/R008_B/READ_LEDGER_001.json','results/R008_B/CHECKSUMS.sha256',
    "$referenceRoot/R007/results/frozen/R1_CONTACT_001/FIRST_REPORT_FREEZE.json",
    "$referenceRoot/R007/results/frozen/C_REFERENCE_003/SOURCE_THEOREM_FREEZE_003.json"
)
$metadata = foreach ($relative in $metadataPaths) { [ordered]@{path=$relative;sha256=(Get-TaskHash $relative);read_mode='metadata_full_text_or_machine_parse';proof_body_claim=$false} }
$ledger=[ordered]@{
    problem_id='cb2d/CB2D-R001-20261016';round='R008';subround='B_002';RH_MODE='RETHLAS_ONLY';
    activation_id='CB2D-R008-20261019T012024Z-5719b519';backend_identity='UNKNOWN';requested_model='gpt-6-astra';requested_effort='ultra';
    fixed_baseline=$index.baseline;recorded_at_utc=[DateTime]::UtcNow.ToString('o');
    allowed_history='Only current B workspace; exact prior full-read reuse and specifically bearing supplied source bodies/reports.';
    reused_complete_readings=@($reused);full_reads_this_subround=@($newReads);metadata_reads=@($metadata);
    range_repairs=@('Initial oversized resumption output not counted; each required input subsequently read in full.','A001 1-220 and 221-end.','A002 1-190 and 191-end, with explicit 191-335 reread repairing truncated middle.','R1 contact first report 1-170 and 171-end.','C final-source first report 1-185 and 186-end.');
    selective_rereads=@('A004 first 205 lines and section 6, backed by its hash-matched complete prior read.','B002 section 5.1 and matrix/sign passages, backed by its hash-matched complete prior read.');
    outstanding_dependency_requests=@();new_acceptance_inherited=$false;no_historical_all_chain_reread=$true
}
Write-NewJson 'READ_LEDGER_002.json' $ledger
Write-NewJson 'INPUT_INTEGRITY_002.json' ([ordered]@{
    checked_at_utc=[DateTime]::UtcNow.ToString('o');fixed_baseline=$index.baseline;
    candidate_sha256=$candidateHash;candidate_match=$true;
    old_001_manifest_sha256=$oldManifestHash;old_001_artifacts=@($oldChecks);
    indexed_R007=@($indexedChecks);delivered_supplement=@($supplementChecks);
    prior_full_read_count=@($reused).Count;all_match=$true;mathematical_verification=$false
})
[ordered]@{status='PASS';old_artifacts=@($oldChecks).Count;indexed_R007=@($indexedChecks).Count;supplement=@($supplementChecks).Count;prior_full_reads=@($reused).Count;new_full_reads=@($newReads).Count;candidate=$candidateHash;backend_identity='UNKNOWN'} | ConvertTo-Json -Depth 4
