$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$prefix = 'data/cb2d/CB2D-R001-20261016.refs/'
function WorkspacePath([string]$relative) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $root $relative))
    if (-not $resolved.StartsWith($root + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Path outside workspace' }
    return $resolved
}
function Digest([string]$relative) {
    return (Get-FileHash -LiteralPath (WorkspacePath $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
}
$base = Get-Content -Raw -LiteralPath (WorkspacePath 'results/R007_A/READ_LEDGER.json') | ConvertFrom-Json
foreach ($entry in $base.entries) {
    if ((Digest $entry.path) -ne $entry.sha256) { throw "Previously read source changed: $($entry.path)" }
}
$frozenCount = 0
foreach ($line in (Get-Content -LiteralPath (WorkspacePath 'results/R007_A/CHECKSUMS.sha256'))) {
    if ($line -match '^([0-9a-f]{64})  (.+)$') {
        if ((Digest ('results/R007_A/' + $Matches[2])) -ne $Matches[1]) { throw "Frozen stage-one packet changed: $($Matches[2])" }
        $frozenCount++
    }
}
$frozenA = '7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5'
if ((Digest 'results/R007_A/A001_FULL_SOURCES_AND_CONTINUATION.md') -ne $frozenA) { throw 'A001 frozen hash mismatch' }
$catalog = Get-Content -Raw -LiteralPath (WorkspacePath 'input/REFERENCE_CATALOG.json') | ConvertFrom-Json
$expected = @{}
foreach ($item in $catalog.files) { $expected[$item.file.Replace('\','/')] = $item.sha256.ToLowerInvariant() }
$bManifest = Get-Content -Raw -LiteralPath (WorkspacePath 'input/inbox/B_001/FROZEN_MANIFEST.json') | ConvertFrom-Json
$bHashes = @{}
foreach ($item in $bManifest.files) { $bHashes[$item.path]=$item.sha256 }
$additions = @'
[
 {"path":"data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/A/MIXED_BOUNDARY_SYMBOL_001.md","scope":"FULL","dependency_use":"Complete principal symbol and full-source remainder; distinguish old Delta from B's d"},
 {"path":"data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/A/PHASE_AND_CURRENT_PROBE_002.md","scope":"FULL","dependency_use":"Prior phase nontriviality, normal ratio and degeneracy limitations; no new coverage inferred"},
 {"path":"data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/A/INTERIOR_ALL_MODE_INTERCHANGE_006.md","scope":"FULL","dependency_use":"Original interior all-mode identity and failed sourcewise interchange; new transport avoids that interchange"},
 {"path":"data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/B/M007_ACTUAL_INCOMING_RANGE.md","scope":"FULL","dependency_use":"Complete two-wall Cauchy realization and all resonance; source identity in section 6"},
 {"path":"input/inbox/B_001/B001_ACTUAL_MIXED_SYSTEM.md","scope":"FULL","dependency_use":"Author exact conjugacy/rank/residual system and no assumed acceptance"},
 {"path":"input/inbox/B_001/RESULT.md","scope":"FULL","dependency_use":"B first packet's author scope and open status"},
 {"path":"input/inbox/B_001/FROZEN_MANIFEST.json","scope":"FULL","dependency_use":"Hash binding of supplied B author body"},
 {"path":"results/R007_A/A001_FULL_SOURCES_AND_CONTINUATION.md","scope":"FULL","dependency_use":"Frozen first-packet comparison only; new characteristic proof reconstructed independently"}
]
'@ | ConvertFrom-Json
$entries = foreach ($entry in $additions) {
    $digest = Digest $entry.path
    $wanted = $null
    if ($entry.path.StartsWith($prefix)) { $wanted=$expected[$entry.path.Substring($prefix.Length)] }
    elseif ($entry.path.StartsWith('input/inbox/B_001/')) { $wanted=$bHashes[$entry.path.Substring('input/inbox/B_001/'.Length)] }
    elseif ($entry.path.EndsWith('A001_FULL_SOURCES_AND_CONTINUATION.md')) { $wanted=$frozenA }
    if ($wanted -and $wanted -ne $digest) { throw "New reading hash mismatch: $($entry.path)" }
    [ordered]@{path=$entry.path; sha256=$digest; scope=$entry.scope; dependency_use=$entry.dependency_use; expected_sha256=$wanted; hash_match=$(if($wanted){$true}else{$null})}
}
$reuse = foreach ($entry in $base.entries) {
    if ($entry.path -match 'GLOBAL_PRODUCT_SOURCE_GROWTH|CHARACTERISTIC_BOUNDARY_JUMPS|M_CURVED_REFLECTION_DEFECT|M_FULL_REFLECTION_DEFECT|CURVED_OVAL_REFLECTION_REMAINDER|M_SAME_MEASURE_ENTRANCE|INTERFACE_CHECK|C_CORNER_EXCLUSION_CANDIDATE|ROOT_ADJUDICATION|M_MIXED_COLLAR|RATIO_TRANSFER_AND_FORCED_JET|GLOBAL_SOURCE_GREEN_CORRELATION') {
        [ordered]@{path=$entry.path; sha256=$entry.sha256; scope='FULL'; read_basis='Fully read earlier in this same native session; unchanged hash checked'; dependency_use=$entry.dependency_use}
    }
}
$ledger = [ordered]@{
    role='R007_A'; stage='002'; RH_MODE='RETHLAS_ONLY'; problem_id='cb2d/CB2D-R001-20261016';
    base_ledger='results/R007_A/READ_LEDGER.json'; base_ledger_sha256=(Digest 'results/R007_A/READ_LEDGER.json');
    prior_sources_checked=@($base.entries).Count; stage_one_frozen_files_checked=$frozenCount;
    inherited_scope='C only forces positive original-mu Mixed mass; R1 pending and not assumed; B001 author only';
    source_erratum='Not used; unchanged original N2b is the bearing source';
    additions=@($entries); unchanged_prior_readings_reused=@($reuse)
}
$ledger | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'READ_LEDGER_002.json') -Encoding utf8
$qa = [ordered]@{
    at_utc=[DateTime]::UtcNow.ToString('o'); source_hash_mismatches=0;
    prior_sources_checked=@($base.entries).Count; new_readings=@($entries).Count;
    frozen_stage_one_files_checked=$frozenCount; frozen_A001_sha256=$frozenA;
    B001_sha256=(Digest 'input/inbox/B_001/B001_ACTUAL_MIXED_SYSTEM.md');
    problem_sha256=(Digest 'data/cb2d/CB2D-R001-20261016.md');
    scope='Artifact and source integrity only, not mathematical proof verification'
}
$qa | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'HASH_QA_002.json') -Encoding utf8
$qa | ConvertTo-Json -Depth 5
