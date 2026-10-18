$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
function LocalPath([string]$p){
 $v=[IO.Path]::GetFullPath((Join-Path $taskRoot $p))
 if(-not $v.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw "Outside workspace: $p"}
 return $v
}
function Sha([string]$p){return (Get-FileHash -LiteralPath (LocalPath $p)).Hash.ToLower()}
$prior=@{}
foreach($lp in @('results/R007_C/READ_LEDGER_002.json','results/R007_C/READ_LEDGER_003.json','results/R007_C/READ_LEDGER_004.json')){
 $l=Get-Content -Raw -LiteralPath (LocalPath $lp)|ConvertFrom-Json
 foreach($e in $l.entries){
  if((Sha $e.path) -ne $e.sha256){throw "Prior read changed: $($e.path)"}
  $prior[$e.path]=$e
 }
}
$oldArtifacts=@{}
foreach($cp in @('results/R007_C/CHECKSUMS.sha256','results/R007_C/CHECKSUMS_002.sha256','results/R007_C/CHECKSUMS_003.sha256','results/R007_C/CHECKSUMS_004.sha256')){
 foreach($line in Get-Content -LiteralPath (LocalPath $cp)){
  if($line -match '^([0-9a-fA-F]{64})\s+\*?(.+)$'){
   $p='results/R007_C/'+$Matches[2].Trim()
   if((Sha $p) -ne $Matches[1].ToLower()){throw "Old artifact changed: $p"}
   $oldArtifacts[$p]=$true
  }
 }
}
$packetCount=0
foreach($dir in @('input/inbox/MAIN_004','input/inbox/B_SOURCE_CLASS_003')){
 $m=Get-Content -Raw -LiteralPath (LocalPath "$dir/FROZEN_MANIFEST.json")|ConvertFrom-Json
 foreach($f in $m.files){
  $p="$dir/$($f.path)"
  if((Sha $p) -ne $f.sha256 -or (Get-Item -LiteralPath (LocalPath $p)).Length -ne $f.bytes){throw "Frozen input changed: $p"}
  $packetCount++
 }
}
$catalog=Get-Content -Raw input/REFERENCE_CATALOG.json|ConvertFrom-Json
$entries=[Collections.Generic.List[object]]::new()
function AddRead([string]$p,[string]$scope,[string]$mode,[string]$use,[string]$reuse=''){
 $hash=Sha $p
 $binding=$null
 if($p.StartsWith('data/cb2d/CB2D-R001-20261016.refs/')){
  $suffix=$p.Substring('data/cb2d/CB2D-R001-20261016.refs/'.Length)
  $binding=@($catalog.files|Where-Object {$_.file -eq $suffix})[0]
  if(-not $binding -or $hash -ne $binding.sha256){throw "Catalog mismatch: $p"}
 }
 $entries.Add([ordered]@{path=$p;sha256=$hash;scope=$scope;read_mode=$mode;dependency_use=$use;prior_read_binding=$reuse;catalog_sha256=if($binding){$binding.sha256}else{$null}})
}
AddRead 'AGENTS.md' 'FULL' 'FULL_REREAD_005' 'Workspace, memory, proof discipline; current bounded user task controls.'
AddRead 'input/RUN_CLOCK.json' 'FULL' 'FULL_REREAD_005' 'Same unique clock and hard end.'
foreach($p in @('data/cb2d/CB2D-R001-20261016.md','input/TASK.md','input/MATH_START.md','input/PROJECT_BINDING.json')){
 AddRead $p 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Exact original target, original sources and fixed parameters, actual endpoint system and same activation.' 'READ_LEDGER_002/003/004.json'
}
AddRead 'input/REFERENCE_CATALOG.json' 'sections: machine parse of all entries; exact bearing path/hash entries' 'VERIFIED_HASH_CATALOG_BIND' 'Locate/hash original N2b, collar and period dependencies; no proof label imported.'
foreach($dir in @('input/inbox/MAIN_004','input/inbox/B_SOURCE_CLASS_003')){
 AddRead "$dir/FROZEN_MANIFEST.json" 'FULL' 'FULL_READ_AND_ALL_ENTRIES_VERIFIED' 'Frozen version binding before new proof-body reading.'
}
AddRead 'input/inbox/MAIN_004/PERSONAL_DERIVATION_004.md' 'FULL' 'FULL_READ_005' 'FINAL scalar evolution, fold/cubic coefficients and velocities, incidence division, cap comparison and exact limitations.'
AddRead 'input/inbox/MAIN_004/CONFLUENCE_003.md' 'FULL' 'FULL_READ_005' 'Final synthesis with honest historical version/status limits, compared to actual proof body.'
AddRead 'input/inbox/B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md' 'FULL' 'FULL_READ_005' 'Complete source-side normalization, deck-corrected reflection, restricted numerator factorization and domain/evolution tests.'
AddRead 'input/inbox/B_SOURCE_CLASS_003/RESULT_003.md' 'FULL' 'FULL_READ_005_SCOPE_ONLY' 'Exact author claim boundaries and incomplete MAIN004 input distinction; not proof substitute.'
AddRead 'input/frozen_A002_final/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md' 'FULL (prior); sections 2 cross-domain and 6 reflection clauses reread' 'VERIFIED_HASH_REUSE_AND_EXACT_CLAUSES' 'Original full source domains, interior identity, entire-coordinate extension and conjugacy-compatible refined reflection.' 'READ_LEDGER_003/004.json'
AddRead 'input/inbox/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md' 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Earlier conditional contact/full-field scope retained; no new contact theorem inferred.' 'READ_LEDGER_002/004.json'
AddRead 'input/inbox/B_002/B002_SOURCE_REGULARITY_ATTACK.md' 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Exact fixed mixed-point Banach bidisks, interior derivative evaluations and actual boundary-initial matching; source boundary is outside F second-coordinate disk.' 'READ_LEDGER_004.json'
AddRead 'input/inbox/B_SOURCE_CLASS_003/B002_SOURCE_REGULARITY_ATTACK.md' 'FULL (identical prior-read bytes)' 'HASH_IDENTICAL_COPY_REUSE' 'B002 in new B packet is unchanged; scope not transferred to B003.' 'input/inbox/B_002/B002_SOURCE_REGULARITY_ATTACK.md; READ_LEDGER_004.json'
AddRead 'input/inbox/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md' 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Exact quadratic/cubic fixed-h0 jets, finite correspondence, original-mu qualification, open-arc limits and full vertical invariance.' 'READ_LEDGER_004.json'
AddRead 'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md' 'FULL (prior); sections 2-3 and 5 reread' 'VERIFIED_HASH_REUSE_AND_EXACT_CLAUSES' 'Original logs, full both-phase source, interior identity, signed jumps, all lower-end terms and one-sided trace argument.' 'READ_LEDGER_002/003/004.json'
AddRead 'data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_MIXED_COLLAR_004.md' 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Actual regular one-sided graph/same S/sheet interface; no corner theorem.' 'READ_LEDGER_002/003/004.json'
AddRead 'data/cb2d/CB2D-R001-20261016.refs/R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md' 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Only paid homogeneous-test open-path balance with retained primitive/log/end terms; no new cycle or measure claim.' 'READ_LEDGER_002/004.json'
AddRead 'input/inbox/MAIN_003/PERSONAL_DERIVATION_003.md' 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Prior executed connector/period/plane route boundary, not used as a review of MAIN004.' 'READ_LEDGER_004.json'
foreach($lp in @('results/R007_C/READ_LEDGER_002.json','results/R007_C/READ_LEDGER_003.json','results/R007_C/READ_LEDGER_004.json')){
 AddRead $lp 'sections: all entries machine-parsed and hashes checked' 'PRIOR_READING_BINDING_CHECK' 'Own actual complete-reading bindings; hash checks are not new proof-body reads.'
}
$ledger=[ordered]@{problem_id='cb2d/CB2D-R001-20261016';role='R007_C';stage='005';RH_MODE='AUDIT_RH';entries=$entries;later_main_or_B_response_read=$false;own_anchor_independently_certified=$false;external_results_imported=@();B_snapshot_note='The incomplete 4e5050... snapshot was B author input; C used final MAIN004 707a755... and does not claim reading the snapshot itself.';unread_files='Author ledgers, other stage results and scripts were hash-checked as manifest entries, not imported as proof bodies.'}
$ledger|ConvertTo-Json -Depth 8|Set-Content results/R007_C/READ_LEDGER_005.json
$freeze=Get-Content -Raw results/R007_C/FIRST_REPORT_FREEZE_005.json|ConvertFrom-Json
if((Sha $freeze.report) -ne $freeze.sha256){throw 'Frozen report changed'}
if(-not (Get-Content -Raw results/R007_C/FIRST_REPORT_005.sha256).StartsWith($freeze.sha256)){throw 'Report sidecar mismatch'}
$state=Get-Content -Raw results/R007_C/STATE_DELTA_005.json|ConvertFrom-Json
if($state.problem_id -ne 'cb2d/CB2D-R001-20261016' -or $state.terminal_verdict -ne 'CHECKPOINT'){throw 'Identity/status mismatch'}
$qa=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');packet_entries_verified=$packetCount;prior_read_paths_unchanged=$prior.Count;old_C_artifacts_unchanged=$oldArtifacts.Count;read_entries=$entries.Count;catalog_bound_entries=@($entries|Where-Object {$_.catalog_sha256}).Count;first_report_sha256=$freeze.sha256;first_report_unchanged=$true;json_parse='PASS';hash_and_version_checks='PASS';mathematical_evidence='Scoped independent reconstruction only; no full M/N2 or whole-target verification';new_input_scope='Source-trace factorization supported; analytic state quotient and original-mu exclusion unpaid'}
$qa|ConvertTo-Json -Depth 5|Set-Content results/R007_C/QA_LOG_005.json
$outs=@(Get-ChildItem -LiteralPath (LocalPath 'results/R007_C') -File|Where-Object {$_.Name -match '_005\.' -and $_.Name -ne 'CHECKSUMS_005.sha256'}|Sort-Object Name)
$lines=@()
foreach($f in $outs){$lines+=((Get-FileHash -LiteralPath $f.FullName).Hash.ToLower()+'  '+$f.Name)}
$lines|Set-Content results/R007_C/CHECKSUMS_005.sha256
$qa|ConvertTo-Json -Depth 5
"Checksummed new files: $($outs.Count)"

