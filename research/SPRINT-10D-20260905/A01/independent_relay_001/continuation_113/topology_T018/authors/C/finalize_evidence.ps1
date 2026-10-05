param()
$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$author=(Resolve-Path -LiteralPath 'results/c018_topology/T018/authors/C').Path
if(-not $author.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Author path outside workspace'}
$utc=[DateTime]::UtcNow.ToString('o')
$manifest=Get-Content -LiteralPath 'INPUT_MANIFEST_C113.json' -Raw | ConvertFrom-Json
$manifestHash=(Get-FileHash -LiteralPath 'INPUT_MANIFEST_C113.json' -Algorithm SHA256).Hash.ToLowerInvariant()
$expected=@{}
foreach($item in $manifest.entries){$expected[$item.staged_path]=$item.sha256}
$events=@(Get-Content -LiteralPath (Join-Path $author 'READ_EVENTS.jsonl') | ForEach-Object {$_ | ConvertFrom-Json})
$sources=@(foreach($group in ($events | Group-Object -Property path,sha256)){
  $first=$group.Group[0]
  $current=(Get-FileHash -LiteralPath $first.path -Algorithm SHA256).Hash.ToLowerInvariant()
  [ordered]@{path=$first.path;sha256_read=$first.sha256;total_lines=$first.lines;read_intervals=@($group.Group | ForEach-Object {[ordered]@{start=$_.read_start;end=$_.read_end}});current_sha256=$current;unchanged_since_this_read=($current -eq $first.sha256);manifest_sha256=$expected[$first.path];evidence='Literal read output retained in RAW_READ_OUTPUT.txt'}
})
$bindings=[ordered]@{schema='c113-author-C-read-binding-v1';utc=$utc;manifest_sha256=$manifestHash;manifest_entries_parsed=$manifest.entries.Count;semantic_scope='Only recorded proof scopes; manifest inventory is not body reading';sources=$sources}
$bindings | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $author 'SOURCE_READ_BINDINGS.json')
$mismatches=@($sources | Where-Object {$_.manifest_sha256 -and $_.manifest_sha256 -ne $_.sha256_read})
$hash005=(Get-FileHash -LiteralPath (Join-Path $author 'RAW_TRACE_REMAINDER_005.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if($hash005 -ne 'd32076cd1e8d4bd13c88063dd1975b14f722cc9627b7dc6dd0b27922f237dd1c'){throw '005 bytes changed'}
if($mismatches.Count -gt 0){throw 'Used source manifest mismatch'}
$state=Get-Content -LiteralPath (Join-Path $author 'STATE_DELTA.json') -Raw | ConvertFrom-Json
$state.exact_identities=@('Raw source R1 and full conformal remainder R2; normal/source-only R3 preserved and qualified in 007','Conditional fixed projection transport/flux equivalence','Author reconstruction of lead004/004a sign, derivative orders and gauge')
$state.conditional_result='Full A007 solve plus explicitly paid 007 inputs imply S5-S7 delta^-40 e^2/t; exact remainder has no repeated linear transport; not instantiated on full U002'
$state.first_open_arrow='Actual five-response critical bounds on full U002, including Q resampling, to a favorable complete transport-inclusive joint certificate after R_t identification; residual multiplier and full A007(67) defect remain unevaluated.'
$state.author_runtime='BOUNDED_WORK_FINISHED_RETURNING_NORMALLY'
$state | Add-Member -NotePropertyName final_scheme -NotePropertyValue 'A007 full conformal derivative (62)-(66)' -Force
$state | Add-Member -NotePropertyName file005_preserved_sha256 -NotePropertyValue $hash005 -Force
$state | Add-Member -NotePropertyName author_check -NotePropertyValue 'Lead004/004a checked at stated conditional domain; no independent acceptance or new-U inverse' -Force
$state | Add-Member -NotePropertyName final_utc -NotePropertyValue $utc -Force
$state | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $author 'STATE_DELTA.json')
$role=Get-Content -LiteralPath (Join-Path $author 'ROLE_REGISTRY.json') -Raw | ConvertFrom-Json
$role.utc=$utc
$role.status='BOUNDED_WORK_FINISHED_RETURNING_NORMALLY'
$role | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $author 'ROLE_REGISTRY.json')
$required=@('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','STATEMENT.md','PROOF.md','SOURCE_READ_BINDINGS.json','RAW_TRACE_REMAINDER_005.md','LEAD004_AUTHOR_HOSTILE_CHECK_006.md','SCHEME_QUALIFICATION_007.md')
$integrity=[ordered]@{utc=$utc;scope='Author C local artifact integrity, not mathematical verification';bound_source_versions=$sources.Count;read_events=$events.Count;used_manifest_hash_mismatches=$mismatches.Count;file005_unchanged=$true;file005_sha256=$hash005;owned_pending_requests=0;mathematical_service_status='NOT_EXECUTED/NO_MATHEMATICAL_VERDICT';mathematical_computation_runs=0;required_files_present=@($required | ForEach-Object {[ordered]@{file=$_;present=(Test-Path -LiteralPath (Join-Path $author $_))}})}
$integrity | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $author 'INTEGRITY_CHECK.json')
$exclude=@('CHECKSUMS.sha256','FINAL_HASH_READBACK.json')
$files=@(Get-ChildItem -LiteralPath $author -File | Where-Object {$_.Name -notin $exclude} | Sort-Object Name)
$rows=@($files | ForEach-Object {((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant())+'  '+$_.Name})
$rows | Set-Content -LiteralPath (Join-Path $author 'CHECKSUMS.sha256')
$bad=@(foreach($row in (Get-Content -LiteralPath (Join-Path $author 'CHECKSUMS.sha256'))){
  $parts=$row -split '  ',2
  $actual=(Get-FileHash -LiteralPath (Join-Path $author $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
  if($actual -ne $parts[0]){$parts[1]}
})
$report=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');scope='File integrity only';checksum_file_sha256=(Get-FileHash -LiteralPath (Join-Path $author 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant();covered_files=$files.Count;checksum_failures=$bad;used_manifest_hash_mismatches=$mismatches.Count;source_versions=$sources.Count;read_events=$events.Count;file005_unchanged=$true;owned_pending_requests=0;terminal_verdict='CHECKPOINT'}
$report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $author 'FINAL_HASH_READBACK.json')
$report | ConvertTo-Json -Depth 8
if($bad.Count -gt 0){throw 'Output checksum readback failed'}
