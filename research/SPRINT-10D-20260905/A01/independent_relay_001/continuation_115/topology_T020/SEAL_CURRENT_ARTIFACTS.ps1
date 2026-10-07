$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$stage=Join-Path $workspace 'results/c018_topology/T020'
$checksum=Join-Path $stage 'CHECKSUMS.sha256'
$reportPath=Join-Path $stage 'SEAL_REPORT.json'
if((Test-Path -LiteralPath $checksum) -or (Test-Path -LiteralPath $reportPath)){throw 'Seal already exists; preserve it instead of overwriting.'}
$requests=Get-Content -LiteralPath (Join-Path $stage 'REQUEST_RECORD_FINAL.json') -Raw|ConvertFrom-Json
if($requests.roles.Count -ne 5){throw 'Five actual roles required.'}
$closures=@(foreach($role in $requests.roles){
 if($role.status -ne 'CLOSED_AFTER_NORMAL_COMPLETION'){throw "Role not closed: $($role.role)"}
 $record=Get-Content -LiteralPath (Join-Path $stage $role.close) -Raw|ConvertFrom-Json
 $previous=if($record.actual_return){$record.actual_return.previous_status}else{$record.result.previous_status}
 if(!$previous.completed){throw "Missing completed close return: $($role.role)"}
 [pscustomobject]@{role=$role.role;id=$role.id;receipt=$role.close;closed_after_completed=$true}
})
if($requests.pending.model -or $requests.pending.service -or $requests.pending.descendants -or $requests.pending.tool_api_responses){throw 'Pending owned response.'}
$stagedInventory=Get-Content -LiteralPath (Join-Path $stage 'INPUT_HASH_CHECK.json') -Raw|ConvertFrom-Json
$inputBad=@(foreach($entry in $stagedInventory.entries){
 $actual=(Get-FileHash -LiteralPath (Join-Path $workspace $entry.path) -Algorithm SHA256).Hash.ToLower()
 if($actual -ne $entry.expected){$entry.path}
})
if($inputBad.Count){throw "Input changed: $($inputBad -join ', ')"}
$binding=Get-Content -LiteralPath (Join-Path $stage 'SELECTED_OBJECT_BINDING.json') -Raw|ConvertFrom-Json
$bindingBad=@(foreach($entry in $binding.files){
 $actual=(Get-FileHash -LiteralPath (Join-Path $stage $entry.path) -Algorithm SHA256).Hash.ToLower()
 if($actual -ne $entry.sha256){$entry.path}
})
if($bindingBad.Count){throw 'Selected object or reports changed.'}
$excluded=@('CHECKSUMS.sha256','FINAL_READY.json','SEAL_CURRENT_ARTIFACTS_ACTUAL_RETURN.json')
$report=[ordered]@{sealed_utc=[DateTime]::UtcNow.ToString('o');scope='Metadata integrity and actual role-close receipts only, not mathematical proof or Goal attestation';roles=$closures;pending_models_services_descendants=0;stale_read_execution=[ordered]@{handle=34478;status='UNKNOWN';termination_attested=$false;model_or_service_request=$false};all_executions_terminal_asserted=$false;input_entries=$stagedInventory.entries.Count;input_mismatches=$inputBad.Count;selected_binding_entries=$binding.files.Count;selected_binding_mismatches=$bindingBad.Count;checksum_exclusions=$excluded;exclusion_reason='Self-hash and later marker/actual seal-return bytes; later return is separately bound by FINAL_READY';hidden_backend_global_queue='UNKNOWN';goal_calls=0;service_submissions=0}
$report|ConvertTo-Json -Depth 7|Set-Content -LiteralPath $reportPath -Encoding UTF8
$files=@(Get-ChildItem -LiteralPath $stage -File -Recurse|Where-Object { $rel=$_.FullName.Substring($stage.Length+1).Replace([char]92,[char]47); $excluded -notcontains $rel }|Sort-Object FullName)
$lines=@(foreach($file in $files){$rel=$file.FullName.Substring($stage.Length+1).Replace([char]92,[char]47); $hash=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLower(); "$hash  $rel"})
$lines|Set-Content -LiteralPath $checksum -Encoding UTF8
$bad=@(foreach($line in @(Get-Content -LiteralPath $checksum)){$parts=$line -split '  ',2; $actual=(Get-FileHash -LiteralPath (Join-Path $stage $parts[1]) -Algorithm SHA256).Hash.ToLower(); if($actual -ne $parts[0]){$parts[1]}})
if($bad.Count){throw 'Final checksum readback mismatch.'}
[pscustomobject]@{sealed_utc=$report.sealed_utc;roles_closed=$closures.Count;input_count=$stagedInventory.entries.Count;input_mismatches=0;selected_binding_entries=$binding.files.Count;selected_binding_mismatches=0;checksum_entries=$lines.Count;checksum_mismatches=$bad.Count;checksum_sha256=(Get-FileHash -LiteralPath $checksum -Algorithm SHA256).Hash.ToLower();oversize=@($files|Where-Object {$_.Length -gt 1000000}).Count;stale_read_execution_status='UNKNOWN';all_executions_terminal_asserted=$false}|ConvertTo-Json
