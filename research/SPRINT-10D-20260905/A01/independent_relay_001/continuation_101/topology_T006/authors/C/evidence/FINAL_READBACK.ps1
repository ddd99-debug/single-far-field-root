$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$own=Split-Path -Parent $PSScriptRoot
$prefix=$own+[IO.Path]::DirectorySeparatorChar
$utf8=[Text.UTF8Encoding]::new($false)
$readHashes=Get-Content -Raw -LiteralPath (Join-Path $own 'evidence/READ_HASHES.json') | ConvertFrom-Json
$sourceChecks=@(foreach($entry in $readHashes.entries) {
  $resolved=[IO.Path]::GetFullPath((Join-Path $workspace $entry.path))
  if(-not $resolved.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Read path outside workspace' }
  $actual=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
  [ordered]@{path=$entry.path;read_sha256=$entry.sha256;current_sha256=$actual;unchanged=($entry.sha256 -ceq $actual)}
})
$binding=Get-Content -Raw -LiteralPath (Join-Path $own 'evidence/CANDIDATE_O_BINDING_final.json') | ConvertFrom-Json
$preserved=@(foreach($prop in $binding.preserved_files.PSObject.Properties) {
  $actual=(Get-FileHash -LiteralPath (Join-Path $own $prop.Name)).Hash.ToLowerInvariant()
  if($actual -cne $prop.Value) { throw "Preserved artifact changed: $($prop.Name)" }
  $prop.Name
})
$jsonCount=0
foreach($file in (Get-ChildItem -LiteralPath $own -Recurse -File -Filter '*.json')) {
  if($file.FullName.StartsWith((Join-Path $own 'downloads')+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { continue }
  $null=Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json
  $jsonCount++
}
$report=[ordered]@{
 observed_utc=[DateTime]::UtcNow.ToString('o');
 source_read_hashes_checked=$sourceChecks.Count;
 source_hash_changes=@($sourceChecks | Where-Object { -not $_.unchanged });
 preserved_artifacts_checked=$preserved;
 selected_statement_sha256=(Get-FileHash -LiteralPath (Join-Path $own 'CANDIDATE_O_STATEMENT_final.md')).Hash.ToLowerInvariant();
 selected_proof_sha256=(Get-FileHash -LiteralPath (Join-Path $own 'CANDIDATE_O_PROOF_final.md')).Hash.ToLowerInvariant();
 first_binding_unchanged=((Get-FileHash -LiteralPath (Join-Path $own 'evidence/CANDIDATE_O_BINDING.json')).Hash.ToLowerInvariant() -ceq $binding.preserved_first_binding_sha256);
 json_files_parsed=$jsonCount;
 mathematical_verification='NOT_SUBMITTED; these are artifact/byte checks only';
 pending_owned_requests=0;
 source_details=$sourceChecks
}
if(-not $report.first_binding_unchanged) { throw 'First bound metadata changed' }
if($report.selected_proof_sha256 -cne $binding.proof_sha256 -or $report.selected_statement_sha256 -cne $binding.statement_sha256) { throw 'Final proof/statement binding mismatch' }
[IO.File]::WriteAllText((Join-Path $own 'evidence/FINAL_READBACK.json'),($report | ConvertTo-Json -Depth 7)+"`n",$utf8)
$lines=@(foreach($file in (Get-ChildItem -LiteralPath $own -Recurse -File | Sort-Object FullName)) {
  if(-not $file.FullName.StartsWith($prefix,[StringComparison]::OrdinalIgnoreCase)) { throw 'Output outside author directory' }
  $relative=$file.FullName.Substring($prefix.Length).Replace('\','/')
  if($relative.StartsWith('downloads/') -or $relative -ceq 'CHECKSUMS.sha256') { continue }
  ((Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant())+'  '+$relative
})
[IO.File]::WriteAllText((Join-Path $own 'CHECKSUMS.sha256'),($lines -join "`n")+"`n",$utf8)
$verified=0
foreach($line in [IO.File]::ReadAllLines((Join-Path $own 'CHECKSUMS.sha256'))) {
  $want=$line.Substring(0,64)
  $name=$line.Substring(66)
  $have=(Get-FileHash -LiteralPath (Join-Path $own $name)).Hash.ToLowerInvariant()
  if($want -cne $have) { throw "Checksum mismatch: $name" }
  $verified++
}
[ordered]@{
 source_read_hashes_checked=$sourceChecks.Count;
 source_hash_changes=$report.source_hash_changes.Count;
 preserved_originals_unchanged=$true;
 selected_proof_sha256=$report.selected_proof_sha256;
 checksum_entries_verified=$verified;
 checksum_manifest_sha256=(Get-FileHash -LiteralPath (Join-Path $own 'CHECKSUMS.sha256')).Hash.ToLowerInvariant();
 mathematical_verification='NOT_SUBMITTED'; pending_owned_requests=0
} | ConvertTo-Json
