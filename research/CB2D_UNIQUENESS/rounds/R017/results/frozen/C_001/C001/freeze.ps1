$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$resultRoot = [IO.Path]::GetFullPath((Join-Path $taskRoot 'results/cb2d/CB2D-R001-20261016/C001'))
if (-not $resultRoot.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Result path outside workspace' }
$stamp = (Get-Date).ToUniversalTime().ToString('o')
$record = [ordered]@{
 activation_id='CB2D-R017-20261021T073820Z-74452e8e';
 stage='C001'; verdict='CHECKPOINT'; frozen_utc=$stamp;
 T0_utc='2026-10-21T07:38:20Z'; hard_end_utc='2026-10-21T13:38:20Z';
 stage_return_deadline_utc='2026-10-21T09:00:00Z';
 before_stage_deadline=((Get-Date).ToUniversalTime() -lt [DateTimeOffset]::Parse('2026-10-21T09:00:00Z').UtcDateTime);
 independent_first_draft=$true; current_P_main_R_drafts_read=0;
 RH_MODE='RETHLAS_ONLY'; requested_model='gpt-6-astra';requested_effort='ultra';backend_weights='UNKNOWN';
 declared_stage_deliverables=@('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','PERSONAL_DERIVATION.md','READ_LEDGER.json','MANIFEST.json','CHECKSUMS.sha256','raw computation sources and outputs');
 new_mathematical_acceptance='NONE; AUTHOR only';
 whole_problem_blueprint='NOT_AVAILABLE'; whole_problem_verifier='NOT_CALLED';
 round_complete=$false; coordinator_shutdown_or_publication_claimed=$false;
 author_computations_finished=$true;
 first_open_arrow='Discrete original-response decrease to validated continuous original-response decrease at the same fixed legal asymmetric endpoints'
}
$record | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $resultRoot 'FREEZE_RECORD.json') -Encoding utf8
$files = Get-ChildItem -LiteralPath $resultRoot -File -Recurse | Where-Object {$_.Name -notin @('MANIFEST.json','CHECKSUMS.sha256')} | Sort-Object FullName
$entries = @()
foreach ($item in $files) {
 $rel=[IO.Path]::GetRelativePath($resultRoot,$item.FullName).Replace('\','/')
 $entries += [ordered]@{path=$rel;bytes=$item.Length;sha256=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
}
[ordered]@{activation_id=$record.activation_id;stage='C001';frozen_utc=$stamp;self_hash_excluded=$true;checksum_manifest_excluded=$true;files=$entries} | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $resultRoot 'MANIFEST.json') -Encoding utf8
$manifestItem=Get-Item -LiteralPath (Join-Path $resultRoot 'MANIFEST.json')
$all=@($entries)+@([ordered]@{path='MANIFEST.json';bytes=$manifestItem.Length;sha256=(Get-FileHash -LiteralPath $manifestItem.FullName -Algorithm SHA256).Hash.ToLowerInvariant()})
$lines=@($all | Sort-Object path | ForEach-Object { $_.sha256+'  '+$_.path })
$lines | Set-Content -LiteralPath (Join-Path $resultRoot 'CHECKSUMS.sha256') -Encoding ascii
$checked=0
foreach ($entry in $all) {
 $actual=(Get-FileHash -LiteralPath (Join-Path $resultRoot $entry.path) -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($actual -ne $entry.sha256) { throw ('Frozen artifact mismatch '+$entry.path) }
 $checked++
}
[ordered]@{frozen_utc=$stamp;verified_artifacts=$checked;all_checksums_match=$true;manifest_sha256=(Get-FileHash -LiteralPath (Join-Path $resultRoot 'MANIFEST.json') -Algorithm SHA256).Hash.ToLowerInvariant();checksums_sha256=(Get-FileHash -LiteralPath (Join-Path $resultRoot 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant();round_complete=$false} | ConvertTo-Json
