$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outputDir = Join-Path $workspace 'results/c018_topology/T010/reviews/R1'
$packet = 'results/c018_topology/T010/packet02'
function BoundPath([string]$relative) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $workspace $relative))
    if (-not $resolved.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Path outside workspace' }
    return $resolved
}
function Digest([byte[]]$bytes) {
    $hasher = [Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($hasher.ComputeHash($bytes))).Replace('-','').ToLowerInvariant() }
    finally { $hasher.Dispose() }
}
$packetChecks = @()
foreach ($line in [IO.File]::ReadAllLines((BoundPath "$packet/CHECKSUMS.sha256"))) {
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed checksum record' }
    $expected = $Matches[1]
    $name = $Matches[2]
    $bytes = [IO.File]::ReadAllBytes((BoundPath "$packet/$name"))
    $actual = Digest $bytes
    $packetChecks += [ordered]@{path="$packet/$name"; bytes=$bytes.Length; expected_sha256=$expected; actual_sha256=$actual; match=($actual -eq $expected)}
}
$binding = [IO.File]::ReadAllText((BoundPath "$packet/SOURCE_BINDING.json")) | ConvertFrom-Json
$sourceChecks = @()
foreach ($source in $binding.sources) {
    $bytes = [IO.File]::ReadAllBytes((BoundPath $source.path))
    $actual = Digest $bytes
    $sourceChecks += [ordered]@{path=$source.path; bytes=$bytes.Length; expected_sha256=$source.sha256; actual_sha256=$actual; match=($actual -eq $source.sha256 -and $bytes.Length -eq $source.bytes)}
}
$depText = [IO.File]::ReadAllText((BoundPath "$packet/DEPENDENCIES.md"))
$fenceChecks = @()
foreach ($source in $binding.sources) {
    if (-not $source.path.StartsWith('inputs/c105/C095_v003/')) { continue }
    $pattern = '(?ms)^# ' + [Regex]::Escape($source.path) + '\r?\n\r?\n```[^\r\n]*\r?\n(.*?)^```\r?$'
    $match = [Regex]::Match($depText, $pattern)
    if (-not $match.Success) { throw "Missing source fence: $($source.path)" }
    $original = [IO.File]::ReadAllText((BoundPath $source.path))
    $payload = $match.Groups[1].Value
    $normalizedMatch = ($payload.Replace("`r`n","`n").TrimEnd([char]10) -ceq $original.Replace("`r`n","`n").TrimEnd([char]10))
    $fenceChecks += [ordered]@{path=$source.path; equality_rule='UTF-8 decoded text; CRLF/LF and final LF count normalized only'; match=$normalizedMatch}
}
$proof = [IO.File]::ReadAllBytes((BoundPath "$packet/PROOF.md"))
$dependencies = [IO.File]::ReadAllBytes((BoundPath "$packet/DEPENDENCIES.md"))
$separator = [Text.Encoding]::UTF8.GetBytes("`n`n# Exact full internal dependency corpus for this submission`n`n")
$combined = New-Object byte[] ($proof.Length + $separator.Length + $dependencies.Length)
[Array]::Copy($proof,0,$combined,0,$proof.Length)
[Array]::Copy($separator,0,$combined,$proof.Length,$separator.Length)
[Array]::Copy($dependencies,0,$combined,$proof.Length+$separator.Length,$dependencies.Length)
$submitted = [IO.File]::ReadAllBytes((BoundPath 'results/c018_topology/T010/submission01/PROOF_WITH_DEPENDENCIES.md'))
$submittedStatement = [IO.File]::ReadAllBytes((BoundPath 'results/c018_topology/T010/submission01/STATEMENT.md'))
$concatCheck = [ordered]@{computed_sha256=(Digest $combined); actual_sha256=(Digest $submitted); expected_sha256='11caaff25f5d2596dcc8f4efc568531e658ab1a7119516885b1b9bb6e75c22eb'; bytes=$submitted.Length; byte_equality=([Convert]::ToBase64String($combined) -ceq [Convert]::ToBase64String($submitted)); statement_sha256=(Digest $submittedStatement); statement_match=((Digest $submittedStatement) -eq 'aa8874a0c7210f7ef9686ebe0a531e216d5b0cca6cf281f8aa7730ba57fcbff2')}
$result = [ordered]@{role='R1'; utc=[DateTime]::UtcNow.ToString('o'); scope='read-only integrity checks; no mathematical certificate execution'; packet=$packetChecks; sources=$sourceChecks; dependency_fences=$fenceChecks; submission=$concatCheck}
$json = $result | ConvertTo-Json -Depth 10
[IO.File]::WriteAllText((Join-Path $outputDir 'INTEGRITY.json'), $json + "`n", [Text.UTF8Encoding]::new($false))
$passed = -not (@($packetChecks | Where-Object {-not $_.match}).Count + @($sourceChecks | Where-Object {-not $_.match}).Count + @($fenceChecks | Where-Object {-not $_.match}).Count)
$summary = "packet=$($packetChecks.Count); source_entries=$($sourceChecks.Count); dependency_fences=$($fenceChecks.Count); all_match=$passed; submission_byte_equality=$($concatCheck.byte_equality); statement_match=$($concatCheck.statement_match)"
[IO.File]::WriteAllText((Join-Path $outputDir 'INTEGRITY_LOG.txt'), $summary + "`n", [Text.UTF8Encoding]::new($false))
Write-Output $summary
if (-not $passed -or -not $concatCheck.byte_equality -or -not $concatCheck.statement_match) { throw 'Integrity mismatch' }
