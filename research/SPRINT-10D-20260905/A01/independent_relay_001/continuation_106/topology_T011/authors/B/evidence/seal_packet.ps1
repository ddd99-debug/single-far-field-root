$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$expectedRoot = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
if ($workspaceRoot.TrimEnd('\') -ne $expectedRoot.TrimEnd('\')) { throw 'Unexpected workspace' }
$authorRoot = (Resolve-Path -LiteralPath 'results/c018_topology/T011/authors/B').Path
if (-not $authorRoot.StartsWith($workspaceRoot + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Author path outside workspace' }
Copy-Item -LiteralPath (Join-Path $authorRoot 'TORUS_PROOF.md') -Destination (Join-Path $authorRoot 'PROOF.md')
Copy-Item -LiteralPath (Join-Path $authorRoot 'TORUS_STATEMENT.md') -Destination (Join-Path $authorRoot 'STATEMENT.md')
$selectedNames = @('TORUS_PROOF.md','TORUS_STATEMENT.md','PROOF.md','STATEMENT.md','CALIBRATION_CONFOCAL_PROOF_001.md','CALIBRATION_CONFOCAL_STATEMENT_001.md','evidence/C095_TORUS_OPERATOR_EXACT.tex')
$selectedBindings = foreach ($name in $selectedNames) {
    $itemPath = Join-Path $authorRoot $name
    [ordered]@{ path=$name; bytes=(Get-Item -LiteralPath $itemPath).Length; sha256=(Get-FileHash -LiteralPath $itemPath -Algorithm SHA256).Hash.ToLowerInvariant() }
}
$sourcePath = Join-Path $workspaceRoot 'inputs/c106/C095_v003/manuscript/appendices/torus_operator.tex'
$sourceHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
if ($sourceHash -ne '86aefcd4b15e4bae957fe0d438740f36c02562945307febfdb8135f6a7ec5565') { throw 'Staged torus source differs from manifest' }
if ($selectedBindings[0].sha256 -ne $selectedBindings[2].sha256) { throw 'Proof alias differs' }
if ($selectedBindings[1].sha256 -ne $selectedBindings[3].sha256) { throw 'Statement alias differs' }
if ($selectedBindings[6].sha256 -ne $sourceHash) { throw 'Exact source copy differs' }
$publicBindings = foreach ($name in @('LOCAL_ONLY/1603.00499.pdf','LOCAL_ONLY/1603.00499.txt')) {
    $itemPath = Join-Path $authorRoot $name
    [ordered]@{ path=$name; bytes=(Get-Item -LiteralPath $itemPath).Length; sha256=(Get-FileHash -LiteralPath $itemPath -Algorithm SHA256).Hash.ToLowerInvariant(); archive_policy='LOCAL_ONLY_DO_NOT_UPLOAD' }
}
$binding = [ordered]@{
    role='AUTHOR_B'; problem='c018_topology/T011'; sealed_utc=[DateTime]::UtcNow.ToString('o');
    acceptance='AUTHOR_RESEARCH'; verification='NOT_SUBMITTED'; terminal_verdict='CHECKPOINT';
    selected=$selectedBindings; source_original='inputs/c106/C095_v003/manuscript/appendices/torus_operator.tex'; source_sha256=$sourceHash;
    public_corpus=$publicBindings; own_pending_requests=0; descendants=0; backend='UNKNOWN'
}
$binding | ConvertTo-Json -Depth 7 | Set-Content -LiteralPath (Join-Path $authorRoot 'BINDING.json') -Encoding utf8
$receipt = @(
    'B packet seal completed; mathematical status AUTHOR_RESEARCH / NOT_SUBMITTED.',
    ('Torus proof SHA256: ' + $selectedBindings[0].sha256),
    ('Torus statement SHA256: ' + $selectedBindings[1].sha256),
    ('Exact C095 torus source SHA256: ' + $sourceHash),
    ('Preserved confocal proof SHA256: ' + $selectedBindings[4].sha256),
    'Proof and statement aliases byte-equal; exact source copy byte-equal.',
    'Owned pending requests0; descendants0; no Goal or canonical action.',
    'Public PDF and text are LOCAL_ONLY_DO_NOT_UPLOAD.'
)
$receipt | Set-Content -LiteralPath (Join-Path $authorRoot 'evidence/SEAL_OUTPUT.txt') -Encoding utf8
$checksumPath = Join-Path $authorRoot 'CHECKSUMS.sha256'
$fileList = Get-ChildItem -LiteralPath $authorRoot -File -Recurse | Where-Object { $_.FullName -ne $checksumPath } | Sort-Object FullName
$checksumLines = foreach ($file in $fileList) {
    $relativeName=$file.FullName.Substring($authorRoot.Length+1).Replace('\','/')
    ((Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $relativeName)
}
$checksumLines | Set-Content -LiteralPath $checksumPath -Encoding utf8
foreach ($line in (Get-Content -LiteralPath $checksumPath)) {
    $parts=$line -split '  ',2
    $verifyPath=Join-Path $authorRoot $parts[1]
    if ((Get-FileHash -LiteralPath $verifyPath -Algorithm SHA256).Hash.ToLowerInvariant() -ne $parts[0]) { throw ('Checksum mismatch: '+$parts[1]) }
}
$receipt
('All '+$fileList.Count+' listed artifact checksums read back successfully.')
