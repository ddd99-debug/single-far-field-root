param()
$ErrorActionPreference='Stop'
$taskBase=(Get-Location).Path
$resultBase=[IO.Path]::GetFullPath((Join-Path $taskBase 'results/W3'))
$memoryBase=[IO.Path]::GetFullPath((Join-Path $taskBase 'memory/W3'))
foreach($p in @($resultBase,$memoryBase)) {
  if(-not $p.StartsWith($taskBase+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Target outside workspace'}
}
$files=@(Get-ChildItem -LiteralPath $resultBase -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'})
if(Test-Path -LiteralPath $memoryBase){$files+=@(Get-ChildItem -LiteralPath $memoryBase -File -Recurse)}
$files+=Get-Item -LiteralPath (Join-Path $taskBase 'read_chunk.ps1')
$lines=foreach($f in ($files | Sort-Object FullName)) {
  $rel=$f.FullName.Substring($taskBase.Length+1).Replace('\','/')
  $sha=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  "$sha  $rel"
}
$manifest=Join-Path $resultBase 'CHECKSUMS.sha256'
[IO.File]::WriteAllLines($manifest,$lines,(New-Object System.Text.UTF8Encoding($false)))
$checked=0
foreach($line in [IO.File]::ReadAllLines($manifest)) {
  $expected=$line.Substring(0,64)
  $rel=$line.Substring(66)
  $actualPath=[IO.Path]::GetFullPath((Join-Path $taskBase $rel))
  if(-not $actualPath.StartsWith($taskBase+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Manifest path outside workspace'}
  $actual=(Get-FileHash -LiteralPath $actualPath -Algorithm SHA256).Hash.ToLowerInvariant()
  if($actual -ne $expected){throw "Readback mismatch: $rel"}
  $checked++
}
Write-Output "CHECKSUMS readback passed for $checked files; paths are workspace-relative. Manifest excludes only itself."
Write-Output ('Manifest SHA256: '+(Get-FileHash -LiteralPath $manifest -Algorithm SHA256).Hash.ToLowerInvariant())
