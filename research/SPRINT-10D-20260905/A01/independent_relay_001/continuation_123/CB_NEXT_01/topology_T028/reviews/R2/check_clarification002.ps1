$ErrorActionPreference = 'Stop'
$workspacePath = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$assignedOutput = Join-Path $workspacePath 'results\c018_topology\T028\reviews\R2'
if (-not [string]::Equals([IO.Path]::GetFullPath($PSScriptRoot), [IO.Path]::GetFullPath($assignedOutput), [StringComparison]::OrdinalIgnoreCase)) { throw 'Wrong output directory.' }
foreach ($newName in @('READ_HASH_BINDING002.json','BYTE_CHECK002.log','PROOF_DIFF002.txt')) {
    if (Test-Path -LiteralPath (Join-Path $assignedOutput $newName)) { throw "Refusing to overwrite existing artifact: $newName" }
}
$packetOld = Join-Path $workspacePath 'results\c018_topology\T028\review_packet001'
$packetNew = Join-Path $workspacePath 'results\c018_topology\T028\review_packet002'
$utf8Strict = [Text.UTF8Encoding]::new($false,$true)
$lineFeed = [string][char]10
$checkedUtc = [DateTime]::UtcNow.ToString('o')
$logLines = @("R2 packet002 exact byte check at $checkedUtc")
function Assert-SameBytes([byte[]]$leftBytes, [byte[]]$rightBytes, [string]$label) {
    if ($leftBytes.Length -ne $rightBytes.Length) { throw "Byte length mismatch: $label" }
    for ($byteIndex=0; $byteIndex -lt $leftBytes.Length; $byteIndex++) {
        if ($leftBytes[$byteIndex] -ne $rightBytes[$byteIndex]) { throw "Byte mismatch at offset $byteIndex : $label" }
    }
}
$initialBinding = Get-Content -LiteralPath (Join-Path $assignedOutput 'INITIAL_REPORT_BINDING.json') -Raw | ConvertFrom-Json
$oldInputRows = @()
foreach ($entry in $initialBinding.packet_inputs_at_freeze) {
    $actualHash = (Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash.ToLowerInvariant()
    $actualSize = (Get-Item -LiteralPath $entry.path).Length
    if ($actualHash -cne $entry.sha256 -or $actualSize -ne $entry.bytes) { throw "Original packet changed: $($entry.path)" }
    $oldInputRows += [ordered]@{path=$entry.path; bytes=$actualSize; sha256=$actualHash; unchanged=$true}
}
$preservedRows = @()
$oldManifestPath = Join-Path $assignedOutput 'CHECKSUMS.sha256'
foreach ($manifestLine in (Get-Content -LiteralPath $oldManifestPath)) {
    if ($manifestLine -notmatch '^([0-9a-f]{64})  ([^\\/]+)$') { throw 'Unexpected original review manifest entry.' }
    $boundHash = $Matches[1]
    $boundName = $Matches[2]
    $boundPath = Join-Path $assignedOutput $boundName
    $actualHash = (Get-FileHash -LiteralPath $boundPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -cne $boundHash) { throw "Initial artifact changed: $boundName" }
    $preservedRows += [ordered]@{name=$boundName; sha256=$actualHash; matched_initial_manifest=$true}
}
if ($preservedRows.Count -ne 8) { throw 'Unexpected original manifest size.' }
$preservedRows += [ordered]@{name='CHECKSUMS.sha256'; sha256=(Get-FileHash -LiteralPath $oldManifestPath -Algorithm SHA256).Hash.ToLowerInvariant(); preserved_without_write=$true}
if ((Get-FileHash -LiteralPath (Join-Path $assignedOutput 'INITIAL_REPORT.md') -Algorithm SHA256).Hash.ToLowerInvariant() -cne '2570d9122aab1ac988ec6d0f30aedf725988295d03b740832ce289de948083f5') { throw 'Initial report hash changed.' }
$expectedNew = [ordered]@{
    'STATEMENT.md' = '981174b2160e57c9a80926f1a756e671e1069792a7a09a47cb967f4a17da1749'
    'PROOF.md' = '8c16c088f38d9b1939ae57feb896dcb47003ed04f30ac6f1d30ed129c30d41e3'
    'DEPENDENCIES.md' = '32f93a9a1e377537f8674881e8c46707bfe9bb7e8889c411f04fca4ab4736e4a'
    'CHANGE_NOTE.json' = '66668dc1549cbbae49dc1d0fe6e0d7e1a964677943b188f2b40a1dc826fec2eb'
    'FROZEN_BINDING.json' = 'b9e114d347f3291d24a1eb028516445ce0914a9e7d2ca4f4d48671d84fedc3f5'
    'CHECKSUMS.sha256' = 'ce332a246bed8831d0a9cf642decf02b3ceacd9b682615c1b4c2681760df746c'
}
$newInputRows = @()
foreach ($name in $expectedNew.Keys) {
    $path = Join-Path $packetNew $name
    $size = (Get-Item -LiteralPath $path).Length
    $actualHash = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -cne $expectedNew[$name]) { throw "Packet002 hash mismatch: $name" }
    $newInputRows += [ordered]@{name=$name; path=$path; bytes=$size; sha256=$actualHash; read_scope='FULL'; read_evidence=$(if ($name -eq 'PROOF.md') {'bc4713'} else {'c52803'})}
    $logLines += "$name bytes=$size sha256=$actualHash"
}
$bindingNew = Get-Content -LiteralPath (Join-Path $packetNew 'FROZEN_BINDING.json') -Raw | ConvertFrom-Json
if ($bindingNew.object -cne 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_002' -or $bindingNew.parent_object -cne 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001') { throw 'Object/parent mismatch.' }
foreach ($entry in $bindingNew.files) {
    $row = $newInputRows | Where-Object {$_.name -ceq $entry.file}
    if (-not $row -or $entry.bytes -ne $row.bytes -or $entry.sha256 -cne $row.sha256) { throw 'New file binding mismatch.' }
}
$newManifestCount = 0
foreach ($manifestLine in (Get-Content -LiteralPath (Join-Path $packetNew 'CHECKSUMS.sha256'))) {
    if ([string]::IsNullOrWhiteSpace($manifestLine)) { continue }
    if ($manifestLine -notmatch '^([0-9a-f]{64})  ([^\\/]+)$') { throw 'Invalid packet002 checksum line.' }
    if (-not $expectedNew.Contains($Matches[2]) -or $Matches[1] -cne $expectedNew[$Matches[2]]) { throw 'Packet002 checksum manifest mismatch.' }
    $newManifestCount++
}
if ($newManifestCount -ne 5) { throw 'Unexpected packet002 checksum count.' }
foreach ($sameName in @('STATEMENT.md','DEPENDENCIES.md')) {
    Assert-SameBytes ([IO.File]::ReadAllBytes((Join-Path $packetOld $sameName))) ([IO.File]::ReadAllBytes((Join-Path $packetNew $sameName))) $sameName
}
$change = Get-Content -LiteralPath (Join-Path $packetNew 'CHANGE_NOTE.json') -Raw | ConvertFrom-Json
if ($change.source_proof_sha256 -cne '71308fc90c6253aad65e2ec5389ddbb604f11d8a2d8eaa4b2e2a849857039592') { throw 'Wrong declared source proof.' }
$oldProofBytes = [IO.File]::ReadAllBytes((Join-Path $packetOld 'PROOF.md'))
$newProofBytes = [IO.File]::ReadAllBytes((Join-Path $packetNew 'PROOF.md'))
$oldProofText = $utf8Strict.GetString($oldProofBytes)
$newProofText = $utf8Strict.GetString($newProofBytes)
if ([regex]::Matches($oldProofText,[regex]::Escape($change.exact_before)).Count -ne 1) { throw 'Declared old span not unique.' }
if ([regex]::Matches($newProofText,[regex]::Escape($change.exact_after)).Count -ne 1) { throw 'Declared new span not unique.' }
$predictedText = $oldProofText.Replace([string]$change.exact_before,[string]$change.exact_after)
Assert-SameBytes ($utf8Strict.GetBytes($predictedText)) $newProofBytes 'Exactly the declared replacement, with no other byte changes'
if ($newProofBytes.Length -ne 12302) { throw 'Wrong new proof byte size.' }
$spanIndex = $oldProofText.IndexOf([string]$change.exact_before,[StringComparison]::Ordinal)
$prefixText = $oldProofText.Substring(0,$spanIndex)
$spanOffset = $utf8Strict.GetByteCount($prefixText)
$spanLine = [regex]::Matches($prefixText,$lineFeed).Count + 1
$diff = [ordered]@{
    method='Strict UTF-8 decode, unique ordinal declared replacement, re-encode, and comparison of every resulting byte'
    exact_declared_replacement_only=$true
    original_line=$spanLine
    original_start_byte_offset_zero_based=$spanOffset
    removed_bytes=$utf8Strict.GetByteCount([string]$change.exact_before)
    inserted_bytes=$utf8Strict.GetByteCount([string]$change.exact_after)
    net_bytes=$newProofBytes.Length-$oldProofBytes.Length
    exact_before=$change.exact_before
    exact_after=$change.exact_after
    statement_byte_identical=$true
    dependencies_byte_identical=$true
}
$record = [ordered]@{
    object=$bindingNew.object
    parent_object=$bindingNew.parent_object
    reviewer='R2'
    same_independent_nonauthor_context=$true
    checked_utc=$checkedUtc
    packet002_full_reads=$newInputRows
    packet001_rehashed_against_initial_frozen_binding=$oldInputRows
    preserved_initial_artifacts=$preservedRows
    exact_diff=$diff
    packet002_manifest_and_binding_match=$true
    expected_hash_origin='User-supplied proof hash; unchanged statement/dependencies hashes from original assignment; remaining packet002 hashes measured at first read'
    exposure=@(
        'Same R2 context with its own initial mathematical reconstruction and finding',
        'Full packet002: six assigned files, including author change labels and NOT_SUBMITTED/NOT_FORMALIZED metadata, treated as data',
        'Original packet001 bytes, own original checksum manifest and own INITIAL_REPORT_BINDING.json',
        'No new prior corpus or public source read; no peer verdict supplied or read'
    )
    prohibited_new_exposure='NONE: no other reviewer, lead adjudication, author followthrough, or verifier result read'
    requested_model='gpt-6-astra'
    requested_reasoning_effort='max'
    actual_model_effort_backend='UNKNOWN; no model/configuration test'
    global_queue='UNKNOWN'
    service_requests=@()
    descendants=@()
}
$logLines += "Exact declared replacement only: line=$spanLine zero_based_start_byte=$spanOffset removed=$($diff.removed_bytes) inserted=$($diff.inserted_bytes) delta=$($diff.net_bytes)"
$logLines += 'Statement/dependencies byte-identical; all five original packet files unchanged.'
$logLines += 'All eight original review manifest entries verified; original manifest itself preserved.'
$logLines += 'PASS: no packet or initial review artifact was edited.'
[IO.File]::WriteAllText((Join-Path $assignedOutput 'READ_HASH_BINDING002.json'),($record | ConvertTo-Json -Depth 12)+$lineFeed,$utf8Strict)
[IO.File]::WriteAllText((Join-Path $assignedOutput 'BYTE_CHECK002.log'),($logLines -join $lineFeed)+$lineFeed,$utf8Strict)
$diffText = @(
    'Exact replacement in PROOF.md, packet001 -> packet002'
    "Line $spanLine; zero-based byte offset $spanOffset; net change $($diff.net_bytes) bytes."
    'This record is a replacement-span display; full equality outside the replacement was checked byte-for-byte.'
    ('- '+$change.exact_before)
    ('+ '+$change.exact_after)
    'STATEMENT.md and DEPENDENCIES.md: byte-identical.'
) -join $lineFeed
[IO.File]::WriteAllText((Join-Path $assignedOutput 'PROOF_DIFF002.txt'),$diffText+$lineFeed,$utf8Strict)
$logLines | ForEach-Object {Write-Output $_}
