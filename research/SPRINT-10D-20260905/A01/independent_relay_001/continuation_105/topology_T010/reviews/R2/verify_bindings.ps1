$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$taskOut = Join-Path $taskRoot 'results/c018_topology/T010/reviews/R2'
$utf8 = [Text.UTF8Encoding]::new($false)
function HashBytes([byte[]]$bytes) {
    [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes)).ToLower()
}
function ReadTaskBytes([string]$relative) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
    if (-not $resolved.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Out-of-workspace path' }
    [IO.File]::ReadAllBytes($resolved)
}
$packet2 = 'results/c018_topology/T010/packet02'
$packet3 = 'results/c018_topology/T010/packet03'
$sourceBinding = Get-Content -Raw -LiteralPath (Join-Path $taskRoot "$packet2/SOURCE_BINDING.json") | ConvertFrom-Json
$sourceChecks = foreach ($source in $sourceBinding.sources) {
    $bytes = ReadTaskBytes $source.path
    $actual = HashBytes $bytes
    [pscustomobject]@{path=$source.path; expected=$source.sha256; actual=$actual; bytes=$bytes.Length; match=($actual -eq $source.sha256 -and $bytes.Length -eq $source.bytes)}
}
$packetChecks = foreach ($line in (Get-Content -LiteralPath (Join-Path $taskRoot "$packet2/CHECKSUMS.sha256"))) {
    if ($line -match '^([a-f0-9]{64})\s+(.+)$') {
        $expected=$Matches[1]; $name=$Matches[2]
        $bytes=ReadTaskBytes "$packet2/$name"; $actual=HashBytes $bytes
        [pscustomobject]@{path="$packet2/$name";expected=$expected;actual=$actual;bytes=$bytes.Length;match=($actual -eq $expected)}
    }
}
$oldPhrase='fixed pulled-back H1 exterior space'
$newPhrase='fixed pulled-back H1 space on a TRUNCATED exterior, with the exact outer outgoing DtN condition'
$changes=foreach($name in @('STATEMENT.md','PROOF.md')) {
    $old=ReadTaskBytes "$packet2/$name"; $new=ReadTaskBytes "$packet3/$name"
    $oldText=$utf8.GetString($old)
    $count=[regex]::Matches($oldText,[regex]::Escape($oldPhrase)).Count
    $predicted=$utf8.GetBytes($oldText.Replace($oldPhrase,$newPhrase))
    [pscustomobject]@{file=$name;old_sha256=(HashBytes $old);new_sha256=(HashBytes $new);old_occurrences=$count;only_specified_replacement=((HashBytes $predicted) -eq (HashBytes $new));old_bytes=$old.Length;new_bytes=$new.Length}
}
$separator=$utf8.GetBytes("`n`n# Exact full internal dependency corpus for this submission`n`n")
$combinations=foreach($spec in @(@($packet2,'results/c018_topology/T010/submission01'),@($packet3,'results/c018_topology/T010/verification01'))) {
    $proof=ReadTaskBytes "$($spec[0])/PROOF.md"; $deps=ReadTaskBytes "$($spec[0])/DEPENDENCIES.md"
    $joined=[byte[]]::new($proof.Length+$separator.Length+$deps.Length)
    [Array]::Copy($proof,0,$joined,0,$proof.Length)
    [Array]::Copy($separator,0,$joined,$proof.Length,$separator.Length)
    [Array]::Copy($deps,0,$joined,$proof.Length+$separator.Length,$deps.Length)
    $actual=ReadTaskBytes "$($spec[1])/PROOF_WITH_DEPENDENCIES.md"
    [pscustomobject]@{packet=$spec[0];submission="$($spec[1])/PROOF_WITH_DEPENDENCIES.md";expected_concat_sha256=(HashBytes $joined);actual_sha256=(HashBytes $actual);bytes=$actual.Length;exact_concatenation=((HashBytes $joined) -eq (HashBytes $actual))}
}
$submissionStatement=ReadTaskBytes 'results/c018_topology/T010/submission01/STATEMENT.md'
$dependenciesSame=(HashBytes (ReadTaskBytes "$packet2/DEPENDENCIES.md")) -eq (HashBytes (ReadTaskBytes "$packet3/DEPENDENCIES.md"))
$corpusText=$utf8.GetString((ReadTaskBytes "$packet2/DEPENDENCIES.md")).Replace("`r`n","`n")
$corpusChecks=foreach($m in [regex]::Matches($corpusText,'(?ms)^# (inputs/[^\n]+)\n\n```[^\n]*\n(.*?)\n```')) {
    $original=$utf8.GetString((ReadTaskBytes $m.Groups[1].Value)).Replace("`r`n","`n")
    [pscustomobject]@{path=$m.Groups[1].Value;matches_after_line_ending_and_final_blank_line_normalization=($original.TrimEnd("`n") -eq $m.Groups[2].Value.TrimEnd("`n"))}
}
$record=[ordered]@{
    role='R2'; checked_utc=[DateTime]::UtcNow.ToString('o'); algorithm='SHA256';
    operation='Read-only byte hashing and literal concatenation/diff checks; no mathematics certificate execution';
    packet02_checks=$packetChecks; bound_source_checks=$sourceChecks; packet03_literal_changes=$changes;
    combined_proof_checks=$combinations; submission01_statement_sha256=(HashBytes $submissionStatement);
    dependency_corpus_unchanged=$dependenciesSame; dependency_fence_checks=$corpusChecks;
    current_statement_sha256=(HashBytes (ReadTaskBytes "$packet3/STATEMENT.md"));
    current_proof_sha256=(HashBytes (ReadTaskBytes "$packet3/PROOF.md"));
    dependencies_sha256=(HashBytes (ReadTaskBytes "$packet3/DEPENDENCIES.md"));
    change_scope_sha256=(HashBytes (ReadTaskBytes "$packet3/CHANGE_AND_SCOPE.md"));
    change_binding_sha256=(HashBytes (ReadTaskBytes "$packet3/CHANGE_BINDING.json"));
    prechange_observations_sha256=(HashBytes (ReadTaskBytes 'results/c018_topology/T010/reviews/R2/PACKET02_OBSERVATIONS_FROZEN.md'))
}
if (@($sourceChecks | Where-Object {-not $_.match}).Count -or @($packetChecks | Where-Object {-not $_.match}).Count -or @($changes | Where-Object {-not $_.only_specified_replacement -or $_.old_occurrences -ne 1}).Count -or @($combinations | Where-Object {-not $_.exact_concatenation}).Count -or -not $dependenciesSame -or @($corpusChecks | Where-Object {-not $_.matches_after_line_ending_and_final_blank_line_normalization}).Count) { throw 'A binding check failed' }
[IO.File]::WriteAllText((Join-Path $taskOut 'BINDING.json'),($record | ConvertTo-Json -Depth 8)+"`n",$utf8)
[pscustomobject]@{bound_source_entries=$sourceChecks.Count;packet_checks=$packetChecks.Count;literal_changes=$changes;combined_checks=$combinations;dependency_fences=$corpusChecks.Count;all_checks_match=$true} | ConvertTo-Json -Depth 5
