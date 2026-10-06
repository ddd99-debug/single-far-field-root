$ErrorActionPreference='Stop'
$workspace=[IO.Path]::GetFullPath((Get-Location).Path)
$stage=Join-Path $workspace 'results/c018_topology/T022'
$lineage=Join-Path $stage 'prompt_lineage'
New-Item -ItemType Directory -Path $lineage -Force|Out-Null
$copies=[ordered]@{'000_USER_TASK.md'='data/c018_topology/T022/refs/USER_TASK.md';'001_USER_AUTHORIZATION.md'='data/c018_topology/T022/refs/USER_AUTHORIZATION.md';'002_ACTUAL_LEAD_DISPATCH.md'='inputs/c117/CURRENT_DISPATCH/lead_001.md'}
$promptRecords=@()
foreach($name in $copies.Keys){$src=Join-Path $workspace $copies[$name];$dst=Join-Path $lineage $name;if(Test-Path -LiteralPath $dst){throw 'Never overwrite prompt originals'};Copy-Item -LiteralPath $src -Destination $dst;$promptRecords+=[ordered]@{source=$copies[$name];copy="prompt_lineage/$name";bytes=(Get-Item -LiteralPath $src).Length;sha256=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant()}}
$manifest=Get-Content -Raw -LiteralPath (Join-Path $workspace 'INPUT_MANIFEST_C117.json')|ConvertFrom-Json
$rows=@()
foreach($e in $manifest.entries){$path=[IO.Path]::GetFullPath((Join-Path $workspace $e.staged_path));if(-not $path.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside workspace input'};$sha=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();$bytes=(Get-Item -LiteralPath $path).Length;$rows+=[ordered]@{path=$e.staged_path;expected_sha256=$e.sha256;actual_sha256=$sha;expected_bytes=$e.bytes;actual_bytes=$bytes;match=($sha -eq $e.sha256 -and $bytes -eq $e.bytes);source_commit=$e.source_commit;source_repo_path=$e.source_repo_path;blob_oid=$e.blob_oid;reuse_status=$e.reuse_status}}
$bad=@($rows|Where-Object {-not $_.match})
$report=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');scope='Full manifest metadata parsed and exact bytes compared; not semantic proof audit';baseline=$manifest.baseline;count=$rows.Count;mismatches=$bad.Count;entries=$rows;prompt_originals=$promptRecords}
[IO.File]::WriteAllText((Join-Path $stage 'INPUT_HASH_CHECK.json'),($report|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
if($bad.Count){throw 'Input mismatch'}
[ordered]@{utc=$report.utc;entries=$rows.Count;mismatches=0;prompt_copies=$promptRecords.Count;baseline=$manifest.baseline}|ConvertTo-Json
