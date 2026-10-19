$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$base=Join-Path $root 'results/R008_R2'
$utf8=New-Object System.Text.UTF8Encoding($false)
function WriteNew([string]$name,[string]$s){
 $b=$utf8.GetBytes($s)
 $f=[IO.File]::Open((Join-Path $base $name),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
 try{$f.Write($b,0,$b.Length)}finally{$f.Dispose()}
}
$check=Get-Content -LiteralPath (Join-Path $base 'DELIVERY_CHECK_003.json') -Raw|ConvertFrom-Json
if(-not $check.all_checks_pass){throw 'Cannot seal failed delivery'}
if(Test-Path -LiteralPath (Join-Path $base 'CHECKSUMS.sha256')){throw 'Checksum file exists: no overwrite'}
$files=@(Get-ChildItem -LiteralPath $base -Recurse -File|Sort-Object FullName|ForEach-Object{$_.FullName.Substring($base.Length+1).Replace('\','/')})
$manifest=[ordered]@{
 generated_utc=[DateTime]::UtcNow.ToString('o')
 scope='All recursive files under results/R008_R2 at generation; exclude checksum itself; include this manifest'
 excluded=@('CHECKSUMS.sha256')
 covered_files=@($files+'CHECKSUMS_MANIFEST_002.json'|Sort-Object)
 original_missing_checksum_corrected_now=$true
 creation='CreateNew, no overwrite, no backdating'
 mathematical_status='AUDIT_FINDING_ONLY / CHECKPOINT; unchanged'
 round_closed=$false
}
WriteNew 'CHECKSUMS_MANIFEST_002.json' ($manifest|ConvertTo-Json -Depth 12)
$lines=@(foreach($rel in $manifest.covered_files){
 $path=Join-Path $base $rel
 $h=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
 $h+'  '+$rel
})
WriteNew 'CHECKSUMS.sha256' (($lines -join ([string][char]10))+[char]10)
$verified=0
foreach($line in [IO.File]::ReadLines((Join-Path $base 'CHECKSUMS.sha256'))){
 $expected=$line.Substring(0,64)
 $rel=$line.Substring(66)
 $actual=(Get-FileHash -LiteralPath (Join-Path $base $rel) -Algorithm SHA256).Hash.ToLowerInvariant()
 if($actual -ne $expected){throw "Checksum mismatch $rel"}
 $verified++
}
foreach($n in @('CHECKSUMS.sha256','CHECKSUMS_MANIFEST_002.json')){(Get-Item -LiteralPath (Join-Path $base $n)).IsReadOnly=$true}
[ordered]@{generated_utc=$manifest.generated_utc;covered_and_verified_files=$verified;checksum_sha256=(Get-FileHash -LiteralPath (Join-Path $base 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant();all_checks_pass=$true;round_closed=$false}|ConvertTo-Json
