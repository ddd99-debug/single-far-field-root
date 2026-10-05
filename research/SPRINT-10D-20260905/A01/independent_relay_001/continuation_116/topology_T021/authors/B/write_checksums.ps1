$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$owned = [IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T021/authors/B'))
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne $owned) { throw 'Unexpected owned checksum directory' }
$target = Join-Path $owned 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $target) { throw 'Existing checksum file preserved; create a numbered successor if needed' }
$files = @(Get-ChildItem -LiteralPath $owned -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name)
$lines = foreach ($file in $files) { (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $file.Name }
[IO.File]::WriteAllLines($target, [string[]]$lines, [Text.UTF8Encoding]::new($false))
foreach ($line in (Get-Content -LiteralPath $target)) {
    $parts = $line -split '  ',2
    $actual = (Get-FileHash -LiteralPath (Join-Path $owned $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw ('Checksum mismatch: '+$parts[1]) }
}
Write-Output ("Recorded and read-back matched " + $files.Count + ' owned file hashes; CHECKSUMS.sha256 intentionally does not hash itself.')
Write-Output 'Role reports are ready for normal return. Prior handle 34478 and global runtime remain UNKNOWN.'
