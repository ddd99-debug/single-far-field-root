$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$outRoot=[IO.Path]::GetFullPath((Join-Path $workspace 'results/R009_C'))
if (-not $outRoot.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Invalid output root' }
$required=@('PERSONAL_DERIVATION_001.md','RESULT_001.md','READ_LEDGER_001.json','STATE_DELTA_001.json','DEPENDENCY_GRAPH.mmd','POSITIVE_SOURCE_ENERGY_001.md','CGO_DISK_COUNTERTEST_001.md','COMMON_PHYSICAL_SETUP_001.md','AUTHOR_SELF_CHECK_001.md','NATIVE_RETURNS_001.json','NATIVE_RETURNS_002.json')
foreach($name in $required) { if(-not(Test-Path -LiteralPath (Join-Path $outRoot $name) -PathType Leaf)) {throw ('Missing required artifact '+$name)} }
$jsonFiles=@(Get-ChildItem -LiteralPath $outRoot -File -Filter '*.json')
foreach($file in $jsonFiles) { $null=Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json }
$ledger=Get-Content -Raw -LiteralPath (Join-Path $outRoot 'READ_LEDGER_001.json')|ConvertFrom-Json
$changed=@()
foreach($entry in $ledger.entries) {
 $path=[IO.Path]::GetFullPath((Join-Path $workspace $entry.path))
 if(-not $path.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {throw 'Input outside workspace'}
 $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
 if($hash -ne $entry.sha256) {$changed+=$entry.path}
}
if($changed.Count -ne 0) {throw ('Read input bytes changed: '+($changed -join ', '))}
$state=Get-Content -Raw -LiteralPath (Join-Path $outRoot 'STATE_DELTA_001.json')|ConvertFrom-Json
if($state.terminal_verdict -ne 'CHECKPOINT' -or $state.grade -ne 'D' -or $state.T -or $state.S -or $state.I) {throw 'Unexpected claim promotion'}
if($state.whole_problem_blueprint -or $state.verification_service_called -or $state.outer_round_closed) {throw 'Unexpected lifecycle claim'}
$qa=[ordered]@{
 at_utc=[DateTime]::UtcNow.ToString('o'); status='PASS'; role='C';
 required_artifacts_present=$required.Count; json_files_parsed=$jsonFiles.Count;
 all_read_input_hashes_unchanged=$true; read_inputs_checked=$ledger.entries.Count;
 requested_model='gpt-6-astra'; requested_reasoning='ultra'; actual_backend='UNKNOWN';
 terminal_verdict='CHECKPOINT'; grade='D';
 mathematical_computations='Analytic derivations only; no numerical certificate or finite-mode test';
 independent_nonauthor_verification=$false;
 new_native_memory_full_derivation_saved=$true;
 old_R008_failed_append_retried=$false;
 direct_files_only_under='results/R009_C/';
 outer_round_closed=$false; next_round_started=$false;
 checksum_scope='Every current file under results/R009_C except CHECKSUMS.sha256 itself; hashes certify bytes only'
}
$qaPath=Join-Path $outRoot 'DELIVERY_CHECK_001.json'
if(Test-Path -LiteralPath $qaPath) {throw 'Numbered delivery check already exists'}
[IO.File]::WriteAllText($qaPath,($qa|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
$manifestPath=Join-Path $outRoot 'CHECKSUMS.sha256'
if(Test-Path -LiteralPath $manifestPath) {throw 'Checksum manifest already exists'}
$allFiles=@(Get-ChildItem -LiteralPath $outRoot -File -Recurse | Sort-Object FullName)
$lines=@()
foreach($file in $allFiles) {
 $relative=$file.FullName.Substring($outRoot.Length+1).Replace('\','/')
 $lines+=((Get-FileHash -Algorithm SHA256 -LiteralPath $file.FullName).Hash.ToLowerInvariant()+'  '+$relative)
}
[IO.File]::WriteAllText($manifestPath,($lines -join "`n")+"`n",[Text.UTF8Encoding]::new($false))
foreach($line in Get-Content -LiteralPath $manifestPath) {
 $hash=$line.Substring(0,64); $relative=$line.Substring(66)
 $target=[IO.Path]::GetFullPath((Join-Path $outRoot $relative))
 if(-not $target.StartsWith($outRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {throw 'Invalid manifest path'}
 if((Get-FileHash -Algorithm SHA256 -LiteralPath $target).Hash.ToLowerInvariant() -ne $hash) {throw ('Checksum mismatch '+$relative)}
}
[ordered]@{status='PASS';checksums_verified=$lines.Count;files_including_manifest=$lines.Count+1;manifest_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $manifestPath).Hash.ToLowerInvariant();at_utc=[DateTime]::UtcNow.ToString('o')}|ConvertTo-Json
