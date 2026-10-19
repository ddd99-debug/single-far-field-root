param([switch]$RequireChecksums)
$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$auditDir=Join-Path $workspace 'results/R008_R1/FINITE_BASE_AUDIT_002'
function LocalPath([string]$rel){
 $p=[IO.Path]::GetFullPath((Join-Path $workspace $rel))
 if(-not $p.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw "Outside workspace $rel"}
 return $p
}
function Hash([string]$p){return (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
function Assert([bool]$test,[string]$message){if(-not $test){throw $message}}
$binding=Get-Content -Raw -LiteralPath (Join-Path $auditDir 'BINDING_002.json')|ConvertFrom-Json
$receipt=Get-Content -Raw -LiteralPath (Join-Path $auditDir 'FREEZE_RECEIPT_002.json')|ConvertFrom-Json
$ledger=Get-Content -Raw -LiteralPath (Join-Path $auditDir 'READ_LEDGER_002.json')|ConvertFrom-Json
$clock=Get-Content -Raw -LiteralPath (LocalPath 'input/RUN_CLOCK.json')|ConvertFrom-Json
Assert ($binding.activation_id -eq $clock.activation_id) 'Activation mismatch'
Assert ([DateTimeOffset]$binding.T0_utc -eq [DateTimeOffset]$clock.t0_utc) 'T0 mismatch'
Assert ([DateTimeOffset]$binding.HARD_END_utc -eq [DateTimeOffset]$clock.hard_end_utc) 'Hard end mismatch'
Assert ($binding.evidence_level -eq 'AUDIT_FINDING_ONLY' -and $binding.terminal_verdict -eq 'CHECKPOINT') 'Scope grade mismatch'
foreach($t in $binding.exact_targets){$p=LocalPath $t.path;Assert ((Hash $p) -eq $t.sha256 -and (Get-Item -LiteralPath $p).Length -eq $t.bytes) "Target mismatch $($t.path)"}
foreach($t in $receipt.files){$p=Join-Path $auditDir $t.path;Assert ((Hash $p) -eq $t.sha256 -and (Get-Item -LiteralPath $p).Length -eq $t.bytes -and (Get-Item -LiteralPath $p).IsReadOnly) "Frozen artifact changed $($t.path)"}
foreach($t in $binding.previous_immutable_reports){$p=LocalPath $t.path;Assert ((Hash $p) -eq $t.sha256 -and (Get-Item -LiteralPath $p).IsReadOnly) "Old report changed $($t.path)"}
Assert ((Hash (Join-Path $auditDir 'FIRST_REPORT_002.md')) -eq $binding.first_report_sha256) 'First report binding mismatch'
Assert ((Hash (Join-Path $auditDir 'REVIEW_SCOPE_002.md')) -eq $binding.review_scope_sha256) 'Scope binding mismatch'
Assert ((Hash (Join-Path $auditDir $binding.reconstruction_path)) -eq $binding.reconstruction_sha256) 'Reconstruction binding mismatch'
$packageCount=0
foreach($pkg in $ledger.package_inventory){
 Assert ((Hash (LocalPath $pkg.manifest_path)) -eq $pkg.manifest_sha256) "Manifest changed $($pkg.manifest_path)"
 foreach($f in $pkg.files){$p=LocalPath $f.path;Assert ((Hash $p) -eq $f.sha256 -and (Get-Item -LiteralPath $p).Length -eq $f.bytes) "Package bytes changed $($f.path)";$packageCount++}
}
foreach($f in $ledger.full_body_files){
 $p=LocalPath $f.path
 Assert ((Hash $p) -eq $f.sha256 -and (Get-Item -LiteralPath $p).Length -eq $f.bytes) "Read source changed $($f.path)"
 $actualLineCount=[IO.File]::ReadAllLines($p).Length
 Assert ($actualLineCount -eq $f.total_lines) "Line count mismatch $($f.path)"
 $seen=[Collections.Generic.HashSet[int]]::new()
 foreach($r in $f.actual_read_ranges){Assert ($r.Count -eq 2) "Invalid interval $($f.path)";for($i=[int]$r[0];$i -le [int]$r[1];$i++){[void]$seen.Add($i)}}
 Assert ($seen.Count -eq $actualLineCount -and $seen.Contains(1) -and $seen.Contains($actualLineCount)) "Incomplete body coverage $($f.path)"
 if($f.original_ledger){Assert ((Hash (LocalPath $f.original_ledger)) -eq $f.original_ledger_sha256) 'Original own ledger changed'}
}
Assert ($ledger.fresh_full_body_count -eq 22 -and $ledger.reused_full_body_count -eq 21 -and $ledger.full_body_files.Count -eq 43) 'Body counts mismatch'
Assert ($packageCount -eq 74) 'Package count mismatch'
Assert ($ledger.excluded_read_events.Count -eq 3) 'Truncated-event exclusions mismatch'
Assert ((Hash (Join-Path $auditDir 'RESULT.md')) -eq (Hash (Join-Path $auditDir 'RESULT_002.md'))) 'Result alias mismatch'
Assert ((Hash (Join-Path $auditDir 'STATE_DELTA.json')) -eq (Hash (Join-Path $auditDir 'STATE_DELTA_002.json'))) 'State alias mismatch'
$checksumPath=Join-Path $auditDir 'CHECKSUMS.sha256'
$checksumCount=0
if(Test-Path -LiteralPath $checksumPath){
 foreach($line in Get-Content -LiteralPath $checksumPath){
  Assert ($line -match '^([0-9a-f]{64})  (.+)$') 'Malformed checksum line'
  $expected=$Matches[1];$name=$Matches[2]
  $p=LocalPath ('results/R008_R1/FINITE_BASE_AUDIT_002/'+$name)
  Assert ((Hash $p) -eq $expected) "Output checksum mismatch $name"
  $checksumCount++
 }
 Assert ($checksumCount -eq @(Get-ChildItem -LiteralPath $auditDir -File|Where-Object Name -ne 'CHECKSUMS.sha256').Count) 'Unlisted output file'
}elseif($RequireChecksums){throw 'CHECKSUMS.sha256 missing'}
[ordered]@{
 check='ARTIFACT_INTEGRITY_ONLY_NOT_A_MATHEMATICAL_VERIFIER';passed=$true
 exact_targets=3;package_entries=$packageCount;full_body_fresh=22;full_body_reused=21
 read_intervals_complete=$true;truncated_events_excluded=3;old_immutable_reports_unchanged=3
 frozen_current_artifacts_checked=$receipt.files.Count;output_checksums_checked=$checksumCount
 activation_id=$binding.activation_id;now_utc=[DateTimeOffset]::UtcNow.ToString('o')
 hard_end_utc=$binding.HARD_END_utc;round_ended=$false
}|ConvertTo-Json -Depth 5
