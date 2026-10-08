$ErrorActionPreference = 'Stop'
$b2Workspace = (Get-Location).Path
$b2Output = Join-Path $b2Workspace 'results/c018_topology/T033/route_B/second_author'
if (-not (Test-Path -LiteralPath (Join-Path $b2Output 'RESULT.md'))) { throw 'Run from the authorized generation workspace.' }
$b2Output = [IO.Path]::GetFullPath($b2Output)
function Write-B2New([string]$Name, [string]$Content) {
    $b2Target = [IO.Path]::GetFullPath((Join-Path $b2Output $Name))
    if (-not $b2Target.StartsWith($b2Output + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output outside author boundary.' }
    $b2Stream = [IO.File]::Open($b2Target, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::Read)
    try {
        $b2Bytes = [Text.UTF8Encoding]::new($false).GetBytes($Content)
        $b2Stream.Write($b2Bytes, 0, $b2Bytes.Length)
    } finally { $b2Stream.Dispose() }
}
$b2Full = @(
    'results/c018_topology/T033/input_binding/TASK.md',
    'results/c018_topology/T033/input_binding/MANIFEST.json',
    'results/c018_topology/T033/input_binding/MANIFEST_VERIFIED.json',
    'results/c018_topology/T033/OBJECT_AND_SCOPE.md',
    'results/c018_topology/T033/SESSION_BINDING_CAPACITY_ADDENDUM_001.json',
    'results/c018_topology/T033/route_B/B002_OPPOSITE_PATCH_ACTUAL_TEST.md',
    'results/c018_topology/T033/route_B/B003_AXISYMMETRIC_TEST_REJECTION.md',
    'results/c018_topology/T033/route_B/B004_NONAXISYMMETRIC_HIDDEN_TEST.md',
    'results/c018_topology/T033/route_B/RESULT.md',
    '.agents/skills/obtain-immediate-conclusions/SKILL.md',
    '.agents/skills/construct-counterexamples/SKILL.md',
    'results/c018_topology/T030/candidate002/dependencies/C033_COMPLETE.md',
    'results/c018_topology/T027/authors/C2/011_C074_C077_EXACT_SCOPE_COMPARISON.md',
    'results/c018_topology/T027/authors/C2/007_FROZEN_STATEMENT.md',
    'results/c018_topology/T027/authors/C2/008_FROZEN_PROOF.md',
    'results/c018_topology/T027/candidate001/STATEMENT.md',
    'results/c018_topology/T027/candidate001/GEOMETRY.md',
    'results/c018_topology/T027/candidate001/PROOF.md',
    'inputs/c107/corpus_text/d37d0fc8073f8cb95fac12877d0bbdbd2bb6eba9.txt',
    'inputs/c107/corpus_text/6557708db96a1c401031710545dca2c5b8777e29.txt',
    'inputs/c107/corpus_text/7b1978766a279f083bd5edcaea89d39321ae6196.txt'
)
$b2Partial = @(
    @{path='inputs/c107/corpus_text/a23a663e1d216f60a8adc766cde9b8597959a0d5.txt'; scope='lines 1-87 and 255-340, complete selected recurrence and undivided orthogonal algebra modules'},
    @{path='inputs/c107/corpus_text/faa07874d753bd95eb41a198c0d55322fa62ebbc.txt'; scope='lines 1-110, new every-resonance matching and ninth-wall proof portions'},
    @{path='results/c018_topology/T033/route_B/B000_SCOPE.md'; scope='rg matching lines only, navigation; not a proof dependency'},
    @{path='results/c018_topology/T033/route_B/READ_BINDING_001.json'; scope='rg matching C033 path line only, navigation; not a proof dependency'},
    @{path='results/c018_topology/T033/route_B/BRIDGE_MAP.md'; scope='rg matching C033/T027 lines only, navigation; not a proof dependency'},
    @{path='results/c018_topology/T033/route_B/DEPENDENCY_SCOPE.md'; scope='rg matching C033/T027 lines only, navigation; not a proof dependency'},
    @{path='results/c018_topology/T033/route_B/B001_TIME_REVERSAL_TEST.md'; scope='rg matching C033/T027 line only, navigation; not a proof dependency'}
)
$b2Entries = @()
foreach ($b2Rel in $b2Full) {
    $b2Path = [IO.Path]::GetFullPath((Join-Path $b2Workspace $b2Rel))
    if (-not $b2Path.StartsWith($b2Workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace.' }
    $b2Item = Get-Item -LiteralPath $b2Path
    $b2Entries += [ordered]@{path=$b2Path; read_scope='FULL'; exact_scope='entire file body read; any earlier aggregate truncation repaired before carrying use'; bytes=$b2Item.Length; sha256=(Get-FileHash -LiteralPath $b2Path -Algorithm SHA256).Hash.ToLowerInvariant()}
}
foreach ($b2Spec in $b2Partial) {
    $b2Path = [IO.Path]::GetFullPath((Join-Path $b2Workspace $b2Spec.path))
    if (-not $b2Path.StartsWith($b2Workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace.' }
    $b2Item = Get-Item -LiteralPath $b2Path
    $b2Entries += [ordered]@{path=$b2Path; read_scope='PARTIAL'; exact_scope=$b2Spec.scope; bytes=$b2Item.Length; sha256=(Get-FileHash -LiteralPath $b2Path -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$b2ReadRecord = [ordered]@{
    recorded_utc=[DateTime]::UtcNow.ToString('o')
    role='fresh AUTHOR B2'
    problem_id='c018_topology/T033'
    hash_timing='Post-read byte binding. No initial pre-read digest was captured; no claim about undetected earlier concurrent changes is made.'
    sources=$b2Entries
    unread_named_comparators=@(
        @{path='inputs/c107/corpus_text/88b3182f810ea8396ae6c0a39e3c031e3820e2c8.txt'; read_scope='UNREAD'; sha256=$null; reason='C076 mentioned in FULL-read C2 comparison only; body not read, bytes not accessed, not imported'},
        @{path='inputs/c107/corpus_text/608ff02c69d79642f6cead593192805d0fa158e5.txt'; read_scope='UNREAD'; sha256=$null; reason='C077 mentioned in FULL-read C2 comparison only; body not read, bytes not accessed, not imported'}
    )
    source_labels_are_premises=$false
    corpus_census_performed=$false
    external_source_writes=$false
}
Write-B2New 'SOURCE_READS_001.json' ($b2ReadRecord | ConvertTo-Json -Depth 8)
$b2ExpectedManifest = Get-Content -Raw -LiteralPath (Join-Path $b2Workspace 'results/c018_topology/T033/input_binding/MANIFEST.json') | ConvertFrom-Json
$b2TaskHash = ($b2Entries | Where-Object { $_.path.EndsWith('input_binding\TASK.md', [StringComparison]::OrdinalIgnoreCase) }).sha256
$b2ManifestMatch = ($b2TaskHash -eq $b2ExpectedManifest.files[0].sha256)
if (-not $b2ManifestMatch) { throw 'Task bytes do not match supplied manifest.' }
$b2Readback = foreach ($b2Source in $b2Entries) {
    [ordered]@{path=$b2Source.path; sha256=(Get-FileHash -LiteralPath $b2Source.path -Algorithm SHA256).Hash.ToLowerInvariant(); unchanged_since_post_read_binding=((Get-FileHash -LiteralPath $b2Source.path -Algorithm SHA256).Hash.ToLowerInvariant() -eq $b2Source.sha256)}
}
if ($b2Readback | Where-Object { -not $_.unchanged_since_post_read_binding }) { throw 'Source changed after binding.' }
$b2Final = [ordered]@{
    recorded_utc=[DateTime]::UtcNow.ToString('o')
    task_sha256_matches_manifest=$b2ManifestMatch
    source_readback=$b2Readback
    new_files_directory=$b2Output
    mathematical_computation='NONE; displayed analytic calculations are the proof, not script output'
    forbidden_tool_retries=0
    pending_owned_requests=@()
    owned_descendants=@()
    self_close_performed=$false
    goal_action_performed=$false
    status='AUTHOR_CHECKPOINT_RESEARCH_BOUNDARY'
}
Write-B2New 'INTEGRITY_READBACK_001.json' ($b2Final | ConvertTo-Json -Depth 8)
$b2ChecksumLines = foreach ($b2File in (Get-ChildItem -LiteralPath $b2Output -File | Sort-Object Name)) {
    '{0}  {1}' -f (Get-FileHash -LiteralPath $b2File.FullName -Algorithm SHA256).Hash.ToLowerInvariant(), $b2File.Name
}
Write-B2New 'CHECKSUMS.sha256' (($b2ChecksumLines -join "`n") + "`n")
[ordered]@{task_manifest_match=$b2ManifestMatch; full_reads=$b2Full.Count; partial_reads=$b2Partial.Count; source_hash_readback='MATCH'; output_files_bound=$b2ChecksumLines.Count; author_directory=$b2Output; verification_service='NOT_SUBMITTED'; pending_owned_requests=0} | ConvertTo-Json
