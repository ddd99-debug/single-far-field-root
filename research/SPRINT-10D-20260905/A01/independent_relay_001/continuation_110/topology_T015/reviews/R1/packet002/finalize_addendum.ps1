$ErrorActionPreference='Stop'
$r1=Join-Path (Get-Location) 'results/c018_topology/T015/reviews/R1'
$own=Join-Path $r1 'packet002'
$p2=Join-Path (Get-Location) 'results/c018_topology/T015/review_packet002'
$b=Get-Content -Raw -LiteralPath "$p2/BINDING.json"|ConvertFrom-Json
foreach($f in $b.files){$file=Join-Path $p2 $f.packet_path;if((Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant() -ne $f.sha256 -or (Get-Item -LiteralPath $file).Length -ne $f.bytes){throw 'Packet002 mismatch'}}
$bh=(Get-FileHash -LiteralPath "$p2/BINDING.json" -Algorithm SHA256).Hash.ToLowerInvariant()
$ch=(Get-FileHash -LiteralPath "$p2/CHECKSUMS.sha256" -Algorithm SHA256).Hash.ToLowerInvariant()
if($bh -ne '18602b5db68e2f23cc97c6bddcd3dd34e65da01f278b8f8a5c7a0c63ac32efe9' -or $ch -ne '879dc9a599375bb00bf9b7d16f2e1f2081534c41b77268d03bb7d19aca90b633'){throw 'Packet binding mismatch'}
$first=(Get-FileHash -LiteralPath "$r1/FIRST_REPORT.md" -Algorithm SHA256).Hash.ToLowerInvariant()
if($first -ne 'd39e597ceb4126280b55585b59cbec5bca884f6849f8e8be214caa26fdf727a9'){throw 'First report changed'}
$ah=(Get-FileHash -LiteralPath "$r1/ADDENDUM_PACKET002.md" -Algorithm SHA256).Hash.ToLowerInvariant()
$binding=[ordered]@{frozen_utc=[DateTime]::UtcNow.ToString('o');addendum='../ADDENDUM_PACKET002.md';addendum_sha256=$ah;bytes=(Get-Item -LiteralPath "$r1/ADDENDUM_PACKET002.md").Length;first_report_preserved_sha256=$first;packet_binding_sha256=$bh;packet_checksums_sha256=$ch;RH_MODE='RETHLAS_ONLY';role='Same independent NONAUTHOR R1';terminal_verdict='CHECKPOINT';peer_report_read=$false;mathematical_executions=0;pending=0}
if(Test-Path -LiteralPath "$own/ADDENDUM_BINDING.json"){throw 'Do not overwrite addendum binding'}
$binding|ConvertTo-Json|Set-Content -LiteralPath "$own/ADDENDUM_BINDING.json" -Encoding utf8
Get-ChildItem -LiteralPath $own -Filter '*.json' -File|ForEach-Object {$null=Get-Content -LiteralPath $_.FullName -Raw|ConvertFrom-Json -Depth 100}
$receipt=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');command="& 'results/c018_topology/T015/reviews/R1/packet002/finalize_addendum.ps1'";packet_files=58;packet_hash_check='all match';original_first_report='unchanged';original_evidence_check='34 files unchanged per preserved hash record';addendum_sha256=$ah;json_parse='all packet002 own JSON parse';mathematical_executions=0;pending=0;status='Addendum frozen and same reviewer context returns normally'}
$receipt|ConvertTo-Json|Set-Content -LiteralPath "$own/FINAL_RECEIPT.json" -Encoding utf8
$lines=@("$ah  ../ADDENDUM_PACKET002.md")
$lines+=Get-ChildItem -LiteralPath $own -File|Where-Object Name -ne 'CHECKSUMS.sha256'|Sort-Object Name|ForEach-Object {((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant())+'  '+$_.Name}
[IO.File]::WriteAllText((Join-Path $own 'CHECKSUMS.sha256'),($lines -join [string][char]10)+[char]10,[Text.UTF8Encoding]::new($false))
[pscustomobject]@{addendum_sha256=$ah;first_report_unchanged=$true;packet_files=58;evidence_entries=$lines.Count;pending=0;completed_utc=[DateTime]::UtcNow.ToString('o')}

