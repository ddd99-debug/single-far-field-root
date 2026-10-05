$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$authorDir = Join-Path $taskRoot 'results/c018_topology/T017/authors/C'
if (-not [IO.Path]::GetFullPath($PSCommandPath).StartsWith([IO.Path]::GetFullPath($authorDir) + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Checker must remain in assigned author directory.' }
$manifest = Get-Content -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C112.json') -Raw | ConvertFrom-Json
$records = @(
  @('data/c018_topology/T017.md', 'FULL'),
  @('data/c018_topology/T017/refs/USER_TASK.md', 'FULL'),
  @('BOUNDARY_C112.json', 'FULL'),
  @('INPUT_MANIFEST_C112.json', 'FULL_JSON_PARSED; ALL_263_PATH_SIZE_ENTRIES_INSPECTED; raw display truncated'),
  @('inputs/c112/C111/RESULT.md', 'FULL; historical labels exposed, not premises'),
  @('inputs/c112/C111/RESUME.md', 'FULL'),
  @('inputs/c112/C111/REVIEW_COVERAGE.md', 'FULL; historical labels exposed, not premises'),
  @('inputs/c112/C111/topology_T016/verification001/ACTUAL_RETURN.json', 'FULL; prior denial only'),
  @('inputs/c112/C111/topology_T016/packet001/STATEMENT.md', 'FULL'),
  @('inputs/c112/C111/topology_T016/packet001/PROOF.md', 'FULL'),
  @('inputs/c112/C111/topology_T016/packet001/COLLAR_LEMMA.md', 'FULL'),
  @('inputs/c112/C111/topology_T016/packet001/DEPENDENCIES.md', 'FULL'),
  @('inputs/c112/C111/topology_T016/packet001/SOURCE_BINDINGS.json', 'FULL'),
  @('inputs/c112/C111/topology_T016/packet001/dependencies/CENTER_FRAME_MATH_REPAIR_007.md', 'FULL'),
  @('inputs/c108/C095/manuscript/sections/central.tex', 'FULL'),
  @('inputs/c108/C095/manuscript/appendices/infinite_inverse.tex', 'FULL'),
  @('inputs/c108/C095/manuscript/appendices/certificate.tex', 'FULL; no executable replay'),
  @('inputs/c108/C095/manuscript/appendices/analytic_foundations.tex', 'LINES_1_1198_COMPLETE; later headings only'),
  @('inputs/c108/C105/PROOF.md', 'LINES_1_899_AND_1224_1442_COMPLETE; other headings only'),
  @('inputs/c110/C109/PROOF.md', 'FULL'),
  @('.agents/skills/obtain-immediate-conclusions/SKILL.md', 'FULL; tools prohibited by current user boundary'),
  @('.agents/skills/construct-counterexamples/SKILL.md', 'FULL; tools prohibited by current user boundary')
)
$out = foreach ($record in $records) {
  $rel = $record[0]
  $full = [IO.Path]::GetFullPath((Join-Path $taskRoot $rel))
  if (-not $full.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Input escaped workspace.' }
  $item = Get-Item -LiteralPath $full
  $hash = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
  $entry = @($manifest.entries | Where-Object { $_.staged_path -eq $rel })
  $match = $null
  if ($entry.Count -gt 0) { $match = ($entry[0].sha256 -eq $hash -and $entry[0].bytes -eq $item.Length) }
  [ordered]@{ path=$rel; read_scope=$record[1]; bytes=$item.Length; sha256=$hash; manifest_match=$match; source_commit=if($entry.Count){$entry[0].source_commit}else{$null}; source_blob=if($entry.Count){$entry[0].blob_oid}else{$null} }
}
$mismatches = @($out | Where-Object { $_.manifest_match -eq $false })
$result = [ordered]@{ checked_utc=[DateTime]::UtcNow.ToString('o'); kind='read-only provenance metadata, not mathematical computation'; manifest_entries=$manifest.entries.Count; immutable_read_records=$out; mismatch_count=$mismatches.Count; mutable_sync_reads='See READ_SCOPE_AND_ERRORS.md; not byte-frozen at earlier read time' }
$result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $authorDir 'READ_BINDINGS.json') -Encoding utf8
"Checked $($out.Count) immutable read records; manifest entries $($manifest.entries.Count); mismatches $($mismatches.Count)." | Tee-Object -FilePath (Join-Path $authorDir 'READ_BINDINGS_CHECK.log')
if ($mismatches.Count) { throw 'Source binding mismatch; no success assumed.' }
