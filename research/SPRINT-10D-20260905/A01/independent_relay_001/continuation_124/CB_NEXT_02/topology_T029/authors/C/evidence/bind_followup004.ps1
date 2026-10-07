$ErrorActionPreference = 'Stop'
$cReadPaths = @(
 'results/c018_topology/T029/owner_inputs/ROOT_PHASE_REFLECTION_PROPOSAL_001.md',
 'results/c018_topology/T029/owner_inputs/ROOT_PHASE_REFLECTION_PROVENANCE_001.md',
 'results/c018_topology/T029/owner_inputs/ROOT_USEFULNESS_GATE_002_VISIBLE.md',
 'results/c018_topology/T029/authors/A/004_ACTUAL_REFLECTION_AND_CRITICAL_SEPARATOR.md',
 'results/c018_topology/T029/authors/C/003_ACTUAL_TORUS_REFLECTION_AND_CRITICAL_WALL.md',
 'results/c018_topology/T029/authors/C/005_PRIOR_AND_FULL_DOMAIN_BOUNDARY.md',
 '.agents/skills/direct-proving/SKILL.md'
)
$cRows = foreach ($cPath in $cReadPaths) {
  [pscustomobject]@{
    path=$cPath; read_level='FULL'; bytes=(Get-Item -LiteralPath $cPath).Length
    sha256=(Get-FileHash -LiteralPath $cPath -Algorithm SHA256).Hash.ToLowerInvariant()
    binding_scope='Post-read exact local bytes; author input/check only, no independent acceptance'
  }
}
$cReport = [ordered]@{
  problem_id='c018_topology/T029'; role='SAME_AUTHOR_C'; recorded_at_utc=[DateTime]::UtcNow.ToString('o')
  sources=$cRows
  prior_full_proof_reads='Same-context phase059 and C081 full proofs/foundations, already bound in READ_BINDINGS.json; no new bibliography sweep'
  nona u thor=''
}
$cReport.Remove('nona u thor')
$cReport['nonauthor_reports_read']=$false
$cReport['external_original_bytes_attested']=$false
$cTarget = 'results/c018_topology/T029/authors/C/evidence/FOLLOWUP_INPUT_BINDINGS_004.json'
if (Test-Path -LiteralPath $cTarget) { throw 'Refusing to replace existing follow-up bindings' }
$cReport | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $cTarget -Encoding utf8
[ordered]@{full_local_read_bindings=$cRows.Count;output=$cTarget;root_proposal_sha256=$cRows[0].sha256;root_gate_sha256=$cRows[2].sha256;nonauthor_reports_read=$false} | ConvertTo-Json
