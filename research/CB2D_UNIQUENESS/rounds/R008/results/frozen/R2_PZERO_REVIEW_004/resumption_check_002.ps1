$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$base=Join-Path $root 'results/R008_R2'
function Hash([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
function WriteNewJson([string]$name,$obj) {
 $utf8=New-Object System.Text.UTF8Encoding($false)
 $bytes=$utf8.GetBytes(($obj | ConvertTo-Json -Depth 20))
 $stream=[IO.File]::Open((Join-Path $base $name),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
 try { $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
$binding=Get-Content -LiteralPath (Join-Path $base 'BINDING_001.json') -Raw | ConvertFrom-Json
$ledger=Get-Content -LiteralPath (Join-Path $base 'READ_LEDGER_001.json') -Raw | ConvertFrom-Json
$oldFiles=@(Get-ChildItem -LiteralPath $base -Recurse -File | Where-Object { $_.Name -notmatch '002' } | Sort-Object FullName | ForEach-Object {
 [ordered]@{path=$_.FullName.Substring($base.Length+1).Replace('\','/');bytes=$_.Length;sha256=Hash $_.FullName;readonly=$_.IsReadOnly;last_write_utc=$_.LastWriteTimeUtc.ToString('o')}
})
$frozenChecks=@(
 @{path='FIRST_REPORT_001.md';expected=$binding.first_report_sha256},
 @{path='REVIEW_SCOPE_001.md';expected=$binding.review_scope_sha256},
 @{path='READ_LEDGER_001.json';expected=$binding.read_ledger_sha256},
 @{path='BINDING_001.json';expected='66303bd8d7fe0d202ed1c7f0d58c0c3162349ff9378325ddf348c6312a84cab0'}
) | ForEach-Object {
 $item=Get-Item -LiteralPath (Join-Path $base $_.path)
 $actual=Hash $item.FullName
 [ordered]@{path=$_.path;sha256=$actual;expected_sha256=$_.expected;match=($actual -eq $_.expected);readonly=$item.IsReadOnly}
}
$sourceChecks=@($ledger.sources | ForEach-Object {
 $p=Join-Path $root $_.path
 $h=Hash $p
 $set=New-Object 'System.Collections.Generic.HashSet[int]'
 foreach($r in $_.actual_displayed_ranges){ for($i=$r.from;$i -le $r.to;$i++){ [void]$set.Add($i) } }
 [ordered]@{path=$_.path;sha256=$h;hash_match=($h -eq $_.sha256);full_range_verified=($set.Count -eq $_.total_lines);full_original_read_claim_preserved=$_.union_full_read}
})
$ret=Get-Content -LiteralPath (Join-Path $base 'native_returns/MEMORY_FINAL_REPORT_001.json') -Raw | ConvertFrom-Json
$native=$ret.content[0].text | ConvertFrom-Json
$query=Get-Content -LiteralPath (Join-Path $base 'native_returns/MEMORY_QUERY_002.json') -Raw | ConvertFrom-Json
$found=$query.structuredContent.results_by_channel.verification_reports.results
$exact=@($found | Where-Object {$_.item.record.report_id -eq 'R008_R2_FIRST_REPORT_001'})
$readback=[IO.File]::ReadAllText((Join-Path $base 'FIRST_REPORT_001.md'))
$nativeChecks=[ordered]@{
 original_response_status=$native.status
 original_append_utc=([DateTimeOffset]$native.entry.timestamp_utc).ToUniversalTime().ToString('o')
 original_report_hash_matches=($native.entry.record.report_sha256 -eq $binding.first_report_sha256)
 original_response_contains_full_report=($native.entry.record.full_report_readback.TrimEnd() -ceq $readback.TrimEnd())
 actual_query_count=$exact.Count
 actual_native_record_full_report_matches=($exact.Count -eq 1 -and $exact[0].item.record.full_report_readback.TrimEnd() -ceq $readback.TrimEnd())
 query_file='native_returns/MEMORY_QUERY_002.json'
}
$appendChecks=@(Get-ChildItem -LiteralPath (Join-Path $base 'native_returns') -Filter 'MEMORY_*_001.json' -File | Where-Object {$_.Name -notmatch 'INIT|QUERY'} | ForEach-Object {
 $return=Get-Content -LiteralPath $_.FullName -Raw | ConvertFrom-Json
 $record=$return.content[0].text | ConvertFrom-Json
 $path=[IO.Path]::GetFullPath($record.path)
 if(-not $path.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Memory path outside cwd'}
 $wanted=$record.entry | ConvertTo-Json -Depth 50 -Compress
 $matches=0
 foreach($line in [IO.File]::ReadLines($path)) {
   $candidate=$line | ConvertFrom-Json
   if(($candidate | ConvertTo-Json -Depth 50 -Compress) -ceq $wanted){$matches++}
 }
 [ordered]@{response_file=$_.Name;status=$record.status;channel=$record.channel;matching_actual_entries=$matches;match=($record.status -eq 'ok' -and $matches -eq 1)}
})
$read2=@(
 @{path='input/RESUMPTION_AUTHORIZATION_001.md';ranges=@(@{from=1;to=5});use='New control authorization fully read; no clock reset'},
 @{path='input/NEXT_TASK.md';ranges=@(@{from=1;to=69});use='Full original task reread; current user limits this continuation to audit delivery'},
 @{path='input/PROJECT_BINDING.json';ranges=@(@{from=1;to=13});use='Full unchanged activation binding reread'},
 @{path='input/RUN_CLOCK.json';ranges=@(@{from=1;to=12});use='Full unchanged clock reread'},
 @{path=$binding.frozen_target;ranges=@(@{from=1;to=37},@{from=85;to=99},@{from=125;to=133},@{from=190;to=229});use='Only citation/scope readback in this continuation; original full read remains in ledger001'}
) | ForEach-Object {
 $p=Join-Path $root $_.path
 [ordered]@{path=$_.path;sha256=Hash $p;total_lines=[IO.File]::ReadAllLines($p).Length;actual_read_ranges=$_.ranges;use=$_.use}
}
$report=[ordered]@{
 check_utc=[DateTime]::UtcNow.ToString('o')
 kind='Administrative delivery verification, not new mathematical review or verifier verdict'
 original_freeze_utc=$binding.frozen_utc
 checksum_existed_at_resumption_check=(Test-Path -LiteralPath (Join-Path $base 'CHECKSUMS.sha256'))
 original_outputs_snapshot=$oldFiles
 frozen_checks=$frozenChecks
 source_checks=$sourceChecks
 native_final_report_checks=$nativeChecks
 actual_append_entry_checks=$appendChecks
 source_count=$sourceChecks.Count
 all_checks_pass=( @($frozenChecks | Where-Object {-not $_.match -or -not $_.readonly}).Count -eq 0 -and @($sourceChecks | Where-Object {-not $_.hash_match -or -not $_.full_range_verified}).Count -eq 0 -and $nativeChecks.actual_native_record_full_report_matches -and @($appendChecks | Where-Object {-not $_.match}).Count -eq 0 )
}
WriteNewJson 'RESUMPTION_CHECK_002.json' $report
WriteNewJson 'READ_LEDGER_002.json' ([ordered]@{role='R2';scope='Administrative continuation only; supplements but never replaces ledger001';recorded_utc=[DateTime]::UtcNow.ToString('o');reads=$read2;own_artifacts_checked='See RESUMPTION_CHECK_002.json; source hashes checked without claiming full rereads';new_author_or_other_reviewer_read=$false})
if(-not $report.all_checks_pass){throw 'Resumption check did not pass; inspect new report'}
[ordered]@{check_utc=$report.check_utc;frozen_files=$frozenChecks.Count;unchanged_full_read_sources=$sourceChecks.Count;matched_native_appends=$appendChecks.Count;checksums_previously_present=$report.checksum_existed_at_resumption_check;all_checks_pass=$report.all_checks_pass} | ConvertTo-Json
