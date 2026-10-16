param()
$ErrorActionPreference = 'Stop'
$taskRoot = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$resultRoot = $PSScriptRoot
$checks = [System.Collections.Generic.List[object]]::new()
function Add-ByteCheck([string]$relativePath, [string]$expectedHash, [object]$expectedBytes) {
    $resolved = (Resolve-Path -LiteralPath (Join-Path $resultRoot $relativePath)).Path
    if (-not $resolved.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Outside authorized workspace: $relativePath"
    }
    $item = Get-Item -LiteralPath $resolved
    $actualHash = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
    $byteMatch = ($null -eq $expectedBytes -or $item.Length -eq [long]$expectedBytes)
    $checks.Add([ordered]@{
        path = $relativePath.Replace('\','/')
        expected_sha256 = $expectedHash
        actual_sha256 = $actualHash
        actual_bytes = $item.Length
        expected_bytes = $expectedBytes
        match = ($actualHash -eq $expectedHash -and $byteMatch)
    })
}
$packetDefinitions = @(
    @{name='review_001'; suffix='001'; manifest='e4a62d8c4399bf4ddca41737e6187dd69433b7941a26eab083029b3ac7f5d0be'},
    @{name='review_002'; suffix='002'; manifest='f8e3156b7f5e83f63e9932c880c23e6a878edab93e6c108e0bda2c0f0481b30b'},
    @{name='review_003'; suffix='003'; manifest='75e79449777316d902cddfe594b1a9c29011351da3d10d46644fd91ee01c5816'}
)
foreach ($packet in $packetDefinitions) {
    $manifestRelative = $packet.name + '/REVIEW_READY.json'
    Add-ByteCheck $manifestRelative $packet.manifest $null
    $manifest = Get-Content -LiteralPath (Join-Path $resultRoot $manifestRelative) -Raw | ConvertFrom-Json
    foreach ($entry in $manifest.files) {
        Add-ByteCheck ($packet.name + '/' + $entry.path) $entry.sha256 $entry.bytes
    }
    $acceptancePath = Join-Path $resultRoot ('ACCEPTANCE_PACKET_' + $packet.suffix + '.json')
    if (Test-Path -LiteralPath $acceptancePath) {
        $acceptance = Get-Content -LiteralPath $acceptancePath -Raw | ConvertFrom-Json
        Add-ByteCheck ($packet.name + '/STATEMENT_PACKET_' + $packet.suffix + '.md') $acceptance.statement_sha256 $null
        Add-ByteCheck ($packet.name + '/PROOF_PACKET_' + $packet.suffix + '.md') $acceptance.proof_sha256 $null
        Add-ByteCheck ($packet.name + '/DEPENDENCIES_PACKET_' + $packet.suffix + '.md') $acceptance.dependencies_sha256 $null
        Add-ByteCheck ($packet.name + '/REQUEST.json') $acceptance.request_sha256 $null
        Add-ByteCheck ($packet.name + '/NATIVE_VERIFICATION.json') $acceptance.native_response_sha256 $null
    }
}
Add-ByteCheck 'DERIVATION_017_REVERSE_NULL_SOURCE_GERMS.md' '9904608e5915340c6b090d303b17d1b1f9e65f3d2d8d063a48b908867fd3e296' $null
Add-ByteCheck 'DERIVATION_022_TILTED_EMPTY_DISK_FRONT.md' 'c45691b684f230c9ae27d1856417276756d4533d1511ca53ff52b17f4d94a3a5' $null
Add-ByteCheck 'DERIVATION_023_SAME_Q_CLOSED_SOURCE_CONE.md' '0d00c5f5794cfcc8dc46e314791f41fa69f8f8d4275243940c220588ce20ff49' $null
$mismatches = @($checks | Where-Object { -not $_.match })
$audit = [ordered]@{
    activation = 'C144_20261016T111533Z'
    checked_at_utc = [DateTime]::UtcNow.ToString('o')
    kind = 'BYTE_INTEGRITY_ONLY_NOT_MATHEMATICAL_REVIEW'
    checks = $checks.Count
    mismatch_count = $mismatches.Count
    frozen_packets_modified_by_this_script = $false
    entries = $checks
}
$audit | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $resultRoot 'FINAL_BYTE_AUDIT.json') -Encoding utf8
[ordered]@{checks=$checks.Count; mismatch_count=$mismatches.Count} | ConvertTo-Json -Compress
if ($mismatches.Count -gt 0) { exit 1 }
