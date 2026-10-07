$ErrorActionPreference = 'Stop'
$stagePath = Join-Path (Get-Location) 'results/c018_topology/T017'
$manifest = Get-Content -LiteralPath 'INPUT_MANIFEST_C112.json' -Raw | ConvertFrom-Json
$inputRows = foreach ($entry in $manifest.entries) {
    $file = Get-Item -LiteralPath $entry.staged_path
    $actual = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    [pscustomobject]@{ path=$entry.staged_path; bytes=$file.Length; sha256=$actual; matches=($file.Length -eq $entry.bytes -and $actual -eq $entry.sha256) }
}
$authorRows = foreach ($role in @('A','B','C')) {
    $rolePath = Join-Path $stagePath ('authors/' + $role)
    foreach ($line in (Get-Content -LiteralPath (Join-Path $rolePath 'CHECKSUMS.sha256'))) {
        if ($line -notmatch '^([a-fA-F0-9]{64})  (.+)$') { throw "Invalid checksum line for $role" }
        $expected = $Matches[1].ToLowerInvariant()
        $relative = $Matches[2]
        $full = [IO.Path]::GetFullPath((Join-Path $rolePath $relative))
        if (-not $full.StartsWith([IO.Path]::GetFullPath($rolePath) + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Author checksum path escaped its directory' }
        $actual = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
        [pscustomobject]@{ role=$role; path=$relative; matches=($actual -eq $expected); sha256=$actual }
    }
}
$failedInputs = @($inputRows | Where-Object { -not $_.matches })
$failedAuthors = @($authorRows | Where-Object { -not $_.matches })
$receipt = [ordered]@{
    utc=[DateTime]::UtcNow.ToString('o'); scope='Byte integrity only; not a mathematical verification';
    manifest_sha256=(Get-FileHash -LiteralPath 'INPUT_MANIFEST_C112.json' -Algorithm SHA256).Hash.ToLowerInvariant();
    inputs_checked=@($inputRows).Count; input_mismatches=$failedInputs.Count;
    author_files_checked=@($authorRows).Count; author_mismatches=$failedAuthors.Count;
    inputs=$inputRows; authors=$authorRows
}
$output = Join-Path $stagePath 'execution001/FINAL_INPUT_AUTHOR_INTEGRITY.json'
if (Test-Path -LiteralPath $output) { throw 'Refusing to overwrite a final check receipt' }
[IO.File]::WriteAllText($output, ($receipt | ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
Write-Output "Inputs checked: $(@($inputRows).Count); mismatches: $($failedInputs.Count). Author files checked: $(@($authorRows).Count); mismatches: $($failedAuthors.Count)."
if ($failedInputs.Count -or $failedAuthors.Count) { throw 'Integrity mismatch' }
