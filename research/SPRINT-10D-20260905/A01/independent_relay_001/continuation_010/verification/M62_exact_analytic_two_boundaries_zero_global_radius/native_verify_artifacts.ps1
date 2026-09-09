$ErrorActionPreference = 'Stop'
$artifactRoot = $PSScriptRoot
$payload = Get-Content -LiteralPath (Join-Path $artifactRoot 'verification.json') -Raw | ConvertFrom-Json
if (($payload.PSObject.Properties.Name | Sort-Object) -join ',' -ne 'repair_hints,verdict,verification_report') { throw 'Unexpected top-level JSON fields' }
if (($payload.verification_report.PSObject.Properties.Name | Sort-Object) -join ',' -ne 'critical_errors,gaps,summary') { throw 'Unexpected report fields' }
if ($payload.verification_report.summary -isnot [string]) { throw 'Missing summary string' }
$issueCount = @($payload.verification_report.critical_errors).Count + @($payload.verification_report.gaps).Count
if (($payload.verdict -eq 'correct') -ne ($issueCount -eq 0)) { throw 'Strict verdict rule failed' }
if ($payload.verdict -eq 'correct' -and $payload.repair_hints -ne '') { throw 'Correct verdict must have empty repair hints' }
if ($payload.verdict -eq 'wrong' -and [string]::IsNullOrWhiteSpace($payload.repair_hints)) { throw 'Wrong verdict requires repair hints' }
foreach ($artifactName in @('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','CHECKSUMS.sha256','output_receipts.json')) {
    if (-not (Test-Path -LiteralPath (Join-Path $artifactRoot $artifactName) -PathType Leaf)) { throw "Missing artifact: $artifactName" }
}
$checkedCount = 0
foreach ($manifestLine in Get-Content -LiteralPath (Join-Path $artifactRoot 'CHECKSUMS.sha256')) {
    if ($manifestLine -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed manifest line' }
    $expectedHash = $Matches[1]
    $artifactRelativePath = $Matches[2]
    $actualHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $artifactRoot $artifactRelativePath)).Hash.ToLowerInvariant()
    if ($actualHash -ne $expectedHash) { throw "SHA256 mismatch: $artifactRelativePath" }
    $checkedCount++
}
[pscustomobject]@{verification_json_valid=$true; verdict=$payload.verdict; mathematical_issue_count=$issueCount; checksum_entries_verified=$checkedCount} | ConvertTo-Json

