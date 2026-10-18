$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outDir = Join-Path $taskRoot 'results/c145'
$refDir = Join-Path $taskRoot 'data/c145.refs'
$utf8 = [System.Text.UTF8Encoding]::new($false)
$previousLog = Get-Content -LiteralPath (Join-Path $outDir 'BUILD_CHECKPOINT_004_LOG.json') -Raw | ConvertFrom-Json
$parts = @($previousLog.complete_parts) + @('DERIVATION_020_JOINT_MIDDLE_CURRENT_AND_REAL_SOURCE_DEFECT.md','DERIVATION_021_ACTUAL_SUPPORT_ROOT_FAMILY_TEST.md','SCOPE_NOTE_021.md')
$freeze = Get-Content -LiteralPath (Join-Path $outDir 'FREEZE_PREPARATION_020.json') -Raw | ConvertFrom-Json
if ((Get-FileHash -LiteralPath (Join-Path $outDir $freeze.file) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $freeze.sha256) { throw 'Frozen020 mismatch' }
$frozenBefore = @{}
foreach ($dir in @('review_001','review_002','review_003')) {
 foreach ($file in Get-ChildItem -LiteralPath (Join-Path $outDir $dir) -Recurse -File) {
  $frozenBefore[$file.FullName] = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash
 }
}

$builder = [System.Text.StringBuilder]::new()
[void]$builder.AppendLine('# C145 complete proof and failure record at coordinator-directed closeout')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('CHECKPOINT. T_QN and general CB remain UNRESOLVED. No new original pair is excluded. Actual native correct applies ONLY to the exact frozen review001 A/B/C, review002 A-D, and review003 A-C. Later017-021 remain AUTHOR_RESEARCH. In unchanged historical source files, an earlier candidate/pending label describes that file at its creation; the separate actual acceptance records control later reviewed scope. This compilation is not a verified target blueprint and does not change frozen source bytes.')
[void]$builder.AppendLine('')
[void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $outDir 'STATEMENT.md')))
[void]$builder.AppendLine('')
[void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $outDir 'TASK_RESULT_MAP.md')))
foreach ($part in $parts) {
 [void]$builder.AppendLine("`n---`n")
 [void]$builder.AppendLine('Complete source file: '+$part)
 [void]$builder.AppendLine('')
 [void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $outDir $part)))
}
[void]$builder.AppendLine("`n# Final target theorem: T_QN remains unproved`n")
[void]$builder.AppendLine("## statement`n")
[void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $taskRoot 'data/c145.md')))
[void]$builder.AppendLine("`n## proof status`n")
[void]$builder.AppendLine('No complete proof is available. Exactly one first unpaid arrow: normalized FULL ambient two-phase same-Q continuation through017 compact middle source region to its far end, with every actual source contribution and the common far correction determined. The current/reference identities and isolated root family do not establish this arrow. No R=0, J-class membership, new original-pair exclusion, Lean proof, backend-identity claim or verified target blueprint is asserted. One next decision: the coordinator determines whether genuinely new input for this arrow exists before separately authorizing any future research. This activation is closed by coordinator decision; no automatic resume or next-stage dispatch.')
$proofText = $builder.ToString()
[System.IO.File]::WriteAllText((Join-Path $outDir 'PROOF.md'), $proofText, $utf8)
[System.IO.File]::WriteAllText((Join-Path $outDir 'blueprint.md'), $proofText, $utf8)

$previous = Get-Content -LiteralPath (Join-Path $outDir 'USED_SOURCE_BINDINGS_004.json') -Raw | ConvertFrom-Json
$bindings = Get-Content -LiteralPath (Join-Path $refDir 'SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$selected = @()
foreach ($old in $previous.sources) {
 $matches = @($bindings.sources | Where-Object { $_.local_name -eq $old.local_name })
 if ($matches.Count -ne 1) { throw ('Missing or ambiguous fixed binding: '+$old.local_name) }
 $hash = (Get-FileHash -LiteralPath (Join-Path $refDir $old.local_name) -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($hash -ne $matches[0].sha256) { throw ('Fixed source mismatch: '+$old.local_name) }
 $selected += $matches[0]
}
$notes = @()
foreach ($name in @('COORDINATOR_005_NULL_DIRECTION_COVERAGE_TEST.md','COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md','COORDINATOR_009_MIDDLE_CRITICAL_INCIDENCE_SCREEN.md','COORDINATOR_010_REAL_SOURCE_CUT_OPERATOR.md')) {
 $notes += @{path='data/c145.refs/'+$name;sha256=(Get-FileHash -LiteralPath (Join-Path $refDir $name) -Algorithm SHA256).Hash.ToLowerInvariant();scope='Exact use in DEPENDENCIES.md; no blanket inherited acceptance'}
}
$selectedJson = @{scope='Complete used original sources and later exact local notes; hashes are provenance, not theorem verification';sources=$selected;later_local_notes=$notes;source_parts=$parts} | ConvertTo-Json -Depth 12
[System.IO.File]::WriteAllText((Join-Path $outDir 'USED_SOURCE_BINDINGS_005.json'), $selectedJson, $utf8)
foreach ($path in $frozenBefore.Keys) {
 if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $frozenBefore[$path]) { throw ('Frozen review changed: '+$path) }
}
$log = @{operation='Final local safe save under coordinator TASK section6 close decision';utc=[DateTime]::UtcNow.ToString('o');complete_parts=$parts;fixed_sources_checked=$selected.Count;all_fixed_hashes_match=$true;frozen_review_files_checked=$frozenBefore.Count;all_frozen_review_hashes_unchanged=$true;frozen020_hash_matches=$true;theorem_verification=$false;target_closed=$false;general_CB_closed=$false;new_original_pair_exclusion=$false;terminal_verdict='CHECKPOINT';new_review_requested=$false;new_research_dispatched=$false;goal_changed=$false;remote_archive_performed=$false;outputs=@('PROOF.md','blueprint.md','USED_SOURCE_BINDINGS_005.json','CHECKSUMS.sha256')} | ConvertTo-Json -Depth 6
[System.IO.File]::WriteAllText((Join-Path $outDir 'BUILD_CHECKPOINT_005_LOG.json'), $log, $utf8)
$records = @()
foreach ($item in (Get-ChildItem -LiteralPath $outDir -Recurse -File | Sort-Object FullName)) {
 if ($item.FullName -eq (Join-Path $outDir 'CHECKSUMS.sha256')) { continue }
 $relative = $item.FullName.Substring($outDir.Length+1).Replace('\','/')
 $records += (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$relative
}
[System.IO.File]::WriteAllText((Join-Path $outDir 'CHECKSUMS.sha256'), (($records -join "`n")+"`n"), $utf8)
Write-Output $log
