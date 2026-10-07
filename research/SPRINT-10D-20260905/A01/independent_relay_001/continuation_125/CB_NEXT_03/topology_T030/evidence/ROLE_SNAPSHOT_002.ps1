$root=(Get-Location).Path
$stage=Join-Path $root 'results/c018_topology/T030'
$lineage=Join-Path $stage 'prompt_lineage'
$roles=@()
foreach($role in @('A','B','C','R1','R2')){
 $argFile=Join-Path $lineage ($role+'_spawn_args.json')
 $retFile=Join-Path $lineage ($role+'_spawn_return.json')
 $spawnArgs=Get-Content -Raw -LiteralPath $argFile | ConvertFrom-Json
 $spawnReturn=Get-Content -Raw -LiteralPath $retFile | ConvertFrom-Json
 $closeFile=Join-Path $lineage ($role+'_close_return.json')
 $close=$null
 if(Test-Path -LiteralPath $closeFile){$close=Get-Content -Raw -LiteralPath $closeFile | ConvertFrom-Json}
 $roles+= [pscustomobject]@{role=$role;spawn_args=$spawnArgs;spawn_return=$spawnReturn;close_return=$close}
}
[pscustomobject]@{recorded_utc=[DateTime]::UtcNow.ToString('o');roles=$roles;backend='UNKNOWN';global_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED'} | ConvertTo-Json -Depth 30 | Set-Content -LiteralPath (Join-Path $stage 'ROLE_REQUEST_SNAPSHOT_002.json') -Encoding utf8
Get-Content -Raw -LiteralPath (Join-Path $stage 'ROLE_REQUEST_SNAPSHOT_002.json')
