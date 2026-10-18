$ErrorActionPreference = 'Stop'
$stageWorkspace = (Get-Location).Path
$stageOutput = Join-Path $stageWorkspace 'results/R007_B'
$stagePrior = Get-Content -Raw -LiteralPath 'results/R007_B/READ_LEDGER_002.json' | ConvertFrom-Json
$stageCatalog = Get-Content -Raw -LiteralPath 'input/REFERENCE_CATALOG.json' | ConvertFrom-Json
$stageReferencePrefix = 'data/cb2d/CB2D-R001-20261016.refs/'

function Resolve-StageLocal([string]$relative) {
    $resolved = (Resolve-Path -LiteralPath (Join-Path $stageWorkspace $relative)).Path
    if (-not $resolved.StartsWith($stageWorkspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Path escaped workspace: $relative"
    }
    return $resolved
}

function Get-StageDigest([string]$relative) {
    return (Get-FileHash -Algorithm SHA256 -LiteralPath (Resolve-StageLocal $relative)).Hash.ToLowerInvariant()
}

$stageEntries = [Collections.Generic.List[object]]::new()
$stagePriorChecks = [Collections.Generic.List[object]]::new()
foreach ($entry in $stagePrior.entries) {
    $digest = Get-StageDigest $entry.path
    if ($digest -ne $entry.sha256) { throw "Prior read source changed: $($entry.path)" }
    if ($entry.path.StartsWith($stageReferencePrefix)) {
        $catalogRelative = $entry.path.Substring($stageReferencePrefix.Length)
        $matchesInCatalog = @($stageCatalog.files | Where-Object { $_.file -eq $catalogRelative })
        if ($matchesInCatalog.Count -ne 1 -or $matchesInCatalog[0].sha256 -ne $digest) {
            throw "Original reference catalog mismatch: $($entry.path)"
        }
    }
    $stagePriorChecks.Add([ordered]@{path=$entry.path; sha256=$digest; unchanged=$true})
    $reading = 'Same-session prior reading retained; hash unchanged. No whole-history reread.'
    if ($entry.path -in @('AGENTS.md','input/RUN_CLOCK.json','data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md','.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/search-math-results/SKILL.md')) {
        $reading = 'FULL reread in stage B003; unchanged same-session source.'
    }
    $stageEntries.Add([ordered]@{
        path=$entry.path; sha256=$digest; scope=$entry.scope
        reading_session=$reading
        dependency_use=$entry.dependency_use
        stage3_use='Inherited provenance; actual bearing dependencies identified in B003 sections 2-9. Earlier unrelated branches are not promoted.'
        catalog_sha256=$entry.catalog_sha256; catalog_match=$entry.catalog_match
    })
}

$stageNewReads = @(
    @('.agents/skills/query-memory/SKILL.md','FULL','Native memory retrieval and exact failed-path reuse'),
    @('results/R007_B/B002_SOURCE_REGULARITY_ATTACK.md','FULL: author proof in this same session; unchanged','Exact complete histories and conditional local Banach-space continuation; newly supplied R1 review scoped to this hash'),
    @('results/R007_B/RESULT_002.md','FULL','Prior status preserved, with prospective review-status update only'),
    @('results/R007_B/STATE_DELTA_002.json','FULL','Prior unresolved sectors and original-measure debt; unchanged'),
    @('results/R007_B/READ_LEDGER_002.json','FULL: structured ledger parsed','Same-session hash reuse and original source provenance'),
    @('input/inbox/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md','FULL','Exact full history, frozen quadratic/cubic types, preserved vertical trace and qualified sector coverage; AUTHOR only, no C review supplied'),
    @('input/inbox/A_DEGENERATE_004/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md','sections: 1; 2 lines 92-255; physical normalization lines 289-303; 5 lines 410-478; reflection/growth lines 562-595','Complete source decomposition, characteristic trace, additive splitting and phase reflection independently reconstructed in B003'),
    @('input/inbox/A_DEGENERATE_004/FROZEN_MANIFEST.json','FULL','All supplied local files checked against frozen hashes; external provenance source path not followed'),
    @('input/inbox/R1_B_CONTINUATION_003/FIRST_REPORT_003.md','FULL','Actual independent scoped reconstruction of B002 conditional continuation; not B003, A004 or full-target review'),
    @('input/inbox/R1_B_CONTINUATION_003/FIRST_REPORT_FREEZE_003.json','FULL','Exact reviewed-object hash and limited review status'),
    @('input/inbox/R1_B_CONTINUATION_003/FROZEN_MANIFEST.json','FULL','All supplied local file hashes checked'),
    @('input/inbox/MAIN_003/PERSONAL_DERIVATION_003.md','FULL','Executed complete-source connector, period, plane and transition attack; no new positivity or free-density substitution'),
    @('input/inbox/MAIN_003/FROZEN_MANIFEST.json','FULL','All supplied local file hashes checked'),
    @('input/inbox/MAIN004_WORKING_SNAPSHOT/PERSONAL_DERIVATION_004.md','FULL','Incomplete author reduced E/delta/numerator and fold/cubic drift snapshot; independently checked only the equations used'),
    @('input/inbox/MAIN004_WORKING_SNAPSHOT/SNAPSHOT_BINDING.json','FULL','Exact INCOMPLETE snapshot hash, size and freeze time; no live-main verdict inferred')
)
foreach ($item in $stageNewReads) {
    $stageEntries.Add([ordered]@{
        path=$item[0]; sha256=(Get-StageDigest $item[0]); scope=$item[1]
        reading_session='R007 native B stage 003, unless same-session reuse explicitly stated'
        dependency_use=$item[2]
    })
}

$stageManifestChecks = [Collections.Generic.List[object]]::new()
$manifestPaths = @(
    'input/inbox/A_DEGENERATE_004/FROZEN_MANIFEST.json',
    'input/inbox/R1_B_CONTINUATION_003/FROZEN_MANIFEST.json',
    'input/inbox/MAIN_003/FROZEN_MANIFEST.json'
)
foreach ($manifestPath in $manifestPaths) {
    $manifest = Get-Content -Raw -LiteralPath (Resolve-StageLocal $manifestPath) | ConvertFrom-Json
    $baseDir = Split-Path $manifestPath -Parent
    foreach ($file in $manifest.files) {
        $localRelative = (Join-Path $baseDir $file.path).Replace('\','/')
        $digest = Get-StageDigest $localRelative
        $size = (Get-Item -LiteralPath (Resolve-StageLocal $localRelative)).Length
        if ($digest -ne $file.sha256 -or $size -ne $file.bytes) {
            throw "Supplied manifest mismatch: $localRelative"
        }
        $stageManifestChecks.Add([ordered]@{
            manifest=$manifestPath; path=$localRelative; sha256=$digest; bytes=$size; match=$true
            proof_body_read=($localRelative -in $stageEntries.path)
        })
    }
}

$stageFrozenBindings = @(
    @('input/inbox/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md','1c4d4e8fa677ae4e8decdb038cd683f39c0deb24a92dca6572db6d340cc28633'),
    @('input/inbox/A_DEGENERATE_004/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md','113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21'),
    @('input/inbox/R1_B_CONTINUATION_003/FIRST_REPORT_003.md','5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b'),
    @('input/inbox/MAIN_003/PERSONAL_DERIVATION_003.md','8e797e56cb19e20ca933830e6c744e1fad11ceec14feabe84111616c90c84279'),
    @('input/inbox/MAIN004_WORKING_SNAPSHOT/PERSONAL_DERIVATION_004.md','4e5050eae44080a6da54e15617ab87e8e914e437c65d785596d9318d730992e7'),
    @('results/R007_B/B002_SOURCE_REGULARITY_ATTACK.md','8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb')
)
$stageBindingChecks = foreach ($binding in $stageFrozenBindings) {
    $digest = Get-StageDigest $binding[0]
    if ($digest -ne $binding[1]) { throw "Explicit input binding mismatch: $($binding[0])" }
    [ordered]@{path=$binding[0]; sha256=$digest; expected_sha256=$binding[1]; match=$true}
}

$snapshot = Get-Content -Raw -LiteralPath 'input/inbox/MAIN004_WORKING_SNAPSHOT/SNAPSHOT_BINDING.json' | ConvertFrom-Json
$snapshotPath = 'input/inbox/MAIN004_WORKING_SNAPSHOT/PERSONAL_DERIVATION_004.md'
if ($snapshot.sha256 -ne (Get-StageDigest $snapshotPath) -or $snapshot.bytes -ne (Get-Item -LiteralPath (Resolve-StageLocal $snapshotPath)).Length) {
    throw 'MAIN004 snapshot binding mismatch'
}
if ($snapshot.status -ne 'INCOMPLETE_WORKING_MAIN004_AUTHOR_DRAFT_NOT_REVIEWED') { throw 'Unexpected snapshot status' }
$reportBinding = Get-Content -Raw -LiteralPath 'input/inbox/R1_B_CONTINUATION_003/FIRST_REPORT_FREEZE_003.json' | ConvertFrom-Json
if ($reportBinding.reviewed_object_sha256 -ne (Get-StageDigest 'results/R007_B/B002_SOURCE_REGULARITY_ATTACK.md')) {
    throw 'R1 reviewed object differs from preserved B002'
}

$stageOldArtifactChecks = [Collections.Generic.List[object]]::new()
foreach ($checksumFile in @('results/R007_B/CHECKSUMS.sha256','results/R007_B/CHECKSUMS_002.sha256')) {
    foreach ($line in Get-Content -LiteralPath $checksumFile) {
        if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw "Invalid checksum line in $checksumFile" }
        $expected = $Matches[1]
        $relative = 'results/R007_B/' + $Matches[2]
        $digest = Get-StageDigest $relative
        if ($digest -ne $expected) { throw "Prior output changed: $relative" }
        $stageOldArtifactChecks.Add([ordered]@{path=$relative; sha256=$digest; unchanged=$true; checksum_manifest=$checksumFile})
    }
}

$stageLedger = [ordered]@{
    schema='R007_B_READ_LEDGER_003_v1'; problem_id='cb2d/CB2D-R001-20261016'; RH_MODE='RETHLAS_ONLY'
    scope_note='FULL records complete reading this stage or explicitly marked unchanged prior reading in this same session. Hash-only manifest entries are not claimed as proof-body reads. Native memory was initialized/read through MCP before reasoning; memory writes are append-only. No external provenance path was followed.'
    primary_bearing_original='data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md'
    entries=$stageEntries
}
$stageLedger | ConvertTo-Json -Depth 14 | Set-Content -LiteralPath (Join-Path $stageOutput 'READ_LEDGER_003.json') -Encoding utf8

$stageIntegrity = [ordered]@{
    schema='R007_B_INTEGRITY_003_v1'; checked_at_utc=[DateTime]::UtcNow.ToString('o')
    checks_are_not_mathematical_verification=$true
    hard_end_utc='2026-10-18T21:21:40.818543Z'
    prior_read_entries_unchanged=$stagePriorChecks
    supplied_manifest_files=$stageManifestChecks
    explicit_frozen_bindings=$stageBindingChecks
    snapshot_status=$snapshot.status
    snapshot_frozen_at_utc=$snapshot.at_utc
    R1_reviewed_B002_hash_matches=$true
    prior_output_artifacts_unchanged=$stageOldArtifactChecks
    source_manifest_provenance_paths_followed=$false
    new_ledger_entries=$stageEntries.Count
}
$stageIntegrity | ConvertTo-Json -Depth 14 | Set-Content -LiteralPath (Join-Path $stageOutput 'INTEGRITY_003.json') -Encoding utf8

$stageJsonFiles = @('STATE_DELTA_003.json','READ_LEDGER_003.json','SEARCH_003_SOURCE_CLASS.json','INTEGRITY_003.json')
foreach ($name in $stageJsonFiles) {
    $null = Get-Content -Raw -LiteralPath (Join-Path $stageOutput $name) | ConvertFrom-Json
}

$stageArtifacts = @(
    'B003_ACTUAL_SOURCE_CLASS_TEST.md','RESULT_003.md','STATE_DELTA_003.json',
    'DEPENDENCY_GRAPH_003.mmd','READ_LEDGER_003.json','SEARCH_003_SOURCE_CLASS.json',
    'INTEGRITY_003.json','finalize_003.ps1'
)
$stageChecksumLines = foreach ($name in $stageArtifacts) {
    $digest = Get-StageDigest ('results/R007_B/' + $name)
    "$digest  $name"
}
$stageChecksumLines | Set-Content -LiteralPath (Join-Path $stageOutput 'CHECKSUMS_003.sha256') -Encoding ascii

[ordered]@{
    prior_read_entries_unchanged=$stagePriorChecks.Count
    supplied_manifest_files_checked=$stageManifestChecks.Count
    explicit_frozen_bindings_checked=$stageBindingChecks.Count
    prior_artifacts_unchanged=$stageOldArtifactChecks.Count
    read_ledger_entries=$stageEntries.Count
    new_artifact_checksums=$stageArtifacts.Count
    valid_json_files=$stageJsonFiles.Count
    verdict='CHECKPOINT'
} | ConvertTo-Json
