$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outputRoot = Join-Path $workspace 'results/R009_C'
$refRoot = 'data/cb2d/CB2D-R001-20261016.refs/'
$fullReads = @(
 'input/USER_INSTRUCTION.md', 'input/TASK.md', 'input/MATH_AND_SOURCES.md',
 'input/PROJECT_BINDING.json', 'input/RUN_CLOCK.json', 'input/MEMORY_CONTINUITY_LIMIT.md',
 'input/TASK_VERIFICATION.json', 'input/MANIFEST.json', 'input/ENVIRONMENT_READONLY.json',
 'data/cb2d/CB2D-R001-20261016.md',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 '.agents/skills/construct-counterexamples/SKILL.md',
 '.agents/skills/search-math-results/SKILL.md',
 ($refRoot+'R008/REPORT.md'), ($refRoot+'R008/PROOF_INVENTORY.md'),
 ($refRoot+'R008/results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md'),
 ($refRoot+'R008/results/frozen/MAIN_005/FINAL_CLAIM_LEDGER_005.json'),
 ($refRoot+'R008/results/frozen/C_001/DIRECT_N2X2_001.md'),
 ($refRoot+'R008/results/frozen/C_001/FIRST_REPORT_001.md'),
 ($refRoot+'R008/results/frozen/C_001/SCOPE_ADDENDUM_002.md'),
 ($refRoot+'R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md'),
 ($refRoot+'R006/results/lanes/C/C002_PHASE_ENERGY_AND_ZERO_SET.md'),
 ($refRoot+'R005/results/math/M_PLANE_ANNIHILATED_CURRENT_007.md'),
 ($refRoot+'R005/results/lanes/C/ANNIHILATOR_CURRENT_AND_PERIOD_011.md'),
 ($refRoot+'R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md')
)
$partialReads = @(
 @{path='input/R008_EXACT_INPUTS.json'; scope='Parsed binding metadata and checked only actually used files; initial whole display truncated; not a mathematical read of all 652 bound entries'},
 @{path='input/INPUT_VERIFICATION.json'; scope='Initial display truncated; no mathematical or live-operational reliance'},
 @{path=($refRoot+'R007/results/frozen/A_002/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md'); scope='Search hit at line 211 only; not a proof dependency'},
 @{path=($refRoot+'R006/results/lanes/C/C001_PLANE_RADIATION_MATRIX.md'); scope='Keyword-index excerpts only; not a new proof dependency'},
 @{path=($refRoot+'R007/results/frozen/C_002/C002_ACTUAL_SOURCE_ATTACK.md'); scope='Keyword-index excerpts only; no new full reading or audit claimed'}
)
$exact = Get-Content -Raw -LiteralPath 'input/R008_EXACT_INPUTS.json' | ConvertFrom-Json
$binding = Get-Content -Raw -LiteralPath 'input/PROJECT_BINDING.json' | ConvertFrom-Json
$taskManifest = Get-Content -Raw -LiteralPath 'input/MANIFEST.json' | ConvertFrom-Json
$entries = @()
foreach ($path in $fullReads) {
 $resolved = [IO.Path]::GetFullPath((Join-Path $workspace $path))
 if (-not $resolved.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
 $item = Get-Item -LiteralPath $resolved
 $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $resolved).Hash.ToLowerInvariant()
 $expected = $null
 if ($path.StartsWith($refRoot+'R008/')) {
  $relativeRef = $path.Substring($refRoot.Length)
  $match = @($exact.files | Where-Object { $_.path -eq $relativeRef })
  if ($match.Count -ne 1) { throw ('Missing/ambiguous exact input: '+$path) }
  $expected = $match[0].sha256
  if (($hash -ne $expected) -or ($item.Length -ne $match[0].bytes)) { throw ('Input mismatch: '+$path) }
 }
 if ($path -eq 'data/cb2d/CB2D-R001-20261016.md') { $expected=$binding.problem_sha256 }
 if ($path -eq 'input/TASK.md') { $expected=($taskManifest.files | Where-Object {$_.path -eq 'TASK.md'}).sha256 }
 if ($path -eq 'input/MATH_AND_SOURCES.md') { $expected=($taskManifest.files | Where-Object {$_.path -eq 'MATH_AND_SOURCES.md'}).sha256 }
 if ($path.EndsWith('R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md')) { $expected='5e7e8417010cb6f5faca4fa72978c58bfc3c60fcc57dd139e4d71fb431b94514' }
 if (($null -ne $expected) -and ($hash -ne $expected)) { throw ('Fixed hash mismatch: '+$path) }
 $scope='New full body read in this R009 C context; no old-context reuse claimed'
 if ($path.EndsWith('ROOT_ADJUDICATION.md')) { $scope+='; inherited R005 scope only, nineteen dependencies NOT reaudited' }
 if ($path.EndsWith('FIRST_REPORT_001.md')) { $scope+='; later separate complete read repaired truncated combined display; jet scope only' }
 if ($path.EndsWith('DIRECT_N2X2_001.md')) { $scope+='; separate complete read; AUTHOR_RESEARCH, not covered by jet report' }
 if ($path -eq 'input/ENVIRONMENT_READONLY.json') { $scope+='; supplied snapshot, not a current live environment check' }
 $entries += [ordered]@{path=$path; bytes=$item.Length; sha256=$hash; read_mode='NEW_FULL'; scope=$scope; expected_sha256=$expected; exact_hash_match=($null -eq $expected -or $hash -eq $expected)}
}
foreach ($entry in $partialReads) {
 $resolved = [IO.Path]::GetFullPath((Join-Path $workspace $entry.path))
 if (-not $resolved.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace' }
 $item=Get-Item -LiteralPath $resolved
 $entries += [ordered]@{path=$entry.path; bytes=$item.Length; sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $resolved).Hash.ToLowerInvariant(); read_mode='INDEX_OR_PARTIAL_ONLY'; scope=$entry.scope}
}
$ledger = [ordered]@{
 activation_id=$binding.activation_id; role='C'; RH_MODE='RETHLAS_ONLY';
 requested_model='gpt-6-astra'; requested_reasoning='ultra'; actual_backend='UNKNOWN';
 history_visibility='history-aware; supplied local packet and selected local frozen refs only';
 baseline=$binding.baseline; fixed_task_commit=$binding.fixed_task_commit;
 hashed_at_utc=[DateTime]::UtcNow.ToString('o');
 timing_note='Hash time is not represented as the original reading time';
 prior_context_full_reads_reused=0; entries=$entries;
 external_formula_reads='NIST DLMF relevant equations and definitions; see WEB_FORMULA_RETURNS_001.json and CGO_DISK_COUNTERTEST_001.md';
 r005_nineteen_antecedents_reaudited=$false;
 r008_full_finite_base_chain_reaudited=$false;
 original_problem_hash_verified=($binding.problem_sha256 -eq '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876')
}
$dest=Join-Path $outputRoot 'READ_LEDGER_001.json'
if (Test-Path -LiteralPath $dest) { throw 'Immutable numbered ledger already exists' }
[IO.File]::WriteAllText($dest,($ledger|ConvertTo-Json -Depth 12),[Text.UTF8Encoding]::new($false))
$check=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o'); status='PASS'; full_read_count=$fullReads.Count; partial_or_index_count=$partialReads.Count; exact_r008_binding_files_checked=@($entries|Where-Object{$_.path.StartsWith($refRoot+'R008/') -and $_.read_mode -eq 'NEW_FULL'}).Count; problem_sha256=$binding.problem_sha256; baseline=$binding.baseline; task_commit=$binding.fixed_task_commit; no_git_operation=$true; mathematical_certification=$false}
$checkDest=Join-Path $outputRoot 'INPUT_HASH_CHECK_001.json'
if (Test-Path -LiteralPath $checkDest) { throw 'Immutable numbered check already exists' }
[IO.File]::WriteAllText($checkDest,($check|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
$check | ConvertTo-Json -Depth 6
