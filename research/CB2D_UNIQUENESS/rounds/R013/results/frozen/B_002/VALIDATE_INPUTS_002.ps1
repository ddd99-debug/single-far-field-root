$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$taskOutput = Join-Path $taskRoot 'results/R013_B'
$taskUtf8 = New-Object System.Text.UTF8Encoding($false)

function Read-TaskIdentity([string]$relativePath) {
    $resolvedPath = (Resolve-Path -LiteralPath $relativePath).Path
    if (-not $resolvedPath.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Input escapes the authorized workspace: $relativePath"
    }
    $item = Get-Item -LiteralPath $resolvedPath
    [ordered]@{
        path = $relativePath
        bytes = $item.Length
        sha256 = (Get-FileHash -LiteralPath $resolvedPath -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}

$oldManifest = Get-Content -LiteralPath 'results/R013_B/FROZEN_MANIFEST_001.json' -Raw | ConvertFrom-Json
$oldChecks = @(
    foreach ($entry in $oldManifest.files) {
        $identity = Read-TaskIdentity $entry.path
        [ordered]@{
            path = $entry.path
            expected_sha256 = $entry.sha256
            actual_sha256 = $identity.sha256
            hash_matches = ($entry.sha256 -eq $identity.sha256)
            bytes_match = ($entry.bytes -eq $identity.bytes)
        }
    }
)
$oldChecksumChecks = @(
    foreach ($line in (Get-Content -LiteralPath 'results/R013_B/CHECKSUMS_001.sha256')) {
        if ([string]::IsNullOrWhiteSpace($line)) { continue }
        $parts = $line -split '  ', 2
        $identity = Read-TaskIdentity $parts[1]
        [ordered]@{
            path = $parts[1]
            expected_sha256 = $parts[0]
            actual_sha256 = $identity.sha256
            matches = ($parts[0] -eq $identity.sha256)
        }
    }
)
$oldChecksumIdentity = Read-TaskIdentity 'results/R013_B/CHECKSUMS_001.sha256'
$oldChecksumOriginal = '8d70b2fbd535ea80597e3b8f5297df4c36cbec65e62166ff4d1c6b36ca487f86'

$crossChecks = @(
    foreach ($role in @('A_001','MAIN_001','C_001','B_001')) {
        $manifestPath = "input/inbox/$role/FROZEN_MANIFEST.json"
        $manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
        foreach ($entry in $manifest.files) {
            $identity = Read-TaskIdentity "input/inbox/$role/$($entry.path)"
            [ordered]@{
                role = $role
                path = $identity.path
                expected_sha256 = $entry.sha256
                actual_sha256 = $identity.sha256
                matches = ($entry.sha256 -eq $identity.sha256 -and $entry.bytes -eq $identity.bytes)
                hashing_is_not_proof_reading = $true
            }
        }
    }
)
$oldInputChecks = @(
    foreach ($entry in (Get-Content -LiteralPath 'results/R013_B/INPUT_READ_HASHES_001.json' -Raw | ConvertFrom-Json)) {
        $identity = Read-TaskIdentity $entry.path
        [ordered]@{
            path = $entry.path
            expected_sha256 = $entry.sha256
            actual_sha256 = $identity.sha256
            matches = ($entry.sha256 -eq $identity.sha256 -and $entry.bytes -eq $identity.bytes)
            reading_scope = 'Full read in B001; identity reuse in B002 unless the B002 ledger records a reread'
        }
    }
)
$newReadPaths = @(
    'input/inbox/A_001/PERSONAL_DERIVATION_001.md',
    'input/inbox/MAIN_001/PERSONAL_DERIVATION_001.md',
    'input/inbox/C_001/THEOREM_INSTANTIATION_AND_CHALLENGE_001.md',
    'input/inbox/C_001/FIRST_REPORT_001.md',
    'input/inbox/A_001/FROZEN_MANIFEST.json',
    'input/inbox/MAIN_001/FROZEN_MANIFEST.json',
    'input/inbox/C_001/FROZEN_MANIFEST.json',
    'input/coordinator/COORDINATOR_SHAPE_PATH_PROBE_002.md',
    'input/coordinator/COORDINATOR_CROSS_CONNECTION_003.md',
    'input/coordinator/COORDINATOR_FINITE_FIBER_PROBE_004.md',
    'input/targeted_history/R012/results/frozen/A_001/PERSONAL_DERIVATION_001.md',
    'input/targeted_history/R012/results/frozen/B_002/PERSONAL_DERIVATION_002.md',
    'input/targeted_history/R012/results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md'
)
$newReadIdentities = @($newReadPaths | ForEach-Object { Read-TaskIdentity $_ })

$failures = @($oldChecks | Where-Object { -not $_.hash_matches -or -not $_.bytes_match }).Count +
    @($oldChecksumChecks | Where-Object { -not $_.matches }).Count +
    @($crossChecks | Where-Object { -not $_.matches }).Count +
    @($oldInputChecks | Where-Object { -not $_.matches }).Count
if ($oldChecksumIdentity.sha256 -ne $oldChecksumOriginal) { $failures++ }

$record = [ordered]@{
    checked_utc = [DateTimeOffset]::UtcNow.ToString('o')
    validation_scope = 'Byte identity only; not mathematical verification or proof-reading certification'
    old_B001_payload_checks = $oldChecks
    old_B001_checksum_entries = $oldChecksumChecks
    old_checksum_file_sha256 = $oldChecksumIdentity.sha256
    old_checksum_file_matches_original = ($oldChecksumIdentity.sha256 -eq $oldChecksumOriginal)
    supplied_cross_input_manifests = $crossChecks
    inherited_full_read_input_identities = $oldInputChecks
    new_full_read_identities = $newReadIdentities
    mismatch_count = $failures
}
[IO.File]::WriteAllText((Join-Path $taskOutput 'INPUT_IDENTITY_CHECK_002.json'), ($record | ConvertTo-Json -Depth 10) + [Environment]::NewLine, $taskUtf8)
[IO.File]::WriteAllText((Join-Path $taskOutput 'INPUT_READ_HASHES_002.json'), ($newReadIdentities | ConvertTo-Json -Depth 5) + [Environment]::NewLine, $taskUtf8)

[ordered]@{
    mismatch_count = $failures
    B001_payload_count = $oldChecks.Count
    B001_checksum_entries = $oldChecksumChecks.Count
    supplied_cross_input_file_count = $crossChecks.Count
    inherited_input_count = $oldInputChecks.Count
    new_full_read_identity_count = $newReadIdentities.Count
} | ConvertTo-Json
if ($failures -ne 0) { throw 'At least one byte identity check failed; inspect INPUT_IDENTITY_CHECK_002.json.' }
