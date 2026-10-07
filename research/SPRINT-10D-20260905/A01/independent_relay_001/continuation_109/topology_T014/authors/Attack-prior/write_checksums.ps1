$ErrorActionPreference = 'Stop'
$roleDir = (Resolve-Path -LiteralPath 'results/c018_topology/T014/authors/Attack-prior').Path
$dataFiles = @(Get-ChildItem -LiteralPath $roleDir -Recurse -File | Where-Object { $_.Name -notin @('CHECKSUMS.sha256','CHECKSUM_RETURN.json') } | Sort-Object FullName)
foreach ($file in $dataFiles) {
    if ($file.Extension -eq '.json') { $null = Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json }
}
$record = [pscustomobject]@{role='Attack-prior';status='artifact_integrity_only';artifact_files_hashed=$dataFiles.Count+1;json_parse='all_saved_json_parsed';mathematical_executable_tests=0;pending_owned_requests=@();manifest='CHECKSUMS.sha256';manifest_excludes_itself=$true}
$returnPath = Join-Path $roleDir 'CHECKSUM_RETURN.json'
Set-Content -LiteralPath $returnPath -Value ($record | ConvertTo-Json -Depth 4) -Encoding utf8
$filesToHash = @($dataFiles) + @(Get-Item -LiteralPath $returnPath)
$lines = foreach ($file in ($filesToHash | Sort-Object FullName)) {
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $file.FullName).Hash.ToLowerInvariant()
    $relative = $file.FullName.Substring($roleDir.Length+1).Replace('\','/')
    $hash + '  ' + $relative
}
Set-Content -LiteralPath (Join-Path $roleDir 'CHECKSUMS.sha256') -Value $lines -Encoding utf8
$record | ConvertTo-Json -Depth 4
