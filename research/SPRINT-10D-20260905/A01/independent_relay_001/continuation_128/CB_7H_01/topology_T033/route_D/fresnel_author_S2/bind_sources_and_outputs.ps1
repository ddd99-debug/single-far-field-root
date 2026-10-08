$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$s2Rel = 'results/c018_topology/T033/route_D/fresnel_author_S2'
$s2Dir = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $s2Rel))
$expectedSuffix = 'results\c018_topology\T033\route_D\fresnel_author_S2'
if (-not $s2Dir.EndsWith($expectedSuffix, [System.StringComparison]::OrdinalIgnoreCase)) {
    throw 'Unexpected S2 output directory'
}
if (-not (Test-Path -LiteralPath $s2Dir -PathType Container)) { throw 'Missing S2 directory' }

$sourceSpecs = @(
    @('results/c018_topology/T033/input_binding/TASK.md', 'full', 'fixed physical task; latest S2 prompt controls author scope'),
    @('results/c018_topology/T033/prompt_lineage/ROOT_NEW_INPUT_STEER_002.md', 'full', 'bounded complementary physical mechanism test'),
    @('results/c018_topology/T033/prompt_lineage/ROOT_EARLY_REVIEW_CORRECTION_001.md', 'full', 'separation from existing candidate reviews'),
    @('results/c018_topology/T033/NEW_INPUT_COMPARISON_001.md', 'full', 'Fresnel phase and source-domain comparison; no explicit D2 pathname list present'),
    @('results/c018_topology/T033/prompt_lineage/S2_spawn001_args.json', 'full', 'visible role request and requested model/effort/fork settings'),
    @('results/c018_topology/T033/prompt_lineage/S2_spawn001_return.json', 'full', 'existing dispatch receipt, not backend identity'),
    @('results/c018_topology/T033/route_D/second_author/D2_001_FULL_ARRAY_COERCIVITY.md', 'full', 'source-only fixed forward solver, full sphere spaces, kernel interpolation and remote old-return estimates; axial theorem not imported'),
    @('results/c018_topology/T033/route_D/second_author/D2_002_ACTUAL_SOURCE_AND_WEIGHTED_TEST.md', 'full after dedicated reread', 'full source and exact pair equations; no isolated-charge substitution'),
    @('results/c018_topology/T033/route_D/second_author/D2_003_BOUND_CHECKS_AND_SOURCE_PROFILE.md', 'full', 'source-scope and complete remainder discipline'),
    @('results/c018_topology/T033/route_D/second_author/D2_004_RADIATION_AND_EXACT_PAIR_TRANSFER.md', 'full', 'complete reciprocity and flux proof; no axial radiation bound imported'),
    @('results/c018_topology/T033/route_D/second_author/D2_005_ACTUAL_SOURCE_TRIAL_COUNTERTEST.md', 'partial aggregate output; not a dependency', 'requested during navigation; aggregate tool result truncated'),
    @('results/c018_topology/T033/route_D/second_author/D2_006_NONCOMMUTING_SOURCE_CONTRACTION.md', 'partial aggregate output; not a dependency', 'requested during navigation; aggregate tool result truncated'),
    @('results/c018_topology/T033/route_D/second_author/D2_007_UNIFORM_RADIUS_MODE_SOURCE_SUPPRESSION.md', 'partial aggregate output; not a dependency', 'requested during navigation; no axial radius-mode proof reused')
)
$records = foreach ($spec in $sourceSpecs) {
    $sourcePath = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $spec[0]))
    if (-not $sourcePath.StartsWith($taskRoot + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw 'Source outside current workspace'
    }
    [ordered]@{
        path = $spec[0]
        read_scope = $spec[1]
        use = $spec[2]
        sha256_at_binding = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
        mathematical_authority = 'source content and arguments only; no verdict as premise'
    }
}
$sourceRecord = [ordered]@{
    bound_at_utc = [DateTime]::UtcNow.ToString('o')
    record_type = 'local source read-scope record; not a complete tool transcript'
    all_reads_inside_generation_workspace = $true
    no_current_Q_reports_read = $true
    no_external_search_or_download = $true
    no_claim_of_before_after_hash_verification_for_peer_files = $true
    source_records = @($records)
}
$sourceRecord | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $s2Dir 'SOURCE_READS.json') -Encoding utf8

$ownFiles = @(Get-ChildItem -LiteralPath $s2Dir -File | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object Name)
$hashRecords = foreach ($file in $ownFiles) {
    [pscustomobject]@{name=$file.Name; hash=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$hashRecords | ForEach-Object { $_.hash + '  ' + $_.name } | Set-Content -LiteralPath (Join-Path $s2Dir 'CHECKSUMS.sha256') -Encoding utf8

$mismatches = @()
foreach ($entry in $hashRecords) {
    $readbackHash = (Get-FileHash -LiteralPath (Join-Path $s2Dir $entry.name) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($readbackHash -ne $entry.hash) { $mismatches += $entry.name }
}
if ($mismatches.Count -gt 0) { throw ('Readback mismatch: ' + ($mismatches -join ', ')) }
[ordered]@{
    output_directory=$s2Dir
    files_bound=$hashRecords.Count
    source_records=$records.Count
    local_hash_readback='MATCH'
    checksum_file_sha256=(Get-FileHash -LiteralPath (Join-Path $s2Dir 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()
    remote_readback='NOT_PERFORMED_BY_AUTHOR'
    verification_service='NOT_SUBMITTED'
} | ConvertTo-Json -Depth 4
