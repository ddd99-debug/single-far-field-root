$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$out=Join-Path $root 'results/R008_R2/PZERO_AUDIT_002'
$packet=Join-Path $root 'input/frozen_B002_R008'
function Hash([string]$p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
$manifest=Get-Content -LiteralPath (Join-Path $packet 'FROZEN_MANIFEST.json') -Raw|ConvertFrom-Json -AsHashtable
$checks=@(foreach($f in $manifest.files){
 $p=[IO.Path]::GetFullPath((Join-Path $packet $f.path))
 if(-not $p.StartsWith($packet+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Packet path outside allowed root'}
 $h=Hash $p
 $len=(Get-Item -LiteralPath $p).Length
 [ordered]@{path=('input/frozen_B002_R008/'+$f.path);sha256=$h;bytes=$len;expected_sha256=$f.sha256;expected_bytes=$f.bytes;match=($h -eq $f.sha256 -and $len -eq $f.bytes);read_scope='byte integrity only unless separately listed as full text'}
})
$expected=@(
 @{name='OPEN_P_ZERO_THEOREM_002.md';sha='d5373fad84b5d187128b842472ddd1db52ee6674e79c22b8b4d0601f56216b96';bytes=21371},
 @{name='SINGULAR_REACH_RESIDUAL_002.md';sha='ae41c00c7825a3b80a9c5aad150e7d268e7f32e6865665f8e4a3f70d6cfd21';bytes=13498},
 @{name='ANTECEDENTS_AND_SCOPE_002.md';sha='f15775cc78323e6f8b8a7d5904ec3f475f1a54b110e76b8d4d43ddf447ce64cd';bytes=5262}
)
# The exact user residual hash is fixed here without normalizing or shortening.
$expected[1].sha='ae41c00c7825a3b80a9c5aad150e7d268e7f32e6865665f8e4a3a4f70d6cfd21'
$explicit=@(foreach($e in $expected){$p=Join-Path $packet $e.name;[ordered]@{path=$e.name;match=((Hash $p) -eq $e.sha -and (Get-Item -LiteralPath $p).Length -eq $e.bytes)}})
$oldLedger=Get-Content -LiteralPath (Join-Path $root 'results/R008_R2/READ_LEDGER_001.json') -Raw|ConvertFrom-Json -AsHashtable
$reused=@(foreach($s in $oldLedger.sources){
 $h=Hash (Join-Path $root $s.path)
 [ordered]@{path=$s.path;sha256=$h;bytes=$s.bytes;total_lines=$s.total_lines;prior_displayed_ranges=$s.actual_displayed_ranges;full_read_previously=$s.union_full_read;hash_unchanged=($h -eq $s.sha256);prior_ledger='results/R008_R2/READ_LEDGER_001.json';not_an_inherited_verdict=$true}
})
$oldArchive=@(foreach($line in [IO.File]::ReadLines((Join-Path $root 'results/R008_R2/CHECKSUMS.sha256'))){
 $rel=$line.Substring(66);$h=Hash (Join-Path $root ('results/R008_R2/'+$rel))
 [ordered]@{path=$rel;match=($h -eq $line.Substring(0,64))}
})
$report=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');kind='Input byte and prior-read integrity, no mathematical certification';packet_checks=$checks;explicit_user_targets=$explicit;prior_actual_full_reads=$reused;MAIN001_archive_checks=$oldArchive;author_memory_snapshots='Hashed as frozen bytes only; contents not read or inherited';all_pass=(@($checks|Where-Object{-not $_.match}).Count -eq 0 -and @($explicit|Where-Object{-not $_.match}).Count -eq 0 -and @($reused|Where-Object{-not $_.hash_unchanged}).Count -eq 0 -and @($oldArchive|Where-Object{-not $_.match}).Count -eq 0)}
$utf8=New-Object System.Text.UTF8Encoding($false)
$bytes=$utf8.GetBytes(($report|ConvertTo-Json -Depth 20))
$stream=[IO.File]::Open((Join-Path $out 'INPUT_INTEGRITY_002.json'),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
if(-not $report.all_pass){throw 'Input integrity mismatch'}
[ordered]@{packet_files=$checks.Count;explicit_user_targets=$explicit.Count;prior_full_reads_hash_matched=$reused.Count;MAIN001_archive_files_unchanged=$oldArchive.Count;all_pass=$report.all_pass}|ConvertTo-Json
