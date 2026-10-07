$ErrorActionPreference = 'Stop'
$cWorkspace = (Get-Location).Path
$cOut = [IO.Path]::GetFullPath((Join-Path $cWorkspace 'results/c018_topology/T029/authors/C'))
$cOldManifest = Join-Path $cOut 'CHECKSUMS.sha256'
$cNewManifest = Join-Path $cOut 'CHECKSUMS_ADDENDUM_004.sha256'
if (Test-Path -LiteralPath $cNewManifest) { throw 'Refusing to overwrite addendum seal' }
$cOldNames = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
$cOldLines = @(Get-Content -LiteralPath $cOldManifest | Where-Object { $_.Trim() })
foreach ($cLine in $cOldLines) {
  $cExpected = $cLine.Substring(0,64)
  $cRelative = $cLine.Substring(66)
  $cAbsolute = [IO.Path]::GetFullPath((Join-Path $cOut $cRelative))
  if (-not $cAbsolute.StartsWith($cOut + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Old entry escaped author scope' }
  $cActual = (Get-FileHash -LiteralPath $cAbsolute -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($cActual -ne $cExpected) { throw ('Prior checkpoint bytes changed: '+$cRelative) }
  $null = $cOldNames.Add($cRelative)
}
$cInputReport = Get-Content -Raw (Join-Path $cOut 'evidence/FOLLOWUP_INPUT_BINDINGS_004.json') | ConvertFrom-Json
foreach ($cSource in $cInputReport.sources) {
  if ((Get-FileHash -LiteralPath $cSource.path -Algorithm SHA256).Hash.ToLowerInvariant() -ne $cSource.sha256) { throw ('Follow-up input changed: '+$cSource.path) }
}
$cOldHash = (Get-FileHash -LiteralPath $cOldManifest -Algorithm SHA256).Hash.ToLowerInvariant()
$cLogPath = Join-Path $cOut 'evidence/ADDENDUM_INTEGRITY_STDOUT_004.txt'
if (Test-Path -LiteralPath $cLogPath) { throw 'Refusing to overwrite earlier addendum log' }
$cLog = @(
  ('UTC='+[DateTime]::UtcNow.ToString('o')),
  ('Original checkpoint files rechecked unchanged='+$cOldLines.Count),
  ('Original CHECKSUMS.sha256 SHA256='+$cOldHash),
  ('Full follow-up input bindings rechecked='+$cInputReport.sources.Count),
  'No nonauthor report, service verdict or stage acceptance is asserted.',
  'New checksum manifest binds all new follow-up files and the unchanged original checksum manifest.'
)
$cLog | Set-Content -LiteralPath $cLogPath -Encoding utf8
$cAllFiles = @(Get-ChildItem -LiteralPath $cOut -Recurse -File | Sort-Object FullName)
$cNewFiles = @($cAllFiles | Where-Object { -not $cOldNames.Contains([IO.Path]::GetRelativePath($cOut,$_.FullName).Replace('\','/')) })
$cNewLines = foreach ($cFile in $cNewFiles) {
  $cRelative = [IO.Path]::GetRelativePath($cOut,$cFile.FullName).Replace('\','/')
  (Get-FileHash -LiteralPath $cFile.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$cRelative
}
$cNewLines | Set-Content -LiteralPath $cNewManifest -Encoding utf8
foreach ($cLine in $cNewLines) {
  if ((Get-FileHash -LiteralPath (Join-Path $cOut $cLine.Substring(66)) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $cLine.Substring(0,64)) { throw 'Addendum checksum readback mismatch' }
}
$cLog
Write-Output ('New follow-up entries bound and rechecked='+$cNewLines.Count)
