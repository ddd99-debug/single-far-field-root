$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$taskOutput = Join-Path $taskWorkspace 'results/c018_topology/T038/authors/A'
$taskPaths = @(
 'data/c018_topology/T038.md',
 'data/c018_topology/T038.refs/USER_TASK.md',
 'data/c018_topology/T038.refs/INPUT_BINDING.json',
 'data/c018_topology/T038.refs/USER_MANIFEST.json',
 'results/c018_topology/T038/OLD_THRESHOLD_BINDING_PROOF.md',
 'results/c018_topology/T038/FAMILY_FREEZE.json',
 'data/c018_topology/T038.refs/baseline/ROOT_RESULT.md',
 'data/c018_topology/T038.refs/baseline/ROOT_COLD_REVIEW_SYNTHESIS.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/STATEMENT.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/PROOF.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/P2_COMPLETE_WALL.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/P3_UNIFORM_ASYMPTOTIC.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/P4_HANKEL_AND_OUTGOING.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/DEPENDENCIES.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/SOURCE_BINDING.json',
 'data/c018_topology/T038.refs/baseline/review_packet001/CLAIM_DIFFERENCE.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/CHECKSUMS.sha256',
 'data/c018_topology/T038.refs/baseline/author_clarifications/PULLBACK_MASS_001.md',
 'data/c018_topology/T038.refs/baseline/authors/A/A008_NEXT_OUTPUT_TEST_AND_CORRECTIONS.md',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 '.agents/skills/construct-counterexamples/SKILL.md',
 'results/c018_topology/T038/lead001_GAUNT_COMBINATION.md',
 'results/c018_topology/T038/calculations/GAUNT_CENTRAL_MOMENTS_001.json',
 'results/c018_topology/T038/lead002_SHARPER_ALL_ROOT_ENCLOSURE.md',
 'results/c018_topology/T038/lead003_ANCHOR_AND_ROOT_PAYMENT.md',
 'results/c018_topology/T038/authors/B/B002_COMPLETE_QUADRATIC_K.md',
 'results/c018_topology/T038/authors/B/B003_COMPLETE_CUBIC_AND_QUARTIC_K.md',
 'results/c018_topology/T038/authors/B/EXACT_QUADRATIC_ALGEBRA_RETURN.json',
 'results/c018_topology/T038/authors/C/C001_FIXED_OUTPUT_GREEN_GAIN.md',
 'results/c018_topology/T038/authors/C/C002_COMPLETE_CUBIC_QUARTIC_GAIN.md',
 'results/c018_topology/T038/authors/C/CUBIC_IDENTITY_ACTUAL_RETURN.json'
)
$taskBindings = foreach ($taskRelative in $taskPaths) {
 $taskFull = [IO.Path]::GetFullPath((Join-Path $taskWorkspace $taskRelative))
 if (-not $taskFull.StartsWith($taskWorkspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read path outside workspace' }
 $taskItem = Get-Item -LiteralPath $taskFull
 [ordered]@{ path=$taskRelative; read_status='FULL'; bytes=$taskItem.Length; sha256=(Get-FileHash -LiteralPath $taskFull -Algorithm SHA256).Hash.ToLowerInvariant() }
}
$taskReport = [ordered]@{
 at=[DateTime]::UtcNow.ToString('o'); role='A independent AUTHOR';
 note='Bodies were read FULL in visible tool returns. Hashes observed at this final binding; no atomic filesystem snapshot is asserted. T038 was re-read FULL after an outer-tool truncation. Peer scripts themselves were NOT read or executed; their displayed algebra returns and mathematical modules were read.';
 files=$taskBindings;
 forbidden_external_reads=$false;
 source_labels_are_proof_premises=$false
}
$taskJson = $taskReport | ConvertTo-Json -Depth 8
[IO.File]::WriteAllText((Join-Path $taskOutput 'READ_SCOPE.json'), $taskJson, [Text.UTF8Encoding]::new($false))
$taskBindings | Select-Object path,sha256 | ConvertTo-Json -Depth 3
