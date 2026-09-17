$ErrorActionPreference = 'Stop'
$taskResult = (Resolve-Path -LiteralPath $PSScriptRoot).Path
$taskRunId = Split-Path -Leaf $taskResult
$taskWorkspace = (Resolve-Path -LiteralPath (Join-Path $taskResult '../..')).Path
$taskMemory = Join-Path $taskWorkspace ('memory/' + $taskRunId)
$taskAuditLogs = Join-Path $taskResult 'audit_logs'
New-Item -ItemType Directory -Path $taskAuditLogs -Force | Out-Null
$taskChannels = @('statement_checks', 'reference_checks', 'verification_reports', 'failed_checks', 'events')
foreach ($taskChannel in $taskChannels) {
    Copy-Item -LiteralPath (Join-Path $taskMemory ($taskChannel + '.jsonl')) -Destination (Join-Path $taskAuditLogs ($taskChannel + '.jsonl'))
}
Copy-Item -LiteralPath (Join-Path $taskMemory 'meta.json') -Destination (Join-Path $taskAuditLogs 'meta.json')
$taskPayload = Get-Content -LiteralPath (Join-Path $taskResult 'verification.json') -Raw | ConvertFrom-Json
$taskKeys = @($taskPayload.PSObject.Properties.Name | Sort-Object)
if (($taskKeys -join ',') -ne 'repair_hints,verification_report,verdict') { throw 'Unexpected top-level JSON fields.' }
$taskReportKeys = @($taskPayload.verification_report.PSObject.Properties.Name | Sort-Object)
if (($taskReportKeys -join ',') -ne 'critical_errors,gaps,summary') { throw 'Unexpected report JSON fields.' }
if ($taskPayload.verdict -ne 'correct') { throw 'Unexpected verdict.' }
if (@($taskPayload.verification_report.critical_errors).Count -ne 0) { throw 'Critical errors present.' }
if (@($taskPayload.verification_report.gaps).Count -ne 0) { throw 'Gaps present.' }
if ($taskPayload.repair_hints -ne '') { throw 'Unexpected repair hints.' }
if ([string]::IsNullOrWhiteSpace($taskPayload.verification_report.summary)) { throw 'Empty summary.' }
$taskRequired = @('RESULT.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd', 'verification.json', 'prompt.md', 'independent_reviews.json', 'reference_search_arxiv.json', 'reference_search_web.json', 'reference_context_web.json', 'write_output_receipt.json')
foreach ($taskRequiredFile in $taskRequired) {
    if (-not (Test-Path -LiteralPath (Join-Path $taskResult $taskRequiredFile) -PathType Leaf)) { throw ('Missing artifact: ' + $taskRequiredFile) }
}
$taskStatements = @(Get-Content -LiteralPath (Join-Path $taskAuditLogs 'statement_checks.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
$taskReferences = @(Get-Content -LiteralPath (Join-Path $taskAuditLogs 'reference_checks.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
$taskIssueCount = 0
foreach ($taskRecord in @($taskStatements + $taskReferences)) {
    $taskIssueCount += @($taskRecord.record.critical_errors).Count
    $taskIssueCount += @($taskRecord.record.gaps).Count
}
if ($taskIssueCount -ne 0) { throw 'Persisted findings disagree with verdict.' }
$taskValidation = [ordered]@{
    json_schema_valid = $true
    strict_verdict_rule_valid = $true
    required_artifacts_present = $true
    statement_check_records = $taskStatements.Count
    reference_check_records = $taskReferences.Count
    critical_errors_and_gaps = $taskIssueCount
    mathematical_computation_used = $false
    exclusions_from_checksums = @('CHECKSUMS.sha256 (self)', 'log.md (runtime-owned live log)')
}
$taskUtf8 = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText((Join-Path $taskResult 'artifact_validation.json'), (($taskValidation | ConvertTo-Json -Depth 6) + [Environment]::NewLine), $taskUtf8)
$taskFiles = @(Get-ChildItem -LiteralPath $taskResult -File -Recurse | Where-Object { $_.FullName -ne (Join-Path $taskResult 'CHECKSUMS.sha256') -and $_.FullName -ne (Join-Path $taskResult 'log.md') } | Sort-Object FullName)
$taskHashLines = foreach ($taskFile in $taskFiles) {
    $taskRelative = $taskFile.FullName.Substring($taskResult.Length + 1).Replace('\', '/')
    $taskDigest = (Get-FileHash -LiteralPath $taskFile.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $taskDigest + '  ' + $taskRelative
}
[System.IO.File]::WriteAllText((Join-Path $taskResult 'CHECKSUMS.sha256'), (($taskHashLines -join [Environment]::NewLine) + [Environment]::NewLine), $taskUtf8)
foreach ($taskHashLine in (Get-Content -LiteralPath (Join-Path $taskResult 'CHECKSUMS.sha256'))) {
    $taskExpected = $taskHashLine.Substring(0, 64)
    $taskRelative = $taskHashLine.Substring(66)
    $taskActual = (Get-FileHash -LiteralPath (Join-Path $taskResult $taskRelative) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($taskExpected -ne $taskActual) { throw ('Checksum mismatch: ' + $taskRelative) }
}
Write-Output ('Artifact validation passed; ' + $taskFiles.Count + ' SHA-256 entries verified.')
