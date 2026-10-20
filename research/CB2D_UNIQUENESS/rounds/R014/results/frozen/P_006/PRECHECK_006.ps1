$ErrorActionPreference = 'Stop'
$p006Root = (Get-Location).Path
$p006Out = Join-Path $p006Root 'results/R014_P'
$p006Binding = Get-Content -LiteralPath (Join-Path $p006Out 'REPLAY_BINDING_005.json') -Raw | ConvertFrom-Json
$p006Copies = @()
foreach ($p006Item in $p006Binding.records) {
    $p006CopyPath = Join-Path $p006Root $p006Item.copy
    $p006SourcePath = Join-Path $p006Root $p006Item.source
    $p006CopyHash = (Get-FileHash -LiteralPath $p006CopyPath -Algorithm SHA256).Hash.ToLowerInvariant()
    $p006SourceHash = (Get-FileHash -LiteralPath $p006SourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($p006CopyHash -ne $p006Item.sha256 -or $p006SourceHash -ne $p006Item.sha256) {
        throw "Bound input mismatch: $($p006Item.copy)"
    }
    $p006Copies += [ordered]@{
        copy = $p006Item.copy
        source = $p006Item.source
        expected_sha256 = $p006Item.sha256
        copy_sha256 = $p006CopyHash
        source_sha256 = $p006SourceHash
        unchanged = $true
    }
}
$p006Outputs = @()
foreach ($p006Rel in @(
    'results/R014_P/replay_005/C_003/interval_certificate_003.json',
    'results/R014_P/replay_005/C_004/range_certificate_004.json'
)) {
    $p006Path = Join-Path $p006Root $p006Rel
    $p006Exists = Test-Path -LiteralPath $p006Path
    $p006Hash = $null
    if ($p006Exists) {
        $p006Hash = (Get-FileHash -LiteralPath $p006Path -Algorithm SHA256).Hash.ToLowerInvariant()
    }
    $p006Outputs += [ordered]@{path=$p006Rel; exists=$p006Exists; sha256=$p006Hash}
}
$p006Old = @()
foreach ($p006Stage in @('001','002','003','004','005')) {
    $p006Manifest = Join-Path $p006Out "CHECKSUMS_$p006Stage.sha256"
    $p006ManifestHash = (Get-FileHash -LiteralPath $p006Manifest -Algorithm SHA256).Hash.ToLowerInvariant()
    foreach ($p006Line in Get-Content -LiteralPath $p006Manifest) {
        if ([string]::IsNullOrWhiteSpace($p006Line)) { continue }
        if ($p006Line -notmatch '^([0-9a-f]{64})\s+(.+)$') { throw 'Malformed checksum line' }
        $p006Expected = $Matches[1]
        $p006File = $Matches[2].Trim()
        $p006OldPath = [IO.Path]::GetFullPath((Join-Path $p006Out $p006File))
        if (-not $p006OldPath.StartsWith($p006Out + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
            throw 'Path outside own results'
        }
        $p006Actual = (Get-FileHash -LiteralPath $p006OldPath -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($p006Actual -ne $p006Expected) { throw "Old file changed: $p006File" }
        $p006Old += [ordered]@{stage=$p006Stage; file=$p006File; sha256=$p006Actual; manifest_sha256=$p006ManifestHash; unchanged=$true}
    }
}
$p006Receipt = [ordered]@{
    checked_utc = [DateTime]::UtcNow.ToString('o')
    stage = 'P006'
    activation_id = 'CB2D-R014-20261020T150352Z-e3558c10'
    hard_end_utc = '2026-10-20T21:03:52Z'
    original_wrapper_failure_cause = 'UNKNOWN'
    automatic_approval_rejection_in_public_records = $false
    exact_inputs = $p006Copies
    target_outputs_before_execution = $p006Outputs
    preserved_old_manifest_entries = $p006Old
    all_bound_inputs_unchanged = $true
    both_target_outputs_absent = (@($p006Outputs | Where-Object { $_.exists }).Count -eq 0)
    prior_content_count = $p006Old.Count
}
$p006Json = $p006Receipt | ConvertTo-Json -Depth 12
$p006Destination = Join-Path $p006Out 'PRECHECK_006.json'
$p006Stream = [IO.File]::Open($p006Destination, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
try {
    $p006Bytes = [Text.UTF8Encoding]::new($false).GetBytes($p006Json + "`n")
    $p006Stream.Write($p006Bytes,0,$p006Bytes.Length)
} finally {
    $p006Stream.Dispose()
}
Write-Output ([ordered]@{
    checked_utc=$p006Receipt.checked_utc
    bound_inputs=$p006Copies.Count
    prior_entries_preserved=$p006Old.Count
    both_outputs_absent=$p006Receipt.both_target_outputs_absent
} | ConvertTo-Json -Compress)
if (-not $p006Receipt.both_target_outputs_absent) { throw 'Output already exists; provenance review required before execution' }
