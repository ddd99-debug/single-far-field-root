$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
$base = Join-Path $root 'results/R008_R2'
$utf8 = New-Object System.Text.UTF8Encoding($false)
function New-AuditText([string]$name,[string]$content) {
  $path = Join-Path $base $name
  $stream = [IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
  try { $bytes=$utf8.GetBytes($content); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
function Hash([string]$path) { (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() }
$target='input/frozen_MAIN001/PERSONAL_DERIVATION_001_v2.md'
$expected='65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe'
if ((Hash (Join-Path $root $target)) -ne $expected) { throw 'Frozen target changed' }
foreach($name in @('FIRST_REPORT_001.md','REVIEW_SCOPE_001.md','BINDING_001.json','READ_LEDGER_001.json')) {
  if(Test-Path -LiteralPath (Join-Path $base $name)) { throw "No-overwrite: $name already exists" }
}
$events = @(Get-Content -LiteralPath (Join-Path $base 'READ_EVENTS_001.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
$sources = foreach($group in ($events | Group-Object path | Sort-Object Name)) {
  $first=$group.Group[0]
  $ranges=@($group.Group | ForEach-Object { [ordered]@{from=$_.from;to=$_.to;at_utc=$_.at_utc} })
  $seen=New-Object 'System.Collections.Generic.HashSet[int]'
  foreach($e in $group.Group) { for($i=[int]$e.from;$i -le [int]$e.to;$i++) { [void]$seen.Add($i) } }
  $actual=Hash (Join-Path $root $group.Name)
  if($actual -ne $first.sha256 -or $seen.Count -ne $first.total_lines) { throw "Read coverage/hash failed: $($group.Name)" }
  $usage=switch -Regex ($group.Name) {
    'GLOBAL_PRODUCT_SOURCE' {'Original complete source, kernels, logarithms, signs and growth'; break}
    'GLOBAL_LOG_LIFT' {'Actual component normalization and canonical R preserving both phase zeros';break}
    'ANGULAR_ARRIVALS' {'Original universal disk, angular arrivals, three bounded coordinates and reflection';break}
    'M_MIXED_COLLAR' {'Actual regular collar, original component and fixed arrival layer';break}
    'B002_SOURCE_REGULARITY' {'Entire bearing source-history continuation independently reconstructed';break}
    'A001_FULL' {'Both phase Goursat/Volterra continuation and actual two-arm transport';break}
    'A002_FULL' {'Supplied final version only; early d72 version not supplied; no later repair substituted';break}
    'CHARACTERISTIC_BOUNDARY' {'Original complete cut/reference source jumps and endpoints';break}
    'INTERFACE_CHECK' {'Physical outer analytic germ, constants, complete resonance kernel';break}
    'DIAGONAL_CORNER' {'One-sided source regularity only; no corner exclusion imported';break}
    'ROOT_FULL_SOURCE' {'Original radiation constants and equal-two-wall residual limit';break}
    'R1_B_CONTINUATION' {'Explicitly permitted R007 historical R1 report/scope; not other R008 reviewer';break}
    'corner_scope' {'R005 C historical scope only; C positive Mixed mass and 19 prerequisites not used';break}
    'MAIN_005' {'Required R007 historical context only; singular jet claims not newly audited';break}
    'R007/' {'Required R007 final history and dependency boundaries';break}
    'PERSONAL_DERIVATION_001_v2' {'Exact frozen author target; entire asserted mathematics and unproved interface';break}
    'frozen_MAIN001/' {'Author packet status, revision, reading/provenance, manifests and dependencies';break}
    'ENVIRONMENT' {'Provided environment observation only; no service contact/retry';break}
    'skills/' {'Local process guidance; explicit user restrictions override search/service suggestions';break}
    'AGENTS' {'Workspace contract; explicit current user audit scope overrides generic full-proof workflow';break}
    'CB2D-R001-20261016.md' {'Original problem and immutable hypotheses/quantifiers';break}
    default {'Task, activation and unchanged fixed clock binding'}
  }
  [ordered]@{path=$group.Name;sha256=$actual;bytes=$first.bytes;total_lines=$first.total_lines;actual_displayed_ranges=$ranges;union_full_read=$true;coverage_lines=$seen.Count;source_unchanged=$true;use=$usage}
}
$ledger=[ordered]@{
 role='R2';RH_MODE='AUDIT_RH';evidence_level='AUDIT_FINDING_ONLY'
 generated_utc=[DateTime]::UtcNow.ToString('o')
 target_sha256=$expected
 scope='Only supplied cwd inputs and permitted R007 history; no new R008 author memory or other R008 reviewer'
 full_read_count=$sources.Count
 sources=@($sources)
 additional_byte_operations=@(
  'All 11 FROZEN_MANIFEST entries checked for bytes and SHA256; see INPUT_INTEGRITY_001.json',
  'v1 body inspected only via exact v1/v2 diff; full diff read; not counted as fully read v1 source',
  'Historical MANIFEST_001.json is literal null, inspected as packet metadata',
  'rg listings and filename/hash searches are not represented as full reads',
  'Native memory init/search/append/update responses saved separately; query limited to supplied R007 failed_paths'
 )
 excluded_or_unavailable=@(
  'Other R008 reviewer context and output; no contact',
  'New R008 author memory; not read',
  'Early A002 d72 version cited historically; not supplied',
  'External C138/C139/Huang texts and diagnostic arXiv paper; not supplied or searched',
  'R005 C positive-mass proof and its 19 prerequisites; not needed by conditional lower bound'
 )
 provenance_notes='PROVENANCE_NOTES_001.json'
 initial_truncation='Initial combined truncated display excluded; full ranges here were subsequently displayed untruncated'
}
New-AuditText 'READ_LEDGER_001.json' ($ledger | ConvertTo-Json -Depth 15)
New-AuditText 'FIRST_REPORT_001.md' ([IO.File]::ReadAllText((Join-Path $base 'REPORT_READY_001.md')))
New-AuditText 'REVIEW_SCOPE_001.md' ([IO.File]::ReadAllText((Join-Path $base 'SCOPE_READY_001.md')))
$binding=[ordered]@{
 report_id='R008_R2_FIRST_REPORT_001';role='R2';RH_MODE='AUDIT_RH'
 evidence_level='AUDIT_FINDING_ONLY';terminal_verdict='CHECKPOINT'
 frozen_utc=[DateTime]::UtcNow.ToString('o')
 no_overwrite_mechanism='FileMode.CreateNew plus read-only file attributes; subsequent addenda must be distinct files'
 requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_identity='UNKNOWN'
 problem_id='cb2d/CB2D-R001-20261016'
 problem_sha256=Hash (Join-Path $root 'data/cb2d/CB2D-R001-20261016.md')
 RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
 activation_id='CB2D-R008-20261019T012024Z-5719b519'
 T0_utc='2026-10-19T01:20:24.343136Z';HARD_END_utc='2026-10-19T07:20:24.343136Z'
 next_task_sha256=Hash (Join-Path $root 'input/NEXT_TASK.md')
 project_binding_sha256=Hash (Join-Path $root 'input/PROJECT_BINDING.json')
 run_clock_sha256=Hash (Join-Path $root 'input/RUN_CLOCK.json')
 frozen_target=$target;frozen_target_sha256=$expected
 first_report_sha256=Hash (Join-Path $base 'FIRST_REPORT_001.md')
 review_scope_sha256=Hash (Join-Path $base 'REVIEW_SCOPE_001.md')
 read_ledger_sha256=Hash (Join-Path $base 'READ_LEDGER_001.json')
 author_participation=$false;other_R008_reviewer_read_or_contacted=$false
 new_R008_author_memory_read=$false;historical_R007_R1_read=$true
 external_verifier_called=$false;external_correct_claimed=$false;lean_performed=$false
 subagents_or_added_models=$false;git_or_goal_called=$false
 conditional_lower_bound='Complete chain reconstructed; no unsupported implication found within explicit actual regular Delta-nonzero collar assumptions'
 first_broken_line=$null
 first_open_arrow='Original fixed unit plane and both complete actual sources exclude an actual mixed-collar witness on the same original S and mu'
 M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';original_problem='UNPROVED'
 return_route='Fixed-endpoint history identity only; actual return trajectory not proved'
 accepted_reviewer_repairs=@()
 round_closed=$false
}
New-AuditText 'BINDING_001.json' ($binding | ConvertTo-Json -Depth 10)
foreach($name in @('FIRST_REPORT_001.md','REVIEW_SCOPE_001.md','BINDING_001.json','READ_LEDGER_001.json')) {
  $item=Get-Item -LiteralPath (Join-Path $base $name)
  $item.IsReadOnly=$true
}
[ordered]@{frozen_utc=$binding.frozen_utc;report_sha256=$binding.first_report_sha256;scope_sha256=$binding.review_scope_sha256;binding_sha256=Hash (Join-Path $base 'BINDING_001.json');read_count=$sources.Count;target_unchanged=$true} | ConvertTo-Json
