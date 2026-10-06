$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$out=Join-Path $base 'results/c018_topology/T023/records/INPUT_BINDING_CHECK.json'
if(Test-Path -LiteralPath $out){throw 'Immutable output already exists'}
$manifest=Get-Content -Raw -LiteralPath 'INPUT_MANIFEST_C118.json'|ConvertFrom-Json
$rows=@(foreach($item in $manifest.entries){
  $path=[IO.Path]::GetFullPath((Join-Path $base $item.staged_path))
  if(-not $path.StartsWith($base+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Input path escaped workspace'}
  $exists=Test-Path -LiteralPath $path
  $sha=if($exists){(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}else{$null}
  $size=if($exists){(Get-Item -LiteralPath $path).Length}else{$null}
  [ordered]@{path=$item.staged_path;expected_sha256=$item.sha256;actual_sha256=$sha;expected_bytes=$item.bytes;actual_bytes=$size;match=($exists -and $sha -eq $item.sha256 -and $size -eq $item.bytes)}
})
$result=[ordered]@{checked_utc=[DateTime]::UtcNow.ToString('o');manifest_sha256=(Get-FileHash 'INPUT_MANIFEST_C118.json' -Algorithm SHA256).Hash.ToLowerInvariant();count=$rows.Count;matches=@($rows|Where-Object {$_.match}).Count;scope='Byte comparison only; not proof reading or acceptance';rows=$rows}
[IO.File]::WriteAllText($out,($result|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
$result|Select-Object checked_utc,count,matches,scope|ConvertTo-Json
