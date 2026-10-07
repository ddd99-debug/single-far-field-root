$ErrorActionPreference='Stop'
$manifestPath='INPUT_MANIFEST_C109.json'
$m=Get-Content -LiteralPath $manifestPath -Raw|ConvertFrom-Json
$rows=@(foreach($e in $m.entries){
 if(-not(Test-Path -LiteralPath $e.staged_path -PathType Leaf)){
  [ordered]@{path=$e.staged_path;exists=$false;match=$false}
 }else{
  $item=Get-Item -LiteralPath $e.staged_path
  $hash=(Get-FileHash -LiteralPath $e.staged_path -Algorithm SHA256).Hash.ToLowerInvariant()
  [ordered]@{path=$e.staged_path;exists=$true;bytes=$item.Length;sha256=$hash;expected_bytes=$e.bytes;expected_sha256=$e.sha256;match=($item.Length -eq $e.bytes -and $hash -eq $e.sha256)}
 }
})
$out=[ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');manifest=$manifestPath;manifest_sha256=(Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant();entry_count=$rows.Count;all_match=(@($rows|Where-Object{-not $_.match}).Count -eq 0);meaning='BYTE_INTEGRITY_ONLY_NOT_PROOF_REVIEW';entries=$rows}
$json=$out|ConvertTo-Json -Depth 7
$target=Join-Path (Get-Location) 'results/c018_topology/T014/requests/INPUT_INTEGRITY_FINAL.json'
$stream=[IO.File]::Open($target,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try{$bytes=[Text.UTF8Encoding]::new($false).GetBytes($json);$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
[ordered]@{entry_count=$out.entry_count;all_match=$out.all_match;output=$target}|ConvertTo-Json

