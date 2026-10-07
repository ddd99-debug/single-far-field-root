$ErrorActionPreference='Stop'
$dest='results/c018_topology/T023/prompt_lineage'
$map=@(
  @('data/c018_topology/T023/refs/USER_TASK.md','CURRENT_USER_TASK.md'),
  @('data/c018_topology/T023/refs/USER_AUTHORIZATION.md','CURRENT_USER_AUTHORIZATION.md'),
  @('BOUNDARY_C118.json','CURRENT_BOUNDARY_C118.json'),
  @('INPUT_MANIFEST_C118.json','CURRENT_INPUT_MANIFEST_C118.json')
)
$rows=@(foreach($pair in $map){
  $out=Join-Path $dest $pair[1]
  if(Test-Path -LiteralPath $out){throw "Immutable alias exists: $out"}
  Copy-Item -LiteralPath $pair[0] -Destination $out
  $sh=(Get-FileHash -LiteralPath $pair[0] -Algorithm SHA256).Hash.ToLowerInvariant()
  $oh=(Get-FileHash -LiteralPath $out -Algorithm SHA256).Hash.ToLowerInvariant()
  [ordered]@{source=$pair[0];alias=$out;source_sha256=$sh;alias_sha256=$oh;bytes=(Get-Item -LiteralPath $out).Length;identical=($sh -eq $oh)}
})
$receipt=Join-Path $dest 'CURRENT_INPUT_ALIAS_BINDING.json'
if(Test-Path -LiteralPath $receipt){throw 'Alias binding already exists'}
[IO.File]::WriteAllText($receipt,([ordered]@{utc=[DateTime]::UtcNow.ToString('o');scope='Byte-exact staged visible task/authorization/boundary/manifest aliases, not hidden transport transcript';files=$rows}|ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false))
$rows|ForEach-Object { [pscustomobject]$_ }|Select-Object source,identical,bytes|ConvertTo-Json
