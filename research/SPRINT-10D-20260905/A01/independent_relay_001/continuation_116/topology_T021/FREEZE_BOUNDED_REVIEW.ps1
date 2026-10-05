$ErrorActionPreference = 'Stop'
$stage = Join-Path (Get-Location) 'results/c018_topology/T021'
$packet = Join-Path $stage 'review_packet001'
$snapshot = Join-Path $stage 'pre_review_closeout001'
if (Test-Path -LiteralPath (Join-Path $packet 'INPUT_SOURCE_BINDINGS.json')) { throw 'Frozen packet already bound; do not overwrite.' }
New-Item -ItemType Directory -Path $snapshot -ErrorAction Stop | Out-Null
$snapNames = @('RESULT.md','RESUME.md','REVIEW_COVERAGE.md','STATE_DELTA.json','TASK_TO_RESULT.md','ROUTE_SELF_REVIEW.md','COMPUTATION_ACCOUNT.md','ROLE_REGISTRY.md')
foreach ($name in $snapNames) { Copy-Item -LiteralPath (Join-Path $stage $name) -Destination (Join-Path $snapshot $name) }
$mapping = [ordered]@{
 'B003.md' = 'results/c018_topology/T021/authors/B/DERIVATION_003_FEEDBACK_LAUNCH_FAILURE.md'
 'A005.md' = 'results/c018_topology/T021/authors/A/DERIVATION_005_SOURCE_FEEDBACK_REJECTION.md'
 'LEAD002.md' = 'results/c018_topology/T021/lead/002_EXACT_OLD_DOMAIN_DAMPED_FAMILY.md'
 'SHARED_FAMILY.md' = 'results/c018_topology/T021/ACTUAL_AUGMENTED_SEED_FAMILY.md'
 'A002_COMPLETE_RESPONSE.md' = 'results/c018_topology/T021/authors/A/DERIVATION_002_COMPLETE_RESPONSE.md'
 'A_NOTES_AND_CORRECTIONS.md' = 'results/c018_topology/T021/authors/A/NOTES_AND_CORRECTIONS.md'
 'C111_PROOF.md' = 'inputs/c116/C115/topology_T020/review_packet002/originals/C111_PROOF.md'
 'C111_STATEMENT.md' = 'inputs/c116/C115/topology_T020/review_packet002/originals/C111_STATEMENT.md'
 'C105_PROOF.md' = 'inputs/c116/C115/topology_T020/review_packet002/originals/C105_PROOF.md'
 'C105_STATEMENT.md' = 'inputs/c116/C115/topology_T020/review_packet002/originals/C105_STATEMENT.md'
 'C095_central.tex' = 'inputs/c108/C095/manuscript/sections/central.tex'
 'C095_infinite_inverse.tex' = 'inputs/c108/C095/manuscript/appendices/infinite_inverse.tex'
 'C095_analytic_foundations.tex' = 'inputs/c108/C095/manuscript/appendices/analytic_foundations.tex'
 'C095_certificate.tex' = 'inputs/c108/C095/manuscript/appendices/certificate.tex'
 'C110_CENTER_REPAIR.md' = 'inputs/c116/C115/topology_T020/review_packet002/originals/C110_CENTER_REPAIR.md'
 'C112_OFF_ZERO_PDE.md' = 'inputs/c116/C115/topology_T020/review_packet002/originals/C112_OFF_ZERO_PDE.md'
 'DEPENDENCY_SCOPE_OLD.md' = 'inputs/c116/C115/topology_T020/review_packet002/DEPENDENCIES.md'
}
$records = @()
foreach ($name in $mapping.Keys) {
 $src = Join-Path (Get-Location) $mapping[$name]
 $dst = Join-Path $packet $name
 if (Test-Path -LiteralPath $dst) { throw "Target exists: $dst" }
 Copy-Item -LiteralPath $src -Destination $dst
 $sha = (Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant()
 $copySha = (Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($sha -ne $copySha) { throw 'Copy mismatch' }
 $records += [ordered]@{packet_file=$name; source_path=$mapping[$name]; bytes=(Get-Item -LiteralPath $src).Length; sha256=$sha; byte_exact=$true}
}
$records += [ordered]@{packet_file='REVIEW_OBJECT.md'; source_path='CURRENT_LEAD_AUTHORED_REVIEW_SCOPE'; bytes=(Get-Item -LiteralPath (Join-Path $packet 'REVIEW_OBJECT.md')).Length; sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'REVIEW_OBJECT.md') -Algorithm SHA256).Hash.ToLowerInvariant(); byte_exact=$null}
$binding = [ordered]@{schema='C116-bounded-independent-closeout-review-packet001'; utc=[DateTime]::UtcNow.ToString('o'); scope='Frozen findings review; not verifier submission or new carrying theorem promotion'; entries=$records; no_peer_or_service_reports=$true; historical_in_proof_scope_labels='DISCLOSED'; public_corpus_copied=$false}
[IO.File]::WriteAllText((Join-Path $packet 'INPUT_SOURCE_BINDINGS.json'), ($binding|ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
$checks = Get-ChildItem -LiteralPath $packet -File | Sort-Object Name | ForEach-Object { '{0}  {1}' -f (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant(),$_.Name }
[IO.File]::WriteAllLines((Join-Path $packet 'CHECKSUMS.sha256'), $checks, [Text.UTF8Encoding]::new($false))
[ordered]@{utc=$binding.utc;copied_exact_files=$mapping.Count;packet_hash_count=$checks.Count;snapshot_files=$snapNames.Count;packet_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json
