$ErrorActionPreference = 'Stop'
$workspacePath = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$assignedOutput = Join-Path $workspacePath 'results\c018_topology\T028\reviews\R2'
if (-not [string]::Equals([IO.Path]::GetFullPath($PSScriptRoot), [IO.Path]::GetFullPath($assignedOutput), [StringComparison]::OrdinalIgnoreCase)) {
    throw 'This script may write only in the assigned R2 directory.'
}
$packetPath = Join-Path $workspacePath 'results\c018_topology\T028\review_packet001'
$expected = [ordered]@{
    'STATEMENT.md' = '981174b2160e57c9a80926f1a756e671e1069792a7a09a47cb967f4a17da1749'
    'PROOF.md' = '71308fc90c6253aad65e2ec5389ddbb604f11d8a2d8eaa4b2e2a849857039592'
    'DEPENDENCIES.md' = '32f93a9a1e377537f8674881e8c46707bfe9bb7e8889c411f04fca4ab4736e4a'
    'FROZEN_BINDING.json' = '50b14d84cd58cdd75322074105de150454f0d673d23c7c0d89a4304fd481dea4'
    'CHECKSUMS.sha256' = 'f8e4a2d2dab7d66a5ad9823e49510e903c14b8ff81f232c1105c1cd173714954'
}
$inputRows = @()
$logLines = @()
$verifiedUtc = [DateTime]::UtcNow.ToString('o')
$lineFeed = [string][char]10
$logLines += "R2 frozen-input byte check at $verifiedUtc"
foreach ($name in $expected.Keys) {
    $inputPath = Join-Path $packetPath $name
    $inputInfo = Get-Item -LiteralPath $inputPath
    $observedHash = (Get-FileHash -LiteralPath $inputPath -Algorithm SHA256).Hash.ToLowerInvariant()
    $hashMatches = $observedHash -ceq $expected[$name]
    $inputRows += [ordered]@{
        path = $inputPath
        bytes = $inputInfo.Length
        sha256 = $observedHash
        expected_sha256 = $expected[$name]
        expected_origin = $(if ($name -in @('STATEMENT.md','PROOF.md','DEPENDENCIES.md')) { 'User assignment and packet binding' } else { 'Initial R2 hash read at 2026-10-07T08:39:22Z' })
        hash_match = $hashMatches
        text_read_scope = 'FULL'
        read_evidence = $(if ($name -eq 'PROOF.md') { 'Tool chunk 32a9ab, full raw text; e7e911, full line-numbered text' } else { 'Tool chunk 95a2db, full raw text' })
    }
    $logLines += "$name bytes=$($inputInfo.Length) sha256=$observedHash match=$hashMatches"
    if (-not $hashMatches) { throw "Frozen input changed: $name" }
}
$binding = Get-Content -LiteralPath (Join-Path $packetPath 'FROZEN_BINDING.json') -Raw | ConvertFrom-Json
if ($binding.object -cne 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001') { throw 'Object identity mismatch.' }
foreach ($entry in $binding.files) {
    $row = $inputRows | Where-Object { [IO.Path]::GetFileName($_.path) -ceq $entry.name }
    if (-not $row -or $row.sha256 -cne $entry.sha256 -or $row.bytes -ne $entry.bytes) { throw "Binding mismatch: $($entry.name)" }
    if ($entry.source_sha256 -cne $entry.sha256) { throw "Declared source hash mismatch: $($entry.name)" }
}
$manifestCount = 0
foreach ($line in (Get-Content -LiteralPath (Join-Path $packetPath 'CHECKSUMS.sha256'))) {
    if ([string]::IsNullOrWhiteSpace($line)) { continue }
    if ($line -notmatch '^([0-9a-f]{64})\s+(.+)$') { throw 'Invalid checksum line.' }
    $listedHash = $Matches[1]
    $listedName = $Matches[2]
    if (-not $expected.Contains($listedName) -or $listedHash -cne $expected[$listedName]) { throw "Checksum mismatch: $listedName" }
    $manifestCount++
}
if ($manifestCount -ne 3) { throw 'Unexpected checksum manifest size.' }
$priorPath = Join-Path $workspacePath 'inputs\c099\continuation_089\root_checks\USER_ATTACHMENT.md'
$priorLines = @(Get-Content -LiteralPath $priorPath | Select-Object -Skip 246 -First 121)
if ($priorLines.Count -ne 121) { throw 'The allowed prior excerpt is incomplete.' }
$priorText = ($priorLines -join $lineFeed) + $lineFeed
$utf8NoBom = [Text.UTF8Encoding]::new($false)
$excerptPath = Join-Path $assignedOutput 'PRIOR_EXCERPT_247_367.txt'
[IO.File]::WriteAllText($excerptPath, $priorText, $utf8NoBom)
$excerptHash = (Get-FileHash -LiteralPath $excerptPath -Algorithm SHA256).Hash.ToLowerInvariant()
$logLines += "Prior read scope: lines 247-367 only, 121 lines; normalized excerpt sha256=$excerptHash"
$readBinding = [ordered]@{
    object = 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001'
    reviewer = 'R2'
    independent_role = 'NONAUTHOR'
    verified_utc = $verifiedUtc
    packet_inputs = $inputRows
    packet_manifest_and_binding_agree = $true
    prior_input = [ordered]@{
        path = $priorPath
        text_read_scope = 'PARTIAL: lines 247-367 inclusive, Appendix A1-A5 only'
        first_line = 247
        last_line = 367
        read_line_count = 121
        original_whole_file_hash = $null
        excerpt_artifact = $excerptPath
        excerpt_encoding = 'UTF-8 without BOM, LF normalized, one final newline'
        excerpt_sha256 = $excerptHash
        initial_read_evidence = 'Tool chunk d0f60e'
    }
    exposure = @(
        'User assignment and repository contract in the conversation',
        'Author titles, dependency-boundary assertions, and limited-contribution labels within the assigned five packet files',
        'Lineage path names in DEPENDENCIES.md and source path strings in FROZEN_BINDING.json; those source files were not opened',
        'Old-history labels C087 and C064 within the permitted Appendix excerpt; no referenced files were opened',
        'Tool metadata names/descriptions inspected at initial setup; no memory/search/verification service invoked'
    )
    prohibited_read_exposure = 'NONE observed: no author RESULT, draft-integration opinion, lead adjudication, other review directory, peer verdict, or verifier verdict read'
    model_assignment = [ordered]@{
        requested_model = 'gpt-6-astra'
        requested_reasoning_effort = 'max'
        requested_fork_context = $false
        actual_backend = 'UNKNOWN'
        actual_model_and_effort_independently_verified = $false
        global_queue = 'UNKNOWN'
        model_probe_performed = $false
    }
    external_service_requests = @()
    packet_writes = @()
    write_scope = $assignedOutput
}
[IO.File]::WriteAllText((Join-Path $assignedOutput 'READ_HASH_BINDING.json'), ($readBinding | ConvertTo-Json -Depth 10) + $lineFeed, $utf8NoBom)
$logLines += 'PASS: all supplied hashes, packet byte counts, object identity, and checksum manifest agree.'
[IO.File]::WriteAllText((Join-Path $assignedOutput 'BINDING_VERIFICATION.log'), ($logLines -join $lineFeed) + $lineFeed, $utf8NoBom)
$logLines | ForEach-Object { Write-Output $_ }
