$ErrorActionPreference = 'Stop'
$taskBWorkspace = (Get-Location).ProviderPath
$taskBOutput = Join-Path $taskBWorkspace 'results/c018_topology/T020/authors/B'
$taskBOld = Get-Content -LiteralPath (Join-Path $taskBOutput 'SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$taskBEntries = [System.Collections.Generic.List[object]]::new()
foreach ($entry in $taskBOld.entries) {
    $sourcePath = Join-Path $taskBWorkspace $entry.path
    $sourceFile = Get-Item -LiteralPath $sourcePath
    $sourceHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $taskBEntries.Add([ordered]@{
        path = $entry.path
        read_scope = $entry.read_scope
        scope_detail = $entry.scope_detail
        bytes = $sourceFile.Length
        sha256 = $sourceHash
        last_write_utc = $sourceFile.LastWriteTimeUtc.ToString('o')
        previous_capture_sha256 = $entry.sha256
        unchanged_since_previous_capture = ($sourceHash -eq $entry.sha256)
        manifest_sha256 = $entry.manifest_sha256
        manifest_matches = $(if ($entry.manifest_sha256) { $sourceHash -eq $entry.manifest_sha256 } else { $null })
    })
}
$taskBAdditional = @(
    @('results/c018_topology/T020/lead/004_SECANT_BETA_ERROR_AND_REPAIR_GATE.md','FULL','Author mathematical diagnosis. Reconstructed coefficient error; no review acceptance.'),
    @('results/c018_topology/T020/prompt_lineage/017_ROOT_BETA_REPAIR_ACK_RECEIVED.txt','FULL','Actual received author/root acknowledgement, not mathematical acceptance.'),
    @('results/c018_topology/T020/authors/A/ROTATED_PREDICTOR_TUBE_004.md','FULL','Complete earlier read; repeated partial display during final preparation does not replace it. Current-source guards and complete physical coefficient route used conditionally.'),
    @('results/c018_topology/T020/authors/A/TUBE_GUARDS_REFINEMENT_005.md','FULL','Entire outer chart, all-degree tail and coefficient remainder refinement read.'),
    @('results/c018_topology/T020/authors/A/OLD_SMALLNESS_FINAL_TEST_006.md','FULL','Entire actual recurrence and Green route read. Its claimed missing complex-ball ratio is qualified by DOMAIN_QUALIFICATION_013; not adopted as an established gap.'),
    @('results/c018_topology/T020/lead/failures/001_SECANT_BETA_ORIGINALS/BINDING.json','FULL','Preservation metadata only. Peer C frozen contents were not read or used.')
)
foreach ($entry in $taskBAdditional) {
    $sourcePath = Join-Path $taskBWorkspace $entry[0]
    $sourceFile = Get-Item -LiteralPath $sourcePath
    $taskBEntries.Add([ordered]@{
        path = $entry[0]
        read_scope = $entry[1]
        scope_detail = $entry[2]
        bytes = $sourceFile.Length
        sha256 = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
        last_write_utc = $sourceFile.LastWriteTimeUtc.ToString('o')
        previous_capture_sha256 = $null
        unchanged_since_previous_capture = $null
        manifest_sha256 = $null
        manifest_matches = $null
    })
}
$taskBFreezeRoot = Join-Path $taskBWorkspace 'results/c018_topology/T020'
$taskBFreeze = Get-Content -LiteralPath (Join-Path $taskBFreezeRoot 'lead/failures/001_SECANT_BETA_ORIGINALS/BINDING.json') -Raw | ConvertFrom-Json
$taskBPreservation = @(
    foreach ($entry in $taskBFreeze) {
        if ($entry.source.StartsWith('authors/B/') -or $entry.source.StartsWith('prompt_lineage/')) {
            $originalHash = (Get-FileHash -LiteralPath (Join-Path $taskBFreezeRoot $entry.source) -Algorithm SHA256).Hash.ToLowerInvariant()
            $preservedHash = (Get-FileHash -LiteralPath (Join-Path $taskBFreezeRoot $entry.preserved) -Algorithm SHA256).Hash.ToLowerInvariant()
            [ordered]@{
                original = $entry.source
                preserved = $entry.preserved
                expected_sha256 = $entry.sha256
                original_sha256 = $originalHash
                preserved_sha256 = $preservedHash
                all_match = ($originalHash -eq $entry.sha256 -and $preservedHash -eq $entry.sha256)
            }
        }
    }
)
$taskBRecord = [ordered]@{
    captured_utc = [DateTime]::UtcNow.ToString('o')
    binding_scope = 'Current bytes at this metadata capture; not invented initial-read timestamps. No new mathematical computation or research request.'
    entries = $taskBEntries.ToArray()
    preserved_originals = $taskBPreservation
    user_steering_qualification = 'Latest direct message grants intended C111 complex radius-2r inclusion; recorded in DOMAIN_QUALIFICATION_013.md. It is author steering, not independent review.'
    unread = @(
        'Pending A007 and its eventual exact filename/content: UNREAD, not used.',
        'Frozen peer C mathematical files listed in root BINDING: UNREAD, metadata only.',
        'All unlisted sources/corpus/peer files and unlisted portions of PARTIAL sources remain UNREAD.',
        'C114 rejected packet001 is not substituted for packet002.'
    )
}
$taskBJsonPath = Join-Path $taskBOutput 'SOURCE_BINDINGS_REPAIR_012.json'
$taskBRecord | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath $taskBJsonPath -Encoding utf8
$taskBReadLines = [System.Collections.Generic.List[string]]::new()
$taskBReadLines.Add('# Read scope and exposure record')
$taskBReadLines.Add('')
$taskBReadLines.Add('FULL means the complete content was read at some point in this author session; PARTIAL states actual ranges. Repeated truncated displays are not represented as fresh complete reads. Source hashes bind the current capture, with previous-capture comparisons where available.')
$taskBReadLines.Add('')
$taskBReadLines.Add('Exact hashes, byte sizes and metadata are in SOURCE_BINDINGS_REPAIR_012.json. Earlier SOURCE_BINDINGS.json remains preserved. Root/peer author material and historical reviews are exposure/navigation, never verdict-as-proof. The source-ball qualification is DOMAIN_QUALIFICATION_013.md.')
$taskBReadLines.Add('')
$taskBReadLines.Add('| Source relative to workspace | Scope | Actual use / limitation |')
$taskBReadLines.Add('|---|---|---|')
foreach ($entry in $taskBEntries) {
    $detail = $entry.scope_detail.Replace('|','/')
    $taskBReadLines.Add("| $($entry.path) | $($entry.read_scope) | $detail |")
}
$taskBReadLines.Add('')
$taskBReadLines.Add('## UNREAD and qualification')
$taskBReadLines.Add('')
foreach ($item in $taskBRecord.unread) { $taskBReadLines.Add("- $item") }
$taskBReadLines.Add('- C105 and C095 partial scope is not expanded merely because A006 discusses additional original sections. Those additional routes are explicitly conditional author derivations in R009; no blanket original-proof re-audit is claimed.')
$taskBReadLines.Add('- The latest direct user steering supplies the intended common complex 2r inclusion; no newly completed A007 is claimed read. R009 section 10 and RESULT_REPAIRED_011 must be read with the saved qualification and final result.')
$taskBReadLines.Add('- No public corpus query, private candidate upload, service-memory success, verifier verdict or independent reviewer exchange occurred.')
$taskBReadLines.Add('- All own mathematical drafts were read during composition; originals are preserved and indexed by the errata. This is an author self-check, not independent review.')
$taskBReadLines | Set-Content -LiteralPath (Join-Path $taskBOutput 'READ_SCOPE.md') -Encoding utf8
$changedSources = @($taskBEntries | Where-Object { $_.unchanged_since_previous_capture -eq $false } | ForEach-Object { $_.path })
$manifestFailures = @($taskBEntries | Where-Object { $_.manifest_matches -eq $false } | ForEach-Object { $_.path })
$preservationFailures = @($taskBPreservation | Where-Object { -not $_.all_match })
[ordered]@{
    source_entries = $taskBEntries.Count
    previous_capture_compared = $taskBOld.entries.Count
    changed_since_previous_capture = $changedSources
    manifest_mismatches = $manifestFailures
    preserved_originals_compared = $taskBPreservation.Count
    preserved_original_mismatches = $preservationFailures
    produced = @('SOURCE_BINDINGS_REPAIR_012.json','READ_SCOPE.md')
} | ConvertTo-Json -Depth 8
