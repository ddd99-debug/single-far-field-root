param([string]$Key,[int]$Start=1,[int]$End=150)
$root=$PSScriptRoot
if($Key.StartsWith('input/') -or $Key.StartsWith('.agents/')) {$path=Join-Path $root $Key;$logical=$Key;$expected=$null}
else {
 $queue=Get-Content -LiteralPath (Join-Path $root 'input/QUEUE.json') -Raw | ConvertFrom-Json
 $item=$queue | Where-Object {$_.sha256.StartsWith($Key)} | Select-Object -First 1
 if(!$item){throw 'missing key'}
 $path=(Get-ChildItem -LiteralPath (Join-Path $root 'input/public_corpus') -Filter ($item.sha256+'.*') | Select-Object -First 1).FullName
 $logical=$item.path;if(!$logical){$logical=$item.representative};$expected=$item.sha256
}
$bytes=[IO.File]::ReadAllBytes($path)
$sha=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
if($expected -and ($expected -ne $sha -or $bytes.Length -ne $item.bytes)){throw 'byte identity failed'}
$lines=[IO.File]::ReadAllLines($path,[Text.Encoding]::UTF8)
$End=[Math]::Min($End,$lines.Length)
$txt=($Start..$End | ForEach-Object {"${_}: $($lines[$_-1])"}) -join "`n"
if([Text.Encoding]::UTF8.GetByteCount($txt) -gt 27000){throw 'range too large'}
$record=[ordered]@{path=$path.Substring($root.Length+1);logical=$logical;sha256=$sha;bytes=$bytes.Length;start=$Start;end=$End;total_lines=$lines.Length;eof=($End -eq $lines.Length);delivery_not_reading=$true;at=[DateTime]::UtcNow.ToString('o')}
$json=$record | ConvertTo-Json -Compress
Add-Content -LiteralPath (Join-Path $root 'results/staged_002/AUTHOR_DELIVERED.jsonl') -Value $json -Encoding utf8
$json
$txt
"END $End OF $($lines.Length)"
