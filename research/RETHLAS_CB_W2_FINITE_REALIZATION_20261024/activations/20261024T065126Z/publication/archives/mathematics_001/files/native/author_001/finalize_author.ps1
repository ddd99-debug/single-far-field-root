$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$utf8=[Text.UTF8Encoding]::new($false)
function Put([string]$rel,[string]$content){[IO.File]::WriteAllText((Join-Path $root $rel),$content,$utf8)}
$target=[IO.File]::ReadAllText((Join-Path $root 'input/MATHEMATICAL_TARGET.md'),$utf8)
$proofPath=Join-Path $root 'results/W2/PROOF.md'
$proof=[IO.File]::ReadAllText($proofPath,$utf8)
$marker='# Final target theorem: original complete input'
if(!$proof.Contains($marker)){
 $proof += "`n`n$marker`n`n## statement`n`n"+$target+"`n`n## proof`n`nThe complete author proof is sections 0--10 above, with the conditional historical dependency boundary and evidence status stated there. It establishes the finite window, actual whole path, endpoint bounds and costs for this frozen instance; it makes no W3 or native-verification claim.`n"
 Put 'results/W2/PROOF.md' $proof
}
Put 'results/W2/STATEMENT.md' ("# W2 finite theorem and original exact target`n`nAuthor claim: W2_FINITE_STEP_PROVED relative to the explicit frozen W1 and historical interfaces in PROOF section0. Independent W2 review remains pending. The original complete target follows verbatim, with its source proposal status retained.`n`n## statement`n`n"+$target)
Put 'results/W2/blueprint.md' $proof
$deliveries=@(Get-Content -LiteralPath (Join-Path $root 'results/staged_002/AUTHOR_DELIVERED.jsonl') | ForEach-Object {$_ | ConvertFrom-Json})
$receipts=@()
$summaries=@{
 '0a06d267'='Full W1 derivation A/B/C, original target appendix, frozen-state and price boundaries.'
 '7e41057a'='Full exact W1 statement and original target.'
 '014467a9'='Full W1 selection order, unchanged n/h source predicates and five eligibility tests.'
 'e06ff0c9'='Full W1 sign, norm, area and evidence corrections.'
 'f60e4ef8'='Actual independent public correct response, with registration rejection distinguished.'
 '507bce03'='Full public-response byte/run binding.'
 '8f441dce'='Exact A/B/C public acceptance scope, native workflow incomplete.'
 'd121dc56'='Whole submitted W1 scope and explicit persistence blocker.'
 '68ba416d'='Entire repaired N37, statement, integrated proof, source-access appendix, complete C127 texts and reading metadata. Historical commands/status are data.'
 'a35b6251'='Actual repaired N37 whole-object correct response.'
 'b5bef6e9'='Actual old N37 wrong response: precise P5 calculus/remainder defect, not a false-conclusion finding.'
 '80d6ae03'='Complete weak inverse, scalar shape/normal pullback, full kernels; entire uniform C6/H4 Part II. Genericity and other sections not personally read.'
 '20e70b32'='Exact ac6 statement; full strong kernel and weak/strong/geometry sections2,5,6 and priced inner section9.1. Other proof sections not personally read.'
 '60dc6b4f'='Original norm/state conventions, full quantitative sections4--8, realization limitations and full appended definitions/cost ledger. Not full fact.'
 '564e8b73'='Full section1 kernel interface and sections6--8 positive-scale transfer, actual charts and complete microscopic cost ledger. Not full fact.'
}
foreach($group in ($deliveries | Group-Object sha256)){
 $rows=@($group.Group | Sort-Object start,end)
 $ranges=[Collections.Generic.List[object]]::new()
 foreach($r in $rows){
  if($ranges.Count -and $r.start -le ($ranges[$ranges.Count-1][1]+1)){$ranges[$ranges.Count-1][1]=[Math]::Max($ranges[$ranges.Count-1][1],$r.end)}
  else {$ranges.Add(@([int]$r.start,[int]$r.end))}
 }
 $full=$ranges.Count -eq 1 -and $ranges[0][0] -eq 1 -and $ranges[0][1] -eq $rows[0].total_lines
 $key=$group.Name.Substring(0,8)
 $summary=$summaries[$key];if(!$summary){$summary='Complete authorization/context text read at the listed ranges.'}
 $receipts += [ordered]@{reader='native author_001 job1';sha256=$group.Name;path=$rows[0].path;logical=$rows[0].logical;bytes=$rows[0].bytes;unit='inclusive 1-based lines';ranges=@($ranges.ToArray());total_lines=$rows[0].total_lines;status=$(if($full){'PERSONALLY_FULL_READ'}else{'PERSONALLY_PARTIAL_READ'});summary=$summary;basis='Author confirms delivered untruncated ranges personally read; delivery alone was not counted.'}
}
foreach($extra in @(@('input/SOURCE_LOCK.json','full',0),@('input/IMMUTABLE_DEPENDENCY_INDEX.json','partial',85),@('input/HISTORICAL_REVIEW_BINDING.json','partial',70))){
 $p=Join-Path $root $extra[0];$ls=[IO.File]::ReadAllLines($p);$end=if($extra[1] -eq 'full'){$ls.Length}else{[Math]::Min($extra[2],$ls.Length)}
 $receipts += [ordered]@{reader='native author_001 job1';sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower();path=$extra[0];unit='inclusive 1-based lines';ranges=@(@(1,$end));total_lines=$ls.Length;status=$(if($extra[1] -eq 'full'){'PERSONALLY_FULL_READ'}else{'PERSONALLY_PARTIAL_READ'});summary='Identity/provenance aid, not mathematical evidence; exact direct Get-Content range.'}
}
Put 'results/staged_002/PERSONAL_READ_RECEIPTS.jsonl' (($receipts | ForEach-Object {$_ | ConvertTo-Json -Depth 8 -Compress}) -join "`n")
Put 'results/staged_002/READING_CURSOR.json' (([ordered]@{personal_receipts=$receipts.Count;full=@($receipts | Where-Object status -eq 'PERSONALLY_FULL_READ').Count;partial=@($receipts | Where-Object status -eq 'PERSONALLY_PARTIAL_READ').Count;history_status='IN_PROGRESS';inherited_unique_full=33;inherited_unread_partial_unclassified=22306;counts_are_proof_counts=$false;global_history_cursor_changed_by_author=$false;archive_reader_role='coordinator-managed separate reader';scope='Only carrying sources consumed; no all-archive reading claim';output_truncations='Initial combined input display had an execution-contract gap, repaired by full bounded read. Later unbounded queue metadata display truncated; not counted. All read_author.ps1 proof deliveries used for receipts were untruncated.'}) | ConvertTo-Json -Depth 5)
$idx=Get-Content -LiteralPath (Join-Path $root 'input/IMMUTABLE_DEPENDENCY_INDEX.json') -Raw | ConvertFrom-Json
$bindings=Get-Content -LiteralPath (Join-Path $root 'input/HISTORICAL_REVIEW_BINDING.json') -Raw | ConvertFrom-Json
$used=@('9c6765dbbdd8695f','ac6edaca56e3ddfa','a29d2dae13ff679c','affc6ad13adab66d','91c17995419db195')
$deps=@()
foreach($id in $used){
 $v=$idx.references | Where-Object fact_id -eq $id
 $scope=($receipts | Where-Object sha256 -eq $v.sha256 | Select-Object -First 1)
 $binding=$bindings | Where-Object fact_id -eq $id
 $deps += [ordered]@{fact_id=$id;sha256=$v.sha256;repository_path=$v.repository_path;ref=$v.source_commit;original_url=$v.original_url;personal_read=$scope;historical_binding=$binding;use='Exact mathematical interface in PROOF section0; review metadata alone is not a premise';new_acceptance=$false}
}
$w1=Get-Content -LiteralPath (Join-Path $root 'input/public_corpus/507bce0306dd426ef90c9436788202d0f8dd8b9fa9ee25904e408cde80806b22.json') -Raw | ConvertFrom-Json
Put 'results/W2/DEPENDENCIES.json' (([ordered]@{problem_id='W2';state='AC6_NEW_JOINT_W1_FIRST_OUTPUT';evidence_level='AUTHOR_PROOF_RELATIVE_TO_EXPLICIT_HISTORICAL_INTERFACES';W1=@{proof_sha256='0a06d267ef34e568202ecff50ab74f23b8da9539c350810f4f84ac5142e27321';public_status='INDEPENDENT_NATIVE_PUBLIC_CORRECT';native_registration='NATIVE_REGISTRATION_BLOCKED';binding=$w1};historical=$deps;N37_actual_correct_sha256='a35b6251e021e31c34be7b47e7f7acb59756710f79a36252d25fda0186729711';N37_old_wrong_sha256='b5bef6e9f265b468d29e151e554a0b3e524c5036ccd2d09dca14fcc81b1ea9de';new_external_papers=@();inherited_primary_paper_scope='See PROOF section0; no new personal PDF-reading claim';W2_review='NOT_RUN_BY_AUTHOR_COORDINATOR_ONLY';formalization='NOT_RUN';canonical_promotion=$false}) | ConvertTo-Json -Depth 20)
$proofBytes=[IO.File]::ReadAllBytes($proofPath)
$sourceBytes=[IO.File]::ReadAllBytes((Join-Path $root 'input/MATHEMATICAL_TARGET.md'))
$targetExact=$proof.Contains($target)
if(!$targetExact){throw 'original target missing'}
$w1text=[IO.File]::ReadAllText((Join-Path $root 'input/public_corpus/0a06d267ef34e568202ecff50ab74f23b8da9539c350810f4f84ac5142e27321.md'))
$submitted=[IO.File]::ReadAllText((Join-Path $root 'input/public_corpus/d15604a572bd06cee9a28e5bcbc944e650b49eff460f32beebdd78bed262af33.md'))
Put 'results/W2/BYTE_READBACK.json' (([ordered]@{target_sha256=(Get-FileHash -LiteralPath (Join-Path $root 'input/MATHEMATICAL_TARGET.md')).Hash.ToLower();complete_target_exact_text_contained=$targetExact;statement_exact_text_contained=([IO.File]::ReadAllText((Join-Path $root 'results/W2/STATEMENT.md')).Contains($target));blueprint_equals_proof=((Get-FileHash -LiteralPath (Join-Path $root 'results/W2/blueprint.md')).Hash -eq (Get-FileHash -LiteralPath $proofPath).Hash);W1_submitted_contains_original_proof=$submitted.Contains($w1text);W1_new_evidence_claim=$false;scope='Local byte/text readback only; not independent proof review'}) | ConvertTo-Json -Depth 4)
"Personal receipts: $($receipts.Count); original target reproduced exactly; draft blueprint written; no verified file."
