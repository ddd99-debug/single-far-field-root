$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outDir = Join-Path $taskRoot 'results/c145'
$refDir = Join-Path $taskRoot 'data/c145.refs'
$reviewDir = Join-Path $outDir 'review_002'
$utf8 = [System.Text.UTF8Encoding]::new($false)
if (Test-Path -LiteralPath $reviewDir) { throw 'review_002 already exists; never overwrite frozen bytes' }
$oldRecords = @{}
foreach ($item in (Get-ChildItem -LiteralPath (Join-Path $outDir 'review_001') -File)) {
 $oldRecords[$item.FullName] = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash
}
[void](New-Item -ItemType Directory -Path $reviewDir)
$depDir = Join-Path $reviewDir 'dependencies'
[void](New-Item -ItemType Directory -Path $depDir)
$records = @()
function Save-Dependency([string]$relative,[string]$name,[string]$role) {
 $src = Join-Path $taskRoot $relative
 $dest = Join-Path $depDir $name
 Copy-Item -LiteralPath $src -Destination $dest
 $hash = (Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash.ToLowerInvariant()
 return @{source_workspace_path=$relative;frozen_workspace_path='results/c145/review_002/dependencies/'+$name;sha256=$hash;bytes=(Get-Item -LiteralPath $dest).Length;role=$role}
}
$newParts = @('DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md','DERIVATION_011_SUPPORT_ENDPOINT_ELLIPTIC_REAL_FORM.md','DERIVATION_012_ENDPOINT_REGULARITY_AND_SOURCE_CROSSING.md','AMENDMENT_013_TWO_LAYER_SCOPE.md')
$builder = [System.Text.StringBuilder]::new()
[void]$builder.AppendLine('# Complete new carrying proof — C145 packet002')
[void]$builder.AppendLine('')
[void]$builder.AppendLine('SUBMITTED_AUTHOR_CANDIDATE. Exact scope: STATEMENT_PACKET_002.md. Historical status sentences in the complete derivation records below describe the time each was written. Sections011-012 now supply the endpoint left open in009;013 corrects the exclusive-single-layer reading. No verdict is inherited and T_QN is not proved.')
foreach ($name in $newParts) {
 $records += Save-Dependency ('results/c145/'+$name) $name 'new_carrying_proof_complete'
 [void]$builder.AppendLine("`n---`n")
 [void]$builder.AppendLine('Complete source: '+$name)
 [void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $outDir $name)))
}
$leafName='COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md'
$records += Save-Dependency ('data/c145.refs/'+$leafName) $leafName 'complete_conditional_leaf_proof_seed_supplied_only_by_new_endpoint'
[void]$builder.AppendLine("`n---`n")
[void]$builder.AppendLine('Complete conditional leaf proof: '+$leafName)
[void]$builder.AppendLine([System.IO.File]::ReadAllText((Join-Path $refDir $leafName)))
[void]$builder.AppendLine("`n# Exact conclusion boundary`n")
[void]$builder.AppendLine('This proves only the new scoped author candidate A/B/C and identifies its branch by the separately supplied old004 complete return. It does not prove a new far return, a nonautomatic incident-period relation, or T_QN. The full physical and old-cycle dependencies are supplied as immutable files and listed in DEPENDENCY_PROVISION.json.')
$proofText=$builder.ToString()
[System.IO.File]::WriteAllText((Join-Path $outDir 'PROOF_PACKET_002.md'),$proofText,$utf8)
foreach ($name in @('STATEMENT_PACKET_002.md','PROOF_PACKET_002.md','DEPENDENCIES_PACKET_002.md')) {
 Copy-Item -LiteralPath (Join-Path $outDir $name) -Destination (Join-Path $reviewDir $name)
}
foreach ($entry in @(@('data/c145.md','TASK_c145.md'),@('data/c145.refs/MATH_NOTE.md','MATH_NOTE.md'),@('data/c145.refs/SOURCES.md','SOURCES.md'))) {
 $records += Save-Dependency $entry[0] $entry[1] 'authoritative_input_complete'
}
$bindings = Get-Content -LiteralPath (Join-Path $refDir 'SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$names = @('C048_P.md','C143_STATEMENT_PACKET_002.md','C143_PROOF_PACKET_002.md','C143_DEPENDENCIES_PACKET_002.md','C143_STATEMENT_PACKET_005.md','C143_PROOF_PACKET_005.md','C143_DEPENDENCIES_PACKET_005.md','C144_review_001_STATEMENT_PACKET_001.md','C144_review_001_PROOF_PACKET_001.md','C144_review_001_DEPENDENCIES_PACKET_001.md','C144_review_002_STATEMENT_PACKET_002.md','C144_review_002_PROOF_PACKET_002.md','C144_review_002_DEPENDENCIES_PACKET_002.md','C144_review_003_STATEMENT_PACKET_003.md','C144_review_003_PROOF_PACKET_003.md','C144_review_003_DEPENDENCIES_PACKET_003.md','C144_DERIVATION_025_CLOSED_CONE_CAP_TEST.md')
foreach ($name in $names) {
 $binding = @($bindings.sources | Where-Object { $_.local_name -eq $name })
 if ($binding.Count -ne 1) { throw ('Missing fixed source binding: '+$name) }
 $hash = (Get-FileHash -LiteralPath (Join-Path $refDir $name) -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($hash -ne $binding[0].sha256) { throw ('Fixed source hash mismatch: '+$name) }
 $role = 'complete_old_cycle_identification_foundation_only'
 if ($name -eq 'C048_P.md' -or $name -like 'C143_*_002.md') { $role='complete_primary_physical_foundation_exact_consumption_in_dependencies' }
 $record = Save-Dependency ('data/c145.refs/'+$name) $name $role
 $record.fixed_binding=$binding[0]
 $records += $record
}
foreach ($name in @('DERIVATION_001_PROJECTED_AND_WEIGHTED_CYCLE.md','DERIVATION_002_ACTUAL_MOMENT_AND_TWO_WALL_SPLIT.md','DERIVATION_003_PAID_SOURCE_ENVELOPE_PERIOD_LAW.md','DERIVATION_004_COMPLETE_PHYSICAL_RETURN.md')) {
 $records += Save-Dependency ('results/c145/'+$name) $name 'complete_old_cycle_identification_only_not_new_target_progress'
}
foreach ($name in @('STATEMENT_PACKET_001.md','PROOF_PACKET_001.md','DEPENDENCIES_PACKET_001.md')) {
 $records += Save-Dependency ('results/c145/review_001/'+$name) ('C145_review001_'+$name) 'complete_previous_scoped_packet_no_verdict_inherited'
}
$provision = @{activation='C145_20261017T013338Z';prepared_utc=[DateTime]::UtcNow.ToString('o');provision_kind='author_workspace_complete_frozen_files';native_verifier_provision_done_by_author=$false;files=$records}
[System.IO.File]::WriteAllText((Join-Path $reviewDir 'DEPENDENCY_PROVISION.json'),($provision | ConvertTo-Json -Depth 14),$utf8)
$packet = @()
foreach ($name in @('STATEMENT_PACKET_002.md','PROOF_PACKET_002.md','DEPENDENCIES_PACKET_002.md','DEPENDENCY_PROVISION.json')) {
 $path = Join-Path $reviewDir $name
 $packet += @{path='results/c145/review_002/'+$name;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $path).Length}
}
foreach ($path in $oldRecords.Keys) {
 if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $oldRecords[$path]) { throw ('Old frozen byte changed: '+$path) }
}
$ready = @{activation='C145_20261017T013338Z';T0_utc='2026-10-17T01:33:38Z';prepared_utc=[DateTime]::UtcNow.ToString('o');status='FROZEN_AUTHOR_CANDIDATE_READY_FOR_OUTER_COORDINATOR';review_id='review_002';RH_MODE='RETHLAS_ONLY';history_visibility='V2_FULL_HISTORY';model_requested='gpt-6-astra';effort_requested='ultra';tier_requested='priority';author_invoked_verifier=$false;independent_verdict=$null;T_QN_closed=$false;new_original_pair_exclusion=$false;scope='009 actual support Q path;011/012 both endpoint germs and same-label local Q crossing; precise007 seeded compact-leaf continuation;004 solely old-cycle identification';scope_exclusions=@('new far return','new nonautomatic incoming-period constraint','zero at unrelated Q roots','T_QN','exclusive necessity of zero-D single-layer reduction');amendment='AMENDMENT_013_TWO_LAYER_SCOPE.md included in full';packet_files=$packet;complete_dependency_file_count=$records.Count;review001_bytes_unchanged=$true;submission_controller='outer coordinator only; at most one native verification inflight'}
$readyText = $ready | ConvertTo-Json -Depth 12
[System.IO.File]::WriteAllText((Join-Path $reviewDir 'REVIEW_READY_002.json'),$readyText,$utf8)
[System.IO.File]::WriteAllText((Join-Path $outDir 'REVIEW_READY_002.json'),$readyText,$utf8)
$checks = @()
foreach ($item in (Get-ChildItem -LiteralPath $reviewDir -Recurse -File | Sort-Object FullName)) {
 $rel = $item.FullName.Substring($reviewDir.Length+1).Replace('\','/')
 $checks += (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$rel
}
[System.IO.File]::WriteAllText((Join-Path $reviewDir 'CHECKSUMS.sha256'),(($checks -join "`n")+"`n"),$utf8)
Write-Output $readyText
