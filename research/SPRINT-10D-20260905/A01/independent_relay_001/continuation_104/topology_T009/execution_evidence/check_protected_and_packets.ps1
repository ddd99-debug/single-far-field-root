$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$stage=Join-Path $workspace 'results/c018_topology/T009'
$protected=Get-Content -Raw (Join-Path $stage 'execution_evidence/PROTECTED_INITIAL.json') | ConvertFrom-Json
$bad=@()
foreach($item in $protected){
 $full=[System.IO.Path]::GetFullPath((Join-Path $workspace $item.path))
 if(-not $full.StartsWith($workspace+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Protected path escaped workspace'}
 if(-not(Test-Path -LiteralPath $full)){$bad+=@{path=$item.path;status='missing'};continue}
 $sha=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
 if($sha -ne $item.sha256){$bad+=@{path=$item.path;expected=$item.sha256;actual=$sha}}
}
$packetChecks=@()
foreach($packetName in @('submission01','submission02')){
 $packet=Join-Path $stage $packetName
 $binding=Get-Content -Raw (Join-Path $packet 'BINDING.json') | ConvertFrom-Json
 $mismatch=@()
 foreach($item in $binding.files){$full=Join-Path $packet $item.path;$sha=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant();if($sha -ne $item.sha256){$mismatch+=@{path=$item.path;expected=$item.sha256;actual=$sha}}}
 $packetChecks+=@{packet=$packetName;entries=$binding.files.Count;mismatches=$mismatch}
}
$result=[ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');protected_entries=$protected.Count;protected_mismatches=$bad;packets=$packetChecks;final_ready_exists=(Test-Path -LiteralPath (Join-Path $stage 'FINAL_READY.json'))}
$out=Join-Path $stage ('execution_evidence/INTEGRITY_'+[DateTime]::UtcNow.ToString('yyyyMMddTHHmmssZ')+'.json')
[System.IO.File]::WriteAllText($out,($result|ConvertTo-Json -Depth 12),[System.Text.UTF8Encoding]::new($false))
$result|ConvertTo-Json -Depth 12
