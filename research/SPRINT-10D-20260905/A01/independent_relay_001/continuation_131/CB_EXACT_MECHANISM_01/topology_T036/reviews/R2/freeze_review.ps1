$ErrorActionPreference='Stop'
$workspace=[IO.Path]::GetFullPath((Get-Location).Path)
$reviewDir=Join-Path $workspace 'results/c018_topology/T036/reviews/R2'
$packetDir=Join-Path $workspace 'results/c018_topology/T036/review_packet002'
$bindingPath=Join-Path $reviewDir 'HASH_BINDING.json'
if(Test-Path -LiteralPath $bindingPath){throw 'Initial binding already exists; do not overwrite a frozen review.'}
$expectedManifestHash='b1daadd48b810648ed9673ec673607fed1e34b4770613bf43b368b8492954ec4'
$manifestPath=Join-Path $packetDir 'FROZEN_BINDING.json'
$actualManifestHash=(Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($actualManifestHash -ne $expectedManifestHash){throw 'Frozen manifest mismatch.'}
$manifest=Get-Content -Raw -LiteralPath $manifestPath | ConvertFrom-Json
$events=@(Get-Content -LiteralPath (Join-Path $reviewDir 'READ_EVENTS.jsonl') | ForEach-Object {$_ | ConvertFrom-Json})
$evidence=@()
$allEntries=@([pscustomobject]@{packet_path='FROZEN_BINDING.json';sha256=$expectedManifestHash;bytes=2538;source=$null})+@($manifest.files)
foreach($entry in $allEntries){
  $path=Join-Path $packetDir $entry.packet_path
  $actualHash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  $actualBytes=(Get-Item -LiteralPath $path).Length
  if($actualHash -ne $entry.sha256 -or $actualBytes -ne $entry.bytes){throw ('Frozen evidence mismatch: '+$entry.packet_path)}
  $relativePath='results/c018_topology/T036/review_packet002/'+$entry.packet_path
  $reads=@($events | Where-Object {$_.path -eq $relativePath})
  $full=@($reads | Where-Object {$_.scope -eq 'FULL'})
  $scope=if($full.Count -gt 0){'FULL'}elseif($reads.Count -gt 0){'PARTIAL'}else{'UNREAD'}
  $ranges=@($reads | ForEach-Object {[ordered]@{start_line=$_.start_line;end_line=$_.end_line;read_at_utc=$_.read_at_utc}})
  $evidence += [ordered]@{
    packet_path=$entry.packet_path; bytes=$actualBytes; sha256=$actualHash;
    content_scope=$scope; content_ranges=$ranges;
    total_lines=if($reads.Count -gt 0){$reads[0].total_lines}else{$null};
    hash_recomputed_at_freeze=$true;
    provenance_source_path=$entry.source;
    provenance_source_separately_read=$false;
    use=if($entry.packet_path -like 'priors/C066*'){'Optional; content unread; no mathematical use'}elseif($entry.packet_path -like 'priors/C084*'){'Full targeted prior comparison; not a donor-matching premise'}elseif($entry.packet_path -eq 'FROZEN_BINDING.json'){'Identity/provenance metadata only'}else{'Declared object or supplied carrying proof/scope'}
  }
}
if(@($evidence | Where-Object {$_.content_scope -eq 'FULL'}).Count -ne 8){throw 'Required full coverage is not present in the read log.'}
$scopeLines=@(
  '# R2 actual read scope',
  '',
  'All evidence paths below are relative to results/c018_topology/T036/review_packet002. FULL means the entire text was displayed and read; UNREAD means no mathematical content was read. Hash-only access is explicitly distinguished from content coverage.',
  '',
  '| File | Content coverage | Actual line ranges | Bytes | Actual SHA256 |',
  '|---|---|---|---:|---|'
)
foreach($item in $evidence){
  $rangeText=if($item.content_scope -eq 'UNREAD'){'None; all content UNREAD (hash-only)'}else{($item.content_ranges | ForEach-Object {('{0}-{1} of {2}' -f $_.start_line,$_.end_line,$item.total_lines)}) -join '; '}
  $scopeLines += ('| {0} | {1} | {2} | {3} | {4} |' -f $item.packet_path,$item.content_scope,$rangeText,$item.bytes,$item.sha256)
}
$scopeLines += @(
  '',
  'There are no partial-content files in this review. The current proof was also read in full in the first concurrent batch; its later sequential full read supplies the durable log entry. See EXPOSURE.md for the actual logging omission and reread, without fabricated coverage.',
  '',
  'C033 content 1-150 includes the statement, all local PDE facts, the entire signed finite-order proof, tangent-sheet lemma, both parallel orientations, common-patch propagation, transverse-set topology, and rational-angle proof. C084 content 1-35 and 1-135 includes its complete selected statement and all seven proof lemmas. C066 is optional and wholly unread.',
  '',
  'All original source paths named by the packet manifest are UNREAD as separate filesystem files. The complete C033 and C084 texts used are their actual frozen packet copies. No broader-history original, author draft, review, or verdict was inspected. No additional carrying proof was needed from an unstaged or unread path.',
  '',
  'READ_EVENTS.jsonl is the chronological record of successfully logged display reads with UTC timestamps and hashes. It is not a substitute for the conversation tool transcript. HASH_BINDING.json records exact evidence identity, ranges, provenance strings, and initial report binding.'
)
$utf8=[Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText((Join-Path $reviewDir 'READ_SCOPE.md'),($scopeLines -join "`n")+"`n",$utf8)
$outputNames=@('INITIAL_REPORT.md','READ_SCOPE.md','EXPOSURE.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','READ_EVENTS.jsonl','read_evidence.ps1','freeze_review.ps1')
$outputs=@()
foreach($name in $outputNames){
  $outputPath=Join-Path $reviewDir $name
  $outputs += [ordered]@{path=$name;bytes=(Get-Item -LiteralPath $outputPath).Length;sha256=(Get-FileHash -LiteralPath $outputPath -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$initial=@($outputs | Where-Object {$_.path -eq 'INITIAL_REPORT.md'})[0]
$binding=[ordered]@{
  schema='r2-independent-initial-review-binding-v1';
  frozen_at_utc=[DateTime]::UtcNow.ToString('o');
  review_role='T036/R2 fresh NONAUTHOR cold reviewer';
  review_directory='results/c018_topology/T036/reviews/R2';
  packet_directory='results/c018_topology/T036/review_packet002';
  expected_frozen_binding_sha256=$expectedManifestHash;
  actual_frozen_binding_sha256=$actualManifestHash;
  initial_report=$initial;
  first_missing_implication='NONE';
  mathematical_finding='Complete declared implication established by supplied proof; no carrying gap found';
  terminal_verdict='CHECKPOINT';
  peer_or_service_verdict_exposure_before_freeze=$false;
  author_live_outputs_or_root_steering_inspected=$false;
  extra_carrying_proof_or_self_accepted_repair=$false;
  model_requested='gpt-6-astra'; reasoning_effort_requested='ultra'; fork_context_requested=$false;
  actual_backend='UNKNOWN';
  evidence=$evidence; outputs=$outputs;
  checksum_note='CHECKSUMS.sha256 covers this binding and all named outputs; the checksum file does not contain its own hash.';
  acceptance_note='Identity binding only. No service/root acceptance, claim promotion, or stage closure is asserted.'
}
[IO.File]::WriteAllText($bindingPath,($binding | ConvertTo-Json -Depth 12)+"`n",$utf8)
$checksumNames=$outputNames+@('HASH_BINDING.json')
$checksumLines=@()
foreach($name in $checksumNames){
  $hash=(Get-FileHash -LiteralPath (Join-Path $reviewDir $name) -Algorithm SHA256).Hash.ToLowerInvariant()
  $checksumLines += $hash+'  '+$name
}
[IO.File]::WriteAllText((Join-Path $reviewDir 'CHECKSUMS.sha256'),($checksumLines -join "`n")+"`n",$utf8)
[ordered]@{
  frozen_at_utc=$binding.frozen_at_utc;
  initial_report_sha256=$initial.sha256;
  hash_binding_sha256=(Get-FileHash -LiteralPath $bindingPath -Algorithm SHA256).Hash.ToLowerInvariant();
  full_content_files=8; partial_content_files=0; unread_content_files=2;
  all_frozen_manifest_entries_match=$true;
  first_missing_implication='NONE';
  writes_confined_to='results/c018_topology/T036/reviews/R2'
} | ConvertTo-Json
