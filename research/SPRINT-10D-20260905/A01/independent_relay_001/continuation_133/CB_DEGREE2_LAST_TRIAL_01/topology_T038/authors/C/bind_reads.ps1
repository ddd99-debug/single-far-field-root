$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$roleDir = Join-Path $taskRoot 'results/c018_topology/T038/authors/C'
$readPaths = @(
 'data/c018_topology/T038.md',
 'data/c018_topology/T038.refs/USER_TASK.md',
 'data/c018_topology/T038.refs/USER_MANIFEST.json',
 'data/c018_topology/T038.refs/INPUT_BINDING.json',
 'data/c018_topology/T038.refs/baseline/ROOT_RESULT.md',
 'data/c018_topology/T038.refs/baseline/ROOT_COLD_REVIEW_SYNTHESIS.md',
 'data/c018_topology/T038.refs/baseline/ERRATA_AND_SCOPE.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/STATEMENT.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/PROOF.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/P2_COMPLETE_WALL.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/P3_UNIFORM_ASYMPTOTIC.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/P4_HANKEL_AND_OUTGOING.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/DEPENDENCIES.md',
 'data/c018_topology/T038.refs/baseline/review_packet001/SOURCE_BINDING.json',
 'data/c018_topology/T038.refs/baseline/review_packet001/CHECKSUMS.sha256',
 'data/c018_topology/T038.refs/baseline/review_packet001/CLAIM_DIFFERENCE.md',
 'data/c018_topology/T038.refs/baseline/author_clarifications/PULLBACK_MASS_001.md',
 'data/c018_topology/T038.refs/baseline/authors/A/A008_NEXT_OUTPUT_TEST_AND_CORRECTIONS.md',
 'results/c018_topology/T038/FAMILY_FREEZE.json',
 'results/c018_topology/T038/OLD_THRESHOLD_BINDING_PROOF.md',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 'results/c018_topology/T038/lead001_GAUNT_COMBINATION.md',
 'results/c018_topology/T038/calculations/GAUNT_CENTRAL_MOMENTS_001.json',
 'results/c018_topology/T038/lead002_SHARPER_ALL_ROOT_ENCLOSURE.md',
 'results/c018_topology/T038/lead003_ANCHOR_AND_ROOT_PAYMENT.md',
 'results/c018_topology/T038/authors/A/A003_RIGOROUS_LINEAR_ALL_ROOT.md',
 'results/c018_topology/T038/authors/B/B002_COMPLETE_QUADRATIC_K.md'
)
$inputBinding = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'data/c018_topology/T038.refs/INPUT_BINDING.json') | ConvertFrom-Json
$expected = @{}
$expected['data/c018_topology/T038.md'] = $inputBinding.problem_sha256
foreach ($ref in $inputBinding.refs) { $expected['data/c018_topology/T038.refs/' + $ref.reference_path] = $ref.sha256 }
$expected['results/c018_topology/T038/FAMILY_FREEZE.json'] = '500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009'
$expected['results/c018_topology/T038/OLD_THRESHOLD_BINDING_PROOF.md'] = 'bcfeae81956434fe3f8bf20715262155dee1f26ad63c0d46733fb4ea62328683'
$records = foreach ($rel in $readPaths) {
    $full = [IO.Path]::GetFullPath((Join-Path $taskRoot $rel))
    if (-not $full.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace read blocked' }
    $item = Get-Item -LiteralPath $full
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $full).Hash.ToLowerInvariant()
    $want = $expected[$rel]
    [pscustomobject]@{ path=$rel; bytes=$item.Length; sha256=$hash; read_scope='FULL'; expected_sha256=$want; expected_match= $(if ($null -eq $want) {$null} else {$hash -eq $want}); mathematical_acceptance='not inferred from hash' }
}
$report = [ordered]@{ at=[DateTime]::UtcNow.ToString('o'); role='C AUTHOR'; initial_aggregate_read='PARTIAL due output truncation; repaired by bounded full reads'; all_known_bindings_match=(@($records | Where-Object { $_.expected_match -eq $false }).Count -eq 0); records=$records }
$text = $report | ConvertTo-Json -Depth 8
[IO.File]::WriteAllText((Join-Path $roleDir 'READ_SCOPE.json'), $text + [Environment]::NewLine, [Text.UTF8Encoding]::new($false))
Write-Output $text
