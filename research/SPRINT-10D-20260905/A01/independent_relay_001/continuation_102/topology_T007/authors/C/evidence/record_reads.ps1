$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$authorOutput = 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T007/authors/C'
$manifest = Get-Content -Raw (Join-Path $workspace 'INPUT_MANIFEST_C102.json') | ConvertFrom-Json
$reads = @(
@('data/c018_topology/T007.md','complete'),
@('data/c018_topology/T007.refs/USER_TASK.md','complete; separate nontruncated read'),
@('BOUNDARY_C102.json','complete'),
@('INPUT_MANIFEST_C102.json','complete compact read after initial truncation'),
@('.agents/skills/obtain-immediate-conclusions/SKILL.md','complete'),
@('.agents/skills/construct-counterexamples/SKILL.md','complete'),
@('.agents/skills/search-math-results/SKILL.md','complete'),
@('inputs/c102/continuation_101/RESULT.md','complete navigation; no acceptance imported'),
@('inputs/c102/continuation_101/STATEMENT.md','complete'),
@('inputs/c102/continuation_101/PROOF.md','complete'),
@('inputs/c102/continuation_101/topology_T006/ACTUAL_STATE_DOMAIN.md','complete'),
@('inputs/c102/continuation_101/topology_T006/DEPENDENCY_SCOPE.md','complete navigation'),
@('inputs/c102/continuation_101/topology_T006/EVIDENCE_STATUS.md','complete navigation; ambient old verdict labels seen'),
@('inputs/c102/continuation_100/topology_T005/GLOBAL_RETURN_OR_OBSTRUCTION.md','read with initial output truncation; not carrying'),
@('inputs/c102/continuation_100/topology_T005/ATTEMPTS_AND_FAILURES.md','keyword excerpts only'),
@('inputs/c102/continuation_100/topology_T005/DEPENDENCY_SCOPE.md','keyword excerpts only'),
@('inputs/c102/continuation_100/topology_T005/authors/C/ENDPOINT_UNIQUENESS_SCOPE.md','complete'),
@('inputs/c102/continuation_100/topology_T005/authors/C/RADIATING_ADJOINT_PAIRING.md','complete'),
@('inputs/c102/continuation_100/topology_T005/authors/C/RADIATING_MOMENT_COUNTERTEST_ADDENDUM.md','complete'),
@('inputs/c102/C095_v003/manuscript/sections/central.tex','complete'),
@('inputs/c102/C095_v003/manuscript/appendices/infinite_inverse.tex','complete'),
@('inputs/c102/C095_v003/manuscript/appendices/analytic_foundations.tex','complete chunk reads; overlap repaired truncated output'),
@('inputs/c102/C095_v003/revision/ERRATUM_1364.md','complete'),
@('inputs/c099/continuation_098/STATEMENT.md','complete; different staged manifest'),
@('inputs/c099/continuation_098/ATTEMPTS_AND_FAILURES.md','complete; no review report read')
)
$records = foreach ($row in $reads) {
  $relative = $row[0]; $scope = $row[1]
  $absolute = [IO.Path]::GetFullPath((Join-Path $workspace $relative))
  if (-not $absolute.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Read escaped workspace' }
  $fileInfo = Get-Item -LiteralPath $absolute
  $sha = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
  $expected = @($manifest.entries | Where-Object {$_.staged_path -eq $relative})
  [ordered]@{path=$relative;exposure=$scope;bytes=$fileInfo.Length;sha256=$sha;
    manifest_sha256=if($expected.Count){$expected[0].sha256}else{$null};
    equals_manifest=if($expected.Count){$sha -eq $expected[0].sha256 -and $fileInfo.Length -eq $expected[0].bytes}else{$null}}
}
$bad = @($records | Where-Object {$_.equals_manifest -eq $false})
$payload = [ordered]@{utc=[DateTime]::UtcNow.ToString('o');records=$records;manifest_mismatches=$bad.Count;
  excluded_report_contents=@('inputs/c102/continuation_101/topology_T006/reviews/R1/REPORT.md','inputs/c102/continuation_101/topology_T006/reviews/R2/REPORT.md');
  note='Listed R1/R2 paths/hashes visible in required manifest and old scope navigation; report contents never read. No current peer author/reviewer output read.'}
$payload | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath ($authorOutput + '/evidence/READ_HASH_EXPOSURE.json') -Encoding utf8
"Read records: $($records.Count); frozen-manifest mismatches: $($bad.Count)"
if ($bad.Count) { throw 'Read hash mismatch' }

