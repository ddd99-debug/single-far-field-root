$ErrorActionPreference = 'Stop'
$outputDir = Join-Path (Get-Location) 'results/c138'
$utf8 = New-Object System.Text.UTF8Encoding($false)
$taskBytes = [System.IO.File]::ReadAllBytes((Join-Path $outputDir 'TASK.md'))
$pairs = @(
    @('STATEMENT_DRAFT_002.md', 'STATEMENT_PACKET_002.md'),
    @('PROOF_DRAFT_002.md', 'PROOF_PACKET_002.md'),
    @('DEPENDENCIES_DRAFT_002.md', 'DEPENDENCIES_PACKET_002.md')
)
foreach ($pair in $pairs) {
    $destination = Join-Path $outputDir $pair[1]
    if (Test-Path -LiteralPath $destination) { throw "Refusing to replace existing packet: $destination" }
}
foreach ($pair in $pairs) {
    $text = [System.IO.File]::ReadAllText((Join-Path $outputDir $pair[0]))
    $text = $text.Replace('statement draft 002', 'statement packet 002').Replace('proof draft 002', 'proof packet 002').Replace('dependencies draft 002', 'dependencies packet 002')
    $text = $text.Replace("the user's subsequent explicit no-Git/no-Horizon instructions", "the outer coordinator's subsequent explicit native no-Git/no-Horizon dispatch restrictions")
    $text = $text.Replace('Later user instructions prohibit Git writes and Horizon in this author lane', 'Later native coordinator dispatch restrictions prohibit Git writes and Horizon in this author lane')
    $packetBytes = $utf8.GetBytes($text)
    if ($pair[0] -ne 'DEPENDENCIES_DRAFT_002.md') { $packetBytes = $packetBytes + $taskBytes }
    [System.IO.File]::WriteAllBytes((Join-Path $outputDir $pair[1]), $packetBytes)
}
$files = foreach ($pair in $pairs) {
    $packetPath = Join-Path $outputDir $pair[1]
    [ordered]@{
        path = 'results/c138/' + $pair[1]
        bytes = (Get-Item -LiteralPath $packetPath).Length
        sha256 = (Get-FileHash -LiteralPath $packetPath -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}
$binding = [ordered]@{
    problem_id = 'c138'
    packet = '002'
    frozen_at_utc = [DateTime]::UtcNow.ToString('o')
    status = 'AUTHOR_CANDIDATE_FROZEN_UNVERIFIED'
    target_scope = 'Full T_sph: fixed coefficient-one plane, sphere versus arbitrary smooth strictly inner CB obstacle containing the center with connected own exterior'
    RH_MODE = 'RETHLAS_ONLY'
    T0_utc = '2026-10-15T04:52:35.0712709Z'
    hard_end_utc = '2026-10-15T08:52:35.0712709Z'
    requested_model = 'gpt-6-astra'
    requested_effort = 'ultra'
    requested_service_tier = 'priority'
    author_verifier_calls = 0
    helper_status = 'COMPLETED; no reactivation'
    coordinator_controls_verification = $true
    role_cap = 3
    maximum_native_verifiers = 1
    packet001 = 'Preserved; actual correct verdict applies only to restricted algebraic-patch scope'
    general_N_CB = 'NOT_CLAIMED'
    repair_policy = 'Never edit frozen packets; retain and separately number any repair'
    files = @($files)
    lineage = @('data/c138.md', 'results/c138/TASK.md', 'results/c138/RECOVERY_PROMPT_002.md', 'results/c138/PROVENANCE_CORRECTION_002.md', 'data/c138.refs/RUN_CONTRACT.json')
}
$bindingPath = Join-Path $outputDir 'PACKET_BINDING_002.json'
$readyPath = Join-Path $outputDir 'REVIEW_READY_002.json'
$checksumsPath = Join-Path $outputDir 'PACKET_CHECKSUMS_002.sha256'
foreach ($path in @($bindingPath, $readyPath, $checksumsPath)) {
    if (Test-Path -LiteralPath $path) { throw "Refusing to replace existing binding: $path" }
}
$bindingText = ($binding | ConvertTo-Json -Depth 8) + "`n"
[System.IO.File]::WriteAllText($bindingPath, $bindingText, $utf8)
[System.IO.File]::WriteAllText($readyPath, $bindingText, $utf8)
$checksumLines = @($files | ForEach-Object { $_.sha256 + '  ' + $_.path })
[System.IO.File]::WriteAllText($checksumsPath, ($checksumLines -join "`n") + "`n", $utf8)
$binding | ConvertTo-Json -Depth 8
