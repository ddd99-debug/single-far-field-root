$ErrorActionPreference = 'Stop'
$taskRoot = [IO.Path]::GetFullPath((Get-Location).Path)
$utf8 = [Text.UTF8Encoding]::new($false)
function Read-Local([string]$relative) {
  $p=[IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
  if (-not $p.StartsWith($taskRoot.TrimEnd('\')+'\',[StringComparison]::OrdinalIgnoreCase)) {throw 'Outside activation'}
  return [IO.File]::ReadAllText($p,[Text.Encoding]::UTF8)
}
$working = Read-Local 'results/c149/PROOF.md'
$start = $working.IndexOf('## 1. The entire real shell')
$stop = $working.IndexOf('## 4. What the collar')
$graph = $working.Substring($start,$stop-$start)
$startI=$working.IndexOf('## 5A. Frozen endpoint graph')
$stopI=$working.IndexOf('## 5B. Pay that local crossing')
$incidence=$working.Substring($startI,$stopI-$startI)
$incidence=$incidence.Replace('The exact' + "`n" + 'candidate repair is the updated whole-source graph (9) or a retained-bank' + "`n" + 'surgery, with the unchanged source margins; the unpaid full interval' + "`n" + 'coverage in section 5 is not resolved by this local calculation.','Moving-source repairs are outside this frozen theorem scope.')
$intro=@'
# Frozen review_001 proof, with complete consumed native dependencies

Only A–C in STATEMENT.md are submitted. This proof does not inherit an old
verdict. All historical texts appended below are supplied for reconstruction,
with their consumed clauses identified; unrelated claims in them are not
submitted as new C149 outcomes.

## 0. Actual field, orientation and physical two-phase calibration

Use the full signature in STATEMENT.md. Set l=nu cross t and use the oriented
Cartesian complex volume. The exact form is
eta_sigma=Phi_sigma i_(grad U_sigma)vol-U_sigma i_(grad Phi_sigma)vol,
Phi_sigma=exp(sigma i kappa R)/(4pi R), R^2=(Y-v)^2.
Away from R=0, the radial equation Phi''+2Phi'/R+kappa^2 Phi=0 and
(Delta+kappa^2)U_sigma=0 imply d_v eta_sigma=0. The same radial equation
in Y proves the target Helmholtz equation for compact source integrals.
All pairings are bilinear. Surface norms and kernel perturbation estimates
use the Hermitian norm. Root R and phase sigma are separate labels.

For real Y outside Gamma0 near X*, the included C143 source derivation,
using the included C048 fixed-obstacle outgoing foundation, gives
U_+=p_+-S_+q_D^+; reflection gives U_-=p_--S_-q_D^- with q_D^- conjugate
to the actual real q_D^+. This is the original sharp, not new illumination.
On the real fluid region between Gamma_D and either Gamma_mu, d eta=0;
there is no target pole because Y is outside Gamma0. Its oriented boundary
is Gamma_mu-Gamma_D. On Gamma_D the actual U_sigma=0, so the full form
integrates to S_sigma q_D^sigma. Consequently
I_sigma(Gamma_mu)=S_sigma q_D^sigma=p_sigma-U_sigma.
On Gamma_lambda the value term is generally nonzero and is retained.
On Gamma0 its zero trace follows from equality of far fields and Rellich
on the common exterior, and smoothness of U_D through this real wall.
No extension of a physical U_K into K is used. This proof uses only actual
U_D in the real shell, and its already proved holomorphic continuations.

The whole A0 source prescription follows directly from the same integral:
if the entire real closed disk centered at X, normal I, radius |I| avoids
Dbar, a real source in Dbar cannot have (X+iI-v)^2 on the nonpositive real
axis. Its principal distance root is fixed by the imaginary contraction
X+i tau I, whose smaller disks also avoid Dbar. The compact integral is
holomorphic on these open charts and equals the physical field. The full
support tube T is a subset by the elementary support inequality in 009.
The original Q approach, full endpoint seed and compact-leaf chart matches
are reconstructed from the complete 009, 011, 012 and 007 texts below.
The source-clearance gauges in section 1 refer to those fixed chart witnesses.

For the local postcontact calculation let m2=alpha^2 t2^2+beta^2 t3^2,
c4=t2^4+t3^4 and D_x=4(r+b)^3+2(r+b). The fixed terminal direction obeys
L=2b^2 C0, where L=alpha(1+2alpha^2)t2+beta(1+2beta^2)t3.
Differentiating x^4+x^2=S gives x'(b)=S'(b)/D_x. Since
Re S'(b)=2b(1+6m2)-4b^3 c4 and Im S'(b)=8b^2 C0,
k=1-Re x'(b)=H'(b)/D_x>0 and Im x'(b)=8b^2 C0/D_x.
Write zeta(B)=Re x(B)-r and w(B)=Im x(B). These definitions supply every
symbol used in the frozen incidence calculation. Its implicit-function
argument concerns the actual original root in a neighborhood of b.

'@
$depPaths=@(
 'data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/C048_P.md',
 'data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/C143_PROOF_PACKET_002.md',
 'data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md',
 'data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/DERIVATION_011_SUPPORT_ENDPOINT_ELLIPTIC_REAL_FORM.md',
 'data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/DERIVATION_012_ENDPOINT_REGULARITY_AND_SOURCE_CROSSING.md',
 'data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md',
 'data/c149.refs/inherited_refs/C147_inherited/C146_inherited/C145_017.md'
)
$used=@(
 'Appendix F fixed-obstacle existence, smooth traces, outgoing expansion and Rellich only; the unrelated confocal theorem and external formula references are NOT used.',
 'Section 1 complete original two-layer reduction, sharp convention and actual-field identity; other exclusions and tail bounds are NOT used.',
 'Full original support selection, Q approach, endpoint geometry and principal physical labels.',
 'Sections 1-5 full endpoint germ proof, including its displayed local analytic boundary estimate; its optional old-double-disk return identification is NOT needed.',
 'Sections 1-2 full moving-source regularity and analytic boundary proof details. Its later incidence/sphere outcomes are NOT new premises.',
 'Complete compact-leaf proof, actual transverse widths and same-T gluing.',
 'Actual original fixed-t algebraic branch and root conventions. No far-tail correction conclusion is imported.'
)
$deps=@()
$proof=$intro+"`n"+$graph+"`n"+$incidence+"`n# Complete native dependency texts (read in full)`n"
for($i=0;$i -lt $depPaths.Count;$i++) {
 $p=$depPaths[$i]; $body=Read-Local $p
 $hash=(Get-FileHash -LiteralPath (Join-Path $taskRoot $p) -Algorithm SHA256).Hash.ToLowerInvariant()
 $deps+= [ordered]@{path=$p;sha256=$hash;bytes=(Get-Item -LiteralPath (Join-Path $taskRoot $p)).Length;read_in_full=$true;consumed=$used[$i];proof_inline=$body}
 $proof+="`n## Dependency $($i+1): $p`nSHA256: $hash`nConsumed scope: $($used[$i])`n`n"+$body+"`n"
}
$statement=Read-Local 'results/c149/review_001/STATEMENT.md'
$dir=Join-Path $taskRoot 'results/c149/review_001'
[IO.File]::WriteAllText((Join-Path $dir 'PROOF.md'),$proof,$utf8)
$depSummary=$deps | ForEach-Object { [ordered]@{path=$_.path;sha256=$_.sha256;bytes=$_.bytes;read_in_full=$_.read_in_full;consumed=$_.consumed} }
[IO.File]::WriteAllText((Join-Path $dir 'DEPENDENCIES.json'),($depSummary|ConvertTo-Json -Depth 6),$utf8)
$req=[ordered]@{
 problem_id='c149';review_id='review_001';request_kind='COORDINATOR_SUBMISSION_ONLY';
 author_status='FROZEN_CANDIDATE_NOT_ACCEPTED'; requested_model='gpt-6-astra';reasoning_effort='ultra';service_tier='priority';backend_attestation='UNKNOWN';
 statement=$statement;proof=$proof;dependencies=$deps;
 excluded_scope=@('Working PROOF sections 5,5B,6','Useful middle arrival','Complete old-zero-atlas novelty','T_QN','General CB','Original-pair contradiction','Standalone finite-incidence theorem','Lean');
 question='Independently reconstruct A-C with all source labels, full compact source coverage, lifted sides, finite open windows, two-phase physical calibration, same-G match, and exact frozen-graph incidence. Identify the first unsupported implication. No old correct verdict is evidence for a C149 proof step.';
 full_input_task=(Read-Local 'data/c149.refs/fixed_input/TASK.md');
 fixed_two_wall_task=(Read-Local 'data/c149.refs/fixed_input/TWO_WALL_TRANSMISSION.md');
 actual_tools_invoked_by_author=@('local files','exact integer polynomial checks');
 submission_performed=$false
}
[IO.File]::WriteAllText((Join-Path $dir 'REQUEST.json'),($req|ConvertTo-Json -Depth 12),$utf8)
$hashes=Get-ChildItem -LiteralPath $dir -File | Where-Object {$_.Name -notin @('CHECKSUMS.sha256','REVIEW_READY')} | Sort-Object Name | ForEach-Object { (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.Name }
[IO.File]::WriteAllText((Join-Path $dir 'CHECKSUMS.sha256'),(($hashes -join "`n")+"`n"),$utf8)
$requestHash=(Get-FileHash -LiteralPath (Join-Path $dir 'REQUEST.json') -Algorithm SHA256).Hash.ToLowerInvariant()
$ready='Frozen UTC: '+[DateTime]::UtcNow.ToString('o')+"`nREQUEST_SHA256: "+$requestHash+"`nScope: STATEMENT A-C only. Author has not submitted. Coordinator alone submits the sole native review.`nNo main C149 closure or new middle arrival is claimed.`n"
[IO.File]::WriteAllText((Join-Path $dir 'REVIEW_READY'),$ready,$utf8)
Write-Output $ready
