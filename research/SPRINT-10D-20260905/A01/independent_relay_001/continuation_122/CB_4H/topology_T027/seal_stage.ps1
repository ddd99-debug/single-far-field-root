$ErrorActionPreference='Stop'
$taskRoot=Join-Path (Get-Location).Path 'results/c018_topology/T027'
$checksumPath=Join-Path $taskRoot 'CHECKSUMS.sha256'
if(Test-Path -LiteralPath $checksumPath){throw 'Current stage seal already exists; do not replace'}
if(Test-Path -LiteralPath (Join-Path $taskRoot 'FINAL_READY.json')){throw 'FINAL_READY already exists'}
$files=@(Get-ChildItem -LiteralPath $taskRoot -Recurse -File | Sort-Object FullName)
$lines=@()
foreach($file in $files) {
 $rel=$file.FullName.Substring($taskRoot.Length+1).Replace('\','/')
 $lines += (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$rel
}
[IO.File]::WriteAllLines($checksumPath,$lines,[Text.UTF8Encoding]::new($false))
$verified=0
foreach($line in Get-Content -LiteralPath $checksumPath){
 if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Malformed stage checksum line'}
 $expected=$Matches[1];$rel=$Matches[2]
 $actual=(Get-FileHash -LiteralPath (Join-Path $taskRoot $rel) -Algorithm SHA256).Hash.ToLowerInvariant()
 if($actual -ne $expected){throw "Readback mismatch: $rel"}
 $verified++
}
$bound=@{}
foreach($name in @('RESULT.md','RESUME.md','PAUSE_HANDOFF.md','ROLE_REGISTRY.md','REQUEST_RECORD.json','STATE_DELTA.json','INTEGRITY_CHECK.json','frozen_user_stop001/FROZEN_BINDING.json','frozen_user_stop001/CHECKSUMS.sha256')){
 $bound[$name]=(Get-FileHash -LiteralPath (Join-Path $taskRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant()
}
[ordered]@{status='STAGE_SEAL_READBACK_MATCHED';sealed_at_utc=[DateTime]::UtcNow.ToString('o');verified_files=$verified;checksums_sha256=(Get-FileHash -LiteralPath $checksumPath -Algorithm SHA256).Hash.ToLowerInvariant();exclusions=@('CHECKSUMS.sha256 self','FINAL_READY.json written after seal and containing this actual return');key_bindings=$bound;scope='Byte integrity only; no independent mathematical review or Goal operation'} | ConvertTo-Json -Depth 8

