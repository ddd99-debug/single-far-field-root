$ErrorActionPreference='Stop'
$workspaceRoot=[IO.Path]::GetFullPath((Get-Location).Path)
$rootPrefix=$workspaceRoot.TrimEnd('\')+'\'
$out=[IO.Path]::GetFullPath($PSScriptRoot)
$parent=[IO.Path]::GetFullPath((Join-Path $workspaceRoot 'results/c018_topology/T009/authors/C'))
if ($out -ne (Join-Path $parent 'monopole_004')) { throw 'Wrong authorized workspace.' }
$utf8=New-Object System.Text.UTF8Encoding($false)
$stdout=Join-Path $out 'FINALIZE.stdout.txt'
$stderr=Join-Path $out 'FINALIZE.stderr.txt'
if ((Test-Path -LiteralPath $stdout) -or (Test-Path -LiteralPath $stderr)) { throw 'Preserve existing logs; do not rerun this version.' }
$log=New-Object 'System.Collections.Generic.List[string]'
function LocalFile([string]$relative) {
 $path=[IO.Path]::GetFullPath((Join-Path $workspaceRoot $relative))
 if (-not $path.StartsWith($rootPrefix,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace.' }
 $resolved=(Resolve-Path -LiteralPath $path).Path
 if (-not $resolved.StartsWith($rootPrefix,[StringComparison]::OrdinalIgnoreCase)) { throw 'Resolved outside workspace.' }
 return $resolved
}
try {
 $stamp=[DateTime]::UtcNow.ToString('o')
 $log.Add("UTC $stamp; local metadata-only check; no mathematical executable.")
 $oldChecksum=Join-Path $parent 'CHECKSUMS.sha256'
 $oldLines=Get-Content -LiteralPath $oldChecksum
 foreach ($line in $oldLines) {
  $relative=$line.Substring(66)
  $path=[IO.Path]::GetFullPath((Join-Path $parent $relative))
  if (-not $path.StartsWith($parent+'\',[StringComparison]::OrdinalIgnoreCase)) { throw 'Invalid parent checksum path.' }
  if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() -ne $line.Substring(0,64)) { throw "Prior finalized byte mismatch: $relative" }
 }
 [IO.File]::WriteAllBytes((Join-Path $out 'PARENT_CHECKSUMS_REFERENCE.sha256'),[IO.File]::ReadAllBytes($oldChecksum))
 $log.Add("All $($oldLines.Count) previously finalized files match the original parent manifest; parent checksum bytes copied read-only to additive evidence.")
 $manifest=Get-Content -LiteralPath (LocalFile 'INPUT_MANIFEST_C104.json') -Raw | ConvertFrom-Json
 $expected=@{}
 foreach($entry in $manifest.entries){$expected[$entry.staged_path]=$entry.sha256}
 $inventory=Get-Content -LiteralPath (Join-Path $out 'READ_INVENTORY.json') -Raw | ConvertFrom-Json
 $readLines=New-Object 'System.Collections.Generic.List[string]'
 $matches=0
 foreach($entry in $inventory.entries){
  $path=LocalFile $entry.path
  $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  $match=$null
  if($expected.ContainsKey($entry.path)){$match=($hash -eq $expected[$entry.path]);if(-not $match){throw "Frozen input mismatch $($entry.path)"};$matches++}
  $readLines.Add(([ordered]@{path=$entry.path;read_status=$entry.read_status;use=$entry.use;sha256_at_finalization=$hash;bytes=(Get-Item -LiteralPath $path).Length;observed_utc=$stamp;frozen_primary_manifest_match=$match;original_read_time_hash_claimed=$false}|ConvertTo-Json -Compress))
 }
 [IO.File]::WriteAllLines((Join-Path $out 'READ_LOG.jsonl'),$readLines,$utf8)
 $log.Add("Read inventory $($readLines.Count) entries hashed; $matches primary frozen hashes matched; partial reads explicitly retained.")
 $records=New-Object 'System.Collections.Generic.List[object]'
 $appends=0;$branches=0
 foreach($channel in @('events','immediate_conclusions','proof_steps','counterexamples','failed_paths','branch_states')){
  foreach($line in (Get-Content -LiteralPath (LocalFile ('memory/c018_topology/T009/'+$channel+'.jsonl')))){
   if($line -notmatch 'C104_AUTHOR_C_monopole_004'){continue}
   $entry=$line|ConvertFrom-Json
   if($entry.record.branch_id -ne 'C104_AUTHOR_C_monopole_004'){continue}
   $records.Add($entry)
   if($channel -eq 'branch_states'){$branches++}else{$appends++}
  }
 }
 [IO.File]::WriteAllText((Join-Path $out 'NATIVE_ROLE_RECORDS.json'),(ConvertTo-Json -InputObject @($records.ToArray()) -Depth 40),$utf8)
 $requests=Get-Content -LiteralPath (Join-Path $out 'REQUEST_RECORD.json') -Raw|ConvertFrom-Json
 if(($appends -ne $requests.memory_append)-or($branches -ne $requests.branch_update)){throw "Native counts mismatch $appends/$branches"}
 $log.Add("Native role records confirm $appends append and $branches branch-update calls; no pending owned requests.")
 $jsonFiles=@(Get-ChildItem -LiteralPath $out -File -Filter '*.json')
 foreach($file in $jsonFiles){$null=Get-Content -LiteralPath $file.FullName -Raw|ConvertFrom-Json}
 $receipts=Get-Content -LiteralPath (Join-Path $out 'FINAL_NATIVE_RECEIPTS.json') -Raw|ConvertFrom-Json
 foreach($receipt in $receipts.receipts){if($receipt.result.isError -or $receipt.result.structuredContent.status -ne 'ok'){throw 'Final native request failed.'}}
 foreach($name in @('RESULT.md','PROOF.md','CENTERED_NORM_REPAIR_002.md','WALL_ONLY_HOSTILE_CHECK_003.md','EXPLICIT_COMPARISON_ADDENDUM_004.md','DEPENDENCY_GRAPH.mmd','STATE_DELTA.json','PAUSE.md')){if(-not(Test-Path -LiteralPath (Join-Path $out $name))){throw "Missing $name"}}
 $log.Add("Required proof versions present; $($jsonFiles.Count) JSON files parsed; all final native responses successful.")
 $log.Add('CHECKPOINT; conditional author candidate, not independently accepted. Value/centered-wall claims only; no core-only or normal-R norm claim.')
 [IO.File]::WriteAllLines($stdout,$log,$utf8)
 [IO.File]::WriteAllText($stderr,'',$utf8)
 $checksum=Join-Path $out 'CHECKSUMS.sha256'
 $files=@(Get-ChildItem -LiteralPath $out -File|Where-Object{$_.FullName -ne $checksum}|Sort-Object Name)
 $lines=foreach($file in $files){(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$file.Name}
 [IO.File]::WriteAllLines($checksum,[string[]]$lines,$utf8)
 foreach($line in (Get-Content -LiteralPath $checksum)){if((Get-FileHash -LiteralPath (Join-Path $out $line.Substring(66)) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $line.Substring(0,64)){throw 'Additive checksum readback mismatch.'}}
 $log|Write-Output
 Write-Output "Additive SHA256 readback passed for $($files.Count) files; prior manifest untouched."
}catch{
 $log.Add('ERROR: '+$_.Exception.Message)
 [IO.File]::WriteAllLines($stdout,$log,$utf8)
 [IO.File]::WriteAllText($stderr,($_|Out-String),$utf8)
 throw
}
