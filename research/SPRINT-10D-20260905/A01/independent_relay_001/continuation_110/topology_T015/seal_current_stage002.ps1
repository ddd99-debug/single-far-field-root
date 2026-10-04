$ErrorActionPreference = 'Stop'
$stage = [IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'results/c018_topology/T015'))
$roles = Get-Content -LiteralPath (Join-Path $stage 'ROLE_REGISTRY.json') -Raw | ConvertFrom-Json
if (@($roles.authors).Count -ne 3 -or @($roles.reviewers).Count -ne 2) { throw 'Actual role counts missing.' }
foreach ($role in (@($roles.authors) + @($roles.reviewers))) {
 if ($role.status -ne 'RETURNED_AND_CLOSED') { throw ('Owned role not closed: ' + $role.role) }
}
if ($roles.proof_service.pending -ne 0) { throw 'Owned service request pending.' }
$required = @('RESULT.md','RESUME.md','PAUSE_HANDOFF.md','STATE_DELTA.json','REVIEW_COVERAGE.md','ROUTE_SELF_REVIEW.md','reviews/R1/FIRST_REPORT.md','reviews/R2/FIRST_REPORT.md','reviews/R1/ADDENDUM_PACKET002.md','reviews/R2/ADDENDUM_PACKET002.md','execution001/REVIEW_FINAL_AND_CLOSE.json')
foreach ($p in $required) { if (-not (Test-Path -LiteralPath (Join-Path $stage $p) -PathType Leaf)) { throw ('Missing final document: ' + $p) } }
$packet = Join-Path $stage 'review_packet001'
$expectedBinding = '2d6d2cb9dc51862f684173607da70a5311c0c9028041a285fab3ebb8d872753c'
$expectedChecks = 'dd89964bf8b5f9aba09788f57d59e3ae52c5b5979b1e095ebf3cace63631a072'
if ((Get-FileHash -LiteralPath (Join-Path $packet 'BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expectedBinding) { throw 'Frozen packet binding changed.' }
if ((Get-FileHash -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expectedChecks) { throw 'Frozen packet checksum list changed.' }
$binding = Get-Content -LiteralPath (Join-Path $packet 'BINDING.json') -Raw | ConvertFrom-Json
foreach ($f in $binding.files) {
 $p = Join-Path $packet $f.packet_path
 if ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() -ne $f.sha256) { throw ('Frozen packet file changed: ' + $f.packet_path) }
}
$packet2 = Join-Path $stage 'review_packet002'
$expectedBinding2 = '18602b5db68e2f23cc97c6bddcd3dd34e65da01f278b8f8a5c7a0c63ac32efe9'
$expectedChecks2 = '879dc9a599375bb00bf9b7d16f2e1f2081534c41b77268d03bb7d19aca90b633'
if ((Get-FileHash -LiteralPath (Join-Path $packet2 'BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expectedBinding2) { throw 'Packet002 binding changed.' }
if ((Get-FileHash -LiteralPath (Join-Path $packet2 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expectedChecks2) { throw 'Packet002 checksum list changed.' }
$binding2 = Get-Content -LiteralPath (Join-Path $packet2 'BINDING.json') -Raw | ConvertFrom-Json
foreach ($f in $binding2.files) {
 if ((Get-FileHash -LiteralPath (Join-Path $packet2 $f.packet_path) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $f.sha256) { throw ('Packet002 changed: ' + $f.packet_path) }
}
$exclude = @('CHECKSUMS.sha256','INTEGRITY_FINAL.json','FINAL_READY.json')
$rows = @()
foreach ($file in (Get-ChildItem -LiteralPath $stage -Recurse -File | Sort-Object FullName)) {
 $rel = $file.FullName.Substring($stage.Length+1).Replace('\','/')
 if ($exclude -contains $rel) { continue }
 $sha = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 $rows += "$sha  $rel"
}
[IO.File]::WriteAllText((Join-Path $stage 'CHECKSUMS.sha256'), (($rows -join "`n") + "`n"), [Text.UTF8Encoding]::new($false))
$receipt = [ordered]@{
 stage='C110'; problem_id='c018_topology/T015'; sealed_at_utc=[DateTime]::UtcNow.ToString('o');
 files_bound=$rows.Count; checksum_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant();
 immutable_packet='review_packet001'; packet_files_checked=@($binding.files).Count; packet_binding_sha256=$expectedBinding; packet_checksums_sha256=$expectedChecks;
 current_packet="review_packet002"; current_packet_binding_sha256=$expectedBinding2; current_packet_checksums_sha256=$expectedChecks2; current_packet_files_checked=@($binding2.files).Count; owned_authors_closed=3; owned_reviewers_closed=2; owned_service_pending=0;
 exclusion_from_checksum_cycle=$exclude;
 scope='Integrity only, not correctness or Goal status. Includes local-only record hashes; private archive filtering is root-owned.'
}
[IO.File]::WriteAllText((Join-Path $stage 'INTEGRITY_FINAL.json'), ($receipt | ConvertTo-Json -Depth 6), [Text.UTF8Encoding]::new($false))
$receipt | ConvertTo-Json -Depth 6
