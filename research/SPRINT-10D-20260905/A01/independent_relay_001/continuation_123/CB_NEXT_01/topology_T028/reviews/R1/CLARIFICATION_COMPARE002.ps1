$ErrorActionPreference = 'Stop'
$workspaceDir = (Get-Location).Path
$oldDir = Join-Path $workspaceDir 'results/c018_topology/T028/review_packet001'
$newDir = Join-Path $workspaceDir 'results/c018_topology/T028/review_packet002'
$reviewDir = Join-Path $workspaceDir 'results/c018_topology/T028/reviews/R1'
$utf8Strict = [System.Text.UTF8Encoding]::new($false, $true)
function Equal-Bytes([byte[]]$left, [byte[]]$right) {
    if ($left.Length -ne $right.Length) { return $false }
    for ($index = 0; $index -lt $left.Length; $index++) {
        if ($left[$index] -ne $right[$index]) { return $false }
    }
    return $true
}
$note = Get-Content -LiteralPath (Join-Path $newDir 'CHANGE_NOTE.json') -Raw | ConvertFrom-Json
$newBinding = Get-Content -LiteralPath (Join-Path $newDir 'FROZEN_BINDING.json') -Raw | ConvertFrom-Json
$oldReadBinding = Get-Content -LiteralPath (Join-Path $reviewDir 'READ_HASH_BINDING.json') -Raw | ConvertFrom-Json
$oldProofBytes = [IO.File]::ReadAllBytes((Join-Path $oldDir 'PROOF.md'))
$newProofBytes = [IO.File]::ReadAllBytes((Join-Path $newDir 'PROOF.md'))
$oldText = $utf8Strict.GetString($oldProofBytes)
$newText = $utf8Strict.GetString($newProofBytes)
$beforeCount = [regex]::Matches($oldText, [regex]::Escape($note.exact_before)).Count
$afterCount = [regex]::Matches($newText, [regex]::Escape($note.exact_after)).Count
$expectedText = $oldText.Replace($note.exact_before, $note.exact_after)
$exactReplacement = Equal-Bytes ($utf8Strict.GetBytes($expectedText)) $newProofBytes
$sameStatement = Equal-Bytes ([IO.File]::ReadAllBytes((Join-Path $oldDir 'STATEMENT.md'))) ([IO.File]::ReadAllBytes((Join-Path $newDir 'STATEMENT.md')))
$sameDependencies = Equal-Bytes ([IO.File]::ReadAllBytes((Join-Path $oldDir 'DEPENDENCIES.md'))) ([IO.File]::ReadAllBytes((Join-Path $newDir 'DEPENDENCIES.md')))
$sourceRows = foreach ($entry in $oldReadBinding.input_files) {
    $name = Split-Path -Leaf $entry.path
    $item = Get-Item -LiteralPath (Join-Path $oldDir $name)
    $sha = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    [ordered]@{name=$name;bytes=$item.Length;sha256=$sha;matches_original_R1_binding=($sha -eq $entry.sha256 -and $item.Length -eq $entry.bytes)}
}
$newChecksums = @{}
foreach ($line in Get-Content -LiteralPath (Join-Path $newDir 'CHECKSUMS.sha256')) {
    if ($line -match '^([0-9a-f]{64})\s+(.+?)\s*$') { $newChecksums[$Matches[2]] = $Matches[1] }
}
$newRows = foreach ($name in @('STATEMENT.md','PROOF.md','DEPENDENCIES.md','CHANGE_NOTE.json','FROZEN_BINDING.json','CHECKSUMS.sha256')) {
    $item = Get-Item -LiteralPath (Join-Path $newDir $name)
    $sha = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $entry = @($newBinding.files | Where-Object { $_.file -eq $name })
    $manifestMatch = $null
    if ($entry.Count -eq 1) { $manifestMatch = ($sha -eq $entry[0].sha256 -and $item.Length -eq $entry[0].bytes) }
    $checksumMatch = $null
    if ($newChecksums.ContainsKey($name)) { $checksumMatch = ($sha -eq $newChecksums[$name]) }
    [ordered]@{name=$name;bytes=$item.Length;sha256=$sha;read_scope='FULL';matches_binding=$manifestMatch;matches_checksums=$checksumMatch}
}
$preservedRows = foreach ($line in Get-Content -LiteralPath (Join-Path $reviewDir 'CHECKSUMS.sha256')) {
    if ($line -match '^([0-9a-f]{64})\s+(.+?)\s*$') {
        $expected = $Matches[1]
        $name = $Matches[2]
        $item = Get-Item -LiteralPath (Join-Path $reviewDir $name)
        $actual = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
        [ordered]@{name=$name;bytes=$item.Length;sha256=$actual;matches_frozen_original_manifest=($actual -eq $expected)}
    }
}
$initialManifest = Get-Item -LiteralPath (Join-Path $reviewDir 'CHECKSUMS.sha256')
$initialManifestHash = (Get-FileHash -LiteralPath $initialManifest.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
$proofRow = @($newRows | Where-Object { $_.name -eq 'PROOF.md' })[0]
$badSource = @($sourceRows | Where-Object { -not $_.matches_original_R1_binding })
$badNew = @($newRows | Where-Object {
    ($null -ne $_.matches_binding -and -not $_.matches_binding) -or
    ($null -ne $_.matches_checksums -and -not $_.matches_checksums)
})
$badPreserved = @($preservedRows | Where-Object { -not $_.matches_frozen_original_manifest })
$proofMatchesUser = ($proofRow.sha256 -eq '8c16c088f38d9b1939ae57feb896dcb47003ed04f30ac6f1d30ed129c30d41e3' -and $proofRow.bytes -eq 12302)
$record = [ordered]@{
    object = 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_002'
    parent_object = 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001'
    checked_utc = [DateTime]::UtcNow.ToString('o')
    new_packet_full_reads = $newRows
    source_packet_rechecked = $sourceRows
    original_review_files_preserved = $preservedRows
    original_review_checksum_manifest = [ordered]@{name='CHECKSUMS.sha256';bytes=$initialManifest.Length;sha256=$initialManifestHash;write_performed=$false}
    byte_comparison = [ordered]@{
        statement_identical = $sameStatement
        dependencies_identical = $sameDependencies
        original_before_occurrences = $beforeCount
        new_after_occurrences = $afterCount
        exact_declared_replacement_only = $exactReplacement
        old_proof_bytes = $oldProofBytes.Length
        new_proof_bytes = $newProofBytes.Length
        byte_length_delta = $newProofBytes.Length - $oldProofBytes.Length
        old_sentence_byte_offset = $utf8Strict.GetByteCount($oldText.Substring(0,$oldText.IndexOf($note.exact_before,[StringComparison]::Ordinal)))
        old_sentence = $note.exact_before
        new_passage = $note.exact_after
        encoding_or_newline_normalization = 'NONE'
    }
    new_proof_matches_user_hash_and_length = $proofMatchesUser
    manifest_entry_counts_correct = (@($newBinding.files).Count -eq 4 -and $newChecksums.Count -eq 5)
    all_checks_pass = ($sameStatement -and $sameDependencies -and $beforeCount -eq 1 -and $afterCount -eq 1 -and $exactReplacement -and $proofMatchesUser -and $badSource.Count -eq 0 -and $badNew.Count -eq 0 -and $badPreserved.Count -eq 0 -and @($newBinding.files).Count -eq 4 -and $newChecksums.Count -eq 5)
}
$record | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $reviewDir 'CLARIFICATION_READ_HASH_DIFF002.json') -Encoding utf8
$record | ConvertTo-Json -Depth 12
if (-not $record.all_checks_pass) { throw 'Clarification packet or preservation check failed' }
