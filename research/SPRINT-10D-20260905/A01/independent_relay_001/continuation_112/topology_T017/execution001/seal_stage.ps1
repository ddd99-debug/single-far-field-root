$ErrorActionPreference='Stop'
$stageRoot=(Resolve-Path -LiteralPath 'results/c018_topology/T017').Path
$marker=Join-Path $stageRoot 'FINAL_READY.json'
$checksums=Join-Path $stageRoot 'CHECKSUMS.sha256'
if ((Test-Path -LiteralPath $marker) -or (Test-Path -LiteralPath $checksums)) { throw 'Refusing to overwrite a stage seal' }
$process=Get-Content -LiteralPath (Join-Path $stageRoot 'PROCESS_STATE.json') -Raw | ConvertFrom-Json
if ($process.owned_pending_requests -ne 0 -or $process.owned_authors_close_returns_completed -ne 3 -or $process.owned_authors_running -ne 0) { throw 'Owned process boundary is not closed' }
$integrity=Get-Content -LiteralPath (Join-Path $stageRoot 'execution001/FINAL_INPUT_AUTHOR_INTEGRITY.json') -Raw | ConvertFrom-Json
if ($integrity.inputs_checked -ne 263 -or $integrity.input_mismatches -ne 0 -or $integrity.author_mismatches -ne 0) { throw 'Input or author integrity check failed' }
foreach ($role in @('A','B','C')) {
    $close=Get-Content -LiteralPath (Join-Path $stageRoot ('execution001/'+$role+'_CLOSE_ACTUAL.json')) -Raw | ConvertFrom-Json
    if (-not ($close.actual_return.previous_status.PSObject.Properties.Name -contains 'completed')) { throw "No actual completed close return for $role" }
}
$rows=@(Get-ChildItem -LiteralPath $stageRoot -File -Recurse | Sort-Object FullName | ForEach-Object {
    $relative=$_.FullName.Substring($stageRoot.Length+1).Replace('\','/')
    [pscustomobject]@{path=$relative;bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
})
$lines=@($rows | ForEach-Object { $_.sha256+'  '+$_.path })
[IO.File]::WriteAllText($checksums, (($lines -join "`n")+"`n"), [Text.UTF8Encoding]::new($false))
$bad=@(foreach ($row in $rows) { $actual=(Get-FileHash -LiteralPath (Join-Path $stageRoot $row.path) -Algorithm SHA256).Hash.ToLowerInvariant(); if ($actual -ne $row.sha256) { $row.path } })
if ($bad.Count) { throw 'A stage file changed during sealing' }
$bindings=[ordered]@{}
foreach ($name in @('RESULT.md','RESUME.md','STATE_DELTA.json','PROCESS_STATE.json','REQUEST_RECORD.json','PAUSE_HANDOFF.md','CHECKSUMS.sha256','execution001/FINAL_INPUT_AUTHOR_INTEGRITY.json')) {
    $bindings[$name]=(Get-FileHash -LiteralPath (Join-Path $stageRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant()
}
$ready=[ordered]@{
    schema='c112-final-ready-v1'; stage='C112'; problem_id='c018_topology/T017'; predecessor='c018_topology/T016';
    same_goal_native='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'; baseline='857275ddc587476f7c5d1e0b0cca7c0084ee7902';
    created_utc=[DateTime]::UtcNow.ToString('o'); safe_to_pause=$true;
    safe_to_pause_scope='Owned mathematical work completed; does not assert live Goal status or perform pause';
    terminal_verdict='CHECKPOINT'; contribution='NO_NEW_TERMINAL_BRIDGE';
    new_actual_state=$false; expanded_protection=$false; auxiliary_source_remains=$true; original_p_completed=$false;
    CB='UNRESOLVED'; SC='UNRESOLVED'; authors_completed=3; authors_closed=3; reviewers=0;
    service_calls=0; service_status='NOT_EXECUTED'; mathematical_service_verdict='NO_MATHEMATICAL_VERDICT';
    owned_pending_requests=0; background_jobs=0; hidden_upstream_queue='UNKNOWN'; backend='UNKNOWN';
    goal_action_by_math_lead='NONE'; goal_state='NOT_QUERIED'; next_stage_scheduled=$false;
    artifact_files_checked=$rows.Count; artifact_mismatches=0; input_files_checked=263; input_mismatches=0;
    author_files_checked=$integrity.author_files_checked; author_mismatches=0;
    checksum_scope='All stage files present before the seal, including this script and nested author checksums; excludes root CHECKSUMS.sha256 and FINAL_READY.json to avoid self-reference';
    manifest_sha256=(Get-FileHash -LiteralPath 'INPUT_MANIFEST_C112.json' -Algorithm SHA256).Hash.ToLowerInvariant();
    current_task_sha256=(Get-FileHash -LiteralPath 'data/c018_topology/T017/refs/USER_TASK.md' -Algorithm SHA256).Hash.ToLowerInvariant();
    bindings=$bindings
}
[IO.File]::WriteAllText($marker, ($ready | ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
Write-Output "Sealed $($rows.Count) stage artifacts; byte mismatches 0; owned pending 0; safe_to_pause true."
Write-Output ('FINAL_READY.sha256='+ (Get-FileHash -LiteralPath $marker -Algorithm SHA256).Hash.ToLowerInvariant())
