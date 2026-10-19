$ErrorActionPreference = 'Stop'
$workspaceRoot = 'G:\CB2D-R001-20261016\research\CB2D_UNIQUENESS\rounds\R011\native\C'
$outputRoot = Join-Path $workspaceRoot 'results\R011_C'
$rawRoot = Join-Path $outputRoot 'raw'
New-Item -ItemType Directory -Path $rawRoot -Force | Out-Null

# Actual line-numbered reading receipts from the active conversation. The
# subsequent GetFileHash / ReadAllLines calls recheck metadata, not proof status.
$readSpecs = @(
  @('input/inbox/MAIN_001/FROZEN_MANIFEST.json',44,'9c2f6df1abc7c6717f32fa2f68085a052190a1aee5504a1d9a99b62130b82f37','1-44','complete frozen binding; source path not followed'),
  @('input/inbox/B_001/FROZEN_MANIFEST.json',74,'c11936111f9791f71a9c2d94a8050462b9f223752ee70b3edf7f3d7af70c55f2','1-74','complete frozen binding; source path not followed'),
  @('input/inbox/MAIN_001/PERSONAL_DERIVATION_001.md',348,'0f8e0a60014d3b8a459b1303cd8139900ef9a4fbdfabadecb10f6f46088a7cd0','1-260,261-348','full derivation before cross-use; targeted author challenge only'),
  @('input/inbox/B_001/PERSONAL_DERIVATION_001.md',458,'47958dc5b428fa3336436183815da7a41e64720e02039b119a39a8fc143d7bfc','1-300,301-458','full derivation before cross-use; scalar and actual two-phase scopes separated'),
  @('input/inbox/MAIN_001/CASE_COVERAGE_001.md',22,'22b1cfbe1f658d8e9742648e9129c60ea19bb36df810e0d00dd18dc241d562b8','1-22','full declared coverage and author status'),
  @('input/inbox/B_001/CASE_COVERAGE_001.md',42,'c42008243b9bfc9ace5a063784ada5a21d785b74f14b63a2394ac2ab02e3104b','1-42','full declared coverage and author status'),
  @('input/inbox/MAIN_001/RESULT_001.md',16,'0a390dc331ba549eac25f46a68dcb110af2f0b53610318059e63c580155ffb36','1-16','full summary only after proof read'),
  @('input/inbox/B_001/RESULT.md',19,'26de3111a65411f3c74d43342321e6d338f1eb22c32b52f87ff380a55ee99fc0','1-19','full summary only after proof read'),
  @('results/R011_C/CHECKSUMS.sha256',10,'e4762f7f645a559bcc2f163a4436519d4fd4c8fb5685bebffb09716e3cf1c9c6','1-10','read immutable C001 manifest to verify preservation')
)
$reads = @()
foreach($spec in $readSpecs) {
  $absolute = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $spec[0]))
  if(-not $absolute.StartsWith($workspaceRoot + '\',[StringComparison]::OrdinalIgnoreCase)) { throw 'Workspace boundary violation' }
  $hash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
  $lines = [IO.File]::ReadAllLines($absolute).Length
  if($hash -ne $spec[2] -or $lines -ne $spec[1]) { throw ('Changed read bytes: ' + $spec[0]) }
  $ranges = @()
  foreach($rangeText in ([string]$spec[3]).Split(',')) {
    $ends = $rangeText.Split('-')
    $ranges += [ordered]@{first_line=[int]$ends[0];last_line=[int]$ends[1]}
  }
  $reads += [ordered]@{
    path=$spec[0];bytes=(Get-Item -LiteralPath $absolute).Length;line_count=$lines
    sha256_at_initial_display=$spec[2];sha256_at_recheck=$hash
    actual_displayed_ranges=$ranges;full_text_read=$true;purpose=$spec[4]
    evidence='Complete line-numbered outputs in the active C002 conversation; no truncated ranges counted'
    hash_is_not_proof_verification=$true
  }
}

$packetChecks = @()
foreach($packet in @('input/inbox/MAIN_001','input/inbox/B_001')) {
  $manifest = Get-Content -LiteralPath (Join-Path $workspaceRoot ($packet + '/FROZEN_MANIFEST.json')) -Raw | ConvertFrom-Json
  foreach($entry in $manifest.files) {
    $relative = $packet + '/' + $entry.path
    $absolute = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $relative))
    if(-not $absolute.StartsWith($workspaceRoot + '\',[StringComparison]::OrdinalIgnoreCase)) { throw 'Packet path leaves workspace' }
    if(-not (Test-Path -LiteralPath $absolute)) { throw ('Missing frozen entry: ' + $relative) }
    $hash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
    $bytes = (Get-Item -LiteralPath $absolute).Length
    if($hash -ne $entry.sha256 -or $bytes -ne $entry.bytes) { throw ('Frozen mismatch: ' + $relative) }
    $actuallyRead = @($readSpecs | Where-Object {$_[0] -eq $relative}).Count -gt 0
    $packetChecks += [ordered]@{
      path=$relative;bytes=$bytes;sha256=$hash;expected_bytes=$entry.bytes;expected_sha256=$entry.sha256
      exists=$true;byte_and_hash_match=$true;text_read_this_stage=$actuallyRead
      verification_kind=if($actuallyRead){'bytes checked; text read separately in displayed ranges'}else{'byte/hash only; no text-reading claim'}
    }
  }
}

$preserved = @()
foreach($manifestLine in (Get-Content -LiteralPath (Join-Path $outputRoot 'CHECKSUMS.sha256'))) {
  if($manifestLine -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Unexpected C001 manifest format' }
  $expected = $Matches[1]; $relative = $Matches[2]
  $absolute = [IO.Path]::GetFullPath((Join-Path $outputRoot $relative))
  if(-not $absolute.StartsWith($outputRoot + '\',[StringComparison]::OrdinalIgnoreCase)) { throw 'Preservation path leaves output directory' }
  $actual = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
  if($actual -ne $expected) { throw ('C001 modified: ' + $relative) }
  $preserved += [ordered]@{path=$relative;sha256=$actual;unchanged=$true}
}
$preserved += [ordered]@{path='CHECKSUMS.sha256';sha256='e4762f7f645a559bcc2f163a4436519d4fd4c8fb5685bebffb09716e3cf1c9c6';unchanged=$true}

$ledger = [ordered]@{
  date='2026-10-19';recorded_utc=[DateTime]::UtcNow.ToString('o')
  schema='R011_C002_visible_read_ledger_v1'
  problem_id='cb2d/CB2D-R001-20261016';activation_id='CB2D-R011-20261019T112534Z-f3360c5e'
  role='same C participating author/challenger; no new independent-review identity'
  actual_new_text_reads=$reads
  full_frozen_packet_byte_verification=$packetChecks
  packet_entry_count=$packetChecks.Count
  prior_own_context_reuse=[ordered]@{
    derivation='results/R011_C/PERSONAL_DERIVATION_001.md'
    sha256='33a57356002a6ed6b358f2c2a1f25766bb21aaca791eda8a46ef50c66f06f794'
    reading_status='Authored and read in the same preceding C context; hash rechecked now. No fresh full reread or independent review claimed.'
    prior_read_ledger='results/R011_C/READ_LEDGER_001.json'
    prior_read_ledger_sha256='6522e69756d34f9f415196e8bb3e787dee81738d761e7b968424561d62cb6550'
    mathematical_basis='Previously fully read original/R001/R010 proofs listed there; no inherited acceptance of a summary'
  }
  preserved_C001_files=$preserved
  review_scope='Targeted author-to-author checks of formulas and connections only; full packet author status retained'
  not_claimed=@('Reading byte-only packet files','Reading manifest source directories outside this workspace','New independent acceptance of C001, C002, MAIN001 or B001','Native memory persistence','Whole-branch verification')
  per_read_timestamps='Not individually recorded; no synthetic timestamps assigned'
  operational_limits='No nested model, memory/search replay, direct storage bypass, Git, service, Goal/control/configuration, or whole verifier'
}
$ledger | ConvertTo-Json -Depth 14 | Set-Content -LiteralPath (Join-Path $outputRoot 'READ_LEDGER_002.json') -Encoding utf8
$packetChecks | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $rawRoot 'FROZEN_INPUT_CHECK_002.json') -Encoding utf8
$preserved | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $rawRoot 'PRESERVE_001_CHECK_002.json') -Encoding utf8
[ordered]@{
  checked_utc=[DateTime]::UtcNow.ToString('o');new_complete_text_reads=$reads.Count
  frozen_entries_verified=$packetChecks.Count;C001_files_unchanged=$preserved.Count
  mathematical_verification='none; file evidence only'
} | ConvertTo-Json -Depth 5
