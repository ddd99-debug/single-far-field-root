param([switch]$Persist)
$ErrorActionPreference = 'Stop'
$r1PacketRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../review_packet001'))
$r1ExpectedBinding = 'de90fa7e4e955493d8c5868d91a1f4aada6d4356fb3cf4dfeffcdb2aa414f1c5'
$r1ExpectedProof = '52e8a653ea3ed17a7914f43e058c403746de5cf06087f5e690b94bcf017213d6'
$r1BindingPath = Join-Path $r1PacketRoot 'BINDING.json'
$r1BindingHash = (Get-FileHash -LiteralPath $r1BindingPath -Algorithm SHA256).Hash.ToLowerInvariant()
if ($r1BindingHash -ne $r1ExpectedBinding) { throw 'Binding mismatch' }
$r1Binding = Get-Content -LiteralPath $r1BindingPath -Raw | ConvertFrom-Json
$r1Checks = @(foreach ($r1Entry in $r1Binding.files) {
    $r1Path = [System.IO.Path]::GetFullPath((Join-Path $r1PacketRoot $r1Entry.path))
    if (-not $r1Path.StartsWith($r1PacketRoot + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Binding path escapes packet' }
    $r1Info = Get-Item -LiteralPath $r1Path
    $r1Hash = (Get-FileHash -LiteralPath $r1Path -Algorithm SHA256).Hash.ToLowerInvariant()
    [pscustomobject]@{
        path = $r1Entry.path
        expected_bytes = $r1Entry.bytes
        actual_bytes = $r1Info.Length
        expected_sha256 = $r1Entry.sha256
        actual_sha256 = $r1Hash
        bytes_match = ($r1Info.Length -eq $r1Entry.bytes)
        sha256_match = ($r1Hash -eq $r1Entry.sha256)
    }
})
$r1Bad = @($r1Checks | Where-Object { -not $_.bytes_match -or -not $_.sha256_match })
if ($r1Bad.Count -ne 0) { throw 'Packet entry mismatch' }
$r1ProofCheck = $r1Checks | Where-Object path -eq 'PROOF.md'
if ($r1ProofCheck.actual_sha256 -ne $r1ExpectedProof) { throw 'User proof hash mismatch' }
$r1Extraction = Get-Content -LiteralPath (Join-Path $r1PacketRoot 'SOURCE_EXTRACTION_BINDINGS.json') -Raw | ConvertFrom-Json
$r1Provenance = @(foreach ($r1Item in $r1Extraction) {
    $r1CopyCheck = $null
    if ($r1Item.copy) {
        $r1CopyCheck = $r1Checks | Where-Object path -eq $r1Item.copy
        if (-not $r1CopyCheck -or $r1CopyCheck.actual_sha256 -ne $r1Item.sha256) { throw 'Supplied dependency-copy provenance mismatch' }
    }
    [pscustomobject]@{
        declared_original_source = $r1Item.source
        declared_original_sha256 = $r1Item.sha256
        original_opened = $false
        original_hash_independently_recomputed = $false
        supplied_copy = $r1Item.copy
        supplied_copy_hash_verified = ($null -ne $r1CopyCheck)
        provenance_scope = 'Only supplied packet copies and current packet bytes authenticated; excluded original files not opened.'
    }
})
$r1Record = [ordered]@{
    role = 'R1'
    checked_at_utc = [DateTime]::UtcNow.ToString('o')
    packet_root = $r1PacketRoot
    binding_expected_sha256 = $r1ExpectedBinding
    binding_actual_sha256 = $r1BindingHash
    binding_match = $true
    full_proof_user_hash_match = $true
    file_count = $r1Checks.Count
    all_entries_match = $true
    files = $r1Checks
    source_extraction_provenance = $r1Provenance
}
$r1Json = $r1Record | ConvertTo-Json -Depth 8
if ($Persist) {
    $r1Dest = Join-Path $PSScriptRoot 'BINDING_CHECKS.json'
    if (Test-Path -LiteralPath $r1Dest) { throw 'Preserve existing binding-check record; rerun without -Persist' }
    [System.IO.File]::WriteAllText($r1Dest, $r1Json + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))
}
$r1Json
