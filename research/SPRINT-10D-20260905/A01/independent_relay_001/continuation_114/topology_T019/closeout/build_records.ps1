$ErrorActionPreference='Stop'
$stageRoot=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$workspaceRoot=(Get-Location).Path
if(-not (Test-Path -LiteralPath (Join-Path $workspaceRoot 'BOUNDARY_C114.json'))) { throw 'Run from the existing generation workspace' }
function WriteNew([string]$relative,[string]$text) {
  $path=Join-Path $stageRoot $relative
  if(Test-Path -LiteralPath $path) { throw "Refusing to overwrite $relative" }
  [IO.Directory]::CreateDirectory((Split-Path -Parent $path)) | Out-Null
  [IO.File]::WriteAllText($path,$text,[Text.UTF8Encoding]::new($false))
}
function Hash([string]$path) { (Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLowerInvariant() }
$snapshots=@()
foreach($name in @('RESULT.md','RESUME.md','EVIDENCE_STATUS.md','PAUSE_HANDOFF.md','FINAL_SCOPE_ADDENDUM.md')) {
  $src=Join-Path $stageRoot $name
  $rel='history/pre_limited_review_001/'+$name
  $dst=Join-Path $stageRoot $rel
  [IO.Directory]::CreateDirectory((Split-Path -Parent $dst)) | Out-Null
  if(Test-Path -LiteralPath $dst) { throw "Snapshot already exists: $rel" }
  [IO.File]::Copy($src,$dst,$false)
  $snapshots+=@{source=$name;snapshot=$rel;sha256=(Hash $src);copy_sha256=(Hash $dst);scope='Pre-review-selection draft preserved byte-exact; later explicit root instruction selected two limited audits'}
}
WriteNew 'history/pre_limited_review_001/BINDING.json' ($snapshots | ConvertTo-Json -Depth 8)
$aliases=@()
foreach($pair in @(
  @('authors/A/exact_arithmetic.ps1','A_exact_arithmetic_source.txt'),
  @('authors/A/exact_arithmetic.log','A_exact_arithmetic_output.txt'),
  @('authors/B/check_paired_determinant.ps1','B_paired_determinant_source.txt'),
  @('authors/B/check_paired_determinant.stdout.json','B_paired_determinant_output.txt'),
  @('authors/B/check_plane_scattering.ps1','B_plane_scattering_source.txt'),
  @('authors/B/check_plane_scattering.stdout.json','B_plane_scattering_output.txt'),
  @('authors/C/exact_flux_check.ps1','C_exact_flux_source.txt'),
  @('authors/C/exact_flux_check.stdout.json','C_exact_flux_output.txt'),
  @('authors/A/BINDING_BUILD_002.log','A_binding_repair_log.txt')
)) {
  $src=Join-Path $stageRoot $pair[0];$relative='computation_aliases/'+$pair[1];$dst=Join-Path $stageRoot $relative
  [IO.Directory]::CreateDirectory((Split-Path -Parent $dst)) | Out-Null
  if(Test-Path -LiteralPath $dst) { throw "Alias already exists: $relative" }
  [IO.File]::Copy($src,$dst,$false)
  $aliases+=@{source=$pair[0];alias=$relative;source_sha256=(Hash $src);alias_sha256=(Hash $dst);bytes=(Get-Item -LiteralPath $src).Length;scope=($(if($pair[0] -like '*BINDING_BUILD*'){'Metadata repair log only'}else{'Tiny exact algebra only; no actual physical-field coefficient evaluation'}))}
}
WriteNew 'computation_aliases/MANIFEST.json' ($aliases | ConvertTo-Json -Depth 8)
$manifest=Get-Content -Raw -LiteralPath (Join-Path $workspaceRoot 'INPUT_MANIFEST_C114.json') | ConvertFrom-Json
$inputRows=@()
foreach($e in $manifest.entries) {
  $p=Join-Path $workspaceRoot $e.staged_path
  $exists=Test-Path -LiteralPath $p
  $actual=if($exists){Hash $p}else{$null}
  $inputRows+=@{path=$e.staged_path;expected=$e.sha256;actual=$actual;match=($exists -and $actual -eq $e.sha256)}
}
$bad=@($inputRows | Where-Object { -not $_.match })
WriteNew 'closeout/INPUT_READBACK.json' (@{captured_utc=[DateTime]::UtcNow.ToString('o');count=$inputRows.Count;failures=$bad;rows=$inputRows;scope='Byte identity only, not semantic proof audit'} | ConvertTo-Json -Depth 8)
if($bad.Count) { throw 'Frozen input mismatch' }
$promptFiles=Get-ChildItem -LiteralPath (Join-Path $stageRoot 'prompt_lineage') -File | Sort-Object Name
$pRows=@()
foreach($f in $promptFiles) {
  $kind='receipt_or_binding'
  $status='PRESERVED'
  if($f.Name -match '^00[234]_author_.payload'){$kind='pre_dispatch_draft';$status='UNCALLED'}
  elseif($f.Name -match '^006_actual_.*payload|^0(09|12|15)_.*payload|^02[34]_reviewer_.*payload'){$kind='actual_tool_payload';$status='CALLED_RECEIPT_LINKED'}
  elseif($f.Name -like '000_*'){$kind='staged_authentic_user_visible_original';$status='STAGED_BYTES_NOT_INDEPENDENT_TRANSPORT_CAPTURE'}
  elseif($f.Name -like '020_*'){$kind='semantic_compaction_record';$status='ORIGINAL_STEERING005_BYTES_MISSING_NOT_RECONSTRUCTED'}
  elseif($f.Name -match 'received|steering.txt|reviewer_.*txt|author_.txt'){$kind='user_visible_message_text';$status='VISIBLE_TEXT_CAPTURE_NOT_RAW_TRANSPORT'}
  $pRows+=@{path='prompt_lineage/'+$f.Name;sha256=(Hash $f.FullName);bytes=$f.Length;kind=$kind;status=$status}
}
$dispatchChecks=@()
foreach($pair in @(@('006_actual_A.payload.json','002_author_A.txt'),@('006_actual_B.payload.json','003_author_B.txt'),@('006_actual_C.payload.json','004_author_C.txt'),@('009_author_C_steering.payload.json','009_author_C_steering.txt'),@('012_author_B_steering.payload.json','012_author_B_steering.txt'),@('015_author_A_steering.payload.json','015_author_A_steering.txt'),@('023_reviewer_R1.payload.json','023_reviewer_R1.txt'),@('024_reviewer_R2.payload.json','024_reviewer_R2.txt'))) {
  $payload=Get-Content -Raw -LiteralPath (Join-Path $stageRoot ('prompt_lineage/'+$pair[0])) | ConvertFrom-Json
  $txt=[IO.File]::ReadAllText((Join-Path $stageRoot ('prompt_lineage/'+$pair[1])))
  $dispatchChecks+=@{payload=$pair[0];prompt=$pair[1];exact_message_equal=($payload.message -ceq $txt)}
}
if(@($dispatchChecks | Where-Object { -not $_.exact_message_equal }).Count){throw 'Prompt/payload mismatch'}
WriteNew 'prompt_lineage/manifest.json' (@{schema='C114-prompt-lineage-v1';captured_utc=[DateTime]::UtcNow.ToString('o');files=$pRows;message_checks=$dispatchChecks;actual_author_receipts='008_actual_dispatch_returns.json';actual_review_receipts='026_actual_review_dispatch_returns.json';missing=@('PROMPT_ARCHIVING_PROTOCOL.md','independently available original steering005 message bytes');excludes='Hidden system/developer instructions, private reasoning, credentials and raw private runtime streams';limitations='Staged originals and captured visible text are not represented as raw desktop transport bytes; semantic context is never an original';followup_closures='Later close returns and any repair prompts retain their own immutable files and stage checksums'} | ConvertTo-Json -Depth 12)
[ordered]@{status='RECORDED';frozen_inputs=$inputRows.Count;input_failures=$bad.Count;math_aliases=$aliases.Count;prompt_files=$pRows.Count;prompt_message_checks=$dispatchChecks.Count;all_prompt_messages_match=$true;snapshots=$snapshots.Count;executed_mathematical_scripts=0;scope='Hashing/copying/document metadata only; no math script replay'} | ConvertTo-Json
