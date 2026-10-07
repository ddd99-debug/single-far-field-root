$ErrorActionPreference='Stop'
$r='results/c018_topology/T015/reviews/R2'
$p1='results/c018_topology/T015/review_packet001'
$p2='results/c018_topology/T015/review_packet002'
$b1=Get-Content -Raw -LiteralPath (Join-Path $p1 'BINDING.json') | ConvertFrom-Json
$b2=Get-Content -Raw -LiteralPath (Join-Path $p2 'BINDING.json') | ConvertFrom-Json
$old=@{}
foreach($e in $b1.files){$old[$e.packet_path]=$e}
$rows=@(foreach($e in $b2.files){
  $file=Join-Path $p2 $e.packet_path
  $hash=(Get-FileHash -Algorithm SHA256 -LiteralPath $file).Hash.ToLowerInvariant()
  $previous=$old[$e.packet_path]
  $oldHash=$null
  $sameBytes=$null
  if($null -ne $previous){
    $oldFile=Join-Path $p1 $e.packet_path
    $oldHash=(Get-FileHash -Algorithm SHA256 -LiteralPath $oldFile).Hash.ToLowerInvariant()
    $a=[IO.File]::ReadAllBytes((Resolve-Path -LiteralPath $oldFile))
    $b=[IO.File]::ReadAllBytes((Resolve-Path -LiteralPath $file))
    $sameBytes=($a.Length -eq $b.Length)
    if($sameBytes){for($i=0;$i -lt $a.Length;$i++){if($a[$i] -ne $b[$i]){$sameBytes=$false;break}}}
  }
  $kind=if($null -eq $previous){'NEW'}elseif($sameBytes){'UNCHANGED'}else{'CHANGED'}
  [PSCustomObject]@{path=$e.packet_path;expected_sha256=$e.sha256;actual_sha256=$hash;bytes=(Get-Item -LiteralPath $file).Length;hash_match=($hash -eq $e.sha256);size_match=((Get-Item -LiteralPath $file).Length -eq $e.bytes);packet001_actual_sha256=$oldHash;packet001_original_hash_match=($null -eq $previous -or $oldHash -eq $previous.sha256);literal_bytes_equal_to_packet001=$sameBytes;change_kind=$kind}
})
$missing=@($b1.files | Where-Object {$_.packet_path -notin $b2.files.packet_path} | ForEach-Object {$_.packet_path})
$checks=Get-Content -LiteralPath (Join-Path $p2 'CHECKSUMS.sha256')
$checkRows=@(foreach($line in $checks){
 if($line -match '^([0-9a-fA-F]{64})\s+\*?(.+)$'){
   $actual=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $p2 $Matches[2])).Hash.ToLowerInvariant()
   [PSCustomObject]@{path=$Matches[2];declared=$Matches[1].ToLowerInvariant();actual=$actual;match=($actual -eq $Matches[1].ToLowerInvariant())}
 }elseif($line.Trim()){throw "Unparsed checksum line"}
})
$diff=Get-Content -Raw -LiteralPath (Join-Path $p2 'MATHEMATICAL_DIFF.json') | ConvertFrom-Json
$diffChecks=@(foreach($d in $diff.changed_math){
 $oldText=[IO.File]::ReadAllText((Resolve-Path -LiteralPath (Join-Path $p1 $d.path)))
 $newText=[IO.File]::ReadAllText((Resolve-Path -LiteralPath (Join-Path $p2 $d.path)))
 [PSCustomObject]@{path=$d.path;literal_before_occurrences=([regex]::Matches($oldText,[regex]::Escape($d.before))).Count;exactly_stated_text_replacement=($oldText.Replace($d.before,$d.after) -ceq $newText)}
})
$record=[PSCustomObject]@{
 binding_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $p2 'BINDING.json')).Hash.ToLowerInvariant()
 checksums_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $p2 'CHECKSUMS.sha256')).Hash.ToLowerInvariant()
 files=$rows;checksums_entries=$checkRows;math_diff_checks=$diffChecks;missing_prior_files=$missing
 prior_report_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $r 'FIRST_REPORT.md')).Hash.ToLowerInvariant()
 checked_at_utc=[DateTime]::UtcNow.ToString('o')
}
$out=Join-Path $r 'PACKET002_HASH_AND_DIFF_CHECK.json'
if(Test-Path -LiteralPath $out){throw 'Refuse overwrite of existing packet002 review record'}
$record | ConvertTo-Json -Depth 9 | Set-Content -Encoding utf8 -LiteralPath $out
[PSCustomObject]@{files=$rows.Count;hash_failures=@($rows|Where-Object {-not $_.hash_match -or -not $_.size_match}).Count;original_hash_failures=@($rows|Where-Object {-not $_.packet001_original_hash_match}).Count;unchanged=@($rows|Where-Object {$_.change_kind -eq 'UNCHANGED'}).Count;changes=@($rows|Where-Object {$_.change_kind -ne 'UNCHANGED'});checksum_entries=$checkRows.Count;checksum_failures=@($checkRows|Where-Object {-not $_.match}).Count;diff_checks=$diffChecks;missing_prior_files=$missing;prior_report_sha256=$record.prior_report_sha256} | ConvertTo-Json -Depth 6

