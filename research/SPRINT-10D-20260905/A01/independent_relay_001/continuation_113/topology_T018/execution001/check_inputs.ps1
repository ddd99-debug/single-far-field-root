$ErrorActionPreference='Stop'
$outDir=(Resolve-Path -LiteralPath 'results/c018_topology/T018/execution001').Path
$output=Join-Path $outDir 'INPUT_HASH_CHECK.json'
if (Test-Path -LiteralPath $output) { throw 'Refusing overwrite' }
$manifest=Get-Content -LiteralPath 'INPUT_MANIFEST_C113.json' -Raw | ConvertFrom-Json
$rows=@($manifest.entries | ForEach-Object {
 $entry=$_
 $file=Get-Item -LiteralPath $entry.staged_path
 $hash=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 [pscustomobject]@{path=$entry.staged_path;source_commit=$entry.source_commit;source_repo_path=$entry.source_repo_path;bytes=$file.Length;expected_bytes=$entry.bytes;sha256=$hash;expected_sha256=$entry.sha256;matches=($hash -eq $entry.sha256 -and $file.Length -eq $entry.bytes)}
})
$bad=@($rows | Where-Object {-not $_.matches})
$receipt=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');scope='Full manifest parsed and all staged file bytes checked; not semantic proof coverage or a replay';baseline=$manifest.baseline;manifest_sha256=(Get-FileHash -LiteralPath 'INPUT_MANIFEST_C113.json' -Algorithm SHA256).Hash.ToLowerInvariant();checked=$rows.Count;mismatches=$bad.Count;rows=$rows}
[IO.File]::WriteAllText($output,($receipt|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
if ($bad.Count) {throw 'Input mismatch'}
Write-Output "C113 input entries checked $($rows.Count); mismatches0. No mathematical certificate replay."
