$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$ownedRoot = [IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T022/authors/B'))
if (-not $ownedRoot.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'outside workspace' }
$outputPath = Join-Path $ownedRoot 'SOURCE_BINDINGS_002.json'
$logPath = Join-Path $ownedRoot 'BINDING_LOG_002.txt'
$checksumPath = Join-Path $ownedRoot 'CHECKSUMS.sha256'
foreach ($target in @($outputPath,$logPath,$checksumPath)) {
 if (Test-Path -LiteralPath $target) { throw 'append-only output already exists' }
}
$prior = Get-Content -LiteralPath (Join-Path $ownedRoot 'SOURCE_BINDINGS_001.json') -Raw | ConvertFrom-Json
$paths = @(
 'results/c018_topology/T022/authors/A/005_FULL_STATE_DEFECT_TEST_AND_OLD_COVERAGE.md',
 'results/c018_topology/T022/ACTUAL_FAMILY_AND_SOURCE.md',
 'inputs/c117/C116/topology_T021/review_packet001/C105_PROOF.md',
 'inputs/c117/C116/topology_T021/review_packet001/C111_PROOF.md'
)
$records = foreach ($rel in $paths) {
 $path = [IO.Path]::GetFullPath((Join-Path $taskRoot $rel))
 if (-not $path.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'outside workspace' }
 $item = Get-Item -LiteralPath $path
 $hash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
 $old = @($prior.checks | Where-Object { $_.path -eq $rel })
 $same = $null
 if ($old.Count -gt 0) { $same = ($hash -eq $old[0].sha256 -and $item.Length -eq $old[0].bytes) }
 [ordered]@{path=$rel;bytes=$item.Length;sha256=$hash;matches_binding001=$same;semantic_scope='See READ_SCOPE_001 through 003; current A005 is author input only'}
}
$mismatch = @($records | Where-Object { $_.matches_binding001 -eq $false }).Count -gt 0
$result = [ordered]@{utc=[DateTime]::UtcNow.ToString('o');role='B';operation='supplemental source binding only';checks=@($records);any_prior_mismatch=$mismatch;mathematical_computation='NONE'}
$utf8 = [Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText($outputPath,($result | ConvertTo-Json -Depth 6)+"`n",$utf8)
$log = "UTC=$($result.utc)`nSelected files=$($records.Count)`nPrior-bound files=$(@($records | Where-Object { $null -ne $_.matches_binding001 }).Count)`nAny prior mismatch=$mismatch`nActual new author source=A005; no proof acceptance inferred.`nNo numerical computation or proof-service request.`n"
[IO.File]::WriteAllText($logPath,$log,$utf8)
if ($mismatch) { Write-Output $log; exit 2 }
$files = @(Get-ChildItem -LiteralPath $ownedRoot -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name)
$lines = foreach ($item in $files) {
 $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 $hash + '  ' + $item.Name
}
[IO.File]::WriteAllText($checksumPath,($lines -join "`n")+"`n",$utf8)
$verified = 0
foreach ($line in [IO.File]::ReadAllLines($checksumPath)) {
 $expected = $line.Substring(0,64)
 $name = $line.Substring(66)
 $actual = (Get-FileHash -LiteralPath (Join-Path $ownedRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($actual -ne $expected) { throw ('checksum mismatch: ' + $name) }
 $verified++
}
Write-Output $log
Write-Output "Owned artifact checksum entries verified=$verified"
