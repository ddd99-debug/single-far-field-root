$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outRel = 'results/c018_topology/T027/resume_bridge001/R1'
$outRoot = Join-Path $taskRoot $outRel
$readRows = @(Get-Content -LiteralPath (Join-Path $outRoot 'READ_LOG.jsonl') -Encoding utf8 | ForEach-Object { $_ | ConvertFrom-Json })
$expected = @{
  'STATEMENT.md'='e4ef8c628356a9ce8e7711662a8bd7d1ca69d993d4b33f3eedc1ba418f127d22'
  'PROOF.md'='9fd9dac2e39df629847215c4a97f72d17bba169cecd9e8e8f4e52ce6afa5953a'
  'GEOMETRY.md'='a851a8db3cfa2a3ff5a72ed111bd20e15796d60dcf032cb8ac80fce7b6461193'
  'C033_COMPLETE.md'='afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c'
}
$frozenPrefix = 'results/c018_topology/T027/frozen_user_stop001/'
$authPrefix = 'data/c018_topology/T027/refs/resume_bridge001/'
$bindings = @()
foreach ($g in ($readRows | Group-Object path | Sort-Object Name)) {
  $p = $g.Name
  $absolute = [IO.Path]::GetFullPath((Join-Path $taskRoot $p))
  if (-not $absolute.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace' }
  $hash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
  if (@($g.Group | Where-Object { $_.sha256 -ne $hash }).Count) { throw ('Source changed: '+$p) }
  $ranges = @()
  foreach ($r in ($g.Group | Sort-Object start,end)) {
    if ($ranges.Count -and $r.start -le ($ranges[-1].end + 1)) { $ranges[-1].end = [Math]::Max($ranges[-1].end,$r.end) }
    else { $ranges += [PSCustomObject]@{start=[int]$r.start;end=[int]$r.end} }
  }
  $lineCount = [int]$g.Group[0].total_lines
  $semanticExtent = if ($ranges.Count -eq 1 -and $ranges[0].start -eq 1 -and $ranges[0].end -eq $lineCount) { 'FULL' } else { 'PARTIAL' }
  $short = $p.Replace($frozenPrefix,'F/').Replace($authPrefix,'A/')
  $role = if ($p.Contains('/priors/C096_forward_source.md')) { 'Selected standard forward-source module; no nested/shared-wall theorem imported' }
          elseif ($p.Contains('/priors/')) { 'Targeted prior comparison only; not a carrying proof premise' }
          elseif ($p.StartsWith($authPrefix)) { 'Authorization / task / operational boundary' }
          elseif ($p.EndsWith('/C033_COMPLETE.md')) { 'Carrying finite-order and regularity/continuation source; independently reconstructed' }
          else { 'Frozen candidate, dependency statement, or byte/provenance binding' }
  $primaryMatch = $null
  if ($p.StartsWith($frozenPrefix)) {
    $tail = $p.Substring($frozenPrefix.Length)
    if ($expected.ContainsKey($tail)) {
      $primaryMatch = ($hash -eq $expected[$tail])
      if (-not $primaryMatch) { throw ('Primary expected hash mismatch: '+$p) }
    }
  }
  $bindings += [PSCustomObject][ordered]@{path=$p;short_path=$short;sha256=$hash;bytes=(Get-Item -LiteralPath $absolute).Length;total_lines=$lineCount;semantic_extent=$semanticExtent;semantic_ranges=$ranges;role=$role;expected_primary_hash_match=$primaryMatch}
}
$now = [DateTime]::UtcNow.ToString('o')
$metadata = [ordered]@{role='R1_NEW_NONAUTHOR';created_at_utc=$now;binding_basis='Actual local SHA256 at semantic read and at final binding; not Git attestation';source_status_labels_are_not_premises=$true;truncation_recovery='C075_req1 proof displayed aggregate was truncated; lines75-166 explicitly reread. Actual semantic union1-208.';navigation_only='Prior proof headings visible outside semantic ranges for C074_req2,C075_req1,C075_req2; no additional proof-body reading claimed';sources=$bindings}
$jsonTarget = Join-Path $outRoot 'INPUT_BINDINGS.json'
if (Test-Path -LiteralPath $jsonTarget) { throw 'Refuse overwrite INPUT_BINDINGS.json' }
[IO.File]::WriteAllText($jsonTarget,($metadata | ConvertTo-Json -Depth 12),[Text.UTF8Encoding]::new($false))
$lines = @(
  '# R1 actual semantic READ_SCOPE and exact input binding',
  '',
  ('Bound at '+$now+'. Hashing and semantic reading are separate columns.'),
  '',
  'F/ means results/c018_topology/T027/frozen_user_stop001/. A/ means data/c018_topology/T027/refs/resume_bridge001/. Ranges are inclusive lines of the exact local UTF-8 file.',
  '',
  '| Input | Actual SHA256 | Semantic read | Use |',
  '|---|---|---|---|'
)
foreach ($b in $bindings) {
  $rangeText = ($b.semantic_ranges | ForEach-Object { '{0}-{1}' -f $_.start,$_.end }) -join ', '
  $lines += ('| '+$b.short_path+' | '+$b.sha256+' | '+$b.semantic_extent+' '+$rangeText+' of '+$b.total_lines+' | '+$b.role+' |')
}
$lines += @(
  '',
  'FULL is this reviewer''s own reading claim, not the prior SOURCE_BINDING''s label. C033 was read1-100 and101-150; FROZEN_BINDING1-110 and111-120; SOURCE_BINDING1-100 and101-174. All required main files are FULL.',
  '',
  'The prior-proof aggregate output was truncated; the affected C075 req1 lines75-166 were explicitly reread, restoring complete semantic coverage of1-208. Heading-only navigation outside listed prior ranges is exposure only.',
  '',
  'Not read as proof bodies: C074_req1_proof.md, C076_proof.md, C077_proof.md, unread suffixes of the PARTIAL files, PACKAGING_STATUS.md, current peer reports, current lead conclusions, other new role directories, and the excluded interruption-review document. Hashes for unread listed artifacts seen inside the old manifest are declarations only and are not represented here as local semantic reads.',
  '',
  'No new external source is imported. All listed sources are inside the generation workspace.'
)
$scopeText = $lines -join "`n"
$scopeTarget = Join-Path $outRoot 'READ_SCOPE.md'
if (Test-Path -LiteralPath $scopeTarget) { throw 'Refuse overwrite READ_SCOPE.md' }
[IO.File]::WriteAllText($scopeTarget,$scopeText,[Text.UTF8Encoding]::new($false))
$reportPath = Join-Path $outRoot 'INITIAL_REPORT.md'
$reportText = [IO.File]::ReadAllText($reportPath,[Text.Encoding]::UTF8)
if ($reportText.Contains('## Appended exact read bindings')) { throw 'Refuse duplicate table append' }
[IO.File]::AppendAllText($reportPath,"`n`n## Appended exact read bindings`n`n"+$scopeText+"`n",[Text.UTF8Encoding]::new($false))
$reportHash = (Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant()
$reportBinding = [ordered]@{frozen_at_utc=[DateTime]::UtcNow.ToString('o');report_path=$outRel+'/INITIAL_REPORT.md';report_sha256=$reportHash;report_bytes=(Get-Item -LiteralPath $reportPath).Length;input_bindings_sha256=(Get-FileHash -LiteralPath $jsonTarget -Algorithm SHA256).Hash.ToLowerInvariant();exact_check_v2_sha256=(Get-FileHash -LiteralPath (Join-Path $outRoot 'exact_checks_v2.js') -Algorithm SHA256).Hash.ToLowerInvariant();independence='Frozen before any current peer report, excluded bridge opinion, or lead new mathematical conclusion was read';first_unsupported_arrow_in_T1_T3='NONE';terminal_verdict='CHECKPOINT';service='NOT_SUBMITTED';formalization='NOT_STARTED';old_frozen_files_changed=$false}
$bindingTarget = Join-Path $outRoot 'INITIAL_REPORT_BINDING.json'
if (Test-Path -LiteralPath $bindingTarget) { throw 'Refuse overwrite INITIAL_REPORT_BINDING.json' }
[IO.File]::WriteAllText($bindingTarget,($reportBinding | ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
Write-Output ($reportBinding | ConvertTo-Json -Depth 8)
Write-Output ('Bound sources: '+$bindings.Count)
Write-Output 'All four expected primary hashes matched; every semantically read source hash remained unchanged.'
