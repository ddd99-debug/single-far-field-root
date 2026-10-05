$ErrorActionPreference = 'Stop'
$utf8 = [Text.UTF8Encoding]::new($false)
$packetRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../review_packet002'))
$parentRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../review_packet001'))
$expectedBinding = 'e39e12d56cee114194210c4c3075fed36a42e64b9a622cf8046340f2d8b9db97'
$expectedProof = '36e541230cd16ff8ebabe52f09c188185770813cf622110c8416e0bb456b875a'
$expectedStatement = '5baafc4348c9bd9bf4d42cca9587d0e08d54fb668e9a435ead71e03c868318b1'
$expectedParentBinding = 'de90fa7e4e955493d8c5868d91a1f4aada6d4356fb3cf4dfeffcdb2aa414f1c5'
$expectedParentProof = '52e8a653ea3ed17a7914f43e058c403746de5cf06087f5e690b94bcf017213d6'
$expectedFirstReport = '584887cf6f1f41434b80c595e9e68e0f0cf19d3478ad1f7ec62db3219d67a34c'
function Hash-File([string]$path) { (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Hash-Bytes([byte[]]$bytes) {
    $engine = [Security.Cryptography.SHA256]::Create()
    try { ([BitConverter]::ToString($engine.ComputeHash($bytes))).Replace('-','').ToLowerInvariant() }
    finally { $engine.Dispose() }
}
$bindingHash = Hash-File (Join-Path $packetRoot 'BINDING.json')
if ($bindingHash -ne $expectedBinding) { throw 'Packet002 binding mismatch' }
if ((Hash-File (Join-Path $parentRoot 'BINDING.json')) -ne $expectedParentBinding) { throw 'Parent binding mismatch' }
$manifest = Get-Content -LiteralPath (Join-Path $packetRoot 'BINDING.json') -Raw | ConvertFrom-Json
if ($manifest.parent_binding_sha256 -ne $expectedParentBinding) { throw 'Parent link mismatch' }
$prefix = $packetRoot + [IO.Path]::DirectorySeparatorChar
$files = @(foreach ($item in $manifest.files) {
    $path = [IO.Path]::GetFullPath((Join-Path $packetRoot $item.path))
    if (-not $path.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)) { throw 'Path outside frozen packet' }
    $hash = Hash-File $path
    $bytes = (Get-Item -LiteralPath $path).Length
    if ($hash -ne $item.sha256 -or $bytes -ne $item.bytes) { throw ('Payload mismatch: '+$item.path) }
    [ordered]@{path=$item.path; actual_sha256=$hash; expected_sha256=$item.sha256; actual_bytes=$bytes; expected_bytes=$item.bytes; matches=$true}
})
if ((Hash-File (Join-Path $packetRoot 'PROOF.md')) -ne $expectedProof) { throw 'Explicit new proof mismatch' }
if ((Hash-File (Join-Path $packetRoot 'STATEMENT.md')) -ne $expectedStatement) { throw 'Explicit statement mismatch' }
$parentManifest = Get-Content -LiteralPath (Join-Path $parentRoot 'BINDING.json') -Raw | ConvertFrom-Json
$unchanged = @(foreach ($item in $parentManifest.files) {
    if ($item.path -ne 'PROOF.md') {
        $oldBytes = [IO.File]::ReadAllBytes((Join-Path $parentRoot $item.path))
        $newBytes = [IO.File]::ReadAllBytes((Join-Path $packetRoot $item.path))
        if ([Convert]::ToBase64String($oldBytes) -cne [Convert]::ToBase64String($newBytes)) { throw ('Unexpected input change: '+$item.path) }
        [ordered]@{path=$item.path; byte_identical_to_parent=$true; sha256=(Hash-Bytes $newBytes)}
    }
})
$diff = Get-Content -LiteralPath (Join-Path $packetRoot 'REPAIR_TEXT_DIFF.json') -Raw | ConvertFrom-Json
if ($diff.parent_proof_sha256 -ne $expectedParentProof -or $diff.new_proof_sha256 -ne $expectedProof -or $diff.changes.Count -ne 2) { throw 'Repair metadata mismatch' }
$parentProofPath = Join-Path $parentRoot 'PROOF.md'
if ((Hash-File $parentProofPath) -ne $expectedParentProof) { throw 'Parent proof mismatch' }
$reconstructed = [IO.File]::ReadAllText($parentProofPath)
$operations = @(foreach ($change in $diff.changes) {
    if ($change.PSObject.Properties.Name -contains 'old') {
        $needle = [string]$change.old
        $replacement = [string]$change.new
        $operation = 'literal replacement'
    } else {
        $needle = [string]$change.insert_before
        $replacement = [string]$change.inserted + $needle
        $operation = 'literal insertion'
    }
    $count = [regex]::Matches($reconstructed,[regex]::Escape($needle)).Count
    if ($count -ne 1) { throw 'Repair target not unique' }
    $reconstructed = $reconstructed.Replace($needle,$replacement)
    [ordered]@{kind=$change.kind; operation=$operation; occurrences=$count}
})
$newText = [IO.File]::ReadAllText((Join-Path $packetRoot 'PROOF.md'))
if (-not [string]::Equals($reconstructed,$newText,[StringComparison]::Ordinal)) { throw 'Proof has changes outside exact two edits' }
$reconstructedHash = Hash-Bytes ($utf8.GetBytes($reconstructed))
if ($reconstructedHash -ne $expectedProof) { throw 'Reconstructed proof byte hash mismatch' }
$firstReportPath = Join-Path $PSScriptRoot 'FIRST_REPORT.md'
$firstReportHash = Hash-File $firstReportPath
if ($firstReportHash -ne $expectedFirstReport) { throw 'Immutable first report changed' }
$oldArtifacts = @(foreach ($line in (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'CHECKSUMS.sha256'))) {
    if ($line -notmatch '^([0-9a-f]{64})  ([^/\\]+)$') { throw 'Malformed original checksum line' }
    $expected = $Matches[1]
    $name = $Matches[2]
    $actual = Hash-File (Join-Path $PSScriptRoot $name)
    if ($actual -ne $expected) { throw ('Original review artifact changed: '+$name) }
    [ordered]@{path=$name; actual_sha256=$actual; expected_sha256=$expected; unchanged=$true}
})
$literalDependencyRow = @(Get-Content -LiteralPath $firstReportPath | Where-Object { $_.StartsWith('| DEPENDENCIES.md |') })
if ($literalDependencyRow.Count -ne 1) { throw 'Unexpected first-report dependency table' }
[ordered]@{
    role='R2'; authorized_RH_MODE='RETHLAS_ONLY'; review_role='independent NONAUTHOR'; checked_at_utc=[DateTime]::UtcNow.ToString('o');
    packet=$packetRoot; binding_sha256=$bindingHash; proof_sha256=$expectedProof; statement_sha256=$expectedStatement;
    files=$files; all_payload_bindings_match=$true; payload_count=$files.Count;
    unchanged_parent_inputs=$unchanged; exact_two_edit_reconstruction=$true; repair_operations=$operations; reconstructed_proof_sha256=$reconstructedHash;
    first_report_sha256=$firstReportHash; first_report_unchanged=$true; original_artifacts=$oldArtifacts;
    original_checksum_manifest_sha256=(Hash-File (Join-Path $PSScriptRoot 'CHECKSUMS.sha256'));
    first_report_literal_dependency_table_row=$literalDependencyRow[0]; actual_dependencies_sha256=(Hash-File (Join-Path $packetRoot 'DEPENDENCIES.md'));
    mathematical_service_requests=0; descendants=0; model_change_actions=0;
    note='Read-only byte, literal diff and immutability checks; no mathematical service or numerical scattering'
} | ConvertTo-Json -Depth 9
