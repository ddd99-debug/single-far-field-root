$ErrorActionPreference='Stop'
$stage=[IO.Path]::GetFullPath((Join-Path (Get-Location) 'results/c018_topology/T021'))
if(Test-Path -LiteralPath (Join-Path $stage 'FINAL_READY.json')) {throw 'Readiness already written; do not reseal.'}
$process=Get-Content -Raw -LiteralPath (Join-Path $stage 'PROCESS_STATE.json')|ConvertFrom-Json
if(-not $process.owned_work_complete -or $process.owned_model_requests_pending -ne 0 -or $process.owned_service_requests_pending -ne 0) {throw 'Owned work not safely closed.'}
$integrity=Get-Content -Raw -LiteralPath (Join-Path $stage 'INTEGRITY_REPORT.json')|ConvertFrom-Json
if(@($integrity.input_mismatches).Count -or @($integrity.role_hash_mismatches).Count -or @($integrity.json_errors).Count) {throw 'Failed integrity report.'}
$excluded=@('CHECKSUMS.sha256','FINAL_READY.json','SEAL_ACTUAL_RETURN.json')
$files=Get-ChildItem -LiteralPath $stage -Recurse -File|Where-Object { -not ($_.DirectoryName -eq $stage -and $excluded -contains $_.Name) }|Sort-Object FullName
$rows=@()
foreach($file in $files){$rel=[IO.Path]::GetRelativePath($stage,$file.FullName).Replace('\','/');$sha=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant();$rows+="$sha  $rel"}
[IO.File]::WriteAllLines((Join-Path $stage 'CHECKSUMS.sha256'),$rows,[Text.UTF8Encoding]::new($false))
$mismatches=@()
foreach($row in $rows){$sha=$row.Substring(0,64);$rel=$row.Substring(66);$actual=(Get-FileHash -LiteralPath (Join-Path $stage $rel) -Algorithm SHA256).Hash.ToLowerInvariant();if($sha -ne $actual){$mismatches+=$rel}}
if($mismatches.Count){throw 'Seal readback mismatch.'}
[ordered]@{utc=[DateTime]::UtcNow.ToString('o');file_count=$rows.Count;readback_mismatches=0;checksum_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant();excluded_root_files=$excluded;meaning='All selected current bytes bound; Goal/backend/global queue not attested'}|ConvertTo-Json -Depth 5
