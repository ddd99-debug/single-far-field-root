$ErrorActionPreference='Stop'
$base=(Resolve-Path -LiteralPath 'results/c018_topology/T030/candidate002').Path
$bp=Join-Path $base 'FROZEN_BINDING.json'
if(Test-Path -LiteralPath $bp){throw 'Refuse overwrite frozen binding'}
$files=@(Get-ChildItem -LiteralPath $base -Recurse -File | Sort-Object FullName)
$records=@($files | ForEach-Object {[ordered]@{path=$_.FullName.Substring($base.Length+1).Replace('\','/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}})
[ordered]@{packet='T030/candidate002';frozen_utc=[DateTime]::UtcNow.ToString('o');files=$records;validation='STATEMENT conclusions1-4 only';previous_packet='candidate001 unreviewed and unchanged';immutability='Any carrying repair requires new frozen version and independent coverage'} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $bp -Encoding utf8
Get-Content -LiteralPath $bp -Raw

