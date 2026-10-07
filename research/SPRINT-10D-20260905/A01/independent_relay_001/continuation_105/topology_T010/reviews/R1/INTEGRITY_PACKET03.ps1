$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outputDir = Join-Path $workspace 'results/c018_topology/T010/reviews/R1'
$base = 'results/c018_topology/T010'
function ReadBound([string]$relative) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $workspace $relative))
    if (-not $resolved.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
    return [IO.File]::ReadAllBytes($resolved)
}
function Digest([byte[]]$bytes) {
    $sha = [Security.Cryptography.SHA256]::Create()
    try { return ([BitConverter]::ToString($sha.ComputeHash($bytes))).Replace('-','').ToLowerInvariant() }
    finally { $sha.Dispose() }
}
$oldPhrase = 'fixed pulled-back H1 exterior space'
$newPhrase = 'fixed pulled-back H1 space on a TRUNCATED exterior, with the exact outer outgoing DtN condition'
$changes = @()
foreach ($name in @('STATEMENT.md','PROOF.md')) {
    $before = ReadBound "$base/packet02/$name"
    $after = ReadBound "$base/packet03/$name"
    $beforeText = [Text.Encoding]::UTF8.GetString($before)
    $expectedBytes = [Text.Encoding]::UTF8.GetBytes($beforeText.Replace($oldPhrase,$newPhrase))
    $changes += [ordered]@{file=$name; old_sha256=(Digest $before); new_sha256=(Digest $after); occurrences=([Regex]::Matches($beforeText,[Regex]::Escape($oldPhrase))).Count; exact_replacement_only=([Convert]::ToBase64String($expectedBytes) -ceq [Convert]::ToBase64String($after))}
}
$checks = @()
$checksumText = [Text.Encoding]::UTF8.GetString((ReadBound "$base/packet03/CHECKSUMS.sha256"))
foreach ($line in ($checksumText -split '\r?\n')) {
    if (-not $line) { continue }
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed checksum' }
    $expected = $Matches[1]; $name = $Matches[2]
    $bytes = ReadBound "$base/packet03/$name"
    $actual = Digest $bytes
    $checks += [ordered]@{file=$name; bytes=$bytes.Length; expected_sha256=$expected; actual_sha256=$actual; match=($actual -eq $expected)}
}
$proof = ReadBound "$base/packet03/PROOF.md"
$deps = ReadBound "$base/packet03/DEPENDENCIES.md"
$sep = [Text.Encoding]::UTF8.GetBytes("`n`n# Exact full internal dependency corpus for this submission`n`n")
$combined = New-Object byte[] ($proof.Length+$sep.Length+$deps.Length)
[Array]::Copy($proof,0,$combined,0,$proof.Length)
[Array]::Copy($sep,0,$combined,$proof.Length,$sep.Length)
[Array]::Copy($deps,0,$combined,$proof.Length+$sep.Length,$deps.Length)
$actualCombined = ReadBound "$base/verification01/PROOF_WITH_DEPENDENCIES.md"
$concat = [ordered]@{computed_sha256=(Digest $combined); actual_sha256=(Digest $actualCombined); expected_sha256='f0fe52b6557902521c4fd0421d6ea13396ea38d63eda5383ad46387e1f1869c8'; bytes=$actualCombined.Length; byte_equality=([Convert]::ToBase64String($combined) -ceq [Convert]::ToBase64String($actualCombined)); service_state='PREPARED NOT SENT, as reported by requester; R1 called no service'}
$unchanged = [ordered]@{dependencies=((Digest (ReadBound "$base/packet02/DEPENDENCIES.md")) -eq (Digest $deps)); source_binding=((Digest (ReadBound "$base/packet02/SOURCE_BINDING.json")) -eq (Digest (ReadBound "$base/packet03/SOURCE_BINDING.json")))}
$result = [ordered]@{role='R1'; utc=[DateTime]::UtcNow.ToString('o'); changes=$changes; packet_checks=$checks; unchanged=$unchanged; combined=$concat; scope='integrity and exact byte comparison only; no certificate or verification-service execution'}
[IO.File]::WriteAllText((Join-Path $outputDir 'INTEGRITY_PACKET03.json'), ($result | ConvertTo-Json -Depth 10)+"`n", [Text.UTF8Encoding]::new($false))
$passed = -not (@($changes | Where-Object {-not $_.exact_replacement_only -or $_.occurrences -ne 1}).Count + @($checks | Where-Object {-not $_.match}).Count)
$summary = "packet03_checks=$($checks.Count); exact_replacements=$passed; dependencies_unchanged=$($unchanged.dependencies); binding_unchanged=$($unchanged.source_binding); concatenation_byte_equality=$($concat.byte_equality); combined_sha256=$($concat.actual_sha256)"
[IO.File]::WriteAllText((Join-Path $outputDir 'INTEGRITY_PACKET03_LOG.txt'),$summary+"`n",[Text.UTF8Encoding]::new($false))
Write-Output $summary
if (-not $passed -or -not $unchanged.dependencies -or -not $unchanged.source_binding -or -not $concat.byte_equality) { throw 'Integrity mismatch' }
