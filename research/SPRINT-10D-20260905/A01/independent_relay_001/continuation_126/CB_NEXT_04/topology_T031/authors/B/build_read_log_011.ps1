$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$bOutput = Join-Path $taskRoot 'results/c018_topology/T031/authors/B'
$bResolved = (Resolve-Path -LiteralPath $bOutput).Path
if (-not $bResolved.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'B output outside task workspace' }
$readLogPath = Join-Path $bResolved 'READ_LOG.json'
if (Test-Path -LiteralPath $readLogPath) { throw 'READ_LOG.json already exists; preserve it and create a later numbered record instead' }

# This is provenance bookkeeping, not a mathematical computation.
# Baseline CONTENT is not re-read: ranges below come from the prior visible reads.
# Get-FileHash binds metadata only and does not count as a new content review.
$rows = @'
data/c018_topology/T031.md|1-27|a7ef01dd95d57f788423f37e321d2d53aca19c60e0188d54e40628c328a15f33|required current input; repaired full read
data/c018_topology/T031.refs/TASK.md|1-141|418b04c4fa737cb899a11cbc7acf473a5cc6f8233dd7a4a0b7d3a782e548ff52|required current input; repaired full read
data/c018_topology/T031.refs/MANIFEST.json|1-14|25590c6c1090e296de2e091060bcae7401462cb0daea442194a1e40ae080bfe7|required current input; repaired full read
data/c018_topology/T031.refs/BOUNDARY.json|1-28|dc0738bac4c4c6168f64ef761f059d2187723c4b0e12be124aac1305728aee74|required current input; repaired full read
data/c018_topology/T031.refs/DEPENDENCY_INPUTS.json|1-183|3084ea434518c28693c0ae845364734a530b0a8b3962288c59aa318802f7e309|required current input; repaired full read
data/c018_topology/T031.refs/baseline/RESULT.md|1-38|993b94a3d6ef583a9f6b28b0721706f7be9b76c5ec5cd1698b7949d901fa7321|mandatory baseline order01
data/c018_topology/T031.refs/baseline/topology_T030/candidate002/STATEMENT.md|1-34|a28018696e7da1ae6df100d48ce8cfb863ac122b6d2e72f76a23157c09f8bf6b|mandatory baseline order02
data/c018_topology/T031.refs/baseline/topology_T030/candidate002/PROOF.md|1-125|61ccb38fbad8984ea548c3054be6674954f89b387d3bdb30a861a2d8e0796738|mandatory baseline order03
data/c018_topology/T031.refs/baseline/topology_T030/CLAIM_VS_PRIORS.md|1-18|212ae1458944881e63966c755daf5c168df2ef6edad6a640c5e6af1f0275508e|mandatory baseline order04
data/c018_topology/T031.refs/baseline/topology_T030/REVIEW_COVERAGE.md|1-21|9a0ec814a71d2071c42e0a4aec11b77bb5f198fb9462fd1d2f5d3e5b903cf191|mandatory baseline order05
data/c018_topology/T031.refs/baseline/topology_T030/ACTUAL_GLOBAL_CONSTRAINT.md|1-19|b7464004c2af1cad2cc24b35d6f1bb2dea9678c54396665d5244622ddcc3d608|mandatory baseline order06
data/c018_topology/T031.refs/baseline/RESUME.md|1-15|a783a9b6265061d9ece4315219f39c21f1d518447a06c602aa5d39f8cf55d12c|mandatory baseline order07
data/c018_topology/T031.refs/baseline/topology_T030/RESUME.md|1-16|bc485d971b012a2a48a4da3c5303e7c510ea4a7f9423d6563e4bb5ddc9c132ce|mandatory baseline order08
data/c018_topology/T031.refs/baseline/topology_T030/PAUSE_HANDOFF.md|1-12|8a5d8a36a2a268967ff192e9961d3ada70f7b342b69b8cff3c8af8156a1cec80|mandatory baseline order09
data/c018_topology/T031.refs/baseline/topology_T030/ROUTE_SELF_REVIEW.md|1-16|88ef8cb13cd37c288e846e9a4ab7f250ca5e80fe17d16b354c547369d9e2ac47|mandatory baseline order10
data/c018_topology/T031.refs/baseline/ROOT_NATIVE_STAGE_COMPLETION.json|1-84|e66d0c3d6552147ce729a39c78711bbbf193fa64820f896d0546fd37208653cb|mandatory baseline order11
results/c018_topology/T031/ACTUAL_OBJECT_AND_SPACES.md|1-17|865db9e89fb2f928d6d4c17ef67e467e78865b7ecb8e1a6d400d922232ebd978|shared J031 version001
.agents/skills/obtain-immediate-conclusions/SKILL.md|1-EOF||local skill FULL raw read
.agents/skills/construct-counterexamples/SKILL.md|1-EOF||local skill FULL raw read
results/c018_topology/T031/prompt_lineage/B_spawn_args.json|1-EOF||actual own request FULL raw read
results/c018_topology/T031/prompt_lineage/B_spawn_return.json|1-EOF||actual own id binding FULL raw read
results/c018_topology/T031/lead/M001_MOVING_LAYER_AND_INTERNAL_PLANE.md|1-EOF||complete moving-source interface
results/c018_topology/T028/authors/C/001_FIRST_CONSTRAINT_TO_MAB.md|1-EOF||targeted old phase scope; no theorem import
results/c018_topology/T028/lead/001_PHASE_RETURN_TEST_AND_PRIOR_GATE.md|1-EOF||targeted old phase scope; no theorem import
results/c018_topology/T029/authors/C/004_TORUS_PERIOD_TEST_WITH_ALL_ZEROS_RETAINED.md|1-EOF||targeted old phase scope; no theorem import
results/c018_topology/T031/authors/A/001_PHYSICAL_OBJECT.md|1-30|6c865c33f870ec16918abb45efd7ca9f866c67e2d13b37a25bf9e577a7c0d25b|shared strict nested subcase
inputs/c107/corpus_text/083a535a13a2be4d6a36b41c146d9ede5e465a24.txt|1-232|ffbc6491469fb5447a5f9bc38dd1fe83ac77fab82b9fe3ecf0705684f611b6f5|full old M8 targeted comparison; no monopole candidate
data/c018_topology/T031.refs/baseline/topology_T030/candidate002/dependencies/C033_COMPLETE.md|1-150|afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c|full proof read for subsequently suspended extension; not carried
results/c018_topology/T031/lead/M003_ACTUAL_INNER_SOURCE_WORK.md|1-24|195b3b03442424a73045123f1ce7d6ceb0903ed00b40968717b922f0805c2b5d|central corrected action
results/c018_topology/T031/authors/A/003_NEXT_RELATION_COMPLEX_FREE_BOUNDARY_ACTION.md|1-44|b7bdece8da65f4ea177ce09b066fe9cd9b01a5077cc9901554a3bfbeA9761d5a|complete original action
results/c018_topology/T031/authors/A/004_ACTION_DERIVATION_AND_UNFORCED_REJECTION.md|1-67|ddddb2a6ee1ec6e165e12d6e4781c310dc0b0b20d151502b4db609881fc7dd86|complete source-work derivation and limits
results/c018_topology/T031/lead/M004_REDUCED_ACTION_AND_SOURCE_SIGN.md|1-31|b50b51c977963632118d6f47f53da915c517c1fe485f38e64ea1af295bbda3e8|normalization independently checked
results/c018_topology/T031/lead/M005_ACTUAL_DIAGONAL_ESCAPE_TEST.md|1-EOF||recovery final steer context only
results/c018_topology/T031/MECHANISM_COMPARISON_001.md|1-EOF||recovery final steer context;16:47 heading typo qualified
results/c018_topology/T031/prompt_lineage/INTERRUPTION_RECOVERY_001.md|1-EOF|9b057c3fc70ac1c589b1cfa1659b6547acce2f875aa67285c1b1de3c3bf88069|actual interruption context
'@

