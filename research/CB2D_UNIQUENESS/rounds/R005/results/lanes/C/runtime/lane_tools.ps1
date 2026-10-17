param([string]$Action,[string[]]$Paths,[int]$Number,[string]$Recipient)
$ErrorActionPreference='Stop'
$lanePath=Join-Path (Get-Location) 'results/cb2d/CB2D-R001-20261016/lanes/C'
$utf8Encoding=[System.Text.UTF8Encoding]::new($false)
if($Action -eq 'read') {
  foreach($relativePath in $Paths) {
    $absolutePath=(Resolve-Path -LiteralPath $relativePath).Path
    if(-not $absolutePath.StartsWith((Get-Location).Path,[System.StringComparison]::OrdinalIgnoreCase)){throw 'workspace boundary'}
    $record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');path=$relativePath;sha256=(Get-FileHash -LiteralPath $absolutePath -Algorithm SHA256).Hash.ToLower();utf8_bytes=(Get-Item -LiteralPath $absolutePath).Length;range='full file';status='Read in tool output; mathematical use separately scoped'}
    [System.IO.File]::AppendAllText((Join-Path $lanePath 'runtime/READING_LEDGER.jsonl'),(($record|ConvertTo-Json -Compress)+"`n"),$utf8Encoding)
  }
}
if($Action -eq 'dispatch') {
  $relativePath='results/cb2d/CB2D-R001-20261016/lanes/C/input/dispatch_{0:d3}.md' -f $Number
  $absolutePath=(Resolve-Path -LiteralPath $relativePath).Path
  $record=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');parent_RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';recipient=$Recipient;mechanism='collaboration.send_message';path=$relativePath;sha256=(Get-FileHash -LiteralPath $absolutePath -Algorithm SHA256).Hash.ToLower();utf8_bytes=(Get-Item -LiteralPath $absolutePath).Length}
  [System.IO.File]::AppendAllText((Join-Path $lanePath 'runtime/DISPATCH_LEDGER.jsonl'),(($record|ConvertTo-Json -Compress)+"`n"),$utf8Encoding)
  $record|ConvertTo-Json -Compress
  [System.IO.File]::ReadAllText($absolutePath)
}
