$ErrorActionPreference='Stop'
$reviewDir=$PSScriptRoot
function Write-NewText([string]$Name,[string]$Text){
  $stream=[IO.File]::Open((Join-Path $reviewDir $Name),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
  try{$data=[Text.UTF8Encoding]::new($false).GetBytes($Text);$stream.Write($data,0,$data.Length)}finally{$stream.Dispose()}
}
function Write-NewJson([string]$Name,$Value){Write-NewText $Name ($Value|ConvertTo-Json -Depth 16)}
function File-Record([string]$Path){
  $item=Get-Item -LiteralPath $Path
  [ordered]@{path=$item.Name;bytes=$item.Length;sha256=(Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$initial=Get-Content -LiteralPath (Join-Path $reviewDir 'BYTE_CHECK_INITIAL.json') -Raw|ConvertFrom-Json
$final=Get-Content -LiteralPath (Join-Path $reviewDir 'BYTE_CHECK_FINAL.json') -Raw|ConvertFrom-Json
if(-not $initial.all_declared_byte_checks_pass -or -not $final.all_declared_byte_checks_pass){throw 'Input byte verification failed.'}
if($initial.files.Count -ne $final.files.Count){throw 'Packet file inventory changed.'}
foreach($f in $final.files){
  $old=@($initial.files|Where-Object path -eq $f.path)
  if($old.Count -ne 1 -or $old[0].sha256 -ne $f.sha256 -or $old[0].bytes -ne $f.bytes){throw ('Packet changed: '+$f.path)}
}
$reads=@{
  'FROZEN_BINDING.json'=@(@{start=1;end=90;chunk='236951'})
  'CHECKSUMS.sha256'=@(@{start=1;end=15;chunk='236951'})
  'READ_ORDER_AND_SCOPE.md'=@(@{start=1;end=9;chunk='236951'})
  'STATEMENT.md'=@(@{start=1;end=46;chunk='236951'})
  'STATEMENT_SUPPLEMENT_001.md'=@(@{start=1;end=11;chunk='236951'})
  'DEPENDENCIES.md'=@(@{start=1;end=18;chunk='236951'})
  'PROOF_S_MOMENT.md'=@(@{start=1;end=190;chunk='ceb7f0'},@{start=191;end=366;chunk='e6e212'})
  'PROOF_S_SOURCE_CHAIN.md'=@(@{start=1;end=115;chunk='097b52'})
  'PROOF_F_SETUP.md'=@(@{start=1;end=87;chunk='257969'})
  'PROOF_F_MAIN.md'=@(@{start=1;end=110;chunk='fe3a77'},@{start=111;end=205;chunk='a10c20'},@{start=206;end=292;chunk='371d63'})
  'PROOF_F_COST_AND_LOCAL_FIELD.md'=@(@{start=1;end=58;chunk='e1b3cc'})
  'PROOF_F_RAW_NORMAL_SOURCE.md'=@(@{start=1;end=21;chunk='e1b3cc'})
  'DEP_FULL_SPHERE_SPACES_AND_FORWARD.md'=@(@{start=1;end=120;chunk='8a4c84'},@{start=121;end=232;chunk='dfeeb3'})
  'DEP_COMPLETE_FLUX_RECIPROCITY.md'=@(@{start=1;end=110;chunk='7815de'},@{start=111;end=204;chunk='989f68'})
  'DEP_C090_C091.md'=@(@{start=1;end=100;chunk='0562c1'},@{start=101;end=200;chunk='6c59b9'},@{start=201;end=285;chunk='b25dd2'},@{start=286;end=370;chunk='d0222d'},@{start=371;end=471;chunk='cc55bb'})
  'CLAIM_DIFFERENCE.md'=@(@{start=1;end=11;chunk='bc43e3'})
  'SOURCE_COPY_BINDING.json'=@(@{start=1;end=44;chunk='bc43e3'})
}
$uses=@{
  'DEP_FULL_SPHERE_SPACES_AND_FORWARD.md'='Full semantic read; carrying sections 1-2 for full trace scales and kernel interpolation, section 6 for actual exterior forward and remote kernel estimates, section 7 physical identification. Axial Toeplitz theorem not imported.'
  'DEP_COMPLETE_FLUX_RECIPROCITY.md'='Full semantic read; carrying sections 4 and 6 for full Hermitian flux and bilinear reciprocity/actual angular family. Axial Hilbert-matrix radiation bound and scalar estimates not imported as transverse estimates.'
  'DEP_C090_C091.md'='Full semantic read; complete reproduced C090 forward inverse, smooth graph variation, own-side regularity and reciprocal formula reconstructed for carrying use. C091 exact azimuthal/factorial/nonlinear amplitude chain reconstructed for inspected-prior limitation, not a premise of S1/S2/F1.'
  'CLAIM_DIFFERENCE.md'='Full semantic read as scope/comparison proposal, not a novelty verdict.'
  'SOURCE_COPY_BINDING.json'='Full metadata read; upstream paths were not opened and external source-copy provenance not independently verified.'
}
$readRecords=@(foreach($f in $final.files){
  if(-not $reads.ContainsKey($f.path)){throw ('No read record: '+$f.path)}
  $next=1
  $ranges=@(foreach($r in $reads[$f.path]){
    if($r.start -ne $next -or $r.end -lt $r.start){throw ('Read gap or overlap: '+$f.path)}
    $next=$r.end+1
    [ordered]@{first_line=$r.start;last_line=$r.end;status='FULL';tool='exec_command via functions.exec';tool_chunk_id=$r.chunk;output_truncated=$false}
  })
  if($next -ne $f.lines+1){throw ('Read range does not cover file: '+$f.path)}
  [ordered]@{path=$f.path;bytes=$f.bytes;lines=$f.lines;sha256=$f.sha256;status='FULL';full_ranges=$ranges;partial_ranges=@();unread_ranges=@();semantic_read=$true;hash_only_read=$false;usage=if($uses.ContainsKey($f.path)){$uses[$f.path]}else{'Complete declared statement/proof or administrative freeze boundary read as specified in INITIAL_REPORT.md'}}
})
$scope=[ordered]@{
  role='R2';stage='c018_topology/T033 / CB-7H-01';packet=$final.packet;recorded_utc=[DateTime]::UtcNow.ToString('o')
  method='Full numbered Get-Content reads in bounded chunks; mathematical semantic reconstruction in this context. Hash verification is separate and is not evidence of semantic reading.'
  all_declared_files_read_in_full=$true;all_six_proof_files_read_in_full=$true;all_three_dependency_originals_read_in_full=$true;truncation_detected=$false;truncation_repairs_needed=@()
  initial_byte_check_utc=$initial.utc;final_byte_check_utc=$final.utc;input_bytes_unchanged=$true;files=$readRecords
  outside_packet_mathematical_files_read=@();other_review_directories_read=@()
  referenced_but_unread=@(
    [ordered]@{item='Upstream source paths listed in SOURCE_COPY_BINDING.json';status='UNREAD';actual_upstream_hash='NOT_MEASURED';reason='Review binds the copied exact inputs; no upstream provenance read was needed or claimed'}
    [ordered]@{item='phase037 and other unprovided historical shielding materials';status='UNREAD';actual_hash='NOT_MEASURED';reason='No full-corpus novelty or old shielding theorem imported'}
    [ordered]@{item='Public papers cited for method provenance in copied C090';status='UNREAD';actual_hash='NOT_MEASURED';reason='Needed forward arguments reproduced locally; no paper theorem imported'}
    [ordered]@{item='Peer, early-Q, ROOT and M adjudication reports';status='UNREAD';actual_hash='NOT_MEASURED';reason='Cold-review exclusion explicitly preserved'}
  )
}
Write-NewJson 'READ_SCOPE.json' $scope
$report=File-Record (Join-Path $reviewDir 'INITIAL_REPORT.md')
$artifacts=@(Get-ChildItem -LiteralPath $reviewDir -File|Sort-Object Name|ForEach-Object{File-Record $_.FullName})
$binding=[ordered]@{
  schema='R2_INITIAL_BINDING_1';frozen_utc=[DateTime]::UtcNow.ToString('o');role='R2';object='T033 final_candidate002 S1-S3/F1-F2 plus actual-source supplement';report=$report
  frozen_input_directory=$final.packet;frozen_inputs=@($final.files|ForEach-Object{[ordered]@{path=$_.path;bytes=$_.bytes;lines=$_.lines;sha256=$_.sha256}})
  all_15_declared_content_hashes_and_sizes_match_manifests=$true;all_17_packet_files_unchanged_since_first_check=$true
  review_artifacts_before_binding=$artifacts
  semantic_read_scope='All 17 files FULL; all six PROOF files and all three DEP originals fully read and used dependencies independently reconstructed'
  peer_reviews_read_before_freeze=@();reviewer_authored_replacement_carrying_proof=$false
  mathematical_input_edits=@();report_prefix_preservation_note='Output typesetting clarification appended before this freeze; original prefix retained. See OUTPUT_FORMAT_NOTE_001.json.'
  service_state='NOT_SUBMITTED';formalization='NOT_FORMALIZED';backend_identity='UNKNOWN';descendants=@();pending_owned_requests=@()
  acceptance_boundary='Native independent reconstruction only; not fresh-service, formal, root adjudication or publication acceptance'
}
Write-NewJson 'INITIAL_BINDING.json' $binding
$completion=[ordered]@{
  completed_utc=[DateTime]::UtcNow.ToString('o');role='R2';initial_report_complete=$true;whole_chain_reconstructed=$true;inputs_unchanged=$true
  report=$report;initial_binding=File-Record (Join-Path $reviewDir 'INITIAL_BINDING.json');read_scope=File-Record (Join-Path $reviewDir 'READ_SCOPE.json');exposure=File-Record (Join-Path $reviewDir 'EXPOSURE.json')
  first_unsupported_line_within_declared_object='NONE found';genuine_candidate_error_found=$false;missing_carrying_proof_found=$false
  limitations='Scoped sphere/source and escaping disconnected finite-ball results; original CB/SC unresolved; no claimed global novelty or external acceptance'
  descendants=@();pending_owned_requests=@();service_state='NOT_SUBMITTED';formalization='NOT_FORMALIZED';return_normally=$true;background_work_promised=$false
}
Write-NewJson 'REVIEW_COMPLETION.json' $completion
$checksumLines=@(Get-ChildItem -LiteralPath $reviewDir -File|Where-Object Name -ne 'CHECKSUMS.sha256'|Sort-Object Name|ForEach-Object{(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.Name})
Write-NewText 'CHECKSUMS.sha256' (($checksumLines -join "`n")+"`n")
[ordered]@{frozen_utc=$binding.frozen_utc;input_files=$final.files.Count;full_semantic_reads=$readRecords.Count;report_sha256=$report.sha256;binding_sha256=$completion.initial_binding.sha256;checksum_entries=$checksumLines.Count;descendants=0;pending_owned_requests=0;service='NOT_SUBMITTED'}|ConvertTo-Json
