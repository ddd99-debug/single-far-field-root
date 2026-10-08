$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$taskOut=$PSScriptRoot
$snapshotDir=Join-Path $taskOut 'read_snapshots'
$paths=@(
'results/c018_topology/T035/authors/A/EARLY_ANGULAR_STEP_001.md',
'results/c018_topology/T035/authors/A/ANGULAR_CERTIFICATE_PROOF.md',
'results/c018_topology/T035/authors/A/RESULT.md',
'results/c018_topology/T035/authors/A/V002_EXTENSION_AND_RETURN.md',
'results/c018_topology/T035/authors/B/001_EARLY_BOUND.md',
'results/c018_topology/T035/authors/B/002_SAFE_HEAD_CUTOFF.md',
'results/c018_topology/T035/authors/B/exact_bounds_v3.ps1',
'results/c018_topology/T035/authors/B/exact_bounds_RETURN_v3.json',
'results/c018_topology/T035/scripts/integrate_certificate_001.py',
'results/c018_topology/T035/scripts/integrate_certificate_002.py',
'results/c018_topology/T035/lead/certificate002/RESULT.json',
'results/c018_topology/T035/lead/M003_COMPLETE_CERTIFICATE_PROOF.md'
)
$records=@();$idx=20
foreach($relative in $paths){
 $idx++;$path=[System.IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
 if(-not $path.StartsWith($taskRoot+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'source escaped workspace'}
 $bytes=[System.IO.File]::ReadAllBytes($path)
 $snapshotName=('{0:D2}_' -f $idx)+[System.IO.Path]::GetFileName($relative)
 [System.IO.File]::WriteAllBytes((Join-Path $snapshotDir $snapshotName),$bytes)
 $lines=([System.IO.File]::ReadAllLines($path)).Length
 $exposure=if($relative -like '*/certificate002/RESULT.json'){'Machine parsed FULL; model used exact margin fields and interface/cutoff metadata, not an independent coefficient-table reconstruction'}else{"FULL lines1-$lines"}
 $records +=[ordered]@{path=$relative;bytes=$bytes.Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();read_exposure=$exposure;snapshot="read_snapshots/$snapshotName"}
}
$data=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');records=$records;prior_full_read_bindings='READ_BINDINGS.json';scope='Author-side checks only; no independent acceptance';verifier='NOT_SUBMITTED; known denial; no retry'}
[System.IO.File]::WriteAllText((Join-Path $taskOut 'FINAL_READ_BINDINGS.json'),($data|ConvertTo-Json -Depth 8),[System.Text.UTF8Encoding]::new($false))
$seal=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');role='AUTHOR_C';status='ASSIGNED_WORK_COMPLETE_NORMAL_RETURN';terminal_verdict='CHECKPOINT';pending_requests=@();running_executables=@();descendants=@();next_evidence_step='Two fresh nonauthor contexts by lead';verifier='NOT_SUBMITTED; no retry';final_scope='M003 carrying Theta in (352,353), K4<4940, finite growth >=88*tau^2/k^2 on 0<tau^2<=2/5; no CB/SC endpoint'}
[System.IO.File]::WriteAllText((Join-Path $taskOut 'SEAL_RETURN.json'),($seal|ConvertTo-Json -Depth 8),[System.Text.UTF8Encoding]::new($false))
$entries=@()
Get-ChildItem -LiteralPath $taskOut -Recurse -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object FullName | ForEach-Object {
 $relative=$_.FullName.Substring($taskOut.Length+1).Replace('\','/')
 $entries +=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$relative
}
[System.IO.File]::WriteAllText((Join-Path $taskOut 'CHECKSUMS.sha256'),(($entries -join "`n")+"`n"),[System.Text.UTF8Encoding]::new($false))
[ordered]@{status='SEALED';files_bound=$entries.Count;additional_sources_bound=$records.Count;pending_owned_requests=0;checksums_sha256=(Get-FileHash -LiteralPath (Join-Path $taskOut 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json
