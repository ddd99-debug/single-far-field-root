$ErrorActionPreference = 'Stop'
$taskRoot = (Resolve-Path -LiteralPath '.').Path
$packetRoot = Join-Path $taskRoot 'results/R008_B'
$referenceRoot = 'data/cb2d/CB2D-R001-20261016.refs'
$ledgerPath = Join-Path $packetRoot 'READ_LEDGER_001.json'
$integrityPath = Join-Path $packetRoot 'INPUT_INTEGRITY_001.json'
if ((Test-Path -LiteralPath $ledgerPath) -or (Test-Path -LiteralPath $integrityPath)) {
    throw 'Immutable numbered outputs already exist. Use a new numbered script/output.'
}
$index = Get-Content -Raw -LiteralPath 'input/R007_EXACT_INPUTS.json' | ConvertFrom-Json
$expected = @{}
$checks = foreach ($entry in $index.files) {
    $relative = "$referenceRoot/$($entry.path)"
    $full = (Resolve-Path -LiteralPath $relative).Path
    if (-not $full.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Out-of-workspace resolved input: $relative"
    }
    $info = Get-Item -LiteralPath $full
    $hash = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
    $ok = ($info.Length -eq $entry.bytes -and $hash -eq $entry.sha256)
    $expected[$relative.Replace('\','/')] = $entry
    [ordered]@{path=$relative.Replace('\','/');bytes=$info.Length;sha256=$hash;expected_sha256=$entry.sha256;match=$ok}
}
if (@($checks | Where-Object { -not $_.match }).Count -ne 0) { throw 'Input integrity mismatch' }
$bodies = @(
    'input/NEXT_TASK.md',
    'input/PROJECT_BINDING.json',
    'input/RUN_CLOCK.json',
    'data/cb2d/CB2D-R001-20261016.md',
    "$referenceRoot/R007/REPORT.md",
    "$referenceRoot/R007/PROOF_INVENTORY.md",
    "$referenceRoot/R007/REVIEW_SCOPE.md",
    "$referenceRoot/R007/results/frozen/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md",
    "$referenceRoot/R007/results/frozen/MAIN_004/PERSONAL_DERIVATION_004.md",
    "$referenceRoot/R007/results/frozen/B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md",
    "$referenceRoot/R007/results/frozen/C_SOURCE_CLASS_005/FIRST_REPORT_005.md",
    "$referenceRoot/R007/results/frozen/MAIN_005/PERSONAL_DERIVATION_005.md",
    "$referenceRoot/R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md",
    "$referenceRoot/R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md",
    "$referenceRoot/R007/results/frozen/C_SINGULAR_004/FIRST_REPORT_004.md",
    "$referenceRoot/R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md",
    "$referenceRoot/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md",
    "$referenceRoot/R005/results/lanes/A/PHASE_AND_CURRENT_PROBE_002.md",
    "$referenceRoot/R005/results/lanes/A/MIXED_BOUNDARY_SYMBOL_001.md",
    'input/ENVIRONMENT_READONLY.json',
    '.agents/skills/obtain-immediate-conclusions/SKILL.md',
    '.agents/skills/construct-counterexamples/SKILL.md',
    '.agents/skills/search-math-results/SKILL.md',
    '.agents/skills/direct-proving/SKILL.md',
    '.agents/skills/identify-key-failures/SKILL.md'
)
$entries = foreach ($relative in $bodies) {
    $full = (Resolve-Path -LiteralPath $relative).Path
    if (-not $full.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Out-of-workspace read ledger path: $relative"
    }
    $content = Get-Content -Raw -LiteralPath $full
    $info = Get-Item -LiteralPath $full
    $hash = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
    $key = $relative.Replace('\','/')
    $binding = if ($expected.ContainsKey($key)) { $expected[$key] } else { $null }
    $scope = 'Full text read; not an independent acceptance.'
    if ($key -match 'MAIN_005') { $scope = 'Author-only jet diagnostic; no old C005 review transferred.' }
    if ($key -match 'C_SOURCE_CLASS_005/FIRST_REPORT') { $scope = 'Exact final MAIN004 and B003 local statements only; not MAIN005 or new R008 mathematics.' }
    if ($key -match 'C_SINGULAR_004/FIRST_REPORT') { $scope = 'Exact final A004 good-sector finite type/open-arc statements only; no measurable-set-to-arc inference.' }
    if ($key -match 'R1_B_CONTINUATION_003/FIRST_REPORT') { $scope = 'Exact B002 Delta-nonzero local continuation only; no original-mu exclusion.' }
    if ($key -match 'R005/results/reviews/corner_scope') { $scope = 'Inherited same-source/same-S/original-mu C scope only. Not a new audit of its nineteen dependencies; no positive singular E inferred.' }
    if ($key -match 'R005/results/lanes/A') { $scope = 'Targeted novelty/weak-assumption diagnostic input; not a new global premise.' }
    [ordered]@{
        path=$key;bytes=$info.Length;sha256=$hash;
        line_count=($content -split "`n").Count;read_mode='full_text';
        expected_index_match=if ($null -ne $binding) { $hash -eq $binding.sha256 } else { $null };
        fixed_commit=if ($null -ne $binding) { $binding.fixed_commit } else { $null };
        scope=$scope
    }
}
$metadata = foreach ($relative in @('input/R007_EXACT_INPUTS.json','input/INPUT_VERIFICATION.json')) {
    $info = Get-Item -LiteralPath $relative
    [ordered]@{path=$relative;bytes=$info.Length;sha256=(Get-FileHash -LiteralPath $relative -Algorithm SHA256).Hash.ToLowerInvariant();read_mode='machine_parsed_index_or_metadata';scope='Not a proof-body reading claim.'}
}
$ledger = [ordered]@{
    problem_id='cb2d/CB2D-R001-20261016';round='R008';role='B';RH_MODE='RETHLAS_ONLY';
    activation_id='CB2D-R008-20261019T012024Z-5719b519';
    requested_model='gpt-6-astra';requested_effort='ultra';backend_identity='UNKNOWN';
    recorded_at_utc=[DateTime]::UtcNow.ToString('o');
    allowed_history='Current user dispatch and specifically selected local frozen source bodies; no outside-workspace reads.';
    root_refs_path_absent=$true;actual_reference_root=$referenceRoot;
    full_reads=$entries;metadata_reads=$metadata;
    truncation_repairs=@(
        'B002: later explicit line 341-to-end read completed the initially displayed body.',
        'R1 B report: explicit first 185 lines supplemented the displayed section 4-to-end.',
        'R005 C candidate: explicit 1-85,86-175,171-260,261-end ranges covered the entire body.'
    );
    no_historical_all_chain_reread=$true;
    no_new_audit_label_inheritance=$true
}
$integrity = [ordered]@{
    checked_at_utc=[DateTime]::UtcNow.ToString('o');
    baseline=$index.baseline;checked_entries=@($checks).Count;
    mismatches=0;checks=$checks;
    statement='Local exact-byte check of the supplied R007 index. This is not mathematical verification or live Git verification.'
}
$utf8 = [Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText($ledgerPath, ($ledger | ConvertTo-Json -Depth 12), $utf8)
[IO.File]::WriteAllText($integrityPath, ($integrity | ConvertTo-Json -Depth 12), $utf8)
[ordered]@{full_read_entries=$entries.Count;index_entries=@($checks).Count;mismatches=0;written=@('READ_LEDGER_001.json','INPUT_INTEGRITY_001.json')} | ConvertTo-Json -Depth 4
