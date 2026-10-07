$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location) 'results/c018_topology/T009'
$sets=@(Get-ChildItem -LiteralPath (Join-Path $stage 'authors'),(Join-Path $stage 'reviews') -Recurse -File -Filter '*.sha256')
$checks=@()
foreach($set in $sets){
 $count=0;$bad=@()
 $resolutionBase=$set.DirectoryName
 if($set.Name -eq 'PARENT_CHECKSUMS_REFERENCE.sha256'){$resolutionBase=[System.IO.Directory]::GetParent($set.DirectoryName).FullName}
 foreach($line in [System.IO.File]::ReadAllLines($set.FullName)){
  if($line -notmatch '^([0-9a-fA-F]{64})\s+(.+)$'){continue}
  $want=$Matches[1].ToLowerInvariant();$relative=$Matches[2].Trim();$full=[System.IO.Path]::GetFullPath((Join-Path $resolutionBase $relative));$count++
  if(-not $full.StartsWith($stage+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Role manifest path escaped stage'}
  if(-not(Test-Path -LiteralPath $full)){$bad+=@{path=$relative;reason='missing'};continue}
  $got=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
  if($got -ne $want){$bad+=@{path=$relative;expected=$want;actual=$got}}
 }
 $checks+=@{manifest=$set.FullName.Substring($stage.Length+1).Replace('\','/');resolution_base=$resolutionBase.Substring($stage.Length+1).Replace('\','/');entries=$count;mismatches=$bad}
}
$record=[ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');sets=$checks;total_mismatches=@($checks|ForEach-Object{$_.mismatches}).Count}
[System.IO.File]::WriteAllText((Join-Path $stage 'execution_evidence/ROLE_MANIFEST_INTEGRITY.json'),($record|ConvertTo-Json -Depth 9),[System.Text.UTF8Encoding]::new($false))
$record|ConvertTo-Json -Depth 9
