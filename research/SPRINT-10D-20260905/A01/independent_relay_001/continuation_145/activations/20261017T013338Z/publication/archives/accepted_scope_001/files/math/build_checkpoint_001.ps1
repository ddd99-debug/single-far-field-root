$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outDir = Join-Path $taskRoot 'results/c145'
$refDir = Join-Path $taskRoot 'data/c145.refs'
$utf8 = [System.Text.UTF8Encoding]::new($false)
$parts = @(
  'DERIVATION_001_PROJECTED_AND_WEIGHTED_CYCLE.md',
  'DERIVATION_002_ACTUAL_MOMENT_AND_TWO_WALL_SPLIT.md',
  'DERIVATION_003_PAID_SOURCE_ENVELOPE_PERIOD_LAW.md',
  'DERIVATION_004_COMPLETE_PHYSICAL_RETURN.md',
  'DERIVATION_005_ACTUAL_NONPHYSICAL_RETURN_AND_SOURCE_LABELS.md',
  'DERIVATION_006_FORWARD_ROUTE_SCREEN.md',
  'FORWARD_ATTEMPTS_007.md'
)
$builder = [System.Text.StringBuilder]::new()
[void]$builder.AppendLine('# C145 complete working proof and failure record')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('CHECKPOINT. AUTHOR_RESEARCH. This is the full author text of the current partial results and failed forward attempts. It is NOT a proof of T_QN, not a frozen packet and not a verified blueprint. The original clock continues. The outer coordinator owns independent review.')
foreach ($part in $parts) {
  [void]$builder.AppendLine('')
  [void]$builder.AppendLine('---')
  [void]$builder.AppendLine('')
  [void]$builder.AppendLine('Source file: '+$part)
  [void]$builder.AppendLine('')
  [void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $outDir $part)))
}
[void]$builder.AppendLine('')
[void]$builder.AppendLine('# Final target theorem: T_QN remains unproved')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('## statement')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('The complete original authoritative input follows verbatim; no shortened target replaces it.')
[void]$builder.AppendLine('')
[void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $taskRoot 'data/c145.md')))
[void]$builder.AppendLine('')
[void]$builder.AppendLine('## proof status')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('No complete proof is available. First open arrow: a useful same-branch Q continuation beyond the paid initial source envelope, with every newly encountered source-field contribution paid and constrained. No blueprint_verified.md is produced.')
$proofText = $builder.ToString()
[System.IO.File]::WriteAllText((Join-Path $outDir 'PROOF.md'), $proofText, $utf8)
[System.IO.File]::WriteAllText((Join-Path $outDir 'blueprint.md'), $proofText, $utf8)

$bindings = Get-Content -LiteralPath (Join-Path $refDir 'SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$names = @(
 'C048_P.md',
 'C143_STATEMENT_PACKET_001.md','C143_PROOF_PACKET_001.md','C143_DEPENDENCIES_PACKET_001.md',
 'C143_STATEMENT_PACKET_002.md','C143_PROOF_PACKET_002.md','C143_DEPENDENCIES_PACKET_002.md',
 'C143_STATEMENT_PACKET_005.md','C143_PROOF_PACKET_005.md','C143_DEPENDENCIES_PACKET_005.md',
 'C143_STATEMENT_PACKET_007.md','C143_PROOF_PACKET_007.md','C143_DEPENDENCIES_PACKET_007.md',
 'C143_STATEMENT_PACKET_008.md','C143_PROOF_PACKET_008.md','C143_DEPENDENCIES_PACKET_008.md',
 'C144_review_001_STATEMENT_PACKET_001.md','C144_review_001_PROOF_PACKET_001.md','C144_review_001_DEPENDENCIES_PACKET_001.md',
 'C144_review_002_STATEMENT_PACKET_002.md','C144_review_002_PROOF_PACKET_002.md','C144_review_002_DEPENDENCIES_PACKET_002.md',
 'C144_review_003_STATEMENT_PACKET_003.md','C144_review_003_PROOF_PACKET_003.md','C144_review_003_DEPENDENCIES_PACKET_003.md',
 'C144_DERIVATION_025_CLOSED_CONE_CAP_TEST.md',
 'C144_DERIVATION_006_CAUCHY_RIEMANN_DEFECT.md',
 'C144_DERIVATION_007_CLOSED_LENS_SPLICE.md',
 'C144_DERIVATION_021_HEIGHT_TRANSFER_PERIOD.md',
 'C144_DERIVATION_026_COMPLEX_CURTAIN_SOURCE_INCIDENCES.md',
 'C144_DERIVATION_027_ACTUAL_BASE_CHART_TEST.md'
)
$selected = @()
foreach ($name in $names) {
  $entry = @($bindings.sources | Where-Object { $_.local_name -eq $name })
  if ($entry.Count -ne 1) { throw ('Missing or ambiguous fixed source binding: '+$name) }
  $actualHash = (Get-FileHash -LiteralPath (Join-Path $refDir $name) -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($actualHash -ne $entry[0].sha256) { throw ('Fixed source byte mismatch: '+$name) }
  $selected += $entry[0]
}
$selectedJson = @{scope='Exact carrying or explicitly identified failure-test sources; consumption categories in DEPENDENCIES.md'; sources=$selected} | ConvertTo-Json -Depth 12
[System.IO.File]::WriteAllText((Join-Path $outDir 'USED_SOURCE_BINDINGS_001.json'), $selectedJson, $utf8)

$records = @()
foreach ($item in (Get-ChildItem -LiteralPath $outDir -File | Sort-Object Name)) {
  if ($item.Name -in @('CHECKSUMS.sha256','BUILD_CHECKPOINT_001_LOG.json')) { continue }
  $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  $records += $hash+'  '+$item.Name
}
[System.IO.File]::WriteAllText((Join-Path $outDir 'CHECKSUMS.sha256'), (($records -join "`n")+"`n"), $utf8)
$log = @{operation='local author checkpoint assembly'; utc=[DateTime]::UtcNow.ToString('o'); complete_parts=$parts; fixed_sources_checked=$selected.Count; all_fixed_hashes_match=$true; theorem_verification=$false; target_closed=$false; outputs=@('PROOF.md','blueprint.md','USED_SOURCE_BINDINGS_001.json','CHECKSUMS.sha256')} | ConvertTo-Json -Depth 6
[System.IO.File]::WriteAllText((Join-Path $outDir 'BUILD_CHECKPOINT_001_LOG.json'), $log, $utf8)
Write-Output $log
