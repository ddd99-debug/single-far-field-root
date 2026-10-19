$ErrorActionPreference='Stop'
$taskRoot=(Resolve-Path -LiteralPath '.').Path
$packetRoot=Join-Path $taskRoot 'results/R008_B'
$memoryRoot=Join-Path $taskRoot 'memory/cb2d/CB2D-R001-20261016'
$snapshotRoot=Join-Path $packetRoot 'memory_snapshot_003'
$qaPath=Join-Path $packetRoot 'QA_LOG_003.json'
$checksumPath=Join-Path $packetRoot 'CHECKSUMS_002.sha256'
foreach($target in @($snapshotRoot,$qaPath,$checksumPath)) {
    if(Test-Path -LiteralPath $target) { throw "Immutable target exists: $target" }
    $full=[IO.Path]::GetFullPath($target)
    if(-not $full.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Output escaped workspace' }
}
$oldSet=@{}
$oldCount=0
foreach($line in Get-Content -LiteralPath (Join-Path $packetRoot 'CHECKSUMS.sha256')) {
    if($line -notmatch '^([0-9a-fA-F]{64})  (.+)$') { throw 'Malformed old manifest' }
    $expected=$Matches[1].ToLowerInvariant()
    $relative=$Matches[2].Replace('\','/')
    $oldSet[$relative]=$true
    $file=Join-Path $packetRoot $relative
    $actual=(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
    if($actual -ne $expected) { throw "Changed old file: $relative" }
    $oldCount++
}
$oldSet['CHECKSUMS.sha256']=$true
$index=Get-Content -Raw -LiteralPath 'input/R007_EXACT_INPUTS.json' | ConvertFrom-Json -AsHashtable
foreach($entry in $index.files) {
    $path=Join-Path 'data/cb2d/CB2D-R001-20261016.refs' $entry.path
    $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    if($hash -ne $entry.sha256 -or (Get-Item -LiteralPath $path).Length -ne $entry.bytes) { throw "Fixed input changed: $path" }
}
$supplement=Get-Content -Raw -LiteralPath 'input/SOURCE_SUPPLEMENT_002.json' | ConvertFrom-Json -AsHashtable
foreach($entry in $supplement.files) {
    $hash=(Get-FileHash -LiteralPath $entry.delivered_path -Algorithm SHA256).Hash.ToLowerInvariant()
    if($hash -ne $entry.sha256 -or (Get-Item -LiteralPath $entry.delivered_path).Length -ne $entry.bytes) { throw "Supplement changed: $($entry.delivered_path)" }
}
$jsonCount=0
foreach($file in Get-ChildItem -LiteralPath $packetRoot -File -Filter '*.json') {
    if(-not $oldSet.ContainsKey($file.Name)) { Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json -AsHashtable | Out-Null; $jsonCount++ }
}
New-Item -ItemType Directory -Path $snapshotRoot | Out-Null
$memoryCount=0
$memoryLines=0
foreach($file in Get-ChildItem -LiteralPath $memoryRoot -File) {
    if($file.Extension -eq '.jsonl') {
        foreach($line in Get-Content -LiteralPath $file.FullName) {
            if($line.Trim().Length) { $line | ConvertFrom-Json -AsHashtable | Out-Null; $memoryLines++ }
        }
    } elseif($file.Extension -eq '.json') { Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json -AsHashtable | Out-Null }
    Copy-Item -LiteralPath $file.FullName -Destination (Join-Path $snapshotRoot $file.Name)
    $memoryCount++
}
$qa=[ordered]@{
    status='PASS';at_utc=[DateTime]::UtcNow.ToString('o');problem_id='cb2d/CB2D-R001-20261016';
    old_001_artifacts_verified=$oldCount;old_001_manifest_sha256=(Get-FileHash -LiteralPath (Join-Path $packetRoot 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant();
    indexed_R007_verified=@($index.files).Count;supplement_verified=@($supplement.files).Count;
    new_json_parsed=$jsonCount;memory_files_snapshotted=$memoryCount;native_memory_jsonl_records_parsed=$memoryLines;
    memory_snapshot_boundary='Includes proof, residual, result, author QA, antecedent supplement, state delta and branch return; later archival receipt may be appended to live memory separately.';
    mathematical_evidence='AUTHOR_RESEARCH only; integrity checks are not independent proof verification';
    source_quantifiers_changed=$false;outside_workspace_access=$false;new_model_or_agent=$false;whole_problem_verifier_called=$false;
    terminal_verdict='CHECKPOINT';R008_ended=$false
}
[IO.File]::WriteAllText($qaPath,($qa|ConvertTo-Json -Depth 10)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
$lines=foreach($file in Get-ChildItem -LiteralPath $packetRoot -Recurse -File | Sort-Object FullName) {
    $relative=[IO.Path]::GetRelativePath($packetRoot,$file.FullName).Replace('\','/')
    if(-not $oldSet.ContainsKey($relative) -and $relative -ne 'CHECKSUMS_002.sha256') {
        $hash=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
        "$hash  $relative"
    }
}
[IO.File]::WriteAllText($checksumPath,($lines -join [Environment]::NewLine)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
$verified=0
foreach($line in Get-Content -LiteralPath $checksumPath) {
    if($line -notmatch '^([0-9a-fA-F]{64})  (.+)$') { throw 'Malformed new manifest' }
    $expected=$Matches[1].ToLowerInvariant(); $path=Join-Path $packetRoot $Matches[2]
    if((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) { throw "New hash mismatch: $path" }
    $verified++
}
[ordered]@{status='PASS';new_artifacts_verified=$verified;old_artifacts_verified=$oldCount;indexed_R007=@($index.files).Count;supplement=@($supplement.files).Count;memory_files=$memoryCount;checksum_manifest_sha256=(Get-FileHash -LiteralPath $checksumPath -Algorithm SHA256).Hash.ToLowerInvariant();terminal_verdict='CHECKPOINT';R008_ended=$false}|ConvertTo-Json -Depth 5


