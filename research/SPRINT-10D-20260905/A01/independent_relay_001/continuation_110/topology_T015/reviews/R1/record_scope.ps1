$ErrorActionPreference='Stop'
$root=[IO.Path]::GetFullPath((Get-Location).Path)
$packet=Join-Path $root 'results/c018_topology/T015/review_packet001'
$own=Join-Path $root 'results/c018_topology/T015/reviews/R1'
$b=Get-Content -Raw -LiteralPath "$packet/BINDING.json"|ConvertFrom-Json
$ev=@(Get-Content -LiteralPath "$own/READ_EVENTS.jsonl"|ForEach-Object {$_|ConvertFrom-Json})
$rows=foreach($f in $b.files){
 $events=@($ev|Where-Object path -eq $f.packet_path)
 $lines=[IO.File]::ReadAllLines((Join-Path $packet $f.packet_path)).Length
 $scope=if($f.packet_path -eq 'dependencies/C105_PROOF.md'){'PARTIAL'}elseif($f.packet_path -eq 'REVIEW_PACKET.md' -or $events.Count -gt 0){'FULL'}else{'UNREAD'}
 $note=if($f.packet_path -eq 'dependencies/C105_PROOF.md'){'FULL main proof lines 1-1441; embedded mathematical central/infinite_inverse/analytic_foundations/certificate read in full via independently byte-bound standalone copies, normalized-text equality checked. Sparse heading/search exposure beyond 1441 is not a full corpus read. No receipt/outcome body read.'}else{'Full mathematical text read; inclusion does not mean every ancillary result carries the adopted claims.'}
 [pscustomobject]@{path=$f.packet_path;sha256=$f.sha256;bytes=$f.bytes;total_lines=$lines;scope=$scope;explicit_read_ranges=@($events|Select-Object start,end);note=$note}
}
$public='results/c018_topology/T008/authors/A/downloads/Bierstone_Milman_1988.txt'
$out=[ordered]@{object='C110/T015 R1 read scope';definitions=@{FULL='Entire file text read by reviewer, not merely hashed';PARTIAL='Listed mathematical sections read; remainder not claimed read';UNREAD='Content not read; hash may have been checked'};packet_files=$rows;extra_local_source=@{path=$public;sha256=(Get-FileHash -LiteralPath (Join-Path $root $public) -Algorithm SHA256).Hash.ToLowerInvariant();scope='PARTIAL';ranges=@(@(1,130),@(245,265),@(520,540),@(1148,1285));purpose='BM Theorem 0.2, definitions 2.1/3.1/5.4, its proof and local supporting section 5; no foundational full-paper reproof';fullpaper_copied=$false};truncation_account=@('A004 initial combined output truncated; standalone full reread completed','C105 main proof around 1317-1340 re-read explicitly after truncation','Raw JSON envelope Compare-Object diagnostic truncated; input and both result JSON texts read, later schema-aware exact comparison completed','Later rg/read-event inventory summaries truncated: not counted as complete new reads; exact files and earlier full reads retained');created_utc=[DateTime]::UtcNow.ToString('o')}
$out|ConvertTo-Json -Depth 12|Set-Content -LiteralPath "$own/READ_SCOPE.json" -Encoding utf8
$bindingHash=(Get-FileHash -LiteralPath "$packet/BINDING.json" -Algorithm SHA256).Hash.ToLowerInvariant()
$checksHash=(Get-FileHash -LiteralPath "$packet/CHECKSUMS.sha256" -Algorithm SHA256).Hash.ToLowerInvariant()
$checks=foreach($f in $b.files){$p=Join-Path $packet $f.packet_path;$actual=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant();[pscustomobject]@{path=$f.packet_path;expected=$f.sha256;actual=$actual;expected_bytes=$f.bytes;actual_bytes=(Get-Item -LiteralPath $p).Length;match=($actual -eq $f.sha256 -and (Get-Item -LiteralPath $p).Length -eq $f.bytes)}}
$binding=[ordered]@{object='C110 researched-boundary audit packet001';expected_binding_sha256='2d6d2cb9dc51862f684173607da70a5311c0c9028041a285fab3ebb8d872753c';actual_binding_sha256=$bindingHash;expected_checksums_sha256='dd89964bf8b5f9aba09788f57d59e3ae52c5b5979b1e095ebf3cace63631a072';actual_checksums_sha256=$checksHash;files=$checks;file_count=$checks.Count;mismatches=@($checks|Where-Object {-not $_.match}).Count;checked_utc=[DateTime]::UtcNow.ToString('o')}
$binding|ConvertTo-Json -Depth 6|Set-Content -LiteralPath "$own/BINDING_REPORT.json" -Encoding utf8
[pscustomobject]@{full=@($rows|Where-Object scope -eq FULL).Count;partial=@($rows|Where-Object scope -eq PARTIAL).Count;unread=@($rows|Where-Object scope -eq UNREAD).Count;files=$checks.Count;mismatches=$binding.mismatches}

