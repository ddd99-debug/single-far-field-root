$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$resultDir = Join-Path $workspace 'results/c143'
$utf8 = [System.Text.UTF8Encoding]::new($false)
$newNames = @('STATEMENT_PACKET_004.md','PROOF_PACKET_004.md','DEPENDENCIES_PACKET_004.md','REVIEW_READY_004.json','PACKET_004_CHECKSUMS.sha256')
foreach ($name in $newNames) {
    if (Test-Path -LiteralPath (Join-Path $resultDir $name)) { throw "Refusing to overwrite frozen $name" }
}
$intro = @'
# Actual regular source periods at original-source incidence

Complete author proof of T_actual_regular_period_Q1 in the accompanying
statement. AUTHOR_RESEARCH; no independent acceptance is inherited. This
is an intermediate period mechanism, not T_Q1 or general CB uniqueness.

The sole imported physical theorem is local-C048, Appendix F section2,
data/c143.refs/C048_P.md lines1-46, whose complete proof was read. At each
fixed real kappa>0 a fixed smooth bounded obstacle with connected exterior
has unique outgoing Dirichlet solvability for H^(1/2) data, bounded fixed
annular H1 solution and H^(-1/2) normal trace, smooth traces for smooth data,
differentiated radiation asymptotics, and the Rellich implication. Interior
resonances are allowed; no changing-obstacle uniform inverse is used.

The exact actual trace norm, normalization, both Green sources and entire
plane compensation, full sharp and legitimate initial two-variable wall
germ are supplied by the COMPLETE carrying PROOF_PACKET_002.md sections1-2.
Its section4 proves the actual two-sign B_E/z tail; section5 supplies only
the explicitly visible-contact setting when that setting is mentioned.
Those proof portions are supplied, not replaced by their review verdict.

All NEW period calculations, null regularity, coefficient propagation and
the explicit nonzero source-lift test are proved below. Part III preserves
the failed AS1 shortcut. No packet001 or packet003 theorem is imported.

# Part I. Regular periods and the actual zero-wall obstruction

