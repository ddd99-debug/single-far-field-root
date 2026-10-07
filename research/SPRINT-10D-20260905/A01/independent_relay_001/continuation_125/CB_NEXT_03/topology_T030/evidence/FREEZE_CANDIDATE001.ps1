$ErrorActionPreference='Stop'
$base=(Resolve-Path -LiteralPath 'results/c018_topology/T030/candidate001').Path
$bindingPath=Join-Path $base 'FROZEN_BINDING.json'
if(Test-Path -LiteralPath $bindingPath){throw 'Refuse overwrite frozen binding'}
$files=@(Get-ChildItem -LiteralPath $base -Recurse -File | Sort-Object FullName)
$records=@($files | ForEach-Object {
 [ordered]@{path=$_.FullName.Substring($base.Length+1).Replace('\','/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
})
[ordered]@{packet='T030/candidate001';frozen_utc=[DateTime]::UtcNow.ToString('o');files=$records;validation='STATEMENT conclusions1-3 only';author_status='No independent verdict yet';immutability='No subsequent edit; repairs require new version'} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $bindingPath -Encoding utf8
Get-Content -LiteralPath $bindingPath -Raw

