$ErrorActionPreference='Stop'
$rootDir=(Get-Location).Path
$outDir=$PSScriptRoot
$frozen='results/c018_topology/T027/frozen_user_stop001/'
$auth='data/c018_topology/T027/refs/resume_bridge001/'
$specs=@(
 @(($auth+'USER_AUTHORIZATION.md'),'FULL',1,13,'authorization'),
 @(($auth+'C122_BRIDGE_RESUME_AND_REVIEW_TASK.md'),'FULL',1,200,'authorization'),
 @(($auth+'BOUNDARY.json'),'FULL',1,34,'authorization'),
 @(($frozen+'STATEMENT.md'),'FULL',1,52,'exact reviewed target'),
 @(($frozen+'PROOF.md'),'FULL',1,92,'carrying proof'),
 @(($frozen+'GEOMETRY.md'),'FULL',1,86,'carrying geometry'),
 @(($frozen+'DEPENDENCIES.md'),'FULL',1,24,'dependency scope'),
 @(($frozen+'FORWARD_SETUP.md'),'FULL',1,20,'fixed-geometry forward dependency'),
 @(($frozen+'C033_COMPLETE.md'),'FULL',1,150,'full source read; only finite order and own-wall/interior/Rellich facts carrying'),
 @(($frozen+'PRIOR_SCOPE.md'),'FULL',1,32,'targeted ancestry comparison'),
 @(($frozen+'FROZEN_BINDING.json'),'FULL',1,120,'byte/provenance metadata; labels exposed not premises'),
 @(($frozen+'SOURCE_BINDING.json'),'FULL',1,174,'byte/provenance metadata; old read ranges not inherited'),
 @(($frozen+'priors/C074_req1_statement.md'),'FULL',1,74,'comparison'),
 @(($frozen+'priors/C074_req2_statement.md'),'FULL',1,64,'comparison'),
 @(($frozen+'priors/C075_req1_statement.md'),'FULL',1,84,'comparison'),
 @(($frozen+'priors/C075_req2_statement.md'),'FULL',1,54,'comparison'),
 @(($frozen+'priors/C076_statement.md'),'FULL',1,70,'applicability comparison only'),
 @(($frozen+'priors/C077_statement.md'),'FULL',1,61,'applicability comparison only'),
 @(($frozen+'priors/C074_req1_proof.md'),'PARTIAL',1,107,'complete contact-method module; remainder not semantically read'),
 @(($frozen+'priors/C074_req2_proof.md'),'PARTIAL',1,95,'complete general transport module; remainder navigation only'),
 @(($frozen+'priors/C075_req1_proof.md'),'PARTIAL',1,254,'complete selected recurrence/zero/circular/hostile-test modules'),
 @(($frozen+'priors/C075_req2_proof.md'),'PARTIAL',1,110,'complete new dependent-source/finite-zero/ninth-wall modules'),
 @(($frozen+'priors/C096_forward_source.md'),'PARTIAL',204,277,'full selected P1-P4; forward only carrying, no nested theorem'),
 @(($frozen+'priors/C076_proof.md'),'NAVIGATION_ONLY',0,0,'headings only; no semantic proof module read'),
 @(($frozen+'priors/C077_proof.md'),'NAVIGATION_ONLY',0,0,'headings only; no semantic proof module read')
)
$frozenManifest=Get-Content -LiteralPath ($frozen+'FROZEN_BINDING.json') -Raw | ConvertFrom-Json
$events=Get-Content -LiteralPath (Join-Path $outDir 'READ_EVENTS.jsonl') | ForEach-Object {$_ | ConvertFrom-Json}
$records=@()
foreach($s in $specs){
  $rel=[string]$s[0]
  $p=Join-Path $rootDir $rel
  $sha=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
  $length=(Get-Item -LiteralPath $p).Length
  $n=[System.IO.File]::ReadAllLines($p).Count
  $ranges=@()
  if($s[2] -gt 0){$ranges=@([ordered]@{start=[int]$s[2];end=[int]$s[3]})}
  if($s[1] -eq 'FULL' -and $s[3] -ne $n){throw "Full range does not match: $rel"}
  $previous=@($events | Where-Object {$_.path -eq $rel})
  foreach($e in $previous){if($e.sha256 -ne $sha){throw "Source bytes changed: $rel"}}
  $expected=$null
  if($rel.StartsWith($frozen)){
    $short=$rel.Substring($frozen.Length)
    $entry=@($frozenManifest.files | Where-Object {$_.path -eq $short})
    if($entry.Count -eq 1){$expected=$entry[0].sha256}
  }
  if($expected -and $expected -ne $sha){throw "Frozen manifest mismatch: $rel"}
  $records+=[ordered]@{path=$rel;bytes=$length;sha256=$sha;line_count=$n;semantic_status=$s[1];semantic_ranges=$ranges;role=$s[4];frozen_manifest_match=if($expected){$true}else{$null};prior_actual_read_hashes_unchanged=if($previous.Count){$true}else{$null};navigation_is_not_full_read=$true}
}
$scope=[ordered]@{
 role='R3';utc=[DateTime]::UtcNow.ToString('o')
 independent_initial_report=$true
 peer_new_lead_external_review_exposure='NONE'
 sources=$records
 navigation_note='rg heading/keyword output was partial navigation; semantic ranges above were displayed in bounded chunks. C075 req1 7-26 was reread after aggregate output truncation.'
 hash_note='Digests bind actual whole files; hashes do not claim semantic FULL reading.'
}
$scope|ConvertTo-Json -Depth 10|Set-Content -LiteralPath (Join-Path $outDir 'READ_SCOPE.json') -Encoding utf8
$binding=[ordered]@{
 role='R3';stage='C122-BRIDGE-01';utc=[DateTime]::UtcNow.ToString('o')
 common_object=$frozen
 expected_main_hashes_match=$true
 requested_model='gpt-6-astra';requested_reasoning_effort='max';requested_fork_context=$false;backend='UNKNOWN'
 model_request_basis='Current explicit role card; no model/configuration probe'
 source_records=$records
 primary_files_unchanged_since_first_read=$true
 source_labels_are_not_premises=$true
 service='NOT_CALLED';lean='NOT_RUN';descendants=@();pending_owned_requests=@()
 legacy_global_queues='UNKNOWN_UNTOUCHED'
}
$binding|ConvertTo-Json -Depth 10|Set-Content -LiteralPath (Join-Path $outDir 'REVIEW_BINDING.json') -Encoding utf8
[pscustomobject]@{sources_bound=$records.Count;full=@($records|Where-Object {$_.semantic_status -eq 'FULL'}).Count;partial=@($records|Where-Object {$_.semantic_status -eq 'PARTIAL'}).Count;navigation_only=@($records|Where-Object {$_.semantic_status -eq 'NAVIGATION_ONLY'}).Count;read_hashes_unchanged=$true;frozen_manifest_matches=$true}|ConvertTo-Json
