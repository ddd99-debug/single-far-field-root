$ErrorActionPreference='Stop'
$taskRoot=[IO.Path]::GetFullPath((Get-Location).Path)
$utf8=[Text.UTF8Encoding]::new($false)
function Read-Local([string]$relative) {
 $p=[IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
 if(-not $p.StartsWith($taskRoot.TrimEnd('\')+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Outside activation'}
 [IO.File]::ReadAllText($p,[Text.Encoding]::UTF8)
}
$dir=Join-Path $taskRoot 'results/c149/review_002'
if(Test-Path -LiteralPath (Join-Path $dir 'REQUEST.json')){throw 'review_002 already frozen; no overwrite permitted'}
$oldRequestPath=Join-Path $taskRoot 'results/c149/review_001/REQUEST.json'
if((Get-FileHash -LiteralPath $oldRequestPath -Algorithm SHA256).Hash.ToLowerInvariant() -ne '54e8178c95b7694e7e6bf7edaea1e8025566fd49c4f41f295503b8769434aaad'){throw 'Frozen dependency request changed'}
$oldRequest=(Read-Local 'results/c149/review_001/REQUEST.json')|ConvertFrom-Json
$statement=Read-Local 'results/c149/review_002/STATEMENT.md'
$working=Read-Local 'results/c149/PROOF.md'
$start=$working.IndexOf('A completely explicit local contour history')
$stop=$working.IndexOf('## 6. A different attack')
if($start -lt 0 -or $stop -le $start){throw 'Missing translated proof anchors'}
$translation=$working.Substring($start,$stop-$start)
$intro=@'
# C149 review_002 complete proof and actual dependencies

Scope is exactly STATEMENT A-D. This packet includes every consumed source
proof in full. Review_001's correct return is provenance only; reconstruct
its included proof instead of using the return as a premise. The current
main C149 target remains unproved. No native verifier is invoked by this
author, and this packet is for the coordinator alone to submit.

Notation: in the following E1-E10, seam e is fixed and nonzero. It is
independent of epsilon_cap in the endpoint graph (called e in that earlier
proof) and of every old leaf epsilon_j. Root R is independent of phase
sigma. In the translated proof zeta=Re x(B)-r, w=Im x(B), and mu_src is
the actual fixed gauge (24) in the included endpoint proof.

The complete primitive needed for open edge accounting is as follows.
At Y*, q=b_N(a-2b)+s^2, J0=1/(2i),
E(q,b_N,s)=U_sigma(2b+(q-s^2)/b_N,b_N,s), alpha=(s/b_N)db_N-ds.
Then eta=d beta+H, where
beta=-J0 E exp(sigma i kappa R)alpha/(2pi R) and
H=J0 exp(sigma i kappa R)/(2pi)
 {dR wedge[(E_s/b_N)db_N+4E_q alpha]
             +(2R E_q-sigma i kappa E)/b_N db_N wedge ds}.
All derivatives hold the other displayed coordinates fixed. H is
holomorphic through R=0 and closed; beta is used only off R=0. The full
coordinate derivation and the actual fields are in appended E146 section 4,
not inferred from a residue theorem. On the two real negative banks,
R=+iL and R=-iL, its difference is
U_sigma(Z)cosh(kappa L)/(2pi L)((s/h)dh-ds).
This actual value and every H contribution remain on open faces.

'@
$proof=$intro+"`n"+(Read-Local 'results/c149/DERIVATION_002_COMPLETE_BANK_BOUNDARY_AND_CARRYING_CAP.md')+"`n"+(Read-Local 'results/c149/review_002/PROOF_ADDITIONS.md')+"`n# Complete short translated effective-cycle history (working 5B)`n"+$translation
$depPaths=@(
 'results/c149/review_001/PROOF.md',
 'data/c149.refs/E146-04_PROOF_PACKET_004.md',
 'data/c149.refs/COORDINATOR_CUT_FINITE_001.md',
 'data/c149.refs/COORDINATOR_WALL_EDGE_RETRACTION_004.md'
)
$roles=@(
 'Complete endpoint graph proof and all seven fully inline native dependency proofs: physical two-phase Green calibration, original support path, endpoint regularity, original compact-leaf widths and matches, fixed-t original root, and exact fixed-graph incidence. Reconstructed proof, not prior acceptance.',
 'Section 4 full coordinate derivation N10-N14 of the two-term primitive and retained bank charge; section 5 actual exterior cap orientations/calibration is reconstructed in E6-E10. No far transport or maximal-envelope conclusion imported.',
 'Full elementary circular-section coefficient argument, used only to ensure q is not constant on a plane-section oval and a regular new seam can be selected. Its standalone bound is not the outcome.',
 'Complete local inverse coordinate and q-preserving wall retraction, independently reconstructed in E1-E2 for all endpoints including real multiple roots.'
)
$deps=@()
for($i=0;$i -lt $depPaths.Count;$i++) {
 $p=$depPaths[$i];$body=Read-Local $p
 $hash=(Get-FileHash -LiteralPath (Join-Path $taskRoot $p) -Algorithm SHA256).Hash.ToLowerInvariant()
 $deps+=[ordered]@{path=$p;sha256=$hash;bytes=(Get-Item -LiteralPath (Join-Path $taskRoot $p)).Length;read_in_full=$true;consumed=$roles[$i];proof_inline=$body}
 $proof+="`n# Complete dependency: $p`nSHA256: $hash`nConsumed scope: $($roles[$i])`n`n"+$body+"`n"
}
foreach($dep in $oldRequest.dependencies){$deps+=$dep}
[IO.File]::WriteAllText((Join-Path $dir 'PROOF.md'),$proof,$utf8)
$summary=$deps|ForEach-Object{[ordered]@{path=$_.path;sha256=$_.sha256;bytes=$_.bytes;read_in_full=$_.read_in_full;consumed=$_.consumed}}
[IO.File]::WriteAllText((Join-Path $dir 'DEPENDENCIES.json'),($summary|ConvertTo-Json -Depth 8),$utf8)
$request=[ordered]@{
 problem_id='c149';review_id='review_002';request_kind='COORDINATOR_SUBMISSION_ONLY';author_status='FROZEN_CANDIDATE_NOT_ACCEPTED';
 requested_model='gpt-6-astra';reasoning_effort='ultra';service_tier='priority';backend_attestation='UNKNOWN';
 statement=$statement;proof=$proof;dependencies=$deps;
 question='Independently reconstruct exactly A-D: all endpoint root-cover attachments including multiple roots, full finite bank three-chain boundary and retained primitive charges, actual non-T Xi chain and nonzero full-germ period, two-wall compensation, common target balls and short same-Q translated effective-cycle history. Identify the first unsupported implication. No old correct verdict substitutes for a dependency proof. Do not assess this as a claimed full C149 bridge.';
 excluded_scope=@('Full source cover or contour transport through B_dagger','Complete old-zero-atlas novelty','Useful new middle arrival','Actual-gamma G1-G6 as a carrying theorem','Any e->0 limit','Original-pair contradiction','T_QN','General CB','Vanishing or bounded far correction','Lean/Horizon');
 full_input_task=(Read-Local 'data/c149.refs/fixed_input/TASK.md');
 fixed_two_wall_task=(Read-Local 'data/c149.refs/fixed_input/TWO_WALL_TRANSMISSION.md');
 prior_review_provenance=[ordered]@{review_id='review_001';request_sha256='54e8178c95b7694e7e6bf7edaea1e8025566fd49c4f41f295503b8769434aaad';fixed_proof_commit='500bbc7ea0d73cb236f0f217c425aee807d13313';used_as_proof_premise=$false};
 submission_performed=$false;external_theorem_imports=@();author_agents_or_verifiers_invoked=0
}
[IO.File]::WriteAllText((Join-Path $dir 'REQUEST.json'),($request|ConvertTo-Json -Depth 14),$utf8)
$requestHash=(Get-FileHash -LiteralPath (Join-Path $dir 'REQUEST.json') -Algorithm SHA256).Hash.ToLowerInvariant()
$ready='Frozen UTC: '+[DateTime]::UtcNow.ToString('o')+"`nREQUEST_SHA256: "+$requestHash+"`nScope: STATEMENT A-D only. Coordinator alone submits; no author verifier call.`nMain C149 remains CHECKPOINT. Complete finite-range source cover and useful novelty are excluded.`n"
[IO.File]::WriteAllText((Join-Path $dir 'REVIEW_READY'),$ready,$utf8)
$hashes=Get-ChildItem -LiteralPath $dir -File|Where-Object{$_.Name -ne 'CHECKSUMS.sha256'}|Sort-Object Name|ForEach-Object{(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.Name}
[IO.File]::WriteAllText((Join-Path $dir 'CHECKSUMS.sha256'),(($hashes -join "`n")+"`n"),$utf8)
Write-Output $ready
