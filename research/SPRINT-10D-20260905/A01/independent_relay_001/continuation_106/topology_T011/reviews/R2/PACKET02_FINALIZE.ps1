$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$expectedWorkspace = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
if ($workspace -ne $expectedWorkspace) { throw 'Unexpected workspace' }
$review = Join-Path $workspace 'results/c018_topology/T011/reviews/R2'
$p1 = Join-Path $workspace 'results/c018_topology/T011/packet01'
$p2 = Join-Path $workspace 'results/c018_topology/T011/packet02'
foreach ($name in @('PACKET02_INPUT_BINDINGS.json','PACKET02_CLOSEOUT.json','PACKET02_CHECKSUMS.sha256')) {
    if (Test-Path -LiteralPath (Join-Path $review $name)) { throw "Refusing to overwrite existing new artifact: $name" }
}
$firstExpected = '7ce70970cc9f35643f0cebdd086eebcd86f7776cf4c17347f9e6a29470c67469'
$firstActual = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $review 'FIRST_REPORT.md')).Hash.ToLowerInvariant()
if ($firstActual -ne $firstExpected) { throw 'First report changed' }
$oldOutputCount = 0
foreach ($line in Get-Content -LiteralPath (Join-Path $review 'CHECKSUMS.sha256')) {
    $parts = $line -split '  ',2
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $review $parts[1])).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw "Old review artifact changed: $($parts[1])" }
    $oldOutputCount++
}
$oldExpected = [ordered]@{
    'STATEMENT.md'='7ccb98e6f93ca1f1049b7a4758bbad4dfabebaabdd2c1f424f5be5cd6654753c'
    'FULL_PROOF.md'='325f0532cc3fc40766613c0e788438bf251dd0116109c0f9fed8ad4b5b4e4364'
    'PROOF_A.md'='1e3138d18284474f76cc8735c0c68e1fbe704eccf339d3ced09b677e18eee3b9'
    'PROOF_B.md'='0b5fa4ed993aa55832b9ff682c2ba70dbb0915adeac435bb8cc7d1881d12d229'
    'DEPENDENCY_SCOPE.md'='8c46ca64323f67f1e6fc4623c13dac104b94520366dd2d0fb21c6fb6d1ab745b'
    'BINDING.json'='636b2576b0ebb3f846c8d8aac0555aa4a8d1f7c47ea0619514375c25ad7ec6f3'
    'REVIEW_INPUT.md'='5eb6df5a00aaddf7ec5d221e7e8cee470103181de099324e80f1c39b4b60ef60'
    'dependencies/torus_operator.tex'='86aefcd4b15e4bae957fe0d438740f36c02562945307febfdb8135f6a7ec5565'
}
$oldChecks = foreach ($name in $oldExpected.Keys) {
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $p1 $name)).Hash.ToLowerInvariant()
    if ($actual -ne $oldExpected[$name]) { throw "Packet01 changed: $name" }
    [ordered]@{path=$name;sha256=$actual;unchanged=$true}
}
$bindingPath = Join-Path $p2 'BINDING.json'
$bindingHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $bindingPath).Hash.ToLowerInvariant()
if ($bindingHash -ne '83749ce78ec27d8fdaab5e97ea8209be97607be7486ddbe1337331d5888512c8') { throw 'Packet02 binding changed' }
$binding = Get-Content -Raw -LiteralPath $bindingPath | ConvertFrom-Json
$newChecks = @()
foreach ($entry in $binding.files) {
    $path = Join-Path $p2 $entry.path
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLowerInvariant()
    $size = (Get-Item -LiteralPath $path).Length
    if ($actual -ne $entry.sha256 -or $size -ne $entry.bytes) { throw "Packet02 input mismatch: $($entry.path)" }
    $newChecks += [ordered]@{path=$entry.path;bytes=$size;sha256=$actual;binding_match=$true}
}
$newChecks += [ordered]@{path='BINDING.json';bytes=(Get-Item -LiteralPath $bindingPath).Length;sha256=$bindingHash;initial_read_match=$true}
$same = foreach ($name in @('PROOF_A.md','PROOF_B.md','dependencies/torus_operator.tex')) {
    $old = [IO.File]::ReadAllBytes((Join-Path $p1 $name))
    $new = [IO.File]::ReadAllBytes((Join-Path $p2 $name))
    $equal = $old.Length -eq $new.Length
    for ($i=0; $equal -and $i -lt $old.Length; $i++) { if ($old[$i] -ne $new[$i]) { $equal=$false } }
    if (-not $equal) { throw "Unchanged-source byte mismatch: $name" }
    [ordered]@{path=$name;bytes=$new.Length;byte_equal=$true}
}
$full = [IO.File]::ReadAllText((Join-Path $p2 'FULL_PROOF.md'))
$embedded = foreach ($name in @('STATEMENT.md','DEPENDENCY_SCOPE.md','PROOF_A.md','PROOF_B.md','PROOF_C.md','dependencies/torus_operator.tex')) {
    $contained = $full.Contains([IO.File]::ReadAllText((Join-Path $p2 $name)))
    if (-not $contained) { throw "Embedded text mismatch: $name" }
    [ordered]@{path=$name;exact_text_contained=$true}
}
$oldStmt = [IO.File]::ReadAllText((Join-Path $p1 'STATEMENT.md'))
$newStmt = [IO.File]::ReadAllText((Join-Path $p2 'STATEMENT.md'))
$oldAB = $oldStmt.Substring($oldStmt.IndexOf('## A.'),$oldStmt.IndexOf('## Scope')-$oldStmt.IndexOf('## A.'))
$newAB = $newStmt.Substring($newStmt.IndexOf('## A.'),$newStmt.IndexOf('## C.')-$newStmt.IndexOf('## A.'))
if ($oldAB -cne $newAB) { throw 'A/B assertion text changed' }
$utc = [DateTime]::UtcNow.ToString('o')
$bindings = [ordered]@{
    role='R2';packet='packet02';utc=$utc;inputs=$newChecks
    byte_equivalence_to_packet01=$same
    exact_embedded_text=$embedded
    A_B_statement_text_unchanged=$true
    preserved_packet01=$oldChecks
    first_report_unchanged=$true;first_report_sha256=$firstActual
    prior_review_artifacts_verified=$oldOutputCount
}
$bindings | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $review 'PACKET02_INPUT_BINDINGS.json') -Encoding utf8
$reportPath = Join-Path $review 'REVISED_PACKET02_REPORT.md'
$reportHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $reportPath).Hash.ToLowerInvariant()
$closeout = [ordered]@{
    role='R2';packet='packet02';problem_id='c018_topology/T011';utc=$utc
    same_nonauthor_context=$true;requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend='UNKNOWN'
    report='REVISED_PACKET02_REPORT.md';report_sha256=$reportHash;report_bytes=(Get-Item -LiteralPath $reportPath).Length
    scope='All three packet02 assertions independently covered; general CB/SC not concluded.'
    assessment=[ordered]@{A='correct';B='correct';C='correct';carrying_gap='none identified';carrying_repair='none authored'}
    original_first_report_unchanged=$true;packet01_unchanged=$true;packet02_unchanged=$true
    prior_review_artifacts_unchanged=$true;post_report_mathematical_changes='none'
    descendant_requests_sent=0;descendant_requests_returned=0;descendant_requests_pending=0
    verifier_requests_sent=0;verifier_requests_returned=0;verifier_requests_pending=0
    asynchronous_sessions=0;hidden_global_queues='UNKNOWN'
    request_counts_at_finalizer_entry=[ordered]@{
        scope='This revised-object turn only; excludes this current synchronous finalizer request.'
        shell_returned=7;shell_exit_zero=7;shell_pending=0;patch_returned=2
        nested_requests_returned=9;prior_requests_pending=0;functions_exec_wrappers_returned=7
        display_truncations=1;repaired_display_truncations=1
    }
    exposure='Own same-context prior work plus permitted packet inputs; no peer/service/author outcome/root note read. Removed author operational strings in required DIFF were disclosed and not used.'
    state='Reconstruction/report saved; finalizer is completing local checksums; lead owns context closure.'
}
$closeout | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $review 'PACKET02_CLOSEOUT.json') -Encoding utf8
$names = @('REVISED_PACKET02_REPORT.md','PACKET02_REQUEST_ACCOUNT.json','PACKET02_FINALIZE.ps1','PACKET02_INPUT_BINDINGS.json','PACKET02_CLOSEOUT.json')
$checksums = foreach ($name in $names) {
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $review $name)).Hash.ToLowerInvariant()
    "$hash  $name"
}
$checksums | Set-Content -LiteralPath (Join-Path $review 'PACKET02_CHECKSUMS.sha256') -Encoding utf8
foreach ($line in Get-Content -LiteralPath (Join-Path $review 'PACKET02_CHECKSUMS.sha256')) {
    $parts = $line -split '  ',2
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $review $parts[1])).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw "New output checksum mismatch: $($parts[1])" }
}
[ordered]@{utc=[DateTime]::UtcNow.ToString('o');revised_report_sha256=$reportHash;new_outputs_verified=$names.Count;packet02_inputs_verified=$newChecks.Count;packet01_inputs_preserved=$oldChecks.Count;old_review_artifacts_preserved=$oldOutputCount;first_report_unchanged=$true;owned_pending_roles=0;asynchronous_sessions=0;status='packet02_local_finalizer_completed'} | ConvertTo-Json
