$ErrorActionPreference = 'Stop'
$r2Workspace = (Get-Location).Path
$r2Out = Join-Path $r2Workspace 'results/c018_topology/T038/reviewers/R2/scope_repair001'
$r2Packet = Join-Path $r2Workspace 'results/c018_topology/T038/review_packet002'
$r2Prior = Join-Path $r2Workspace 'results/c018_topology/T038/reviewers/R2'
$r2ExpectedOut = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation\results\c018_topology\T038\reviewers\R2\scope_repair001'
if ([IO.Path]::GetFullPath($r2Out) -ne $r2ExpectedOut) { throw 'Unexpected review output path' }
function Hash-R2($p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
function Save-R2Json($name, $object) {
  $object | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath (Join-Path $r2Out $name) -Encoding utf8
}
$r2Inventory = @(Get-Content -LiteralPath (Join-Path $r2Out 'INPUT_HASHES.json') -Raw | ConvertFrom-Json)
$r2Equal = @(Get-Content -LiteralPath (Join-Path $r2Out 'PRIOR_BYTE_EQUALITY.json') -Raw | ConvertFrom-Json)
$r2PriorRead = @(Get-Content -LiteralPath (Join-Path $r2Prior 'READ_SCOPE.json') -Raw | ConvertFrom-Json)
$r2UserExpected = @{
 'CHECKSUMS.sha256'='3acf32deeded4e531084e61ef256c47343a0078fe1cdcc9b3f7e9caa103442b1'
 'STATEMENT.md'='ed80084818cde5ce0ae68874a3c72cf4f8d8a60196d4a3c4d8891ab20bc26e6b'
 'PROOF.md'='68fa453773d7a9af0af20bfcbeee56f91ef87d78a99f8012fa4b7aa315549bdc'
 'OLD_FAMILY_IDENTIFICATION.json'='fa41eef7ca212abae055f0dc35e3eceeb670cf90c7bdb31c6302bd10e1eb1acd'
}
foreach ($r2Key in $r2UserExpected.Keys) {
  if ((Hash-R2 (Join-Path $r2Packet $r2Key)) -ne $r2UserExpected[$r2Key]) { throw "User hash mismatch: $r2Key" }
}
foreach ($r2Entry in $r2Inventory) {
  if ((Hash-R2 (Join-Path $r2Packet $r2Entry.path)) -ne $r2Entry.sha256) { throw "Input changed: $($r2Entry.path)" }
}
$r2ManifestCount=0
foreach ($r2Line in Get-Content -LiteralPath (Join-Path $r2Packet 'CHECKSUMS.sha256')) {
  if ($r2Line -notmatch '^([0-9a-fA-F]{64})\s+(.+)$') { throw 'Malformed input manifest' }
  $r2Expected=$Matches[1].ToLowerInvariant()
  $r2Name=$Matches[2].TrimStart('*')
  if ((Hash-R2 (Join-Path $r2Packet $r2Name)) -ne $r2Expected) { throw "Manifest mismatch: $r2Name" }
  $r2ManifestCount++
}
$r2OldPreserved=0
foreach ($r2Line in Get-Content -LiteralPath (Join-Path $r2Prior 'CHECKSUMS.sha256')) {
  if ($r2Line -notmatch '^([0-9a-fA-F]{64})\s+(.+)$') { throw 'Malformed prior manifest' }
  $r2Expected=$Matches[1].ToLowerInvariant()
  $r2Name=$Matches[2].TrimStart('*')
  if ((Hash-R2 (Join-Path $r2Prior $r2Name)) -ne $r2Expected) { throw "Original R2 changed: $r2Name" }
  $r2OldPreserved++
}
$r2Reread=@(
 'packet001/modules/A003_RIGOROUS_LINEAR_ALL_ROOT.md',
 'packet001/modules/B002_COMPLETE_QUADRATIC_K.md',
 'packet001/modules/C001_FIXED_OUTPUT_GREEN_GAIN.md',
 'packet001/modules/C002_COMPLETE_CUBIC_QUARTIC_GAIN.md',
 'packet001/OLD_THRESHOLD_BINDING_PROOF.md',
 'packet001/MODULE_DICTIONARY_001.md',
 'packet001/old/P2_COMPLETE_WALL.md',
 'packet001/old/P3_UNIFORM_ASYMPTOTIC.md',
 'packet001/old/P4_HANKEL_AND_OUTGOING.md',
 'packet001/old/PROOF.md',
 'packet001/old/PULLBACK_MASS_001.md',
 'packet001/priors/A008_NEXT_OUTPUT_TEST_AND_CORRECTIONS.md'
)
$r2Read=[Collections.Generic.List[object]]::new()
foreach ($r2Entry in $r2Inventory) {
  $r2Mode='FRESH_FULL'
  $r2PriorHash=$null
  $r2PriorRange=$null
  $r2Application='Full new packet evidence; author labels are not premises.'
  if ($r2Entry.path.StartsWith('packet001/')) {
    $r2Compare=@($r2Equal | Where-Object path -eq $r2Entry.path)
    if ($r2Compare.Count -ne 1 -or -not $r2Compare[0].equal -or $r2Compare[0].sha256 -ne $r2Entry.sha256) { throw 'Prior byte coverage mismatch' }
    $r2PriorHash=$r2Compare[0].prior_sha256
    $r2PriorRange=$r2Compare[0].prior_full_lines
    $r2Mode= if ($r2Reread -contains $r2Entry.path) {'REREAD_FULL'} else {'PRIOR_FULL_EXACT_BYTE_REUSE'}
    $r2Application='Uniform mathematical formulas rechecked at old a; replacement-family instantiation and pi-strong payments are not imported.'
    if ($r2Entry.path -match 'FAMILY_FREEZE|CLAIM_DIFFERENCE|/STATEMENT|packet001/PROOF') {
      $r2Application='Compared scope/provenance only where it identifies n_new; not the target definition for packet002.'
    }
    if ($r2Entry.path -match 'priors/A008') { $r2Application='Compared-prior mathematics: upper bound only, no separating sign; fixed-family delta inspected.' }
    if ($r2Entry.path -match 'SOURCE_BINDING|CHECKSUMS|exact_checks') { $r2Application='Exact identity/provenance/computation evidence only; no author return or prior verdict replaces reconstruction.' }
    if ($r2Entry.path -eq 'packet001/old/STATEMENT.md') { $r2Application='Old integrated Pi1 theorem scope; concrete instance supplied separately by old author A Lemma4.' }
  }
  $r2Read.Add([ordered]@{
    path='results/c018_topology/T038/review_packet002/'+$r2Entry.path
    sha256=$r2Entry.sha256; bytes=$r2Entry.bytes
    coverage='FULL'; line_start=1; line_end=$r2Entry.lines; partial_ranges=@()
    read_mode=$r2Mode; semantic_full_coverage=$true
    prior_sha256=$r2PriorHash; prior_full_lines=$r2PriorRange; applicability=$r2Application
  })
}
foreach ($r2Authority in @('data/c018_topology/T038.md','data/c018_topology/T038.refs/USER_TASK.md')) {
  $r2Previous=@($r2PriorRead | Where-Object path -eq $r2Authority)
  if ($r2Previous.Count -ne 1) { throw 'Missing prior authority coverage' }
  $r2CurrentHash=Hash-R2 (Join-Path $r2Workspace $r2Authority)
  if ($r2CurrentHash -ne $r2Previous[0].sha256) { throw 'Authority changed; full reread required' }
  $r2Read.Add([ordered]@{
    path=$r2Authority; sha256=$r2CurrentHash; bytes=$r2Previous[0].bytes
    coverage='FULL'; line_start=1; line_end=$r2Previous[0].line_end; partial_ranges=@()
    read_mode='PRIOR_FULL_EXACT_BYTE_REUSE'; semantic_full_coverage=$true
    prior_sha256=$r2Previous[0].sha256
    prior_full_lines=('1-'+$r2Previous[0].line_end)
    applicability='Task authority; latest direct user scope-repair instruction controls the old-instance target.'
  })
}
foreach ($r2Own in @('independent_exact_checks.py','independent_exact_checks.log')) {
  $r2OwnPath=Join-Path $r2Prior $r2Own
  $r2Read.Add([ordered]@{
    path='results/c018_topology/T038/reviewers/R2/'+$r2Own
    sha256=(Hash-R2 $r2OwnPath); bytes=(Get-Item -LiteralPath $r2OwnPath).Length
    coverage='FULL'; line_start=1; line_end=@(Get-Content -LiteralPath $r2OwnPath).Count; partial_ranges=@()
    read_mode='REREAD_FULL'; semantic_full_coverage=$true
    applicability='Own exact algebra and disk checks only. Prior pi-dependent closing inequalities excluded. Prior verdict not a premise.'
  })
}
Save-R2Json 'READ_SCOPE.json' @($r2Read)
$r2Md=[Collections.Generic.List[string]]::new()
$r2Md.Add('# R2 scope repair full read record')
$r2Md.Add('')
$r2Md.Add('FULL means semantic full coverage, including exact-byte prior full reads where expressly labeled. Hash-only inspection is not called a new full read. No mathematical content remains PARTIAL. New packet: 16 fresh full files; packet001: 12 full rereads and 21 exact-byte prior full reuses. Two task-authority files also match their prior full reads. Two own algebra source/log files were fully reread.')
$r2Md.Add('')
$r2Md.Add('The one display-clipped hash table was repaired by a full JSON hash read. No source text was left truncated. Current source-map targets outside the packet were not opened. Own previous inventory/read/checksum JSON files were accessed only for integrity bookkeeping; they supply no verdict.')
$r2Md.Add('')
$r2Md.Add('| Path | SHA256 | Full lines | Mode |')
$r2Md.Add('|---|---|---|---|')
foreach ($r2Record in $r2Read) {
  $r2Md.Add('| '+$r2Record.path+' | '+$r2Record.sha256+' | 1-'+$r2Record.line_end+' | '+$r2Record.read_mode+' |')
}
$r2Md.Add('')
$r2Md.Add('Per-file applicability is preserved in READ_SCOPE.json. The old radius is bound by old_instance_source/authors/A/PROOF.md Lemma4. Original packet001 family claims and stronger pi-divided numerical payments are not retained for this repaired target.')
$r2Md | Set-Content -LiteralPath (Join-Path $r2Out 'READ_SCOPE.md') -Encoding utf8
$r2Check=Get-Content -LiteralPath (Join-Path $r2Out 'exact_old_radius_checks.log') -Raw | ConvertFrom-Json
if (-not $r2Check.all_passed -or $r2Check.count -ne 29) { throw 'Independent exact checks incomplete' }
if ((Get-Content -LiteralPath (Join-Path $r2Out 'exact_old_radius_checks.exit.txt') -Raw).Trim() -ne '0') { throw 'Nonzero check exit' }
$r2State=[ordered]@{
  role='R2'; review='scope_repair001'; RH_MODE='RETHLAS_ONLY'; terminal_verdict='PROVED'
  theorem_scope='Exactly packet002: original old instance, nonempty Z1, Re H2 <= -50/a^3 on every Z1 point, preserved geometry.'
  first_unsupported_arrow='NONE'; declared_theorem_supported=$true
  input_binding_correction='Substantive old/new integer mismatch corrected by applying formulas to preserved old integer.'
  new_matched_physical_states=0; new_geometry_selections=0; Pi2_roots_produced=0
  prior_A008_delta='Uniform strict sign and positive lower bound replace only an upper bound.'
  packet001_to_packet002_delta='Old-family scope repair and weakened finite payments; no new mechanism.'
  general_CB_SC='UNRESOLVED'; canonical_state_modified=$false
  AUTHOR_repair_supplied_by_R2=$false; peer_discussion_before_binding=$false
  requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; actual_backend='UNKNOWN'
  memory='NOT_INITIALIZED'; search='NOT_SUBMITTED'; verifier='NOT_SUBMITTED'
  pending_count=0
}
Save-R2Json 'STATE_DELTA.json' $r2State
$r2Artifacts=@()
foreach ($r2File in @('REPORT.md','READ_SCOPE.md','READ_SCOPE.json','EXPOSURE.md','EXECUTION_RECORD.md','exact_old_radius_checks.py','exact_old_radius_checks.log','exact_old_radius_checks.exit.txt','INPUT_HASHES.json','PRIOR_BYTE_EQUALITY.json','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd')) {
  $r2Artifacts += [ordered]@{path=$r2File;sha256=(Hash-R2 (Join-Path $r2Out $r2File))}
}
$r2Binding=[ordered]@{
  binding_kind='R2 independent packet002 scope repair'
  frozen_utc=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ')
  report_sha256=(Hash-R2 (Join-Path $r2Out 'REPORT.md'))
  packet_root='results/c018_topology/T038/review_packet002'
  user_supplied_hashes=$r2UserExpected; all_user_hashes_match=$true
  manifest_entries_validated=$r2ManifestCount; full_packet_inventory=$r2Inventory
  prior_packet001_files_exact_equal=$r2Equal.Count; prior_initial_R2_files_unchanged=$r2OldPreserved
  initial_R2_binding_sha256=(Hash-R2 (Join-Path $r2Prior 'INITIAL_BINDING.json'))
  prior_full_read_ledger_sha256=(Hash-R2 (Join-Path $r2Prior 'READ_SCOPE.json'))
  own_prior_algebra_source_sha256=(Hash-R2 (Join-Path $r2Prior 'independent_exact_checks.py'))
  own_prior_algebra_return_sha256=(Hash-R2 (Join-Path $r2Prior 'independent_exact_checks.log'))
  prior_verdict_is_premise=$false; new_check_count=29; new_checks_all_passed=$true
  artifacts=$r2Artifacts
  peer_or_ROOT_opinion_read=$false; stage_RESULT_DECISION_read=$false
  peer_discussion_before_freeze=$false; AUTHOR_repair_supplied=$false
  pending_count=0; terminal_verdict='PROVED'; first_gap='NONE'
}
Save-R2Json 'BINDING.json' $r2Binding
Save-R2Json 'COMPLETION.json' ([ordered]@{
  complete=$true; pending_count=0; owned_descendants=0; peer_messages_sent=0
  normal_return_requested=$true; self_closed=$false; original_bytes_preserved=$true
  report='REPORT.md'; binding='BINDING.json'; read_scope='READ_SCOPE.md'
  terminal_verdict='PROVED'; first_gap='NONE'
  memory='NOT_INITIALIZED'; search='NOT_SUBMITTED'; verifier='NOT_SUBMITTED'
})
$r2Validation=[ordered]@{
  all_packet_hashes_match=$true; manifest_entries=$r2ManifestCount
  packet_files=$r2Inventory.Count; exact_prior_packet_files=$r2Equal.Count
  original_R2_files_preserved=$r2OldPreserved
  packet_fresh_full=16; packet_reread_full=12; packet_prior_full_exact_reuse=21
  total_read_records=$r2Read.Count; partial_read_records=0
  exact_checks_passed=$r2Check.count; exact_checks_exit=0
  report_sha256=$r2Binding.report_sha256
  binding_sha256=(Hash-R2 (Join-Path $r2Out 'BINDING.json'))
  pending_count=0
}
Save-R2Json 'VALIDATION.json' $r2Validation
$r2OutputManifest=@(Get-ChildItem -LiteralPath $r2Out -File | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object Name | ForEach-Object { (Hash-R2 $_.FullName)+'  '+$_.Name })
$r2OutputManifest | Set-Content -LiteralPath (Join-Path $r2Out 'CHECKSUMS.sha256') -Encoding utf8
$r2Validation | ConvertTo-Json -Depth 10
