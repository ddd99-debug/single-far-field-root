$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
function LocalPath([string]$p) {
  $v=[IO.Path]::GetFullPath((Join-Path $taskRoot $p))
  if(-not $v.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw "Outside workspace: $p"}
  return $v
}
function Sha([string]$p) { return (Get-FileHash -LiteralPath (LocalPath $p) -Algorithm SHA256).Hash.ToLower() }
$prior=@{}
foreach($lp in @('results/R007_C/READ_LEDGER_002.json','results/R007_C/READ_LEDGER_003.json')){
  $l=Get-Content -Raw -LiteralPath (LocalPath $lp) | ConvertFrom-Json
  foreach($e in $l.entries){
    if((Sha $e.path) -ne $e.sha256){throw "Prior read changed: $($e.path)"}
    $prior[$e.path]=$e
  }
}
$oldArtifacts=@{}
foreach($cp in @('results/R007_C/CHECKSUMS.sha256','results/R007_C/CHECKSUMS_002.sha256','results/R007_C/CHECKSUMS_003.sha256')){
  foreach($line in Get-Content -LiteralPath (LocalPath $cp)){
    if($line -match '^([0-9a-fA-F]{64})\s+\*?(.+)$'){
      $p='results/R007_C/'+$Matches[2].Trim()
      if((Sha $p) -ne $Matches[1].ToLower()){throw "Old artifact changed: $p"}
      $oldArtifacts[$p]=$true
    }
  }
}
$packetCount=0
foreach($dir in @('input/inbox/A_DEGENERATE_004','input/inbox/B_002','input/inbox/R1_B_CONTINUATION_003','input/inbox/MAIN_003')){
  $m=Get-Content -Raw -LiteralPath (LocalPath "$dir/FROZEN_MANIFEST.json") | ConvertFrom-Json
  foreach($f in $m.files){
    $p="$dir/$($f.path)"
    if((Sha $p) -ne $f.sha256 -or (Get-Item -LiteralPath (LocalPath $p)).Length -ne $f.bytes){throw "Frozen input changed: $p"}
    $packetCount++
  }
}
$catalog=Get-Content -Raw input/REFERENCE_CATALOG.json | ConvertFrom-Json
$entries=[Collections.Generic.List[object]]::new()
function AddRead([string]$p,[string]$scope,[string]$mode,[string]$use,[string]$reuse=''){
  $hash=Sha $p
  $binding=$null
  if($p.StartsWith('data/cb2d/CB2D-R001-20261016.refs/')){
    $suffix=$p.Substring('data/cb2d/CB2D-R001-20261016.refs/'.Length)
    $binding=@($catalog.files | Where-Object {$_.file -eq $suffix})[0]
    if(-not $binding -or $hash -ne $binding.sha256){throw "Catalog mismatch: $p"}
  }
  $entries.Add([ordered]@{path=$p;sha256=$hash;scope=$scope;read_mode=$mode;dependency_use=$use;prior_read_binding=$reuse;catalog_sha256=if($binding){$binding.sha256}else{$null}})
}
AddRead 'AGENTS.md' 'FULL' 'FULL_REREAD_004' 'Workspace, memory and proof discipline; current bounded user task controls.'
AddRead 'input/RUN_CLOCK.json' 'FULL' 'FULL_REREAD_004' 'Unchanged unique R007 clock.'
foreach($p in @('data/cb2d/CB2D-R001-20261016.md','input/TASK.md','input/MATH_START.md','input/PROJECT_BINDING.json')){
  AddRead $p 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Original full target, source constraints, fixed activation and complete endpoint starting system.' 'READ_LEDGER_002.json; READ_LEDGER_003.json'
}
AddRead 'input/REFERENCE_CATALOG.json' 'sections: metadata; all entries parsed; exact bearing path/hash entries' 'CATALOG_PARSE_HASH_BIND' 'Locate and hash original source/collar/current dependencies.'
foreach($dir in @('input/inbox/A_DEGENERATE_004','input/inbox/B_002','input/inbox/R1_B_CONTINUATION_003','input/inbox/MAIN_003')){
  AddRead "$dir/FROZEN_MANIFEST.json" 'FULL' 'FULL_READ_AND_ALL_ENTRIES_HASHED' 'Bind frozen packet before proof-body reading; no verdict imported.'
}
AddRead 'input/coordinator_probe/JET_PROBE_001.md' 'FULL' 'FULL_READ_004' 'Independent quadratic/cubic probe reconstruction, moving terms and hypotheses.'
AddRead 'input/inbox/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md' 'FULL' 'FULL_READ_004' 'Primary exact author object: jets, original mu, finite roots, history closure, both open-arc sectors, abstract diagnostic.'
AddRead 'input/inbox/B_002/B002_SOURCE_REGULARITY_ATTACK.md' 'FULL' 'FULL_READ_004' 'Complete actual-state proof, fixed bidisks, boundary Picard, reflection and source consequence; exceptional-factor generality not imported.'
AddRead 'input/inbox/R1_B_CONTINUATION_003/FIRST_REPORT_003.md' 'FULL' 'FULL_READ_004' 'Separate B-only review and version scope; not proof substitute and not an A004 review.'
AddRead 'input/frozen_A002_final/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md' 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Complete field-domain references and exact full source evolution; stage003 qualifications retained.' 'READ_LEDGER_003.json'
AddRead 'input/inbox/A_DEGENERATE_004/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md' 'FULL (same bytes read in prior stage at bound path)' 'HASH_IDENTICAL_COPY_REUSE' 'Same final A002 dependency in A004 packet, not a new acceptance.' 'input/frozen_A002_final/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md; READ_LEDGER_003.json'
AddRead 'input/inbox/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md' 'FULL (prior); sections 4-6 reread' 'VERIFIED_HASH_REUSE_AND_EXACT_CLAUSES' 'Goursat/Volterra, physical two-arm transport, actual integer correction and full source derivative.' 'READ_LEDGER_002.json'
AddRead 'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md' 'FULL (prior)' 'VERIFIED_HASH_SAME_SESSION_REUSE' 'Full E/J/log phases, source-face signs and endpoint terms; source scope already reconstructed stage003.' 'READ_LEDGER_002.json; READ_LEDGER_003.json'
AddRead 'data/cb2d/CB2D-R001-20261016.refs/R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md' 'FULL' 'FULL_REREAD_004' 'Countable actual regular-collar/lift localization only; no new corner removal or full witness coverage.' 'READ_LEDGER_002.json'
AddRead 'data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_MIXED_COLLAR_004.md' 'FULL (prior); sections 3-4 reread' 'VERIFIED_HASH_REUSE_AND_EXACT_CLAUSES' 'Actual smooth one-sided graph, same component, complete phases and prescribed integer; not a corner theorem.' 'READ_LEDGER_002.json; READ_LEDGER_003.json'
AddRead 'data/cb2d/CB2D-R001-20261016.refs/R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md' 'FULL (prior); sections 1-2 and 4-5 reread' 'VERIFIED_HASH_REUSE_AND_EXACT_CLAUSES' 'Corrected open-path source primitive, true periods, signed conormal and retained exit terms.' 'READ_LEDGER_002.json'
AddRead 'input/inbox/MAIN_003/PERSONAL_DERIVATION_003.md' 'FULL' 'FULL_READ_AFTER_FIRST_REPORT_FREEZE' 'Separate route challenge: connector, period, full angular/plane coefficient, pairing and singular prolongation; own C anchor not self-certified.'
AddRead 'input/inbox/MAIN_003/CONFLUENCE_002.md' 'FULL' 'FULL_READ_AFTER_FIRST_REPORT_FREEZE' 'Main synthesis with honest time/version limits; later R1 B and A004 developments kept separate.'
AddRead 'results/R007_C/READ_LEDGER_002.json' 'sections: all entries machine checked and path/scope displayed' 'PRIOR_FULL_READ_BINDING_CHECK' 'Verify unchanged prior readings; not substitute for proof bodies.'
AddRead 'results/R007_C/READ_LEDGER_003.json' 'sections: all entries machine checked; first 80 lines displayed' 'PRIOR_FULL_READ_BINDING_CHECK' 'Bind own final A002 full reading and exact source dependency reuse.'
AddRead 'results/R007_C/SOURCE_THEOREM_FREEZE_003.json' 'sections: machine hash comparison' 'PRIOR_FREEZE_INTEGRITY_ONLY' 'Prior frozen review unchanged; no C self-certification.'
$ledger=[ordered]@{problem_id='cb2d/CB2D-R001-20261016';role='R007_C';stage='004';RH_MODE='AUDIT_RH';entries=$entries;no_later_A004_response_or_review_read=$true;main_proof_bodies_read_after_first_report_freeze=$true;external_results_imported=@();unread_author_files='A003 author response/addendum and author ledgers/results not used as proof; hash checks do not claim body reading.'}
$ledger | ConvertTo-Json -Depth 8 | Set-Content results/R007_C/READ_LEDGER_004.json
$freeze=Get-Content -Raw results/R007_C/FIRST_REPORT_FREEZE_004.json | ConvertFrom-Json
if((Sha $freeze.report) -ne $freeze.sha256){throw 'Frozen first report changed'}
if(-not (Get-Content -Raw results/R007_C/FIRST_REPORT_004.sha256).StartsWith($freeze.sha256)){throw 'Report sidecar mismatch'}
$state=Get-Content -Raw results/R007_C/STATE_DELTA_004.json | ConvertFrom-Json
if($state.problem_id -ne 'cb2d/CB2D-R001-20261016' -or $state.terminal_verdict -ne 'CHECKPOINT'){throw 'Identity/status mismatch'}
$qa=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');packet_entries_verified=$packetCount;prior_read_paths_unchanged=$prior.Count;old_C_artifacts_unchanged=$oldArtifacts.Count;read_entries=$entries.Count;catalog_bound_entries=@($entries|Where-Object {$_.catalog_sha256}).Count;first_report_sha256=$freeze.sha256;first_report_unchanged=$true;json_parse='PASS';hash_and_version_checks='PASS';mathematical_evidence='Scoped independent reconstruction only; no whole-target verification';main_route_status='Separate postfreeze assessment, not C anchor self-acceptance'}
$qa | ConvertTo-Json -Depth 5 | Set-Content results/R007_C/QA_LOG_004.json
$outs=@(Get-ChildItem -LiteralPath (LocalPath 'results/R007_C') -File | Where-Object {$_.Name -match '_004\.' -and $_.Name -ne 'CHECKSUMS_004.sha256'} | Sort-Object Name)
$lines=@()
foreach($f in $outs){$lines += ((Get-FileHash -LiteralPath $f.FullName).Hash.ToLower()+'  '+$f.Name)}
$lines | Set-Content results/R007_C/CHECKSUMS_004.sha256
$qa | ConvertTo-Json -Depth 5
"Checksummed new files: $($outs.Count)"

