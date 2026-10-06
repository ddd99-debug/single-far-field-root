$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$stage=[IO.Path]::GetFullPath((Join-Path $base 'results/c018_topology/T024'))
$prefix=$stage+[IO.Path]::DirectorySeparatorChar
function SaveNew([string]$relative,[string]$text){
 $p=[IO.Path]::GetFullPath((Join-Path $stage $relative))
 if(-not $p.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)){throw 'Output escape'}
 if(Test-Path -LiteralPath $p){throw "Immutable output exists: $relative"}
 [IO.File]::WriteAllText($p,$text,[Text.UTF8Encoding]::new($false))
}
function Hash([string]$p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
$check=Get-Content -Raw -LiteralPath (Join-Path $stage 'records/FINAL_INTEGRITY_CHECK.json')|ConvertFrom-Json
if(-not $check.passed -or $check.owned_requests_pending -ne 0 -or $check.owned_children_completed_and_close_returned -ne 3){throw 'Not safe'}
$actual=Get-Content -Raw -LiteralPath (Join-Path $stage 'records/FINAL_INTEGRITY_ACTUAL_RETURN.json')|ConvertFrom-Json
if($actual.exit_code -ne 0){throw 'Integrity tool did not complete'}
SaveNew 'records/FINAL_INTEGRITY_OUTPUT.txt' $actual.output
SaveNew 'records/FINAL_INTEGRITY_OUTPUT_ALIAS.json' ([ordered]@{source='records/FINAL_INTEGRITY_ACTUAL_RETURN.json';source_sha256=(Hash (Join-Path $stage 'records/FINAL_INTEGRITY_ACTUAL_RETURN.json'));json_field='output';alias='records/FINAL_INTEGRITY_OUTPUT.txt';alias_sha256=(Hash (Join-Path $stage 'records/FINAL_INTEGRITY_OUTPUT.txt'));scope='Exact returned stdout decoded as UTF8; byte checks only, not mathematical certificate'}|ConvertTo-Json)
$excluded=@('CHECKSUMS.sha256','FINAL_READY.json','records/SEAL_ACTUAL_RETURN.json')
$rows=@(foreach($f in (Get-ChildItem -LiteralPath $stage -Recurse -File|Sort-Object FullName)){
 $rel=$f.FullName.Substring($prefix.Length).Replace('\','/')
 if($rel -in $excluded){continue}
 [ordered]@{path=$rel;sha256=(Hash $f.FullName);bytes=$f.Length}
})
SaveNew 'CHECKSUMS.sha256' (($rows|ForEach-Object {$_.sha256+'  '+$_.path}) -join ([string][char]10))
$failed=@(foreach($r in $rows){if((Hash (Join-Path $stage $r.path)) -ne $r.sha256){$r.path}})
if($failed.Count){throw 'Seal readback mismatch'}
$ready=[ordered]@{
 problem_id='c018_topology/T024';stage='C119';same_goal_native_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
 saved_utc=[DateTime]::UtcNow.ToString('o');safe_to_pause=$true
 terminal_verdict='CHECKPOINT';research_outcome='NO_NEW_TERMINAL_BRIDGE';mathematical_evidence='AUTHOR_RESEARCH'
 CB='UNRESOLVED';SC='UNRESOLVED';new_actual_states=0;new_protected_range=$false;original_plane_endpoint=$false
 entire_auxiliary_incidence_removed=$false;review_status='NOT_DISPATCHED';verification_status='NOT_SUBMITTED';formalization='NOT_FORMALIZED'
 authors_spawned=3;authors_returned=3;actual_close_returns=3;owned_active_children=0;owned_pending_requests=0;service_calls=0
 request_counts=$check.request_counts;backend_global_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED'
 goal_status='NOT_QUERIED_OR_CHANGED_BY_MATH_ROLE';goal_lifecycle_owner='outer root'
 first_open_arrow='Useful complete actual-F strong response sufficient for nonlinear and geometry margins beyond the whole old paid cover'
 next_decision='Freeze the tested joint-transport/strong-recovery method and stop its automatic expansion'
 no_automatic_stage='C120';checksum_count=$rows.Count;checksum_file='CHECKSUMS.sha256';checksum_sha256=(Hash (Join-Path $stage 'CHECKSUMS.sha256'))
 integrity_file='records/FINAL_INTEGRITY_CHECK.json';integrity_sha256=(Hash (Join-Path $stage 'records/FINAL_INTEGRITY_CHECK.json'))
 result_file='RESULT.md';result_sha256=(Hash (Join-Path $stage 'RESULT.md'))
 checksum_exclusions=$excluded
}
SaveNew 'FINAL_READY.json' ($ready|ConvertTo-Json -Depth 6)
[ordered]@{safe_to_pause=$true;sealed_files=$rows.Count;checksums_sha256=$ready.checksum_sha256;final_ready_sha256=(Hash (Join-Path $stage 'FINAL_READY.json'));result_sha256=$ready.result_sha256;actual_pending=0;scope='Current owned process safely complete; no Goal action'}|ConvertTo-Json