'@
$part1 = [System.IO.File]::ReadAllText((Join-Path $resultDir 'journal/014_regular_actual_period_at_incidence.md'))
$part1 = $part1.Substring($part1.IndexOf('## 1.'))
$part1 = $part1.Replace('Journal013','Part III').Replace('journal013','Part III')
$part1 = $part1.Replace('Local packet003 does not assert otherwise.','No local source-transport result supplies that global premise.')
$part2 = [System.IO.File]::ReadAllText((Join-Path $resultDir 'journal/015_nonzero_actual_period_and_wall_pairing.md'))
$part2 = $part2.Substring($part2.IndexOf('## 1.'))
$part2 = $part2.Replace('journal014','Part I').Replace('of Part I','of Part I')
$part2 = $part2.Replace('The actual ball example in journal006' + "`n" + 'continues through its real-source incidences using a different paid all-mode' + "`n" + 'representation, so no physical impossibility can be inferred from it.', 'No physical impossibility follows from failure of this representation; no complete classification of other representations has been proved.')
$part3 = [System.IO.File]::ReadAllText((Join-Path $resultDir 'journal/013_as1_full_period_hostile_test.md'))
$part3 = $part3.Substring($part3.IndexOf('## Tested implication'))
$part3 = $part3.Replace('Journal014','Part I').Replace('journal014','Part I')
$proof = $intro + $part1 + "`n# Part II. Computed nonzero coefficient and full-wall test`n`n" + $part2 + "`n# Part III. Actual AS1 hostile test`n`n" + $part3
[System.IO.File]::WriteAllText((Join-Path $resultDir 'PERIOD_PROOF_WORKING.md'), $proof, $utf8)
$pairs = @{'STATEMENT_PACKET_004.md'='PERIOD_STATEMENT_WORKING.md';'PROOF_PACKET_004.md'='PERIOD_PROOF_WORKING.md';'DEPENDENCIES_PACKET_004.md'='PERIOD_DEPENDENCIES_WORKING.md'}
foreach ($name in $pairs.Keys) { [System.IO.File]::Copy((Join-Path $resultDir $pairs[$name]), (Join-Path $resultDir $name), $false) }
$records = [System.Collections.Generic.List[object]]::new()
function Add-Binding([string]$relative,[string]$role,[string]$extent) {
    $full=Join-Path $workspace $relative
    $records.Add([ordered]@{path=$relative;bytes=(Get-Item -LiteralPath $full).Length;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant();role=$role;read_or_used_extent=$extent})
}
foreach ($name in @('STATEMENT_PACKET_004.md','PROOF_PACKET_004.md','DEPENDENCIES_PACKET_004.md')) { Add-Binding "results/c143/$name" 'carrying_packet' 'complete' }
Add-Binding 'results/c143/PROOF_PACKET_002.md' 'carrying_prior_full_proof' 'complete read and bound; sections1-2,4 and stated contact setting in5 reused'
Add-Binding 'results/c143/STATEMENT_PACKET_002.md' 'carrying_prior_scope' 'complete'
Add-Binding 'results/c143/DEPENDENCIES_PACKET_002.md' 'carrying_prior_dependency_boundary' 'complete'
Add-Binding 'data/c143.refs/C048_P.md' 'carrying_prior_full_proof' 'lines1-46 complete Appendix F section2 read; whole file bound; fixed_ref6a5d2a2dc566e78aaf92dfedae0cbd329ba58848'
Add-Binding 'data/c143.md' 'original_target_context' 'complete'
foreach ($name in @('TASK.md','MATH_NOTE.md','SOURCES.md','START_AUTHORIZATION.md','RUN_CONTRACT.json','SOURCE_BINDINGS.json')) { Add-Binding "data/c143.refs/$name" 'contract_context' 'complete; binding records are not a claim that every predecessor document was read' }
foreach ($name in @('COORDINATOR_KERNEL_PERIOD_SCOPE_009.md','COORDINATOR_REFERENCE_INCIDENCE_PERIOD_010.md','COORDINATOR_ACTUAL_PERIOD_PAIRING_011.md','COORDINATOR_OFFSET_SCOPE_008.md','COORDINATOR_COMPLEX_CYCLE_TAIL_006.md')) { Add-Binding "data/c143.refs/$name" 'research_provenance_not_imported_theorem' 'complete' }
foreach ($name in @('012_two_kernel_actual_period_reduction.md','013_as1_full_period_hostile_test.md','014_regular_actual_period_at_incidence.md','015_nonzero_actual_period_and_wall_pairing.md')) { Add-Binding "results/c143/journal/$name" 'preserved_author_history_not_carrying' 'complete; new proof includes its carrying arguments directly' }
Add-Binding 'results/c143/computation/freeze_packet_004.ps1' 'archival_reproducibility_only' 'complete; no mathematical computation'
$manifest=[ordered]@{
 problem_id='c143';packet_version='004';created_utc=[DateTime]::UtcNow.ToString('o');workspace=$workspace
 verdict='CHECKPOINT';review_target='T_actual_regular_period_Q1'
 principal_increment='Actual full-Green period forced to the entire regular kernel by jointly paid original-source incidence; explicit finite coefficient and actual-source tail'
 ancillary_scope='Quartic early-segment incidence, nonzero actual source lift, conditional zero-wall representation obstruction and full-wall return test; actual AS1 hostile test'
 ready_for_independent_review=$true;independent_acceptance=$false;author_submitted_verification=$false
 reviewer_dispatch_owner='outer coordinator';max_native_reviews_inflight=1;prior_verdicts_inherited=$false
 T_Q1='UNRESOLVED';general_CB='UNRESOLVED';phase_status='AUTHOR_RESEARCH_CONTINUES_AFTER_FREEZE'
 T0='2026-10-16T02:24:04.326263Z';HARD_END='2026-10-16T12:24:04.326263Z'
 excluded=@('actual target return from a chosen source lift','automatic period nonzero for arbitrary cycles','automatic zero-wall preservation','global two-dimensional branch space','source control after leaving Omega_E','new excluded competitor class','T_Q1','general CB uniqueness','global novelty','Lean proof')
 first_open_arrow='actual zero-wall/AS1 information -> control of the source germ and periods after leaving the paid physical fixed-real-source domain'
 carrying_dependency_policy='Every carrying file and complete reused predecessor proof is bound; provenance notes and prior verdicts are not imported theorems'
 files=$records.ToArray()
}
$manifestPath=Join-Path $resultDir 'REVIEW_READY_004.json'
[System.IO.File]::WriteAllText($manifestPath,($manifest|ConvertTo-Json -Depth 8),$utf8)
$lines=[System.Collections.Generic.List[string]]::new()
foreach ($record in $records) { $lines.Add($record.sha256+'  '+$record.path) }
$lines.Add((Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant()+'  results/c143/REVIEW_READY_004.json')
[System.IO.File]::WriteAllLines((Join-Path $resultDir 'PACKET_004_CHECKSUMS.sha256'),$lines,$utf8)
foreach ($name in $newNames) {
    $full=Join-Path $resultDir $name
    [ordered]@{path="results/c143/$name";bytes=(Get-Item -LiteralPath $full).Length;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json -Compress
}
