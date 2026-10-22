$ErrorActionPreference='Stop'
$stage='results/cb2d/CB2D-R001-20261016/MAIN002'
if(Test-Path -LiteralPath "$stage/MANIFEST.json"){throw 'Stage manifest already exists; do not overwrite a freeze.'}
if(Test-Path -LiteralPath "$stage/CHECKSUMS.sha256"){throw 'Stage checksums already exist; do not overwrite a freeze.'}
$proofHash=(Get-FileHash -LiteralPath "$stage/PERSONAL_DERIVATION.md" -Algorithm SHA256).Hash.ToLowerInvariant()
$priorPath='results/cb2d/CB2D-R001-20261016/PERSONAL_DERIVATION_001.md'
$prior=(Get-FileHash -LiteralPath $priorPath -Algorithm SHA256).Hash.ToLowerInvariant()
if($prior -ne 'cb977ba346485615e49c9d4433c2f44e581bec849f5252264ae75fbf54f94dc4'){throw 'MAIN001 changed; cannot freeze.'}
$r=Get-Content -Raw "$stage/INPUT_BYTE_CHECK.json" | ConvertFrom-Json
if(-not $r.all_match -or -not $r.main001_match){throw 'Input byte check failed.'}
$required=@('PERSONAL_DERIVATION.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','READ_LEDGER.json','FAILURES.json')
foreach($name in $required){if(-not(Test-Path -LiteralPath "$stage/$name")){throw ('Missing output: '+$name)}}
$files=@(Get-ChildItem -LiteralPath $stage -File | Sort-Object Name | ForEach-Object {[ordered]@{path=$_.Name;bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}})
$manifest=[ordered]@{stage='R017_MAIN002';frozen_at_utc=[DateTime]::UtcNow.ToString('o');main_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation='CB2D-R017-20261021T073820Z-74452e8e';verdict='CHECKPOINT';proof_sha256=$proofHash;main001_unchanged_sha256=$prior;input_frozen_files_match=103;files=$files;manifest_excludes=@('MANIFEST.json','CHECKSUMS.sha256');scope='Author MAIN cross-derivation; one R002 scoped antipodal review only; no terminal verification or new physical endpoint certificate';stage_not_round_end=$true;control_actions='NONE'}
$manifest | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath "$stage/MANIFEST.json" -Encoding utf8NoBOM
$lines=Get-ChildItem -LiteralPath $stage -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object Name | ForEach-Object {((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$_.Name)}
$lines | Set-Content -LiteralPath "$stage/CHECKSUMS.sha256" -Encoding utf8NoBOM
[pscustomobject]@{stage='MAIN002';frozen_at=$manifest.frozen_at_utc;proof_sha256=$proofHash;main001_unchanged=$true;files=$files.Count;verdict='CHECKPOINT'} | ConvertTo-Json
