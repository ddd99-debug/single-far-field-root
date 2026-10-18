$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outputDir = Join-Path $workspace 'results/R007_B'
$referencePrefix = 'data/cb2d/CB2D-R001-20261016.refs/'
$catalog = Get-Content -Raw -LiteralPath 'input/REFERENCE_CATALOG.json' | ConvertFrom-Json
$prior = Get-Content -Raw -LiteralPath 'results/R007_B/READ_LEDGER.json' | ConvertFrom-Json

function Get-LocalDigest([string]$relative) {
    $resolved = (Resolve-Path -LiteralPath (Join-Path $workspace $relative)).Path
    if (-not $resolved.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Path escaped workspace: $relative"
    }
    return (Get-FileHash -Algorithm SHA256 -LiteralPath $resolved).Hash.ToLowerInvariant()
}

$entries = [Collections.Generic.List[object]]::new()
$priorChecks = [Collections.Generic.List[object]]::new()
foreach ($entry in $prior.entries) {
    $digest = Get-LocalDigest $entry.path
    if ($digest -ne $entry.sha256) { throw "Same-session source changed: $($entry.path)" }
    $priorChecks.Add([ordered]@{path=$entry.path; unchanged=$true; sha256=$digest})
    $entries.Add([ordered]@{
        path=$entry.path; sha256=$digest; scope=$entry.scope
        reading_session='R007 native B: earlier complete/section reading, unchanged in this session'
        stage2_check='SHA256 equality; exact bearing clauses revisited where used'
        dependency_use=$entry.dependency_use
        catalog_sha256=$entry.catalog_sha256; catalog_match=$entry.catalog_match
    })
}

