$ErrorActionPreference='Stop'
$base=Join-Path (Get-Location) 'results/c018_topology/T025'
$enc=[Text.UTF8Encoding]::new($false)
$updates=[ordered]@{}
$updates['RESULT.md']=@'

## Bound wording and provenance qualification

Read this result with ERRATA_AND_FINAL_QUALIFICATIONS.md. Packet005 PROOF_D line28 has the noncarrying overbroad sentence explicitly qualified by BOTH final reports: plane annihilation follows for every polynomial after subtracting R(e3); global evenness supplies real differential coefficients. The original packet and reports are unchanged, and no replacement proof is claimed reviewed. “No global D1 promotion” above means no general original-target conclusion: A and D retain their precise scoped rigidity conclusions at independent informal audit level. The runtime-path support originated from ROOT, not a new human authorization.
'@
$updates['STATEMENT.md']=@'

Companion qualification: ERRATA_AND_FINAL_QUALIFICATIONS.md records the already reviewed noncarrying sentence in PROOF_D line28. No theorem statement or hypothesis changes. Packet005 remains the exact selected proof object.
'@
$updates['PROOF.md']=@'

Read PROOF_D with ERRATA_AND_FINAL_QUALIFICATIONS.md: its line28 blanket final sentence is narrowed to real differential coefficients, not plane annihilation. Both final independent reports explicitly checked this distinction. No corrected proof copy is substituted and no changed proof bytes inherit review.
'@
$updates['DEPENDENCY_SCOPE.md']=@'

Final editorial/provenance record: ERRATA_AND_FINAL_QUALIFICATIONS.md is separately bound. Its D line28 clarification was already reconstructed in both packet005 reports; no carrying dependency or conclusion changes. The installed Python path came from the ROOT coordinator's execution-support005 and visible forwarding lineage. Reviewer wording based on an incoming “user” channel does not change that origin. No public fulltext or private model-event corpus is included.
'@
$updates['RESUME.md']=@'

Read ERRATA_AND_FINAL_QUALIFICATIONS.md before reusing packet005. Both current reports have actually returned, been FULL read and adjudicated in records/FINAL_LEAD_ADJUDICATION.md, and both normal-close returns exist. The shared noncarrying wording issue is disclosed; the reviewed packet remains byte-exact. No new review or corrected packet is pending.
'@
$updates['TASK_TO_RESULT.md']=@'

Provenance correction: execution-support005 was ROOT-authored operational information, not a new human authorization. The independent reviewers' phrase “user supplied” referred to their incoming channel. ROOT007/009 supplied author mathematical proposals independently reconstructed by the lead and separately reviewed in packets004/005; ROOT008/010 supplied scope/closeout steering. None was a nonauthor review. Exact root-note aliases and request lineage are retained.
'@
$updates['COMPUTATION_ACCOUNT.md']=@'

## Final reviewer and packaging accounting

The earlier sentence leaving reviewer computation pending is now resolved by records/REVIEW_COMPUTATION_ACCOUNT.md and records/MATH_ALIAS_BINDINGS_FINAL.json. R1's unqualified python command produced process9009/tool exit1 with no calculation output; its successful small exact rational checks used BigInt JavaScript. R2's initial unqualified Python request failed, its JavaScript check succeeded, and its later tiny Fraction script used the already installed explicit executable supplied by ROOT. No interpreter installation, configuration edit or denial bypass occurred. Packet003 Python use was text/hash inspection; packets004/005 introduced no new mathematical computation. Exact scripts and actual outputs remain local with byte-identical mathematical text aliases. These checks cover only named finite identities; all-mode and nonlinear arguments remain analytic proof.

There are five preserved packet versions, not merely the two early packets mentioned above. No new public or theorem-service query, model test, floating solve or proof-service call was made during reviews/closeout. The final lead operations are bounded full-file reads, local append-only documentation, hash/integrity checks and actual native normal-close calls. The failed root010 lookup and truncated R1 display are recorded in records/FINAL_READ_AND_TOOL_SCOPE.md; their read scope was subsequently completed. All actual computation failures remain distinct from mathematical rejection.
'@
$updates['ROLE_EXPOSURE.md']=@'

## Final version and exposure resolution

The same two independent contexts produced packet002 first reports, packet003 repair addenda, packet004 C reports and packet005 D reports. Each new packet was dispatched only after BOTH preceding reports were frozen. Their own prior reports were unavoidable context; no peer report, root mathematical conclusion or service verdict was supplied as a premise. Source metadata inside each allowed packet was disclosed. The current complete A/B/C/D corpus was reread by both; actual exact read/hash/exposure records are in their directories.

All five contexts now have completed statuses and actual normal-close returns. ROOT execution-support005 is the origin of the neutral executable-path message; it was not a new human authorization. No corrected proof is frozen after packet005. The shared wording qualification is recorded separately and was already analyzed by each independent reviewer. No further owned review request is pending.
'@
foreach($n in @('CONSTRUCTION_AND_RIGIDITY_COMPARISON.md','ACTUAL_DERIVATION.md','NEAREST_PRIORS_AND_INCREMENT.md','ATTEMPTS_AND_FAILURES.md','ROUTE_SELF_REVIEW.md','FULL_PHYSICS_AND_TOPOLOGY.md')){
$updates[$n]=@'

## Final packet005 status (append-only)

Any earlier “pending” review status in this working record is historical. Both complete packet005 reports have returned, were FULL read and adjudicated, and both reviewers were normally closed. The exact selected object and all prior packets remain unchanged. The shared noncarrying PROOF_D line28 qualification and ROOT execution-support provenance are bound separately in ERRATA_AND_FINAL_QUALIFICATIONS.md. No carrying mathematical gap was found within the scoped A-D dependency boundary. Service NOT_SUBMITTED; NOT_FORMALIZED. D adds a signed mechanism on the same family, not a new geometric neighborhood. CB/SC remain UNRESOLVED. RESULT.md states the single first original-target gap and next decision; no C121 is launched.
'@
}
$records=@()
foreach($n in $updates.Keys){
 $p=Join-Path $base $n
 $old=[IO.File]::ReadAllBytes($p)
 $oldHash=(Get-FileHash -LiteralPath $p).Hash.ToLower()
 $extra=$enc.GetBytes([Environment]::NewLine+$updates[$n]+[Environment]::NewLine)
 $joined=[byte[]]::new($old.Length+$extra.Length)
 [Array]::Copy($old,0,$joined,0,$old.Length)
 [Array]::Copy($extra,0,$joined,$old.Length,$extra.Length)
 [IO.File]::WriteAllBytes($p,$joined)
 $records+=[ordered]@{path=$n;old_bytes=$old.Length;old_sha256=$oldHash;new_bytes=$joined.Length;new_sha256=(Get-FileHash -LiteralPath $p).Hash.ToLower();old_prefix_preserved=$true}
}
$out=Join-Path $base 'records/FINAL_APPEND_QUALIFICATION_BINDING.json'
if(Test-Path -LiteralPath $out){throw 'Append binding already exists; do not rerun'}
[IO.File]::WriteAllText($out,([ordered]@{utc=[DateTime]::UtcNow.ToString('o');purpose='Final status/provenance and already reviewed noncarrying qualification; no frozen proof edits';files=$records}|ConvertTo-Json -Depth 10),$enc)
$records|Select-Object path,old_bytes,new_bytes
