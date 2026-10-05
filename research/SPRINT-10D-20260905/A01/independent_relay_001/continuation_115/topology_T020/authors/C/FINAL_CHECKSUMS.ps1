$ErrorActionPreference='Stop'
$ownedDir=(Resolve-Path -LiteralPath './results/c018_topology/T020/authors/C').Path
$required=@('RESULT_REPAIRED_001.md','SECANT_REPAIRED_007.md','ERRATA_008.md','INTEGRATION_009.md','READ_SCOPE_REPAIRED.md','REQUEST_RECORD.json','CURRENT_RESULT.json','FAILED_PATHS.md','SOURCE_HASHES_REPAIRED.json')
foreach($name in $required){if(-not(Test-Path -LiteralPath (Join-Path $ownedDir $name))){throw ('Missing '+$name)}}
$rows=@()
foreach($file in (Get-ChildItem -LiteralPath $ownedDir -File -Recurse|Sort-Object FullName)){
 if($file.Name -in @('CHECKSUMS.sha256','CHECKSUM_VERIFICATION.txt')){continue}
 $rel=$file.FullName.Substring($ownedDir.Length+1).Replace('\','/')
 $sha=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 $rows+=($sha+'  '+$rel)
}
$rows|Set-Content -LiteralPath (Join-Path $ownedDir 'CHECKSUMS.sha256') -Encoding utf8
$verified=0
foreach($line in $rows){
 $parts=$line -split '  ',2
 $actual=(Get-FileHash -LiteralPath (Join-Path $ownedDir $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
 if($actual -ne $parts[0]){throw ('Hash mismatch '+$parts[1])}
 $verified++
}
$verification=@('Filesystem integrity only, not mathematical verification.','UTC: '+[DateTime]::UtcNow.ToString('o'),'All '+$verified+' listed artifact hashes matched.','Required current repaired output files present.','Original author drafts preserved; no source outside owned directory written.','No owned background request or descendant was started by this script.')
$verification|Set-Content -LiteralPath (Join-Path $ownedDir 'CHECKSUM_VERIFICATION.txt') -Encoding utf8
$vhash=(Get-FileHash -LiteralPath (Join-Path $ownedDir 'CHECKSUM_VERIFICATION.txt') -Algorithm SHA256).Hash.ToLowerInvariant()
($vhash+'  CHECKSUM_VERIFICATION.txt')|Add-Content -LiteralPath (Join-Path $ownedDir 'CHECKSUMS.sha256') -Encoding utf8
[pscustomobject]@{verified_artifacts=$verified;verification_record_added=$true;checksum_entries=$verified+1;pending_owned_requests=0}|ConvertTo-Json
