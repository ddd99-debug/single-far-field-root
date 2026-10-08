$ErrorActionPreference='Stop'
$workspace=Split-Path -Parent (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $PSScriptRoot))))
$out=[IO.Path]::GetFullPath($PSScriptRoot)
$expected=[IO.Path]::GetFullPath((Join-Path (Get-Location) 'results/c018_topology/T035/authors/B'))
if($out -ne $expected){throw 'Run from the authorized generation workspace.'}
$taskRoot=(Get-Location).Path
$paths=@(
 'data/c018_topology/T035.md',
 'data/c018_topology/T035.refs/USER_TASK_ORIGINAL.md',
 'data/c018_topology/T035.refs/INPUT_MANIFEST.json',
 'data/c018_topology/T035.refs/SOURCE_BINDINGS.json',
 'data/c018_topology/T035.refs/T034/ACTUAL_RESPONSE_AND_FAILURE.md',
 'data/c018_topology/T035.refs/T034/authors/B/TRANSVERSE_ACTUAL_PHASE_TEST_008.md',
 'data/c018_topology/T035.refs/T034/authors/C/BRACKET_ZERO_AND_TRANSVERSE_TEST_005.md',
 'results/c018_topology/T025/review_packet005/STATEMENT_A.md',
 'results/c018_topology/T025/review_packet005/PROOF_A.md',
 'results/c018_topology/T025/review_packet005/ENDPOINT_DETAIL_A.md',
 'results/c018_topology/T025/review_packet005/DEPENDENCIES_AND_DELTA_A.md',
 'results/c018_topology/T025/review_packet005/SOURCE_BINDINGS.json',
 'data/c018_topology/T035.refs/ROOT_INTERVAL_SCHEME_001.md',
 'data/c018_topology/T035.refs/ROOT_HIGH_MODE_ATTACK_002.md',
 'data/c018_topology/T035.refs/ROOT_EXACT_CHECKS_003/strict_neumann_checks_001.py',
 'data/c018_topology/T035.refs/ROOT_EXACT_CHECKS_003/STRICT_NEUMANN_CHECKS_001.json',
 'data/c018_topology/T035.refs/ROOT_EXACT_CHECKS_003/BINDING.json',
 'results/c018_topology/T035/lead/M001_RADIAL_ALGEBRA_AND_SCHEME.md',
 'results/c018_topology/T035/lead/M002_RADIAL_SERIES_PROOF.md',
 'results/c018_topology/T035/prompt_lineage/spawn_B_001.json',
 'results/c018_topology/T035/prompt_lineage/spawn_B_001_RETURN.json',
 'results/c018_topology/T035/scripts/integrate_certificate_001.py',
 'results/c018_topology/T035/scripts/integrate_certificate_002.py',
 'results/c018_topology/T035/lead/certificate002/RESULT.json'
)
$rows=foreach($p in $paths){
 $f=Get-Item -LiteralPath (Join-Path $taskRoot $p)
 $lines=@(Get-Content -LiteralPath $f.FullName).Count
 $scope=if($p -like '*/certificate002/RESULT.json'){'PARTIAL_RENDER: metadata/tail intervals; full arrays not inspected'}else{'FULL; mandatory truncation repaired; lines1-'+$lines}
 [pscustomobject]@{path=$p;bytes=$f.Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $f.FullName).Hash.ToLowerInvariant();read_scope=$scope;line_count=$lines}
}
$checks=@()
$t035=Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'data/c018_topology/T035.refs/SOURCE_BINDINGS.json')|ConvertFrom-Json
foreach($e in $t035.full_required_sources){
 $r=$rows|Where-Object path -eq $e.staged
 if($r.sha256 -ne $e.sha256 -or $r.bytes -ne $e.bytes){throw ('T034 source binding mismatch: '+$e.staged)}
 $checks +=[pscustomobject]@{path=$e.staged;binding_match=$true}
}
$t025=Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'results/c018_topology/T025/review_packet005/SOURCE_BINDINGS.json')|ConvertFrom-Json
foreach($r in $rows|Where-Object {($_.path -like '*/review_packet005/*') -and ($_.path -notlike '*/SOURCE_BINDINGS.json')}){
 $name=Split-Path -Leaf $r.path
 $e=$t025.files|Where-Object name -eq $name
 if($e.sha256 -ne $r.sha256){throw ('T025 source binding mismatch: '+$name)}
 $checks +=[pscustomobject]@{path=$r.path;binding_match=$true}
}
$rb=Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'data/c018_topology/T035.refs/ROOT_EXACT_CHECKS_003/BINDING.json')|ConvertFrom-Json
foreach($e in $rb.files){
 $p='data/c018_topology/T035.refs/ROOT_EXACT_CHECKS_003/'+$e.name
 $r=$rows|Where-Object path -eq $p
 if($r.sha256 -ne $e.sha256 -or $r.bytes -ne $e.bytes){throw ('Root exact-check binding mismatch: '+$e.name)}
 $checks +=[pscustomobject]@{path=$p;binding_match=$true}
}
$manifest=[pscustomobject]@{generated_utc=[DateTime]::UtcNow.ToString('o');binding_time='closeout snapshot, not retroactively claimed run-time hash';reads=$rows;original_binding_checks=$checks;qualification='No verdict-as-premise; no complete certificate-array audit claimed'}
$manifest|ConvertTo-Json -Depth 8|Set-Content -Encoding utf8 -LiteralPath (Join-Path $out 'SOURCE_BINDINGS.json')
$state=Get-Content -Raw -LiteralPath (Join-Path $out 'STATE_DELTA.json')|ConvertFrom-Json
$state.first_open_arrow='complete frozen carrying packet -> two fresh independent nonauthor reconstructions; verifier NOT_SUBMITTED with no retry'
$state|Add-Member -NotePropertyName author_work_status -NotePropertyValue 'COMPLETED' -Force
$state|Add-Member -NotePropertyName verifier_status -NotePropertyValue 'NOT_SUBMITTED' -Force
$state|ConvertTo-Json -Depth 6|Set-Content -Encoding utf8 -LiteralPath (Join-Path $out 'STATE_DELTA.json')
$lines=Get-ChildItem -LiteralPath $out -File|Where-Object Name -ne 'CHECKSUMS.sha256'|Sort-Object Name|ForEach-Object {
 (Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant()+'  '+$_.Name
}
$lines|Set-Content -Encoding utf8 -LiteralPath (Join-Path $out 'CHECKSUMS.sha256')
[pscustomobject]@{author_work_status='COMPLETED';bound_source_count=$rows.Count;original_binding_checks=$checks.Count;owned_descendants=0;pending_requests=0;verifier_status='NOT_SUBMITTED';safe_author_close=$true}|ConvertTo-Json
