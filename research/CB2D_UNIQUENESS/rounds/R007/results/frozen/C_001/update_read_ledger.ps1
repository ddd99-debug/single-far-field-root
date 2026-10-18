$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$referencePrefix = 'data/cb2d/CB2D-R001-20261016.refs/'
$catalog = Get-Content -LiteralPath 'input/REFERENCE_CATALOG.json' -Raw | ConvertFrom-Json
$expected = @{}
foreach ($item in $catalog.files) { $expected[$referencePrefix + $item.file] = $item.sha256 }
$reads = @(
@('AGENTS.md','FULL','workspace and native memory contract'),
@('data/cb2d/CB2D-R001-20261016.md','FULL','original complete target and hypotheses'),
@('input/TASK.md','FULL','authorized lane and research scope'),
@('input/MATH_START.md','FULL','separate Z to T domain and algebra audit'),
@('input/RUN_CLOCK.json','FULL','unique activation clock; no extension'),
@('input/PROJECT_BINDING.json','FULL','problem and activation binding'),
@('input/REFERENCE_CATALOG.json','sections: metadata and machine parse of all entries; bearing entries displayed','expected hashes; not proof evidence'),
@('.agents/skills/obtain-immediate-conclusions/SKILL.md','FULL','local skill'),
@('.agents/skills/query-memory/SKILL.md','FULL','local skill'),
@('.agents/skills/construct-counterexamples/SKILL.md','FULL','local skill'),
@('.agents/skills/search-math-results/SKILL.md','FULL','local skill; no other model permitted'),
@(($referencePrefix+'RECOVERY/reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md'),'FULL','frozen review object only; no later author acceptance inherited'),
@(($referencePrefix+'R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md'),'FULL','complete source logarithms, kernels, both phase jumps and traces'),
@(($referencePrefix+'R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md'),'FULL','fixed-cut conormal and conditional primitive scope'),
@(($referencePrefix+'R005/results/lanes/A/FULL_SOURCE_PRODUCT_AND_CYCLE_004.md'),'FULL','old A004 dt pairing versus path differentiation'),
@(($referencePrefix+'RECOVERY/reviews/frozen_checker/REVIEW_SCOPE.md'),'FULL','old checker scope, not acceptance of erratum'),
@(($referencePrefix+'RECOVERY/reviews/frozen_checker/FIRST_REPORT.md'),'sections: lines 1-131, 217-266, 340-360','old objection, B002/A004 scope and proof boundary'),
@(($referencePrefix+'RECOVERY/reviews/frozen_author/POSTHOC_INTEGRATION.md'),'sections: lines 373-452 (6.1-6.3 bearing clauses)','exact moving-endpoint error and primitive/pairing distinction'),
@(($referencePrefix+'R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md'),'FULL','claimed regular collar and original measure; C not reaudited'),
@(($referencePrefix+'R005/results/lanes/A/ACTUAL_SOURCE_COLLAR_HARDY_007.md'),'FULL','background only; not regular graph source or proof dependency'),
@(($referencePrefix+'R003/results/math/M_MIXED_COLLAR_004.md'),'FULL','C-infinity graph, same-component identity and fixed integer; local domain step only'),
@(($referencePrefix+'R005/results/lanes/B/M007_ACTUAL_INCOMING_RANGE.md'),'FULL','direct-route actual full annular range, all-mode injection and source normalization'),
@(($referencePrefix+'R005/results/lanes/B/M009_TEMPERED_EXTENSION_AND_FLUX.md'),'FULL','prior finite-dimensional, time-reversal and renormalized-flux limitations'),
@(($referencePrefix+'R005/results/lanes/B/M010_COMPLEX_ANNIHILATOR_INVERSE.md'),'FULL','avoid duplicating inverse-annihilator and scalar-transfer route'),
@(($referencePrefix+'R005/results/math/M_UNITARY_ATOM_STRESS_006.md'),'FULL','prior abstract unitary stress and exact scope; no physical realization'),
@('mcp/server.py','sections: lines 131-206 and rg tool-name matches','confirm theorem tool is retrieval interface; no model invocation or service start')
)
$entries = [System.Collections.Generic.List[object]]::new()
if (Test-Path -LiteralPath 'results/R007_C/READ_LEDGER.json') {
  $prior = Get-Content -LiteralPath 'results/R007_C/READ_LEDGER.json' -Raw | ConvertFrom-Json
  foreach ($entry in $prior.entries) { if ($entry.path -notin $reads.ForEach({$_[0]})) { $entries.Add($entry) } }
}
foreach ($read in $reads) {
  $path = $read[0]
  $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  $match = $null
  if ($expected.ContainsKey($path)) {
    $match = $hash -eq $expected[$path]
    if (-not $match) { throw "Catalog hash mismatch: $path" }
  }
  $entries.Add([ordered]@{path=$path;sha256=$hash;bytes=(Get-Item -LiteralPath $path).Length;scope=$read[1];dependency_use=$read[2];catalog_sha256=$expected[$path];catalog_match=$match})
}
$ledger = [ordered]@{role='R007_C';problem_id='cb2d/CB2D-R001-20261016';RH_MODE='RETHLAS_ONLY';history_visibility='authorized bearing originals; no NEW author response before frozen first report';hashes_recorded_after_reads_of_unchanged_local_bytes=$true;entries=@($entries.ToArray())}
$json = $ledger | ConvertTo-Json -Depth 8
[IO.File]::WriteAllText((Join-Path $taskRoot 'results/R007_C/READ_LEDGER.json'), $json+[Environment]::NewLine, [Text.UTF8Encoding]::new($false))
[ordered]@{read_entries=$entries.Count;catalog_matches=@($entries | Where-Object {$_.catalog_match -eq $true}).Count;mismatches=0} | ConvertTo-Json
