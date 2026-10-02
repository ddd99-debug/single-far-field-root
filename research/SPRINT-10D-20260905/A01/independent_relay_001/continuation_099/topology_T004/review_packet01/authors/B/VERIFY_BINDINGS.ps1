param([switch]$SkipAuthorChecksums)
$ErrorActionPreference = 'Stop'
$taskRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../../../../'))
$authorRoot = [IO.Path]::GetFullPath($PSScriptRoot)
$rootPrefix = $taskRoot.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
function Resolve-TaskPath([string]$relative) {
    if ([IO.Path]::IsPathRooted($relative)) { throw "Expected relative path: $relative" }
    $resolved = [IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
    if (-not $resolved.StartsWith($rootPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $relative" }
    return $resolved
}
$readRows = @(Get-Content -LiteralPath (Join-Path $authorRoot 'READ_MANIFEST.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
$readCount = 0
foreach ($row in $readRows) {
    $resolved = Resolve-TaskPath $row.path
    $observedHash = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($observedHash -ne $row.sha256 -or (Get-Item -LiteralPath $resolved).Length -ne $row.bytes) { throw "Read binding mismatch: $($row.path) [$($row.kind)]" }
    $readCount++
}
$boundSources = @(
    @{ manifest='INPUT_INCREMENT_C099_001_MATH004.json'; path='inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/MASTER_DERIVATION.md' },
    @{ manifest='INPUT_INCREMENT_C099_001_MATH004.json'; path='inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PREN2_MEMBERSHIP_AUDIT.md' },
    @{ manifest='INPUT_INCREMENT_C099_003_OPTICAL.json'; path='inputs/c099/continuation_089/root_checks/USER_ATTACHMENT.md' }
)
foreach ($entry in $boundSources) {
    $manifest = Get-Content -LiteralPath (Resolve-TaskPath $entry.manifest) -Raw | ConvertFrom-Json
    $matches = @($manifest.files | Where-Object { $_.native_path -eq $entry.path })
    if ($matches.Count -ne 1) { throw "Manifest entry is not unique: $($entry.path)" }
    $resolved = Resolve-TaskPath $entry.path
    if ((Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant() -ne $matches[0].sha256 -or (Get-Item -LiteralPath $resolved).Length -ne $matches[0].bytes) { throw "Staged input mismatch: $($entry.path)" }
}
$artifactCount = 0
if (-not $SkipAuthorChecksums) {
    $listedPaths = @()
    foreach ($line in Get-Content -LiteralPath (Join-Path $authorRoot 'CHECKSUMS.sha256')) {
        if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed checksum line' }
        $expected = $Matches[1]
        $relative = $Matches[2]
        $resolved = Resolve-TaskPath $relative
        $authorPrefix = $authorRoot.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
        if (-not $resolved.StartsWith($authorPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw "Artifact outside B: $relative" }
        if ((Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) { throw "Author artifact mismatch: $relative" }
        $listedPaths += $resolved
        $artifactCount++
    }
    $actualPaths = @(Get-ChildItem -LiteralPath $authorRoot -File -Recurse | Where-Object { $_.FullName -ne (Join-Path $authorRoot 'CHECKSUMS.sha256') } | ForEach-Object { $_.FullName })
    if ($listedPaths.Count -ne $actualPaths.Count -or @(Compare-Object -ReferenceObject $actualPaths -DifferenceObject $listedPaths).Count -ne 0) { throw 'Author checksum manifest does not cover exactly the current B artifacts' }
}
[ordered]@{
    status='PASS'; observed_utc=[DateTime]::UtcNow.ToString('o');
    read_bindings=$readCount; root_increment_bindings=$boundSources.Count;
    author_artifacts=$artifactCount; author_checksums_skipped=[bool]$SkipAuthorChecksums;
    scope='byte integrity and staged provenance only; not mathematical verification'
} | ConvertTo-Json
