$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outDir = Join-Path $taskRoot 'results/c145'
$utf8 = [System.Text.UTF8Encoding]::new($false)
$required = @('STATEMENT.md','PROOF.md','DEPENDENCIES.md','ACTUAL_TRANSFER_AND_SHEETS.md','INCOMING_DEFECT.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','TASK_RESULT_MAP.md','RESUME.md','SCOPE_NOTE_021.md','FREEZE_PREPARATION_020.json','SUPPORT_FAMILY_021_EXACT_LOG.json','TOOL_RECEIPTS_003.json')
foreach ($name in $required) {
 $file = Get-Item -LiteralPath (Join-Path $outDir $name)
 if ($file.Length -eq 0) { throw ('Empty required file: '+$name) }
}
$state = Get-Content -LiteralPath (Join-Path $outDir 'STATE_DELTA.json') -Raw | ConvertFrom-Json
if ($state.verdict -ne 'CHECKPOINT' -or $state.T_QN_closed -or $state.new_original_pair_exclusion -or $state.native_verification_inflight -ne 0 -or $state.last_coordinator_quota_percent -ne 10 -or $state.reserve_percent -ne 5) { throw 'Inconsistent final state' }
if ($state.T_QN_status -ne 'UNRESOLVED' -or $state.general_CB_status -ne 'UNRESOLVED') { throw 'Target status mismatch' }
foreach ($n in @('001','002','003')) {
 $receipt = Get-Content -LiteralPath (Join-Path $outDir ('ACCEPTANCE_REVIEW_'+$n+'.json')) -Raw | ConvertFrom-Json
 if ($receipt.verdict -ne 'correct') { throw ('Actual review receipt mismatch: '+$n) }
}
$proof = [System.IO.File]::ReadAllText((Join-Path $outDir 'PROOF.md'))
$original = [System.IO.File]::ReadAllText((Join-Path $taskRoot 'data/c145.md'))
$targetIndex = $proof.LastIndexOf('# Final target theorem: T_QN remains unproved')
if ($targetIndex -lt 0 -or -not $proof.Substring($targetIndex).Contains($original)) { throw 'Original target not present verbatim at end' }
if ($proof -ne [System.IO.File]::ReadAllText((Join-Path $outDir 'blueprint.md'))) { throw 'Working blueprint mismatch' }
if (Test-Path -LiteralPath (Join-Path $outDir 'blueprint_verified.md')) { throw 'Unexpected verified target blueprint' }
$freeze = Get-Content -LiteralPath (Join-Path $outDir 'FREEZE_PREPARATION_020.json') -Raw | ConvertFrom-Json
if ((Get-FileHash -LiteralPath (Join-Path $outDir $freeze.file) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $freeze.sha256) { throw 'Frozen020 changed' }
$arithmetic = Get-Content -LiteralPath (Join-Path $outDir 'SUPPORT_FAMILY_021_EXACT_LOG.json') -Raw | ConvertFrom-Json
$arithProps = @($arithmetic.checks.PSObject.Properties)
if ($arithProps.Count -ne 15 -or @($arithProps | Where-Object { $_.Value -ne $true }).Count -ne 0) { throw 'Exact arithmetic log mismatch' }
foreach ($name in @('RESULT.md','STATEMENT.md','RESUME.md','DEPENDENCIES.md','ACTUAL_TRANSFER_AND_SHEETS.md','INCOMING_DEFECT.md','DEPENDENCY_GRAPH.mmd','TASK_RESULT_MAP.md')) {
 $content = [System.IO.File]::ReadAllText((Join-Path $outDir $name))
 if ($content -match 'review003 is pending|Review002 is in flight|no verdict yet|quota.{0,40}13%') { throw ('Stale live status: '+$name) }
}
$build = Get-Content -LiteralPath (Join-Path $outDir 'BUILD_CHECKPOINT_005_LOG.json') -Raw | ConvertFrom-Json
$log = @{
 utc=[DateTime]::UtcNow.ToString('o');purpose='Artifact and scope consistency checks only; not mathematical verification'
 verdict='CHECKPOINT';required_outputs_present=$required;original_target_verbatim=$true;working_blueprint_matches=$true
 actual_review_receipts=@('001 correct exact scope','002 correct exact scope','003 correct exact scope');later017_onward='AUTHOR_RESEARCH'
 original_source_hashes_checked=$build.fixed_sources_checked;frozen_review_files_unchanged=$build.frozen_review_files_checked;frozen020_unchanged=$true
 exact_arithmetic_checks=15;python_operational_failure_retained=$true;T_QN='UNRESOLVED';general_CB='UNRESOLVED'
 new_original_pair_exclusion=$false;latest_coordinator_quota_percent=10;reserve_percent=5
 no_new_research_or_review_dispatched=$true;goal_changed=$false;published_by_author=$false
 first_open_arrow=$state.first_open_arrow;next_decision=$state.next_decision
}
[System.IO.File]::WriteAllText((Join-Path $outDir 'FINAL_SAVE_VALIDATION_005.json'), ($log | ConvertTo-Json -Depth 6)+"`n", $utf8)
$records = @()
foreach ($file in Get-ChildItem -LiteralPath $outDir -Recurse -File | Sort-Object FullName) {
 if ($file.FullName -eq (Join-Path $outDir 'CHECKSUMS.sha256')) { continue }
 $relative = $file.FullName.Substring($outDir.Length+1).Replace('\','/')
 $records += (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$relative
}
[System.IO.File]::WriteAllText((Join-Path $outDir 'CHECKSUMS.sha256'), (($records -join "`n")+"`n"), $utf8)
foreach ($line in Get-Content -LiteralPath (Join-Path $outDir 'CHECKSUMS.sha256')) {
 $entry = $line -split '  ',2
 if ((Get-FileHash -LiteralPath (Join-Path $outDir $entry[1]) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry[0]) { throw ('Manifest mismatch: '+$entry[1]) }
}
Write-Output (@{validation_log='FINAL_SAVE_VALIDATION_005.json';manifest_entries_verified=$records.Count;manifest_sha256=(Get-FileHash -LiteralPath (Join-Path $outDir 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant();verdict='CHECKPOINT';frozen_review_files_unchanged=$build.frozen_review_files_checked;frozen020_unchanged=$true;target_status='UNRESOLVED'} | ConvertTo-Json -Depth 4)
