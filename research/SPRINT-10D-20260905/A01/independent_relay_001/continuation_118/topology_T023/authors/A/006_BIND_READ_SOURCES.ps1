$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$ownedPath = [IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T023/authors/A'))
if (-not $ownedPath.StartsWith($taskRoot.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Owned path escaped current workspace' }
$manifestPath = Join-Path $taskRoot 'INPUT_MANIFEST_C118.json'
$manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
$readPaths = @(
 'data/c018_topology/T023/refs/USER_TASK.md',
 'data/c018_topology/T023/refs/USER_AUTHORIZATION.md',
 'BOUNDARY_C118.json',
 'INPUT_MANIFEST_C118.json',
 'results/c018_topology/T023/ACTUAL_OBJECT_AND_SPACES.md',
 'results/c018_topology/T023/owner_trial_scope_001.md',
 'results/c018_topology/T023/owner_actual_linear_trial_002.md',
 'results/c018_topology/T023/lead/001_REAL_NORMAL_TRIAL.md',
 'results/c018_topology/T023/lead/002_PHYSICAL_STEP_DEFECT_AND_SOURCE_COST.md',
 'results/c018_topology/T023/lead/003_LINEAR_TRIAL_EXACT_COMPARISON.md',
 'results/c018_topology/T023/lead/004_TWO_PRECONDITIONED_TRIALS_COMPARISON.md',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 '.agents/skills/construct-counterexamples/SKILL.md',
 'inputs/c118/C117/RESULT.md',
 'inputs/c118/C117/RESUME.md',
 'inputs/c118/C117/ROOT_MATHEMATICAL_ADJUDICATION.md',
 'inputs/c118/C117/topology_T022/ACTUAL_FAMILY_AND_SOURCE.md',
 'inputs/c118/C117/topology_T022/NATURAL_CONTROL_DRIFT.md',
 'inputs/c118/C117/topology_T022/lead/001_ENDPOINT_COMPARISON_TEST.md',
 'inputs/c118/C117/topology_T022/lead/002_COMPLETE_NORM_AND_TRANSPORT_TEST.md',
 'inputs/c118/C117/topology_T022/lead/003_DOMAIN_COMPARISON_AND_CURRENT_SELECTION.md',
 'inputs/c118/C117/topology_T022/lead/004_NATURAL_NORMALIZED_GEOMETRY_TEST.md',
 'inputs/c118/C117/topology_T022/lead/005_ACTUAL_ANCHOR_DUAL_SUBSTITUTION.md',
 'inputs/c118/C117/topology_T022/lead/007_SPHERICAL_FORWARD_CONSTANTS.md',
 'inputs/c118/C117/topology_T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md',
 'inputs/c118/C117/topology_T022/authors/A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md',
 'inputs/c117/C116/topology_T021/review_packet001/A002_COMPLETE_RESPONSE.md',
 'inputs/c117/C116/topology_T021/review_packet001/C095_infinite_inverse.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C095_central.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C095_analytic_foundations.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C095_certificate.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C105_PROOF.md',
 'inputs/c117/C116/topology_T021/review_packet001/C110_CENTER_REPAIR.md',
 'inputs/c117/C116/topology_T021/review_packet001/C111_STATEMENT.md',
 'inputs/c117/C116/topology_T021/review_packet001/C111_PROOF.md',
 'inputs/c117/C116/topology_T021/review_packet001/C112_OFF_ZERO_PDE.md',
 'inputs/c108/C107/CORPUS_INDEX_USAGE.md',
 'inputs/c108/C107/REUSE_AND_CORRECTIONS.md',
 'inputs/c108/C107/C106_NOVELTY_MATRIX.md'
)
$rows = foreach ($relative in $readPaths) {
 $absolute = [IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
 if (-not $absolute.StartsWith($taskRoot.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase)) { throw "Read path escaped workspace: $relative" }
 $file = Get-Item -LiteralPath $absolute
 $actualHash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
 $entry = @($manifest.entries | Where-Object { $_.staged_path -eq $relative })
 $status = 'CURRENT_FILE_NOT_LISTED_IN_INPUT_MANIFEST'
 if ($entry.Count -gt 0) {
   $matching = @($entry | Where-Object { $_.sha256 -eq $actualHash -and [long]$_.bytes -eq $file.Length })
   if ($matching.Count -ne $entry.Count) { $status = 'MISMATCH' } else { $status = 'MATCH' }
 }
 [ordered]@{path=$relative;bytes=$file.Length;sha256=$actualHash;manifest_status=$status;manifest_entries=$entry.Count}
}
$output = [ordered]@{
 schema='c118-author-A-source-binding-v1';time_utc=[DateTime]::UtcNow.ToString('o');
 baseline='dd1c01d1ab9afba4d86927998f8b404a08c9c816';
 binding_scope='Bytes at author closeout; see READ_SCOPE for actual text exposure. Hashing does not imply complete proof reading, replay, or verification.';
 same_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';
 mismatches=@($rows | Where-Object { $_.manifest_status -eq 'MISMATCH' }).Count;
 files=$rows
}
$outPath = Join-Path $ownedPath '008_SOURCE_BINDINGS.json'
if (Test-Path -LiteralPath $outPath) { throw 'Append-only output already exists; choose a new numbered receipt rather than overwrite' }
$json = $output | ConvertTo-Json -Depth 7
[IO.File]::WriteAllText($outPath, $json + "`n", [Text.UTF8Encoding]::new($false))
$output | Select-Object schema,time_utc,mismatches,@{Name='file_count';Expression={$_.files.Count}},@{Name='manifest_matches';Expression={@($_.files | Where-Object {$_.manifest_status -eq 'MATCH'}).Count}} | ConvertTo-Json
if ($output.mismatches -ne 0) { exit 2 }
