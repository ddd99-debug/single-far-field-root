$ErrorActionPreference='Stop'
$stage=[IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'results/c018_topology/T029'))
$seen=[Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
$n=0
foreach($line in (Get-Content -LiteralPath (Join-Path $stage 'CHECKSUMS.sha256'))){
 if(-not$line.Trim()){continue}
 if($line-notmatch'^([0-9a-f]{64})  (.+)$'){throw 'Malformed final hash line'}
 $wanted=$Matches[1];$rel=$Matches[2];$p=[IO.Path]::GetFullPath((Join-Path $stage $rel))
 if(-not$p.StartsWith($stage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Hash path escaped stage'}
 if(-not$seen.Add($rel)){throw "Duplicate $rel"}
 if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()-ne$wanted){throw "Changed $rel"};$n++
}
$local=Get-Content -LiteralPath (Join-Path $stage 'LOCAL_ONLY_INVENTORY.json') -Raw|ConvertFrom-Json
$omitted=@('CHECKSUMS.sha256','FINAL_READY.json','evidence/SEAL_STAGE_ACTUAL_RETURN.json','evidence/VERIFY_FINAL_SEAL_ACTUAL_RETURN.json')+@($local.excluded_public_bodies.path)
foreach($f in (Get-ChildItem -LiteralPath $stage -File -Recurse)){
 $r=[IO.Path]::GetRelativePath($stage,$f.FullName).Replace('\','/')
 if(-not$seen.Contains($r)-and$omitted-notcontains$r){throw "Unbound current artifact $r"}
}
foreach($x in $local.excluded_public_bodies){
 $p=Join-Path $stage $x.path
 if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()-ne$x.sha256){throw "Local-only changed $($x.path)"}
}
[ordered]@{verified_utc=[DateTime]::UtcNow.ToString('o');manifest_entries=$n;all_hashes_match=$true;no_unexpected_unbound_files=$true;local_only_hashes_match=$true;scope='Byte integrity only, not mathematical verification';checksum_sha256=(Get-FileHash -LiteralPath (Join-Path $stage 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json
