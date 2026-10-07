$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T030').Path
$workspace=(Get-Location).Path
$checks=[Collections.Generic.List[object]]::new()
function Check-One([string]$path,[string]$expected,[string]$kind){
 $actual=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
 $checks.Add([pscustomobject]@{kind=$kind;path=$path.Substring($workspace.Length+1).Replace('\','/');expected=$expected;actual=$actual;equal=($actual -eq $expected.ToLowerInvariant())})
}
foreach($role in @('A','B','C')){
 $roleDir=Join-Path $stage ('authors/'+$role)
 foreach($line in Get-Content -LiteralPath (Join-Path $roleDir 'CHECKSUMS.sha256')){
  if($line -match '^([a-fA-F0-9]{64})\s+(.+)$'){
   $expected=$Matches[1];$relative=$Matches[2]
   $target=[IO.Path]::GetFullPath((Join-Path $roleDir $relative))
   if(-not $target.StartsWith($roleDir+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Hash target escaped role directory'}
   Check-One $target $expected ('author-'+$role)
  }elseif($line.Trim()){throw ('Malformed checksum entry: '+$line)}
 }
}
foreach($packet in @('candidate001','candidate002')){
 $p=Join-Path $stage $packet
 $binding=Get-Content -Raw -LiteralPath (Join-Path $p 'FROZEN_BINDING.json')|ConvertFrom-Json
 foreach($row in $binding.files){Check-One (Join-Path $p $row.path) $row.sha256 $packet}
}
$sb=Get-Content -Raw -LiteralPath (Join-Path $stage 'candidate002/SOURCE_BINDING.json')|ConvertFrom-Json
foreach($row in $sb.records){Check-One (Join-Path $workspace $row.source) $row.sha256 'unchanged-carrying-source'}
$input=Get-Content -Raw -LiteralPath (Join-Path $stage 'INPUT_HASH_CHECK_001.json')|ConvertFrom-Json
foreach($row in $input.sources){Check-One (Join-Path $workspace $row.path) $row.sha256 'unchanged-mandatory-input'}
$bad=@($checks|Where-Object {-not $_.equal})
$record=[pscustomobject]@{at_utc=[DateTime]::UtcNow.ToString('o');checks=$checks;count=$checks.Count;failures=$bad;scope='Byte readback only; no proof verdict, Goal/Git action, or all-workspace preservation audit'}
$record|ConvertTo-Json -Depth 8|Set-Content -LiteralPath (Join-Path $stage 'AUTHOR_PACKET_READBACK_001.json') -Encoding utf8
[pscustomobject]@{checks=$checks.Count;failure_count=$bad.Count;failures=$bad}|ConvertTo-Json -Depth 6
if($bad.Count){exit 1}
