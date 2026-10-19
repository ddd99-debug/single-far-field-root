$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outDir = [IO.Path]::GetFullPath((Join-Path $workspace 'results/R010_MAIN'))
$utf8 = [Text.UTF8Encoding]::new($false)
function Write-New([string]$name, [string]$content) {
  $target = [IO.Path]::GetFullPath((Join-Path $outDir $name))
  if (-not $target.StartsWith($outDir + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output boundary violation' }
  $stream = [IO.File]::Open($target, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
  try { $bytes=$utf8.GetBytes($content); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
function Hash([string]$path) { (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() }
$now = [DateTimeOffset]::UtcNow.ToString('o')
$records = [Collections.Generic.List[object]]::new()
function Read-Record([string]$path,[string]$scope,[string]$range,[string]$use) {
  $records.Add([ordered]@{path=$path;sha256=(Hash $path);bytes=(Get-Item -LiteralPath $path).Length;scope=$scope;reading_range=$range;dependency_use=$use})
}
foreach($p in @('AGENTS.md','input/RUN_CLOCK.json','input/PROJECT_BINDING.json','input/FAILURE_AND_PERSISTENCE_LIMITS.md')) {
  Read-Record $p 'FULL_THIS_STAGE' 'all' 'Current authority, identity, deadline and file-only persistence; no control operations'
}
foreach($p in @('.agents/skills/direct-proving/SKILL.md','.agents/skills/identify-key-failures/SKILL.md','.agents/skills/construct-counterexamples/SKILL.md')) {
  Read-Record $p 'FULL_THIS_STAGE' 'all' 'Mathematical direct screening and scoped abstract falsification only; current no-memory/no-search override retained'
}
foreach($role in @('A','B','C')) {
  $base='input/inbox/'+$role+'_001/'
  Read-Record ($base+'PERSONAL_DERIVATION_001.md') 'FULL_THIS_STAGE' 'all sections and limitations' 'Formula-bearing confluence; exact author scope, not independent acceptance'
  Read-Record ($base+'RESULT_001.md') 'FULL_THIS_STAGE' 'all' 'Author status compared with full proof; not bearing by itself'
  Read-Record ($base+'FROZEN_MANIFEST.json') 'FULL_THIS_STAGE' 'all' 'Actual byte/hash binding; no proof promotion'
  Read-Record ($base+'READ_LEDGER_001.json') 'FULL_THIS_STAGE' 'all; B and C separately reread after aggregated display truncated' 'Author read scope only; does not substitute for main full proof reading'
  Read-Record ($base+'DEPENDENCY_GRAPH.mmd') 'FULL_THIS_STAGE' 'all' 'Dependency/scope crosscheck'
}
Read-Record 'input/inbox/A_001/exact_jet_algebra_001.js' 'FULL_THIS_STAGE' 'all' 'Read exact algebra implementation; not rerun and not an arbitrary-order PDE certificate'
Read-Record 'input/inbox/A_001/EXACT_ALGEBRA_001.log' 'FULL_THIS_STAGE' 'all' 'Original author log only; no newly claimed execution receipt'
Read-Record 'input/inbox/C_001/SOURCE_REQUEST_001.md' 'FULL_THIS_STAGE' 'all' 'Missing author references and audit boundaries; no external retrieval'
foreach($p in @('input/followup_sources/SOURCE_PHASE_DEDUP_001.md','input/followup_sources/CORNER_PROJECTIVE_JET_DIAGNOSTIC_001.md','input/followup_sources/R009_B001/PERSONAL_DERIVATION_001.md','input/followup_sources/R009_B001/WORKING_CALCULATIONS_001.md')) {
  Read-Record $p 'FULL_THIS_STAGE' 'all' 'Deduplication and actual formula comparison; old mixed-S antecedents not reaccepted wholesale'
}
foreach($p in @('results/R010_MAIN/PERSONAL_DERIVATION_001.md','results/R010_MAIN/SCOPE_ADDENDUM_001.md')) {
  Read-Record $p 'FULL_REREAD_THIS_STAGE' 'all' 'Prior full-source matrix/CGO failures and corrected scope preserved unchanged'
}
Read-Record 'input/R010_INBOX_STATUS.json' 'FULL_THIS_STAGE' 'all at initial observation; entries rechecked before finalization' 'Only A/B/C001 packets supplied in observed entries; R1 remains pending, no verdict presumed'
Read-Record 'results/R010_MAIN/READ_LEDGER_001.json' 'METADATA_PARTIAL' 'schema keys, first two records, selected prior record ranges and hashes; not a new full read of the whole JSON' 'Exact evidence source for reused reads; not mathematical proof'
$old = Get-Content -Raw results/R010_MAIN/READ_LEDGER_001.json | ConvertFrom-Json
$reuse = $old.records | Where-Object {
  $_.path -like 'data/cb2d/CB2D-R001-20261016.refs/R001/*' -or
  $_.path -eq 'data/cb2d/CB2D-R001-20261016.md' -or
  $_.path -in @('input/TASK.md','input/REVIEW_AND_SOURCES.md','input/USER_INSTRUCTION.md') -or
  $_.path -in @('data/cb2d/CB2D-R001-20261016.refs/R009/REPORT.md','data/cb2d/CB2D-R001-20261016.refs/R009/REPORT_SCOPE_NOTE_001.md','data/cb2d/CB2D-R001-20261016.refs/R009/PROOF_INVENTORY.md','data/cb2d/CB2D-R001-20261016.refs/R009/REVIEW_SCOPE.md')
}
foreach($r in $reuse) {
  $actual=Hash $r.path
  if($actual -ne $r.sha256) { throw ('Prior reference changed: '+$r.path) }
  $records.Add([ordered]@{path=$r.path;sha256=$actual;bytes=(Get-Item -LiteralPath $r.path).Length;scope=('REUSED_PRIOR_'+$r.scope);reading_range=$r.reading_range;dependency_use=$r.dependency_use;evidence_ledger='results/R010_MAIN/READ_LEDGER_001.json';new_full_read_claimed=$false})
}
$manifestChecks=@()
foreach($role in @('A','B','C')) {
  $base='input/inbox/'+$role+'_001/'
  $m=Get-Content -Raw ($base+'FROZEN_MANIFEST.json') | ConvertFrom-Json
  foreach($f in $m.files) {
    $p=$base+$f.path; $h=Hash $p; $bytes=(Get-Item -LiteralPath $p).Length
    if($h -ne $f.sha256 -or $bytes -ne $f.bytes) { throw ('Frozen mismatch: '+$p) }
    $manifestChecks += [ordered]@{path=$p;sha256=$h;bytes=$bytes;match=$true}
  }
}
$oldChecks=@()
foreach($line in (Get-Content results/R010_MAIN/CHECKSUMS.sha256)) {
  if($line -match '^([0-9a-f]{64})\s+(.+)$') {
    $expected=$Matches[1]; $name=$Matches[2]; $actual=Hash (Join-Path $outDir $name)
    if($expected -ne $actual) { throw ('001 changed: '+$name) }
    $oldChecks += [ordered]@{path=$name;sha256=$actual;unchanged=$true}
  }
}
$ledger=[ordered]@{
  round='CB2D-R010';stage='MAIN002';created_utc=$now;main_run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation='CB2D-R010-20261019T074408Z-a723e674';cwd=$workspace
  note='Visible full reads, exact prior-read reuse, metadata selection and hashing are different. No fabricated earlier reading or review. Aggregate ledger truncation repaired by separate B/C full reads.'
  records=$records;frozen_manifest_checks=$manifestChecks;immutable_001_checks=$oldChecks
  new_external_theorems=@();native_memory_success_claimed=$false;memory_or_search_retry=$false
  review_boundary='A section 9 author candidate only; R1 report absent from observed inbox. No full branch candidate or whole verification.'
  unreconstructed_history='R005 C nineteen antecedents not reread or promoted; old R008/R009 audit scopes retained only. Old source acquisitions not proof reads.'
}
Write-New 'READ_LEDGER_002.json' (($ledger|ConvertTo-Json -Depth 12)+"`n")
$proofPath=Join-Path $outDir 'PERSONAL_CONFLUENCE_002.md'
$state=[ordered]@{
  round='CB2D-R010';stage='MAIN002';created_utc=$now;verdict='CHECKPOINT';RH_MODE='RETHLAS_ONLY'
  main_run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation='CB2D-R010-20261019T074408Z-a723e674'
  T0='2026-10-19T07:44:08Z';HARD_END='2026-10-19T13:44:08Z';requested_model='gpt-6-astra';requested_effort='ultra';backend_weights='UNKNOWN'
  model_evidence='Current user authorization and supplied binding. No independent server-weight attestation and no new model/tool launch.'
  proof=[ordered]@{path='PERSONAL_CONFLUENCE_002.md';sha256=(Hash $proofPath);status='AUTHOR_RESEARCH';independent_review=$false}
  completed=@('Full A/B/C001 confluence and exact phase-tensor deduplication','Actual-source jet reconstruction and empty hidden support near exposed vertices','Different full-cell amplitude positivity attack, complete zero-set measure, both walls and plane-wave substitution','Exact nonphysical square challenge of positivity-to-no-radiation implication')
  grades=[ordered]@{T=0;new_main_S=0;I=0;D='Two completed main interfaces/attacks';shared_A_S_candidate=1;shared_A_review='PENDING';new_independently_accepted_classes=0}
  targets=[ordered]@{M='UNPROVED';N2='UNPROVED';X2='UNPROVED';CB2D='UNPROVED'}
  strongest_new_main_relation='eta=L(|U_j|1_V)>=0; eta=|g|ds+nu_V, nu_V(V)>0; integral bar(W_l)deta=integral_(Gamma_l intersect V)bar(q_l)|U_j|ds'
  failures=@('Finite exposed right-angle jets do not determine hidden cross-source reaction; its support is absent near exposed vertices','A nonzero positive measure can have zero oscillatory original-plane moments; full envelope substitution gives zero identically and leaves other-wall residual')
  first_open_arrow='Original unit plane and both complete actual source/wall realizations exclude every remaining nonzero full X2 cell system satisfying the paid jet and cross-source residuals.'
  next_decision='Continue R010 actual-field continuation confluence; inspect exact B002/C002 new physical domain/source input when frozen, do not repeat failed positivity/phase/involution closures.'
  prior_scopes_preserved=@('R005 C same-source/S/original-mu conditional positive mixed witness only','R008 finite-base bound not properness or ordinary-mu nullity','Whole-open P_hist not measurable zero-set continuation','R009 two finite audits not whole-chain double acceptance')
  operations=[ordered]@{no_models=$true;no_agents=$true;no_verifier=$true;no_goal=$true;no_git=$true;no_service_change=$true;no_memory_search_retry=$true;no_direct_memory_write=$true;no_outside_cwd_reads=$true;only_new_002_files=$true}
  round_stopped=$false;goal_pause_claimed=$false;publication_claimed=$false;whole_blueprint_exists=$false
  REThLAS_verified=$false;HORIZON_LEAN_VERIFIED=$false
}
Write-New 'STATE_DELTA_002.json' (($state|ConvertTo-Json -Depth 10)+"`n")
$names=@('PERSONAL_CONFLUENCE_002.md','KEY_FORMULA_002.md','RESULT_002.md','DEPENDENCIES_002.md','DEPENDENCY_GRAPH_002.mmd','READ_LEDGER_002.json','STATE_DELTA_002.json','finalize_packet_002.ps1')
$lines=foreach($name in $names) { (Hash (Join-Path $outDir $name))+'  '+$name }
Write-New 'CHECKSUMS_002.sha256' (($lines -join "`n")+"`n")
[ordered]@{created_utc=$now;read_records=$records.Count;frozen_checks=$manifestChecks.Count;unchanged_001=$oldChecks.Count;checksums=$names.Count;proof_sha256=(Hash $proofPath);result='Written with CreateNew; no overwrite'} | ConvertTo-Json
