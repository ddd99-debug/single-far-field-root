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
 'FORWARD_ATTEMPTS_007.md',
 'DERIVATION_008_FIXED_CONTACT_Q_FAMILY_TEST.md',
 'DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md',
 'SUPPORT_LEAF_CHECK_010.md',
 'DERIVATION_011_SUPPORT_ENDPOINT_ELLIPTIC_REAL_FORM.md',
 'DERIVATION_012_ENDPOINT_REGULARITY_AND_SOURCE_CROSSING.md',
 'AMENDMENT_013_TWO_LAYER_SCOPE.md',
 'DERIVATION_014_POST_CROSSING_LOCAL_Q_LOOP_AND_CONTACT_PERIOD.md',
 'DERIVATION_015_ENLARGED_ENVELOPE_AND_COMPLETE_RETURN.md',
 'APPENDIX_016_CAP_SOURCE_DISTRIBUTIONS.md',
 'DERIVATION_017_DEFINITE_NONLOCAL_Q_PATH_TEST.md',
 'DERIVATION_018_MIXED_ROOT_FAR_CONSUMER.md',
 'DERIVATION_019_MIDDLE_CROSSING_CUT_CURRENT.md'
)
$builder = [System.Text.StringBuilder]::new()
[void]$builder.AppendLine('# C145 complete working proof and failure record')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('CHECKPOINT. ACTIVE AUTHOR_RESEARCH. This working compilation is not a proof of T_QN and not a frozen packet. The actual native correct receipt covers ONLY the frozen review_001 A/B/C statement, as recorded in ACCEPTANCE_REVIEW_001.json. It does not cover005 onward; the separate actual review002 receipt covers only its exact A-D. Review003 is pending. The original clock continues; the outer coordinator owns independent review.')
foreach ($part in $parts) {
 [void]$builder.AppendLine("`n---`n")
 [void]$builder.AppendLine('Source file: '+$part)
 [void]$builder.AppendLine('')
 [void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $outDir $part)))
}
[void]$builder.AppendLine("`n# Final target theorem: T_QN remains unproved`n")
[void]$builder.AppendLine("## statement`n")
[void]$builder.AppendLine('The complete original authoritative input follows verbatim.')
[void]$builder.AppendLine('')
[void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $taskRoot 'data/c145.md')))
[void]$builder.AppendLine("`n## proof status`n")
[void]$builder.AppendLine('No complete proof is available. First open arrow: a useful same-branch Q continuation beyond the paid source envelope with every new source-field contribution paid. Review002 actual correct covers its exact endpoint/crossing A-D;014-016 are in review003 with no verdict. First open arrow: actual full two-phase continuation through017 compact middle source cloud to physical far germs or018 complete fixed compact system. No verified blueprint is produced.')
$proofText = $builder.ToString()
[System.IO.File]::WriteAllText((Join-Path $outDir 'PROOF.md'), $proofText, $utf8)
[System.IO.File]::WriteAllText((Join-Path $outDir 'blueprint.md'), $proofText, $utf8)

$bindings = Get-Content -LiteralPath (Join-Path $refDir 'SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$previous = Get-Content -LiteralPath (Join-Path $outDir 'USED_SOURCE_BINDINGS_001.json') -Raw | ConvertFrom-Json
$names = @($previous.sources | ForEach-Object { $_.local_name }) + @('C144_DERIVATION_010_ACTUAL_QUOTIENT_MULTIPLIERS.md','C144_DERIVATION_012_QUOTIENT_FOURIER_SOURCE.md')
$selected = @()
foreach ($name in $names) {
 $entry = @($bindings.sources | Where-Object { $_.local_name -eq $name })
 if ($entry.Count -ne 1) { throw ('Missing or ambiguous fixed source binding: '+$name) }
 $hash = (Get-FileHash -LiteralPath (Join-Path $refDir $name) -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($hash -ne $entry[0].sha256) { throw ('Fixed source byte mismatch: '+$name) }
 $selected += $entry[0]
}
$newNotes = @()
foreach ($name in @('COORDINATOR_005_NULL_DIRECTION_COVERAGE_TEST.md','COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md')) {
 $path = Join-Path $refDir $name
 $newNotes += @{path='data/c145.refs/'+$name;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();status='coordinator author diagnostic or conditional candidate, no inherited acceptance'}
}
$selectedJson = @{scope='Carrying or explicitly diagnostic sources; exact consumption in DEPENDENCIES.md';sources=$selected;later_local_notes=$newNotes} | ConvertTo-Json -Depth 12
[System.IO.File]::WriteAllText((Join-Path $outDir 'USED_SOURCE_BINDINGS_004.json'), $selectedJson, $utf8)
$log = @{operation='local author checkpoint assembly';utc=[DateTime]::UtcNow.ToString('o');complete_parts=$parts;fixed_sources_checked=$selected.Count;all_fixed_hashes_match=$true;theorem_verification=$false;target_closed=$false;frozen_review_files_modified=$false;outputs=@('PROOF.md','blueprint.md','USED_SOURCE_BINDINGS_004.json','CHECKSUMS.sha256')} | ConvertTo-Json -Depth 6
[System.IO.File]::WriteAllText((Join-Path $outDir 'BUILD_CHECKPOINT_004_LOG.json'), $log, $utf8)
$records = @()
foreach ($item in (Get-ChildItem -LiteralPath $outDir -File | Sort-Object Name)) {
 if ($item.Name -eq 'CHECKSUMS.sha256') { continue }
 $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 $records += $hash+'  '+$item.Name
}
[System.IO.File]::WriteAllText((Join-Path $outDir 'CHECKSUMS.sha256'), (($records -join "`n")+"`n"), $utf8)
Write-Output $log
