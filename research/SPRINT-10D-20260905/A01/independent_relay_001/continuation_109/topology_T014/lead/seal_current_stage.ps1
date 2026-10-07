$ErrorActionPreference='Stop'
$root=(Resolve-Path 'results/c018_topology/T014').Path
$files=Get-ChildItem -LiteralPath $root -Recurse -File | Where-Object {
 $rel=[IO.Path]::GetRelativePath($root,$_.FullName).Replace('\','/')
 $rel -notmatch '(^|/)(downloads|\.public_local_only|logs)(/|$)' -and
 $_.Extension -notin @('.jsonl','.log') -and
 $rel -notmatch '(^|/)(CHECKSUMS\.sha256|FINAL_READY\.json)$'
} | Sort-Object FullName
$lines=$files|ForEach-Object{(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+[IO.Path]::GetRelativePath($root,$_.FullName).Replace('\','/')}
$target=Join-Path $root 'CHECKSUMS.sha256'
if(Test-Path -LiteralPath $target){throw 'Refusing to overwrite a sealed checksum manifest'}
[IO.File]::WriteAllLines($target,$lines,[Text.UTF8Encoding]::new($false))
[ordered]@{utc=[DateTime]::UtcNow.ToString('o');file_count=$files.Count;manifest_sha256=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant();self_and_final_ready_excluded=$true;public_private_raw_logs_excluded=$true}|ConvertTo-Json

