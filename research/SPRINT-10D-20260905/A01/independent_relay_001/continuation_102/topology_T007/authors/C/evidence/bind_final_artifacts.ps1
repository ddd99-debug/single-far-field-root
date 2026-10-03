$ErrorActionPreference = 'Stop'
$authorOutput = 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T007/authors/C'
$resolvedOutput = [IO.Path]::GetFullPath($authorOutput)
$heads = @('STATEMENT.md','PROOF.md','TWOWALL_ORDERING_TEST.md','RESULT.md')
$boundHeads = foreach ($name in $heads) {
  $path = Join-Path $resolvedOutput $name
  [ordered]@{path=$name;bytes=(Get-Item -LiteralPath $path).Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$binding = [ordered]@{
  utc=[DateTime]::UtcNow.ToString('o');role='AUTHOR_C';terminal_verdict='CHECKPOINT';
  evidence_level='AUTHOR_RESEARCH';review='NOT_SUBMITTED';verification='NOT_SUBMITTED';
  heads=$boundHeads;
  previous_result_sha256='58fa401f4d81368dae8ed68b965cfc50f3fb45817143f7752eb674546b453b74';
  result_amendment='Final user steering: added exhausted two-Cauchy-dataset conservation test and scope restriction; separate TWOWALL_ORDERING_TEST.md records nonzero auxiliary seed trace defect.';
  statement_and_proof_unchanged_from_early_binding=$true;
  first_failed_arrow='Outgoing positivity and two complete zero walls imply separate vanishing or strict geometric ordering.';
  first_open_arrow='Additional physical ordering/source-specific obstruction beyond the conserved moments.';
  public_text_and_raw_reads='LOCAL_ONLY.json controls exclusion from any outer-root archive';
  descendants=0;pending_owned_requests=0;backend='UNKNOWN';goal_actions=0;FINAL_READY_written=$false
}
$binding | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $resolvedOutput 'evidence/FINAL_BINDING.json') -Encoding utf8
$files = @(Get-ChildItem -LiteralPath $resolvedOutput -Recurse -File | Where-Object {
  $_.FullName -ne (Join-Path $resolvedOutput 'CHECKSUMS.sha256') -and
  $_.FullName -ne (Join-Path $resolvedOutput 'evidence/CHECKSUM_VERIFICATION.json')
} | Sort-Object FullName)
$records = foreach ($item in $files) {
  if (-not $item.FullName.StartsWith($resolvedOutput + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'File escaped author output' }
  $relative = $item.FullName.Substring($resolvedOutput.Length+1).Replace('\','/')
  [ordered]@{path=$relative;sha256=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$bad = @()
foreach ($row in $records) {
  $actual=(Get-FileHash -LiteralPath (Join-Path $resolvedOutput $row.path) -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($actual -ne $row.sha256) {$bad += $row.path}
}
if ($bad.Count) {throw 'Artifact changed during hash readback'}
$verification = [ordered]@{utc=[DateTime]::UtcNow.ToString('o');files_readback=$records.Count;mismatches=$bad.Count;method='SHA256 compute then independently reread each file';mathematical_verification=$false}
$verifyPath=Join-Path $resolvedOutput 'evidence/CHECKSUM_VERIFICATION.json'
$verification | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $verifyPath -Encoding utf8
$records += [ordered]@{path='evidence/CHECKSUM_VERIFICATION.json';sha256=(Get-FileHash -LiteralPath $verifyPath -Algorithm SHA256).Hash.ToLowerInvariant()}
$lines = @($records | Sort-Object path | ForEach-Object {$_.sha256 + '  ' + $_.path})
$lines | Set-Content -LiteralPath (Join-Path $resolvedOutput 'CHECKSUMS.sha256') -Encoding utf8
"Bound files: $($records.Count); readback mismatches: $($bad.Count)"
$boundHeads | ConvertTo-Json -Depth 5

