$ErrorActionPreference='Stop'
$root=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
function Sha([string]$p){(Get-FileHash -Algorithm SHA256 -LiteralPath $p).Hash.ToLowerInvariant()}
function NewText([string]$rel,[string]$text){$p=Join-Path $root $rel;if(Test-Path -LiteralPath $p){throw "Refusing overwrite: $rel"};[IO.Directory]::CreateDirectory((Split-Path -Parent $p))|Out-Null;[IO.File]::WriteAllText($p,$text,[Text.UTF8Encoding]::new($false))}
$closePath=Join-Path $root 'closeout/ACTUAL_REVIEW_CLOSE_RETURNS.json'
if(-not(Test-Path -LiteralPath $closePath)){throw 'Actual review closures not yet recorded'}
$closes=Get-Content -Raw -LiteralPath $closePath|ConvertFrom-Json
if(@($closes).Count -ne 2){throw 'Expected two actual review close returns'}
foreach($c in $closes){if(-not $c.ret.previous_status.completed){throw 'A reviewer was not completed when closed'}}
foreach($required in @('RESULT.md','RESUME.md','STATE_DELTA.json','ROLE_REGISTRY.json','REVIEW_COVERAGE.md','closeout/LEAD_REVIEW_ADJUDICATION.md','reviews/R1/FIRST_REPORT.md','reviews/R2/FIRST_REPORT.md')){if(-not(Test-Path -LiteralPath (Join-Path $root $required))){throw "Missing final artifact $required"}}
$packets=Get-ChildItem -LiteralPath $root -Directory|Where-Object{$_.Name -match '^review_packet\d+$'}
$packetRows=@()
foreach($packet in $packets){
 foreach($line in Get-Content -LiteralPath (Join-Path $packet.FullName 'CHECKSUMS.sha256')){
  if($line -match '^([0-9a-f]{64})  (.+)$'){$h=$Matches[1];$rel=$Matches[2];$p=Join-Path $packet.FullName $rel;$actual=Sha $p;$packetRows+=@{packet=$packet.Name;file=$rel;expected=$h;actual=$actual;match=($h -eq $actual)};if($h -ne $actual){throw "Frozen packet changed: $p"}}
 }
}
$authorRows=@()
foreach($role in @('A','B','C')){
 $dir=Join-Path $root ('authors/'+$role);$count=0
 foreach($line in Get-Content -LiteralPath (Join-Path $dir 'CHECKSUMS.sha256')){
  if($line -match '^([0-9a-fA-F]{64})\s+(.+)$'){$h=$Matches[1].ToLowerInvariant();$rel=$Matches[2].TrimStart('*');$p=Join-Path $dir $rel;if((Sha $p)-ne $h){throw "Author frozen byte mismatch: $p"};$count++}
 }
 $authorRows+=@{role=$role;checked=$count;all_match=$true}
}
$manifest=Get-Content -Raw -LiteralPath 'INPUT_MANIFEST_C114.json'|ConvertFrom-Json
$inputCount=0
foreach($entry in $manifest.entries){if((Sha $entry.staged_path)-ne $entry.sha256){throw "Frozen input changed: $($entry.staged_path)"};$inputCount++}
$records=@{captured_utc=[DateTime]::UtcNow.ToString('o');input_count=$inputCount;input_all_match=$true;author_rows=$authorRows;packets=$packetRows;review_closures_sha256=(Sha $closePath);scope='Byte integrity and actual terminal receipts, not a mathematical verdict';forbidden_source_changes_assertion='Checks cover specified frozen inputs and author manifests only; no unsurveyed corpus claim'}
NewText 'closeout/FINAL_INTEGRITY.json' ($records|ConvertTo-Json -Depth 12)
$lineageFiles=Get-ChildItem -LiteralPath (Join-Path $root 'prompt_lineage') -File|Sort-Object Name
$lineageRows=@($lineageFiles|ForEach-Object{@{path='prompt_lineage/'+$_.Name;sha256=(Sha $_.FullName);bytes=$_.Length}})
NewText 'prompt_lineage/final_binding_supplement.json' (@{captured_utc=[DateTime]::UtcNow.ToString('o');preserved_initial_manifest='manifest.json';files=$lineageRows;scope='Final byte supplement; original/draft/semantic classifications in initial manifest and subsequent request records remain controlling'}|ConvertTo-Json -Depth 9)
$files=Get-ChildItem -LiteralPath $root -Recurse -File|Where-Object{$_.FullName -ne (Join-Path $root 'CHECKSUMS.sha256') -and $_.FullName -ne (Join-Path $root 'FINAL_READY.json')}|Sort-Object FullName
$lines=@($files|ForEach-Object{(Sha $_.FullName)+'  '+$_.FullName.Substring($root.Length+1).Replace('\','/')})
NewText 'CHECKSUMS.sha256' ($lines -join "`n")
foreach($line in $lines){if($line -match '^([0-9a-f]{64})  (.+)$'){if((Sha (Join-Path $root $Matches[2])) -ne $Matches[1]){throw 'Seal readback failed'}}}
[ordered]@{sealed_files=$files.Count;sealed_all_match=$true;frozen_inputs=$inputCount;packet_files=$packetRows.Count;authors=$authorRows;checksum_sha256=(Sha (Join-Path $root 'CHECKSUMS.sha256'));scope='Ready for lead to write FINAL_READY only after inspecting this successful return'}|ConvertTo-Json -Depth 9