$entries = [Collections.Generic.List[object]]::new()
foreach ($line in ($rows -split "`r?`n")) {
  if ([string]::IsNullOrWhiteSpace($line)) { continue }
  $r = $line.Split('|')
  $fullPath = (Resolve-Path -LiteralPath (Join-Path $taskRoot $r[0])).Path
  if (-not $fullPath.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read-log target outside workspace' }
  $actualHash = (Get-FileHash -LiteralPath $fullPath -Algorithm SHA256).Hash.ToLowerInvariant()
  $earlierHash = $r[2].ToLowerInvariant()
  $matches = if ($earlierHash) { $actualHash -eq $earlierHash } else { $null }
  $entries.Add([ordered]@{path=$r[0];status='FULL';read_range=$r[1];sha256_at_closeout=$actualHash;bytes=(Get-Item -LiteralPath $fullPath).Length;earlier_visible_sha256=$earlierHash;matches_earlier_visible_hash=$matches;hash_provenance=$(if($earlierHash){'earlier visible tool digest compared with closeout metadata hash'}else{'digest captured at closeout; full content was read earlier, no earlier digest printed'});purpose=$r[3]})
}

$lineage = [Collections.Generic.List[string]]::new()
foreach ($number in 1..6) {
  $stem = 'results/c018_topology/T031/prompt_lineage/B_steer' + ('{0:D3}' -f $number)
  $lineage.Add($stem + '_args.json')
  $lineage.Add($stem + '_return.json')
}
foreach($suffix in @('args','return','followup_args','followup_return')) { $lineage.Add('results/c018_topology/T031/prompt_lineage/B_resume001_' + $suffix + '.json') }
foreach($p in $lineage) {
  $fullPath = Join-Path $taskRoot $p
  $entries.Add([ordered]@{path=$p;status='FULL';read_range='1-EOF';sha256_at_closeout=(Get-FileHash -LiteralPath $fullPath -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $fullPath).Length;purpose='complete visible own steer/resume record read in chunk72d84d';hash_provenance='closeout metadata, full read digest printed in chunk72d84d'})
}

$unreadRows = @'
C084_R3_PROOF.md|b6f872f68bcd01a0e5a6ce881bc9a15778786ec68cedd71d7d81b979dfc12667
C084_R3_STATEMENT.md|15c035e5eed6c9981aef0d977ac2ccfc61448c3fea51b99e0bfcfcdb63c4202d
C088_HIDDEN_DEFECT.md|5c292a8ca4f0ae973a22eecdae541ee68b9122dab87bf1c8c663e0243f88b5ae
C088_R2_PROOF.md|cca6a33e09dafe6bddbe5253c9d8611499cd84d286e34a31ac708bc44fb14083
C097_E_PROOF.md|1646832cc68b8e1a1f2611b1e042a01c3d402e2b579c2379e5a40a0036370311
C097_E_STATEMENT.md|5205d0a916297efbedd691ff47263d7cfa5374088e43b6dffaf673fb3233419f
'@
foreach($line in ($unreadRows -split "`r?`n")) {
  if ([string]::IsNullOrWhiteSpace($line)) {continue}
  $r=$line.Split('|')
  $entries.Add([ordered]@{path=('data/c018_topology/T031.refs/baseline/topology_T030/candidate002/priors/'+$r[0]);status='UNREAD';read_range='NONE';declared_sha256=$r[1];hash_provenance='DEPENDENCY_INPUTS manifest only; no new byte/content read';carrying=$false})
}
$record=[ordered]@{revision='009';recorded_utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T031';role='B';content_reread_of_baseline_during_recovery=$false;initial_truncation_repaired=$true;entries=$entries;public_search=[ordered]@{status='PARTIAL_NAVIGATION_ONLY';used_papers=@();saved_source_bodies=@()}}
$record | ConvertTo-Json -Depth 9 | Set-Content -LiteralPath $readLogPath -Encoding utf8
$mismatches=@($entries | Where-Object { $_.Contains('matches_earlier_visible_hash') -and $_.matches_earlier_visible_hash -eq $false })
$log=[ordered]@{recorded_utc=[DateTime]::UtcNow.ToString('o');operation='read-log metadata binding only';entries=$entries.Count;full=@($entries|Where-Object{$_.status -eq 'FULL'}).Count;unread=@($entries|Where-Object{$_.status -eq 'UNREAD'}).Count;earlier_hash_mismatches=$mismatches;outside_workspace_paths=0;source_files_modified=0;mathematical_computation=$false}
$log | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $bResolved 'READ_LOG_BUILD_009.json') -Encoding utf8
$log | ConvertTo-Json -Depth 6
if($mismatches.Count -gt 0){throw 'Earlier hash mismatch recorded; inspect before finalizing'}


