$ErrorActionPreference='Stop'
$stageRel='results/cb2d/CB2D-R001-20261016/P002'
$stagePath=(Resolve-Path -LiteralPath $stageRel).Path
$payload=@(Get-ChildItem -LiteralPath $stagePath -File -Recurse | Where-Object {$_.Name -notin @('MANIFEST.json','CHECKSUMS.sha256')} | Sort-Object FullName)
$rows=@()
foreach($file in $payload){
    $rel=$file.FullName.Substring($stagePath.Length+1).Replace('\','/')
    $rows += [ordered]@{path=$rel; bytes=$file.Length; sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $file.FullName).Hash.ToLowerInvariant()}
}
$manifest=[ordered]@{
    activation_id='CB2D-R017-20261021T073820Z-74452e8e'
    stage='P002'
    frozen_utc=[DateTime]::UtcNow.ToString('o')
    verdict='CHECKPOINT'
    authority='AUTHOR_RESEARCH_ONLY'
    original_T0_utc='2026-10-21T07:38:20Z'
    stage_deadline_utc='2026-10-21T09:20:00Z'
    hard_end_utc='2026-10-21T13:38:20Z'
    round_complete=$false
    P001_modified=$false
    files=$rows
    self_hash_excluded=$true
    note='SHA256 binds bytes; no independent mathematical acceptance. CHECKSUMS includes this manifest and every payload file, excluding itself.'
}
$manifest | ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 -LiteralPath "$stageRel/MANIFEST.json"
$allRows=@($rows)
$m=Get-Item -LiteralPath "$stageRel/MANIFEST.json"
$allRows += [ordered]@{path='MANIFEST.json'; bytes=$m.Length; sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $m.FullName).Hash.ToLowerInvariant()}
$lines=@($allRows | Sort-Object path | ForEach-Object {"$($_.sha256)  $($_.path)"})
$lines | Set-Content -Encoding utf8 -LiteralPath "$stageRel/CHECKSUMS.sha256"
$bad=@()
foreach($row in $allRows){
    $actual=(Get-FileHash -Algorithm SHA256 -LiteralPath "$stageRel/$($row.path)").Hash.ToLowerInvariant()
    if($actual -ne $row.sha256){$bad += $row.path}
}
[ordered]@{frozen_utc=$manifest.frozen_utc; payload_files=$rows.Count; checksum_entries=$allRows.Count; readback_mismatches=$bad.Count; manifest_sha256=$allRows[-1].sha256; derivation_sha256=($rows|Where-Object {$_.path -eq 'PERSONAL_DERIVATION.md'}).sha256} | ConvertTo-Json
if($bad.Count){throw 'Freeze hash readback mismatch'}
