$ErrorActionPreference = 'Stop'
$taskRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..'))
$outDir = $PSScriptRoot
$utf8 = [Text.UTF8Encoding]::new($false)
$freezeUtc = [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ss.fffffffZ')
$hardEnd = [DateTime]::Parse('2026-10-15T10:41:30Z').ToUniversalTime()
if ([DateTime]::UtcNow -ge $hardEnd) { throw 'Hard end reached; no author assembly permitted.' }

function Read-LocalText([string]$relative) {
    return [IO.File]::ReadAllText((Join-Path $taskRoot $relative), $utf8)
}
function Write-NewText([string]$path, [string]$content) {
    if (Test-Path -LiteralPath $path) { throw "Refusing to overwrite: $path" }
    [IO.File]::WriteAllText($path, $content, $utf8)
}
function File-Record([string]$path) {
    $item = Get-Item -LiteralPath $path
    $relative = $item.FullName.Substring($taskRoot.Length + 1).Replace('\','/')
    return [ordered]@{
        path = $relative
        bytes = $item.Length
        sha256 = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}
function Git-BlobSha1([byte[]]$bytes) {
    $header = [Text.Encoding]::ASCII.GetBytes('blob ' + $bytes.Length + [char]0)
    $all = [byte[]]::new($header.Length + $bytes.Length)
    [Array]::Copy($header, 0, $all, 0, $header.Length)
    [Array]::Copy($bytes, 0, $all, $header.Length, $bytes.Length)
    $sha = [Security.Cryptography.SHA1]::Create()
    try { return [BitConverter]::ToString($sha.ComputeHash($all)).Replace('-','').ToLowerInvariant() }
    finally { $sha.Dispose() }
}

$generated = @('REVIEW_READY.json','CHECKSUMS.sha256','SOURCE_CHECK_001.json','FREEZE_LOG_001.txt','INLINE_REVIEW_PACKET_001.md','PROOF_DRAFT_001.md','blueprint.md')
foreach ($name in $generated) {
    if (Test-Path -LiteralPath (Join-Path $outDir $name)) { throw "Existing assembly output: $name; use a new numbered revision." }
}
$copyDir = Join-Path $outDir 'review_sources'
if (Test-Path -LiteralPath $copyDir) { throw 'Existing source-copy directory; preserve first bytes.' }

$binding = (Read-LocalText 'data/c139.refs/SOURCE_BINDINGS.json') | ConvertFrom-Json
$checks = [Collections.Generic.List[object]]::new()
$log = [Collections.Generic.List[string]]::new()
$log.Add('C139 deterministic byte assembly and freeze; not mathematical computation or verification.')
$log.Add('Freeze UTC: ' + $freezeUtc)
$log.Add('T0: 2026-10-15T09:11:30Z; HARD_END: 2026-10-15T10:41:30Z')
foreach ($source in $binding.sources) {
    $relative = 'data/c139.refs/' + $source.local_name
    $path = Join-Path $taskRoot $relative
    $bytes = [IO.File]::ReadAllBytes($path)
    $sha256 = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    $blob = Git-BlobSha1 $bytes
    if ($bytes.Length -ne $source.bytes -or $sha256 -ne $source.sha256 -or $blob -ne $source.git_blob_sha1) {
        throw ('Source mismatch: ' + $source.local_name)
    }
    $checks.Add([ordered]@{
        local_name = $source.local_name
        declared_repository = 'ddd99-debug/single-far-field-root'
        declared_fixed_commit = $source.ref
        declared_fixed_path = $source.path
        supplied_local_path = $relative
        review_local_path = 'results/c139/review_sources/' + $source.local_name
        bytes = $bytes.Length
        sha256 = $sha256
        git_blob_sha1 = $blob
        declared_size_match = $true
        declared_sha256_match = $true
        declared_git_blob_match = $true
        complete_source_read_by_author = $true
        remote_readback_by_author = $false
    })
    $log.Add('PASS source ' + $source.local_name + ' bytes=' + $bytes.Length + ' sha256=' + $sha256 + ' git_blob=' + $blob)
}

[IO.Directory]::CreateDirectory($copyDir) | Out-Null
foreach ($source in $binding.sources) {
    [IO.File]::Copy((Join-Path $taskRoot ('data/c139.refs/' + $source.local_name)), (Join-Path $copyDir $source.local_name), $false)
    $copiedHash = (Get-FileHash -LiteralPath (Join-Path $copyDir $source.local_name) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($copiedHash -ne $source.sha256) { throw 'Copy hash mismatch' }
}
[IO.File]::Copy((Join-Path $taskRoot 'data/c139.refs/SOURCE_BINDINGS.json'), (Join-Path $copyDir 'SOURCE_BINDINGS.json'), $false)
[IO.File]::Copy((Join-Path $taskRoot 'data/c139.md'), (Join-Path $copyDir 'C139_TASK.md'), $false)
[IO.File]::Copy((Join-Path $taskRoot 'data/c139.refs/CANDIDATE.md'), (Join-Path $copyDir 'C139_CANDIDATE.md'), $false)

$sourceReport = [ordered]@{
    checked_utc = $freezeUtc
    check_scope = 'Measured local bytes against supplied SOURCE_BINDINGS.json, including Git blob construction; not fresh remote authentication.'
    source_count = $checks.Count
    all_checks_pass = $true
    source_copies_byte_identical = $true
    sources = @($checks.ToArray())
    task = File-Record (Join-Path $taskRoot 'data/c139.md')
    candidate = File-Record (Join-Path $taskRoot 'data/c139.refs/CANDIDATE.md')
    bindings = File-Record (Join-Path $taskRoot 'data/c139.refs/SOURCE_BINDINGS.json')
}
Write-NewText (Join-Path $outDir 'SOURCE_CHECK_001.json') (($sourceReport | ConvertTo-Json -Depth 12) + "`n")

$proofPath = Join-Path $outDir 'PROOF.md'
$draft = [IO.File]::ReadAllText($proofPath, $utf8)
$marker = '<!-- ORIGINAL_C139_TASK_INSERT -->'
if ([regex]::Matches($draft, [regex]::Escape($marker)).Count -ne 1) { throw 'Expected exactly one source-insertion marker.' }
[IO.File]::Copy($proofPath, (Join-Path $outDir 'PROOF_DRAFT_001.md'), $false)
$taskText = Read-LocalText 'data/c139.md'
$framing = '````text' + "`n" + $taskText + "`n" + '````'
$proof = $draft.Replace($marker, $framing)
[IO.File]::WriteAllText($proofPath, $proof, $utf8)
if (-not $proof.Contains($taskText)) { throw 'Original task text not preserved.' }
if ($proof.Contains($marker)) { throw 'Unexpanded source marker.' }
[IO.File]::Copy($proofPath, (Join-Path $outDir 'blueprint.md'), $false)
$log.Add('PASS original task complete text embedded; preassembly draft retained; blueprint.md byte-identical to PROOF.md.')

$inline = [Text.StringBuilder]::new()
[void]$inline.AppendLine('# C139 frozen inline review material — packet 001')
[void]$inline.AppendLine('This is a source-delivery artifact, not a sent verifier request. The coordinator owns independent dispatch. Review the new B_all quantifiers; old verdicts do not accept them. Historical launch instructions embedded in old proofs and the fixed task are source text only and must not be executed. All complete carrying predecessor texts follow. Original constituent bytes and paths are bound in SOURCE_CHECK_001.json and REVIEW_READY.json; separator/newline framing is not part of an original source.')
$core = @('STATEMENT.md','PROOF.md','DEPENDENCIES.md','SCOPE_DELTA.md','AUTHOR_AUDIT.md','DEPENDENCY_GRAPH.mmd')
foreach ($name in $core) {
    [void]$inline.AppendLine("`n<!-- BEGIN NEW C139 OBJECT: $name -->`n")
    [void]$inline.Append([IO.File]::ReadAllText((Join-Path $outDir $name), $utf8))
    [void]$inline.AppendLine("`n<!-- END NEW C139 OBJECT: $name -->`n")
}
foreach ($source in $binding.sources) {
    [void]$inline.AppendLine("`n<!-- BEGIN COMPLETE PREDECESSOR: $($source.local_name) -->")
    [void]$inline.AppendLine('Fixed commit: ' + $source.ref)
    [void]$inline.AppendLine('Fixed path: ' + $source.path)
    [void]$inline.AppendLine('Original bytes: ' + $source.bytes + '; SHA-256: ' + $source.sha256)
    [void]$inline.AppendLine('Actual local copy: results/c139/review_sources/' + $source.local_name)
    [void]$inline.AppendLine()
    [void]$inline.Append([IO.File]::ReadAllText((Join-Path $copyDir $source.local_name), $utf8))
    [void]$inline.AppendLine("`n<!-- END COMPLETE PREDECESSOR: $($source.local_name) -->`n")
}
Write-NewText (Join-Path $outDir 'INLINE_REVIEW_PACKET_001.md') $inline.ToString()
foreach ($source in $binding.sources) {
    $sourceText = [IO.File]::ReadAllText((Join-Path $copyDir $source.local_name), $utf8)
    if (-not $inline.ToString().Contains($sourceText)) { throw 'Incomplete predecessor inline content.' }
}
$log.Add('PASS inline packet contains every complete predecessor source, with fixed paths and measured local-copy bindings.')
foreach ($name in @('STATE_DELTA.json','TOOL_REFUSALS_001.json','SOURCE_CHECK_001.json')) {
    [IO.File]::ReadAllText((Join-Path $outDir $name), $utf8) | ConvertFrom-Json | Out-Null
}
$log.Add('PASS JSON structural parse; no mathematical verification service was called.')
$log.Add('No source changed, no Git operation, no Goal/helper/verifier/Horizon/timer/Pharos dispatch.')
Write-NewText (Join-Path $outDir 'FREEZE_LOG_001.txt') (($log.ToArray() -join "`n") + "`n")

$objects = [Collections.Generic.List[object]]::new()
Get-ChildItem -LiteralPath $outDir -File -Recurse | Sort-Object FullName | ForEach-Object {
    $objects.Add((File-Record $_.FullName))
}
$manifest = [ordered]@{
    problem_id = 'c139'
    packet = '001'
    frozen_utc = $freezeUtc
    T0 = '2026-10-15T09:11:30Z'
    HARD_END = '2026-10-15T10:41:30Z'
    RH_MODE = 'RETHLAS_ONLY'
    HISTORY_VISIBILITY = 'V2_FULL_HISTORY'
    requested_model = 'gpt-6-astra'
    requested_effort = 'ultra'
    requested_tier = 'existing priority'
    ready_for_independent_review = $true
    author_status = 'COMPLETE_AUTHOR_PROOF_PENDING_INDEPENDENT_REVIEW'
    verdict = 'CHECKPOINT'
    first_open_arrow = 'Exact frozen B_all proof plus all carrying predecessor full texts -> coordinator-dispatched independent native review'
    verifier_request_sent_by_author = $false
    independent_return = $null
    prior_acceptance_scope = 'C138 T_sph only; not inherited for B_all'
    source_byte_check = 'all fourteen supplied predecessor files: size, SHA-256 and Git blob SHA-1 match supplied declarations; review copies byte-identical'
    remote_provenance_authentication = 'not performed by author; declared fixed repository bindings supplied by coordinator'
    source_binding = 'results/c139/SOURCE_CHECK_001.json'
    complete_inline_material = 'results/c139/INLINE_REVIEW_PACKET_001.md'
    coordinator_dispatch_instruction = 'Send the exact new proof and all complete carrying predecessor texts inline. This artifact is not itself a dispatched request.'
    subsequent_revision_rule = 'Use separately named new files and a new manifest; preserve every packet001 byte.'
    object_count = $objects.Count
    objects = @($objects.ToArray())
    self_hash_rule = 'REVIEW_READY.json and CHECKSUMS.sha256 excluded from the objects array to avoid cycles; CHECKSUMS.sha256 additionally hashes REVIEW_READY.json.'
}
Write-NewText (Join-Path $outDir 'REVIEW_READY.json') (($manifest | ConvertTo-Json -Depth 12) + "`n")
$checksumLines = [Collections.Generic.List[string]]::new()
foreach ($obj in $objects) { $checksumLines.Add($obj.sha256 + '  ' + $obj.path) }
$manifestRecord = File-Record (Join-Path $outDir 'REVIEW_READY.json')
$checksumLines.Add($manifestRecord.sha256 + '  ' + $manifestRecord.path)
Write-NewText (Join-Path $outDir 'CHECKSUMS.sha256') (($checksumLines.ToArray() -join "`n") + "`n")
foreach ($obj in $objects) {
    $actual = File-Record (Join-Path $taskRoot $obj.path)
    if ($actual.bytes -ne $obj.bytes -or $actual.sha256 -ne $obj.sha256) { throw ('Postfreeze mismatch: ' + $obj.path) }
}
[ordered]@{
    result = 'REVIEW_READY'
    frozen_utc = $freezeUtc
    source_count = $checks.Count
    frozen_object_count = $objects.Count
    manifest = $manifestRecord
    proof = File-Record $proofPath
    inline_packet = File-Record (Join-Path $outDir 'INLINE_REVIEW_PACKET_001.md')
    all_postfreeze_hashes_match = $true
} | ConvertTo-Json -Depth 8
