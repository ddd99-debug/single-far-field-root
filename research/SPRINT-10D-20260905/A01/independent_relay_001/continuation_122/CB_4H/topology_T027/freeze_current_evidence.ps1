$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$taskRoot = Join-Path $workspace 'results/c018_topology/T027'
$packet = Join-Path $taskRoot 'frozen_user_stop001'
if (Test-Path -LiteralPath $packet) { throw 'Frozen packet already exists; do not overwrite.' }
New-Item -ItemType Directory -Path $packet | Out-Null
New-Item -ItemType Directory -Path (Join-Path $packet 'priors') | Out-Null
New-Item -ItemType Directory -Path (Join-Path $taskRoot 'records/014_PRE_CLOSEOUT_LEDGER_BYTES') | Out-Null
New-Item -ItemType Directory -Path (Join-Path $taskRoot 'mathematical_outputs') | Out-Null
function CopyExact([string]$src,[string]$dst) {
  $resolved = (Resolve-Path -LiteralPath $src).Path
  if (-not $resolved.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace.' }
  $absoluteDst = [IO.Path]::GetFullPath($dst)
  if (-not $absoluteDst.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Destination outside T027.' }
  if (Test-Path -LiteralPath $absoluteDst) { throw "Destination exists: $absoluteDst" }
  Copy-Item -LiteralPath $resolved -Destination $absoluteDst
  $h1=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
  $h2=(Get-FileHash -LiteralPath $absoluteDst -Algorithm SHA256).Hash.ToLowerInvariant()
  if($h1 -ne $h2) {throw 'Copy hash mismatch'}
  [ordered]@{source=$resolved.Substring($workspace.Length+1).Replace('\','/'); destination=$absoluteDst.Substring($taskRoot.Length+1).Replace('\','/'); bytes=(Get-Item -LiteralPath $absoluteDst).Length; sha256=$h1}
}
$bindings = @()
foreach($file in Get-ChildItem -LiteralPath (Join-Path $taskRoot 'candidate001') -File | Sort-Object Name) {
  $bindings += CopyExact $file.FullName (Join-Path $packet $file.Name)
}
$ledgerCopies=@()
foreach($name in @('ROLE_REGISTRY.md','TASK_TO_RESULT.md','ATTACK_BOARD.md','CLAIM_DEPENDENCIES.md')) {
  $ledgerCopies += CopyExact (Join-Path $taskRoot $name) (Join-Path $taskRoot "records/014_PRE_CLOSEOUT_LEDGER_BYTES/$name")
}
$priorSpecs=@(
 @('C074_req1_statement','892ed8eb4c519d5d5a5c2854e19eef37aa74f50a','FULL statement'),
 @('C074_req2_statement','d37d0fc8073f8cb95fac12877d0bbdbd2bb6eba9','FULL statement'),
 @('C075_req1_statement','6557708db96a1c401031710545dca2c5b8777e29','FULL statement'),
 @('C075_req2_statement','7b1978766a279f083bd5edcaea89d39321ae6196','FULL statement'),
 @('C076_statement','88b3182f810ea8396ae6c0a39e3c031e3820e2c8','FULL statement'),
 @('C077_statement','608ff02c69d79642f6cead593192805d0fa158e5','FULL statement'),
 @('C074_req1_proof','5a272497c47cd7ed57573a5d78cc52458bee96f4','PARTIAL: headings/navigation only'),
 @('C074_req2_proof','ddda81bf4410b7bb1d281a8e3f12b3467259021f','PARTIAL file; FULL selected lines1-95'),
 @('C075_req1_proof','a23a663e1d216f60a8adc766cde9b8597959a0d5','PARTIAL file; FULL selected lines49-208, earlier headings/statement'),
 @('C075_req2_proof','faa07874d753bd95eb41a198c0d55322fa62ebbc','PARTIAL file; FULL selected new increment lines1-108'),
 @('C076_proof','00ca9a2ebb04444198323fabf5feddcfedab9b64','PARTIAL file; FULL selected lines1-138'),
 @('C077_proof','a2fc78519d74fbfade696186b20e9b9d1e6a9ed3','PARTIAL file; FULL selected lines1-146 and303-338')
)
$priors=@()
foreach($spec in $priorSpecs) {
  $b=CopyExact (Join-Path $workspace "inputs/c107/corpus_text/$($spec[1]).txt") (Join-Path $packet "priors/$($spec[0]).md")
  $b['object_oid']=$spec[1]; $b['lead_semantic_read_scope']=$spec[2]; $b['role']='NEAREST_PRIOR_COMPARISON_NOT_VERDICT_OR_NEW_PROOF_PREMISE'
  $priors += $b
}
$b=CopyExact (Join-Path $workspace 'inputs/c108/priors/C096/p001_PROOF.md') (Join-Path $packet 'priors/C096_forward_source.md')
$b['lead_semantic_read_scope']='PARTIAL file; FULL selected P1-P4 block lines204-277 including P3 lines238-256'
$b['role']='STANDARD_FORWARD_SOURCE_NAVIGATION; no old result acceptance imported'
$priors += $b
$sourceRecord=[ordered]@{
  frozen_at_utc=[DateTime]::UtcNow.ToString('o')
  stop_record='records/013_USER_STOP_AND_OFFICIAL_RESET.md'
  evidence='AUTHOR_RESEARCH'
  independent_review='INDEPENDENT_REVIEW_NOT_RUN_USER_STOP'
  service='NOT_SUBMITTED'
  original_candidate_bytes_unchanged=$true
  current_candidate_copies=$bindings
  C033_original='inputs/c108/C033/EXPOSED_COMPONENT_COMPLETE.md'
  C033_semantic_read_scope='FULL by lead before stop; not independent validation'
  C033_sha256='afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c'
  historical_comparison_copies=$priors
  warning='Copy/hash is not proof reading, correctness, acceptance or complete-corpus novelty. Post-stop operations only collate already identified dependencies; no new mathematical audit.'
}
$sourceRecord | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $packet 'SOURCE_BINDING.json') -Encoding utf8NoBOM
$ledgerCopies | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $taskRoot 'records/014_PRE_CLOSEOUT_LEDGER_BYTES/BINDING.json') -Encoding utf8NoBOM
$alias=CopyExact (Join-Path $taskRoot 'authors/C2/003_formal_jet_check.log') (Join-Path $taskRoot 'mathematical_outputs/C2_003_formal_jet_check_exact_output.txt')
$alias['scope']='Exact finite BigInt rational Taylor checks only (n=2,4,8), not all-order proof or scattering certificate; original log retained; no replay at closeout.'
$alias | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $taskRoot 'mathematical_outputs/ALIAS_BINDING.json') -Encoding utf8NoBOM
[ordered]@{status='COPIED_AND_HASH_MATCHED'; packet='frozen_user_stop001'; candidate_files=$bindings.Count; prior_files=$priors.Count; mathematical_log_alias=$alias; script_role='metadata preservation only; no mathematical execution'} | ConvertTo-Json -Depth 8

