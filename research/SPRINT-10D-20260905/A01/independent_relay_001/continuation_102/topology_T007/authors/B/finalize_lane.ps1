$ErrorActionPreference='Stop'
$laneRoot='G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T007/authors/B'
$required=@('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ACTUAL_INFINITE_STATE.md','TAIL_AND_CORE.md','DEPENDENCY_SCOPE.md','ATTEMPTS_AND_FAILURES.md','EVIDENCE_STATUS.md','READ_LOG.jsonl','INPUT_HASH_AUDIT.json','LOCAL_ONLY_TOOL_RESPONSES.json','SOURCE_LAMBDA_CLOSURE_TEST.md','LOCAL_SELECTION_SCOPE_ADDENDUM.md','ROLE_REGISTRY.json','RESUME.md')
foreach($name in $required){if(-not(Test-Path -LiteralPath (Join-Path $laneRoot $name) -PathType Leaf)){throw "Missing required lane file: $name"}}
$jsonNames=@('STATE_DELTA.json','ROLE_REGISTRY.json','INPUT_HASH_AUDIT.json','LOCAL_ONLY_TOOL_RESPONSES.json')
foreach($name in $jsonNames){$null=Get-Content -LiteralPath (Join-Path $laneRoot $name) -Raw | ConvertFrom-Json}
if(Test-Path -LiteralPath (Join-Path $laneRoot 'FINAL_READY.json')){throw 'Unexpected FINAL_READY file'}
$receipt=[PSCustomObject]@{
  utc=[DateTime]::UtcNow.ToString('o');operation='Local artifact completeness and JSON parsing; no mathematical verification'
  required_files_present=$required.Count;json_files_parsed=$jsonNames.Count
  terminal_verdict='CHECKPOINT';final_scope_correction_retained=$true
  pending_owned_remote_requests=0;descendants=0;verification_status='NOT_SUBMITTED'
  goal_runtime='UNKNOWN_NOT_QUERIED';source_audit_mismatches=0
  raw_capture_limitation='See EVIDENCE_STATUS.md; capture is actual but not a full platform transcript'
}
$receipt | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $laneRoot 'CLOSEOUT_RECEIPT.json') -Encoding utf8
$files=@(Get-ChildItem -LiteralPath $laneRoot -File | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object Name)
$checksumLines=@($files | ForEach-Object { (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.Name })
$checksumLines | Set-Content -LiteralPath (Join-Path $laneRoot 'CHECKSUMS.sha256') -Encoding ascii
$failures=0
foreach($line in (Get-Content -LiteralPath (Join-Path $laneRoot 'CHECKSUMS.sha256'))){
  $parts=$line -split '  ',2
  $actual=(Get-FileHash -LiteralPath (Join-Path $laneRoot $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
  if($actual -ne $parts[0]){$failures++}
}
[PSCustomObject]@{utc=$receipt.utc;files_bound=$files.Count;checksum_mismatches=$failures;required_files_present=$required.Count;json_files_parsed=$jsonNames.Count;terminal_verdict='CHECKPOINT'} | ConvertTo-Json -Compress
if($failures -ne 0){throw 'Lane checksum mismatch'}

