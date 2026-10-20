$ErrorActionPreference = 'Stop'
$finalRoot = (Get-Location).Path
$finalOut = Join-Path $finalRoot 'results/c153/author003'
$finalMemory = Join-Path $finalRoot 'memory/c153'
$finalUtf8 = [System.Text.UTF8Encoding]::new($false)
$finalSnapshot = Join-Path $finalOut 'memory_snapshot'
[System.IO.Directory]::CreateDirectory($finalSnapshot) | Out-Null

# The native append-only originals are only read here. This is an archive
# snapshot after native persistence, not shell substitution for memory.
foreach ($finalMemoryFile in (Get-ChildItem -LiteralPath $finalMemory -File)) {
    Copy-Item -LiteralPath $finalMemoryFile.FullName -Destination (Join-Path $finalSnapshot $finalMemoryFile.Name)
}

$finalPublication = [ordered]@{
    status='LOCAL_PACKET_ONLY_NO_AUTHOR_UPLOAD'
    mathematical_payload='NATIVE_READY_FIELDS.json: exact statement and complete proof strings'
    image_policy='Original article PNGs are local visual evidence; coordinator may omit them remotely and retain URLs/hashes/read scope'
    remote_presence_asserted=$false
    full_mathematical_text_inline=$true
    source_url='https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4828/430295/e625b0a63d0b/pnas00035-0007.png'
    original_page_sha256='6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5'
    local_image_paths=@('sources/majda_pnas1377.png','sources/majda_definition_read_zoom.png','sources/majda_formula_read_zoom.png')
    checksum_scope='CHECKSUMS.sha256 describes this complete local packet. A filtered remote archive must document its actual included paths separately.'
}
[System.IO.File]::WriteAllText((Join-Path $finalOut 'PUBLICATION_MANIFEST.json'), ($finalPublication | ConvertTo-Json -Depth 6), $finalUtf8)

$finalRows = foreach ($finalFile in (Get-ChildItem -LiteralPath $finalOut -Recurse -File | Where-Object { $_.Name -notin @('OBJECT_INDEX.json','CHECKSUMS.sha256') } | Sort-Object FullName)) {
    $finalRelative = $finalFile.FullName.Substring($finalOut.Length + 1).Replace('\','/')
    [ordered]@{
        path=$finalRelative
        bytes=$finalFile.Length
        sha256=(Get-FileHash -LiteralPath $finalFile.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
        local_presence='present'
        publication=if ($finalFile.Extension -eq '.png') {'local_visual_evidence_remote_omission_allowed'} else {'coordinator_controls_publication'}
        remote_presence='not_asserted'
    }
}
$finalIndex = [ordered]@{
    scope='exact local files; no remote upload claim'
    at_utc=[DateTime]::UtcNow.ToString('o')
    excludes_self_and_checksum_manifest=$true
    files=$finalRows
}
[System.IO.File]::WriteAllText((Join-Path $finalOut 'OBJECT_INDEX.json'), ($finalIndex | ConvertTo-Json -Depth 6), $finalUtf8)

$finalLines = foreach ($finalFile in (Get-ChildItem -LiteralPath $finalOut -Recurse -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object FullName)) {
    $finalRelative = $finalFile.FullName.Substring($finalOut.Length + 1).Replace('\','/')
    (Get-FileHash -LiteralPath $finalFile.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $finalRelative
}
[System.IO.File]::WriteAllText((Join-Path $finalOut 'CHECKSUMS.sha256'), (($finalLines -join "`n") + "`n"), $finalUtf8)

# Re-read the committed freeze record and ensure finalization changed no
# mathematical file. No mathematical test or native verifier is run here.
$finalFreeze = Get-Content -LiteralPath (Join-Path $finalOut 'FREEZE_BINDINGS.json') -Raw | ConvertFrom-Json
foreach ($finalBound in $finalFreeze.bindings) {
    $finalHash = (Get-FileHash -LiteralPath (Join-Path $finalOut $finalBound.file) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($finalHash -ne $finalBound.sha256) { throw ('Frozen file changed: ' + $finalBound.file) }
}
[ordered]@{
    frozen_mathematical_files_unchanged=$true
    local_file_count=(Get-ChildItem -LiteralPath $finalOut -Recurse -File).Count
    memory_snapshot_files=(Get-ChildItem -LiteralPath $finalSnapshot -File).Count
    checksums_sha256=(Get-FileHash -LiteralPath (Join-Path $finalOut 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()
    freeze_bindings_sha256=(Get-FileHash -LiteralPath (Join-Path $finalOut 'FREEZE_BINDINGS.json') -Algorithm SHA256).Hash.ToLowerInvariant()
    native_submitted=$false
} | ConvertTo-Json -Depth 5
