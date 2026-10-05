$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$owned = Join-Path $workspace 'results/c018_topology/T021/authors/B'
$expectedOwned = [IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T021/authors/B'))
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne $expectedOwned) { throw 'Unexpected evidence script directory' }
$paths = @(
'data/c018_topology/T021/refs/USER_TASK.md',
'data/c018_topology/T021/refs/USER_AUTHORIZATION.md',
'BOUNDARY_C116.json',
'INPUT_MANIFEST_C116.json',
'SUPPLEMENTAL_INPUT_MANIFEST_C116_001.json',
'.agents/skills/obtain-immediate-conclusions/SKILL.md',
'.agents/skills/construct-counterexamples/SKILL.md',
'results/c018_topology/T021/ACTUAL_AUGMENTED_SEED_FAMILY.md',
'inputs/c108/C095/manuscript/sections/central.tex',
'inputs/c108/C095/manuscript/sections/parameter_order.tex',
'inputs/c108/C095/manuscript/appendices/analytic_foundations.tex',
'inputs/c108/C095/manuscript/appendices/infinite_inverse.tex',
'inputs/c116/C115/topology_T020/review_packet002/DEFINITIONS.md',
'inputs/c116/C115/topology_T020/review_packet002/DEPENDENCIES.md',
'inputs/c116/C115/topology_T020/review_packet002/originals/C105_PROOF.md',
'inputs/c116/C115/topology_T020/review_packet002/originals/C111_PROOF.md',
'inputs/c116/C115/topology_T020/review_packet002/originals/C111_STATEMENT.md',
'inputs/c116/C115/topology_T020/review_packet002/originals/C112_OFF_ZERO_PDE.md',
'inputs/c116/C115/topology_T020/review_packet002/originals/C110_CENTER_REPAIR.md',
'inputs/c108/priors/C100/p002_PROOF.md',
'inputs/c108/priors/C101/p002_PROOF.md',
'inputs/c107/BLOB_INDEX.jsonl',
'inputs/c116/SUPPLEMENTAL_PRIORS/C100/GLOBAL_RETURN_OR_OBSTRUCTION.md',
'inputs/c116/SUPPLEMENTAL_PRIORS/C100/CENTERED_RANGE_ADDENDUM01.md',
'inputs/c116/SUPPLEMENTAL_PRIORS/C100/A_GLOBAL_RETURN_OR_OBSTRUCTION.md',
'inputs/c116/SUPPLEMENTAL_PRIORS/C101/INCIDENT_CONTROL_ENDPOINT.md',
'inputs/c116/SUPPLEMENTAL_PRIORS/C101/REAL_CONTROLS_AND_DEPARTURE.md',
'results/c018_topology/T021/lead/001_SOURCE_ALGEBRA_AND_ENDPOINT_TEST.md',
'results/c018_topology/T021/lead/002_EXACT_OLD_DOMAIN_DAMPED_FAMILY.md',
'results/c018_topology/T021/authors/A/DERIVATION_001.md',
'results/c018_topology/T021/authors/A/DERIVATION_002_COMPLETE_RESPONSE.md',
'results/c018_topology/T021/authors/A/DERIVATION_003_ACTUAL_SIGNED_DRIFT.md'
)
$manifest = Get-Content -LiteralPath (Join-Path $workspace 'INPUT_MANIFEST_C116.json') -Raw | ConvertFrom-Json
$supplement = Get-Content -LiteralPath (Join-Path $workspace 'SUPPLEMENTAL_INPUT_MANIFEST_C116_001.json') -Raw | ConvertFrom-Json
$expected = @{}
foreach ($e in $manifest.entries) { $expected[$e.staged_path.Replace('\','/')] = $e.sha256 }
foreach ($e in $supplement.entries) { $expected[$e.native_alias.Replace('\','/')] = $e.sha256 }
$entries = foreach ($rel in $paths) {
    $full = [IO.Path]::GetFullPath((Join-Path $workspace $rel))
    if (-not $full.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read path escaped workspace' }
    $file = Get-Item -LiteralPath $full
    $sha = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
    $exp = $expected[$rel]
    $comparison = if ($exp) { if ($sha -eq $exp.ToLowerInvariant()) {'MATCH'} else {'MISMATCH'} } else {'NO_HASH_IN_CHECKED_MANIFESTS'}
    if ($comparison -eq 'MISMATCH') { throw "Source manifest mismatch: $rel" }
    [ordered]@{path=$rel;absolute_path=$full;bytes=$file.Length;sha256=$sha;expected_manifest_sha256=$exp;manifest_comparison=$comparison;semantic_read_scope='READ_SCOPE.md; hashing is not a whole-proof read claim'}
}
$binding = [ordered]@{schema='C116-B-source-binding-v1';observed_utc=[DateTime]::UtcNow.ToString('o');scope='Current local bytes at evidence closeout; no historical read-time hash assertion';entries=@($entries)}
$bindingPath = Join-Path $owned 'SOURCE_BINDING.json'
if (Test-Path -LiteralPath $bindingPath) { throw 'Preserve existing SOURCE_BINDING.json; create a numbered successor if needed' }
[IO.File]::WriteAllText($bindingPath, ($binding | ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
$required = @('RESULT.md','READ_SCOPE.md','REQUEST_RECORD.json','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','DERIVATION_001.md','DERIVATION_002.md','DERIVATION_003_FEEDBACK_LAUNCH_FAILURE.md','exact_phi4_check.mjs','exact_phi4_check.stdout.txt')
foreach ($r in $required) { if (-not (Test-Path -LiteralPath (Join-Path $owned $r))) { throw "Missing owned result: $r" } }
Get-Content -LiteralPath (Join-Path $owned 'REQUEST_RECORD.json') -Raw | ConvertFrom-Json | Out-Null
Get-Content -LiteralPath (Join-Path $owned 'STATE_DELTA.json') -Raw | ConvertFrom-Json | Out-Null
Write-Output ("Source bindings recorded: " + $entries.Count)
Write-Output ("Checked manifest hashes: " + @($entries | Where-Object { $_.manifest_comparison -eq 'MATCH' }).Count)
Write-Output 'All bound available manifest hashes match. Required owned artifacts and JSON parse checks passed.'
Write-Output 'Evidence only: no additional seed, scattering, inverse, reviewer or verifier computation.'
