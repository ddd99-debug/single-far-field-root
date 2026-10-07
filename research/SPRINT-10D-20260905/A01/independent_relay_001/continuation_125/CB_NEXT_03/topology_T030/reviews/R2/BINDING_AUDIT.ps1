param([switch]$WriteReadBinding)
$ErrorActionPreference = 'Stop'
$candidatePath = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../candidate002'))
$frozen = Get-Content -Raw -LiteralPath (Join-Path $candidatePath 'FROZEN_BINDING.json') | ConvertFrom-Json
$sourceBinding = Get-Content -Raw -LiteralPath (Join-Path $candidatePath 'SOURCE_BINDING.json') | ConvertFrom-Json
$coverage = @{
    'STATEMENT.md' = @{ lines=34; display='020d1a' }
    'PROOF.md' = @{ lines=125; display='cbe510' }
    'DEPENDENCIES.md' = @{ lines=31; display='020d1a' }
    'REVISION_FROM001.md' = @{ lines=8; display='020d1a' }
    'FROZEN_BINDING.json' = @{ lines=69; display='020d1a' }
    'SOURCE_BINDING.json' = @{ lines=55; display='020d1a' }
    'dependencies/C033_COMPLETE.md' = @{ lines=150; display='63ab70' }
    'priors/C097_E_STATEMENT.md' = @{ lines=7; display='bcda99' }
    'priors/C097_E_PROOF.md' = @{ lines=79; display='bcda99' }
    'priors/C084_R3_STATEMENT.md' = @{ lines=35; display='ea3c6b' }
    'priors/C084_R3_PROOF.md' = @{ lines=135; display='ea3c6b' }
    'priors/C088_R2_PROOF.md' = @{ lines=214; display='447202 plus repair 09fae2' }
    'priors/C088_HIDDEN_DEFECT.md' = @{ lines=154; display='85a2f5' }
}
$expectedDirect = @{
    'STATEMENT.md'='a28018696e7da1ae6df100d48ce8cfb863ac122b6d2e72f76a23157c09f8bf6b'
    'PROOF.md'='61ccb38fbad8984ea548c3054be6674954f89b387d3bdb30a861a2d8e0796738'
    'FROZEN_BINDING.json'='9e8c17d3665b0025832d2a9f7914aa4912d325753c252a1d53b51b2a6a664672'
}
$records = @(foreach ($rel in ($coverage.Keys | Sort-Object)) {
    $filePath = Join-Path $candidatePath $rel
    $item = Get-Item -LiteralPath $filePath
    $sha = (Get-FileHash -LiteralPath $filePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $lineCount = @(Get-Content -LiteralPath $filePath).Count
    $entry = @($frozen.files | Where-Object { $_.path -eq $rel })
    $manifestStatus = 'NOT_LISTED_SELF_BINDING'
    if ($entry.Count -gt 0) {
        if ($entry.Count -ne 1 -or $sha -ne $entry[0].sha256 -or $item.Length -ne $entry[0].bytes) {
            throw ('Frozen manifest mismatch: ' + $rel)
        }
        $manifestStatus = 'MATCH'
    }
    if ($expectedDirect.ContainsKey($rel) -and $sha -ne $expectedDirect[$rel]) {
        throw ('Direct/initial hash mismatch: ' + $rel)
    }
    if ($lineCount -ne $coverage[$rel].lines) { throw ('Read line-count mismatch: ' + $rel) }
    $reads = @(@{ first_line=1; last_line=$lineCount; status='FULL'; display=$coverage[$rel].display })
    if ($rel -eq 'priors/C088_R2_PROOF.md') {
        $reads = @(
            @{ first_line=1; last_line=92; status='FULL'; display='447202' },
            @{ first_line=93; last_line=138; status='PARTIAL'; display='447202'; reason='Internal display truncation; not credited as complete' },
            @{ first_line=139; last_line=214; status='FULL'; display='447202' },
            @{ first_line=81; last_line=151; status='FULL'; display='09fae2'; purpose='Repairs entire truncated interval with overlap' }
        )
    }
    [ordered]@{
        path=$rel
        bytes=$item.Length
        sha256=$sha
        byte_check=$manifestStatus
        expected_hash_from_frozen=if($entry.Count -eq 1){$entry[0].sha256}else{$null}
        direct_or_initial_hash_match=if($expectedDirect.ContainsKey($rel)){$true}else{$null}
        total_lines=$lineCount
        semantic_read_status='FULL'
        full_read_ranges=@(@{ first_line=1; last_line=$lineCount })
        read_events=$reads
        byte_check_does_not_establish_semantic_read=$true
    }
})
$sourceChecks = @(foreach ($record in $sourceBinding.records) {
    $actual = @($records | Where-Object { $_.path -eq $record.copy })[0]
    $match = $actual.sha256 -eq $record.sha256 -and $actual.bytes -eq $record.bytes
    if (-not $match) { throw ('Source-copy binding mismatch: ' + $record.copy) }
    [ordered]@{
        copy=$record.copy
        printed_source_path=$record.source
        supplied_copy_matches_printed_sha_and_length=$match
        original_source_path_opened=$false
        original_source_byte_equality_independently_verified=$false
    }
})
$binding = [ordered]@{
    schema='R2.initial.hash-and-read-binding.v1'
    checked_utc=[DateTime]::UtcNow.ToString('o')
    role='R2'
    task='CB-NEXT-03 / c018_topology/T030'
    rh_mode='AUDIT_RH'
    candidate=$candidatePath
    validation_scope='STATEMENT.md conclusions 1-4 under all printed hypotheses'
    requested_model='gpt-6-astra'
    requested_reasoning_effort='max'
    requested_fork_context=$false
    effective_model='UNKNOWN'
    effective_reasoning_effort='UNKNOWN'
    backend='UNKNOWN'
    semantic_read_note='Ranges attest actual R2 tool-display reading, not a conclusion produced by hashing or this script.'
    line_numbering='One-based Get-Content lines, including blank lines'
    files=$records
    source_copy_checks=$sourceChecks
    ancillary_read=@{
        path='.agents/skills/obtain-immediate-conclusions/SKILL.md'
        status='FULL'
        display='426aba'
        role='Local workflow instructions, not mathematical evidence'
    }
    cross_review_exposure=$false
    child_requests=0
    verifier_requests=0
    external_retrieval_requests=0
    original_source_paths_separately_checked=$false
}
$json = $binding | ConvertTo-Json -Depth 15
if ($WriteReadBinding) {
    $outputPath = Join-Path $PSScriptRoot 'HASH_AND_READ_BINDING.json'
    $stream = [IO.File]::Open($outputPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
    $writer = [IO.StreamWriter]::new($stream,[Text.UTF8Encoding]::new($false))
    try { $writer.WriteLine($json) } finally { $writer.Dispose() }
}
$json
