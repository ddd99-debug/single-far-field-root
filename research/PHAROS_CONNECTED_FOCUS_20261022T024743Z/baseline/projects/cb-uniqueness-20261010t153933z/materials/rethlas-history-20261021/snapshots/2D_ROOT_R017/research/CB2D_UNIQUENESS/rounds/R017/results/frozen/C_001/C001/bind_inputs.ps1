$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$resultRoot = Join-Path $taskRoot 'results/cb2d/CB2D-R001-20261016/C001'
$readPaths = @(
 'AGENTS.md', 'data/cb2d/CB2D-R001-20261016.md',
 'input/USER_REQUEST.md', 'input/TASK.md', 'input/MATH_TARGETS.md',
 'input/SOURCE_MAP.json', 'input/MANIFEST.json', 'input/PROJECT_BINDING.json',
 'input/RUN_CLOCK.json', 'input/EXACT_INPUTS.json',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 '.agents/skills/construct-counterexamples/SKILL.md',
 '.agents/skills/search-math-results/SKILL.md'
)
$refIds = @('R016_REPORT','R016_PROOF_INVENTORY','R016_REVIEW_SCOPE','R016_C001','R016_MAIN003','R015_MAIN004','R001_FULL_SOURCE','R001_ERRATA')
foreach ($refId in $refIds) { $readPaths += "data/cb2d/CB2D-R001-20261016.refs/$refId.md" }
$exact = Get-Content -LiteralPath (Join-Path $taskRoot 'input/EXACT_INPUTS.json') -Raw | ConvertFrom-Json
$inputManifest = Get-Content -LiteralPath (Join-Path $taskRoot 'input/MANIFEST.json') -Raw | ConvertFrom-Json
$binding = Get-Content -LiteralPath (Join-Path $taskRoot 'input/PROJECT_BINDING.json') -Raw | ConvertFrom-Json
$entries = @()
foreach ($rel in $readPaths) {
 $full = Join-Path $taskRoot $rel
 $item = Get-Item -LiteralPath $full
 $hash = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
 $expected = $null
 $refId = [IO.Path]::GetFileNameWithoutExtension($rel)
 if ($rel.StartsWith('data/cb2d/CB2D-R001-20261016.refs/')) { $expected = ($exact.files | Where-Object id -EQ $refId).sha256 }
 if ($rel -eq 'data/cb2d/CB2D-R001-20261016.md') { $expected = $binding.problem_sha256 }
 if ($rel -in @('input/TASK.md','input/MATH_TARGETS.md','input/SOURCE_MAP.json')) { $expected = ($inputManifest.files | Where-Object path -EQ ([IO.Path]::GetFileName($rel))).sha256 }
 $match = if ($expected) { $hash -eq $expected } else { $null }
 if ($expected -and -not $match) { throw "Input hash mismatch: $rel" }
 $notes = 'Complete content read in this C001 conversation; hash is byte verification, not mathematical acceptance.'
 if ($refId -eq 'R016_MAIN003') { $notes += ' Initial combined-tool truncation repaired by reads covering lines 146 onward and 201 onward; full carrying body read.' }
 if ($refId -eq 'R015_MAIN004') { $notes += ' Re-read in a separate untruncated tool response after initial combined response was truncated.' }
 if ($rel.StartsWith('.agents/')) { $notes += ' Current user override used file persistence; prohibited memory/theorem-search actions not called.' }
 $entries += [ordered]@{path=$rel;bytes=$item.Length;sha256=$hash;expected_sha256=$expected;matches_packet=$match;read_scope='COMPLETE';notes=$notes}
}
$ledger = [ordered]@{
 recorded_utc=(Get-Date).ToUniversalTime().ToString('o');
 role='C fresh independent author';
 current_other_author_drafts_read=@();
 entries=$entries;
 staged_but_not_read_or_carried=@('R016_C002','R016_MAIN004','R016_R004','R016_SOURCE_FLOOR','R016_EVENT_LOCK');
 web_reads=@('https://dlmf.nist.gov/10.2','https://dlmf.nist.gov/10.5','https://dlmf.nist.gov/10.17','https://dlmf.nist.gov/10.8');
 no_reads_outside_workspace=$true;
 no_claim_of_memory_persistence=$true
}
$ledger | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $resultRoot 'READ_LEDGER.json') -Encoding utf8
$prompt = Join-Path $resultRoot 'VISIBLE_PROMPT.md'
[ordered]@{visible_stage_prompt_sha256=(Get-FileHash -LiteralPath $prompt -Algorithm SHA256).Hash.ToLowerInvariant();local_agents_sha256=$entries[0].sha256;activation_id=$binding.activation_id;project_run_id=$binding.RUN_ID;problem_id=$binding.problem_id;binding_source='local fixed packet; no live Git/Goal/service query';backend_weights='UNKNOWN'} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $resultRoot 'PROMPT_BINDING.json') -Encoding utf8
[ordered]@{read_files=$entries.Count;expected_hashes_checked=@($entries | Where-Object {$null -ne $_.matches_packet}).Count;all_expected_hashes_match=$true;other_current_author_drafts_read=0} | ConvertTo-Json
