param([Parameter(ValueFromRemainingArguments=$true)][string[]]$Specs)
$root=(Get-Location).Path
$ledger=Join-Path $root 'runtime/R3_defect/READ_LEDGER.jsonl'
foreach($spec in $Specs) {
  $parts=$spec -split '::'
  $p=[System.IO.Path]::GetFullPath((Join-Path $root $parts[0]))
  if(-not $p.StartsWith($root+[System.IO.Path]::DirectorySeparatorChar)) { throw 'Outside workspace' }
  $lines=[System.IO.File]::ReadAllLines($p)
  $ranges=@()
  if($parts.Count -eq 1) {$ranges+=,@(1,$lines.Count)}
  else {foreach($pair in ($parts[1] -split ',')) { $ab=$pair -split '-';$ranges+=,@([int]$ab[0],[Math]::Min([int]$ab[1],$lines.Count)) }}
  $record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');review='R003/R3_defect';path=$parts[0];sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower();line_count=$lines.Count;ranges=$ranges}
  $json=$record|ConvertTo-Json -Compress -Depth 10
  Add-Content -LiteralPath $ledger -Value $json -Encoding UTF8
  Write-Output $json
  foreach($ab in $ranges) { for($i=$ab[0];$i -le $ab[1];$i++) {Write-Output ('{0}: {1}' -f $i,$lines[$i-1])} }
}
