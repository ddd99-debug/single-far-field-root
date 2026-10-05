param([switch]$Persist)
$ErrorActionPreference = 'Stop'
$r1ParentRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../review_packet001'))
$r1CurrentRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../review_packet002'))
$r1ExpectedBinding = 'e39e12d56cee114194210c4c3075fed36a42e64b9a622cf8046340f2d8b9db97'
$r1ExpectedProof = '36e541230cd16ff8ebabe52f09c188185770813cf622110c8416e0bb456b875a'
$r1ExpectedStatement = '5baafc4348c9bd9bf4d42cca9587d0e08d54fb668e9a435ead71e03c868318b1'
$r1ExpectedFirst = 'ef426ac74d29dc14ca0344c675cc5a3f7bb45107502cc46f2ccd076200609c62'
$r1ExpectedParentBinding = 'de90fa7e4e955493d8c5868d91a1f4aada6d4356fb3cf4dfeffcdb2aa414f1c5'
function Get-R1Hash([string]$LiteralPath) {
    (Get-FileHash -LiteralPath $LiteralPath -Algorithm SHA256).Hash.ToLowerInvariant()
}
$r1CurrentBindingHash = Get-R1Hash (Join-Path $r1CurrentRoot 'BINDING.json')
$r1ParentBindingHash = Get-R1Hash (Join-Path $r1ParentRoot 'BINDING.json')
$r1FirstHash = Get-R1Hash (Join-Path $PSScriptRoot 'FIRST_REPORT.md')
if ($r1CurrentBindingHash -ne $r1ExpectedBinding -or $r1ParentBindingHash -ne $r1ExpectedParentBinding -or $r1FirstHash -ne $r1ExpectedFirst) { throw 'Binding or first-report hash mismatch' }
$r1CurrentBinding = Get-Content -LiteralPath (Join-Path $r1CurrentRoot 'BINDING.json') -Raw | ConvertFrom-Json
$r1ParentBinding = Get-Content -LiteralPath (Join-Path $r1ParentRoot 'BINDING.json') -Raw | ConvertFrom-Json
if ($r1CurrentBinding.parent_binding_sha256 -ne $r1ParentBindingHash) { throw 'Parent lineage mismatch' }
$r1Checks = @(foreach ($r1Entry in $r1CurrentBinding.files) {
    $r1Path = [System.IO.Path]::GetFullPath((Join-Path $r1CurrentRoot $r1Entry.path))
    if (-not $r1Path.StartsWith($r1CurrentRoot + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Path escapes current packet' }
    $r1Hash = Get-R1Hash $r1Path
    $r1Length = (Get-Item -LiteralPath $r1Path).Length
    if ($r1Hash -ne $r1Entry.sha256 -or $r1Length -ne $r1Entry.bytes) { throw ('Current file mismatch: '+$r1Entry.path) }
    $r1ParentEntry = $r1ParentBinding.files | Where-Object path -eq $r1Entry.path
    $r1Identical = $null
    if ($r1ParentEntry) {
        $r1ParentPath = Join-Path $r1ParentRoot $r1Entry.path
        if ((Get-R1Hash $r1ParentPath) -ne $r1ParentEntry.sha256 -or (Get-Item -LiteralPath $r1ParentPath).Length -ne $r1ParentEntry.bytes) { throw 'Parent input changed' }
        $r1Identical = [Convert]::ToBase64String([IO.File]::ReadAllBytes($r1Path)) -ceq [Convert]::ToBase64String([IO.File]::ReadAllBytes($r1ParentPath))
        if ($r1Entry.path -ne 'PROOF.md' -and -not $r1Identical) { throw 'An allegedly unchanged input changed' }
    }
    [ordered]@{path=$r1Entry.path;expected_bytes=$r1Entry.bytes;actual_bytes=$r1Length;expected_sha256=$r1Entry.sha256;actual_sha256=$r1Hash;binding_match=$true;present_in_parent=[bool]$r1ParentEntry;byte_identical_to_parent=$r1Identical}
})
if (($r1Checks | Where-Object path -eq 'PROOF.md').actual_sha256 -ne $r1ExpectedProof) { throw 'User proof hash mismatch' }
if (($r1Checks | Where-Object path -eq 'STATEMENT.md').actual_sha256 -ne $r1ExpectedStatement) { throw 'User statement hash mismatch' }
$r1Utf8 = [Text.UTF8Encoding]::new($false,$true)
$r1ParentProofBytes = [IO.File]::ReadAllBytes((Join-Path $r1ParentRoot 'PROOF.md'))
$r1CurrentProofBytes = [IO.File]::ReadAllBytes((Join-Path $r1CurrentRoot 'PROOF.md'))
$r1ParentText = $r1Utf8.GetString($r1ParentProofBytes)
$r1HasCrLf = $r1ParentText.Contains("`r`n")
$r1HasBareLf = $r1ParentText.Replace("`r`n",'').Contains("`n")
if ($r1HasCrLf -and $r1HasBareLf) { throw 'Mixed parent line endings require separate inspection' }
$r1Newline = if ($r1HasCrLf) { "`r`n" } else { "`n" }
$r1Diff = Get-Content -LiteralPath (Join-Path $r1CurrentRoot 'REPAIR_TEXT_DIFF.json') -Raw | ConvertFrom-Json
if ($r1Diff.changes.Count -ne 2 -or $r1Diff.parent_proof_sha256 -ne (Get-R1Hash (Join-Path $r1ParentRoot 'PROOF.md')) -or $r1Diff.new_proof_sha256 -ne $r1ExpectedProof) { throw 'Diff lineage mismatch' }
$r1Reconstructed = $r1ParentText
$r1EditRecords = @(foreach ($r1Change in $r1Diff.changes) {
    if ($r1Change.PSObject.Properties.Name -contains 'old') {
        $r1Old = $r1Change.old.Replace("`n",$r1Newline)
        $r1New = $r1Change.new.Replace("`n",$r1Newline)
        $r1Matches = [regex]::Matches($r1Reconstructed,[regex]::Escape($r1Old)).Count
        if ($r1Matches -ne 1) { throw 'Replacement is not uniquely anchored' }
        $r1Reconstructed = $r1Reconstructed.Replace($r1Old,$r1New)
        [ordered]@{kind=$r1Change.kind;operation='exact replacement';anchor_occurrences=$r1Matches}
    } else {
        $r1Anchor = $r1Change.insert_before
        $r1Inserted = $r1Change.inserted.Replace("`n",$r1Newline)
        $r1Matches = [regex]::Matches($r1Reconstructed,[regex]::Escape($r1Anchor)).Count
        if ($r1Matches -ne 1) { throw 'Insertion is not uniquely anchored' }
        $r1Reconstructed = $r1Reconstructed.Replace($r1Anchor,$r1Inserted+$r1Anchor)
        [ordered]@{kind=$r1Change.kind;operation='exact insertion';anchor_occurrences=$r1Matches}
    }
})
$r1ReconstructedBytes = $r1Utf8.GetBytes($r1Reconstructed)
$r1ExactReconstruction = [Convert]::ToBase64String($r1ReconstructedBytes) -ceq [Convert]::ToBase64String($r1CurrentProofBytes)
if (-not $r1ExactReconstruction) { throw 'Actual proof has differences beyond the declared exact edits' }
$r1Hasher = [Security.Cryptography.SHA256]::Create()
try { $r1ReconstructedHash = [BitConverter]::ToString($r1Hasher.ComputeHash($r1ReconstructedBytes)).Replace('-','').ToLowerInvariant() } finally { $r1Hasher.Dispose() }
$r1OriginalRecords = @(foreach ($r1Line in (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'CHECKSUMS.sha256'))) {
    if ($r1Line -notmatch '^([a-f0-9]{64})  (.+)$') { throw 'Invalid original checksum record' }
    $r1PriorHash = $Matches[1]
    $r1PriorName = $Matches[2]
    $r1PriorActual = Get-R1Hash (Join-Path $PSScriptRoot $r1PriorName)
    if ($r1PriorActual -ne $r1PriorHash) { throw ('Original R1 evidence changed: '+$r1PriorName) }
    [ordered]@{file=$r1PriorName;sha256=$r1PriorActual;matches_original_checksum=$true}
})
$r1Record = [ordered]@{
    role='R1';checked_at_utc=[DateTime]::UtcNow.ToString('o');packet='review_packet002'
    binding_actual_sha256=$r1CurrentBindingHash;parent_binding_sha256=$r1ParentBindingHash
    proof_actual_sha256=$r1ExpectedProof;statement_actual_sha256=$r1ExpectedStatement
    first_report_actual_sha256=$r1FirstHash;first_report_unchanged=$true
    file_count=$r1Checks.Count;all_input_bindings_match=$true;files=$r1Checks
    parent_line_endings=$(if($r1HasCrLf){'CRLF'}else{'LF'})
    exact_declared_edits_reconstruct_all_proof_bytes=$r1ExactReconstruction
    reconstructed_proof_sha256=$r1ReconstructedHash;edits=$r1EditRecords
    original_r1_evidence_unchanged=$r1OriginalRecords
    original_checksum_file_sha256=(Get-R1Hash (Join-Path $PSScriptRoot 'CHECKSUMS.sha256'))
    excluded_original_sources_opened=$false
}
$r1Json = $r1Record | ConvertTo-Json -Depth 12
if ($Persist) {
    $r1Dest = Join-Path $PSScriptRoot 'PACKET002_BINDING_CHECKS.json'
    if (Test-Path -LiteralPath $r1Dest) { throw 'Preserve existing packet002 audit; rerun without -Persist' }
    [IO.File]::WriteAllText($r1Dest,$r1Json+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
}
$r1Json
