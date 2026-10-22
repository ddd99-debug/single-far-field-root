$ErrorActionPreference = 'Stop'
$workspace = [IO.Path]::GetFullPath((Get-Location).Path)
$outputBase = Join-Path $workspace 'results/cb2d/CB2D-R001-20261016/MAIN003'
function Local-Path([string]$relative) {
    $p = [IO.Path]::GetFullPath((Join-Path $workspace $relative))
    if (-not $p.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $relative" }
    return $p
}
$rows = @()
foreach ($relativeManifest in @(
    'input/inbox/ADJUDICATION_001/P_002/FROZEN_MANIFEST.json',
    'input/inbox/ADJUDICATION_001/R_003/FROZEN_MANIFEST.json'
)) {
    $manifestPath = Local-Path $relativeManifest
    $manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
    $packetBase = Split-Path $relativeManifest -Parent
    foreach ($f in $manifest.files) {
        $relative = (Join-Path $packetBase $f.path).Replace('\','/')
        $path = Local-Path $relative
        $actualHash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
        $bytes = (Get-Item -LiteralPath $path).Length
        $rows += [ordered]@{ path=$relative; expected_sha256=$f.sha256; actual_sha256=$actualHash; expected_bytes=$f.bytes; actual_bytes=$bytes; match=($actualHash -eq $f.sha256 -and $bytes -eq $f.bytes); evidence='BYTE_CHECK_ONLY'; manifest=$relativeManifest }
    }
}
$preservation = @()
foreach ($relativeChecksums in @(
    'results/cb2d/CB2D-R001-20261016/CHECKSUMS.sha256',
    'results/cb2d/CB2D-R001-20261016/MAIN002/CHECKSUMS.sha256'
)) {
    $base = Split-Path $relativeChecksums -Parent
    foreach ($line in Get-Content -LiteralPath (Local-Path $relativeChecksums)) {
        if ($line -match '^([0-9a-fA-F]{64})\s+(.+)$') {
            $expected = $Matches[1].ToLowerInvariant()
            $relative = (Join-Path $base $Matches[2]).Replace('\','/')
            $actual = (Get-FileHash -LiteralPath (Local-Path $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
            $preservation += [ordered]@{path=$relative; expected_sha256=$expected; actual_sha256=$actual; match=($expected -eq $actual)}
        }
    }
}
$result = [ordered]@{
    stage='R017_MAIN003'; recorded_utc=(Get-Date -AsUTC -Format o)
    packet_files_checked=$rows.Count
    packet_mismatches=@($rows | Where-Object { -not $_.match }).Count
    old_files_checked=$preservation.Count
    old_file_mismatches=@($preservation | Where-Object { -not $_.match }).Count
    source_origin_strings_followed=$false
    proof_reading_is_separate=$true
    packet_rows=$rows; preservation_rows=$preservation
}
$destination = Join-Path $outputBase 'INPUT_BYTE_CHECK.json'
if (Test-Path -LiteralPath $destination) { throw 'Refusing to overwrite existing stage record' }
[IO.File]::WriteAllText($destination, ($result | ConvertTo-Json -Depth 8), [Text.UTF8Encoding]::new($false))
[ordered]@{packet_files_checked=$result.packet_files_checked; packet_mismatches=$result.packet_mismatches; old_files_checked=$result.old_files_checked; old_file_mismatches=$result.old_file_mismatches; output='MAIN003/INPUT_BYTE_CHECK.json'} | ConvertTo-Json
