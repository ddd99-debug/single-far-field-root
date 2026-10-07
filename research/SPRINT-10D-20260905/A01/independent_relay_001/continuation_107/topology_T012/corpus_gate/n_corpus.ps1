param([string]$Mode,[string]$Pattern,[int]$Start=1,[int]$End=1000000)
$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$outDir=Join-Path $workspace 'results/c018_topology/T012/corpus_gate'
$inputDir=Join-Path $workspace 'inputs/c107'
$records=[System.Collections.Generic.List[string]]::new()
function Emit($value) {
  if($value -is [string]) {$records.Add($value)} else {$records.Add(($value|ConvertTo-Json -Depth 30 -Compress))}
}
try {
if($Mode -eq 'read' -or $Mode -eq 'headings') {
  if($Pattern -match '^[a-f0-9]{40}$') {$path=Join-Path $inputDir "corpus_text/$Pattern.txt"} else {$path=[IO.Path]::GetFullPath((Join-Path $workspace $Pattern))}
  if(-not $path.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar)) {throw 'Outside workspace'}
  $lines=[IO.File]::ReadAllLines($path)
  Emit @{source=$path.Substring($workspace.Length+1);sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower();total_lines=$lines.Count;range=@($Start,[Math]::Min($End,$lines.Count))}
  for($i=$Start-1;$i -lt [Math]::Min($End,$lines.Count);$i++) {if($Mode -eq 'read' -or $lines[$i] -match '^\s*(#{1,6} |\\(sub)*section|\\begin\{(lemma|theorem|proposition))') {Emit ("{0}: {1}" -f ($i+1),$lines[$i])}}
} elseif($Mode -eq 'lookup' -or $Mode -eq 'units') {
  $index=if($Mode -eq 'lookup'){'BLOB_INDEX.jsonl'}else{'CLAIM_INDEX.jsonl'}
  $count=0
  foreach($line in [IO.File]::ReadLines((Join-Path $inputDir $index))) {
    $r=$line|ConvertFrom-Json
    if($Mode -eq 'lookup') {
      $aliases=@($r.aliases|Where-Object {$_.path -match $Pattern})
      if($aliases.Count -gt 0) {$count++;if($count -le $End) {Emit @{oid=$r.blob_oid;lines=$r.line_count;bytes=$r.bytes;aliases=$aliases;minimal=$r.minimal_locatable_commits;order=$r.earliest_order;pre=$r.pre_C106_reachable}}}
    } elseif($r.heading -match $Pattern) {$count++;if($count -le $End) {Emit ($r|Select-Object id,path,heading,minimal_locatable_commits,pre_C106_reachable)}}
  }
  Emit @{matching=$count;displayed=[Math]::Min($count,$End);limit=$End}
} else {throw 'Unknown mode'}
} catch {Emit @{error=$_.Exception.Message};throw} finally {
  $receipt=@{utc=[DateTime]::UtcNow.ToString('o');script='n_corpus.ps1';request=@{Mode=$Mode;Pattern=$Pattern;Start=$Start;End=$End};output=$records.ToArray()}
  [IO.File]::AppendAllText((Join-Path $outDir 'N_SCRIPT_REQUEST_OUTPUT.jsonl'),(($receipt|ConvertTo-Json -Depth 40 -Compress)+[Environment]::NewLine))
  $records|ForEach-Object {Write-Output $_}
}
