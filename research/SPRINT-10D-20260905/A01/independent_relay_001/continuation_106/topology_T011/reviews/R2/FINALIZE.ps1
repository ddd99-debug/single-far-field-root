$ErrorActionPreference = 'Stop'
$expectedWorkspace = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$workspace = (Get-Location).Path
if ($workspace -ne $expectedWorkspace) { throw 'Unexpected working directory' }
$review = Join-Path $workspace 'results/c018_topology/T011/reviews/R2'
$packet = Join-Path $workspace 'results/c018_topology/T011/packet01'
$first = Join-Path $review 'FIRST_REPORT.md'
$expectedFirst = '7ce70970cc9f35643f0cebdd086eebcd86f7776cf4c17347f9e6a29470c67469'
$firstHash = (Get-FileHash -LiteralPath $first -Algorithm SHA256).Hash.ToLowerInvariant()
if ($firstHash -ne $expectedFirst) { throw 'Frozen first report changed' }
$binding = Get-Content -Raw -LiteralPath (Join-Path $packet 'BINDING.json') | ConvertFrom-Json
$inputChecks = @()
foreach ($entry in $binding.files) {
    $path = Join-Path $packet $entry.path
    $item = Get-Item -LiteralPath $path
    $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($hash -ne $entry.sha256 -or $item.Length -ne $entry.bytes) { throw "Input changed: $($entry.path)" }
    $inputChecks += [ordered]@{path=$entry.path; bytes=$item.Length; sha256=$hash; binding_match=$true}
}
$bindingHash = (Get-FileHash -LiteralPath (Join-Path $packet 'BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant()
if ($bindingHash -ne '636b2576b0ebb3f846c8d8aac0555aa4a8d1f7c47ea0619514375c25ad7ec6f3') { throw 'Binding changed' }
$inputChecks += [ordered]@{path='BINDING.json';bytes=(Get-Item -LiteralPath (Join-Path $packet 'BINDING.json')).Length;sha256=$bindingHash;request2_match=$true}
$inputChecks | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $review 'INPUT_HASHES.json') -Encoding utf8
$stamp = [DateTime]::UtcNow.ToString('o')
$closeout = [ordered]@{
    role='R2'
    problem_id='c018_topology/T011'
    packet='packet01'
    utc=$stamp
    mathematical_reconstruction_complete=$true
    first_report_frozen=$true
    first_report_sha256=$firstHash
    first_report_bytes=(Get-Item -LiteralPath $first).Length
    first_report_last_write_utc=(Get-Item -LiteralPath $first).LastWriteTimeUtc.ToString('o')
    part_A='correct; no carrying gap identified'
    part_B='correct; no carrying gap identified'
    input_recheck='all eight packet inputs match prior binding'
    post_report_new_mathematical_exposure='none'
    post_report_mathematical_edits='none'
    exposure_exception='Required BINDING transformation metadata contained removed author status strings; disclosed; not used as evidence.'
    model_requested='gpt-6-astra'
    reasoning_effort_requested='ultra'
    backend='UNKNOWN'
    owned_descendants_opened=0
    owned_descendants_pending=0
    model_requests_sent=0
    model_requests_returned=0
    model_requests_pending=0
    verifier_requests_sent=0
    verifier_requests_returned=0
    verifier_requests_pending=0
    asynchronous_exec_sessions=0
    hidden_global_queues='UNKNOWN'
    request_snapshot_at_entry=[ordered]@{
        shell_requests_returned=12
        shell_exit_zero=11
        shell_exit_nonzero=1
        nonzero_reason='Request10 final optional path query found the then-absent reviewer directory; all input checks succeeded.'
        patch_requests_returned=4
        nested_requests_returned=16
        prior_requests_pending=0
        functions_exec_wrappers_returned=13
        note='Counts are at finalizer entry. This synchronous finalizer invocation and any subsequent readback are not prematurely counted as returned.'
    }
    status='Review report safely written; local checksums being completed by this synchronous finalizer; lead owns context closure.'
}
$closeout | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $review 'CLOSEOUT.json') -Encoding utf8
$event = [ordered]@{utc=$stamp;role='R2';event='first_report_unchanged_and_all_inputs_rechecked';first_report_sha256=$firstHash;owned_role_requests_returned=0;owned_role_requests_pending=0;prior_local_requests_returned=16;prior_local_requests_pending=0;current_request='synchronous local finalizer, excluded from prior-returned count';peer_or_service_exposure='none'}
Add-Content -LiteralPath (Join-Path $review 'RECONSTRUCTION_LOG.jsonl') -Value ($event | ConvertTo-Json -Compress -Depth 4) -Encoding utf8
$names = @('FIRST_REPORT.md','REQUEST_AND_COMPUTATION_ACCOUNT.md','RECONSTRUCTION_LOG.jsonl','FINALIZE.ps1','INPUT_HASHES.json','CLOSEOUT.json')
$checksumLines = foreach ($name in $names) {
    $digest = (Get-FileHash -LiteralPath (Join-Path $review $name) -Algorithm SHA256).Hash.ToLowerInvariant()
    "$digest  $name"
}
$checksumLines | Set-Content -LiteralPath (Join-Path $review 'CHECKSUMS.sha256') -Encoding utf8
foreach ($line in Get-Content -LiteralPath (Join-Path $review 'CHECKSUMS.sha256')) {
    $parts = $line -split '  ',2
    $actual = (Get-FileHash -LiteralPath (Join-Path $review $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw "Output checksum mismatch: $($parts[1])" }
}
[ordered]@{utc=[DateTime]::UtcNow.ToString('o');first_report_unchanged=$true;all_inputs_unchanged=$true;output_checksums_verified=$names.Count;owned_pending_roles=0;asynchronous_sessions=0;status='local_finalizer_completed'} | ConvertTo-Json
