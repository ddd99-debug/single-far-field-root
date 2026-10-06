$ErrorActionPreference = 'Stop'
$workspace119 = (Get-Location).Path
$owner119 = Join-Path $workspace119 'results/c018_topology/T024/authors/A'
if ([System.IO.Path]::GetFullPath($PSScriptRoot) -ne [System.IO.Path]::GetFullPath($owner119)) { throw 'Wrong author output directory' }
$manifest119 = Get-Content -LiteralPath (Join-Path $workspace119 'INPUT_MANIFEST_C119.json') -Raw | ConvertFrom-Json
$sources119 = @(
 'inputs/c119/C118/RESULT.md',
 'inputs/c119/C118/RESUME.md',
 'inputs/c119/C118/RESUME_POST_ARCHIVE004.md',
 'inputs/c119/C118/topology_T023/ACTUAL_OBJECT_AND_SPACES.md',
 'inputs/c119/C118/topology_T023/FULL_VECTOR_TRIAL_AND_DEFECT.md',
 'inputs/c119/C118/topology_T023/GEOMETRY_CONTROL_AND_NONLINEAR_BUDGET.md',
 'inputs/c119/C118/topology_T023/lead/004_TWO_PRECONDITIONED_TRIALS_COMPARISON.md',
 'inputs/c119/C118/topology_T023/lead/005_IMPLICIT_REMAINDER_RESUMMATION_TEST.md',
 'inputs/c119/C118/topology_T023/lead/006_FINAL_SOURCE_AND_NORM_ADJUDICATION.md',
 'inputs/c119/C118/topology_T023/authors/B/003_CURRENT_COLUMNS_SEED_HIGH_TRIAL.md',
 'inputs/c119/C118/topology_T023/authors/B/005_GENERATED_SOURCE_CORRELATION_TEST.md',
 'inputs/c119/C118/topology_T023/authors/C/002_STRONG_RECOVERY_AND_LEGAL_STEP_BUDGET.md',
 'inputs/c119/C118/topology_T023/authors/A/003_STABLE_PHYSICAL_FIELD_AND_CORRELATED_BOUND.md',
 'inputs/c118/C117/topology_T022/ACTUAL_FAMILY_AND_SOURCE.md',
 'inputs/c118/C117/topology_T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md',
 'inputs/c118/C117/topology_T022/authors/A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md',
 'inputs/c118/C117/topology_T022/lead/001_ENDPOINT_COMPARISON_TEST.md',
 'inputs/c118/C117/topology_T022/lead/002_COMPLETE_NORM_AND_TRANSPORT_TEST.md',
 'inputs/c118/C117/topology_T022/lead/004_NATURAL_NORMALIZED_GEOMETRY_TEST.md',
 'inputs/c113/C112/topology_T017/authors/C/OFF_ZERO_FULL_PDE_DERIVATION_002.md',
 'inputs/c108/C095/manuscript/appendices/infinite_inverse.tex',
 'inputs/c108/C095/manuscript/appendices/analytic_foundations.tex',
 'inputs/c108/C107/CORPUS_INDEX_USAGE.md',
 'inputs/c108/C107/C106_NOVELTY_MATRIX.md',
 'inputs/c108/C107/REUSE_AND_CORRECTIONS.md'
)
$rows119 = foreach ($source119 in $sources119) {
 $path119 = [System.IO.Path]::GetFullPath((Join-Path $workspace119 $source119))
 if (-not $path119.StartsWith($workspace119 + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Source escapes workspace' }
 $entry119 = @($manifest119.entries | Where-Object { $_.staged_path.Replace('\','/') -ceq $source119 })
 if ($entry119.Count -eq 0) { throw "Missing manifest source: $source119" }
 $digest119 = (Get-FileHash -LiteralPath $path119 -Algorithm SHA256).Hash.ToLowerInvariant()
 $length119 = (Get-Item -LiteralPath $path119).Length
 $ok119 = @($entry119 | Where-Object { $_.sha256 -eq $digest119 -and $_.bytes -eq $length119 }).Count -gt 0
 [pscustomobject]@{ path=$source119; bytes=$length119; sha256=$digest119; manifest_match=$ok119 }
}
$rows119 | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $owner119 'INPUT_BINDING_006.json') -Encoding utf8
if (@($rows119 | Where-Object { -not $_.manifest_match }).Count -ne 0) { throw 'Input manifest mismatch; inspect INPUT_BINDING_006.json' }
$state119 = Get-Content -LiteralPath (Join-Path $owner119 'STATE_DELTA.json') -Raw | ConvertFrom-Json
if ($state119.terminal_verdict -ne 'CHECKPOINT' -or $state119.actual_state_increment -ne 0 -or $state119.verification_status -ne 'NOT_SUBMITTED') { throw 'Unexpected state summary' }
$log119 = @(
 'Validation is byte binding and JSON sanity only, not mathematical verification.',
 ('UTC: ' + [DateTime]::UtcNow.ToString('o')),
 ('Manifest sources checked: ' + $rows119.Count),
 'All listed manifest lengths and SHA-256 values matched.',
 'STATE_DELTA parsed; CHECKPOINT, state increment0, NOT_SUBMITTED confirmed.',
 'No mathematical executable computation, scattering, optimization or scan was run.',
 'All outputs of this validation are inside the assigned author directory.'
)
$log119 | Set-Content -LiteralPath (Join-Path $owner119 '006_VALIDATION_LOG.txt') -Encoding utf8
$files119 = Get-ChildItem -LiteralPath $owner119 -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name
$sums119 = foreach ($file119 in $files119) {
 ((Get-FileHash -LiteralPath $file119.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $file119.Name)
}
$sums119 | Set-Content -LiteralPath (Join-Path $owner119 'CHECKSUMS.sha256') -Encoding ascii
$log119
('Artifact hashes written: ' + $files119.Count)
