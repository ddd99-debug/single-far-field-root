$ErrorActionPreference = 'Stop'
$packetRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../review_packet001'))
$expectedBindingHash = 'de90fa7e4e955493d8c5868d91a1f4aada6d4356fb3cf4dfeffcdb2aa414f1c5'
$expectedProofHash = '52e8a653ea3ed17a7914f43e058c403746de5cf06087f5e690b94bcf017213d6'
$bindingPath = Join-Path $packetRoot 'BINDING.json'
$actualBindingHash = (Get-FileHash -LiteralPath $bindingPath -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actualBindingHash -ne $expectedBindingHash) { throw 'BINDING.json hash mismatch' }
$manifest = Get-Content -LiteralPath $bindingPath -Raw | ConvertFrom-Json
$prefix = $packetRoot + [IO.Path]::DirectorySeparatorChar
$fileRecords = @(foreach ($item in $manifest.files) {
    $inputPath = [IO.Path]::GetFullPath((Join-Path $packetRoot $item.path))
    if (-not $inputPath.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Input outside packet' }
    $actualHash = (Get-FileHash -LiteralPath $inputPath -Algorithm SHA256).Hash.ToLowerInvariant()
    $actualBytes = (Get-Item -LiteralPath $inputPath).Length
    $matches = ($actualHash -eq $item.sha256 -and $actualBytes -eq $item.bytes)
    if (-not $matches) { throw ('Input binding mismatch: ' + $item.path) }
    [ordered]@{path=$item.path; actual_sha256=$actualHash; expected_sha256=$item.sha256; actual_bytes=$actualBytes; expected_bytes=$item.bytes; matches=$matches}
})
$proofHash = (Get-FileHash -LiteralPath (Join-Path $packetRoot 'PROOF.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if ($proofHash -ne $expectedProofHash) { throw 'Explicit proof hash mismatch' }
$extractions = Get-Content -LiteralPath (Join-Path $packetRoot 'SOURCE_EXTRACTION_BINDINGS.json') -Raw | ConvertFrom-Json
$copyRecords = @(foreach ($item in $extractions) {
    if ($item.PSObject.Properties.Name -contains 'copy') {
        $copyPath = [IO.Path]::GetFullPath((Join-Path $packetRoot $item.copy))
        if (-not $copyPath.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Copy outside packet' }
        $actualHash = (Get-FileHash -LiteralPath $copyPath -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($actualHash -ne $item.sha256) { throw ('Extraction copy mismatch: ' + $item.copy) }
        [ordered]@{source_label=$item.source; copy=$item.copy; actual_sha256=$actualHash; expected_sha256=$item.sha256; matches=$true; original_path_opened=$false}
    } else {
        [ordered]@{source_label=$item.source; declared_original_sha256=$item.sha256; original_path_opened=$false; status='ORIGINAL_NOT_IN_REVIEW_INPUTS_NOT_REHASHED'; proof_extraction_reviewed_in='PROOF.md'}
    }
})
[ordered]@{
    role='R2'; checked_at_utc=[DateTime]::UtcNow.ToString('o'); packet=$packetRoot;
    binding_sha256=$actualBindingHash; binding_matches=$true; proof_sha256=$proofHash;
    payload_count=$fileRecords.Count; all_payload_bindings_match=$true;
    files=$fileRecords; extraction_records=$copyRecords;
    scope='Byte identity only; no mathematical service or scattering computation'
} | ConvertTo-Json -Depth 8
