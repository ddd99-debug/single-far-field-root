# W8 author file/source/arithmetic checks. No network, models or PDE solver.
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../../..')).Path
$out = Join-Path $root 'results/W8'
$src = Join-Path $root 'input/sources'
if (-not (Test-Path -LiteralPath (Join-Path $root 'data/W8.md'))) { throw 'Workspace mismatch' }
function Hash-File([string]$path) { (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() }
function Write-Json([string]$path, $object) { $object | ConvertTo-Json -Depth 100 | Set-Content -LiteralPath $path -Encoding utf8 }
$index = Get-Content -LiteralPath (Join-Path $src 'BOUND_SOURCE_INDEX.json') -Raw | ConvertFrom-Json
$coverage = Get-Content -LiteralPath (Join-Path $out 'SOURCE_COVERAGE.json') -Raw | ConvertFrom-Json
$entries = @()
foreach ($item in $index) {
  $name = $item.local_alias
  $path = Join-Path $src $name
  $count = @(Get-Content -LiteralPath $path).Count
  $declared = $coverage.$name
  $ranges = @()
  if ($declared -is [string] -and $declared -eq 'all') { $ranges += ,@(1,$count) }
  else { foreach ($declaredRange in $declared) { $ranges += ,$declaredRange } }
  $covered = New-Object 'System.Collections.Generic.HashSet[int]'
  foreach ($range in $ranges) {
    if ($range.Count -ne 2 -or $range[0] -lt 1 -or $range[1] -gt $count) { throw "Bad coverage: $name" }
    for ($i=[int]$range[0]; $i -le [int]$range[1]; $i++) { $null = $covered.Add($i) }
  }
  $unread = @()
  $start = 0
  for ($i=1; $i -le $count+1; $i++) {
    if ($i -le $count -and -not $covered.Contains($i)) { if ($start -eq 0) { $start=$i } }
    elseif ($start -ne 0) { $unread += ,@($start,($i-1)); $start=0 }
  }
  $actual = Hash-File $path
  if ($actual -ne $item.sha256) { throw "Source mismatch: $name" }
  $status = if ($ranges.Count -gt 0) { 'DIRECT_READ_USED_ARGUMENTS' } else { 'HASH_ONLY_NOT_READ' }
  $entries += [pscustomobject]@{
    local_path="input/sources/$name"; source_commit=$item.ref; source_path=$item.path
    expected_sha256=$item.sha256; actual_sha256=$actual; hash_match=$true
    actual_bytes=(Get-Item -LiteralPath $path).Length; line_count=$count
    personal_read_status=$status; personal_read_ranges_1_based_inclusive=$ranges
    unread_ranges_1_based_inclusive=$unread; inherited_reading_claim_as_personal=$false
  }
}
$ledger = [ordered]@{
  problem_id='W8'; workspace_only=$true
  task=@{path='data/W8.md';sha256=(Hash-File (Join-Path $root 'data/W8.md'));personal_read='entire before reasoning'}
  index=@{path='input/sources/BOUND_SOURCE_INDEX.json';sha256=(Hash-File (Join-Path $src 'BOUND_SOURCE_INDEX.json'));personal_read='entire'}
  reading_method='Direct source output inspected by author; hashes independently checked. This script records declared personal coverage, not inferred reading.'
  W7_truncation_repairs=@('1026-1050','1051-1300','1491-1543')
  W7_appendices='Dependency and reference appendices read in full as their separate immutable files; W7_PROOF coverage is only new parts1-1543.'
  inherited_ledger='W7 historical reading ledgers are provenance only; no historical personal read was adopted as this author reading.'
  navigation_only='Heading searches preceded selective full argument reads. Unread ranges remain explicit.'
  local_skills_read=@('.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/direct-proving/SKILL.md','.agents/skills/construct-counterexamples/SKILL.md','.agents/skills/identify-key-failures/SKILL.md')
  global_skill='Catalogued rh-workflow lies outside workspace and was not read. Native local Rethlas memory and finite contract used.'
  external_papers_read=@(); external_search_calls=0; sources=$entries
}
Write-Json (Join-Path $out 'SOURCE_READ_LEDGER.json') $ledger
# Exact integer arithmetic at common denominators 1920,96,3840.
$entry = 768-495-60-10
$endpoint = 3+2
$slack = 203-200
if ($entry -ne 203 -or $endpoint -ne 5 -or $slack -ne 3) { throw 'Arithmetic mismatch' }
$required=@('MATHEMATICAL_STATEMENT.md','PROOF.md','ACTUAL_FORCING_AND_MATCHING.md','RANGE_AND_BUDGET.md','FIRST_UNPROVED_ARROW.md','DEPENDENCIES.md','SOURCE_READ_LEDGER.json','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','AUTHOR_PREFLIGHT.md','REVIEW/README.md')
foreach ($name in $required) {
  if (-not (Test-Path -LiteralPath (Join-Path $out $name))) { throw "Missing $name" }
}
$state = Get-Content -LiteralPath (Join-Path $out 'STATE_DELTA.json') -Raw | ConvertFrom-Json
if ($state.terminal_verdict -ne 'CHECKPOINT' -or $state.classification -ne 'D NO_NEW_CARRYING_ESTIMATE') { throw 'Status mismatch' }
$w7 = Get-Content -LiteralPath (Join-Path $src 'W7_REVIEW_RAW.json') -Raw | ConvertFrom-Json
if ($w7.structuredContent.result.verdict -ne 'wrong' -or $w7.structuredContent.result.accepted -ne $false) { throw 'Wrong W7 status' }
if (Test-Path -LiteralPath (Join-Path $out 'blueprint_verified.md')) { throw 'Unexpected verified proof' }
$raw = [ordered]@{
  script='results/W8/scripts/check_package.ps1'; utc=[DateTime]::UtcNow.ToString('o')
  scope='author source-byte, exact arithmetic and package checks only'
  exact_arithmetic=@{entry_lower='203/1920';conditional_endpoint_upper='5/96';conditional_slack='3/3840=1/1280';conditional_first_half_lower='203/3840'}
  bound_source_count=$entries.Count; all_bound_hashes_match=$true; required_files_present=$required
  W7_actual_return=@{verdict='wrong';accepted=$false}
  pde_numerics_performed=$false; independent_review_performed=$false
  prior_python_checker='exit1 without diagnostics; preserved in FAILED_CHECKER_CALL.json; not retried'
  denials=@(); result='local checks passed'
}
Write-Json (Join-Path $out 'SCRIPT_CHECK_RAW.json') $raw
$payload = @()
foreach ($file in (Get-ChildItem -LiteralPath $out -File -Recurse | Sort-Object FullName)) {
  if ($file.Name -in @('CHECKSUMS.sha256','AUTHOR_FREEZE.json')) { continue }
  $rel = $file.FullName.Substring($root.Length+1).Replace('\','/')
  $payload += [pscustomobject]@{path=$rel;bytes=$file.Length;sha256=(Hash-File $file.FullName)}
}
$freeze = [ordered]@{
  problem_id='W8';role='sole_author';classification='D NO_NEW_CARRYING_ESTIMATE'
  terminal_verdict='CHECKPOINT';accepted=$false;review_status='root owns sole full review; none called'
  utc=$raw.utc;task_sha256=(Hash-File (Join-Path $root 'data/W8.md'))
  source_index_sha256=(Hash-File (Join-Path $src 'BOUND_SOURCE_INDEX.json'))
  payload_files=$payload;scope='completed finite author packet, not independent acceptance or publication'
  owned_background_research_jobs_started=0
}
Write-Json (Join-Path $out 'AUTHOR_FREEZE.json') $freeze
$manifest = @()
$all = @(Get-ChildItem -LiteralPath $out -File -Recurse)
$mem = Join-Path $root 'memory/W8'
if (Test-Path -LiteralPath $mem) { $all += @(Get-ChildItem -LiteralPath $mem -File -Recurse) }
foreach ($file in ($all | Sort-Object FullName)) {
  if ($file.Name -eq 'CHECKSUMS.sha256') { continue }
  $rel=$file.FullName.Substring($root.Length+1).Replace('\','/')
  $manifest += "$(Hash-File $file.FullName)  $rel"
}
$manifest | Set-Content -LiteralPath (Join-Path $out 'CHECKSUMS.sha256') -Encoding utf8
[pscustomobject]@{status='local checks passed';source_hashes=$entries.Count;manifest_entries=$manifest.Count;response_certified=$false} | ConvertTo-Json

