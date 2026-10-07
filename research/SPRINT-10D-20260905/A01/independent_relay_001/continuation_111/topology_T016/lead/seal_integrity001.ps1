$ErrorActionPreference='Stop'
$workspace=[IO.Path]::GetFullPath('.')
$stage=[IO.Path]::GetFullPath('results/c018_topology/T016')
$utf8=[Text.UTF8Encoding]::new($false)
function Hash([string]$path) { (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Save-Json([string]$relative,$object) { [IO.File]::WriteAllText((Join-Path $stage $relative),($object | ConvertTo-Json -Depth 20)+"`n",$utf8) }
if (Test-Path -LiteralPath (Join-Path $stage 'FINAL_READY.json')) { throw 'Already sealed; no overwrite' }
$manifest=Get-Content -LiteralPath INPUT_MANIFEST_C111.json -Raw | ConvertFrom-Json
$checks=@()
foreach($entry in $manifest.entries) {
 $path=[IO.Path]::GetFullPath((Join-Path $workspace $entry.staged_path))
 if(-not $path.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar)) { throw 'Input outside workspace' }
 $actual=Hash $path
 $checks+=@{path=$entry.staged_path; expected=$entry.sha256; actual=$actual; matches=($actual -eq $entry.sha256); bytes=(Get-Item -LiteralPath $path).Length; expected_bytes=$entry.bytes}
}
$failed=@($checks | Where-Object { -not $_.matches -or $_.bytes -ne $_.expected_bytes })
Save-Json 'execution001/FINAL_INPUT_HASH_CHECK.json' @{utc=[DateTime]::UtcNow.ToString('o'); manifest_sha256=(Hash 'INPUT_MANIFEST_C111.json'); checked=$checks.Count; failed=$failed.Count; entries=$checks}
if($failed.Count -ne 0) { throw 'Input hash/size mismatch' }
$packet=Join-Path $stage 'packet001'
$packetChecks=@()
foreach($line in (Get-Content -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256'))) {
 if($line -match '^([a-fA-F0-9]{64})\s+(.+)$') {
  $expected=$Matches[1].ToLowerInvariant(); $relative=$Matches[2].TrimStart('*'); $actual=Hash (Join-Path $packet $relative)
  $packetChecks+=@{path=$relative; expected=$expected; actual=$actual; matches=($expected -eq $actual)}
 }
}
if(@($packetChecks|Where-Object {-not $_.matches}).Count -ne 0) { throw 'Frozen packet changed' }
$anchors=@{
 'packet001/STATEMENT.md'='5cdbc4da99ae064ca236e372429a277cb913332c91caf55325d94c3cd88c3809';
 'packet001/PROOF.md'='b47b8639ac7228fc024ba95d1bc911a44e71655e7817fa48b6ea12c39e9071b8';
 'packet001/COLLAR_LEMMA.md'='7816d9dc23cfc59ec281932a6f83e6f418b293fba302966c4e3ac5da8f0225a7';
 'packet001/CHECKSUMS.sha256'='08992c99b9d3b2960ca8b2bcf965f97bda424a486b9c899149d0fd96316c4a17';
 'reviews/R1/REPORT.md'='68997639c990860da25c9ca26bcb692e2fec752cb46da9339dc998014f569e56';
 'reviews/R1/RECONSTRUCTION.md'='4f8b590366d23abb9b88fd6987c32cf53f501751d7c863e1ded5f90e562353ed';
 'reviews/R2/REPORT.md'='824dfe07099e0175ddb3300beb3636920fc63e00f8a5ed951af9711ef2025758';
 'verification001/ACTUAL_ARGUMENTS.json'='55fbf4f0cad723a178d0623d7d09d647b7e7b2dbee08856cca4861532609a38c';
 'verification001/ACTUAL_RETURN.json'='9bf589b69e9160013b3447ac8a40fec4e6d6d63627309cd2bb1c3b7fc6da2d6d'
}
$anchorChecks=@()
foreach($key in ($anchors.Keys|Sort-Object)) {
 $actual=Hash (Join-Path $stage $key)
 $anchorChecks+=@{path=$key; expected=$anchors[$key]; actual=$actual; matches=($actual -eq $anchors[$key])}
}
if(@($anchorChecks|Where-Object {-not $_.matches}).Count -ne 0) { throw 'Evidence anchor mismatch' }
$a=Get-Content -LiteralPath (Join-Path $stage 'execution001/A_CLOSE_ACTUAL.json') -Raw|ConvertFrom-Json
$b=Get-Content -LiteralPath (Join-Path $stage 'execution001/B_CLOSE_ACTUAL.json') -Raw|ConvertFrom-Json
$c=Get-Content -LiteralPath (Join-Path $stage 'execution001/C_CLOSE_ACTUAL.json') -Raw|ConvertFrom-Json
$review=Get-Content -LiteralPath (Join-Path $stage 'execution001/REVIEW_CLOSE_ACTUAL.json') -Raw|ConvertFrom-Json
if(-not $a.actual_close_return.previous_status.completed -or -not $b.c.previous_status.completed -or -not $c.close.previous_status.completed -or $review.close.Count -ne 2) { throw 'Missing child close evidence' }
foreach($r in $review.close) {if(-not $r.return.previous_status.completed) {throw 'Reviewer not completed before close'}}
$return=Get-Content -LiteralPath (Join-Path $stage 'verification001/ACTUAL_RETURN.json') -Raw|ConvertFrom-Json
if(-not $return.isError -or $return.content[0].text -ne 'MCP tool call requires approval, but approval policy is never') {throw 'Service return mismatch'}
Save-Json 'execution001/FINAL_INTEGRITY_CHECK.json' @{utc=[DateTime]::UtcNow.ToString('o'); input_files_checked=$checks.Count; inputs_unchanged=$true; packet_entries_checked=$packetChecks.Count; packet_entries=$packetChecks; anchors=$anchorChecks; child_close_receipts_checked=5; verifier_return='APPROVAL_DENIAL_ONLY'; mathematical_object_unchanged=$true; result='PASS_BYTE_AND_PROCESS_CHECKS_ONLY'}
Save-Json 'SAFE_PROCESS.json' @{utc=[DateTime]::UtcNow.ToString('o'); same_goal_native='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'; authors_created=3; authors_final_returned=3; authors_closed=3; reviewers_created=2; reviewers_first_reports_frozen=2; reviewers_final_returned=2; reviewers_closed=2; actual_verifier_requests=1; verifier_returned=1; verifier_status='RETURNED_APPROVAL_DENIAL'; verifier_mathematical_verdict=$null; service_retries=0; owned_pending_requests=0; hidden_global_queue='UNKNOWN'; backend='UNKNOWN'; goal_status='NOT_READ_OR_CHANGED_BY_MATH_LEAD'; root_owns_pause_and_archive=$true; no_automatic_C112=$true; safe_to_pause=$true}
$files=Get-ChildItem -LiteralPath $stage -File -Recurse | Where-Object {$_.FullName -ne (Join-Path $stage 'CHECKSUMS.sha256') -and $_.FullName -ne (Join-Path $stage 'FINAL_READY.json')} | Sort-Object FullName
$lines=@()
foreach($file in $files) { $rel=$file.FullName.Substring($stage.Length+1).Replace('\','/'); $lines+=(Hash $file.FullName)+'  '+$rel }
[IO.File]::WriteAllText((Join-Path $stage 'CHECKSUMS.sha256'),($lines -join "`n")+"`n",$utf8)
Save-Json 'FINAL_READY.json' @{stage='C111'; problem_id='c018_topology/T016'; same_goal_native='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'; saved_utc=[DateTime]::UtcNow.ToString('o'); safe_to_pause=$true; terminal_verdict='CHECKPOINT'; scope='M1/M2 local complete-system signed transversality and SECTION-generated physical correction; no M3 or original-plane pair/near-root'; CB='UNRESOLVED'; SC='UNRESOLVED'; packet='packet001'; independent_nonauthor_reports=2; verifier_actual_calls=1; verifier_returned=1; verifier_status='RETURNED_APPROVAL_DENIAL'; service_acceptance=$false; owned_pending_requests=0; all_five_owned_children_closed=$true; global_queue='UNKNOWN'; backend='UNKNOWN'; formalization='NOT_FORMALIZED'; checksum_file='CHECKSUMS.sha256'; checksum_sha256=(Hash (Join-Path $stage 'CHECKSUMS.sha256')); checksum_entries=$files.Count; evidence_anchors=$anchors; integrity_check_sha256=(Hash (Join-Path $stage 'execution001/FINAL_INTEGRITY_CHECK.json')); safe_process_sha256=(Hash (Join-Path $stage 'SAFE_PROCESS.json')); goal_pause_performed=$false; root_action='Supported same-Goal pause/readback and private additive archive remain root-owned'; automatic_C112=$false}
@{inputs_checked=$checks.Count; packet_entries_checked=$packetChecks.Count; evidence_anchors_checked=$anchorChecks.Count; checksum_entries=$files.Count; final_ready_sha256=(Hash (Join-Path $stage 'FINAL_READY.json')); owned_pending=0; service_status='RETURNED_APPROVAL_DENIAL'} | ConvertTo-Json
