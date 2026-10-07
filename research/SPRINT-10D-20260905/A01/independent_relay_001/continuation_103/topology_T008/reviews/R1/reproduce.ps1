$ErrorActionPreference = 'Stop'
$workspace = [IO.Path]::GetFullPath((Get-Location).Path)
$reviewRoot = [IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T008/reviews/R1'))
$packetRoot = [IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T008/submission02'))
if (-not $reviewRoot.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Review destination outside workspace' }
if (Test-Path -LiteralPath (Join-Path $reviewRoot 'REPORT.md')) { throw 'First report already exists; no overwrite' }
$reproRoot = Join-Path $reviewRoot 'reproduction_01'
$bindingRoot = Join-Path $reviewRoot 'source_binding'
if (Test-Path -LiteralPath $reproRoot) { throw 'Reproduction directory must be new' }
if (Test-Path -LiteralPath $bindingRoot) { throw 'Binding directory must be new' }
[IO.Directory]::CreateDirectory($reproRoot) | Out-Null
[IO.Directory]::CreateDirectory($bindingRoot) | Out-Null
$encoding = [Text.UTF8Encoding]::new($false)
$boundNames = @('STATEMENT.md','PROOF.md','DEPENDENCY_SCOPE.md','REVIEW_TASK.md','BINDING.json','radial_exact_polynomials.mjs','radial_exact_polynomials.output.txt')
$bound = foreach ($name in $boundNames) {
    $sourcePath = Join-Path $packetRoot $name
    $copyPath = Join-Path $bindingRoot $name
    [IO.File]::Copy($sourcePath, $copyPath, $false)
    $originalHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $sourcePath).Hash.ToLowerInvariant()
    $copyHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $copyPath).Hash.ToLowerInvariant()
    if ($originalHash -ne $copyHash) { throw 'Binding copy mismatch' }
    [ordered]@{ name=$name; bytes=(Get-Item -LiteralPath $sourcePath).Length; sha256=$originalHash; copy_sha256=$copyHash }
}
$declared = Get-Content -Raw -LiteralPath (Join-Path $packetRoot 'BINDING.json') | ConvertFrom-Json
foreach ($entry in $declared.files) {
    $found = $bound | Where-Object { $_.name -eq $entry.path }
    if ($found.sha256 -ne $entry.sha256 -or $found.bytes -ne $entry.bytes) { throw ('Frozen binding mismatch: ' + $entry.path) }
}
[IO.File]::WriteAllText((Join-Path $reviewRoot 'SOURCE_BINDING.json'), ($bound | ConvertTo-Json -Depth 6) + "`n", $encoding)
$sourceCopy = Join-Path $reproRoot 'radial_exact_polynomials.mjs'
[IO.File]::Copy((Join-Path $packetRoot 'radial_exact_polynomials.mjs'), $sourceCopy, $false)
$start = [DateTimeOffset]::UtcNow.ToString('o')
$psi = [Diagnostics.ProcessStartInfo]::new()
$psi.FileName = 'node'
$psi.ArgumentList.Add($sourceCopy)
$psi.WorkingDirectory = $reproRoot
$psi.UseShellExecute = $false
$psi.CreateNoWindow = $true
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$process = [Diagnostics.Process]::Start($psi)
$stdout = $process.StandardOutput.ReadToEnd()
$stderr = $process.StandardError.ReadToEnd()
$process.WaitForExit()
$stop = [DateTimeOffset]::UtcNow.ToString('o')
[IO.File]::WriteAllText((Join-Path $reproRoot 'node.stdout.txt'), $stdout, $encoding)
[IO.File]::WriteAllText((Join-Path $reproRoot 'node.stderr.txt'), $stderr, $encoding)
$outputPath = Join-Path $reproRoot 'radial_exact_polynomials.output.txt'
$sourceHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $sourceCopy).Hash.ToLowerInvariant()
$outputHash = if (Test-Path -LiteralPath $outputPath) { (Get-FileHash -Algorithm SHA256 -LiteralPath $outputPath).Hash.ToLowerInvariant() } else { $null }
$record = [ordered]@{
    executable='node'; arguments=@($sourceCopy); working_directory=$reproRoot;
    started_utc=$start; returned_utc=$stop; exit_code=$process.ExitCode;
    stdout=$stdout; stderr=$stderr;
    source_sha256=$sourceHash; output_sha256=$outputHash;
    source_matches_frozen=($sourceHash -eq 'e88ebca8b4592e91908ca0ff2c0480c9ed7a95ade57dbb2dc1383be3d9fcd7ab');
    output_matches_frozen=($outputHash -eq 'e954e252881d84c619d8289171e1beaf9894944ac1b6c37ab04438a7d87770f0');
    scope='Exact rational radial recurrence identities for degrees 0 through 6 only'
}
[IO.File]::WriteAllText((Join-Path $reproRoot 'EXECUTION.json'), ($record | ConvertTo-Json -Depth 8) + "`n", $encoding)
$record | ConvertTo-Json -Depth 8
if ($process.ExitCode -ne 0 -or -not $record.source_matches_frozen -or -not $record.output_matches_frozen) { throw 'Reproduction did not match' }
