$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$resultDir = Join-Path $workspace 'results/c143'
$utf8 = [System.Text.UTF8Encoding]::new($false)
$newNames = @('STATEMENT_PACKET_003.md','PROOF_PACKET_003.md','DEPENDENCIES_PACKET_003.md','REVIEW_READY_003.json','PACKET_003_CHECKSUMS.sha256')
foreach ($name in $newNames) {
    if (Test-Path -LiteralPath (Join-Path $resultDir $name)) { throw "Refusing to overwrite frozen $name" }
}
$intro = @'
# Actual ambient Green transport and a paid exit period

Proof of T_ambient_local_exit_Q1, as stated in STATEMENT_PACKET_003.md.
AUTHOR_RESEARCH; no independent acceptance of this packet. This is not T_Q1.

The sole imported physical foundation is local-C048, Appendix F section 2,
data/c143.refs/C048_P.md lines 1-46. Its complete proof was read. For each
fixed smooth bounded obstacle with connected exterior and fixed real
kappa>0 it proves unique outgoing Dirichlet solvability for H^(1/2) data,
bounded fixed-annular H1 and H^(-1/2) normal trace, smooth traces for smooth
data, differentiated radiation asymptotics and Rellich uniqueness. Interior
resonances are allowed. No uniform changing-obstacle inverse is assumed.

The exact positive-problem norm payment, full Green signs, entire plane
compensation, full sharp definition and legitimate fluid comparison are
in the complete carrying PROOF_PACKET_002.md sections 1-2. Its sections 4-5
carry the explicit two-sign B_D/z tail and compact-gap full-germ chains.
Those exact proof portions, not merely their earlier verdict, are reused.
No packet001 theorem is a carrying premise. All new source-transport and
exit arguments are given below. D is normalized exactly as in packet002;
the original phase is never replaced.

'@
$body = [System.IO.File]::ReadAllText((Join-Path $resultDir 'journal/010_ambient_actual_green_reset.md'))
$body = $body.Substring($body.IndexOf('## 1.'))
$body = $body.Replace('from journal 010','from this proof').Replace("journal 010's",'this proof''s')
$check = [System.IO.File]::ReadAllText((Join-Path $resultDir 'journal/011_full_jacobian_and_gauge_checks.md'))
$checkStart = $check.IndexOf('## Ambient principal part')
$checkEnd = $check.IndexOf('## What the fixed complex-cycle tail')
$check = $check.Substring($checkStart, $checkEnd-$checkStart)
$check = $check.Replace('## Ambient principal part','## 8. Ambient principal part').Replace('from journal 010','from section 1').Replace("journal 010's",'section 4''s')
$scope = @'

## 9. Exact source-scope hostile test

A fixed strictly nested smooth D has a sufficiently small outward real
offset surface still inside K and at positive distance from D. The actual
u_D is analytic on a distance-paid full neighborhood of each offset point,
by its own actual real-source Green representation. Its two-trace Green
form represents the same exterior germ; the moved trace is generally
nonzero. Thus local actual ambient data can also be paid on representation
surfaces in strict nesting. The present theorem does not claim otherwise.
The global cycle and its continued actual data remain unpaid, and a
universal bounded-cycle assertion from local clearance alone is false as
a proposed shortcut in the reference analytic-collar hostile test.

Accordingly the conditional finite-block consequence in section 6 is not
the requested whole uniqueness result. The next specifically sound-soft
step must use the actual zero-wall relation S_+gamma_D=p throughout D and
its actual correlated trace, or refute a concrete attempted use. Those
identities and any new followthrough are outside this packet's new proof.
The later two-kernel period proposal is also outside the review target.

## Reproducibility and status

