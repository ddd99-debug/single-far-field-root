$ErrorActionPreference = 'Stop'
$workspace = (Resolve-Path -LiteralPath '.').Path
$refdir = Join-Path $workspace 'data/c142.refs'
$bindings = Get-Content -LiteralPath (Join-Path $refdir 'SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$measurements = foreach ($item in $bindings.sources) {
    $sourcePath = Join-Path $refdir $item.local_name
    $resolved = (Resolve-Path -LiteralPath $sourcePath).Path
    if (-not $resolved.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Source path escaped the workspace.'
    }
    $raw = [IO.File]::ReadAllBytes($resolved)
    $sha256 = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
    $prefix = [Text.Encoding]::UTF8.GetBytes(('blob ' + $raw.Length + [char]0))
    $blobBytes = New-Object byte[] ($prefix.Length + $raw.Length)
    [Array]::Copy($prefix, 0, $blobBytes, 0, $prefix.Length)
    [Array]::Copy($raw, 0, $blobBytes, $prefix.Length, $raw.Length)
    $sha1Engine = [Security.Cryptography.SHA1]::Create()
    try { $blob = [BitConverter]::ToString($sha1Engine.ComputeHash($blobBytes)).Replace('-', '').ToLowerInvariant() }
    finally { $sha1Engine.Dispose() }
    $sha1Matches = if ($item.git_blob_sha1) { $blob -eq $item.git_blob_sha1 } else { $null }
    [pscustomobject]@{
        local_path = 'data/c142.refs/' + $item.local_name
        fixed_ref = $item.ref
        fixed_remote_path = $item.path
        bytes = $raw.Length
        sha256 = $sha256
        git_blob_sha1 = $blob
        bytes_match = $raw.Length -eq $item.bytes
        sha256_match = $sha256 -eq $item.sha256
        declared_git_blob_match = $sha1Matches
    }
}
$inputNames = @('TASK.md','UPGRADE_10H.md','MATH_NOTE.md','SOURCES.md','START_AUTHORIZATION.md','CHECKSUMS.sha256','INPUT_IDENTITY_CHECK.json','RUN_CONTRACT.json','SOURCE_BINDINGS.json','COORDINATOR_GREEN_KERNEL_001.md')
$inputs = foreach ($name in $inputNames) {
    $path = Join-Path $refdir $name
    [pscustomobject]@{ local_path = 'data/c142.refs/' + $name; bytes = (Get-Item -LiteralPath $path).Length; sha256 = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() }
}
$problem = Join-Path $workspace 'data/c142.md'
$inputs += [pscustomobject]@{local_path='data/c142.md';bytes=(Get-Item -LiteralPath $problem).Length;sha256=(Get-FileHash -LiteralPath $problem -Algorithm SHA256).Hash.ToLowerInvariant()}
$oldChecksums = foreach ($line in Get-Content -LiteralPath (Join-Path $refdir 'CHECKSUMS.sha256')) {
    if ($line -match '^([0-9a-fA-F]{64})\s+\*?(.+)$') {
        $expected = $Matches[1].ToLowerInvariant()
        $name = $Matches[2].Trim()
        $p = (Resolve-Path -LiteralPath (Join-Path $refdir $name)).Path
        if (-not $p.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Checksum path escaped the workspace.' }
        $actual = (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
        [pscustomobject]@{file=$name;expected_sha256=$expected;actual_sha256=$actual;match=$actual -eq $expected}
    }
}
$failed = @($measurements | Where-Object { -not $_.bytes_match -or -not $_.sha256_match -or $_.declared_git_blob_match -eq $false })
$badInput = @($oldChecksums | Where-Object { -not $_.match })
$report = [ordered]@{
    activation = 'C142_20261015T170717Z'
    checked_at_utc = [DateTime]::UtcNow.ToString('o')
    method = 'Local byte identity against staged immutable declarations; no fresh remote authentication claimed'
    all_declared_sources_match = ($failed.Count -eq 0)
    original_task_checksums_match = ($badInput.Count -eq 0)
    source_count = @($measurements).Count
    sources = @($measurements)
    inputs = @($inputs)
    original_task_checksums = @($oldChecksums)
}
$out = Join-Path $workspace 'results/c142/SOURCE_CHECK.json'
[IO.File]::WriteAllText($out, ($report | ConvertTo-Json -Depth 10), (New-Object Text.UTF8Encoding $false))
$summary = 'Declared sources checked: ' + @($measurements).Count + '; mismatches: ' + $failed.Count + '; original checksum mismatches: ' + $badInput.Count
[IO.File]::WriteAllText((Join-Path $workspace 'results/c142/source_check.log'), $summary + [Environment]::NewLine, (New-Object Text.UTF8Encoding $false))
$summary
if ($failed.Count -or $badInput.Count) { throw 'Source identity mismatch; see SOURCE_CHECK.json.' }
