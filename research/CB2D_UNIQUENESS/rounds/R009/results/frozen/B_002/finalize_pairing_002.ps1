$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$resultDir = Join-Path $workspace 'results/R009_B'
function Write-NewText([string]$name, [string]$text) {
    $target = Join-Path $resultDir $name
    $stream = [System.IO.File]::Open($target, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write)
    $writer = [System.IO.StreamWriter]::new($stream, [System.Text.UTF8Encoding]::new($false))
    try { $writer.Write($text) } finally { $writer.Dispose() }
}
function Hash-Local([string]$path) {
    $full = [System.IO.Path]::GetFullPath((Join-Path $workspace $path))
    if (-not $full.StartsWith($workspace + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Path outside workspace' }
    return (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLower()
}
$oldLedgerPath = 'results/R009_B/READ_LEDGER_001.json'
$old = Get-Content -Raw -Encoding UTF8 -LiteralPath $oldLedgerPath | ConvertFrom-Json
$rereadPaths = @('input/TASK.md','input/MATH_AND_SOURCES.md','input/RUN_CLOCK.json','.agents/skills/direct-proving/SKILL.md')
$entries = @()
$oldMismatch = @()
foreach ($e in $old.entries) {
    $h = Hash-Local $e.path
    if ($h -ne $e.sha256) { $oldMismatch += $e.path }
    $mode = if ($e.read_mode -eq 'FULL_NEW_READ') { 'FULL_SAME_CONTEXT_REUSE_HASH_VERIFIED' } else { 'PRIOR_PARTIAL_OR_INDEX_SCOPE_RETAINED' }
    $coverage = $e.coverage
    if ($e.path -in $rereadPaths) { $mode='FULL_REREAD_THIS_SUBROUND'; $coverage='Entire body displayed again this subround; prior same-context read also retained' }
    $entries += [ordered]@{
        path=$e.path; sha256=$h; bytes=(Get-Item -LiteralPath $e.path).Length
        read_mode=$mode; coverage=$coverage
        prior_ledger=$oldLedgerPath; prior_read_mode=$e.read_mode
        same_context_hash_match=($h -eq $e.sha256)
        expected_binding_sha256=$e.expected_binding_sha256
        binding_scope_unchanged=$true
    }
}
if ($oldMismatch.Count) { throw 'Prior input hash mismatch' }
$frozen = @()
$expected = @{}
foreach ($role in @('A_001','MAIN_001')) {
    $manifestPath = 'input/round2/' + $role + '/FROZEN_MANIFEST.json'
    $manifest = Get-Content -Raw -Encoding UTF8 -LiteralPath $manifestPath | ConvertFrom-Json
    foreach ($e in $manifest.files) {
        # Only the supplied relative copy is read. Never follow manifest.source.
        $p = 'input/round2/' + $role + '/' + $e.path
        $h = Hash-Local $p
        $expected[$p] = $e.sha256
        $frozen += [ordered]@{path=$p;sha256=$h;expected=$e.sha256;match=($h -eq $e.sha256);verification='HASH_ONLY_UNLESS_LISTED_AS_FULL_READ'}
    }
}
if (@($frozen | Where-Object { -not $_.match }).Count) { throw 'Frozen copy mismatch' }
$newRead = @(
    @('input/round2/A_001/FROZEN_MANIFEST.json','FULL_NEW_READ_THIS_SUBROUND','Frozen list in full; source field outside workspace not followed'),
    @('input/round2/MAIN_001/FROZEN_MANIFEST.json','FULL_NEW_READ_THIS_SUBROUND','Frozen list in full; source field outside workspace not followed'),
    @('input/round2/A_001/PERSONAL_DERIVATION_001.md','FULL_NEW_READ_THIS_SUBROUND','Entire 28159-byte author derivation, not its RESULT; used with full local reconstruction of relevant calculations'),
    @('input/round2/MAIN_001/PERSONAL_DERIVATION_001_v2.md','FULL_NEW_READ_THIS_SUBROUND','Entire 19719-byte revised author derivation; forced Gram and scope reconstructed'),
    @('input/round2/COORDINATOR_SOURCE_SCREEN_001.md','FULL_NEW_READ_THIS_SUBROUND','Old-failure index only; no new mathematical authority or imported unread proof'),
    @('results/R009_B/PERSONAL_DERIVATION_001.md','FULL_REREAD_THIS_SUBROUND','Entire own prior derivation; actual alpha, gamma, sigma and integer transport reused; no claim of independent review'),
    @('results/R009_B/READ_LEDGER_001.json','FULL_REREAD_THIS_SUBROUND','Entire metadata body and all recorded input hashes checked'),
    @('results/R009_B/CHECKSUMS.sha256','FULL_REREAD_THIS_SUBROUND','All 16 old artifacts checked; file itself not modified')
)
foreach ($r in $newRead) {
    $p=$r[0];$h=Hash-Local $p
    $entries += [ordered]@{path=$p;sha256=$h;bytes=(Get-Item -LiteralPath $p).Length;read_mode=$r[1];coverage=$r[2];expected_frozen_sha256=$expected[$p];frozen_match=if($expected.ContainsKey($p)){$h -eq $expected[$p]}else{$null}}
}
$oldOutputChecks=@()
foreach ($line in (Get-Content -Encoding UTF8 -LiteralPath 'results/R009_B/CHECKSUMS.sha256')) {
    if ($line -match '^([0-9a-f]{64})\s+(.+)$') {
        $p='results/R009_B/'+$Matches[2];$e=$Matches[1];$h=Hash-Local $p
        $oldOutputChecks += [ordered]@{path=$p;sha256=$h;expected=$e;unchanged=($h -eq $e)}
    }
}
if (@($oldOutputChecks | Where-Object {-not $_.unchanged}).Count) { throw 'Existing output changed' }
$ledger=[ordered]@{
    recorded_utc=[DateTimeOffset]::UtcNow.ToString('o');round='R009';subround=2;role='B'
    problem_id='cb2d/CB2D-R001-20261016';activation_id='CB2D-R009-20261019T044601Z-54288054'
    RH_MODE='RETHLAS_ONLY';workspace_boundary=$workspace
    prior_context_reuse='Same active B context only; prior full reads reused iff identical hash; partial scopes stay partial'
    all_old_rounds_reread=$false;hashing_is_not_reading_or_math_acceptance=$true
    native_memory_attempts_this_subround=0;native_memory_status='Earlier rejection remains incomplete; no retry'
    old_input_count=$old.entries.Count;old_input_mismatches=$oldMismatch
    frozen_files_checked=$frozen.Count;frozen_copy_checks=$frozen
    old_output_checks=$oldOutputChecks;entries=$entries
    unimported_scopes=@('R005 C nineteen antecedents not newly audited','R008 whole-OPEN P-zero author/R2 not imported','C001 round2 proof not assigned or read','Outer coordinator index not a new theorem')
}
Write-NewText 'READ_LEDGER_002.json' ($ledger | ConvertTo-Json -Depth 12)
$proof=Get-Content -Raw -Encoding UTF8 -LiteralPath 'results/R009_B/PERSONAL_DERIVATION_002.md'
$algebra=Get-Content -Raw -Encoding UTF8 -LiteralPath 'results/R009_B/PAIRING_ALGEBRA_RAW_002.json' | ConvertFrom-Json
$jsonFiles=@('STATE_DELTA_002.json','READ_LEDGER_002.json','PAIRING_ALGEBRA_RAW_002.json')
foreach($name in $jsonFiles){$null=Get-Content -Raw -Encoding UTF8 -LiteralPath (Join-Path $resultDir $name) | ConvertFrom-Json}
$qa=[ordered]@{
    at_utc=[DateTimeOffset]::UtcNow.ToString('o');terminal_verdict='CHECKPOINT';grade='D'
    required_proof='PERSONAL_DERIVATION_002.md';frozen_inputs_checked=$frozen.Count;frozen_input_mismatches=0
    old_inputs_rehashed=$old.entries.Count;old_input_mismatches=0
    old_artifacts_checked=$oldOutputChecks.Count;old_artifact_changes=0
    exact_algebra_checks=$algebra.checks.Count;exact_algebra_passed=$algebra.all_passed
    control_character_count=([regex]::Matches($proof,'[\x00-\x08\x0B\x0C\x0E-\x1F]')).Count
    display_math_open=([regex]::Matches($proof,'\\\[')).Count
    display_math_close=([regex]::Matches($proof,'\\\]')).Count
    native_memory_attempts=0;independent_math_audit=$false;whole_problem_proof=$false
    note='Artifact and exact algebra checks do not certify the mathematics; no I/S/T promotion'
}
if($qa.control_character_count -ne 0 -or $qa.display_math_open -ne $qa.display_math_close -or -not $qa.exact_algebra_passed){throw 'Artifact QA failed'}
Write-NewText 'ARTIFACT_QA_002.json' ($qa | ConvertTo-Json -Depth 8)
$names=@('PERSONAL_DERIVATION_002.md','RESULT_002.md','READ_LEDGER_002.json','STATE_DELTA_002.json','DEPENDENCY_GRAPH_002.mmd','WORKING_PAIRING_002.md','AUTHOR_SELF_CHECK_002.md','check_pairing_002.js','PAIRING_ALGEBRA_RAW_002.json','finalize_pairing_002.ps1','ARTIFACT_QA_002.json')
$lines=@()
foreach($name in ($names | Sort-Object)){ $lines+=(Hash-Local ('results/R009_B/'+$name))+'  '+$name }
Write-NewText 'CHECKSUMS_002.sha256' (($lines -join "`n")+"`n")
$qa | ConvertTo-Json -Depth 8
