$ErrorActionPreference='Stop'
if (Test-Path -LiteralPath 'results/c149/CLOSEOUT_FREEZE.json') { throw 'Mathematical closeout is frozen. Verify saved hashes read-only; do not regenerate checkpoint files.' }
$taskRoot=[IO.Path]::GetFullPath((Get-Location).Path)
$utf8=[Text.UTF8Encoding]::new($false)
$resultDir=Join-Path $taskRoot 'results/c149'
$taskText=[IO.File]::ReadAllText((Join-Path $taskRoot 'data/c149.md'),[Text.Encoding]::UTF8)
$proofText=[IO.File]::ReadAllText((Join-Path $resultDir 'PROOF.md'),[Text.Encoding]::UTF8)
$followonText=''
foreach($name in @('DERIVATION_002_COMPLETE_BANK_BOUNDARY_AND_CARRYING_CAP.md','DERIVATION_003_ACTUAL_GAMMA_CUTS_AND_BANK_SWEEP.md','DERIVATION_004_FULL_ATLAS_TEST_OF_CARRYING_FACE.md','DERIVATION_005_ORIGINAL_WITNESS_COMPARISON.md','DERIVATION_006_HARD_NULL_GRAPH_AND_RETAINED_CHARGE.md')) {
 $followonText+="`n"+[IO.File]::ReadAllText((Join-Path $resultDir $name),[Text.Encoding]::UTF8)+"`n"
}
$blueprint="# C149 working blueprint — CHECKPOINT; main target not verified`n`n"+$proofText+$followonText+"`n# Main original target`n`n## statement`n`n"+$taskText+"`n## proof`n`nUNPROVED. The exact first open source-cover arrow is in RESULT.md. Actual scoped acceptance of review_001 A-C and review_002 A-D does not close this main target. D003-D006 remain AUTHOR_RESEARCH.`n"
[IO.File]::WriteAllText((Join-Path $resultDir 'blueprint.md'),$blueprint,$utf8)
$jsonFiles=Get-ChildItem -LiteralPath $resultDir -Filter '*.json' -File -Recurse
foreach($item in $jsonFiles) { $null=([IO.File]::ReadAllText($item.FullName,[Text.Encoding]::UTF8)|ConvertFrom-Json) }
$reqPath=Join-Path $resultDir 'review_001/REQUEST.json'
$reqHash=(Get-FileHash -LiteralPath $reqPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($reqHash -ne '54e8178c95b7694e7e6bf7edaea1e8025566fd49c4f41f295503b8769434aaad'){throw 'Frozen review request changed'}
$req=([IO.File]::ReadAllText($reqPath,[Text.Encoding]::UTF8)|ConvertFrom-Json)
if($req.proof -cne [IO.File]::ReadAllText((Join-Path $resultDir 'review_001/PROOF.md'),[Text.Encoding]::UTF8)){throw 'Inline review proof mismatch'}
if($req.statement -cne [IO.File]::ReadAllText((Join-Path $resultDir 'review_001/STATEMENT.md'),[Text.Encoding]::UTF8)){throw 'Inline review statement mismatch'}
$req2Path=Join-Path $resultDir 'review_002/REQUEST.json'
$req2Hash=(Get-FileHash -LiteralPath $req2Path -Algorithm SHA256).Hash.ToLowerInvariant()
if($req2Hash -ne '8f1702a078c5319eb78da2e7af38de9804949a6b82ca42764512435d32672c0c'){throw 'Frozen review_002 request changed'}
$req2=([IO.File]::ReadAllText($req2Path,[Text.Encoding]::UTF8)|ConvertFrom-Json)
if($req2.proof -cne [IO.File]::ReadAllText((Join-Path $resultDir 'review_002/PROOF.md'),[Text.Encoding]::UTF8)){throw 'Inline review_002 proof mismatch'}
if($req2.statement -cne [IO.File]::ReadAllText((Join-Path $resultDir 'review_002/STATEMENT.md'),[Text.Encoding]::UTF8)){throw 'Inline review_002 statement mismatch'}
$required=@('TARGET_AND_SOURCE_LOCK.md','SOURCE_CYCLE_ATLAS.md','CYCLE_AND_BRANCH_LEDGER.json','STATEMENT.md','PROOF.md','DEPENDENCIES.md','ACTUAL_Q_TRANSPORT.md','COMMON_CORRECTION.md','ACCEPTED_SCOPE_MAP.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd')
foreach($name in $required){if(-not(Test-Path -LiteralPath (Join-Path $resultDir $name))){throw ('Missing required output: '+$name)}}
$objects=Get-ChildItem -LiteralPath $resultDir -File -Recurse | Where-Object {$_.Name -notin @('OBJECT_INDEX.json','CHECKSUMS.sha256')} | Sort-Object FullName | ForEach-Object {
  [ordered]@{path=$_.FullName.Substring($taskRoot.Length+1).Replace('\','/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant();role=if($_.FullName.Contains('\review_001\') -or $_.FullName.Contains('\review_002\')){'FROZEN_REVIEW_PACKET_OR_COORDINATOR_RETURN'}else{'WORKING_CHECKPOINT'}}
}
[IO.File]::WriteAllText((Join-Path $resultDir 'OBJECT_INDEX.json'),([ordered]@{generated_utc=[DateTime]::UtcNow.ToString('o');scope='C149 activation-owned objects only; no canonical promotion';objects=$objects}|ConvertTo-Json -Depth 6),$utf8)
$hashLines=Get-ChildItem -LiteralPath $resultDir -File -Recurse | Where-Object {$_.FullName -ne (Join-Path $resultDir 'CHECKSUMS.sha256')} | Sort-Object FullName | ForEach-Object {(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.FullName.Substring($resultDir.Length+1).Replace('\','/')}
[IO.File]::WriteAllText((Join-Path $resultDir 'CHECKSUMS.sha256'),(($hashLines -join "`n")+"`n"),$utf8)
Write-Output ('Required outputs present: '+$required.Count)
Write-Output ('JSON files parsed: '+@($jsonFiles).Count)
Write-Output ('Frozen request and inline statement/proof match: '+$reqHash)
Write-Output ('Frozen review_002 request and inline statement/proof match: '+$req2Hash)
Write-Output ('Indexed objects: '+@($objects).Count)
