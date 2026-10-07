$ErrorActionPreference='Stop'
$taskOut=(Resolve-Path -LiteralPath 'results/c018_topology/T008/authors/A').Path
$taskJson=@(Get-ChildItem -LiteralPath $taskOut -File -Filter '*.json')
foreach($taskFile in $taskJson){$null=Get-Content -Raw -LiteralPath $taskFile.FullName | ConvertFrom-Json}
$taskFiles=@(Get-ChildItem -LiteralPath $taskOut -File -Recurse | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object FullName)
$taskLines=@()
foreach($taskFile in $taskFiles){
 $taskRelative=$taskFile.FullName.Substring($taskOut.Length+1).Replace('\','/')
 $taskHash=(Get-FileHash -Algorithm SHA256 -LiteralPath $taskFile.FullName).Hash.ToLowerInvariant()
 $taskLines+=($taskHash+' *'+$taskRelative)
}
$taskLines | Set-Content -LiteralPath (Join-Path $taskOut 'CHECKSUMS.sha256') -Encoding ASCII
$taskMismatch=0
foreach($taskLine in (Get-Content -LiteralPath (Join-Path $taskOut 'CHECKSUMS.sha256'))){
 $taskExpected=$taskLine.Substring(0,64)
 $taskRelative=$taskLine.Substring(66)
 $taskFull=[IO.Path]::GetFullPath((Join-Path $taskOut $taskRelative))
 if(-not $taskFull.StartsWith($taskOut+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Checksum path outside author directory'}
 $taskActual=(Get-FileHash -Algorithm SHA256 -LiteralPath $taskFull).Hash.ToLowerInvariant()
 if($taskActual -ne $taskExpected){$taskMismatch++}
}
if($taskMismatch -ne 0){throw 'Packet checksum mismatch'}
[ordered]@{json_files_parsed=$taskJson.Count;packet_files_hashed=$taskFiles.Count;checksum_mismatches=$taskMismatch;verdict='CHECKPOINT';new_actual_state_beyond_old_section=$false;new_continuation_cost=$false;owned_pending_requests=0} | ConvertTo-Json
