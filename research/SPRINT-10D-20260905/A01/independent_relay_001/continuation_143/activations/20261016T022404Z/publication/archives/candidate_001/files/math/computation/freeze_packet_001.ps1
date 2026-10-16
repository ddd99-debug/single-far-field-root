$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$utf8 = [System.Text.UTF8Encoding]::new($false)
$root = Join-Path $workspace 'results/c143'
$newNames = @('STATEMENT_PACKET_001.md','PROOF_PACKET_001.md','DEPENDENCIES_PACKET_001.md','REVIEW_READY.json','PACKET_001_CHECKSUMS.sha256')
foreach ($name in $newNames) {
    if (Test-Path -LiteralPath (Join-Path $root $name)) { throw "Immutable destination already exists: $name" }
}
foreach ($kind in @('STATEMENT','PROOF','DEPENDENCIES')) {
    $body = [System.IO.File]::ReadAllText((Join-Path $root ($kind + '.md')))
    if ($kind -eq 'PROOF') { $body = $body.Replace('STATEMENT.md','STATEMENT_PACKET_001.md') }
    [System.IO.File]::WriteAllText((Join-Path $root ($kind + '_PACKET_001.md')), $body, $utf8)
}
$bindings = (Get-Content -LiteralPath 'data/c143.refs/SOURCE_BINDINGS.json' -Raw | ConvertFrom-Json).sources
$records = @()
function Add-Record([string]$relative, [string]$role, [string]$extent) {
    $full = Join-Path $workspace $relative
    $item = Get-Item -LiteralPath $full
    $binding = $bindings | Where-Object { $_.local_name -eq $item.Name } | Select-Object -First 1
    $entry = [ordered]@{path=$relative; bytes=$item.Length; sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant(); role=$role; read_or_used_extent=$extent}
    if ($null -ne $binding) {
        $entry.fixed_ref = $binding.ref
        $entry.upstream_path = $binding.path
        if ($entry.sha256 -ne $binding.sha256 -or $entry.bytes -ne $binding.bytes) { throw "Fixed binding mismatch: $relative" }
    }
    return [pscustomobject]$entry
}
foreach ($kind in @('STATEMENT','PROOF','DEPENDENCIES')) {
    $records += Add-Record ('results/c143/' + $kind + '_PACKET_001.md') 'carrying_packet' 'complete'
}
$records += Add-Record 'data/c143.refs/C048_P.md' 'carrying_prior_proof' 'lines 1-46: complete Appendix F section 2; whole file bound'
$records += Add-Record 'data/c143.md' 'target_and_scope' 'complete'
foreach ($name in @('TASK.md','MATH_NOTE.md','SOURCES.md','START_AUTHORIZATION.md','RUN_CONTRACT.json','SOURCE_BINDINGS.json')) {
    $records += Add-Record ('data/c143.refs/' + $name) 'target_contract_context' 'complete; source-binding availability does not mean every listed source was read'
}
foreach ($name in @('C142_extension_STATEMENT.md','C142_extension_PROOF.md','C142_extension_DEPENDENCIES.md','C142_extension_TRANSFERABLE_CRITERION.md','C142_extension_SOURCE_COUNTERCHECKS.md','C142_extension_ACCEPTANCE.json','C142_extension_review_001_ACTUAL_RESPONSE.json')) {
    $records += Add-Record ('data/c143.refs/' + $name) 'predecessor_scope_context_not_carrying' 'complete'
}
$records += Add-Record 'data/c143.refs/C142_PROOF.md' 'predecessor_scope_context_not_carrying' 'lines 408-437 and 795-1001 only'
$records += Add-Record 'data/c143.refs/COORDINATOR_SOURCE_GEOMETRY_001.md' 'diagnostic_not_carrying' 'complete'
foreach ($name in @('journal/001_coordinate_derivation.md','journal/002_source_return_derivation.md','journal/003_hostile_checks_and_erratum.md','computation/check_exact_identities.ps1','computation/EXACT_IDENTITY_CHECK.json','computation/EXACT_IDENTITY_STDOUT.log','computation/check_characteristic.py','logs/TOOL_REFUSALS.json','logs/DOWNLOAD_REFUSAL_001.json')) {
    $records += Add-Record ('results/c143/' + $name) 'provenance_or_preparation_not_carrying' 'complete; old journal phase error corrected in journal 003'
}
$manifest = [ordered]@{
    problem_id='c143'; packet_version='001'; created_utc=[DateTime]::UtcNow.ToString('o'); workspace=$workspace
    verdict='CHECKPOINT'; review_target='T_return_Q1'; ready_for_independent_review=$true
    independent_acceptance=$false; reviewer_dispatch_owner='outer coordinator'; author_submitted_verification=$false
    requested_reviews=1; T_Q1='UNRESOLVED'; general_CB='UNRESOLVED'; phase_status='AUTHOR_RESEARCH_CONTINUES_AFTER_FREEZE'
    T0='2026-10-16T02:24:04.326263Z'; HARD_END='2026-10-16T12:24:04.326263Z'
    tube_semantics='compatible full germs along a loop; NOT a single-valued function on projected self-overlapping union'
    excluded=@('analytic quotient-pole supplement','generic thin-slab corollary','automatic return preservation for equal-data pairs','T_Q1 uniqueness','general CB uniqueness')
    first_open_arrow='exact return and actual sources -> exclusion of a distinct complete real zero wall on the original physical branch'
    carrying_dependency_policy='All carrying mathematics is in the three frozen packet files and the bound complete C048 Appendix F. Contextual records are not imported theorems.'
    files=$records
}
$manifestPath = Join-Path $root 'REVIEW_READY.json'
[System.IO.File]::WriteAllText($manifestPath, ($manifest | ConvertTo-Json -Depth 8) + [Environment]::NewLine, $utf8)
$lines = @($records | ForEach-Object { $_.sha256 + '  ' + $_.path })
$lines += (Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant() + '  results/c143/REVIEW_READY.json'
[System.IO.File]::WriteAllText((Join-Path $root 'PACKET_001_CHECKSUMS.sha256'), ($lines -join [Environment]::NewLine) + [Environment]::NewLine, $utf8)
$records | Where-Object { $_.role -like 'carrying*' } | Select-Object path,bytes,sha256 | ConvertTo-Json -Depth 3
