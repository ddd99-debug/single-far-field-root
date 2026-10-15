$ErrorActionPreference = 'Stop'
$workspace = [System.IO.Path]::GetFullPath((Get-Location).Path)
$extensionRoot = [System.IO.Path]::GetFullPath((Join-Path $workspace 'results/c142/extension'))
$frozenRoot = [System.IO.Path]::GetFullPath((Join-Path $extensionRoot 'frozen/candidate_001'))
$utf8 = New-Object System.Text.UTF8Encoding($false)
function Safe-WorkspacePath([string]$Relative) {
    $candidatePath = [System.IO.Path]::GetFullPath((Join-Path $workspace $Relative))
    if (-not $candidatePath.StartsWith($workspace + [System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Read path escaped workspace.' }
    return $candidatePath
}
function Require-ExtensionPath([string]$Path) {
    $candidatePath = [System.IO.Path]::GetFullPath($Path)
    if (-not $candidatePath.StartsWith($extensionRoot + [System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Write path escaped extension.' }
    return $candidatePath
}
function Hash-Local([string]$Relative) {
    (Get-FileHash -LiteralPath (Safe-WorkspacePath $Relative) -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Write-NewJson([string]$Path,$Value) {
    $checkedPath = Require-ExtensionPath $Path
    if (Test-Path -LiteralPath $checkedPath) { throw "Preserve existing bytes: $checkedPath" }
    [System.IO.File]::WriteAllText($checkedPath,($Value | ConvertTo-Json -Depth 40) + [Environment]::NewLine,$utf8)
}
if (Test-Path -LiteralPath $frozenRoot) { throw 'Candidate 001 already exists; never overwrite frozen review bytes.' }
if (Test-Path -LiteralPath (Join-Path $extensionRoot 'REVIEW_READY.json')) { throw 'Existing review manifest must be preserved.' }
$binding = Get-Content -LiteralPath (Join-Path $extensionRoot 'BINDING_CHECK.json') -Raw | ConvertFrom-Json
$lineage = Get-Content -LiteralPath (Join-Path $extensionRoot 'LINEAGE.json') -Raw | ConvertFrom-Json
if (-not $binding.all_checks_passed) { throw 'Binding check has not passed.' }
foreach ($entry in $lineage.main_frozen_files) {
    if ((Hash-Local $entry.working.path) -ne $entry.declared_sha256 -or (Hash-Local $entry.frozen.path) -ne $entry.declared_sha256) { throw 'A main artifact changed.' }
}
foreach ($entry in $lineage.main_acceptance_and_binding_evidence) {
    if ((Hash-Local $entry.path) -ne $entry.sha256) { throw "A main acceptance/binding source changed: $($entry.path)" }
}
foreach ($entry in $lineage.extension_prompt_and_new_author_notes) {
    if ((Hash-Local $entry.path) -ne $entry.sha256) { throw "An extension input changed: $($entry.path)" }
}
foreach ($entry in $lineage.staged_historical_sources) {
    if ((Hash-Local $entry.local.path) -ne $entry.declared_sha256) { throw 'A historical source changed.' }
}
foreach ($entry in $lineage.original_task_and_author_inputs) {
    if ((Hash-Local $entry.local.path) -ne $entry.declared_sha256) { throw 'An original task input changed.' }
}
$names = @(
    'STATEMENT.md','PROOF.md','DEPENDENCIES.md','TRANSFERABLE_CRITERION.md',
    'ACTUAL_FIELD_AND_SCOPE.md','SOURCE_COUNTERCHECKS.md','RESULT.md','STATE_DELTA.json',
    'DEPENDENCY_GRAPH.mmd','INPUT_PROMPT.md','INPUT_FOLLOWUPS.md','WORK_LOG.md',
    'AUTHOR_SELF_AUDIT.md','BINDING_CHECK.json','LINEAGE.json','check_bindings.ps1',
    'binding_check.log','freeze_candidate.ps1'
)
$null = New-Item -ItemType Directory -Path (Require-ExtensionPath $frozenRoot)
$files = @()
foreach ($name in $names) {
    $sourcePath = Require-ExtensionPath (Join-Path $extensionRoot $name)
    $destinationPath = Require-ExtensionPath (Join-Path $frozenRoot $name)
    Copy-Item -LiteralPath $sourcePath -Destination $destinationPath
    $sourceHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $frozenHash = (Get-FileHash -LiteralPath $destinationPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($sourceHash -ne $frozenHash) { throw "Copy mismatch: $name" }
    $files += [pscustomobject]@{
        name = $name
        working_path = 'results/c142/extension/' + $name
        frozen_path = 'results/c142/extension/frozen/candidate_001/' + $name
        bytes = (Get-Item -LiteralPath $sourcePath).Length
        sha256 = $sourceHash
    }
}
$checksumText = (($files | ForEach-Object { $_.sha256 + '  ' + $_.name }) -join "`n") + "`n"
$checksumWorking = Require-ExtensionPath (Join-Path $extensionRoot 'CHECKSUMS.sha256')
$checksumFrozen = Require-ExtensionPath (Join-Path $frozenRoot 'CHECKSUMS.sha256')
if (Test-Path -LiteralPath $checksumWorking) { throw 'Preserve existing checksum file.' }
[System.IO.File]::WriteAllText($checksumWorking,$checksumText,$utf8)
[System.IO.File]::WriteAllText($checksumFrozen,$checksumText,$utf8)
$checksumHash = (Get-FileHash -LiteralPath $checksumWorking -Algorithm SHA256).Hash.ToLowerInvariant()
$proofEntry = $files | Where-Object { $_.name -eq 'PROOF.md' }
$criterionEntry = $files | Where-Object { $_.name -eq 'TRANSFERABLE_CRITERION.md' }
$manifest = [ordered]@{
    activation_id = 'C142_20261015T170717Z'
    problem_id = 'c142'
    output_scope = 'extension only; separate from the frozen accepted main T_ell'
    RH_MODE = 'RETHLAS_ONLY'
    HISTORY_VISIBILITY = 'same history-aware native author, staged local sources and main actual review'
    frozen_at_utc = [DateTime]::UtcNow.ToString('o')
    original_T0_utc = '2026-10-15T17:07:17.830545Z'
    original_closeout_utc = '2026-10-16T02:37:17.830545Z'
    original_hard_stop_utc = '2026-10-16T03:07:17.830545Z'
    full_target = $true
    theorem = 'T_quartic_product'
    scope = 'Every a>0, c, orthonormal frame, original real k>0 and real unit d, each fixed 0<epsilon<=1, every 0<R<rho_epsilon: no prescribed single-valued holomorphic actual-total-field extension to (C minus [-R,R]) x Q. No localized pole or nonellipsoid uniqueness claim.'
    secondary_theorem = 'T_reference_criterion: conditional structural reuse with separately visible whole-layer hypothesis C4; no unconditional new reference class'
    ready_for_coordinator_owned_native_review = $true
    independent_acceptance = $false
    author_identifies_mathematical_gap = $false
    terminal_handoff_verdict = 'CHECKPOINT'
    first_open_arrow = 'frozen extension candidate -> coordinator-owned actual independent native verification'
    main_actual_independent_correct = $true
    main_proof_sha256 = 'f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353'
    main_proof_and_frozen_records_unchanged = $true
    main_acceptance_is_not_extension_acceptance = $true
    proof_sha256 = $proofEntry.sha256
    proof_bytes = $proofEntry.bytes
    criterion_sha256 = $criterionEntry.sha256
    requested_model = 'gpt-6-astra'
    requested_reasoning_effort = 'ultra'
    requested_service_tier = 'priority'
    no_fallback = $true
    backend_attestation = 'UNKNOWN'
    author_roles_spawned = 0
    author_review_requests_sent = 0
    author_horizon_requests_sent = 0
    author_github_writes = 0
    single_probe_only = $true
    additional_geometry_opened = $false
    localized_pole_claim = $false
    original_clock_unchanged = $true
    return_ends_C142_automatically = $false
    files = $files
    checksum_file = [ordered]@{working_path='results/c142/extension/CHECKSUMS.sha256';frozen_path='results/c142/extension/frozen/candidate_001/CHECKSUMS.sha256';sha256=$checksumHash}
    exact_sources = $lineage.staged_historical_sources
    exact_main_sources_and_bindings = $lineage.main_acceptance_and_binding_evidence
    exact_main_mathematical_sources = @($lineage.main_frozen_files | Where-Object { $_.name -in @('PROOF.md','STATEMENT.md','DEPENDENCIES.md','DOMAIN_AND_VISIBLE_WALL.md') })
    exact_original_task_inputs = $lineage.original_task_and_author_inputs
    exact_extension_inputs = $lineage.extension_prompt_and_new_author_notes
    source_identity_scope = 'Local staged SHA256 identity, not fresh remote authentication or backend attestation.'
    review_requirements = @(
        'Review BOTH the full new T_quartic_product proof and the explicitly conditional structural criterion; keep their scopes distinct.',
        'Supply complete C048_P Appendix F, C140_PROOF carrying curve proof, C139_PROOF local branch/wall closure and frozen C142 main PROOF/DEPENDENCIES; all exact staged sources remain available with hashes.',
        'Reconstruct two-real-parameter complex wall vanishing of full H and Hsharp before same-line restriction; no assumed nonzero normal derivative.',
        'Check the fourth-order germ, all finite zeros/pole, analytic right-half-plane root and actual germ-to-infinity continuation.',
        'Check both physical Green-layer signs/scales, source Sobolev payment, distance branch, bounded angular neighborhood, reflected bound and legitimate far-germ identification.',
        'Check exact q=ka phase product and lack of incidence exceptions; finite-angle budget is not pole localization.',
        'Check criterion C0-C4: all hypotheses explicit, whole-layer exclusion separate, accessible containment before positive-distance and connected-boundary material closure.',
        'No acceptance from author notes, self-audit, main verdict or model consensus; return actual independent verdict with critical_errors and gaps.',
        'Coordinator alone dispatches review and publication, preserving original C142 clock and all frozen bytes.'
    )
}
$manifestWorking = Require-ExtensionPath (Join-Path $extensionRoot 'REVIEW_READY.json')
$manifestFrozen = Require-ExtensionPath (Join-Path $frozenRoot 'REVIEW_READY.json')
Write-NewJson $manifestWorking $manifest
Copy-Item -LiteralPath $manifestWorking -Destination $manifestFrozen
$manifestHash = (Get-FileHash -LiteralPath $manifestWorking -Algorithm SHA256).Hash.ToLowerInvariant()
foreach ($file in $files) {
    if ((Hash-Local $file.working_path) -ne $file.sha256 -or (Hash-Local $file.frozen_path) -ne $file.sha256) { throw 'Post-freeze artifact mismatch.' }
}
$freezeCheck = [ordered]@{
    checked_at_utc = [DateTime]::UtcNow.ToString('o')
    artifact_count = $files.Count
    all_working_frozen_copies_byte_identical = $true
    source_and_main_bindings_rechecked = $true
    main_proof_sha256 = (Hash-Local 'results/c142/PROOF.md')
    extension_proof_sha256 = $proofEntry.sha256
    criterion_sha256 = $criterionEntry.sha256
    review_ready_sha256 = $manifestHash
    checksum_file_sha256 = $checksumHash
    review_manifest_working_and_frozen_identical = ((Get-FileHash -LiteralPath $manifestFrozen -Algorithm SHA256).Hash.ToLowerInvariant() -eq $manifestHash)
    independent_acceptance = $false
    mathematical_verification = $false
}
Write-NewJson (Join-Path $extensionRoot 'FREEZE_CHECK.json') $freezeCheck
Write-NewJson (Join-Path $frozenRoot 'FREEZE_CHECK.json') $freezeCheck
Write-Output ('extension_proof_sha256=' + $proofEntry.sha256)
Write-Output ('criterion_sha256=' + $criterionEntry.sha256)
Write-Output ('review_ready_sha256=' + $manifestHash)
Write-Output ('artifact_count=' + $files.Count + '; copies_byte_identical=True; main_unchanged=True; independent_acceptance=False')
