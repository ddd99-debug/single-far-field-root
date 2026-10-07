$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$authorRelative = 'results/c018_topology/T006/authors/A'
$authorAbsolute = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $authorRelative))
$binding = Get-Content -Raw -LiteralPath 'inputs/c101/C095_v003/DEPENDENCY_BINDING.json' | ConvertFrom-Json
$checks = foreach ($entry in $binding.files) {
    $sourceAbsolute = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $entry.staged_path))
    if (-not $sourceAbsolute.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Input path outside workspace' }
    $actualHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $sourceAbsolute).Hash.ToLowerInvariant()
    $actualBytes = (Get-Item -LiteralPath $sourceAbsolute).Length
    [ordered]@{path=$entry.staged_path; expected_sha256=$entry.sha256; actual_sha256=$actualHash; expected_bytes=$entry.bytes; actual_bytes=$actualBytes; matches=($actualHash -eq $entry.sha256 -and $actualBytes -eq $entry.bytes); inspection='BYTE_BINDING_ONLY_UNLESS_LISTED_IN_READ_SCOPE'}
}
$report = [ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o'); baseline=$binding.files[0].source_commit; historical_commit=$binding.files[0].historical_source_commit; count=@($checks).Count; all_match=(@($checks | Where-Object {-not $_.matches}).Count -eq 0); no_replay=$true; no_git_network_verification=$true; checks=@($checks)}
$report | ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $authorAbsolute 'evidence/C095_BINDING_CHECK.json')
$readScope = Get-Content -Raw -LiteralPath (Join-Path $authorAbsolute 'evidence/READ_SCOPE.json') | ConvertFrom-Json
$readHashes = foreach ($entry in $readScope.files) {
    $sourceAbsolute = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $entry.path))
    if (-not $sourceAbsolute.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read path outside workspace' }
    [ordered]@{path=$entry.path; scope=$entry.scope; sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $sourceAbsolute).Hash.ToLowerInvariant(); bytes=(Get-Item -LiteralPath $sourceAbsolute).Length}
}
$readHashes | ConvertTo-Json -Depth 6 | Set-Content -Encoding utf8 -LiteralPath (Join-Path $authorAbsolute 'evidence/INPUT_READ_HASHES.json')
Write-Output ('C095 binding count: ' + $report.count)
Write-Output ('All C095 byte bindings match: ' + $report.all_match)
Write-Output ('Read-scope hash entries: ' + @($readHashes).Count)
Write-Output 'No certificate executed; no arithmetic validity inferred from hashes.'
