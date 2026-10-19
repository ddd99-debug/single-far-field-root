$ErrorActionPreference = 'Stop'
$base = (Get-Location).Path
$outDir = Join-Path $base 'results/R008_R2/PZERO_AUDIT_002'
$prior = Get-Content -LiteralPath (Join-Path $outDir 'INPUT_INTEGRITY_002.json') -Raw | ConvertFrom-Json -AsHashtable
$events = @(Get-Content -LiteralPath (Join-Path $outDir 'READ_EVENTS_002.jsonl') | ForEach-Object { $_ | ConvertFrom-Json -AsHashtable })
function Get-Role([string]$p) {
    if ($p -match 'OPEN_P_ZERO_THEOREM_002|SINGULAR_REACH_RESIDUAL_002') { return 'audited mathematical target, fully reconstructed' }
    if ($p -match 'ANTECEDENTS_AND_SCOPE|ANTECEDENTS_SUPPLEMENT') { return 'target dependency and provenance assertions, checked against supplied bodies' }
    if ($p -match 'A004_SINGULAR_HISTORY_ATTACK') { return 'bearing: old fixed-end derivative, restricted open-arc theorem, exact frozen cubic' }
    if ($p -match 'A001_FULL_SOURCES') { return 'bearing: original full source constants, two phases, physical two-arm transport' }
    if ($p -match 'A002_FULL_SOURCE_REFERENCE') { return 'bearing: final specified reference construction and fixed-radius original paths' }
    if ($p -match 'B002_SOURCE_REGULARITY') { return 'bearing: complete original history state and boundary continuation strategy; no acceptance inherited' }
    if ($p -match 'CHARACTERISTIC_BOUNDARY_JUMPS') { return 'bearing: original characteristic jumps and fixed source cut' }
    if ($p -match 'GLOBAL_PRODUCT_SOURCE|ROOT_FULL_SOURCE_RADIATION|M_GLOBAL_LOG_LIFT') { return 'bearing: original full kernel/sign, two phases, real individual lifts' }
    if ($p -match 'M_DIAGONAL_CORNER_BARRIER') { return 'limited use: one-sided source regularity, not a new corner exclusion' }
    if ($p -match 'M_MIXED_COLLAR') { return 'hypothesis context: actual regular collar; no arbitrary-arrival collar asserted' }
    if ($p -match 'INTERFACE_CHECK') { return 'source scope context: distinct original walls, forcing and hidden fluid' }
    if ($p -match 'FIRST_REPORT|REVIEW_SCOPE|C_REFERENCE|C_SINGULAR|R1_CONTACT') { return 'explicitly supplied OLD report scope/qualifications only; not mathematical acceptance authority' }
    if ($p -match 'PROJECT_BINDING|RUN_CLOCK|RESUMPTION|NEXT_TASK|CB2D-R001-20261016.md$') { return 'binding, authorization or original problem quantifiers' }
    return 'packet accounting/provenance, not proof authority'
}
$neededPriorPattern = 'ROOT_FULL_SOURCE_RADIATION|GLOBAL_PRODUCT_SOURCE_GROWTH|INTERFACE_CHECK|CHARACTERISTIC_BOUNDARY_JUMPS|M_DIAGONAL_CORNER_BARRIER|M_GLOBAL_LOG_LIFT|M_MIXED_COLLAR|A001_FULL_SOURCES|A002_FULL_SOURCE_REFERENCE|B002_SOURCE_REGULARITY|R1_B_CONTINUATION_003/(FIRST_REPORT|REVIEW_SCOPE)|input/NEXT_TASK'
$paths = [System.Collections.Generic.HashSet[string]]::new()
foreach ($e in $events) { [void]$paths.Add($e.path) }
foreach ($e in $prior.prior_actual_full_reads) { if ($e.path -match $neededPriorPattern) { [void]$paths.Add($e.path) } }
$rows = @()
foreach ($p in ($paths | Sort-Object)) {
    $abs = [IO.Path]::GetFullPath((Join-Path $base $p))
    if (-not $abs.StartsWith($base + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $p" }
    $item = Get-Item -LiteralPath $abs
    $hash = (Get-FileHash -LiteralPath $abs -Algorithm SHA256).Hash.ToLowerInvariant()
    $lines = [IO.File]::ReadAllLines($abs).Length
    $new = @($events | Where-Object { $_.path -eq $p })
    $old = @($prior.prior_actual_full_reads | Where-Object { $_.path -eq $p })
    foreach ($e in $new) { if ($e.sha256 -ne $hash) { throw "New read hash drift $p" } }
    $seen = [bool[]]::new($lines + 1)
    foreach ($e in $new) { for ($i=$e.from; $i -le $e.to; $i++) { $seen[$i]=$true } }
    $newFull = $true
    for ($i=1; $i -le $lines; $i++) { if (-not $seen[$i]) { $newFull=$false; break } }
    $reuse = -not $newFull -and $old.Count -gt 0 -and $old[0].full_read_previously -and $old[0].hash_unchanged -and $old[0].sha256 -eq $hash
    if (-not ($newFull -or $reuse)) { throw "No complete actual read: $p" }
    $rows += [ordered]@{
        path=$p; sha256=$hash; bytes=$item.Length; total_lines=$lines; role=(Get-Role $p)
        fully_read_in_this_subround=$newFull
        actual_ranges_this_subround=@($new | ForEach-Object { [ordered]@{ from=$_.from; to=$_.to; at_utc=$_.at_utc } })
        reused_own_actual_full_read=[bool]$reuse
        previous_full_read_provenance=if ($reuse) { $old[0] } else { $null }
        read_scope=if ($newFull) { "all lines 1-$lines in this subround" } else { "all lines 1-$lines actually read earlier by this same R2; hash rechecked unchanged, with new displayed ranges separately listed" }
        no_verdict_inherited=$true
    }
}
$doc = [ordered]@{
    created_at_utc=[DateTime]::UtcNow.ToString('o')
    problem_id='cb2d/CB2D-R001-20261016'
    activation_id='CB2D-R008-20261019T012024Z-5719b519'
    RH_MODE='AUDIT_RH'; evidence='AUDIT_FINDING_ONLY'
    policy='Only cwd. Same R2 actual prior full reads may be reused after hash check; author ledgers are not substituted for actual reading.'
    full_text_sources=$rows
    counts=[ordered]@{
        distinct_complete_source_texts=$rows.Count
        fully_read_now=@($rows | Where-Object {$_.fully_read_in_this_subround}).Count
        reused_own_complete_read=@($rows | Where-Object {$_.reused_own_actual_full_read}).Count
        complete_packet_byte_checks=$prior.packet_checks.Count
        prior_actual_read_hash_checks=$prior.prior_actual_full_reads.Count
        old_MAIN001_archive_entries_unchanged=$prior.MAIN001_archive_checks.Count
    }
    packet_byte_inventory='INPUT_INTEGRITY_002.json: packet_checks (76 entries). Byte hashing alone is not reading or inheritance.'
    author_memory='Author memory snapshots in frozen packet were only byte-hashed; none was opened, read, searched or inherited.'
    own_memory='Only same problem_id native append-only memory; real tool returns stored in native_returns/. No other reviewer memory.'
    absent_nonbearing_metadata=@(
        [ordered]@{path='input/P_ZERO_OPEN_ARC_HISTORY_CANDIDATE_001.md'; source='author reading ledger'; status='not supplied in R2'; effect='proposal provenance only; full frozen target contains all matrix and proof content, no mathematical step imported from missing file'},
        [ordered]@{path='input/SOURCE_SUPPLEMENT_002.json'; source='author supplementary provenance'; status='not supplied in R2'; effect='R2 does not certify the B-side delivery manifest; checks supplied supplement note and actual required old bodies directly'}
    )
    unused_dependencies='R005 C positive mixed-mass theorem and its 19 antecedents, original disk/angular-mu arrival theorem, own MAIN001 audit conclusion and unrelated historical branches are not premises of this conditional open-arc proof.'
    operational_notes=@(
        'Two nonexistent cwd path attempts (data/cb2/none and an A_SOURCE_001 spelling) yielded no content; corrected existing paths only were read.',
        'One initial Add File patch was rejected for formatting and created no reconstruction file; the later successful new files are the delivered reconstructions.',
        'Old first reports are read solely because the user expressly requested exact historical scopes; no new other-reviewer opinion was accessed.',
        'No external mathematical theorem, paper search, proof service, new model, subagent, Git or Goal operation was used.'
    )
}
$target = Join-Path $outDir 'READ_LEDGER_002.json'
$fs = [IO.File]::Open($target,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
try {
    $bytes = [Text.UTF8Encoding]::new($false).GetBytes(($doc | ConvertTo-Json -Depth 30) + [Environment]::NewLine)
    $fs.Write($bytes,0,$bytes.Length)
} finally { $fs.Dispose() }
$doc.counts | ConvertTo-Json

