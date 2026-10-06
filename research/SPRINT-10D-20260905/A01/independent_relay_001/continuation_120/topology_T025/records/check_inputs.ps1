$ErrorActionPreference = 'Stop'
$stageRoot = (Get-Location).Path
$stageOut = Join-Path $stageRoot 'results/c018_topology/T025/records'
$reportPath = Join-Path $stageOut 'INPUT_BYTE_CHECK.json'
if (Test-Path -LiteralPath $reportPath) { throw 'Immutable report already exists' }
$manifestPath = Join-Path $stageRoot 'INPUT_MANIFEST_C120.json'
$manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
$checks = foreach ($entry in $manifest.entries) {
  $resolved = [IO.Path]::GetFullPath((Join-Path $stageRoot $entry.staged_path))
  if (-not $resolved.StartsWith($stageRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Input path escaped workspace' }
  if (-not (Test-Path -LiteralPath $resolved -PathType Leaf)) {
    [ordered]@{path=$entry.staged_path;status='MISSING'}
  } else {
    $actualHash = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
    $actualBytes = (Get-Item -LiteralPath $resolved).Length
    [ordered]@{path=$entry.staged_path;bytes=$actualBytes;sha256=$actualHash;match=($actualHash -eq $entry.sha256 -and $actualBytes -eq $entry.bytes);semantic_scope='NOT_IMPLIED_BY_BYTE_CHECK'}
  }
}
$receipt = [ordered]@{utc=[DateTime]::UtcNow.ToString('o');manifest_sha256=(Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant();baseline=$manifest.baseline;entry_count=@($checks).Count;failed_count=@($checks | Where-Object { $_.match -ne $true }).Count;checks=@($checks)}
[IO.File]::WriteAllText($reportPath,($receipt | ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$sources = @('data/c018_topology/T025.md','data/c018_topology/T025/refs/USER_TASK.md','data/c018_topology/T025/refs/USER_AUTHORIZATION.md','BOUNDARY_C120.json','INPUT_MANIFEST_C120.json','inputs/c120/CURRENT_DISPATCH/ROOT_STATIC_DISCOVERY001.md','inputs/c120/CURRENT_DISPATCH/ROOT_STATIC_REVIEW002.md')
$bindings = foreach($source in $sources) {
  $full = Join-Path $stageRoot $source
  [ordered]@{path=$source;bytes=(Get-Item -LiteralPath $full).Length;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant();scope='FULL_READ_current_instructions_or_root_author_material_not_acceptance'}
}
[IO.File]::WriteAllText((Join-Path $stageOut 'CURRENT_TASK_AND_AMENDMENT_BINDINGS.json'),($bindings | ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false))
foreach($name in @('ROOT_STATIC_DISCOVERY001.md','ROOT_STATIC_REVIEW002.md')) {
  $dst=Join-Path $stageOut $name
  if(Test-Path -LiteralPath $dst){throw 'Amendment copy exists'}
  Copy-Item -LiteralPath (Join-Path $stageRoot ('inputs/c120/CURRENT_DISPATCH/'+$name)) -Destination $dst
}
$summary = 'Manifest entries: '+$receipt.entry_count+'; failed byte bindings: '+$receipt.failed_count+'. Hash checking is not proof reading or acceptance.'
[IO.File]::WriteAllText((Join-Path $stageOut 'INPUT_BYTE_CHECK_OUTPUT.txt'),$summary,[Text.UTF8Encoding]::new($false))
Write-Output $summary
