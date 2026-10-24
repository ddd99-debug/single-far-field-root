$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$required=@('STATEMENT.md','PROOF.md','PARAMETER_WINDOW.md','STATE_ID_MAP.md','COSTS_AND_REPEATABILITY.md','DEPENDENCIES.json','READ_SCOPE.md','CORRECTIONS.md','FIRST_GAP.md','AUTHOR_RESULT.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd')
foreach($name in $required){if(!(Test-Path -LiteralPath (Join-Path $root ('results/W2/'+$name)))){throw "missing $name"}}
foreach($f in (Get-ChildItem -LiteralPath (Join-Path $root 'results/W2') -Filter '*.json')){Get-Content -LiteralPath $f.FullName -Raw | ConvertFrom-Json | Out-Null}
$proof=[IO.File]::ReadAllText((Join-Path $root 'results/W2/PROOF.md'))
$target=[IO.File]::ReadAllText((Join-Path $root 'input/MATHEMATICAL_TARGET.md'))
if(!$proof.Contains($target)){throw 'target is not exact'}
if(Test-Path -LiteralPath (Join-Path $root 'results/W2/blueprint_verified.md')){throw 'unexpected verified file'}
$a=Get-Content -LiteralPath (Join-Path $root 'results/W2/ARITHMETIC_LOG.json') -Raw | ConvertFrom-Json
if($a.passed -ne 15){throw 'arithmetic check count'}
$receipts=@(Get-Content -LiteralPath (Join-Path $root 'results/staged_002/PERSONAL_READ_RECEIPTS.jsonl') | ForEach-Object {$_ | ConvertFrom-Json})
foreach($r in $receipts){
 $p=Join-Path $root $r.path
 if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() -ne $r.sha256){throw "source changed: $($r.path)"}
}
$lines=@()
foreach($f in @(Get-ChildItem -LiteralPath (Join-Path $root 'results/W2') -File -Recurse | Where-Object Name -ne 'CHECKSUMS.sha256')+@(Get-ChildItem -LiteralPath (Join-Path $root 'results/staged_002') -File)+@(Get-Item -LiteralPath (Join-Path $root 'read_author.ps1'),(Join-Path $root 'read_author.py'),(Join-Path $root 'finalize_author.ps1'),(Join-Path $root 'check_author_package.ps1'))){
 $rel=$f.FullName.Substring($root.Length+1).Replace('\','/')
 $lines+=((Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLower()+'  '+$rel)
}
$manifest=Join-Path $root 'results/W2/CHECKSUMS.sha256'
[IO.File]::WriteAllText($manifest,($lines | Sort-Object) -join "`n",[Text.UTF8Encoding]::new($false))
$verified=0
foreach($line in [IO.File]::ReadAllLines($manifest)){
 $parts=$line -split '  ',2
 if((Get-FileHash -LiteralPath (Join-Path $root $parts[1]) -Algorithm SHA256).Hash.ToLower() -ne $parts[0]){throw 'manifest readback mismatch'}
 $verified++
}
[ordered]@{required_outputs=$required.Count;personal_source_receipts_checked=$receipts.Count;artifact_hashes_read_back=$verified;proof_sha256=(Get-FileHash -LiteralPath (Join-Path $root 'results/W2/PROOF.md')).Hash.ToLower();target_exact=$true;arithmetic_passed=$a.passed;native_or_independent_review_performed=$false} | ConvertTo-Json -Depth 3
