$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$owned = Join-Path $taskRoot 'results/c018_topology/T022/authors/C'
$out = Join-Path $owned '008_SOURCE_BINDINGS.json'
if (Test-Path -LiteralPath $out) { throw 'Append-only output already exists' }
$paths = @(
 'data/c018_topology/T022.md',
 'data/c018_topology/T022/refs/USER_TASK.md',
 'data/c018_topology/T022/refs/USER_AUTHORIZATION.md',
 'BOUNDARY_C117.json','CURRENT_GOAL_OBJECTIVE_C117.md','INPUT_MANIFEST_C117.json',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 'results/c018_topology/T022/ACTUAL_FAMILY_AND_SOURCE.md',
 'inputs/c117/C116/RESULT.md','inputs/c117/C116/RESUME.md',
 'inputs/c117/C116/topology_T021/ERRATA_AND_SCOPE_QUALIFICATION.md',
 'inputs/c117/C116/topology_T021/ACTUAL_AUGMENTED_SEED_FAMILY.md',
 'inputs/c117/C116/topology_T021/AUGMENTED_RESPONSE_AND_CONTROL_DRIFT.md',
 'inputs/c117/C116/topology_T021/review_packet001/B003.md',
 'inputs/c117/C116/topology_T021/review_packet001/A005.md',
 'inputs/c117/C116/topology_T021/review_packet001/LEAD002.md',
 'inputs/c117/C116/topology_T021/review_packet001/A002_COMPLETE_RESPONSE.md',
 'inputs/c117/C116/topology_T021/review_packet001/A_NOTES_AND_CORRECTIONS.md',
 'inputs/c117/C116/topology_T021/review_packet001/C095_central.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C095_infinite_inverse.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C095_analytic_foundations.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C095_certificate.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C105_STATEMENT.md',
 'inputs/c117/C116/topology_T021/review_packet001/C105_PROOF.md',
 'inputs/c117/C116/topology_T021/review_packet001/C111_STATEMENT.md',
 'inputs/c117/C116/topology_T021/review_packet001/C111_PROOF.md',
 'inputs/c117/C116/topology_T021/review_packet001/C110_CENTER_REPAIR.md',
 'inputs/c117/C116/topology_T021/review_packet001/C112_OFF_ZERO_PDE.md',
 'inputs/c117/C116/topology_T021/review_packet001/INPUT_SOURCE_BINDINGS.json',
 'inputs/c117/C116/topology_T021/reviews/R1/FIRST_REPORT.md',
 'inputs/c117/C116/topology_T021/reviews/R1/READ_SCOPE.md',
 'inputs/c117/C116/topology_T021/reviews/R1/INPUT_HASH_VALIDATION.json',
 'inputs/c117/C116/topology_T021/reviews/R2/FIRST_REPORT.md',
 'inputs/c117/C116/topology_T021/reviews/R2/READ_SCOPE.md',
 'inputs/c117/C116/topology_T021/reviews/R2/INPUT_VALIDATION.json',
 'inputs/c108/C107/CORPUS_INDEX_USAGE.md',
 'inputs/c107/CLAIM_INDEX.jsonl',
 'results/c018_topology/T022/authors/A/001_ACTUAL_RESPONSE_ATTEMPT.md',
 'results/c018_topology/T022/authors/A/003_SOURCE_ADAPTED_COMMUTATOR_AND_DUAL_TEST.md',
 'results/c018_topology/T022/authors/B/001_ACTUAL_SIGNED_PAIRING.md',
 'results/c018_topology/T022/authors/B/002_RECIPROCITY_AND_ACTUAL_LOAD.md',
 'results/c018_topology/T022/authors/B/003_COMPLETE_SECOND_JET_TEST.md',
 'results/c018_topology/T022/authors/B/004_SECOND_JET_SCOPE_AND_SIGN_TEST.md',
 'results/c018_topology/T022/lead/001_ENDPOINT_COMPARISON_TEST.md'
)
$manifest=Get-Content -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C117.json') -Raw | ConvertFrom-Json
$packet=Get-Content -LiteralPath (Join-Path $taskRoot 'inputs/c117/C116/topology_T021/review_packet001/INPUT_SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$records=@(foreach($p in $paths) {
 $absolute=[IO.Path]::GetFullPath((Join-Path $taskRoot $p))
 if(-not $absolute.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Read escapes workspace'}
 $f=Get-Item -LiteralPath $absolute
 $hash=(Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
 $m=@($manifest.entries | Where-Object { $_.staged_path -eq $p })
 $pr=@()
 if($p.StartsWith('inputs/c117/C116/topology_T021/review_packet001/')) {
   $pr=@($packet.entries | Where-Object { $_.packet_file -eq $f.Name })
 }
 $scope='FULL_TEXT'
 if($f.Name -eq 'C105_PROOF.md'){$scope='PARTIAL_FILE: FULL main mathematical body 1-1442; FULL editorial_scope and ERRATUM 3514-3637; full four C095 originals read via packet copies; appended numerical executable/raw payload unread'}
 if($f.Name -eq 'INPUT_MANIFEST_C117.json'){$scope='PARSED_ALL_ENTRIES; metadata/header and selected matching records inspected; no all-payload semantic review'}
 if($p -eq 'inputs/c107/CLAIM_INDEX.jsonl'){$scope='INDEX_ONLY: first record and first12 matches of targeted reciprocity/weighted-flux query; no corpus reconstruction or semantic recensus'}
 [pscustomobject]@{
   path=$p;bytes=$f.Length;sha256=$hash;semantic_scope=$scope;
   manifest_matches=@($m | ForEach-Object {[pscustomobject]@{expected_sha256=$_.sha256;expected_bytes=$_.bytes;match=($_.sha256 -eq $hash -and $_.bytes -eq $f.Length);source_commit=$_.source_commit;blob_oid=$_.blob_oid}});
   packet_matches=@($pr | ForEach-Object {[pscustomobject]@{expected_sha256=$_.sha256;expected_bytes=$_.bytes;match=($_.sha256 -eq $hash -and $_.bytes -eq $f.Length);historical_source_path=$_.source_path}})
 }
})
$result=[pscustomobject]@{
 utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T022';role='AUTHOR C';
 same_lead='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';RH_MODE='RETHLAS_ONLY';history='HISTORY_AWARE';
 requested_model='gpt-6-astra';requested_reasoning='ultra';backend='UNKNOWN';
 scope='Byte binding is not mathematical truth, numerical recertification, or independent acceptance';
 source_count=$records.Count;records=$records
}
$json=$result|ConvertTo-Json -Depth 10
[IO.File]::WriteAllText($out,$json,[Text.UTF8Encoding]::new($false))
$bad=@($records | Where-Object { @($_.manifest_matches | Where-Object {-not $_.match}).Count -gt 0 -or @($_.packet_matches | Where-Object {-not $_.match}).Count -gt 0 })
[pscustomobject]@{output='008_SOURCE_BINDINGS.json';source_count=$records.Count;mismatches=$bad.Count;mathematical_verification=$false}|ConvertTo-Json
if($bad.Count -gt 0){exit 2}
