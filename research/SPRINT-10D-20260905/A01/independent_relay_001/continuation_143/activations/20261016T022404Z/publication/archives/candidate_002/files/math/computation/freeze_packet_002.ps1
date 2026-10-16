$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$utf8 = [System.Text.UTF8Encoding]::new($false)
$root = Join-Path $workspace 'results/c143'
$destinations = @('STATEMENT_PACKET_002.md','PROOF_PACKET_002.md','DEPENDENCIES_PACKET_002.md','REVIEW_READY_002.json','PACKET_002_CHECKSUMS.sha256')
foreach ($name in $destinations) {
    if (Test-Path -LiteralPath (Join-Path $root $name)) { throw "Immutable destination already exists: $name" }
}
foreach ($kind in @('STATEMENT','PROOF','DEPENDENCIES')) {
    $body = [System.IO.File]::ReadAllText((Join-Path $root ('CENTRAL_' + $kind + '_WORKING.md')))
    $body = $body.Replace('CENTRAL_STATEMENT_WORKING.md','STATEMENT_PACKET_002.md')
    [System.IO.File]::WriteAllText((Join-Path $root ($kind + '_PACKET_002.md')), $body, $utf8)
}
$bindings = (Get-Content -LiteralPath 'data/c143.refs/SOURCE_BINDINGS.json' -Raw | ConvertFrom-Json).sources
function Make-Record([string]$relative, [string]$role, [string]$extent) {
    $item = Get-Item -LiteralPath (Join-Path $workspace $relative)
    $entry = [ordered]@{path=$relative; bytes=$item.Length; sha256=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant(); role=$role; read_or_used_extent=$extent}
    $binding = $bindings | Where-Object { $_.local_name -eq $item.Name } | Select-Object -First 1
    if ($null -ne $binding) {
        $entry.fixed_ref=$binding.ref
        $entry.upstream_path=$binding.path
        if ($entry.sha256 -ne $binding.sha256 -or $entry.bytes -ne $binding.bytes) { throw "Source binding mismatch: $relative" }
    }
    return [pscustomobject]$entry
}
$records=@()
foreach ($kind in @('STATEMENT','PROOF','DEPENDENCIES')) {
    $records += Make-Record ('results/c143/' + $kind + '_PACKET_002.md') 'carrying_packet' 'complete'
}
$records += Make-Record 'data/c143.refs/C048_P.md' 'carrying_prior_proof' 'lines 1-46, complete Appendix F section 2; whole file bound'
$records += Make-Record 'data/c143.md' 'target_and_scope' 'complete'
foreach ($name in @('TASK.md','MATH_NOTE.md','SOURCES.md','START_AUTHORIZATION.md','RUN_CONTRACT.json','SOURCE_BINDINGS.json')) {
    $records += Make-Record ('data/c143.refs/' + $name) 'target_contract_context' 'complete; not all 46 referenced source documents were read'
}
foreach ($name in @('COORDINATOR_CENTRAL_COMPETITOR_003.md','COORDINATOR_SOURCE_BOUNDARY_004.md','COORDINATOR_SOURCE_GEOMETRY_001.md','COORDINATOR_PRIMARY_SOURCE_SCREEN_002.md')) {
    $records += Make-Record ('data/c143.refs/' + $name) 'author_research_provenance_not_imported_theorem' 'complete'
}
foreach ($name in @('STATEMENT_PACKET_001.md','PROOF_PACKET_001.md','DEPENDENCIES_PACKET_001.md','REVIEW_READY.json','ACCEPTANCE_PACKET_001.json','review_001/ACTUAL_RESPONSE.json','review_001/REQUEST_BINDING.json','review_001/NATIVE_REQUEST_BINDING.json','review_001/NATIVE_RETURN_BINDING.json','review_001/FINAL_PACKET_BINDING.json')) {
    $records += Make-Record ('results/c143/' + $name) 'earlier_packet_scope_not_carrying_this_proof' 'complete'
}
foreach ($name in @('journal/004_original_branch_relative_sources.md','journal/005_central_class_and_first_contact.md')) {
    $records += Make-Record ('results/c143/' + $name) 'author_journal_not_carrying' 'complete'
}
$manifest=[ordered]@{
    problem_id='c143'; packet_version='002'; created_utc=[DateTime]::UtcNow.ToString('o'); workspace=$workspace
    verdict='CHECKPOINT'; review_target=@('T_central_Q1','T_visible_source_contact')
    principal_increment='All-positive-frequency original-branch exclusion of closure(D) subset B_(3/10)(0)'
    ancillary_increment='Necessary actual source incidence and rank-one first contact under explicitly paid visible-patch hypothesis'
    ready_for_independent_review=$true; independent_acceptance=$false
    author_submitted_verification=$false; reviewer_dispatch_owner='outer coordinator'; max_native_reviews_inflight=1
    prior_packet_001='Accepted only in exact ACCEPTANCE_PACKET_001.json scope; immutable files preserved'
    T_Q1='UNRESOLVED'; general_CB='UNRESOLVED'; phase_status='AUTHOR_RESEARCH_CONTINUES_AFTER_FREEZE'
    T0='2026-10-16T02:24:04.326263Z'; HARD_END='2026-10-16T12:24:04.326263Z'
    excluded=@('arbitrary CB uniqueness','all strictly nested competitors','automatic visible patch','incidence implies singularity','analytic quotient-pole supplement','global novelty','independent acceptance of packet 002')
    first_open_arrow='Use actual zero traces or a paid source-period law to control required incidences, and pay hidden reference-wall accessibility'
    carrying_dependency_policy='The three frozen packet 002 files and complete C048 Appendix F carry all mathematics; other records are explicitly contextual'
    files=$records
}
$manifestPath=Join-Path $root 'REVIEW_READY_002.json'
[System.IO.File]::WriteAllText($manifestPath, ($manifest | ConvertTo-Json -Depth 8) + [Environment]::NewLine, $utf8)
$lines=@($records | ForEach-Object { $_.sha256 + '  ' + $_.path })
$lines+=(Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant() + '  results/c143/REVIEW_READY_002.json'
[System.IO.File]::WriteAllText((Join-Path $root 'PACKET_002_CHECKSUMS.sha256'), ($lines -join [Environment]::NewLine) + [Environment]::NewLine, $utf8)
$records | Where-Object { $_.role -like 'carrying*' } | Select-Object path,bytes,sha256 | ConvertTo-Json -Depth 3
Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256 | Select-Object Hash
