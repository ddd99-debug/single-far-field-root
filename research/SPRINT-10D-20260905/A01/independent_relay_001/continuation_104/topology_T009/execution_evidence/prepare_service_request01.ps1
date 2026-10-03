$ErrorActionPreference='Stop'
$root=Join-Path (Get-Location) 'results/c018_topology/T009'
$packet=Join-Path $root 'submission02'
$target=Join-Path $root 'verification'
if(-not(Test-Path -LiteralPath $target)){New-Item -ItemType Directory -Path $target | Out-Null}
$requestPath=Join-Path $target 'REQUEST_001.json'
if(Test-Path -LiteralPath $requestPath){throw 'Request already preserved; do not overwrite'}
$request=[ordered]@{statement=[System.IO.File]::ReadAllText((Join-Path $packet 'STATEMENT.md'));proof=[System.IO.File]::ReadAllText((Join-Path $packet 'SERVICE_PROOF.md'))}
$binding=Get-Content -Raw (Join-Path $packet 'BINDING.json') | ConvertFrom-Json
foreach($name in @('STATEMENT.md','SERVICE_PROOF.md')){$expected=$binding.files | Where-Object path -eq $name;$actual=(Get-FileHash -LiteralPath (Join-Path $packet $name) -Algorithm SHA256).Hash.ToLowerInvariant();if($actual -ne $expected.sha256){throw 'Frozen payload hash mismatch'}}
[System.IO.File]::WriteAllText($requestPath,($request|ConvertTo-Json -Depth 4),[System.Text.UTF8Encoding]::new($false))
$request|ConvertTo-Json -Depth 4 -Compress
