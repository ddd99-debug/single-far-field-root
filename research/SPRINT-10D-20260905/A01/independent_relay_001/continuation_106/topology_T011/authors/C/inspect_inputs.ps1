$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$authorDir = Join-Path $taskRoot 'results/c018_topology/T011/authors/C'
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne [IO.Path]::GetFullPath($authorDir)) { throw 'Wrong author output directory' }
function Read-Inside([string]$relativePath) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $taskRoot $relativePath))
    if (-not $resolved.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
    return ,([IO.File]::ReadAllBytes($resolved))
}
function Hash-Bytes([byte[]]$payload) {
    $hasher = [Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($hasher.ComputeHash($payload))).Replace('-','').ToLowerInvariant() } finally { $hasher.Dispose() }
}
function Same-Bytes([byte[]]$left, [byte[]]$right) {
    if ($left.Length -ne $right.Length) { return $false }
    return (Hash-Bytes $left) -eq (Hash-Bytes $right)
}
$manifestBytes = Read-Inside 'INPUT_MANIFEST_C106.json'
$manifest = [Text.Encoding]::UTF8.GetString($manifestBytes) | ConvertFrom-Json
$rows = @()
foreach ($entry in $manifest.entries) {
    $raw = Read-Inside $entry.staged_path
    $actualHash = Hash-Bytes $raw
    $rows += [ordered]@{ source_commit=$entry.source_commit; historical_source_commit=$entry.historical_source_commit; source_repo_path=$entry.source_repo_path; staged_path=$entry.staged_path; expected_bytes=$entry.bytes; actual_bytes=$raw.Length; expected_sha256=$entry.sha256; actual_sha256=$actualHash; claimed_local_equals_frozen=$entry.local_equals_frozen; verified=($raw.Length -eq $entry.bytes -and $actualHash -eq $entry.sha256) }
}
$base = 'inputs/c106/continuation_105/'
$full = Read-Inside ($base+'PROOF.md')
$packet = Read-Inside ($base+'topology_T010/packet03/PROOF.md')
$deps = Read-Inside ($base+'topology_T010/packet03/DEPENDENCIES.md')
$stmt = Read-Inside ($base+'STATEMENT.md')
$pstmt = Read-Inside ($base+'topology_T010/packet03/STATEMENT.md')
$prefix = New-Object byte[] $packet.Length
[Array]::Copy($full,0,$prefix,0,$prefix.Length)
$suffix = New-Object byte[] $deps.Length
[Array]::Copy($full,$full.Length-$deps.Length,$suffix,0,$suffix.Length)
$separator = [Text.Encoding]::UTF8.GetString($full,$packet.Length,$full.Length-$packet.Length-$deps.Length)
$binding = [ordered]@{ full_proof_sha256=(Hash-Bytes $full); full_proof_bytes=$full.Length; packet_proof_sha256=(Hash-Bytes $packet); dependencies_sha256=(Hash-Bytes $deps); statement_sha256=(Hash-Bytes $stmt); statement_identical_packet03=(Same-Bytes $stmt $pstmt); packet03_exact_prefix=(Same-Bytes $prefix $packet); dependencies_exact_suffix=(Same-Bytes $suffix $deps); intervening_text=$separator; full_proof_equals_service_proof=(Same-Bytes $full (Read-Inside ($base+'topology_T010/verification01/PROOF_WITH_DEPENDENCIES.md'))) }
$allVerified = @($rows | Where-Object { -not $_.verified }).Count -eq 0
$report = [ordered]@{ role='C'; utc=[DateTime]::UtcNow.ToString('o'); purpose='Read-only byte identity, not mathematical verification or certificate replay'; manifest_sha256=(Hash-Bytes $manifestBytes); original_manifest=$manifest; actual_entries=$rows; C105_composition=$binding; all_manifest_entries_verified=$allVerified; executed_script='inspect_inputs.ps1' }
$report | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $authorDir 'INPUT_IDENTITY_002.json') -Encoding utf8
[ordered]@{entry_count=$rows.Count; all_verified=$allVerified; C105_composition=$binding} | ConvertTo-Json -Depth 5
if (-not $allVerified -or -not $binding.statement_identical_packet03 -or -not $binding.packet03_exact_prefix -or -not $binding.dependencies_exact_suffix -or -not $binding.full_proof_equals_service_proof) { throw 'Identity check failed; inspect report' }
