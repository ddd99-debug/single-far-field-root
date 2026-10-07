$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$owned = [System.IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T026/authors/A'))
$expectedSuffix = 'continuation_097\native\generation'
if (-not $taskRoot.EndsWith($expectedSuffix, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Unexpected workspace' }
$manifest = Get-Content -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C121.json') -Raw | ConvertFrom-Json
$reads = @(
 @('data/c018_topology/T026/refs/USER_TASK.md','FULL'),
 @('data/c018_topology/T026/refs/USER_AUTHORIZATION.md','FULL'),
 @('BOUNDARY_C121.json','FULL'),
 @('INPUT_MANIFEST_C121.json','FULL programmatic parse; targeted semantic entries only'),
 @('results/c018_topology/T026/ACTUAL_STATIC_OBJECT.md','FULL'),
 @('results/c018_topology/T026/INPUT_BOUNDARY.json','FULL'),
 @('results/c018_topology/T026/records/001_START_READ_SCOPE.md','FULL navigation'),
 @('inputs/c121/C120/RESULT.md','FULL recovery'),
 @('inputs/c121/C120/PAUSE_HANDOFF.md','FULL recovery'),
 @('inputs/c121/C120/RESUME_POST_ARCHIVE.md','FULL recovery'),
 @('inputs/c121/C120/ROOT_NATIVE_STAGE_COMPLETION.json','FULL old runtime receipt'),
 @('results/c018_topology/T025/ERRATA_AND_FINAL_QUALIFICATIONS.md','FULL'),
 @('results/c018_topology/T025/review_packet005/STATEMENT_A.md','FULL'),
 @('results/c018_topology/T025/review_packet005/STATEMENT_D.md','FULL'),
 @('results/c018_topology/T025/review_packet005/PROOF_D.md','FULL text; B/C dependencies not reconstructed'),
 @('results/c018_topology/T025/review_packet005/PROOF_A.md','PARTIAL lines1-180; complete section1 used'),
 @('inputs/c108/priors/C098/p002_PROOF.md','PARTIAL; complete lines1-103 reread, radial formulas only used'),
 @('inputs/c108/priors/C104/p002_PROOF.md','PARTIAL truncated combined display; not used'),
 @('inputs/c108/C107/CORPUS_INDEX_USAGE.md','FULL scope metadata'),
 @('inputs/c121/CURRENT_DISPATCH/root_observation001.md','FULL author observation only'),
 @('inputs/c107/corpus_text/6732cfb7aca00c08ed38d11fc765c205435104c2.txt','FULL C081 body; separate foundations not read'),
 @('inputs/c107/corpus_text/0056ca470586723a45b06af3b1dc438a5540ef4b.txt','FULL C082 body'),
 @('results/c018_topology/T026/authors/C/002_FULL_MOMENTS_AND_SHELL_TRANSFER.md','FULL peer author derivation'),
 @('results/c018_topology/T026/authors/C/003_PRIOR_ALERT_AND_FAILED_SHORTCUTS.md','FULL peer author navigation'),
 @('results/c018_topology/T026/authors/C/004_INTERNAL_SOURCE_REPAIR_GATE.md','FULL peer author derivation'),
 @('results/c018_topology/T026/authors/C/007_A003_ACTUAL_VOLUME_SOURCE_AND_FULL_TAIL.md','FULL peer author derivation; C006 example not independently checked'),
 @('results/c018_topology/T026/authors/B/004_ALGEBRAIC_PHASE_OBSTRUCTION_DRAFT.md','FULL peer author derivation; A006 cross-check'),
 @('.agents/skills/obtain-immediate-conclusions/SKILL.md','FULL'),
 @('.agents/skills/construct-counterexamples/SKILL.md','FULL')
)
$records = foreach ($read in $reads) {
 $relative = $read[0]
 $absolute = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
 if (-not $absolute.StartsWith($taskRoot + '\', [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Read outside workspace' }
 $hash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
 $entry = @($manifest.entries | Where-Object { $_.staged_path -eq $relative })
 $match = if ($entry.Count -gt 0) { @($entry | Where-Object { $_.sha256 -ne $hash }).Count -eq 0 } else { $null }
 [ordered]@{path=$relative;semantic_coverage=$read[1];bytes=(Get-Item -LiteralPath $absolute).Length;sha256_at_binding=$hash;listed_in_frozen_manifest=($entry.Count -gt 0);matches_frozen_manifest=$match}
}
$report = [ordered]@{
 schema='c121-author-A-directed-read-binding-v1'
 note='Hashes observed at this binding run, not claimed contemporaneous immutable snapshots of mutable peer-author reads. Frozen manifest checks are explicit. FULL text does not mean independent theorem acceptance.'
 reads=@($records)
}
$report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $owned 'READ_MANIFEST_009.json') -Encoding utf8NoBOM
$bad = @($records | Where-Object { $_.matches_frozen_manifest -eq $false })
$log = @('Author A binding complete', ('Read entries: '+$records.Count), ('Frozen manifest mismatches: '+$bad.Count), 'Mathematical numerical runs: 0', 'Verification service: NOT_SUBMITTED', 'Owned output paths only; no source file changed')
if ($bad.Count -gt 0) { $log += ($bad | ForEach-Object { 'MISMATCH '+$_.path }) }
$log | Set-Content -LiteralPath (Join-Path $owned 'CHECKSUM_BUILD_LOG.txt') -Encoding utf8NoBOM
$lines = Get-ChildItem -LiteralPath $owned -File -Recurse | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object FullName | ForEach-Object {
 $relativeOut = [System.IO.Path]::GetRelativePath($owned,$_.FullName).Replace('\','/')
 (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$relativeOut
}
$lines | Set-Content -LiteralPath (Join-Path $owned 'CHECKSUMS.sha256') -Encoding utf8NoBOM
$log
'Checksummed output files: '+@($lines).Count
if ($bad.Count -gt 0) { throw 'Frozen input mismatch; inspect report without changing sources' }
