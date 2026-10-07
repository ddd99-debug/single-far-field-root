$ErrorActionPreference='Stop'
$workspace=[IO.Path]::GetFullPath((Get-Location).Path)
$stage=[IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T021'))
function Assert-InWorkspace([string]$path) {
 $full=[IO.Path]::GetFullPath($path)
 if (-not $full.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $path" }
 return $full
}
$initial=Get-Content -Raw -LiteralPath (Join-Path $stage 'INPUT_HASH_CHECK.json')|ConvertFrom-Json
$inputChecks=@()
foreach($row in $initial.entries) {
 $full=Assert-InWorkspace (Join-Path $workspace $row.path)
 $sha=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
 $inputChecks+=[ordered]@{path=$row.path;expected=$row.expected;actual=$sha;match=($sha -eq $row.expected)}
}
$inputFailures=@($inputChecks|Where-Object {-not $_.match})
$roleChecks=@()
foreach($role in @('authors/A','authors/B','authors/C','reviews/R1','reviews/R2','review_packet001')) {
 $dir=[IO.Path]::GetFullPath((Join-Path $stage $role))
 $checksPath=Join-Path $dir 'CHECKSUMS.sha256'
 if (-not (Test-Path -LiteralPath $checksPath)) { throw "Missing completed role/packet checksum: $role" }
 foreach($line in Get-Content -LiteralPath $checksPath) {
  if($line -match '^([a-fA-F0-9]{64})\s+\*?(.+)$') {
   $expected=$Matches[1].ToLowerInvariant(); $rel=$Matches[2]
   $full=Assert-InWorkspace (Join-Path $dir $rel)
   if(-not $full.StartsWith($dir+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Role checksum path escaped role directory' }
   $actual=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
   $roleChecks+=[ordered]@{role=$role;path=$rel;expected=$expected;actual=$actual;match=($actual -eq $expected)}
  } elseif($line.Trim()) { throw "Unparsed checksum line in $role" }
 }
}
$roleFailures=@($roleChecks|Where-Object {-not $_.match})
$jsonErrors=@()
$jsonFiles=@(Get-ChildItem -LiteralPath $stage -Recurse -File -Filter '*.json')
foreach($file in $jsonFiles) { try { $null=Get-Content -Raw -LiteralPath $file.FullName|ConvertFrom-Json -ErrorAction Stop } catch {$jsonErrors+=$file.FullName} }
$report=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');scope='Byte and process-artifact integrity only, not mathematical verification';input_count=$inputChecks.Count;input_mismatches=$inputFailures;role_hash_count=$roleChecks.Count;role_hash_mismatches=$roleFailures;json_files_parsed=$jsonFiles.Count;json_errors=$jsonErrors;role_entries=$roleChecks;old_input_entries=$inputChecks}
[IO.File]::WriteAllText((Join-Path $stage 'INTEGRITY_REPORT.json'),($report|ConvertTo-Json -Depth 10),[Text.UTF8Encoding]::new($false))
if($inputFailures.Count -or $roleFailures.Count -or $jsonErrors.Count){throw 'Integrity mismatch; no seal permitted.'}
[ordered]@{utc=$report.utc;input_count=$inputChecks.Count;input_mismatches=0;role_hash_count=$roleChecks.Count;role_hash_mismatches=0;json_errors=0}|ConvertTo-Json