$newReads = @(
    @('results/R007_B/B001_ACTUAL_MIXED_SYSTEM.md','FULL: author derivation in the same session; exact derivative and rank clauses reused','Immutable first-stage complete mixed system; no new audit claimed'),
    @('.agents/skills/direct-proving/SKILL.md','FULL','Direct derivation, concrete failures and append-only memory discipline'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/results/math/B/BOUNDARY_JET_PROOF_001.md','FULL','Finite actual source-zero set; source-phase nontriviality from original unit plane; no new target exclusion'),
    @('input/frozen_reference_v1/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md','FULL','Conditional new full-reference theorem; independently reconstructed bearing reference, evolution, splitting and entire transition; not adjudicated here'),
    @('input/frozen_reference_v1/FROZEN_MANIFEST.json','FULL','Exact A002 hash and pending-author status binding'),
    @('input/inbox/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md','FULL','Bearing author proof for graph-to-full-phase-to-physical continuation with finite paths and actual deck corrections'),
    @('input/inbox/A_001/FROZEN_MANIFEST.json','FULL','A001 immutable supplied-copy hash; external source path was not followed'),
    @('input/inbox/R1_CONTACT_001/FIRST_REPORT.md','FULL','Scoped contact equivalence reconstruction; does not review new B002 or force its premise'),
    @('input/inbox/R1_CONTACT_001/REVIEW_SCOPE.md','FULL','Exact limitation of R1 review'),
    @('input/inbox/R1_CONTACT_001/FIRST_REPORT_FREEZE.json','FULL','Frozen report and candidate binding')
)
foreach ($item in $newReads) {
    $relative = $item[0]
    $digest = Get-LocalDigest $relative
    $catalogDigest = $null
    $catalogMatch = $null
    if ($relative.StartsWith($referencePrefix)) {
        $catalogRelative = $relative.Substring($referencePrefix.Length)
        $match = @($catalog.files | Where-Object { $_.file -eq $catalogRelative })
        if ($match.Count -ne 1) { throw "Missing unique catalog source: $relative" }
        $catalogDigest = $match[0].sha256
        $catalogMatch = ($digest -eq $catalogDigest)
        if (-not $catalogMatch) { throw "Catalog mismatch: $relative" }
    }
    $entries.Add([ordered]@{
        path=$relative; sha256=$digest; scope=$item[1]
        reading_session='R007 native B stage 002'
        dependency_use=$item[2]
        catalog_sha256=$catalogDigest; catalog_match=$catalogMatch
    })
}

$frozenBindings = @(
    @('input/frozen_reference_v1/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md','d72e1d8adeb4afcc3f6045e60867ac3c518784b658adddf7a1a15c122f5626cc'),
    @('input/inbox/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md','7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5'),
    @('input/inbox/R1_CONTACT_001/FIRST_REPORT.md','206f53a390c3ab852a5143d8688fdf158a986e71c3a7e8d047663bce9e6de39e')
)
$frozenChecks = foreach ($binding in $frozenBindings) {
    $digest = Get-LocalDigest $binding[0]
    if ($digest -ne $binding[1]) { throw "Frozen binding mismatch: $($binding[0])" }
    [ordered]@{path=$binding[0]; sha256=$digest; expected_sha256=$binding[1]; match=$true}
}

$oldArtifactChecks = foreach ($line in Get-Content -LiteralPath 'results/R007_B/CHECKSUMS.sha256') {
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Invalid first-stage checksum line' }
    $expected = $Matches[1]
    $relative = 'results/R007_B/' + $Matches[2]
    $digest = Get-LocalDigest $relative
    if ($digest -ne $expected) { throw "First-stage artifact changed: $relative" }
    [ordered]@{path=$relative; sha256=$digest; unchanged=$true}
}

$ledger = [ordered]@{
    schema='R007_B_READ_LEDGER_002_v1'
    problem_id='cb2d/CB2D-R001-20261016'
    RH_MODE='RETHLAS_ONLY'
    scope_note='FULL means the proof body was read, either this stage or earlier in this same unchanged session as explicitly marked. Prior ledger entries remain as history provenance; B002 sections identify actual mathematical dependencies. No outside-workspace path was followed.'
    stage2_full_rereads=@('AGENTS.md','input/RUN_CLOCK.json','R005 MIXED_BOUNDARY_SYMBOL_001 bearing full body from same-session reads','R005 PHASE_AND_CURRENT_PROBE_002','R006 RATIO_TRANSFER_AND_FORCED_JET_001')
    entries=$entries
}
$ledger | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $outputDir 'READ_LEDGER_002.json') -Encoding utf8

$integrity = [ordered]@{
    schema='R007_B_INTEGRITY_002_v1'
    checked_at_utc=[DateTime]::UtcNow.ToString('o')
    checks_are_not_proof_verification=$true
    hard_end_utc='2026-10-18T21:21:40.818543Z'
    prior_read_entries_unchanged=$priorChecks
    frozen_bindings=$frozenChecks
    first_stage_artifacts_unchanged=$oldArtifactChecks
    new_ledger_entries=$entries.Count
}
$integrity | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $outputDir 'INTEGRITY_002.json') -Encoding utf8

$artifacts = @(
    'B002_SOURCE_REGULARITY_ATTACK.md',
    'RESULT_002.md',
    'STATE_DELTA_002.json',
    'DEPENDENCY_GRAPH_002.mmd',
    'READ_LEDGER_002.json',
    'SEARCH_002_REFLECTION.json',
    'INTEGRITY_002.json',
    'finalize_002.ps1'
)
$checksumLines = foreach ($name in $artifacts) {
    $digest = Get-LocalDigest ('results/R007_B/' + $name)
    "$digest  $name"
}
$checksumLines | Set-Content -LiteralPath (Join-Path $outputDir 'CHECKSUMS_002.sha256') -Encoding ascii

[ordered]@{
    prior_read_entries_unchanged=$priorChecks.Count
    frozen_bindings_matched=@($frozenChecks).Count
    first_stage_artifacts_unchanged=@($oldArtifactChecks).Count
    read_ledger_entries=$entries.Count
    new_artifacts_hashed=$artifacts.Count
    proof_verification_performed=$false
} | ConvertTo-Json
