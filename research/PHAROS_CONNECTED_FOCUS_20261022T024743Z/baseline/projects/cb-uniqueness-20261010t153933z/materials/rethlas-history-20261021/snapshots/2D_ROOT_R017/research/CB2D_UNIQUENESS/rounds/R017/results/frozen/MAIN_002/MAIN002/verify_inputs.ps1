$ErrorActionPreference='Stop'
$stageDir=Join-Path (Get-Location) 'results/cb2d/CB2D-R001-20261016/MAIN002'
$base='input/inbox/CONFLUENCE_001'
$checks=@()
foreach($role in @('P_001','C_001','R_001','R002')) {
  $dir=Join-Path $base $role
  $manifestName=if($role -eq 'R002'){'MANIFEST.json'}else{'FROZEN_MANIFEST.json'}
  $manifest=Get-Content -Raw (Join-Path $dir $manifestName) | ConvertFrom-Json
  foreach($entry in $manifest.files) {
    $file=Join-Path $dir $entry.path
    $actual=(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
    $len=(Get-Item -LiteralPath $file).Length
    $checks+= [ordered]@{path=$file.Replace('\','/'); expected_sha256=$entry.sha256; actual_sha256=$actual; expected_bytes=$entry.bytes; actual_bytes=$len; matches=($actual -eq $entry.sha256 -and $len -eq $entry.bytes)}
  }
}
$prior='results/cb2d/CB2D-R001-20261016/PERSONAL_DERIVATION_001.md'
$priorHash=(Get-FileHash $prior -Algorithm SHA256).Hash.ToLowerInvariant()
$record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o'); stage='R017_MAIN002'; check_type='LOCAL_BYTE_BINDING_ONLY_NOT_PROOF_REPLAY'; frozen_files=$checks; all_match=(@($checks | Where-Object {-not $_.matches}).Count -eq 0); main001_path=$prior; main001_sha256=$priorHash; main001_expected='cb977ba346485615e49c9d4433c2f44e581bec849f5252264ae75fbf54f94dc4'; main001_match=($priorHash -eq 'cb977ba346485615e49c9d4433c2f44e581bec849f5252264ae75fbf54f94dc4')}
$record | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $stageDir 'INPUT_BYTE_CHECK.json') -Encoding utf8NoBOM
$record | Select-Object utc,all_match,main001_sha256,main001_match | ConvertTo-Json
