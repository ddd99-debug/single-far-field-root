$ErrorActionPreference='Stop'
$workspaceRoot=(Get-Location).Path
$outputRoot=Join-Path $workspaceRoot 'results/R008_R2'
function Write-NewJson([string]$Name,$Value) {
  $filePath=Join-Path $outputRoot $Name
  $stream=[IO.File]::Open($filePath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
  try { $writer=[IO.StreamWriter]::new($stream,[Text.UTF8Encoding]::new($false)); $writer.Write(($Value|ConvertTo-Json -Depth 30)); $writer.WriteLine(); $writer.Flush() } finally { $stream.Dispose() }
}
function Digest([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
$packetRoot=Join-Path $workspaceRoot 'input/frozen_MAIN001'
$manifest=Get-Content -LiteralPath (Join-Path $packetRoot 'FROZEN_MANIFEST.json') -Raw | ConvertFrom-Json
$checks=@(foreach($entry in $manifest.files) {
  $filePath=Join-Path $packetRoot $entry.path
  $actual=Digest $filePath
  $size=(Get-Item -LiteralPath $filePath).Length
  [ordered]@{path=('input/frozen_MAIN001/'+$entry.path);sha256=$actual;expected_sha256=$entry.sha256;bytes=$size;expected_bytes=$entry.bytes;match=($actual -eq $entry.sha256 -and $size -eq $entry.bytes)}
})
if(@($checks|Where-Object {-not $_.match}).Count) { throw 'Frozen packet mismatch' }
$targetHash=Digest (Join-Path $packetRoot 'PERSONAL_DERIVATION_001_v2.md')
if($targetHash -ne '65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe') { throw 'Target mismatch' }
$events=@(Get-Content -LiteralPath (Join-Path $outputRoot 'READ_EVENTS_001.jsonl') | ForEach-Object { $_|ConvertFrom-Json })
$authorLedger=Get-Content -LiteralPath (Join-Path $packetRoot 'READ_LEDGER_001.json') -Raw | ConvertFrom-Json
$sourceChecks=@(foreach($group in ($events|Group-Object path)) {
  $relative=$group.Name
  $resolved=(Resolve-Path -LiteralPath $relative).Path
  if(-not $resolved.StartsWith($workspaceRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Path escapes workspace' }
  $actual=Digest $resolved
  $eventHashes=@($group.Group.sha256|Sort-Object -Unique)
  $expected=@($authorLedger.files|Where-Object {$_.path -eq $relative})
  $sourceMatch=$null
  if($expected.Count) {$sourceMatch=($expected[0].sha256 -eq $actual)}
  [ordered]@{path=$relative;sha256=$actual;read_hashes=$eventHashes;stable_since_read=($eventHashes.Count -eq 1 -and $eventHashes[0] -eq $actual);author_ledger_expected=$(if($expected.Count){$expected[0].sha256}else{$null});author_match=$sourceMatch}
})
if(@($sourceChecks|Where-Object {-not $_.stable_since_read -or $_.author_match -eq $false}).Count) { throw 'Read source mismatch' }
Write-NewJson 'INPUT_INTEGRITY_001.json' ([ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');kind='byte_integrity_only_not_mathematical_verification';packet=$checks;read_sources=$sourceChecks;all_checked_pass=$true;python_attempt='No usable output or artifact; WindowsApps alias detected; not retried. PowerShell implementation is the executed check.'})
$v1=[IO.File]::ReadAllLines((Join-Path $packetRoot 'PERSONAL_DERIVATION_001.md'))
$v2=[IO.File]::ReadAllLines((Join-Path $packetRoot 'PERSONAL_DERIVATION_001_v2.md'))
$table=New-Object 'int[,]' ($v1.Length+1),($v2.Length+1)
for($i=$v1.Length-1;$i -ge 0;$i--) {for($j=$v2.Length-1;$j -ge 0;$j--) {if($v1[$i] -ceq $v2[$j]) {$table[$i,$j]=1+$table[($i+1),($j+1)]}else{$table[$i,$j]=[Math]::Max($table[($i+1),$j],$table[$i,($j+1)])}}}
$changes=[Collections.Generic.List[object]]::new()
$i=0;$j=0
while($i -lt $v1.Length -or $j -lt $v2.Length) {
  if($i -lt $v1.Length -and $j -lt $v2.Length -and $v1[$i] -ceq $v2[$j]) {$i++;$j++;continue}
  if($j -lt $v2.Length -and ($i -eq $v1.Length -or $table[$i,($j+1)] -ge $table[($i+1),$j])) {$changes.Add([ordered]@{operation='add_v2';line=$j+1;text=$v2[$j]});$j++}
  else {$changes.Add([ordered]@{operation='remove_v1';line=$i+1;text=$v1[$i]});$i++}
}
Write-NewJson 'AUTHOR_V1_V2_DIFF_001.json' ([ordered]@{method='exact-line longest-common-subsequence';v1_sha256=(Digest (Join-Path $packetRoot 'PERSONAL_DERIVATION_001.md'));v2_sha256=$targetHash;changes=$changes.ToArray()})
[ordered]@{packet_files=$checks.Count;read_files=$sourceChecks.Count;all_checked_pass=$true;diff_changes=$changes.Count}|ConvertTo-Json -Compress
