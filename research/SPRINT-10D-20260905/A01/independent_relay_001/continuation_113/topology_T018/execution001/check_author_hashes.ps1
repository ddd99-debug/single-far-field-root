$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T018').Path
$report=@(foreach($r in @('A','B','C')){
 $dir=Join-Path $stage "authors/$r"
 $rows=@(foreach($line in (Get-Content -LiteralPath (Join-Path $dir 'CHECKSUMS.sha256'))){
  if($line -match '^([0-9a-fA-F]{64})\s+(.+)$'){
   $expected=$Matches[1].ToLowerInvariant(); $rel=$Matches[2]
   $file=Join-Path $dir $rel
   $actual=(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
   [pscustomobject]@{path=$rel;matches=($actual -eq $expected);actual=$actual;expected=$expected}
  }
 })
 [pscustomobject]@{role=$r;checked=$rows.Count;mismatches=@($rows|Where-Object{-not $_.matches});rows=$rows}
})
[IO.File]::WriteAllText((Join-Path $stage 'execution001/AUTHOR_CHECKSUM_READBACK.json'),($report|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$report|ForEach-Object{[pscustomobject]@{role=$_.role;checked=$_.checked;mismatches=$_.mismatches.Count}}|ConvertTo-Json
