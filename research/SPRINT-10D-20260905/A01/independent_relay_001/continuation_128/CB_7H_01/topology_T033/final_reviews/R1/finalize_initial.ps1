$ErrorActionPreference='Stop'
$reviewRoot=[IO.Path]::GetFullPath($PSScriptRoot)
$packet=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../final_candidate002'))
function Write-NewJson([string]$Name,$Object) {
  $path=Join-Path $reviewRoot $Name
  $bytes=[Text.Encoding]::UTF8.GetBytes(($Object | ConvertTo-Json -Depth 14))
  $stream=[IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
  try { $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
function Describe-File([string]$Path,[string]$Name) {
  [pscustomobject]@{path=$Name;bytes=(Get-Item -LiteralPath $Path).Length;sha256=(Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()}
}
try {
  $manifest=Get-Content -LiteralPath (Join-Path $packet 'FROZEN_BINDING.json') -Raw -Encoding utf8 | ConvertFrom-Json
  $checksumLines=@(Get-Content -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256') -Encoding utf8)
  $events=@(Get-Content -LiteralPath (Join-Path $reviewRoot 'READ_EVENTS.jsonl') -Encoding utf8 | ForEach-Object { $_ | ConvertFrom-Json })
  $names=@($manifest.files | ForEach-Object { $_.path })+@('FROZEN_BINDING.json','CHECKSUMS.sha256')
  $scope=@(foreach($name in $names) {
    $path=Join-Path $packet $name
    $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    $bytes=(Get-Item -LiteralPath $path).Length
    $count=[IO.File]::ReadAllLines($path).Count
    $reads=@($events | Where-Object { $_.path -eq $name })
    if (@($reads | Where-Object {$_.sha256 -ne $hash}).Count) {throw ('Input changed after reading: '+$name)}
    $covered=New-Object bool[] $count
    foreach($read in $reads) {for($i=$read.start; $i -le $read.end; $i++) {$covered[$i-1]=$true}}
    $missing=@(for($i=0;$i -lt $count;$i++){if(!$covered[$i]){$i+1}})
    if ($missing.Count) {throw ('Incomplete delivered line coverage: '+$name)}
    $entry=@($manifest.files | Where-Object {$_.path -eq $name})
    if($entry.Count) {
      if($entry[0].sha256 -ne $hash -or $entry[0].bytes -ne $bytes){throw ('Binding mismatch: '+$name)}
      if($checksumLines -notcontains ($hash+'  '+$name)){throw ('Checksum mismatch: '+$name)}
    }
    if($name -eq 'FROZEN_BINDING.json' -and $hash -ne '705ef3fbc64c318f96fdef410c15a29f19d5525d09ede44dce20eb5a90b73cee'){throw 'Binding changed'}
    if($name -eq 'CHECKSUMS.sha256' -and $hash -ne '6aeebf502d41ae8d5b8877bb0974fd8cf84efd19c3952dc6c794bcc5ddeb5a56'){throw 'Checksums changed'}
    [pscustomobject]@{path=$name;status='FULL';bytes=$bytes;sha256=$hash;total_lines=$count;read_ranges=@($reads|ForEach-Object{@($_.start,$_.end)});full_coverage_range=@(1,$count);unread_ranges=@();semantic_read_confirmed_by_reviewer=$true;observed_truncation=$false;binding_payload=$entry.Count -gt 0}
  })
  $utc=[DateTime]::UtcNow.ToString('o')
  Write-NewJson 'READ_SCOPE.json' ([pscustomobject]@{
    reviewer='R1';object='T033/final_candidate002';packet_path=$packet;recorded_utc=$utc;
    encoding='UTF-8; one-based physical line ranges';files=$scope;
    summary=[pscustomobject]@{FULL=$scope.Count;PARTIAL=0;UNREAD=0;payload_matches=15;truncation_repairs_required=0};
    used_dependency_scope=[pscustomobject]@{
      DEP_FULL_SPHERE_SPACES_AND_FORWARD='Sections 1-2: full scales and interpolation; section 6: forward inverse/remote bounds; section 7: physical identification. Axial-specific estimates read but not imported.';
      DEP_COMPLETE_FLUX_RECIPROCITY='Sections 4 and 6: full jump/flux and reciprocal actual family. Other axial estimates read but not imported.';
      DEP_C090_C091='Full C090 statement/proof read: own-exterior inverse, pullbacks, physical derivative, regularity and reciprocal formula reconstructed. Full C091 proof read and its nonlinear near-diagonal inefficiency mechanism reconstructed for targeted comparison.'
    };
    outside_object_unread=@('Other final_reviews directories','Early Q reports','M adjudications','ROOT opinions','S4 profiles and follow-through','Alternate complex-order contour argument','Source-copy external referents','Public paper full texts','Phase037 and other unprovided prior shielding records');
    external_dependencies_imported=@();hashes_are_not_semantic_evidence=$true;
    reading_order_note='The source-chain file was first read alongside the statements before the moment file. All files and all carrying chains were subsequently reconstructed in full.'
  })
  Write-NewJson 'EXPOSURE.json' ([pscustomobject]@{
    reviewer='R1';recorded_utc=$utc;role='NEW NONAUTHOR cold review';fork_context=$false;
    requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_identity='UNKNOWN';runtime_model_attestation='NOT_PROBED';
    allowed_history='Declared immutable packet only; current role instructions';
    peer_reviews_read=$false;early_Q_reports_read=$false;adjudications_read=$false;root_opinions_read=$false;external_search_performed=$false;
    unavoidable_embedded_exposures=@(
      [pscustomobject]@{file='PROOF_S_MOMENT.md';ranges=@(@(3,4),@(343,366));kind='Author/provenance/status labels and M-owned boundary wording';use='Not a premise'},
      [pscustomobject]@{file='PROOF_F_SETUP.md';ranges=@(@(1,3),@(77,87));kind='Author role declaration and names of historical ROOT/M-related inputs, without their contents';use='Not a premise'},
      [pscustomobject]@{file='PROOF_F_MAIN.md';ranges=@(@(1,3),@(265,292));kind='Author limitations, self-check summary and historical status language';use='Mathematics independently reconstructed; no self-assessment inherited'},
      [pscustomobject]@{file='PROOF_F_COST_AND_LOCAL_FIELD.md';ranges=@(@(56,58));kind='Historical coefficient-erratum provenance';use='Coefficient independently recomputed; no prior report read'},
      [pscustomobject]@{file='DEP_FULL_SPHERE_SPACES_AND_FORWARD.md';ranges=@(@(1,3),@(222,232));kind='Historical author labels and scope proposals';use='No verdict used'},
      [pscustomobject]@{file='DEP_COMPLETE_FLUX_RECIPROCITY.md';ranges=@(@(1,3),@(194,204));kind='Historical M reference and author/status descriptions';use='No M text or verdict independently opened'},
      [pscustomobject]@{file='DEP_C090_C091.md';ranges=@(@(1,3),@(202,218),@(223,253),@(457,471));kind='Prior author labels, comparison assertions, paper-provenance claims and scope conclusions';use='Inspected formulas reconstructed; unprovided sources and priority claims not presumed'},
      [pscustomobject]@{file='STATEMENT_SUPPLEMENT_001.md';ranges=@(@(11,11));kind='Frozen historical statement that review had not yet been requested';use='Not a current runtime premise'},
      [pscustomobject]@{file='CLAIM_DIFFERENCE.md';ranges=@(@(1,11));kind='Requested targeted scope/novelty proposal';use='Checked only against actually inspected prior; not treated as a verdict'}
    );
    author_labels_or_opinions_used_as_proof=$false;reviewer_authored_carrying_repair=$false;
    tool_metadata_note='Available tool names/descriptions were enumerated; no denied memory, search, fresh, or verification service was invoked.';
    writes='Only this R1 directory';descendants_created=0
  })
  Write-NewJson 'TOOL_STATUS.json' ([pscustomobject]@{
    reviewer='R1';recorded_utc=$utc;tool_failures=@();mathematical_rejections_from_tool_failure=@();
    successful_operations=@('Bounded UTF-8 packet reading','SHA256 and byte-count verification','Append-only read ledger','New R1 report/artifact creation');
    mathematical_computation='Analytic reconstruction only; no numerical or exact-arithmetic program used';
    service='NOT_SUBMITTED';formalization='NOT_FORMALIZED';descendants_created=0;owned_requests_pending=0;
    forbidden_api_calls=@();packet_edits=0;peer_file_reads=0
  })
  $artifacts=@(Get-ChildItem -LiteralPath $reviewRoot -File | Sort-Object Name | ForEach-Object {Describe-File $_.FullName $_.Name})
  $inputs=@($scope | ForEach-Object {[pscustomobject]@{path=$_.path;bytes=$_.bytes;sha256=$_.sha256}})
  $report=@($artifacts|Where-Object{$_.path -eq 'INITIAL_REPORT.md'})[0]
  Write-NewJson 'INITIAL_BINDING.json' ([pscustomobject]@{
    binding_version=1;reviewer='R1';stage='T033/CB-7H-01';frozen_utc=[DateTime]::UtcNow.ToString('o');
    reviewed_object='Complete S1-S3/F1-F2 chain plus actual-source supplement';packet_path=$packet;
    input_files=$inputs;initial_report=$report;review_artifacts=$artifacts;
    all_payload_hashes_and_lengths_match=$true;all_checksum_entries_match=$true;
    all_input_lines_semantically_read=$true;peer_or_adjudication_exposure_before_initial_freeze=$false;
    service='NOT_SUBMITTED';formalization='NOT_FORMALIZED';acceptance_vote=$null;
    reviewer_authored_carrying_repair=$false;descendants_created=0;owned_requests_pending=0;
    append_only_note='Initial report and supporting artifacts are frozen here; later additions must use new filenames and do not inherit this assessment.'
  })
  $sumLines=@(Get-ChildItem -LiteralPath $reviewRoot -File | Sort-Object Name | ForEach-Object {((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.Name)})
  $sumBytes=[Text.Encoding]::UTF8.GetBytes(($sumLines -join "`n")+"`n")
  $sumStream=[IO.File]::Open((Join-Path $reviewRoot 'CHECKSUMS.sha256'),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
  try {$sumStream.Write($sumBytes,0,$sumBytes.Length)} finally {$sumStream.Dispose()}
  [pscustomobject]@{input_files=$scope.Count;full_read_files=$scope.Count;input_payloads_matching=15;initial_report_sha256=$report.sha256;frozen_utc=$utc;descendants=0;pending_owned_requests=0} | ConvertTo-Json
} catch {
  Add-Content -LiteralPath (Join-Path $reviewRoot 'TOOL_FAILURES.jsonl') -Encoding utf8 -Value ([pscustomobject]@{utc=[DateTime]::UtcNow.ToString('o');operation='finalize_initial';error=$_.Exception.Message} | ConvertTo-Json -Compress)
  throw
}
