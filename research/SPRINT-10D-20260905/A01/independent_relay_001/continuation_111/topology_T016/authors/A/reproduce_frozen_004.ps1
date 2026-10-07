param([Parameter(Mandatory=$true)][ValidatePattern('^[A-Za-z0-9_-]+$')][string]$Name)
$ErrorActionPreference='Stop'
$authorRoot=[System.IO.Path]::GetFullPath($PSScriptRoot)
$replayRoot=[System.IO.Path]::GetFullPath((Join-Path $authorRoot ('reproductions/'+$Name)))
if(-not $replayRoot.StartsWith($authorRoot+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Output escaped author directory'}
if(Test-Path -LiteralPath $replayRoot){throw 'Use a fresh name; existing reproduction is preserved'}
$binding=Get-Content -LiteralPath (Join-Path $authorRoot 'INITIAL_TRIAL_BINDING_004.json') -Raw | ConvertFrom-Json
foreach($entry in $binding){
    $source=Join-Path $authorRoot ('frozen_trial_002/'+$entry.name)
    if((Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLower() -ne $entry.sha256){throw ('Frozen byte mismatch: '+$entry.name)}
}
$depBinding=Get-Content -LiteralPath (Join-Path $authorRoot 'DEPENDENCY_BINDING_004.json') -Raw | ConvertFrom-Json
$certEntry=$depBinding | Where-Object {$_.copy -like '*C095_CERT.json'}
$certSource=Join-Path $authorRoot 'frozen_dependencies/C095_CERT.json'
if((Get-FileHash -LiteralPath $certSource -Algorithm SHA256).Hash.ToLower() -ne $certEntry.sha256){throw 'CERT byte mismatch'}
New-Item -ItemType Directory -Path $replayRoot | Out-Null
foreach($name in @('trial_core_002.js','recurrence_trial_002.js','check_trial_003.js')){
    Copy-Item -LiteralPath (Join-Path $authorRoot ('frozen_trial_002/'+$name)) -Destination (Join-Path $replayRoot $name)
}
$certTarget=Join-Path $replayRoot 'inputs/c111/C110/topology_T015/review_packet002/dependencies'
New-Item -ItemType Directory -Path $certTarget -Force | Out-Null
Copy-Item -LiteralPath $certSource -Destination (Join-Path $certTarget 'C095_CERT.json')
$started=[DateTime]::UtcNow.ToString('o')
$codes=@()
Push-Location -LiteralPath $replayRoot
try{
    & node 'recurrence_trial_002.js' 1> 'stdout_recurrence.txt' 2> 'stderr_recurrence.txt'
    $codes+=$LASTEXITCODE
    if($LASTEXITCODE -ne 0){throw 'Recurrence run failed; see preserved logs'}
    & node 'check_trial_003.js' 1> 'stdout_selfcheck.txt' 2> 'stderr_selfcheck.txt'
    $codes+=$LASTEXITCODE
    if($LASTEXITCODE -ne 0){throw 'Author self-check failed; see preserved logs'}
}finally{
    Pop-Location
    [pscustomobject]@{started=$started;ended=[DateTime]::UtcNow.ToString('o');output=$replayRoot;exit_codes=$codes;kind='REPRODUCTION_NOT_INDEPENDENT_REVIEW'} | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath (Join-Path $replayRoot 'RECEIPT.json') -Encoding utf8
}
$expected=($binding | Where-Object {$_.name -eq 'RECURRENCE_TRIAL_002.json'}).sha256
$actual=(Get-FileHash -LiteralPath (Join-Path $replayRoot 'RECURRENCE_TRIAL_002.json') -Algorithm SHA256).Hash.ToLower()
[pscustomobject]@{expected=$expected;actual=$actual;byte_identical=($expected -eq $actual)} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $replayRoot 'OUTPUT_COMPARISON.json') -Encoding utf8
if($expected -ne $actual){throw 'Output differs; preserve and inspect before making any acceptance claim'}
Write-Output ('Replay complete: '+$replayRoot)
