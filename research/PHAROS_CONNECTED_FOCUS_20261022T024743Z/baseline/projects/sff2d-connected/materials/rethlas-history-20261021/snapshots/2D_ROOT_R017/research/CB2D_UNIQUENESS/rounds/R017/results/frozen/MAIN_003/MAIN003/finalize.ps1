$ErrorActionPreference='Stop'
$workspace=[IO.Path]::GetFullPath((Get-Location).Path)
$relativeBase='results/cb2d/CB2D-R001-20261016/MAIN003'
$out=Join-Path $workspace $relativeBase
foreach($name in @('MANIFEST.json','CHECKSUMS.sha256','FINAL_BYTE_AUDIT.json')) {
    if(Test-Path -LiteralPath (Join-Path $out $name)){throw "Refusing to overwrite $name"}
}
$jsonRead=@()
foreach($file in Get-ChildItem -LiteralPath $out -File -Filter '*.json') {
    $null=Get-Content -LiteralPath $file.FullName -Raw | ConvertFrom-Json
    $jsonRead+=$file.Name
}
$provenance=@()
foreach($name in @('SOURCE_VERSION_HISTORY.md','SOURCES.md','EVENTS.md')) {
    $new='input/inbox/ADJUDICATION_001/'+$name
    $old='input/inbox/CONFLUENCE_001/C_001/C001/'+$name
    $newHash=(Get-FileHash -LiteralPath (Join-Path $workspace $new) -Algorithm SHA256).Hash.ToLowerInvariant()
    $oldHash=(Get-FileHash -LiteralPath (Join-Path $workspace $old) -Algorithm SHA256).Hash.ToLowerInvariant()
    $provenance+=[ordered]@{current_path=$new; prior_path=$old; current_sha256=$newHash; prior_sha256=$oldHash; match=($newHash -eq $oldHash); interpretation='Current copy identity only; reconstructed historical code versions are not contemporaneous snapshots'}
}
$preservation=@()
foreach($rel in @('results/cb2d/CB2D-R001-20261016/CHECKSUMS.sha256','results/cb2d/CB2D-R001-20261016/MAIN002/CHECKSUMS.sha256')) {
    foreach($line in Get-Content -LiteralPath (Join-Path $workspace $rel)) {
        if($line -match '^([0-9a-fA-F]{64})\s+(.+)$') {
            $expected=$Matches[1].ToLowerInvariant()
            $path=Join-Path (Split-Path $rel -Parent) $Matches[2]
            $actual=(Get-FileHash -LiteralPath (Join-Path $workspace $path) -Algorithm SHA256).Hash.ToLowerInvariant()
            $preservation+=[ordered]@{path=$path.Replace('\','/'); expected_sha256=$expected; actual_sha256=$actual; match=($actual -eq $expected)}
        }
    }
}
if(@($provenance | Where-Object {-not $_.match}).Count -or @($preservation | Where-Object {-not $_.match}).Count){throw 'Byte mismatch; do not freeze'}
$proofPath=Join-Path $out 'PERSONAL_ADJUDICATION.md'
$proof=Get-Content -LiteralPath $proofPath -Raw
$audit=[ordered]@{
    at_utc=(Get-Date -AsUTC -Format o); stage='R017_MAIN003'; purpose='Administrative output validation only; not mathematical verification'
    parsed_json_files=$jsonRead
    new_proof_sha256=(Get-FileHash -LiteralPath $proofPath -Algorithm SHA256).Hash.ToLowerInvariant()
    proof_display_open=([regex]::Matches($proof,'\\\[')).Count
    proof_display_close=([regex]::Matches($proof,'\\\]')).Count
    C_provenance_identity=$provenance
    old_payload_preservation=$preservation
    actual_admin_tool_returns=@(
      [ordered]@{tool='exec_command'; command='MAIN003/check_inputs.ps1'; chunk_id='aa0a80'; exit_code=0; result='90 received entries match; 18 old entries match'},
      [ordered]@{tool='exec_command'; command='MAIN003/build_records.ps1'; chunk_id='19e23c'; exit_code=0; result='46 read entries and new state delta; no old writes'}
    )
    mathematical_or_numerical_scripts_run=0
    memory_or_denied_execution_retries=0
}
[IO.File]::WriteAllText((Join-Path $out 'FINAL_BYTE_AUDIT.json'),($audit|ConvertTo-Json -Depth 10),[Text.UTF8Encoding]::new($false))
$files=@(Get-ChildItem -LiteralPath $out -File | Sort-Object Name | ForEach-Object {
    [ordered]@{path=$_.Name; bytes=$_.Length; sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
})
$manifest=[ordered]@{
    stage='R017_MAIN003'; frozen_utc=(Get-Date -AsUTC -Format o)
    main_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'; problem_id='cb2d/CB2D-R001-20261016'
    activation_id='CB2D-R017-20261021T073820Z-74452e8e'; verdict='CHECKPOINT'
    authority='Original-main mathematical adjudication; exact scoped R003 evidence; new addendum and current expansion remain author-level'
    decision='Recommend bounded checkpoint / no further allocation to supplied closures or C001 solely from its finite decrease'
    no_terminal_candidate=$true; no_round_control_action=$true
    files=$files; self_and_checksum_excluded=$true
    original_T0_utc='2026-10-21T07:38:20Z'; hard_end_utc='2026-10-21T13:38:20Z'
}
[IO.File]::WriteAllText((Join-Path $out 'MANIFEST.json'),($manifest|ConvertTo-Json -Depth 10),[Text.UTF8Encoding]::new($false))
$checksumLines=@(Get-ChildItem -LiteralPath $out -File | Sort-Object Name | ForEach-Object {
    (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.Name
})
$newline=[string][char]10
[IO.File]::WriteAllText((Join-Path $out 'CHECKSUMS.sha256'),(($checksumLines -join $newline)+$newline),[Text.UTF8Encoding]::new($false))
$mismatches=0
foreach($line in $checksumLines){
    if($line -match '^([0-9a-f]{64})  (.+)$'){
        $expected=$Matches[1]; $name=$Matches[2]
        if((Get-FileHash -LiteralPath (Join-Path $out $name) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected){$mismatches++}
    }
}
[ordered]@{
    frozen_utc=$manifest.frozen_utc; output_directory=$relativeBase; checksum_entries=$checksumLines.Count
    checksum_mismatches=$mismatches; old_files_checked=$preservation.Count; old_file_mismatches=0
    proof_sha256=$audit.new_proof_sha256; verdict='CHECKPOINT'
    numerical_or_model_executions=0; round_control_actions=0
} | ConvertTo-Json
