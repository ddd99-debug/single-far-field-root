$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$resultDir=Join-Path $workspace 'results/c143'
$utf8=[System.Text.UTF8Encoding]::new($false)
$newNames=@('STATEMENT_PACKET_005.md','PROOF_PACKET_005.md','DEPENDENCIES_PACKET_005.md','REVIEW_READY_005.json','PACKET_005_CHECKSUMS.sha256')
foreach($name in $newNames) {
  if(Test-Path -LiteralPath (Join-Path $resultDir $name)) { throw "Refusing to overwrite frozen $name" }
}
$oldHashes=@{
 'STATEMENT_PACKET_001.md'='62d1588426a16d9450ae77631372c388ead85b99d7ca977b2299982ac78c6893';
 'PROOF_PACKET_001.md'='f65789f420d123bf0c9554a586cd7c6292b51488193e63c1dfcb87fcbabb5a29';
 'DEPENDENCIES_PACKET_001.md'='a61489423a4d19b74508acdc7b526ea10c08cf080d4c9f532432bb48bd301c52';
 'STATEMENT_PACKET_002.md'='8522766bae2fca79cd8d8bea80d53d3d01761743158b18d66b2b3f528f05fe00';
 'PROOF_PACKET_002.md'='fef49650571b0e462a53905991f0f433543d6f8089882503c7ce9dfdf0fff6f8';
 'DEPENDENCIES_PACKET_002.md'='afd6dc38f21c3d5f09282835c0d3172d17f43701ffc2a416e8d1b292617ed7cc';
 'STATEMENT_PACKET_003.md'='4234a75b9021d734157b1a8eece66b4872ac9814563c260e7fac4fbbe64ca00b';
 'PROOF_PACKET_003.md'='79a772eb156da837a661acd6fcd8ec27d18d7bae50bb0c75a14ebd4257df6faa';
 'DEPENDENCIES_PACKET_003.md'='24231e42650493e2864e0e6bf1f9f038f25add8f06defa518453265081f432ba'
}
# Packet004 values are taken from its exact existing manifest, avoiding transcription.
$manifest004=Get-Content -LiteralPath (Join-Path $resultDir 'REVIEW_READY_004.json') -Raw | ConvertFrom-Json
foreach($record in $manifest004.files) {
  if($record.role -eq 'carrying_packet') { $oldHashes[(Split-Path $record.path -Leaf)]=$record.sha256 }
}
foreach($name in $oldHashes.Keys) {
  $actual=(Get-FileHash -LiteralPath (Join-Path $resultDir $name) -Algorithm SHA256).Hash.ToLowerInvariant()
  if($actual -ne $oldHashes[$name]) { throw "Old frozen bytes changed: $name" }
}
$pairs=@{
 'STATEMENT_PACKET_005.md'='CONTACT_STATEMENT_WORKING.md';
 'PROOF_PACKET_005.md'='CONTACT_PROOF_WORKING.md';
 'DEPENDENCIES_PACKET_005.md'='CONTACT_DEPENDENCIES_WORKING.md'
}
foreach($name in $pairs.Keys) {
  [System.IO.File]::Copy((Join-Path $resultDir $pairs[$name]),(Join-Path $resultDir $name),$false)
}
$records=[System.Collections.Generic.List[object]]::new()
function Add-Binding([string]$relative,[string]$role,[string]$extent) {
  $full=Join-Path $workspace $relative
  $records.Add([ordered]@{path=$relative;bytes=(Get-Item -LiteralPath $full).Length;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant();role=$role;read_or_used_extent=$extent})
}
foreach($name in @('STATEMENT_PACKET_005.md','PROOF_PACKET_005.md','DEPENDENCIES_PACKET_005.md')) { Add-Binding "results/c143/$name" 'carrying_packet' 'complete' }
Add-Binding 'results/c143/PROOF_PACKET_002.md' 'carrying_prior_full_proof' 'complete read; sections1-2 and4-6 used for actual foundation, full sharp, wall germ and first contact'
Add-Binding 'results/c143/STATEMENT_PACKET_002.md' 'carrying_prior_scope' 'complete; exact visible-start hypothesis'
Add-Binding 'results/c143/DEPENDENCIES_PACKET_002.md' 'carrying_prior_dependency_boundary' 'complete'
Add-Binding 'data/c143.refs/C048_P.md' 'carrying_prior_full_proof' 'lines1-46 COMPLETE Appendix F section2 read again; whole file bound; fixed_ref6a5d2a2dc566e78aaf92dfedae0cbd329ba58848'
Add-Binding 'data/c143.md' 'original_target_context' 'complete'
foreach($name in @('TASK.md','MATH_NOTE.md','SOURCES.md','START_AUTHORIZATION.md','RUN_CONTRACT.json','SOURCE_BINDINGS.json')) { Add-Binding "data/c143.refs/$name" 'contract_context' 'complete; binding availability is not a claim to have read all46 predecessors' }
foreach($name in @(
 '017_first_contact_quartic_characteristic_reflection.md',
 '018_forward_arc_actual_ambient_product.md',
 '019_actual_incoming_jets_and_causal_past.md',
 '020_paid_closed_exterior_initial_patch.md',
 '021_timelike_analytic_energy_candidate.md',
 '022_initial_geometry_and_energy_audit.md')) {
 Add-Binding "results/c143/journal/$name" 'preserved_author_derivation' 'complete; all carrying arguments reproduced in the new proof; older research wording preserved'
}
foreach($name in @(
 'COORDINATOR_FORWARD_ARC_VISIBILITY_018.md',
 'COORDINATOR_FIRST_CONTACT_ANALYTIC_ROUTES_020.md',
 'COORDINATOR_SOURCE_INTEGRATED_BOUND_021.md',
 'COORDINATOR_SOURCE_DERIVATIVE_CONTROL_022.md',
 'COORDINATOR_LOCAL_EXTENSION_BRANCH_SCOPE_023.md',
 'COORDINATOR_EXTERIOR_TIMELIKE_CONSTRUCTION_024.md',
 'COORDINATOR_CLOSED_INITIAL_PATCH_025.md',
 'COORDINATOR_ACTUAL_ANALYTIC_ENERGY_026.md')) {
 Add-Binding "data/c143.refs/$name" 'research_provenance_not_imported_theorem' 'complete; independently worked through by author; no acceptance inherited'
}
foreach($name in @('build_contact_proof.ps1','freeze_packet_005.ps1')) { Add-Binding "results/c143/computation/$name" 'archival_reproducibility_only' 'complete; text assembly and hash binding only, no mathematical computation' }
$manifest=[ordered]@{
 problem_id='c143';packet_version='005';created_utc=[DateTime]::UtcNow.ToString('o');workspace=$workspace
 verdict='CHECKPOINT';review_target='T_first_contact_continuation_Q1'
 principal_increment='Actual full-germ continuation through the first real-source incidence, via paid full Green initial patch and convergent timelike analytic energy construction'
 exact_scope='Equal-data smooth CB competitor with packet002 exact visible start; all actual first contacts retained; local full three-variable continuation only'
 ready_for_independent_review=$true;independent_acceptance=$false;prior_verdicts_inherited=$false
 author_submitted_verification=$false;reviewer_dispatch_owner='outer coordinator';max_native_reviews_inflight=1
 T_Q1='UNRESOLVED';general_CB='UNRESOLVED';new_excluded_competitor_class=$false
 phase_status='AUTHOR_RESEARCH_CONTINUES_AFTER_FREEZE'
 T0='2026-10-16T02:24:04.326263Z';HARD_END='2026-10-16T12:24:04.326263Z'
 requested_model='gpt-6-astra';requested_effort='ultra';requested_service_tier='priority';backend_identity='UNKNOWN'
 excluded=@('far physical outgoing branch identity','automatic principal real-source branch after incidence','fixed compact transported actual cycle','automatic period vanishing','all-Q continuation','hidden-start accessibility','analytic-D hypothesis','pole classification supplement','T_Q1','general CB uniqueness','global novelty','Lean proof')
 first_open_arrow='continued actual zero-wall germ -> paid source-cycle/branch law through subsequent incidences supplying an actual far two-phase estimate'
 carrying_dependency_policy='Every carrying file and complete reused predecessor proof supplied with exact bytes/SHA256; no prior verdict is a proof premise'
 old_packet_001_004_three_file_bytes_checked_unchanged=$true
 files=$records.ToArray()
}
$manifestPath=Join-Path $resultDir 'REVIEW_READY_005.json'
[System.IO.File]::WriteAllText($manifestPath,($manifest|ConvertTo-Json -Depth 8),$utf8)
$lines=[System.Collections.Generic.List[string]]::new()
foreach($record in $records) { $lines.Add($record.sha256+'  '+$record.path) }
$lines.Add((Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant()+'  results/c143/REVIEW_READY_005.json')
[System.IO.File]::WriteAllLines((Join-Path $resultDir 'PACKET_005_CHECKSUMS.sha256'),$lines,$utf8)
foreach($name in $newNames) {
 $full=Join-Path $resultDir $name
 [ordered]@{path="results/c143/$name";bytes=(Get-Item -LiteralPath $full).Length;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json -Compress
}
