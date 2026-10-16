$ErrorActionPreference='Stop'
$runRoot=(Get-Location).Path
$base='results/cb2d/CB2D-R001-20261016'
$manifestPath="$base/MANIFEST.json"
$checksumPath="$base/CHECKSUMS.sha256"
$roots=@($base,'runtime','memory/cb2d/CB2D-R001-20261016','downloads','data/cb2d')
$all=@()
foreach($root in $roots){$all+=Get-ChildItem -LiteralPath $root -File -Recurse}
$all+=Get-Item -LiteralPath 'SOURCE_REQUESTS.md'
$all=$all|Sort-Object FullName -Unique
$records=@()
foreach($f in $all){
 $rel=[IO.Path]::GetRelativePath($runRoot,$f.FullName).Replace('\','/')
 if($rel -eq $manifestPath -or $rel -eq $checksumPath -or $rel -eq 'runtime/FINAL_MANIFEST_VALIDATION.json'){continue}
 $records+=[pscustomobject]@{path=$rel;bytes=$f.Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $f.FullName).Hash.ToLower()}
}
$manifest=[ordered]@{round='CB2D-R001-20261016';problem_id='cb2d/CB2D-R001-20261016';created_at_utc=[DateTime]::UtcNow.ToString('o');scope='current workspace results, runtime, native memory, downloads, exact input/source copies, source requests';excluded='this manifest, its root checksum file and the subsequent sealing receipt runtime/FINAL_MANIFEST_VALIDATION.json to avoid circular hashes; raw .codex configuration not copied; native source hashes recorded separately';terminal_verdict='CHECKPOINT';full_target='UNRESOLVED';file_count=$records.Count;files=$records}
$manifest|ConvertTo-Json -Depth 20|Set-Content -Encoding utf8 $manifestPath
$lines=@($records|ForEach-Object{$_.sha256+'  '+$_.path})
$manifestHash=(Get-FileHash -Algorithm SHA256 -LiteralPath $manifestPath).Hash.ToLower()
$lines+=$manifestHash+'  '+$manifestPath
$lines|Set-Content -Encoding utf8 $checksumPath
$failures=@()
foreach($r in $records){
 $hash=(Get-FileHash -Algorithm SHA256 -LiteralPath $r.path).Hash.ToLower()
 if($hash -ne $r.sha256 -or (Get-Item -LiteralPath $r.path).Length -ne $r.bytes){$failures+=$r.path}
}
$required=@('TRANSFER_LEDGER.md','QUANTIFIER_AND_LITERATURE.md','CASE_COVERAGE.md','DEPENDENCIES.md','RESULT.md','RESUME.md','TASK_RESULT_MAP.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','CHECKSUMS.sha256','blueprint.md')
$missing=@($required|Where-Object{-not (Test-Path -LiteralPath "$base/$_")})
$summary=[pscustomobject]@{files=$records.Count;manifest_sha256=$manifestHash;checksums_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $checksumPath).Hash.ToLower();all_readback_hashes_match=($failures.Count -eq 0);required_files_present=($missing.Count -eq 0);failures=$failures;missing=$missing}
$summary|ConvertTo-Json -Depth 10
$summary|ConvertTo-Json -Depth 10|Set-Content -Encoding utf8 'runtime/FINAL_MANIFEST_VALIDATION.json'
if($failures.Count -gt 0 -or $missing.Count -gt 0){throw 'Artifact manifest failed'}
