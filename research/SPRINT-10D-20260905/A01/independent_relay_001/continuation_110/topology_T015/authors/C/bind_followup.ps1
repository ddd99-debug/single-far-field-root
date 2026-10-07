param([ValidateSet('Sources','Checksums')][string]$Mode='Sources')
$ErrorActionPreference='Stop'
$taskWorkspace='G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation'
$taskOutput=Join-Path $taskWorkspace 'results/c018_topology/T015/authors/C'
if($Mode -eq 'Sources') {
  $target=Join-Path $taskOutput 'SOURCE_BINDINGS_002.json'
  if(Test-Path -LiteralPath $target){throw 'Append-only source receipt already exists'}
  $readSources=@(
    @('inputs/c108/C105/PROOF.md','MAIN_PARTS_I_X_PLUS_FULL_EMBEDDED_INFINITE_INVERSE_1583_2049; OTHER_EMBEDDED_SECTIONS_UNREAD'),
    @('inputs/c108/C105/CORE_NORMALIZATION_AND_RANK.md','FULL'),
    @('inputs/c108/C105/ROOT_ANALYTIC_BRANCH_SCOPE_TEST_004.md','FULL'),
    @('results/c018_topology/T010/authors/A/EXACT_SEED_INTERFACE_005.md','FULL'),
    @('results/c018_topology/T008/lead/ACTUAL_SECOND_VARIATION_001.md','FULL'),
    @('results/c018_topology/T008/authors/B/CORE_RANK_AND_CROSSING.md','FULL; SECTION7_TRUNCATION_REPAIRED'),
    @('results/c018_topology/T008/authors/B/ACTUAL_POSITIVE_PHASE_TEST.md','FULL'),
    @('results/c018_topology/T015/lead/SEED_PENCIL_SIGN_TEST_003.md','FULL_AUTHOR_EXPOSURE'),
    @('results/c018_topology/T015/lead/SEED_SECOND_CORE_AND_TRANSVERSALITY_004.md','FULL_AUTHOR_EXPOSURE_AFTER_C004'),
    @('results/c018_topology/T015/lead/FIXED_LENS_NORM_CHECK_005.md','FULL_NONCARRYING_AUTHOR_EXPOSURE'),
    @('results/c018_topology/T015/authors/B/SEED_DERIVATIVE_INTERFACE_003.md','FULL_AUTHOR_EXPOSURE'),
    @('results/c018_topology/T015/authors/B/SIGNED_SOURCE_PAIRING_004.md','FULL_AUTHOR_EXPOSURE; ARITHMETIC_CODE_OUTPUT_NOT_AUDITED_OR_USED_AS_PREMISE'),
    @('results/c018_topology/T015/authors/B/RANK_ONE_SIGNED_TARGET_005.md','FULL_INCLUDING_ARITHMETIC_ERRATUM; AUTHOR_EXPOSURE_ONLY'),
    @('BOUNDARY_C110.json','FULL_REREAD')
  )
  $old=Get-Content -LiteralPath (Join-Path $taskOutput 'SOURCE_BINDINGS_001.json') -Raw | ConvertFrom-Json
  $records=@(foreach($entry in $readSources){
    $source=Join-Path $taskWorkspace $entry[0]
    $file=Get-Item -LiteralPath $source
    $hash=(Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant()
    $prior=@($old.records | Where-Object {$_.path -eq $entry[0]})
    [ordered]@{path=$entry[0];read_scope=$entry[1];bytes=$file.Length;sha256=$hash;last_write_utc=$file.LastWriteTimeUtc.ToString('o');matches_binding001=if($prior.Count){$hash -eq $prior[0].sha256}else{$null}}
  })
  $payload=[ordered]@{schema='C110_AUTHOR_C_ADDITIVE_READ_BINDING_002';recorded_utc=[DateTime]::UtcNow.ToString('o');scope='post-read byte snapshots; current author later edits require new read';hash_is_not_mathematical_verification=$true;records=$records}
  [IO.File]::WriteAllText($target,($payload|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
  [ordered]@{source_count=$records.Count;prior_binding_mismatches=@($records|Where-Object {$_.matches_binding001 -eq $false}).Count;output=$target}|ConvertTo-Json -Compress
} else {
  $target=Join-Path $taskOutput 'CHECKSUMS.sha256'
  if(Test-Path -LiteralPath $target){throw 'Append-only checksum file already exists; use a new named receipt for any later snapshot'}
  $files=@(Get-ChildItem -LiteralPath $taskOutput -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object Name)
  $lines=@(foreach($file in $files){'{0}  {1}' -f (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant(),$file.Name})
  [IO.File]::WriteAllLines($target,$lines,[Text.UTF8Encoding]::new($false))
  $jsons=@(Get-ChildItem -LiteralPath $taskOutput -File -Filter '*.json')
  foreach($file in $jsons){$null=Get-Content -LiteralPath $file.FullName -Raw | ConvertFrom-Json}
  [ordered]@{files_hashed=$files.Count;json_files_parsed=$jsons.Count;output=$target;meaning='byte integrity and JSON parse only; no mathematical verification'}|ConvertTo-Json -Compress
}
