$ErrorActionPreference='Stop'
$stageRelative='results/cb2d/CB2D-R001-20261016/R003'
$stageAbsolute=[IO.Path]::GetFullPath((Join-Path (Get-Location).Path $stageRelative))
$firstFreeze=Get-Content -LiteralPath (Join-Path $stageAbsolute 'FIRST_REPORT_FREEZE.json') -Raw | ConvertFrom-Json
$firstHash=(Get-FileHash -LiteralPath (Join-Path $stageAbsolute 'FIRST_REPORT.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if($firstHash -ne $firstFreeze.sha256){throw 'Immutable FIRST_REPORT changed'}
$targets=Get-Content -LiteralPath (Join-Path $stageAbsolute 'TARGET_HASHES.json') -Raw | ConvertFrom-Json
$targetChecks=foreach($t in $targets.targets){
    $actual=(Get-FileHash -LiteralPath $t.path -Algorithm SHA256).Hash.ToLowerInvariant()
    [ordered]@{path=$t.path;expected=$t.sha256;actual=$actual;match=($actual -eq $t.sha256)}
}
if(@($targetChecks | Where-Object {-not $_.match}).Count){throw 'Target changed after read'}
$oldChecks=Get-Content -LiteralPath (Join-Path $stageAbsolute 'INPUT_AND_PRESERVATION_CHECK.json') -Raw | ConvertFrom-Json
foreach($t in $oldChecks.prior_results_preservation){
    if((Get-FileHash -LiteralPath $t.path -Algorithm SHA256).Hash.ToLowerInvariant() -ne $t.expected_sha256){throw 'Prior result changed'}
}
$freeze=[ordered]@{
    at_utc=[DateTime]::UtcNow.ToString('o');stage='R017_R003';terminal_verdict='CHECKPOINT';
    activation_id='CB2D-R017-20261021T073820Z-74452e8e';T0_utc='2026-10-21T07:38:20Z';hard_end_utc='2026-10-21T13:38:20Z';stage_due_utc='2026-10-21T10:00:00Z';clock_reset=$false;
    first_report_sha256=$firstHash;first_report_frozen_utc=$firstFreeze.at_utc;first_report_unchanged=$true;
    feedback_received_before_first_report=$false;new_author_feedback_received_in_stage=$false;
    target_checks=@($targetChecks);prior_result_entries_rechecked=$oldChecks.prior_result_file_count;prior_result_entries_unchanged=$true;
    packet_file_count_checked=$oldChecks.packet_file_count;packet_files_matched=$oldChecks.packet_all_match;
    new_author_material='AUTHOR_ADDENDUM.md; not independently accepted';numerical_execution='NONE';administrative_hashing='EXECUTED';
    round_closed=$false;control_or_goal_action=$false;whole_problem_acceptance=$false
}
$freeze | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $stageAbsolute 'STAGE_FREEZE.json') -Encoding utf8
$records=foreach($f in Get-ChildItem -LiteralPath $stageAbsolute -File -Recurse | Sort-Object FullName){
    if($f.Name -in @('MANIFEST.json','CHECKSUMS.sha256')){continue}
    $relative=[IO.Path]::GetRelativePath($stageAbsolute,$f.FullName).Replace('\','/')
    [ordered]@{path=$relative;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant();bytes=$f.Length}
}
$manifest=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');stage='R017_R003';terminal_verdict='CHECKPOINT';files=@($records);excluded_self_and_checksum=@('MANIFEST.json','CHECKSUMS.sha256');hashes_are_byte_evidence_only=$true;first_report_sha256=$firstHash}
$manifest | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $stageAbsolute 'MANIFEST.json') -Encoding utf8
$checksumLines=foreach($f in Get-ChildItem -LiteralPath $stageAbsolute -File -Recurse | Sort-Object FullName){
    if($f.Name -eq 'CHECKSUMS.sha256'){continue}
    $relative=[IO.Path]::GetRelativePath($stageAbsolute,$f.FullName).Replace('\','/')
    (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$relative
}
$checksumLines | Set-Content -LiteralPath (Join-Path $stageAbsolute 'CHECKSUMS.sha256') -Encoding utf8
$verified=0
foreach($line in Get-Content -LiteralPath (Join-Path $stageAbsolute 'CHECKSUMS.sha256')){
    if($line -notmatch '^([a-fA-F0-9]{64})\s{2}(.+)$'){throw 'Malformed generated checksum'}
    $expected=$Matches[1].ToLowerInvariant();$name=$Matches[2]
    if((Get-FileHash -LiteralPath (Join-Path $stageAbsolute $name) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected){throw 'Generated checksum verification failed'}
    $verified++
}
[ordered]@{freeze_utc=$freeze.at_utc;first_report_unchanged=$true;target_count=@($targetChecks).Count;targets_unchanged=$true;old_results_unchanged=$true;manifest_files=@($records).Count;checksum_entries_verified=$verified;terminal_verdict='CHECKPOINT';round_closed=$false} | ConvertTo-Json -Depth 4
