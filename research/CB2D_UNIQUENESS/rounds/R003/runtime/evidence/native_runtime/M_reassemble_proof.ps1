$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
if(-not $taskRoot.Replace('\','/').EndsWith('/rounds/R003/runtime/native/generation')){throw 'wrong workspace'}
$pre='results/cb2d/CB2D-R001-20261016/'
$utf=[Text.UTF8Encoding]::new($false);$nl=[string][char]10
function Hash-B($b){([BitConverter]::ToString([Security.Cryptography.SHA256]::HashData([byte[]]$b))).Replace('-','').ToLowerInvariant()}
$mf=Get-Content ($pre+'PROOF_MANIFEST.json') -Raw|ConvertFrom-Json
$oldHash=$mf.compiled_sha256
$src=[IO.File]::ReadAllText('runtime/M_assemble_delivery.py')
$intro=[regex]::Match($src,'(?s)intro="""(.*?)"""').Groups[1].Value
$ms=[IO.MemoryStream]::new();$b=$utf.GetBytes($intro);$ms.Write($b,0,$b.Length)
$ix=0
foreach($p in $mf.parts){
 $ix++;$header=$nl+$nl+'---'+$nl+$nl+"# 部件 $($ix): $($p.path)"+$nl+$nl+"作用域：$($p.scope)"+$nl+$nl+'<!-- BEGIN EXACT ORIGINAL BYTES -->'+$nl+$nl
 $b=$utf.GetBytes($header);$ms.Write($b,0,$b.Length)
 $part=[IO.File]::ReadAllBytes($p.path);if((Hash-B $part)-ne$p.sha256){throw 'part changed'}
 $p.offset=$ms.Position;$ms.Write($part,0,$part.Length)
 $b=$utf.GetBytes($nl+$nl+'<!-- END EXACT ORIGINAL BYTES -->'+$nl);$ms.Write($b,0,$b.Length)
}
$all=$ms.ToArray();$ms.Dispose()
foreach($p in $mf.parts){$seg=[byte[]]::new($p.bytes);[Buffer]::BlockCopy($all,[int]$p.offset,$seg,0,[int]$p.bytes);if((Hash-B $seg)-ne$p.sha256){throw 'slice mismatch'}}
[IO.File]::WriteAllBytes(($pre+'PROOF.md'),$all)
$mf.compiled_sha256=Hash-B $all;$mf.compiled_bytes=$all.Length;$mf.assembled_at_utc=[DateTime]::UtcNow.ToString('o')
[IO.File]::WriteAllText(($pre+'PROOF_MANIFEST.json'),($mf|ConvertTo-Json -Depth 16),$utf)
$note=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');old_compiled_sha256=$oldHash;new_compiled_sha256=$mf.compiled_sha256;change='Header formatting only; every complete source part remains exact';all_parts_exact=$true;parts=$mf.parts.Count}
[IO.File]::WriteAllText('runtime/M_ASSEMBLY_HEADER_CORRECTION.json',($note|ConvertTo-Json -Depth 10),$utf)
$note|ConvertTo-Json

