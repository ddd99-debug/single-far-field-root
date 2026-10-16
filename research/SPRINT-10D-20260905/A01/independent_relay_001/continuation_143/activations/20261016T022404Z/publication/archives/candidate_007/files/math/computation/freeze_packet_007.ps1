$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outDir = Join-Path $taskRoot 'results/c143'
$stamp = [DateTimeOffset]::UtcNow
if ($stamp -ge [DateTimeOffset]'2026-10-16T12:24:04.326263Z') { throw 'Original hard end reached' }
$utf8 = [System.Text.UTF8Encoding]::new($false)
$oldChecked = 0
for ($n=1; $n -le 6; $n++) {
  $tag = '{0:d3}' -f $n
  $manifestName = if ($n -eq 1) { 'REVIEW_READY.json' } else { "REVIEW_READY_$tag.json" }
  $old = Get-Content -Raw -LiteralPath (Join-Path $outDir $manifestName) | ConvertFrom-Json
  foreach ($stem in @('STATEMENT_PACKET','PROOF_PACKET','DEPENDENCIES_PACKET')) {
    $relative = "results/c143/${stem}_$tag.md"
    $binding = @($old.files | Where-Object { $_.path -eq $relative })
    if ($binding.Count -ne 1) { throw "Missing old binding $relative" }
    $item = Get-Item -LiteralPath (Join-Path $taskRoot $relative)
    $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($item.Length -ne $binding[0].bytes -or $hash -ne $binding[0].sha256) { throw "Old bytes changed $relative" }
    $oldChecked++
  }
}
$old006 = Get-Content -Raw -LiteralPath (Join-Path $outDir 'REVIEW_READY_006.json') | ConvertFrom-Json
foreach ($binding in $old006.files) {
  $item = Get-Item -LiteralPath (Join-Path $taskRoot $binding.path)
  $hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($item.Length -ne $binding.bytes -or $hash -ne $binding.sha256) { throw "006 bound bytes changed: $($binding.path)" }
}
foreach ($name in @('STATEMENT_PACKET_007.md','PROOF_PACKET_007.md','DEPENDENCIES_PACKET_007.md','REVIEW_READY_007.json','PACKET_007_CHECKSUMS.sha256')) {
  if (Test-Path -LiteralPath (Join-Path $outDir $name)) { throw "Immutable output already exists $name" }
}
$copies = @(
  @('ENTIRE_STATEMENT_WORKING_007.md','STATEMENT_PACKET_007.md'),
  @('ENTIRE_PROOF_WORKING_007.md','PROOF_PACKET_007.md'),
  @('ENTIRE_DEPENDENCIES_WORKING_007.md','DEPENDENCIES_PACKET_007.md')
)
foreach ($pair in $copies) { Copy-Item -LiteralPath (Join-Path $outDir $pair[0]) -Destination (Join-Path $outDir $pair[1]) }
$specs = [System.Collections.Generic.List[object]]::new()
foreach ($name in @('STATEMENT_PACKET_007.md','PROOF_PACKET_007.md','DEPENDENCIES_PACKET_007.md')) {
  $specs.Add(@{ path="results/c143/$name"; role='carrying_packet'; extent='complete; all substantive special lemmas proved here; no prior verdict inherited' })
}
$specs.Add(@{path='results/c143/journal/033_bounded_entire_quartic_rigidity.md';role='noncarrying_author_derivation_index';extent='complete; complete carrying arguments are in the new proof'})
foreach ($name in @('COORDINATOR_ENTIRE_PERIOD_RIGIDITY_038.md','COORDINATOR_BOUNDED_ENTIRE_RIGIDITY_039.md','COORDINATOR_REGULARITY_SUPPORT_040.md','COORDINATOR_CONTRIBUTION_CORRECTION_041.md','COORDINATOR_HUP_PREDECESSOR_SCREEN_042.md')) {
  $specs.Add(@{path="data/c143.refs/$name";role='noncarrying_research_and_novelty_provenance';extent='complete note read; no external theorem imported from unread primary proof;041 corrects old odd-return novelty'})
}
$specs.Add(@{path='data/c143.md';role='original_target_context';extent='complete read; target unresolved, not replaced by new theorem'})
foreach ($name in @('TASK.md','MATH_NOTE.md','SOURCES.md','START_AUTHORIZATION.md','RUN_CONTRACT.json','SOURCE_BINDINGS.json')) {
  $specs.Add(@{path="data/c143.refs/$name";role='noncarrying_contract_context';extent='complete read; availability of46 predecessor files is not reading/import of all46'})
}
$specs.Add(@{path='results/c143/computation/freeze_packet_007.ps1';role='archival_reproducibility_only';extent='complete; copying and byte/hash binding only, no mathematical computation or model dispatch'})
$files = foreach ($spec in $specs) {
  $item = Get-Item -LiteralPath (Join-Path $taskRoot $spec.path)
  [ordered]@{path=$spec.path;bytes=$item.Length;sha256=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant();role=$spec.role;read_or_used_extent=$spec.extent}
}
$ready = [ordered]@{
  problem_id='c143';packet_version='007';created_utc=$stamp.ToString('o');workspace=$taskRoot;
  verdict='CHECKPOINT';review_target='T_bounded_entire_quartic_rigidity';
  principal_increment='All-kappa bounded entire Helmholtz rigidity on the actual quartic; arbitrary paid compact lifted FULL-Green J-period zero-wall restriction';
  exact_scope='Statement A/B only; no automatic classification of actual later cycles and no new competitor class';
  ready_for_independent_review=$true;independent_acceptance=$false;prior_verdicts_inherited=$false;
  author_submitted_verification=$false;reviewer_dispatch_owner='outer coordinator';max_native_reviews_inflight=1;
  T_Q1='UNRESOLVED';general_CB='UNRESOLVED';new_excluded_competitor_class=$false;
  phase_status='AUTHOR_RESEARCH_CONTINUES_AFTER_FREEZE';
  T0='2026-10-16T02:24:04.326263Z';HARD_END='2026-10-16T12:24:04.326263Z';
  requested_model='gpt-6-astra';requested_effort='ultra';requested_service_tier='priority';backend_identity='UNKNOWN';
  excluded=@('old odd-return consequence as new','new polynomial/PDE/PW framework','global novelty claim','arbitrary transported-cycle classification','actual later target-return realization','new equal-data competitor exclusion','physical singularity or nonuniqueness','hidden-start accessibility','T_Q1','general CB','Lean proof');
  first_open_arrow='actual post005 full zero-wall germ -> paid later cycle/branch law placing its difference in the bounded-entire class or providing its own original-plane far estimate';
  carrying_dependency_policy='Only the complete new statement/proof/dependencies carry mathematics; explicit foundational lemmas proved there. No C048 or previous packet theorem invoked. Historical notes and contracts tagged noncarrying.';
  old_packet_001_006_three_file_bytes_checked_unchanged=$true;old_frozen_files_checked=$oldChecked;
  all_006_bound_files_checked_unchanged=@($old006.files).Count;
  contribution_corrections=@('041: old001 section7 already excludes actual odd return on any open quartic patch, all frequencies','042: polynomial/PDE and Paley-Wiener framework is prior work; global novelty UNKNOWN');
  files=@($files)
}
$readyPath = Join-Path $outDir 'REVIEW_READY_007.json'
[IO.File]::WriteAllText($readyPath, ($ready | ConvertTo-Json -Depth 12)+"`n", $utf8)
$lines = [System.Collections.Generic.List[string]]::new()
foreach ($file in $files) { $lines.Add("$($file.sha256)  $($file.path)") }
$readyHash = (Get-FileHash -LiteralPath $readyPath -Algorithm SHA256).Hash.ToLowerInvariant()
$lines.Add("$readyHash  results/c143/REVIEW_READY_007.json")
[IO.File]::WriteAllText((Join-Path $outDir 'PACKET_007_CHECKSUMS.sha256'), (($lines -join "`n")+"`n"), $utf8)
[ordered]@{freeze_utc=$stamp.ToString('o');files=@($files).Count;old_packet_files_checked=$oldChecked;old006_bound_files_checked=@($old006.files).Count;ready_sha256=$readyHash;packet_files=@($files | Where-Object {$_.role -eq 'carrying_packet'})} | ConvertTo-Json -Depth 5
