$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$ownedDir=Join-Path $taskRoot 'results/c018_topology/T020/authors/C'
$readSet=Get-Content -LiteralPath (Join-Path $ownedDir 'SOURCE_READ_SET_REPAIRED.json') -Raw|ConvertFrom-Json
$manifest=Get-Content -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C115.json') -Raw|ConvertFrom-Json
$expected=@{}
foreach($entry in $manifest.entries){$expected[$entry.staged_path]=$entry.sha256}
$prefix=$taskRoot.TrimEnd([char[]]'\/')+[IO.Path]::DirectorySeparatorChar
$rows=foreach($item in $readSet){
 $full=[IO.Path]::GetFullPath((Join-Path $taskRoot $item.path))
 if(-not $full.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside workspace'}
 $sha=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
 [pscustomobject]@{path=$item.path;bytes=(Get-Item -LiteralPath $full).Length;sha256=$sha;scope=$item.scope;detail=$item.detail;expected=if($expected.ContainsKey($item.path)){$expected[$item.path]}else{$null};match=if($expected.ContainsKey($item.path)){$expected[$item.path] -eq $sha}else{$null}}
}
$bad=@($rows|Where-Object {$_.match -eq $false})
[pscustomobject]@{utc=[DateTime]::UtcNow.ToString('o');purpose='Byte binding only';entries=$rows}|ConvertTo-Json -Depth 8|Set-Content -LiteralPath (Join-Path $ownedDir 'SOURCE_HASHES_REPAIRED.json') -Encoding utf8
$lines=@('# Current read scope after beta repair','','FULL denotes complete text read, not independent audit of all dependencies. Original READ_SCOPE.md is preserved. Current author material is not independent verification.','', '| Source | Scope | Actual exposure/use |','|---|---|---|')
foreach($r in $rows){$lines+=('| '+$r.path+' | '+$r.scope+' | '+$r.detail.Replace('|','/')+' |')}
$lines+=@('', 'UNREAD: all other A files, B files other than the three listed source drafts/gate, current reviewers, and all unlisted corpus entries. B separately named repaired prose was not present at the bounded observations. It is not claimed read; the corrected whole return is independently derived in INTEGRATION_009.', '', 'Source truth boundary: rejected beta-bearing draft002/draft004/root002/C005/C006 are exposure and failure provenance, not premises for the repaired formulas. Lead004 is an author repair finding. Root017 is author acknowledgement, not acceptance. Old review records are navigation/scope only.', '', 'No old certificate execution, public retrieval, service/model test, refusal retry, external upload or MCP memory success. Every substantive draft is preserved. Current mathematical object: SECANT_REPAIRED_007, ERRATA_008, INTEGRATION_009 and RESULT_REPAIRED_001.', '', 'The initial large read was truncated; full task/problem/authorization/shared residual and mandatory selected proofs were subsequently read in bounded calls. INPUT_MANIFEST remains PARTIAL semantic inspection after complete parsing. Filesystem source hashes are bookkeeping, not mathematical verification.')
$lines|Set-Content -LiteralPath (Join-Path $ownedDir 'READ_SCOPE_REPAIRED.md') -Encoding utf8
[pscustomobject]@{source_count=$rows.Count;manifest_matches=@($rows|Where-Object {$_.match -eq $true}).Count;mismatches=$bad.Count;written=@('SOURCE_HASHES_REPAIRED.json','READ_SCOPE_REPAIRED.md')}|ConvertTo-Json
if($bad.Count){throw 'Manifest mismatch'}
