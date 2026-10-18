$ErrorActionPreference='Stop'
$root=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$manifest=Get-Content -Raw -LiteralPath (Join-Path $root 'frozen/AUTHOR_PACKET_MANIFEST.json') | ConvertFrom-Json
$inventory=Get-Content -Raw -LiteralPath (Join-Path $root 'data/cb2d/CB2D-R001-20261016.refs/R006/results/PROOF_INVENTORY.json') | ConvertFrom-Json
$ledger=@(Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'READ_LEDGER.json') | ConvertFrom-Json)
$checks=@()
foreach($f in $manifest.files){
  $relative='frozen/'+$f.file
  $p=Join-Path $root $relative
  $match=((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() -eq $f.sha256 -and (Get-Item -LiteralPath $p).Length -eq $f.bytes)
  if(-not $match){throw "Frozen author bytes changed: $relative"}
  $checks += [pscustomobject]@{path=$relative;hash_and_bytes_match=$match}
}
foreach($f in $inventory.proofs){
  $relative='data/cb2d/CB2D-R001-20261016.refs/R006/'+$f.publication_path
  $p=Join-Path $root $relative
  $match=((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() -eq $f.sha256 -and (Get-Item -LiteralPath $p).Length -eq $f.bytes)
  $full=@($ledger | Where-Object {$_.path -eq $relative -and $_.read_scope -eq 'full' -and $_.sha256 -eq $f.sha256}).Count -gt 0
  if(-not($match -and $full)){throw "Draft binding/full-read record incomplete: $relative"}
  $checks += [pscustomobject]@{path=$relative;hash_and_bytes_match=$match;full_read_record=$full}
}
foreach($entry in $ledger){
  $p=Join-Path $root $entry.path
  if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() -ne $entry.sha256){throw "Read ledger bytes changed: $($entry.path)"}
}
$freeze=Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'FIRST_REPORT_FREEZE.json') | ConvertFrom-Json
if((Get-FileHash -LiteralPath (Join-Path $PSScriptRoot 'FIRST_REPORT.md') -Algorithm SHA256).Hash.ToLower() -ne $freeze.sha256){throw 'First report changed after freeze'}
$required=@('FIRST_REPORT.md','READ_LEDGER.json','REVIEW_SCOPE.md','NEXT_DECISION.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','MEMORY_INIT_RETURN.json','MEMORY_INTERMEDIATE_RETURN.json','MEMORY_FIRST_REPORT_RETURN.json','MEMORY_BRANCH_RETURN.json')
foreach($p in $required){if(-not(Test-Path -LiteralPath (Join-Path $PSScriptRoot $p))){throw "Missing required output: $p"}}
$verification=[pscustomobject]@{verified_at_utc=[DateTime]::UtcNow.ToString('o');checks=$checks;read_records=$ledger.Count;all_recorded_input_hashes_unchanged=$true;first_report_freeze_match=$true;required_outputs_present=$true;no_mathematical_numerics='This script checks provenance only, not mathematical truth.'}
$verification | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'FINAL_VALIDATION_RETURN.json') -Encoding utf8
$sumLines=@()
foreach($file in (Get-ChildItem -LiteralPath $PSScriptRoot -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object Name)){
  $sumLines += ((Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLower()+'  '+$file.Name)
}
$sumLines | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'CHECKSUMS.sha256') -Encoding ascii
Write-Output ($verification | ConvertTo-Json -Depth 8)
