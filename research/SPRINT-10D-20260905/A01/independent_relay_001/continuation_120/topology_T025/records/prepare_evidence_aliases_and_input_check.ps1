$ErrorActionPreference='Stop'
$base=Join-Path (Get-Location) 'results/c018_topology/T025'
$dest=Join-Path $base 'evidence_text'
if(-not(Test-Path -LiteralPath $dest)){New-Item -ItemType Directory -Path $dest | Out-Null}
$items=@(
 @('authors/B/computation/PYTHON_FAILURE.json','B_python_failure.txt'),
 @('authors/B/computation/EXACT_ANGULAR_RETURN.json','B_exact_angular_return.txt'),
 @('reviews/R1/exact_checks.run.json','R1_python_failed_run.txt'),
 @('reviews/R1/exact_checks.actual_output.json','R1_exact_rational_output.txt'),
 @('reviews/R2/exact_identity_checks.explicit_python.run.json','R2_explicit_python_run.txt'),
 @('reviews/R2/exact_identity_checks.explicit_python.actual.txt','R2_exact_python_output.txt'),
 @('reviews/R2/exact_identity_checks.js.actual.txt','R2_exact_js_output.txt')
)
$rows=@()
foreach($p in $items){
 $s=Join-Path $base $p[0]; $d=Join-Path $dest $p[1]
 $h=(Get-FileHash -LiteralPath $s).Hash.ToLower()
 if(Test-Path -LiteralPath $d){if((Get-FileHash -LiteralPath $d).Hash.ToLower() -ne $h){throw 'alias mismatch'}}else{Copy-Item -LiteralPath $s -Destination $d}
 $rows+=[ordered]@{source=$p[0];alias=('evidence_text/'+$p[1]);bytes=(Get-Item -LiteralPath $s).Length;source_sha256=$h;alias_sha256=(Get-FileHash -LiteralPath $d).Hash.ToLower();scope='Exact limited mathematical calculation or runtime record; not PDE/whole-theorem verification'}
}
$enc=[Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText((Join-Path $base 'records/MATH_ALIAS_BINDINGS_FINAL.json'),($rows|ConvertTo-Json -Depth 6),$enc)
$prior=Get-Content -LiteralPath (Join-Path $base 'records/INPUT_BYTE_CHECK.json') -Raw | ConvertFrom-Json
$failed=@()
foreach($p in $prior.checks){
 $absolute=[IO.Path]::GetFullPath((Join-Path (Get-Location) $p.path))
 if(-not $absolute.StartsWith((Get-Location).Path,[StringComparison]::OrdinalIgnoreCase)){throw 'input escaped workspace'}
 if(-not(Test-Path -LiteralPath $absolute)){$failed+=[ordered]@{path=$p.path;error='missing'};continue}
 $fi=Get-Item -LiteralPath $absolute
 $hash=(Get-FileHash -LiteralPath $absolute).Hash.ToLower()
 if($fi.Length -ne $p.bytes -or $hash -ne $p.sha256){$failed+=[ordered]@{path=$p.path;expected_sha256=$p.sha256;actual_sha256=$hash}}
}
$integrity=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');baseline=$prior.baseline;compared_to='records/INPUT_BYTE_CHECK.json';count=@($prior.checks).Count;failed_count=$failed.Count;failures=$failed;scope='BYTE_ONLY frozen-input preservation; not semantic audit'}
[IO.File]::WriteAllText((Join-Path $base 'records/FINAL_INPUT_IMMUTABILITY.json'),($integrity|ConvertTo-Json -Depth 8),$enc)
$integrity|ConvertTo-Json -Depth 8

