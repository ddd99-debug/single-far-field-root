$ErrorActionPreference = 'Stop'
$r2Root = $PSScriptRoot
$r2ExpectedReport = 'aa45e777e2df521859c83d4cf677611758c41c40eb5424a9e839d55bdae2a489'
$r2ReportHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $r2Root 'REPORT.md')).Hash.ToLowerInvariant()
if ($r2ReportHash -ne $r2ExpectedReport) { throw 'First report changed before freeze' }
$r2Files = @('REPORT.md','EXPOSURE.md','REQUEST_RECORD.md','SOURCE_BINDING.json','EXECUTION_RECORDS_01.json','EXECUTION_RECORDS_02.json','reproduction_001/radial_exact_polynomials.mjs','reproduction_001/radial_exact_polynomials.output.txt','reproduction_001/EXACT_COMMAND.ps1','FREEZE_COMMAND.ps1')
$r2Bound = @()
foreach ($r2Relative in $r2Files) {
  $r2Path = Join-Path $r2Root $r2Relative
  $r2Bound += [pscustomobject]@{path=$r2Relative;bytes=(Get-Item -LiteralPath $r2Path).Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $r2Path).Hash.ToLowerInvariant()}
}
$r2Freeze = [ordered]@{role='R2';task='C103/c018_topology/T008';packet='submission02';frozen_utc=[DateTime]::UtcNow.ToString('o');first_report=$true;report_sha256=$r2ReportHash;terminal_verdict='PROVED';scope='Independent review of the exact frozen nearby mirror-wall exclusion theorem only';carrying_repair_authored=$false;verifier_requested=$false;descendants_created=0;owned_pending_requests=@();hidden_global_queues='UNKNOWN';requested_model='gpt-6-astra';requested_reasoning_effort='ultra';requested_fork_context=$false;launch_attestation='UNAVAILABLE';backend='UNKNOWN';files=$r2Bound}
$r2FreezePath = Join-Path $r2Root 'REPORT_FREEZE.json'
if (Test-Path -LiteralPath $r2FreezePath) { throw 'Refusing to overwrite report freeze' }
[IO.File]::WriteAllText($r2FreezePath,($r2Freeze | ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$r2FreezeHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $r2FreezePath).Hash.ToLowerInvariant()
$r2Return = "REPORT_SHA256=$r2ReportHash`nREPORT_FREEZE_SHA256=$r2FreezeHash`nFIRST_REPORT_FROZEN=True`nOWNED_PENDING_REQUESTS=0`nHIDDEN_GLOBAL_QUEUES=UNKNOWN`n"
$r2ReturnPath = Join-Path $r2Root 'FREEZE_RETURN.txt'
if (Test-Path -LiteralPath $r2ReturnPath) { throw 'Refusing to overwrite freeze return' }
[IO.File]::WriteAllText($r2ReturnPath,$r2Return,[Text.UTF8Encoding]::new($false))
$r2Lines = @()
foreach ($r2Relative in ($r2Files + @('REPORT_FREEZE.json','FREEZE_RETURN.txt'))) {
  $r2Hash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $r2Root $r2Relative)).Hash.ToLowerInvariant()
  $r2Lines += $r2Hash + '  ' + $r2Relative
}
$r2ChecksumsPath = Join-Path $r2Root 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $r2ChecksumsPath) { throw 'Refusing to overwrite checksums' }
[IO.File]::WriteAllText($r2ChecksumsPath,($r2Lines -join "`n")+"`n",[Text.UTF8Encoding]::new($false))
[Console]::Write($r2Return)