All calculations are symbolic displayed identities and analytic estimates;
there is no new numerical computation. Reconstruct the source inverse by
the displayed contraction, the actual norm by the fixed real problem, and
the two full-germ identifications by their stated closed-chain Stokes
arguments. REVIEW_READY_003.json binds every carrying proof and statement
by exact path, bytes and SHA-256. Independent review belongs to the outer
coordinator. A review checkpoint does not end the activation.
'@
$proof = $intro + $body + "`n" + $check + $scope
[System.IO.File]::WriteAllText((Join-Path $resultDir 'AMBIENT_PROOF_WORKING.md'), $proof, $utf8)
$pairs = @{
  'STATEMENT_PACKET_003.md'='AMBIENT_STATEMENT_WORKING.md'
  'PROOF_PACKET_003.md'='AMBIENT_PROOF_WORKING.md'
  'DEPENDENCIES_PACKET_003.md'='AMBIENT_DEPENDENCIES_WORKING.md'
}
foreach ($name in $pairs.Keys) {
    [System.IO.File]::Copy((Join-Path $resultDir $pairs[$name]), (Join-Path $resultDir $name), $false)
}
$records = [System.Collections.Generic.List[object]]::new()
function Add-Binding([string]$relative, [string]$role, [string]$extent) {
    $full = Join-Path $workspace $relative
    $item = Get-Item -LiteralPath $full
    $records.Add([ordered]@{path=$relative;bytes=$item.Length;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant();role=$role;read_or_used_extent=$extent})
}
foreach ($name in @('STATEMENT_PACKET_003.md','PROOF_PACKET_003.md','DEPENDENCIES_PACKET_003.md')) {
    Add-Binding "results/c143/$name" 'carrying_packet' 'complete'
}
Add-Binding 'results/c143/PROOF_PACKET_002.md' 'carrying_prior_full_proof' 'complete file read and bound; sections 1-2 and 4-5 reused'
Add-Binding 'results/c143/STATEMENT_PACKET_002.md' 'carrying_prior_scope' 'complete'
Add-Binding 'results/c143/DEPENDENCIES_PACKET_002.md' 'carrying_prior_dependency_boundary' 'complete'
Add-Binding 'data/c143.refs/C048_P.md' 'carrying_prior_full_proof' 'lines 1-46, complete Appendix F section 2 read and used; whole file bound; fixed_ref 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848'
Add-Binding 'data/c143.md' 'original_target_context' 'complete'
foreach ($name in @('TASK.md','MATH_NOTE.md','SOURCES.md','START_AUTHORIZATION.md','RUN_CONTRACT.json','SOURCE_BINDINGS.json')) {
    Add-Binding "data/c143.refs/$name" 'contract_and_scope_context' 'complete; all 46 binding records, not all 46 documents, were read'
}
foreach ($name in @('COORDINATOR_RAMIFIED_SOURCE_FORM_005.md','COORDINATOR_COMPLEX_CYCLE_TAIL_006.md','COORDINATOR_AMBIENT_GREEN_PRIMITIVE_007.md','COORDINATOR_OFFSET_SCOPE_008.md')) {
    Add-Binding "data/c143.refs/$name" 'research_provenance_not_imported_theorem' 'complete'
}
foreach ($name in @('007_visible_regular_contact_transport.md','008_contact_transport_germ_identification.md','009_actual_exit_period_and_relative_wall.md','010_ambient_actual_green_reset.md','011_full_jacobian_and_gauge_checks.md')) {
    Add-Binding "results/c143/journal/$name" 'preserved_author_history_not_carrying' 'complete'
}
Add-Binding 'results/c143/ACCEPTANCE_PACKET_002.json' 'prior_acceptance_scope_only' 'complete; no acceptance transfers to packet003'
Add-Binding 'results/c143/review_002/ACTUAL_RESPONSE.json' 'prior_response_scope_only' 'complete'
Add-Binding 'results/c143/computation/freeze_packet_003.ps1' 'archival_reproducibility_only' 'complete; no mathematical computation'
$manifest = [ordered]@{
 problem_id='c143';packet_version='003';created_utc=[DateTime]::UtcNow.ToString('o');workspace=$workspace
 verdict='CHECKPOINT';review_target='T_ambient_local_exit_Q1'
 principal_increment='Actual ambient full-Green transport and exact full-germ exit reset, without analytic D or nonzero gamma'
 ancillary_scope='Only the explicitly stated finite local-block relative-wall consequence'
 ready_for_independent_review=$true;independent_acceptance=$false;author_submitted_verification=$false
 reviewer_dispatch_owner='outer coordinator';max_native_reviews_inflight=1
 prior_verdicts_inherited=$false;T_Q1='UNRESOLVED';general_CB='UNRESOLVED'
 phase_status='AUTHOR_RESEARCH_CONTINUES_AFTER_FREEZE'
 T0='2026-10-16T02:24:04.326263Z';HARD_END='2026-10-16T12:24:04.326263Z'
 excluded=@('global source-cycle transport','hidden and strictly nested source contacts','automatic local exit before leaving the paid ball','AS1 followthrough','two-kernel global period proposal','T_Q1','general CB uniqueness','global novelty','Lean proof')
 first_open_arrow='actual zero-wall/AS1 information -> control of a required long source excursion, including strict nesting'
 carrying_dependency_policy='All carrying files and exact reused prior full proof portions are bound below; contextual notes and previous responses are not imported theorems'
 files=$records.ToArray()
}
$manifestPath = Join-Path $resultDir 'REVIEW_READY_003.json'
[System.IO.File]::WriteAllText($manifestPath, ($manifest | ConvertTo-Json -Depth 8), $utf8)
$checksumLines = [System.Collections.Generic.List[string]]::new()
foreach ($record in $records) { $checksumLines.Add($record.sha256+'  '+$record.path) }
$manifestHash = (Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant()
$checksumLines.Add($manifestHash+'  results/c143/REVIEW_READY_003.json')
[System.IO.File]::WriteAllLines((Join-Path $resultDir 'PACKET_003_CHECKSUMS.sha256'), $checksumLines, $utf8)
foreach ($name in $newNames) {
    $full = Join-Path $resultDir $name
    [ordered]@{path="results/c143/$name";bytes=(Get-Item -LiteralPath $full).Length;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()} | ConvertTo-Json -Compress
}
