$ErrorActionPreference = 'Stop'
$workspaceRoot = [IO.Path]::GetFullPath((Get-Location).Path)
$outRel = 'results/R009_B'
$utf8NoBom = [Text.UTF8Encoding]::new($false)
function InWorkspace([string]$rel) {
  $full = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $rel))
  if (-not $full.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $rel" }
  return $full
}
function HashOf([string]$rel) { return (Get-FileHash -LiteralPath (InWorkspace $rel) -Algorithm SHA256).Hash.ToLowerInvariant() }
function ReadJson([string]$rel) { return Get-Content -Raw -LiteralPath (InWorkspace $rel) | ConvertFrom-Json }
function NewJson([string]$name, $obj) {
  if (-not $name.EndsWith('_003.json')) { throw "Wrong output suffix: $name" }
  $dest = InWorkspace "$outRel/$name"
  if (Test-Path -LiteralPath $dest) { throw "Refuse overwrite: $name" }
  [IO.File]::WriteAllText($dest, ($obj | ConvertTo-Json -Depth 40), $utf8NoBom)
}
$prior = ReadJson "$outRel/READ_LEDGER_002.json"
$entries = @()
foreach ($e in $prior.entries) {
  $actual = HashOf $e.path
  if ($actual -ne $e.sha256) { throw "Changed prior input: $($e.path)" }
  $mode = if ($e.read_mode -like '*PARTIAL*') {'PRIOR_PARTIAL_OR_INDEX_SCOPE_RETAINED'} else {'FULL_SAME_CONTEXT_REUSE_HASH_VERIFIED'}
  $entries += [ordered]@{
    path=$e.path; sha256=$actual; bytes=(Get-Item -LiteralPath (InWorkspace $e.path)).Length
    read_mode=$mode; coverage=$e.coverage; prior_read_mode=$e.read_mode
    prior_ledger="$outRel/READ_LEDGER_002.json"; same_context_hash_match=$true
    newly_read_in_003=$false; scope_not_promoted=$true
  }
}
$frozen = @()
$expected = @{}
foreach ($stage in @('A_002','MAIN_002')) {
  $man = ReadJson "input/round3/$stage/FROZEN_MANIFEST.json"
  foreach ($f in $man.files) {
    $rel = "input/round3/$stage/$($f.path)"
    $actual = HashOf $rel
    if ($actual -ne $f.sha256) { throw "Frozen mismatch: $rel" }
    $expected[$rel] = $f.sha256
    $frozen += [ordered]@{path=$rel;sha256=$actual;expected=$f.sha256;match=$true;coverage='HASH_ONLY_UNLESS_SEPARATELY_FULL_READ'}
  }
}
foreach ($f in (ReadJson 'input/round3/HISTORICAL_BINDING.json')) {
  $actual = HashOf $f.path
  if ($actual -ne $f.sha256) { throw "Historical mismatch: $($f.path)" }
  $expected[$f.path]=$f.sha256
  $frozen += [ordered]@{path=$f.path;sha256=$actual;expected=$f.sha256;match=$true;source_ref=$f.source_ref;coverage='HASH_CHECK; BODY_READING_SEPARATELY_RECORDED'}
}
$r7 = 'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen'
$expected["$r7/B_002/B002_SOURCE_REGULARITY_ATTACK.md"]='8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb'
$expected["$r7/B_002/FROZEN_MANIFEST.json"]='c372be7be314bb9e8867bf487bf215c6112b9f0535d0e1df20038514ae6e925f'
$expected["$r7/R1_B_CONTINUATION_003/FIRST_REPORT_003.md"]='5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b'
$newReads = @(
  @('input/round3/INTERFACE_CANDIDATE_003.md','Full proposal; treated as unverified suggestion, independently calculated.'),
  @('input/round3/HISTORICAL_BINDING.json','Complete metadata binding; external source paths not followed.'),
  @('input/round3/COORDINATOR_SOURCE_SCREEN_002.md','Complete comparison index, not new mathematical authority.'),
  @('input/round3/A_002/FROZEN_MANIFEST.json','Complete frozen list; source outside cwd not followed.'),
  @('input/round3/MAIN_002/FROZEN_MANIFEST.json','Complete frozen list; source outside cwd not followed.'),
  @('input/round3/A_002/PERSONAL_DERIVATION_002.md','Entire 27185-byte author proof, including Cauchy formula, correction, curvature and missing physical endpoint; no RESULT substituted.'),
  @('input/round3/MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md','Entire actual-oval single-source diagnostic; D scope and non-exclusion retained.'),
  @('input/round3/historical/MIXED_ACTION_FULL_SOURCE_001.md','Entire original-source action and endpoint cancellation; comparison, not a new exclusion.'),
  @('input/round3/historical/C_MIXED_ACTION_CHECK_004.md','Entire old author-side check; original limited authority retained.'),
  @('input/round3/historical/M_CURVED_REFLECTION_DEFECT_003.md','Entire curvature defect; not confused with nonlocal correction.'),
  @('input/round3/historical/M_FAILED_PHYSICAL_JET_TRANSFER_004.md','Entire characteristic-source-face diagnostic; no global continuation imported.'),
  @('input/round3/C_REVIEW_002/FIRST_REPORT_SCOPE_NOTE_002.md','Entire scope note only. Does not mean the whole review or new C9 proof was read or independently audited.'),
  @("$r7/B_002/B002_SOURCE_REGULARITY_ATTACK.md",'Entire 35092-byte original author body; actual nondegenerate local wall/graph/density/full-phase continuation used within scope.'),
  @("$r7/B_002/FROZEN_MANIFEST.json",'Complete metadata; only relevant copied author hash is used; no outside source read.'),
  @("$r7/R1_B_CONTINUATION_003/FIRST_REPORT_003.md",'Entire 35566-byte accurate first report; exact reviewed-object hash and AUDIT_FINDING_ONLY limits retained; antecedents not all independently reaudited.'),
  @("$r7/R1_B_CONTINUATION_003/FIRST_REPORT_FREEZE_003.json",'Complete freeze metadata; historical time not inherited; author and report hashes checked.')
)
foreach ($r in $newReads) {
  $rel=$r[0]; $actual=HashOf $rel
  if ($expected.ContainsKey($rel) -and $actual -ne $expected[$rel]) { throw "Read binding mismatch: $rel" }
  $entries += [ordered]@{
    path=$rel;sha256=$actual;bytes=(Get-Item -LiteralPath (InWorkspace $rel)).Length
    read_mode='FULL_NEW_READ_THIS_SUBROUND';coverage=$r[1];newly_read_in_003=$true
    expected_binding_sha256=$expected[$rel];scope_not_promoted=$true
  }
}
$own2 = "$outRel/PERSONAL_DERIVATION_002.md"
if ((HashOf $own2) -ne '5b7719d3ee8f3196e84d2540a1c7c45c0ab4b9eba10967322d3bac2ed4411fcd') {throw 'Own B002 changed'}
$entries += [ordered]@{path=$own2;sha256=(HashOf $own2);bytes=(Get-Item -LiteralPath (InWorkspace $own2)).Length;read_mode='FULL_SAME_CONTEXT_AUTHOR_REUSE_HASH_VERIFIED';coverage='Complete prior author derivation and proof audit in same B context; no claim of new read or independent audit.';newly_read_in_003=$false}
$freeze7=ReadJson "$r7/R1_B_CONTINUATION_003/FIRST_REPORT_FREEZE_003.json"
if ($freeze7.reviewed_object_sha256 -ne $expected["$r7/B_002/B002_SOURCE_REGULARITY_ATTACK.md"] -or $freeze7.sha256 -ne $expected["$r7/R1_B_CONTINUATION_003/FIRST_REPORT_003.md"]) {throw 'R007 first-report binding changed'}
$oldOutputChecks=@()
foreach ($manName in @('CHECKSUMS.sha256','CHECKSUMS_002.sha256')) {
  foreach ($line in (Get-Content -LiteralPath (InWorkspace "$outRel/$manName"))) {
    if ($line -match '^([0-9a-fA-F]{64})\s+(.+)$') {
      $want=$Matches[1].ToLowerInvariant();$rel="$outRel/$($Matches[2].Trim())";$actual=HashOf $rel
      if ($actual -ne $want) {throw "Old artifact modified: $rel"}
      $oldOutputChecks += [ordered]@{path=$rel;expected=$want;sha256=$actual;unchanged=$true}
    }
  }
}
$raw=ReadJson "$outRel/INTERFACE_ALGEBRA_RAW_003.json"
if (-not $raw.all_passed -or @($raw.checks).Count -ne 7) {throw 'Algebra check failure'}
$paper=Get-Content -Raw -LiteralPath (InWorkspace "$outRel/PERSONAL_DERIVATION_003.md")
$badCount=[regex]::Matches($paper,'[\x00-\x08\x0B\x0C\x0E-\x1F]').Count
if ($badCount -ne 0) {throw 'Invalid paper control characters'}
$now=[DateTimeOffset]::UtcNow.ToString('o')
$ledger=[ordered]@{
  recorded_utc=$now;round='R009';subround=3;role='B';problem_id='cb2d/CB2D-R001-20261016'
  activation_id='CB2D-R009-20261019T044601Z-54288054';RH_MODE='RETHLAS_ONLY'
  T0='2026-10-19T04:46:01.745453+00:00';HARD_END='2026-10-19T10:46:01.745453+00:00'
  workspace_boundary=$workspaceRoot
  prior_ledger_sha256=(HashOf "$outRel/READ_LEDGER_002.json")
  old_input_count=@($prior.entries).Count;old_input_mismatches=@()
  full_new_read_count=$newReads.Count;old_all_rounds_reread=$false
  hashing_is_not_reading_or_math_acceptance=$true
  frozen_files_checked=$frozen.Count;frozen_checks=$frozen
  old_output_count=$oldOutputChecks.Count;old_output_checks=$oldOutputChecks
  entries=$entries
  memory_actions_this_subround=0;native_memory_saved=$false
  prior_metadata_display_note='READ_LEDGER_002 was machine parsed; a combined redisplay was truncated and is not counted as a new full read.'
  not_imported=@('R005 C nineteen antecedents not newly audited','R008 whole-OPEN P-zero author/R2 not used','C_REVIEW C9 not independently audited','No external theorem from new web or service search','No claim all referenced historical dependencies were newly read')
}
NewJson 'READ_LEDGER_003.json' $ledger
$qa=[ordered]@{
  recorded_utc=$now;verdict='CHECKPOINT';grade='D';kind='ARTIFACT_AND_AUTHOR_ALGEBRA_QA_ONLY'
  prior_inputs_hash_verified=@($prior.entries).Count;prior_inputs_mismatched=0
  round3_frozen_and_historical_hash_verified=$frozen.Count;frozen_mismatches=0
  R007_relevant_author_and_first_report_binding_verified=$true
  old_output_entries_verified_unchanged=$oldOutputChecks.Count
  new_full_read_entries=$newReads.Count;total_ledger_entries=$entries.Count
  exact_algebra_checks=@($raw.checks).Count;all_algebra_passed=$raw.all_passed
  bad_control_characters=$badCount
  native_memory_saved=$false;independent_audit=$false;formal_or_service_certificate=$false
  no_001_002_writes=$true;only_new_003_outputs=$true;whole_round_finished=$false
}
NewJson 'ARTIFACT_QA_003.json' $qa
$files=@('WORKING_INTERFACE_003.md','PERSONAL_DERIVATION_003.md','RESULT_003.md','STATE_DELTA_003.json','DEPENDENCY_GRAPH_003.mmd','AUTHOR_SELF_CHECK_003.md','check_interface_003.js','INTERFACE_ALGEBRA_RAW_003.json','READ_LEDGER_003.json','ARTIFACT_QA_003.json','finalize_interface_003.ps1')
$manifest=InWorkspace "$outRel/CHECKSUMS_003.sha256"
if (Test-Path -LiteralPath $manifest) {throw 'Refuse checksum overwrite'}
$lines=@($files | Sort-Object | ForEach-Object { "$(HashOf "$outRel/$_")  $_" })
[IO.File]::WriteAllText($manifest,($lines -join [Environment]::NewLine)+[Environment]::NewLine,$utf8NoBom)
$qa | ConvertTo-Json -Depth 5
