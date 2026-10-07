$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$stage=Join-Path $workspace 'results/c018_topology/T020'
$out=Join-Path $stage 'INTEGRITY_AUDIT_FINAL.json'
if(Test-Path -LiteralPath $out){throw 'Final integrity output already exists; preserve it and use a separately named run.'}
$prior=Get-Content -LiteralPath (Join-Path $stage 'INPUT_HASH_CHECK.json') -Raw | ConvertFrom-Json
$inputRows=@(foreach($entry in $prior.entries){
  $path=Join-Path $workspace $entry.path
  $actual=if(Test-Path -LiteralPath $path){(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()}else{'MISSING'}
  [pscustomobject]@{path=$entry.path;expected=$entry.expected;actual=$actual;match=($actual -eq $entry.expected)}
})
$packetRows=@(foreach($name in @('review_packet001','review_packet002')){
  $packet=Join-Path $stage $name
  foreach($line in @(Get-Content -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256'))){
    if(!$line.Trim()){continue}
    $parts=$line -split '  ',2
    $actual=(Get-FileHash -LiteralPath (Join-Path $packet $parts[1]) -Algorithm SHA256).Hash.ToLower()
    [pscustomobject]@{packet=$name;path=$parts[1];expected=$parts[0];actual=$actual;match=($actual -eq $parts[0])}
  }
})
$expectedFirst=@{R1='9c12c13028b3c79ebde0b1806d1e5dbfdd3ea4c6122c2f057614015a157d9db7';R2='66426a0b2061040358cf1e256895051f709b671334c0ee2e2076a0b69daed840'}
$firstRows=@(foreach($role in @('R1','R2')){
  foreach($rel in @("reviews/$role/FIRST_REPORT.md","review_records/first_report_snapshots/${role}_FIRST_REPORT.md")){
    $actual=(Get-FileHash -LiteralPath (Join-Path $stage $rel) -Algorithm SHA256).Hash.ToLower()
    [pscustomobject]@{path=$rel;expected=$expectedFirst[$role];actual=$actual;match=($actual -eq $expectedFirst[$role])}
  }
})
$oversize=@(Get-ChildItem -LiteralPath $stage -File -Recurse | Where-Object {$_.Length -gt 1000000} | ForEach-Object {[pscustomobject]@{path=$_.FullName.Substring($stage.Length+1).Replace([char]92,[char]47);bytes=$_.Length}})
$mismatches=@($inputRows|Where-Object {!$_.match}).Count+@($packetRows|Where-Object {!$_.match}).Count+@($firstRows|Where-Object {!$_.match}).Count
$audit=[ordered]@{checked_utc=[DateTime]::UtcNow.ToString('o');scope='Byte integrity only; not proof reading, mathematical verification, process termination or Goal attestation';input_count=$inputRows.Count;input_mismatches=@($inputRows|Where-Object {!$_.match}).Count;packet_checks=$packetRows;first_report_checks=$firstRows;input_checks=$inputRows;oversize=$oversize;total_mismatches=$mismatches}
$audit|ConvertTo-Json -Depth 8|Set-Content -LiteralPath $out -Encoding UTF8
[pscustomobject]@{input_count=$inputRows.Count;input_mismatches=$audit.input_mismatches;packet_entries=$packetRows.Count;first_report_entries=$firstRows.Count;total_mismatches=$mismatches;oversize=$oversize.Count;output='INTEGRITY_AUDIT_FINAL.json'}|ConvertTo-Json
if($mismatches -ne 0){exit 2}
