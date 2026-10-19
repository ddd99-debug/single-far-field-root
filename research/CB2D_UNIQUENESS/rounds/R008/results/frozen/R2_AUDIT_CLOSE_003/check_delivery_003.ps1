$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$base=Join-Path $root 'results/R008_R2'
function Hash([string]$p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
$prior=Get-Content -LiteralPath (Join-Path $base 'RESUMPTION_CHECK_002.json') -Raw | ConvertFrom-Json
$preserved=@($prior.original_outputs_snapshot | ForEach-Object {
 $now=Hash (Join-Path $base $_.path)
 [ordered]@{path=$_.path;match=($now -eq $_.sha256)}
})
$ledger=Get-Content -LiteralPath (Join-Path $base 'READ_LEDGER_001.json') -Raw | ConvertFrom-Json
$unchanged=@($ledger.sources|ForEach-Object{(Hash (Join-Path $root $_.path)) -eq $_.sha256})
$returns=@('MEMORY_EVENT_001.json','MEMORY_IMMEDIATE_001.json','MEMORY_PROOF_001.json','MEMORY_PROOF_002.json','MEMORY_PROOF_003.json','MEMORY_COUNTEREXAMPLE_001.json','MEMORY_TOY_001.json','MEMORY_FAILED_001.json','MEMORY_FINAL_REPORT_001.json')
$memoryChecks=@(foreach($name in $returns){
 $obj=Get-Content -LiteralPath (Join-Path $base ('native_returns/'+$name)) -Raw | ConvertFrom-Json
 $ret=$obj.content[0].text|ConvertFrom-Json
 $p=[IO.Path]::GetFullPath($ret.path)
 if(-not $p.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Nonlocal memory path'}
 $expected=$ret.entry|ConvertTo-Json -Depth 50 -Compress
 $found=0
 foreach($line in [IO.File]::ReadLines($p)){if((($line|ConvertFrom-Json)|ConvertTo-Json -Depth 50 -Compress) -ceq $expected){$found++}}
 [ordered]@{file=$name;matching_actual_entry_count=$found;ok=($found -eq 1 -and $ret.status -eq 'ok')}
})
$jsonFiles=@(Get-ChildItem -LiteralPath $base -Recurse -File -Filter '*.json')
foreach($f in $jsonFiles){$null=Get-Content -LiteralPath $f.FullName -Raw|ConvertFrom-Json}
$formats=@(foreach($name in @('FIRST_REPORT_001.md','REVIEW_SCOPE_001.md','ADDENDUM_002.md','RESULT_002.md')){
 $text=[IO.File]::ReadAllText((Join-Path $base $name))
 $bad=@($text.ToCharArray()|Where-Object{[int]$_ -lt 32 -and [int]$_ -notin @(9,10,13)}).Count
 $open=[regex]::Matches($text,'(?m)^\\\[$').Count
 $close=[regex]::Matches($text,'(?m)^\\\]$').Count
 [ordered]@{file=$name;control_characters=$bad;display_open=$open;display_close=$close;ok=($bad -eq 0 -and $open -eq $close)}
})
$bindings=@(foreach($n in @('001','002')){
 $b=Get-Content -LiteralPath (Join-Path $base ('BINDING_'+$n+'.json')) -Raw|ConvertFrom-Json
 [ordered]@{binding=$n;T0=$b.T0_utc;HARD_END=$b.HARD_END_utc;ok=(([DateTimeOffset]$b.T0_utc).UtcTicks -eq ([DateTimeOffset]::Parse('2026-10-19T01:20:24.343136Z')).UtcTicks -and ([DateTimeOffset]$b.HARD_END_utc).UtcTicks -eq ([DateTimeOffset]::Parse('2026-10-19T07:20:24.343136Z')).UtcTicks)}
})
$ok=@($preserved|Where-Object{-not $_.match}).Count -eq 0 -and @($unchanged|Where-Object{-not $_}).Count -eq 0 -and @($memoryChecks|Where-Object{-not $_.ok}).Count -eq 0 -and @($formats|Where-Object{-not $_.ok}).Count -eq 0 -and @($bindings|Where-Object{-not $_.ok}).Count -eq 0
$report=[ordered]@{
 checked_utc=[DateTime]::UtcNow.ToString('o')
 purpose='Final file/source/native-memory integrity only; not mathematical verification'
 old_artifact_checks=$preserved;source_count=$unchanged.Count;all_source_hashes_match=(@($unchanged|Where-Object{-not $_}).Count -eq 0)
 actual_original_native_append_checks=$memoryChecks;json_parsed_count=$jsonFiles.Count;format_checks=$formats;clock_binding_checks=$bindings
 all_checks_pass=$ok
 mathematical_scope_unchanged=$true;round_closed=$false
 checksum_status='To be generated after final native bookkeeping; actual generation time belongs to CHECKSUMS_MANIFEST_002.json'
}
$utf8=New-Object System.Text.UTF8Encoding($false)
$bytes=$utf8.GetBytes(($report|ConvertTo-Json -Depth 15))
$stream=[IO.File]::Open((Join-Path $base 'DELIVERY_CHECK_003.json'),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
if(-not $ok){throw 'Delivery integrity check failed'}
[ordered]@{checked_utc=$report.checked_utc;preserved_old_files=$preserved.Count;source_hashes=$unchanged.Count;verified_original_native_appends=$memoryChecks.Count;json_parsed=$jsonFiles.Count;all_checks_pass=$ok}|ConvertTo-Json
