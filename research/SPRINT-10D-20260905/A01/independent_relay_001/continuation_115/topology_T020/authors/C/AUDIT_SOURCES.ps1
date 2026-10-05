$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$ownedDir = Join-Path $taskRoot 'results/c018_topology/T020/authors/C'
$prefix = $taskRoot.TrimEnd([char[]]'\/') + [IO.Path]::DirectorySeparatorChar
$readSet = Get-Content -LiteralPath (Join-Path $ownedDir 'SOURCE_READ_SET.json') -Raw | ConvertFrom-Json
$manifest = Get-Content -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C115.json') -Raw | ConvertFrom-Json
$entries = @{}
foreach ($item in $manifest.entries) { $entries[$item.staged_path] = $item }
$rows = foreach ($item in $readSet) {
  $full = [IO.Path]::GetFullPath((Join-Path $taskRoot $item.path))
  if (-not $full.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace' }
  $info = Get-Item -LiteralPath $full
  $sha = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
  $expected = if ($entries.ContainsKey($item.path)) { $entries[$item.path].sha256 } else { $null }
  [pscustomobject]@{path=$item.path;bytes=$info.Length;sha256=$sha;read_scope=$item.scope;detail=$item.detail;expected_manifest_sha256=$expected;manifest_match=if($expected){$expected -eq $sha}else{$null}}
}
$record = [pscustomobject]@{recorded_utc=[DateTime]::UtcNow.ToString('o');purpose='Source byte binding only, not a mathematical computation';entries=$rows}
$record | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $ownedDir 'SOURCE_HASHES.json') -Encoding utf8
$lines = @('# Read scope and exact exposure','', 'Author C only. FULL means complete text reading, not independent verification of every dependency. PARTIAL is exact below. Source hashes and manifest comparisons are in SOURCE_HASHES.json.','', '| Source | Scope | Actual use |','|---|---|---|')
foreach ($row in $rows) { $lines += ('| '+$row.path+' | '+$row.read_scope+' | '+$row.detail.Replace('|','/')+' |') }
$lines += @('', 'UNREAD: all current author A files; current author B files other than DRAFT_002; current reviewers; all unlisted archive/corpus entries; C111 executable/certificate source and outputs except the complete prose proof description. No seed certificate rerun or whole-corpus novelty audit occurred. C113 packet002 was located by the manifest but its full text was not used here; exact C114 definitions control the present conditional maps.', '', 'Exposure: required old RESULT and review records contained historical verdict labels and rejection narratives. They were not proof premises. Current lead001/002 and B draft002 are author inputs, not independent review. Root steerings were task guidance. No public source, external upload, private proof upload, model request, MCP memory success, service verdict or peer consensus was imported.', '', 'The initial overlarge read was truncated. Mandatory task/problem/boundary/authorization/shared residual and selected proof sources were reread in bounded calls. The large manifest remains a full parse with targeted semantic reading, explicitly PARTIAL. All source access was within the current generation workspace.')
$lines | Set-Content -LiteralPath (Join-Path $ownedDir 'READ_SCOPE.md') -Encoding utf8
$mismatches = @($rows | Where-Object {$_.manifest_match -eq $false})
[pscustomobject]@{source_count=$rows.Count;manifest_matches=@($rows | Where-Object {$_.manifest_match -eq $true}).Count;mismatches=$mismatches.Count;written=@('SOURCE_HASHES.json','READ_SCOPE.md')} | ConvertTo-Json
if ($mismatches.Count -gt 0) { throw 'Source manifest mismatch' }
