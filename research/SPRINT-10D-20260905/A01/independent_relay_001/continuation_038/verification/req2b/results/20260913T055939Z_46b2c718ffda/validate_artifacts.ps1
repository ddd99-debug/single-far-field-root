$ErrorActionPreference = 'Stop'
$taskResultDir = $PSScriptRoot
$taskPayload = Get-Content -LiteralPath (Join-Path $taskResultDir 'verification.json') -Raw | ConvertFrom-Json
$taskKeys = @($taskPayload.PSObject.Properties.Name)
if ((($taskKeys | Sort-Object) -join ',') -ne 'repair_hints,verdict,verification_report') { throw 'Unexpected JSON keys' }
$taskIssues = @($taskPayload.verification_report.critical_errors).Count + @($taskPayload.verification_report.gaps).Count
if ($taskPayload.verdict -eq 'correct') {
    if ($taskIssues -ne 0 -or $taskPayload.repair_hints -ne '') { throw 'Invalid correct verdict' }
} elseif ($taskPayload.verdict -eq 'wrong') {
    if ($taskIssues -eq 0 -or [string]::IsNullOrWhiteSpace($taskPayload.repair_hints)) { throw 'Invalid wrong verdict' }
} else { throw 'Invalid verdict vocabulary' }
$taskChecksumFile = Join-Path $taskResultDir 'CHECKSUMS.sha256'
$taskCheckedFiles = 0
foreach ($taskLine in Get-Content -LiteralPath $taskChecksumFile) {
    if ($taskLine -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed checksum line' }
    $taskExpected = $Matches[1]
    $taskRelative = $Matches[2]
    $taskAbsolute = [IO.Path]::GetFullPath((Join-Path $taskResultDir $taskRelative))
    if (-not $taskAbsolute.StartsWith($taskResultDir + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Checksum path outside result directory' }
    $taskActual = (Get-FileHash -LiteralPath $taskAbsolute -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($taskActual -ne $taskExpected) { throw ('Checksum mismatch: ' + $taskRelative) }
    $taskCheckedFiles++
}
Write-Output ('JSON contract valid; verified ' + $taskCheckedFiles + ' file checksums.')
