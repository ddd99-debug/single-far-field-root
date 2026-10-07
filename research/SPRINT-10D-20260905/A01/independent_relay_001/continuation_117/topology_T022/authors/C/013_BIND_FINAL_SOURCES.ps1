$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$owned=Join-Path $taskRoot 'results/c018_topology/T022/authors/C'
$binding=Join-Path $owned '014_FINAL_SOURCE_BINDINGS.json'
$runlog=Join-Path $owned '015_FINAL_BINDING_RUN_LOG.txt'
$checksums=Join-Path $owned 'CHECKSUMS.sha256'
foreach($target in @($binding,$runlog,$checksums)) {
 if(Test-Path -LiteralPath $target){throw 'Append-only target already exists'}
}
$paths=@(
 'results/c018_topology/T022/lead/002_COMPLETE_NORM_AND_TRANSPORT_TEST.md',
 'results/c018_topology/T022/lead/003_DOMAIN_COMPARISON_AND_CURRENT_SELECTION.md',
 'results/c018_topology/T022/lead/004_NATURAL_NORMALIZED_GEOMETRY_TEST.md',
 'results/c018_topology/T022/lead/005_ACTUAL_ANCHOR_DUAL_SUBSTITUTION.md',
 'results/c018_topology/T022/lead/006_READ_AND_TOOL_ACCOUNT_ADDENDUM.md',
 'results/c018_topology/T022/lead/007_SPHERICAL_FORWARD_CONSTANTS.md',
 'results/c018_topology/T022/authors/A/003_SOURCE_ADAPTED_COMMUTATOR_AND_DUAL_TEST.md',
 'results/c018_topology/T022/authors/A/005_FULL_STATE_DEFECT_TEST_AND_OLD_COVERAGE.md',
 'results/c018_topology/T022/authors/A/006_ADDITIONAL_PROOF_DETAILS.md',
 'results/c018_topology/T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md',
 'results/c018_topology/T022/authors/B/001_ACTUAL_SIGNED_PAIRING.md',
 'results/c018_topology/T022/authors/B/005_QUADRATIC_SOURCE_ALL_TAIL_BOUND.md',
 'inputs/c117/C116/topology_T021/review_packet001/C112_OFF_ZERO_PDE.md',
 'inputs/c117/C116/topology_T021/review_packet001/C095_analytic_foundations.tex',
 'inputs/c117/C116/topology_T021/review_packet001/C095_infinite_inverse.tex',
 'inputs/c117/C116/topology_T021/review_packet001/A002_COMPLETE_RESPONSE.md',
 'results/c018_topology/T022/ACTUAL_FAMILY_AND_SOURCE.md',
 'data/c018_topology/T022.md',
 'data/c018_topology/T022/refs/USER_TASK.md',
 'data/c018_topology/T022/refs/USER_AUTHORIZATION.md',
 'BOUNDARY_C117.json'
)
$prior=Get-Content -LiteralPath (Join-Path $owned '008_SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$records=@(foreach($p in $paths){
 $absolute=[IO.Path]::GetFullPath((Join-Path $taskRoot $p))
 if(-not $absolute.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Read escapes workspace'}
 $item=Get-Item -LiteralPath $absolute
 $hash=(Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
 $old=@($prior.records | Where-Object {$_.path -eq $p})
 [pscustomobject]@{path=$p;bytes=$item.Length;sha256=$hash;semantic_scope='FULL mathematical text; see READ_SCOPE and numbered addenda';prior_binding_count=$old.Count;prior_byte_match=if($old.Count -eq 1){$old[0].sha256 -eq $hash -and $old[0].bytes -eq $item.Length}else{$null}}
})
$changed=@($records | Where-Object {$_.prior_binding_count -eq 1 -and -not $_.prior_byte_match})
$result=[pscustomobject]@{
 utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T022';role='AUTHOR C';
 same_lead='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';RH_MODE='RETHLAS_ONLY';backend='UNKNOWN';
 scope='Read-source byte snapshot, not service acceptance or mathematical certification; peer files are not frozen by this operation';
 source_count=$records.Count;prior_byte_changes=$changed.Count;records=$records
}
[IO.File]::WriteAllText($binding,($result|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$status=[pscustomobject]@{utc=[DateTime]::UtcNow.ToString('o');source_count=$records.Count;prior_byte_changes=$changed.Count;operation='Source SHA256 binding and owned-output checksums only';mathematical_computation=$false;verification_service='NOT_SUBMITTED';descendants=0;pending_requests=0}
$literal=$status|ConvertTo-Json -Depth 4
[IO.File]::WriteAllText($runlog,$literal,[Text.UTF8Encoding]::new($false))
$files=@(Get-ChildItem -LiteralPath $owned -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object Name)
$lines=@(foreach($item in $files){
 $hash=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 $hash+'  '+$item.Name
})
[IO.File]::WriteAllLines($checksums,$lines,[Text.UTF8Encoding]::new($false))
Write-Output $literal
Write-Output ('Owned output files hashed: '+$files.Count)
if($changed.Count -gt 0){exit 2}
