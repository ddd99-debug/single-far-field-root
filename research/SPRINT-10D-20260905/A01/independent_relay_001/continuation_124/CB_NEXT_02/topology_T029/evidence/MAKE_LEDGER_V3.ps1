$ErrorActionPreference='Stop'
$sourcePath=Join-Path (Get-Location).Path 'results/c018_topology/T029/evidence/BUILD_LEDGER_V2.ps1'
$destPath=Join-Path (Get-Location).Path 'results/c018_topology/T029/evidence/BUILD_LEDGER_V3.ps1'
if(Test-Path -LiteralPath $destPath){throw 'Refusing overwrite v3'}
$text=Get-Content -LiteralPath $sourcePath -Raw
$text=$text.Replace('function H(','function GetT029Hash(').Replace('H $','GetT029Hash $')
$text=$text.Replace('function J(','function ReadT029Json(').Replace('J (','ReadT029Json (').Replace('J $','ReadT029Json $')
$text=$text.Replace('function Save(','function SaveT029New(').Replace("Save '","SaveT029New '")
$text=$text.Replace('function Body(','function GetT029Payload(').Replace('Body (','GetT029Payload (')
[IO.File]::WriteAllText($destPath,$text,[Text.UTF8Encoding]::new($false))
[ordered]@{source_sha256=(Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant();v3_sha256=(Get-FileHash -LiteralPath $destPath -Algorithm SHA256).Hash.ToLowerInvariant();change='Task-specific function names avoid existing h alias; no mathematical edits';v3_executed=$false}|ConvertTo-Json

