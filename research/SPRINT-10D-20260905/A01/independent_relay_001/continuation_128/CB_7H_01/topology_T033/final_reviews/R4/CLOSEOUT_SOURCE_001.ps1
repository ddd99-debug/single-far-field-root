# R4 append-only initial freeze and reproducible hash/read-scope closeout.
$ErrorActionPreference = 'Stop'
$packet = Join-Path (Get-Location) 'results/c018_topology/T033/final_candidate002'
$out = Join-Path (Get-Location) 'results/c018_topology/T033/final_reviews/R4'
function Write-NewUtf8([string]$name, [string]$content) {
    $target = Join-Path $out $name
    $stream = [IO.File]::Open($target, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
    try {
        $bytes = [Text.UTF8Encoding]::new($false).GetBytes($content)
        $stream.Write($bytes, 0, $bytes.Length)
    } finally { $stream.Dispose() }
}
function Hash-File([string]$path) { return (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower() }
$frozen = Get-Content -LiteralPath (Join-Path $packet 'FROZEN_BINDING.json') -Raw | ConvertFrom-Json
$first = Get-Content -LiteralPath (Join-Path $out 'INPUT_HASH_CHECK_001.json') -Raw | ConvertFrom-Json
$sums = @{}
Get-Content -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256') | ForEach-Object {
    if ($_ -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed input checksum entry' }
    if ($sums.ContainsKey($Matches[2])) { throw 'Duplicate input checksum entry' }
    $sums[$Matches[2]] = $Matches[1]
}
if ($frozen.files.Count -ne 15 -or $sums.Count -ne 15) { throw 'Input manifest count changed' }
$expected = @{}
foreach ($f in $frozen.files) {
    $p = Join-Path $packet $f.path
    $actual = Hash-File $p
    if ($actual -ne $f.sha256 -or $actual -ne $sums[$f.path] -or (Get-Item -LiteralPath $p).Length -ne $f.bytes) { throw ('Input mismatch: '+$f.path) }
    $prior = @($first.files | Where-Object { $_.path -eq $f.path })
    if ($prior.Count -ne 1 -or $prior[0].sha256 -ne $actual) { throw ('Input changed after initial check: '+$f.path) }
    $expected[$f.path] = $actual
}
if ((Hash-File (Join-Path $packet 'FROZEN_BINDING.json')) -ne $first.frozen_sha256) { throw 'Frozen binding changed' }
if ((Hash-File (Join-Path $packet 'CHECKSUMS.sha256')) -ne $first.checksums_sha256) { throw 'Input checksum file changed' }
$expected['FROZEN_BINDING.json'] = $first.frozen_sha256
$expected['CHECKSUMS.sha256'] = $first.checksums_sha256

$readChunks = @{
    'FROZEN_BINDING.json' = @(@{from=1;to=90;output='f36eb7 raw complete'})
    'CHECKSUMS.sha256' = @(@{from=1;to=15;output='f36eb7 raw complete'})
    'READ_ORDER_AND_SCOPE.md' = @(@{from=1;to=9;output='06f4ba'})
    'STATEMENT.md' = @(@{from=1;to=46;output='06f4ba'})
    'STATEMENT_SUPPLEMENT_001.md' = @(@{from=1;to=11;output='06f4ba'})
    'DEPENDENCIES.md' = @(@{from=1;to=18;output='06f4ba'})
    'CLAIM_DIFFERENCE.md' = @(@{from=1;to=11;output='06f4ba'})
    'SOURCE_COPY_BINDING.json' = @(@{from=1;to=44;output='06f4ba'})
    'PROOF_S_MOMENT.md' = @(@{from=1;to=366;output='36769d'})
    'PROOF_S_SOURCE_CHAIN.md' = @(@{from=1;to=115;output='36769d'})
    'PROOF_F_SETUP.md' = @(@{from=1;to=87;output='d65cc9'})
    'PROOF_F_MAIN.md' = @(@{from=1;to=240;output='d65cc9'},@{from=241;to=292;output='08decb'})
    'PROOF_F_COST_AND_LOCAL_FIELD.md' = @(@{from=1;to=58;output='08decb'})
    'PROOF_F_RAW_NORMAL_SOURCE.md' = @(@{from=1;to=21;output='08decb'})
    'DEP_FULL_SPHERE_SPACES_AND_FORWARD.md' = @(@{from=1;to=232;output='97406d'})
    'DEP_COMPLETE_FLUX_RECIPROCITY.md' = @(@{from=1;to=204;output='075988'})
    'DEP_C090_C091.md' = @(@{from=1;to=240;output='356481'},@{from=241;to=360;output='6b7648'},@{from=361;to=471;output='2ba980'})
}
$entries = foreach ($file in (Get-ChildItem -LiteralPath $packet -File | Sort-Object Name)) {
    if (!$expected.ContainsKey($file.Name)) { throw ('Unexpected packet file: '+$file.Name) }
    $lineCount = @(Get-Content -LiteralPath $file.FullName).Count
    $chunks = @($readChunks[$file.Name])
    if ($chunks[0].from -ne 1 -or $chunks[-1].to -ne $lineCount) { throw ('Read-range endpoint mismatch: '+$file.Name) }
    for ($i=1; $i -lt $chunks.Count; $i++) {
        if ($chunks[$i].from -ne $chunks[$i-1].to+1) { throw ('Read gap: '+$file.Name) }
    }
    [pscustomobject]@{
        path=$file.Name;sha256=$expected[$file.Name];bytes=$file.Length;lines=$lineCount
        status='FULL';read_ranges=$chunks;partial_ranges=@();unread_ranges=@()
        truncation_observed=$false;semantic_read=$true
    }
}
if (@($entries).Count -ne 17) { throw 'Packet file inventory changed' }
$now = [DateTime]::UtcNow.ToString('o')
$scope = [pscustomobject]@{
    role='R4';object='T033/CB-7H-01 final_candidate002';recorded_utc=$now
    packet_path=$packet;files=$entries
    required_full_chain_complete=$true;truncated_outputs_unrepaired=@()
    out_of_object_unread=@('S4 profile work','alternate S1 contour work','R1/R2/R3 reviews','early Q reviews','M adjudication outside packet','ROOT opinions outside packet','author self-assessment outside packet')
    reconstruction_scope='All declared S1-S3/F1-F2 and source supplement; used forward/trace/flux/reciprocity dependencies rebuilt. Extraneous axial theorems and whole C091 conclusions are not promoted.'
}
Write-NewUtf8 'READ_SCOPE.json' ($scope | ConvertTo-Json -Depth 12)

$role = [pscustomobject]@{
    role='R4';requested_model='gpt-6-astra';reasoning_effort='ultra';fork_context=$false;backend='UNKNOWN'
    descendants=@();owned_async_pending_requests=@();peer_reports_read=@()
    initial_report_written=$true;full_chain_read=$true;first_unsupported_line='NONE'
    initial_report_frozen_utc=$now;fresh='NOT_SUBMITTED';formalization='NOT_FORMALIZED'
    completion_boundary='Prepared closeout is not native completion. R4 completes only by settling synchronous requests and returning normally to the sole scheduler.'
    next_batch=$false;publication_authorized=$false;canonical_state_modified=$false
}
Write-NewUtf8 'ROLE_STATUS.json' ($role | ConvertTo-Json -Depth 8)

$evidence = foreach ($file in (Get-ChildItem -LiteralPath $out -File | Sort-Object Name)) {
    [pscustomobject]@{path=$file.Name;bytes=$file.Length;sha256=(Hash-File $file.FullName)}
}
$binding = [pscustomobject]@{
    role='R4';object='T033/CB-7H-01 final_candidate002';freeze_utc=$now
    packet_path=$packet
    input_frozen_binding_sha256=$first.frozen_sha256
    input_checksums_sha256=$first.checksums_sha256
    all_inputs_unchanged_since_first_hash_check=$true
    inputs=$entries
    initial_report=@{path='INITIAL_REPORT.md';sha256=(Hash-File (Join-Path $out 'INITIAL_REPORT.md'));bytes=(Get-Item -LiteralPath (Join-Path $out 'INITIAL_REPORT.md')).Length}
    evidence=$evidence;peer_exposure_before_freeze=$false
    first_unsupported_line='NONE';reviewer_carrying_repairs=@()
    scope='S1-S3/F1-F2 plus STATEMENT_SUPPLEMENT_001 only'
    fresh='NOT_SUBMITTED';formalization='NOT_FORMALIZED'
    binding_limitation='Hashes identify bytes only. Native audit is not proof-service or formal acceptance. Later changed bytes do not inherit this review.'
}
Write-NewUtf8 'INITIAL_BINDING.json' ($binding | ConvertTo-Json -Depth 14)
$close = [pscustomobject]@{
    utc=$now;input_entries_compared=15;complete_packet_files_read=17;all_inputs_unchanged=$true
    initial_report_sha256=(Hash-File (Join-Path $out 'INITIAL_REPORT.md'))
    initial_binding_sha256=(Hash-File (Join-Path $out 'INITIAL_BINDING.json'))
    exact_algebra_checks=37;substantive_algebra_checks=36;display_identity_checks=1
    first_unsupported_line='NONE';reviewer_carrying_repairs=0;owned_async_pending=0;descendants=0
    fresh='NOT_SUBMITTED';formalization='NOT_FORMALIZED';terminal_verdict='CHECKPOINT'
    native_completion='Only on normal return after synchronous closeout; file presence alone is not completion.'
}
Write-NewUtf8 'CLOSEOUT_OUTPUT_001.json' ($close | ConvertTo-Json -Depth 8)

$sumLines = foreach ($file in (Get-ChildItem -LiteralPath $out -File | Sort-Object Name)) {
    (Hash-File $file.FullName)+'  '+$file.Name
}
Write-NewUtf8 'CHECKSUMS.sha256' (($sumLines -join [Environment]::NewLine)+[Environment]::NewLine)
foreach ($line in (Get-Content -LiteralPath (Join-Path $out 'CHECKSUMS.sha256'))) {
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed R4 output checksum' }
    if ((Hash-File (Join-Path $out $Matches[2])) -ne $Matches[1]) { throw 'R4 output checksum mismatch' }
}
$close | ConvertTo-Json -Depth 8
Write-Output ('R4 output manifest verified: '+$sumLines.Count+' files.')

