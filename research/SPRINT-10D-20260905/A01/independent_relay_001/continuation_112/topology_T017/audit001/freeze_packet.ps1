$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T017').Path
$audit=Join-Path $stage 'audit001'
$packet=Join-Path $audit 'packet001'
$oldRows=@(foreach ($line in Get-Content -LiteralPath (Join-Path $stage 'CHECKSUMS.sha256')) {
  if ($line -notmatch '^([a-f0-9]{64})  (.+)$') { throw 'Invalid original seal row' }
  $expected=$Matches[1]; $rel=$Matches[2]
  $hash=(Get-FileHash -LiteralPath (Join-Path $stage $rel) -Algorithm SHA256).Hash.ToLowerInvariant()
  [pscustomobject]@{path=$rel;sha256=$hash;matches=($hash -eq $expected)}
})
if (@($oldRows | Where-Object { -not $_.matches }).Count) { throw 'Original stage seal mismatch' }
$current=@(
 'A/ACTUAL_LINEARIZATION_001.md','A/REAL_TAIL_ESTIMATE_002.md','A/CHECKS_AND_LIMITS_003.md','A/FOLLOW_THROUGH_004.md',
 'B/ACTUAL_CORE_AND_SOURCE_CANCELLATION_001.md','B/OVERLAP_AND_FULL_CORE_JETS_002.md','B/PREDICTOR_CLOSURE_COUNTERTEST_003.md','B/MONOPOLE_RANGE_FINAL_TEST_004.md',
 'C/OFF_ZERO_FULL_PDE_DERIVATION_002.md','C/PHYSICAL_COUNTERTEST_AND_WIDTH_003.md','C/ACTUAL_CLOSURE_BUDGET_004.md','C/FINAL_BETA_PROTECTION_CHECK_005.md')
$dependencies=@(
 'inputs/c108/C095/manuscript/sections/central.tex',
 'inputs/c108/C095/manuscript/appendices/infinite_inverse.tex',
 'inputs/c108/C095/manuscript/appendices/analytic_foundations.tex',
 'inputs/c108/C095/manuscript/appendices/certificate.tex',
 'inputs/c108/C105/PROOF.md',
 'inputs/c111/C110/topology_T015/review_packet002/dependencies/C108_H_OPERATOR.md',
 'inputs/c111/C110/topology_T015/review_packet002/dependencies/C108_H003.md',
 'inputs/c112/C111/topology_T016/packet001/STATEMENT.md',
 'inputs/c112/C111/topology_T016/packet001/PROOF.md',
 'inputs/c112/C111/topology_T016/packet001/COLLAR_LEMMA.md',
 'inputs/c112/C111/topology_T016/packet001/dependencies/CENTER_FRAME_MATH_REPAIR_007.md')
$sources=@(foreach ($relative in $current) {
  $path='results/c018_topology/T017/authors/'+$relative
  $item=Get-Item -LiteralPath $path
  [pscustomobject]@{kind='CURRENT_ASSERTION_PROOF';path=$path;bytes=$item.Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}
}; foreach ($path in $dependencies) {
  $item=Get-Item -LiteralPath $path
  [pscustomobject]@{kind='ORIGINAL_DEPENDENCY';path=$path;bytes=$item.Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}
})
$output=Join-Path $packet 'SOURCE_BINDINGS.json'
if (Test-Path -LiteralPath $output) { throw 'Refusing to overwrite frozen packet sources' }
[IO.File]::WriteAllText($output, (@{schema='c112-audit001-packet001-sources';sources=$sources} | ConvertTo-Json -Depth 7), [Text.UTF8Encoding]::new($false))
$packetRows=@(foreach ($name in @('STATEMENT.md','PROOF_READING_MAP.md','DEPENDENCIES.md','SOURCE_BINDINGS.json')) {
  $path=Join-Path $packet $name
  [pscustomobject]@{path=$name;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $path).Length}
})
$binding=@{schema='c112-audit001-packet001';frozen_utc=[DateTime]::UtcNow.ToString('o');packet_files=$packetRows;source_count=$sources.Count;source_file_list='SOURCE_BINDINGS.json';research_claims=14;terminal_theorem=$false}
[IO.File]::WriteAllText((Join-Path $packet 'PACKET_BINDING.json'), ($binding | ConvertTo-Json -Depth 7), [Text.UTF8Encoding]::new($false))
$baseline=@{utc=[DateTime]::UtcNow.ToString('o');old_seal_entries_checked=$oldRows.Count;old_mismatches=0;old_rows=$oldRows;old_final_ready_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'FINAL_READY.json') -Algorithm SHA256).Hash.ToLowerInvariant();old_checksums_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()}
[IO.File]::WriteAllText((Join-Path $audit 'ORIGINAL_SEAL_BASELINE.json'), ($baseline | ConvertTo-Json -Depth 7), [Text.UTF8Encoding]::new($false))
Write-Output "Frozen packet001: $($sources.Count) sources; original $($oldRows.Count) seal entries unchanged."
Write-Output ('PACKET_BINDING.sha256='+(Get-FileHash -LiteralPath (Join-Path $packet 'PACKET_BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant())
