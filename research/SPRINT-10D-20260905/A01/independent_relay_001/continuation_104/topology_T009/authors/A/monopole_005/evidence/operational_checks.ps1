$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$parentRoot = Join-Path $taskRoot 'results/c018_topology/T009/authors/A'
$addendumRoot = Join-Path $parentRoot 'monopole_005'
$evidenceRoot = Join-Path $addendumRoot 'evidence'
$parentChecksums = Join-Path $parentRoot 'CHECKSUMS.sha256'
$parentExpectedHash = 'ac31389687df8f2fcfffccca40e9988fe478205bb50904ed569376c51934d5f9'
$parentHash = (Get-FileHash -LiteralPath $parentChecksums -Algorithm SHA256).Hash.ToLowerInvariant()
$parentMismatches = @()
$parentCount = 0
foreach ($line in Get-Content -LiteralPath $parentChecksums) {
    if ($line -match '^([0-9a-f]{64})  (.+)$') {
        $parentCount++
        $expected = $Matches[1]
        $relative = $Matches[2]
        $actual = (Get-FileHash -LiteralPath (Join-Path $parentRoot $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($actual -ne $expected) { $parentMismatches += $relative }
    }
}
$readPath = Join-Path $addendumRoot 'READ_INDEX.json'
$readIndex = Get-Content -LiteralPath $readPath -Raw | ConvertFrom-Json
$missing = @()
foreach ($entry in $readIndex.entries) {
    $sourcePath = Join-Path $taskRoot $entry.path
    if (-not (Test-Path -LiteralPath $sourcePath -PathType Leaf)) { $missing += $entry.path; continue }
    $entry | Add-Member -NotePropertyName sha256_at_closeout -NotePropertyValue ((Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()) -Force
    $entry | Add-Member -NotePropertyName bytes_at_closeout -NotePropertyValue (Get-Item -LiteralPath $sourcePath).Length -Force
}
$readIndex | Add-Member -NotePropertyName hash_utc -NotePropertyValue ([DateTime]::UtcNow.ToString('o')) -Force
$readIndex | ConvertTo-Json -Depth 15 | Set-Content -LiteralPath $readPath -Encoding utf8
$totalAppends = 0
$lateAppends = 0
$totalBranches = 0
$lateBranches = 0
foreach ($channel in @('proof_steps','failed_paths','events','branch_states')) {
    foreach ($line in Get-Content -LiteralPath (Join-Path $taskRoot "memory/c018_topology/T009/$channel.jsonl")) {
        if (-not $line.Contains('C104_AUTHOR_A_spectral_actual_transport')) { continue }
        $entry = $line | ConvertFrom-Json
        if ($entry.record.branch_id -ne 'C104_AUTHOR_A_spectral_actual_transport') { continue }
        if ($channel -eq 'branch_states') {
            $totalBranches++
            if ($entry.record.state.addendum -eq 'monopole_005') { $lateBranches++ }
        } else {
            $totalAppends++
            if ($entry.record.late_addendum -eq 'monopole_005') { $lateAppends++ }
        }
    }
}
$receipts = @(Get-Content -LiteralPath (Join-Path $evidenceRoot 'MEMORY_RECEIPTS.json') -Raw | ConvertFrom-Json)
$receiptErrors = @()
foreach ($receipt in $receipts) {
    if ($receipt.response.isError -or $receipt.response.structuredContent.status -ne 'ok') { $receiptErrors += $receipt.request }
}
$counts = [ordered]@{
    role='AUTHOR_A'; addendum='monopole_005'; same_context=$true
    late_memory_append=$lateAppends; late_branch_update=$lateBranches
    cumulative_memory_append=$totalAppends; cumulative_branch_update=$totalBranches
    late_memory_search=0; cumulative_memory_search=1; memory_init=0
    late_mathematical_executions=0; late_theorem_searches=0; late_web_searches=0
    late_full_public_papers=0; late_descendants=0; late_reviewers=0; late_verifier_calls=0
    late_read_index_paths=@($readIndex.entries).Count
    late_B_C_outputs_read=0; late_nonauthor_reports_read=0; late_verifier_reports_read=0
    pending_requests=0; native_receipts=$receipts.Count
}
$counts | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $evidenceRoot 'OPERATION_COUNTS.json') -Encoding utf8
$statePath = Join-Path $addendumRoot 'STATE_DELTA.json'
$state = Get-Content -LiteralPath $statePath -Raw | ConvertFrom-Json
$state | Add-Member -NotePropertyName preferred_proof -NotePropertyValue 'PROOF_EXACT_COMPARISON.md with PROOF.md Sections 1–4' -Force
$state | Add-Member -NotePropertyName prior_PROOF_preserved_after_refinement -NotePropertyValue $true -Force
$state | Add-Member -NotePropertyName normal_R_bound_claimed -NotePropertyValue $false -Force
$state | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $statePath -Encoding utf8
$jsonFiles = @(Get-ChildItem -LiteralPath $addendumRoot -Recurse -File -Filter '*.json' | Where-Object { $_.Name -ne 'VALIDATION.json' })
foreach ($file in $jsonFiles) { Get-Content -LiteralPath $file.FullName -Raw | ConvertFrom-Json | Out-Null }
$ok = $parentCount -eq 24 -and $parentMismatches.Count -eq 0 -and $parentHash -eq $parentExpectedHash -and $missing.Count -eq 0 -and $lateAppends -eq 3 -and $lateBranches -eq 2 -and $totalAppends -eq 11 -and $totalBranches -eq 4 -and $receiptErrors.Count -eq 0 -and $receipts.Count -eq 5
$validation = [ordered]@{
    utc=[DateTime]::UtcNow.ToString('o'); operational_only=$true
    status=$(if ($ok) {'PASS'} else {'FAIL'})
    parent_checksum_entries=$parentCount; parent_mismatches=$parentMismatches
    parent_checksum_file_unchanged=($parentHash -eq $parentExpectedHash)
    parent_checksum_sha256=$parentHash
    missing_sources=$missing; read_index_count=@($readIndex.entries).Count
    json_files_parsed=$jsonFiles.Count; native_receipt_errors=$receiptErrors
    preserved_proof_sha256=(Get-FileHash -LiteralPath (Join-Path $addendumRoot 'PROOF.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    preferred_proof_sha256=(Get-FileHash -LiteralPath (Join-Path $addendumRoot 'PROOF_EXACT_COMPARISON.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    mathematical_verification_claimed=$false
}
$validation | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $evidenceRoot 'VALIDATION.json') -Encoding utf8
$raw = [ordered]@{validation=$validation;counts=$counts} | ConvertTo-Json -Depth 15
$raw | Set-Content -LiteralPath (Join-Path $evidenceRoot 'operational_checks.stdout.json') -Encoding utf8
$checksumLines = @(Get-ChildItem -LiteralPath $addendumRoot -Recurse -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object FullName | ForEach-Object {
    $relative=$_.FullName.Substring($addendumRoot.Length+1).Replace('\','/')
    $hash=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    "$hash  $relative"
})
$checksumLines | Set-Content -LiteralPath (Join-Path $addendumRoot 'CHECKSUMS.sha256') -Encoding utf8
[ordered]@{status=$validation.status;parent_entries=$parentCount;parent_mismatches=$parentMismatches;parent_checksum_unchanged=$validation.parent_checksum_file_unchanged;late_appends=$lateAppends;late_branch_updates=$lateBranches;cumulative_appends=$totalAppends;cumulative_branch_updates=$totalBranches;source_index=@($readIndex.entries).Count;native_receipts=$receipts.Count;addendum_checksum_entries=$checksumLines.Count} | ConvertTo-Json -Depth 10
if (-not $ok) { throw 'Late-addendum operational validation failed; inspect preserved records.' }

