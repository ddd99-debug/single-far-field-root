$ErrorActionPreference = 'Stop'
$auditRoot = (Resolve-Path -LiteralPath 'results/c018_topology/T017/audit001').Path
$auditChecksum = Join-Path $auditRoot 'CHECKSUMS.sha256'
$auditMarker = Join-Path $auditRoot 'FINAL_READY.json'
if ((Test-Path -LiteralPath $auditChecksum) -or (Test-Path -LiteralPath $auditMarker)) {
    throw 'Refusing to overwrite an audit seal.'
}
function Read-AuditJson([string]$name) {
    Get-Content -LiteralPath (Join-Path $auditRoot $name) -Raw | ConvertFrom-Json
}
function Hash-AuditFile([string]$name) {
    (Get-FileHash -LiteralPath (Join-Path $auditRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant()
}
$auditState = Read-AuditJson 'STATE_DELTA.json'
$auditRequests = Read-AuditJson 'REQUEST_REGISTRY.json'
$auditReview = Read-AuditJson 'REVIEW_BINDING_INTEGRITY.json'
$auditPreservation = Read-AuditJson 'FINAL_PRESERVATION.json'
if ($auditState.reviewers_closed -ne 2 -or $auditState.owned_pending -ne 0 -or
    $auditRequests.owned_roles_closed -ne 2 -or $auditRequests.owned_roles_running -ne 0 -or
    $auditRequests.owned_pending_requests -ne 0 -or $auditRequests.service_requests -ne 0 -or
    $auditRequests.background_shell_jobs -ne 0) { throw 'Owned work is not safely closed.' }
if ($auditReview.mismatches -ne 0 -or $auditReview.actual_completed_closes -ne 2 -or
    $auditReview.first_report_artifact_checks -ne 13 -or $auditReview.source_checks -ne 74 -or
    $auditPreservation.file_mismatches -ne 0 -or -not $auditPreservation.old_marker_unchanged -or
    -not $auditPreservation.old_checksum_unchanged) { throw 'Required integrity receipt failed.' }
foreach ($auditRole in @('R1','R2')) {
    $auditClose = Read-AuditJson ($auditRole + '_CLOSE_ACTUAL.json')
    if (-not ($auditClose.actual_return.previous_status.PSObject.Properties.Name -contains 'completed')) {
        throw "Missing completed close return: $auditRole"
    }
}
$auditFiles = @(Get-ChildItem -LiteralPath $auditRoot -File -Recurse | Sort-Object FullName)
$auditRows = @($auditFiles | ForEach-Object {
    $relative = [IO.Path]::GetRelativePath($auditRoot, $_.FullName).Replace('\','/')
    [pscustomobject]@{path=$relative;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
})
[IO.File]::WriteAllText($auditChecksum, (($auditRows | ForEach-Object { $_.sha256 + '  ' + $_.path }) -join "`n") + "`n", [Text.UTF8Encoding]::new($false))
foreach ($auditRow in $auditRows) {
    if ((Hash-AuditFile $auditRow.path) -ne $auditRow.sha256) { throw "Audit file changed while sealing: $($auditRow.path)" }
}
$auditBindingNames = @('CHECKSUMS.sha256','RESULT.md','REVIEW_COVERAGE.md','LEAD_ADJUDICATION.md',
    'STATE_DELTA.json','REQUEST_REGISTRY.json','PAUSE_HANDOFF.md','packet001/PACKET_BINDING.json',
    'reviewers/R1/FIRST_REPORT_BINDING.json','reviewers/R2/FIRST_REPORT_BINDING.json',
    'reviewers/R1/FIRST_REPORT.md','reviewers/R2/FIRST_REPORT.md',
    'R1_CLOSE_ACTUAL.json','R2_CLOSE_ACTUAL.json','REVIEW_BINDING_INTEGRITY.json','FINAL_PRESERVATION.json')
$auditBindings = @($auditBindingNames | ForEach-Object { [pscustomobject]@{path=$_;sha256=Hash-AuditFile $_} })
$auditReady = [ordered]@{
    schema='c112-audit001-final-ready-v1'; utc=[DateTime]::UtcNow.ToString('o')
    stage='C112'; problem_id='c018_topology/T017'; substep='audit001'
    same_native_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
    T0=$auditState.T0; hard_end=$auditState.hard_end; terminal_verdict='CHECKPOINT'
    safe_to_pause=$true
    safety_scope='All owned review work completed and closed; this is not a Goal-state attestation.'
    reviewed_assertions=14; independent_reviewers_completed=2; independent_reviewers_closed=2
    cumulative_authors=3; cumulative_reviewers=2; cumulative_new_children=5
    owned_pending_requests=0; service_requests=0; service_status='NOT_EXECUTED'
    service_mathematical_verdict='NO_MATHEMATICAL_VERDICT'; formalization='NOT_FORMALIZED'
    new_state=$false; expanded_protection=$false; auxiliary_source_remains=$true
    original_p_completed=$false; CB='UNRESOLVED'; SC='UNRESOLVED'; M3=$false
    first_open_arrow='Useful complete real augmented correction estimate on a genuinely new protected critical-width domain, with actual finite Schur/source feedback and legal nonlinear cost; old inverse reuse is not a new lower bound.'
    original_author_seal_preserved=$true; original_seal_files_checked=84
    packet_versions=1; carrying_repairs=0; audit_files_hashed=$auditRows.Count
    checksum_exclusions=@('root CHECKSUMS.sha256 (its hash is bound here)','root FINAL_READY.json (self-reference excluded)')
    backend='UNKNOWN'; hidden_global_queue='UNKNOWN'; goal_actions=0
    goal_status='NOT_QUERIED_OR_CHANGED_BY_MATH_LEAD'; next_stage_scheduled=$false
    handoff='Root alone performs supported same-Goal pause/readback and private additive archive.'
    bindings=$auditBindings
}
[IO.File]::WriteAllText($auditMarker, ($auditReady | ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
$auditReadback = Read-AuditJson 'FINAL_READY.json'
if (-not $auditReadback.safe_to_pause -or $auditReadback.owned_pending_requests -ne 0) { throw 'Marker readback failed.' }
Write-Output "Sealed audit001: $($auditRows.Count) artifact hashes, two actual completed closes, pending0, service0; original author seal preserved."
Write-Output ('FINAL_READY_SHA256=' + (Hash-AuditFile 'FINAL_READY.json'))
