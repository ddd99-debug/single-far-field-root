$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location) 'results/c018_topology/T025'
$enc=[Text.UTF8Encoding]::new($false)
foreach($n in @('FINAL_READY.json','CHECKSUMS.sha256','records/FINAL_INTEGRITY007.json','records/FINAL_CLOSEOUT_BINDING.json')){
 if(Test-Path -LiteralPath (Join-Path $stage $n)){throw ('Seal destination already exists: '+$n)}
}
function Hash([string]$p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
function StagePath([string]$rel){
 $p=[IO.Path]::GetFullPath((Join-Path $stage $rel))
 if(-not $p.StartsWith($stage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw ('Path outside current stage '+$rel)}
 $p
}
function Record-New([string]$rel,$value){
 $p=StagePath $rel
 if(Test-Path -LiteralPath $p){throw ('Immutable record exists '+$rel)}
 [IO.File]::WriteAllText($p,($value|ConvertTo-Json -Depth 16)+[Environment]::NewLine,$enc)
}
$fail=@();$checks=0;$packetChecks=@();$reviewChecks=0;$aliasChecks=0
$expectedPackets=[ordered]@{
 'review_packet002'='e1e9e473c8d46ab6337316098216048f8f5399ecc4057aab81b870b07cf76e7c'
 'review_packet003'='5b592c2d3c77cc7aee8f1c65eb3c270d68e29092ca4a12b64ac122f10fd312ac'
 'review_packet004'='25ea41fc9f6cab0620a01372a186e66336131ced6fd84816244bd4fe6a4d3b3d'
 'review_packet005'='3e3247b3a9731deef8e2eec43ee03a1d09a36443db21f9a2992819c516660d5c'
}
foreach($name in $expectedPackets.Keys){
 $bindPath=StagePath ($name+'/BINDING.json')
 if((Hash $bindPath) -ne $expectedPackets[$name]){$fail+=('Packet binding changed '+$name)}
 $b=Get-Content -LiteralPath $bindPath -Raw|ConvertFrom-Json
 $count=0
 foreach($f in $b.files){
  $p=StagePath ($name+'/'+$f.name)
  if((Get-Item -LiteralPath $p).Length -ne $f.bytes -or (Hash $p) -ne $f.sha256){$fail+=('Packet member changed '+$name+'/'+$f.name)}
  $checks++;$count++
 }
 $packetChecks+=[ordered]@{packet=$name;binding_sha256=(Hash $bindPath);members=$count}
}
$p1=[ordered]@{
 'STATEMENT.md'='1cc062d8efbe6f3f72f1cd5cf49e41b106f60a6cf95d59b5135b6dcd46870d11'
 'PROOF.md'='976996e688ac20507c861adc47dceb4741784652f9a758cc3328f75a9ebcf943'
 'DEPENDENCIES_AND_DELTA.md'='70b577e7ccf5996e6816ff7202c4aed4e5039e24778c6956e89c023ea0a86ff7'
}
foreach($n in $p1.Keys){if((Hash (StagePath ('review_packet001/'+$n))) -ne $p1[$n]){$fail+=('Packet001 member changed '+$n)};$checks++}
foreach($manifest in (Get-ChildItem -LiteralPath (StagePath 'reviews') -Recurse -File -Filter '*.sha256')){
 foreach($line in (Get-Content -LiteralPath $manifest.FullName)){
  if(-not $line.Trim()){continue}
  if($line -notmatch '^([A-Fa-f0-9]{64})\s+\*?(.+)$'){throw ('Unparsed checksum '+$manifest.Name)}
  $h=$Matches[1].ToLower();$rel=$Matches[2]
  $p=[IO.Path]::GetFullPath((Join-Path $manifest.DirectoryName $rel))
  if(-not $p.StartsWith($stage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Reviewer manifest path escaped stage'}
  if((Hash $p) -ne $h){$fail+=('Review artifact changed '+$p)}
  $reviewChecks++
 }
}
$aliases=Get-Content -LiteralPath (StagePath 'records/MATH_ALIAS_BINDINGS_FINAL.json') -Raw|ConvertFrom-Json
foreach($a in $aliases){
 if((Hash (StagePath $a.source)) -ne $a.source_sha256 -or (Hash (StagePath $a.alias)) -ne $a.alias_sha256 -or $a.alias_sha256 -ne $a.source_sha256){$fail+=('Mathematical alias changed '+$a.alias)}
 $aliasChecks++
}
if((Hash (StagePath 'authors/B/computation/EXPLORATORY_BESSEL_RETURN.jsonl')) -ne '6cd62def207e56f1bf3e6fc83a2c740f94f8cc60d3854c1632a27b8bbb0d970c' -or (Hash (StagePath 'records/B_EXPLORATORY_BESSEL_RETURN.txt')) -ne '6cd62def207e56f1bf3e6fc83a2c740f94f8cc60d3854c1632a27b8bbb0d970c'){$fail+='Exploratory mathematical text alias mismatch'}
$aliasChecks++
$appended=Get-Content -LiteralPath (StagePath 'records/FINAL_APPEND_QUALIFICATION_BINDING.json') -Raw|ConvertFrom-Json
foreach($f in $appended.files){
 $p=StagePath $f.path
 $bytes=[IO.File]::ReadAllBytes($p)
 $prefix=[byte[]]::new([int]$f.old_bytes)
 [Array]::Copy($bytes,0,$prefix,0,$prefix.Length)
 $sha=[Security.Cryptography.SHA256]::Create()
 try{$prefixHash=[BitConverter]::ToString($sha.ComputeHash($prefix)).Replace('-','').ToLower()}finally{$sha.Dispose()}
 if($prefixHash -ne $f.old_sha256 -or (Hash $p) -ne $f.new_sha256){$fail+=('Append/prefix binding mismatch '+$f.path)}
}
$closeRows=@()
foreach($role in @('A','B','C','R1','R2')){
 $argsPath=StagePath ('prompt_lineage/close_'+$role+'_args.json')
 $retPath=StagePath ('prompt_lineage/close_'+$role+'_return.json')
 $ret=Get-Content -LiteralPath $retPath -Raw|ConvertFrom-Json
 if(-not $ret.previous_status.completed){$fail+=('Role not normally closed from completed '+$role)}
 $spawn=Get-Content -LiteralPath (StagePath ('prompt_lineage/spawn_'+$role+'_args.json')) -Raw|ConvertFrom-Json
 if($spawn.model -ne 'gpt-6-astra' -or $spawn.reasoning_effort -ne 'ultra' -or $spawn.fork_context -ne $false){$fail+=('Requested role configuration mismatch '+$role)}
 $closeRows+=[ordered]@{role=$role;args_sha256=(Hash $argsPath);return_sha256=(Hash $retPath);status='COMPLETED_AND_CLOSE_RETURNED'}
}
$request=Get-Content -LiteralPath (StagePath 'REQUEST_RECORD.json') -Raw|ConvertFrom-Json
foreach($r in $request.native_requests){
 if((Hash (StagePath $r.args)) -ne $r.args_sha256 -or (Hash (StagePath $r.return)) -ne $r.return_sha256){$fail+=('Request binding mismatch '+$r.args)}
}
if($request.spawn_count -ne 5 -or $request.owned_roles_pending -ne 0 -or $request.service_issued -ne 0 -or $request.service_pending -ne 0){$fail+='Request count/state inconsistency'}
$inputCheck=Get-Content -LiteralPath (StagePath 'records/FINAL_INPUT_IMMUTABILITY.json') -Raw|ConvertFrom-Json
if($inputCheck.count -ne 1109 -or $inputCheck.failed_count -ne 0){$fail+='Earlier final frozen-input check not clean'}
$large=@(Get-ChildItem -LiteralPath $stage -Recurse -File|Where-Object {$_.Length -ge 1000000}|ForEach-Object {[ordered]@{path=$_.FullName.Substring($stage.Length+1).Replace('\','/');bytes=$_.Length}})
$integrity=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');scope='BYTE_AND_OWNED_PROCESS_ONLY; mathematical adjudication is separate';frozen_packets=$packetChecks;packet_member_checks=$checks;review_artifact_checks=$reviewChecks;math_alias_checks=$aliasChecks;old_document_prefixes_verified=@($appended.files).Count;actual_closes=$closeRows;visible_native_request_count=$request.count;frozen_input_prior_check=[ordered]@{file='records/FINAL_INPUT_IMMUTABILITY.json';sha256=(Hash (StagePath 'records/FINAL_INPUT_IMMUTABILITY.json'));entries=1109;failed=0;no_new_replay=$true};files_at_least_1000000_bytes=$large;failure_count=$fail.Count;failures=$fail;Goal_status='NOT_QUERIED_BY_MATH_LEAD';global_backend_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED'}
Record-New 'records/FINAL_INTEGRITY007.json' $integrity
if($fail.Count){throw ($fail -join [Environment]::NewLine)}
if($large.Count){throw 'Inspect archive-size requirements before readiness'}
$bound=@()
foreach($n in @('RESULT.md','STATEMENT.md','PROOF.md','DEPENDENCY_SCOPE.md','REVIEW_COVERAGE.md','EVIDENCE_STATUS.md','ERRATA_AND_FINAL_QUALIFICATIONS.md','records/FINAL_LEAD_ADJUDICATION.md','records/ROOT_REVIEW_BOUNDARY010.md','reviews/R1/REPORT_PACKET005.md','reviews/R2/REPORT_PACKET005.md','ROLE_REGISTRY.json','REQUEST_RECORD.json','STATE_DELTA.json','RESUME.md','PAUSE.md','records/FINAL_INTEGRITY007.json')){
 $p=StagePath $n
 $bound+=[ordered]@{path=$n;bytes=(Get-Item -LiteralPath $p).Length;sha256=(Hash $p)}
}
Record-New 'records/FINAL_CLOSEOUT_BINDING.json' ([ordered]@{utc=[DateTime]::UtcNow.ToString('o');selected_packet='review_packet005';packet_binding=$expectedPackets['review_packet005'];qualification='Separate already-reviewed noncarrying erratum, no edited proof copy';files=$bound;all_owned_closed=$true;service='NOT_SUBMITTED';formalization='NOT_FORMALIZED';canonical_promotion=$false})
$lines=@()
foreach($f in (Get-ChildItem -LiteralPath $stage -Recurse -File|Sort-Object FullName)){
 $rel=$f.FullName.Substring($stage.Length+1).Replace('\','/')
 if($rel -in @('CHECKSUMS.sha256','FINAL_READY.json')){continue}
 $lines+=((Hash $f.FullName)+'  '+$rel)
}
[IO.File]::WriteAllText((StagePath 'CHECKSUMS.sha256'),($lines -join "`n")+"`n",$enc)
$ready=[ordered]@{problem_id='c018_topology/T025';stage='C120';utc=[DateTime]::UtcNow.ToString('o');same_native_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';safe_to_pause=$true;terminal_verdict='CHECKPOINT';selected_packet='review_packet005';selected_binding_sha256=$expectedPackets['review_packet005'];erratum_sha256=(Hash (StagePath 'ERRATA_AND_FINAL_QUALIFICATIONS.md'));review_R1_sha256=(Hash (StagePath 'reviews/R1/REPORT_PACKET005.md'));review_R2_sha256=(Hash (StagePath 'reviews/R2/REPORT_PACKET005.md'));closeout_binding_sha256=(Hash (StagePath 'records/FINAL_CLOSEOUT_BINDING.json'));checksum_sha256=(Hash (StagePath 'CHECKSUMS.sha256'));checksum_file_count=$lines.Count;checksum_exclusions=@('CHECKSUMS.sha256','FINAL_READY.json');actual_owned_authors=3;actual_owned_reviewers=2;actual_owned_closed=5;owned_pending_requests=0;service_issued=0;service_returned=0;service_pending=0;service='NOT_SUBMITTED';formalization='NOT_FORMALIZED';CB='UNRESOLVED';SC='UNRESOLVED';actual_matching_pair=$false;protected_construction_range_increment=0;D_new_geometric_coverage=$false;proof_scope='A same-axis prolate injectivity; B actual positive-first-matrix shell; C selected-normal higher-flux exclusion; D complete physical axial-space opposed-sign exclusion on same small family';first_open_arrow='Complete distinct nonspheroidal real second zero wall for same actual original-plane response with legal margins';next_decision='Freeze automatic present generator/tested-family continuation at that gap; future explicit static discovery only';Goal_status='NOT_QUERIED_BY_MATH_LEAD; root owns supported pause/readback';Goal_actions=0;Git_actions=0;known_denial_retries=0;backend_identity='UNKNOWN';global_backend_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';automatic_C121=$false;main_turn='Ending normally after this saved safe handoff; no background promise';private_archive_owner='outer root';canonical_promotion=$false}
Record-New 'FINAL_READY.json' $ready
[ordered]@{integrity_failures=$fail.Count;packet_member_checks=$checks;review_artifact_checks=$reviewChecks;math_aliases=$aliasChecks;owned_closed=5;native_requests=$request.count;checksum_files=$lines.Count;safe_to_pause=$true;final_ready_sha256=(Hash (StagePath 'FINAL_READY.json'))}|ConvertTo-Json
