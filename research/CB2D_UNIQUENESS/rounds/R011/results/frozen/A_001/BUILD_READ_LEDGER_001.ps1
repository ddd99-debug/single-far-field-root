$ErrorActionPreference = 'Stop'
$workspace = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$rootPrefix = $workspace.TrimEnd('\', '/') + [System.IO.Path]::DirectorySeparatorChar
function Resolve-InWorkspace([string]$relativePath) {
    $resolvedPath = [System.IO.Path]::GetFullPath((Join-Path $workspace $relativePath))
    if (-not $resolvedPath.StartsWith($rootPrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Outside workspace: $relativePath"
    }
    return $resolvedPath
}
$manifest = Get-Content -Raw -LiteralPath (Resolve-InWorkspace 'input/EXACT_INPUTS.json') | ConvertFrom-Json
$refPrefix = 'data/cb2d/CB2D-R001-20261016.refs/'
$readSpecs = @(
    @('data/cb2d/CB2D-R001-20261016.md', 60, 'f609e3', 'complete authoritative problem'),
    @('input/NEXT_TASK.md', 66, 'f609e3', 'complete operative human request'),
    @('input/PROJECT_BINDING.json', 14, 'f609e3', 'complete activation and baseline binding'),
    @('input/EXACT_INPUTS.json', 190, 'f609e3', 'complete supplied manifest; this is not reading every listed proof'),
    @('input/FAILURE_AND_PERSISTENCE_LIMITS.md', 8, 'f609e3', 'complete denial and mathematical scope boundary'),
    @(($refPrefix+'R010/REPORT.md'), 97, '598aa0', 'complete report before proof selection'),
    @(($refPrefix+'R010/PROOF_INVENTORY.md'), 24, '598aa0', 'complete inventory; labels are not proofs'),
    @(($refPrefix+'R010/REVIEW_SCOPE.md'), 15, '598aa0', 'complete independent-review scope'),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md', 63, '598aa0', 'complete skill; current user persistence/search restrictions override its MCP steps'),
    @(($refPrefix+'R001/DEPENDENCIES.md'), 24, '2d05d4', 'complete dependency index; no historical source file inferred read'),
    @(($refPrefix+'R001/math/C/ACTIVE_FILLED_CELLS.md'), 120, '2d05d4', 'complete cell proof and source interface'),
    @(($refPrefix+'R001/math/C/EXPOSED_GEOMETRY_DRAFT.md'), 97, '2d05d4', 'complete exposed geometry proof; current BO supplied separately'),
    @(($refPrefix+'R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md'), 91, '386626', 'complete self-contained finite-order dependency'),
    @(($refPrefix+'R001/math/ROOT_FULL_SOURCE_RADIATION_001.md'), 96, '386626', 'complete radiation proof and optical normalization'),
    @(($refPrefix+'R001/PLANAR_STARTING_IDENTITIES.md'), 86, '386626', 'complete source and planar interface calibration'),
    @(($refPrefix+'R010/results/frozen/B_002/PERSONAL_DERIVATION_002.md'), 256, '9dde4c', 'complete B002, including all section-5 source/gluing proof; author-level only'),
    @('.agents/skills/construct-counterexamples/SKILL.md', 80, 'afdda4', 'complete skill; use only intermediate-claim checks, not physical matching'),
    @('.agents/skills/propose-subgoal-decomposition-plans/SKILL.md', 68, 'afdda4', 'complete skill; two materially different author attacks'),
    @('.agents/skills/direct-proving/SKILL.md', 70, 'afdda4', 'complete skill; direct screening, with native persistence steps overridden'),
    @(($refPrefix+'R001/math/C/STREAM_VORTEX_PROPOSITION.md'), 133, 'afdda4', 'complete stream proof and exact supplied nonphysical diagnostic')
)
$entries = foreach ($spec in $readSpecs) {
    $relative = [string]$spec[0]
    $path = Resolve-InWorkspace $relative
    $lineCount = @(Get-Content -LiteralPath $path).Count
    if ($lineCount -ne [int]$spec[1]) { throw "Read-range line count changed: $relative" }
    $sha = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    $bytes = (Get-Item -LiteralPath $path).Length
    $expected = $null
    if ($relative.StartsWith($refPrefix)) {
        $ref = $relative.Substring($refPrefix.Length)
        $matches = @($manifest.files | Where-Object { $_.reference_path -eq $ref })
        if ($matches.Count -ne 1) { throw "Missing or duplicate manifest row: $ref" }
        $expected = $matches[0]
        if ($sha -ne $expected.sha256 -or $bytes -ne $expected.bytes) { throw "Manifest mismatch: $ref" }
    }
    [ordered]@{
        path = $relative
        bytes_verified = $bytes
        sha256_verified = $sha
        total_lines = $lineCount
        human_model_read_ranges = @(@{start=1; end=[int]$spec[1]})
        read_kind = 'full numbered text output, not hash-only verification'
        visible_tool_output_chunk = [string]$spec[2]
        output_truncated = $false
        role = [string]$spec[3]
        manifest_sha256 = $(if ($null -ne $expected) {$expected.sha256} else {$null})
        manifest_fixed_commit = $(if ($null -ne $expected) {$expected.fixed_commit} else {$null})
        manifest_bytes_match = $(if ($null -ne $expected) {$true} else {$null})
    }
}
$ledger = [ordered]@{
    problem_id = 'cb2d/CB2D-R001-20261016'
    activation_id = 'CB2D-R011-20261019T112534Z-f3360c5e'
    author = 'A'
    RH_MODE = 'RETHLAS_ONLY'
    history_visibility = 'fixed input and selectively read supplied R001/R010 references only'
    requested_model = 'gpt-6-astra'
    requested_reasoning_effort = 'ultra'
    actual_backend_weights = 'UNKNOWN'
    ledger_byte_verification_utc = [DateTime]::UtcNow.ToString('o')
    read_time_policy = 'No fabricated per-file read timestamp. Chunk identifiers bind the preceding actual full text outputs; this timestamp records later byte verification only.'
    distinction = 'Hashing verifies all bytes of a named file. It does not establish reading. Ranges above record only text actually displayed in full and read; no dependency named inside a source is inferred read.'
    entries = @($entries)
    excluded_from_claimed_reading = @(
        'R010 A001 and R1 reconstruction: not bearing on these calculations; not read or byte-verified here',
        'R010 C002 and MAIN003 proof: not used or read; scope known only from the fully read R010 index/report',
        'Historical sources named inside supplied R001 proofs: not fetched or inferred read',
        'All other history files: not read by default',
        'Tool names for denied memory/search/verifier capabilities were discovered, but none was invoked'
    )
    native_persistence = 'No claim of memory_init/append/search/branch_update success; no such call or direct memory write was made'
    byte_only_checks = @()
    generated_artifact_readback_note = 'Chunk add2ba was a truncated rg excerpt, not a full readback. Later full untruncated readbacks of the authored derivation were deca41 lines 1-40 and 236-325, and f2bdab lines 41-235 and 326-442; subsequent small textual corrections were visible patches. These are author readbacks, not independent proof verification or additional input-proof reading.'
}
$outPath = Join-Path $PSScriptRoot 'READ_LEDGER_001.json'
[System.IO.File]::WriteAllText($outPath, ($ledger | ConvertTo-Json -Depth 12), [System.Text.UTF8Encoding]::new($false))
Write-Output ([ordered]@{ledger=$outPath; read_entries=@($entries).Count; manifest_matches=@($entries | Where-Object {$_.manifest_bytes_match -eq $true}).Count; all_ranges_verified=$true} | ConvertTo-Json -Compress)
