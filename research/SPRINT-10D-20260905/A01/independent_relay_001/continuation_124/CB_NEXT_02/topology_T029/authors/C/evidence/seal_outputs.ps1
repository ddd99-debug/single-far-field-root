$ErrorActionPreference = 'Stop'
$cWorkspace = (Get-Location).Path
$cOut = [IO.Path]::GetFullPath((Join-Path $cWorkspace 'results/c018_topology/T029/authors/C'))
$cAllowed = [IO.Path]::GetFullPath((Join-Path $cWorkspace 'results/c018_topology/T029/authors/C'))
if ($cOut -ne $cAllowed) { throw 'Author output boundary mismatch' }
$cChecksumPath = Join-Path $cOut 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $cChecksumPath) { throw 'Refusing to overwrite an earlier seal' }
$cReadBindings = Get-Content -Raw (Join-Path $cOut 'READ_BINDINGS.json') | ConvertFrom-Json
if (-not $cReadBindings.all_eleven_mandatory_sources_match -or -not $cReadBindings.task_manifest_matches) { throw 'Input bindings did not pass' }
$cLog = @(
  ('UTC=' + [DateTime]::UtcNow.ToString('o')),
  'Mandatory source byte/hash checks: 11/11 match.',
  'TASK bytes/hash: match supplied manifest.',
  'Scope: author C checkpoint only; no verification or stage acceptance.',
  'CHECKSUMS.sha256 covers every current author C file except the checksum manifest itself.'
)
$cLog | Set-Content -LiteralPath (Join-Path $cOut 'evidence/INTEGRITY_STDOUT.txt') -Encoding utf8
$cFiles = @(Get-ChildItem -LiteralPath $cOut -Recurse -File | Sort-Object FullName)
$cLines = foreach ($cFile in $cFiles) {
  if (-not $cFile.FullName.StartsWith($cAllowed + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'File outside author boundary' }
  $cRelative = [IO.Path]::GetRelativePath($cOut, $cFile.FullName).Replace('\','/')
  $cHash = (Get-FileHash -LiteralPath $cFile.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  $cHash + '  ' + $cRelative
}
$cLines | Set-Content -LiteralPath $cChecksumPath -Encoding utf8
foreach ($cLine in $cLines) {
  $cExpected = $cLine.Substring(0,64)
  $cName = $cLine.Substring(66)
  $cActual = (Get-FileHash -LiteralPath (Join-Path $cOut $cName) -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($cActual -ne $cExpected) { throw ('Post-seal mismatch: ' + $cName) }
}
$cLog
Write-Output ('Author files bound and rechecked=' + $cLines.Count)
