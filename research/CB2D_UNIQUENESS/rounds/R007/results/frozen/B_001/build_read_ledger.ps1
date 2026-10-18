$ErrorActionPreference = 'Stop'
$taskRoot = (Resolve-Path -LiteralPath '.').Path
$referenceRoot = 'data/cb2d/CB2D-R001-20261016.refs/'
$catalog = Get-Content -Raw -LiteralPath 'input/REFERENCE_CATALOG.json' | ConvertFrom-Json
$entries = [System.Collections.Generic.List[object]]::new()
function Add-Read([string]$relativePath, [string]$scope, [string]$use, [string]$catalogKey = '') {
    $resolved = (Resolve-Path -LiteralPath $relativePath).Path
    if (-not $resolved.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Read-ledger path escapes workspace: $relativePath"
    }
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $resolved).Hash.ToLowerInvariant()
    $expected = $null
    if ($catalogKey) {
        $match = @($catalog.files | Where-Object { $_.file -eq $catalogKey })
        if ($match.Count -ne 1) { throw "Catalog key not unique: $catalogKey" }
        $expected = $match[0].sha256
        if ($actual -ne $expected) { throw "Reference hash mismatch: $catalogKey" }
    }
    $entries.Add([ordered]@{path=$relativePath;sha256=$actual;scope=$scope;dependency_use=$use;catalog_sha256=$expected;catalog_match=if($expected){$true}else{$null}})
}
Add-Read 'AGENTS.md' 'FULL' 'Workspace, memory, proof and model-role contract.'
Add-Read 'data/cb2d/CB2D-R001-20261016.md' 'FULL' 'Original authoritative target and immutable hypotheses.'
Add-Read 'input/TASK.md' 'FULL' 'R007 role 5B authorization, success criteria, exclusions and handoff.'
Add-Read 'input/MATH_START.md' 'FULL' 'Research proposal only; its derivative formula was independently rederived.'
Add-Read 'input/RUN_CLOCK.json' 'FULL' 'Unique activation and unchanged hard deadline.'
Add-Read 'input/PROJECT_BINDING.json' 'FULL' 'Problem/activation/baseline binding; no Goal action.'
Add-Read 'input/REFERENCE_CATALOG.json' 'sections: metadata and bearing file records parsed; targeted path listings' 'Locate and bind unchanged originals. Not represented as a full historical proof read.'
Add-Read '.agents/skills/obtain-immediate-conclusions/SKILL.md' 'FULL' 'Local derivation and append-only memory discipline.'
Add-Read '.agents/skills/search-math-results/SKILL.md' 'FULL' 'Bounded native theorem retrieval and web fallback; no new theorem imported.'
Add-Read '.agents/skills/construct-counterexamples/SKILL.md' 'FULL' 'Nonphysical countertests of two proposed implications.'
Add-Read 'mcp/server.py' 'sections: search_arxiv_theorems lines 161-203 and exposed tool wrappers; adjacent excerpt only' 'Check that theorem retrieval is a search request, not starting a verifier or another prover.'

$full = [ordered]@{
'R005/results/PROOF.md'='Complete C body; inherit only audited same-source, same-S, original-mu positive mixed mass. Not independent full-chain re-audit.'
'R005/results/reviews/corner_scope/frozen/DEPENDENCIES.md'='Exact C dependency and evidence boundaries.'
'R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md'='Same original angular measure and fixed-layer localization; no conditioned mean.'
'R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md'='Original fixed endpoints, both phase definitions, jumps (9),(21),(22), full turns, complete source.'
'R002/results/lanes/I/INTERFACE_CHECK.md'='Actual source regularity, annular full resonance trace equivalence, outer-wall scope.'
'R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md'='Complete E/J/log kernels, original plane and actual two-phase product domain.'
'R002/results/math/M_GLOBAL_LOG_LIFT_004.md'='Same normalized S, canonical R, both zero equations; properness only over ambient interior compact sets.'
'R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md'='One-sided smooth source proof; diagonal exclusion not transferred to mixed points.'
'R003/results/math/M_MIXED_COLLAR_004.md'='Complete actual regular collar proof, actual integer and both phases on same S.'
'R003/results/math/M_ANGULAR_ARRIVALS_001.md'='Original disk probability, nontangential limits and direct Privalov proof.'
'R003/results/math/M_GENERIC_SOURCE_ARRIVALS_003.md'='Same-mu marginal domination and precise genericity scope; stronger boundary-jet chain not re-audited here.'
'R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md'='Full source-period primitive with open-path endpoint terms and compact-collision limitations.'
'R006/results/lanes/A/RATIO_TRANSFER_AND_FORCED_JET_001.md'='Prior mismatch/forcing calculation; avoid duplication and preserve nonzero forcing.'
'R005/results/lanes/A/MIXED_BOUNDARY_SYMBOL_001.md'='Prior tangent-symbol result and exact limits; distinguish its defect from the new real-rank determinant.'
'R005/results/lanes/A/PHASE_AND_CURRENT_PROBE_002.md'='Prior phase noncriticality and single-point flat mismatch test; no claim of novelty for those results.'
'R003/results/math/FAILED_ENDPOINT_JET_BRIDGE_009.md'='Previous failure of all-order endpoint differentiation; retain nonlocal and n terms.'
}
foreach ($key in $full.Keys) { Add-Read ($referenceRoot+$key) 'FULL' $full[$key] $key }
Add-Read ($referenceRoot+'R004/results/lanes/B/LOCALIZED_ANGULAR_ACTION_003.md') 'sections: 2 full (positive-mass localization and finite path accounting); later sections inspected, not imported' 'Bearing localization proof only, no positive kernel or global Fubini assertion.' 'R004/results/lanes/B/LOCALIZED_ANGULAR_ACTION_003.md'

$ledger = [ordered]@{
 schema='R007_B_READ_LEDGER_v1';role='B';problem_id='cb2d/CB2D-R001-20261016';RH_MODE='RETHLAS_ONLY';
 history_visibility='authorized task packet and cataloged originals inside this workspace';
 note='All listed bearing reference bytes checked against the task catalog at ledger freeze; scope records actual reading, not acquisition. Recovery SOURCE_ENDPOINT_ERRATUM was not used or independently certified by B.';
 entries=$entries
}
$ledger | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 -LiteralPath 'results/R007_B/READ_LEDGER.json'
"PASS: $($entries.Count) read entries; $(@($entries | Where-Object {$_.catalog_match -eq $true}).Count) cataloged original hashes match."
