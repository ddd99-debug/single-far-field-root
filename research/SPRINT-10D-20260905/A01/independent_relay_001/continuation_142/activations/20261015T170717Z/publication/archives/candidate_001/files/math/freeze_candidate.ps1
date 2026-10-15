$ErrorActionPreference = 'Stop'
$workspace = (Resolve-Path -LiteralPath '.').Path
$outputDir = Join-Path $workspace 'results/c142'
$archiveDir = Join-Path $outputDir 'frozen/candidate_001'
$enc = New-Object Text.UTF8Encoding $false
if ([DateTimeOffset]::UtcNow -ge [DateTimeOffset]::Parse('2026-10-16T03:07:17.8305450+00:00')) { throw 'Original hard end has passed; no new freeze is authorized by this script.' }
if (Test-Path -LiteralPath $archiveDir) { throw 'Frozen candidate_001 already exists; refusing to overwrite frozen bytes.' }
if (Test-Path -LiteralPath (Join-Path $outputDir 'REVIEW_READY.json')) { throw 'Review-ready binding already exists; refusing to replace it.' }
if (Test-Path -LiteralPath (Join-Path $outputDir 'blueprint_verified.md')) { throw 'Unexpected verified blueprint: this author has no independent acceptance.' }
$sourceReport = Get-Content -LiteralPath (Join-Path $outputDir 'SOURCE_CHECK.json') -Raw | ConvertFrom-Json
if (-not $sourceReport.all_declared_sources_match -or -not $sourceReport.original_task_checksums_match) { throw 'Declared source identity checks have not passed.' }
$allSourceRecords = @($sourceReport.sources) + @($sourceReport.inputs)
foreach ($record in $allSourceRecords) {
    $p = (Resolve-Path -LiteralPath (Join-Path $workspace $record.local_path)).Path
    if (-not $p.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source path escaped workspace.' }
    if ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() -ne $record.sha256) { throw ('Source changed since measurement: ' + $record.local_path) }
}
$problem = [IO.File]::ReadAllText((Join-Path $workspace 'data/c142.md'))
$proofPath = Join-Path $outputDir 'PROOF.md'
$proof = [IO.File]::ReadAllText($proofPath)
$statement = [IO.File]::ReadAllText((Join-Path $outputDir 'STATEMENT.md'))
$proofHash = (Get-FileHash -LiteralPath $proofPath -Algorithm SHA256).Hash.ToLowerInvariant()
$sameBlueprint = $proofHash -eq (Get-FileHash -LiteralPath (Join-Path $outputDir 'blueprint.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if (-not ($proof.Contains($problem) -and $statement.Contains($problem) -and $sameBlueprint)) { throw 'Complete input or blueprint byte identity check failed.' }
$textLog = 'Original complete input retained in STATEMENT: True; retained in final theorem: True; blueprint byte identity: True'
[IO.File]::WriteAllText((Join-Path $outputDir 'text_contract_check.log'), $textLog + [Environment]::NewLine, $enc)
$artifactNames = @(
 'STATEMENT.md','PROOF.md','blueprint.md','DEPENDENCIES.md',
 'DOMAIN_AND_VISIBLE_WALL.md','RESULT.md','STATE_DELTA.json',
 'DEPENDENCY_GRAPH.mmd','SCOPE_DELTA.md','SOURCE_COUNTERCHECKS.md',
 'AUTHOR_SELF_AUDIT.md','TOOL_AND_RUN_RECORD.md','SOURCE_CHECK.json',
 'check_sources.ps1','source_check.log','finalize_text.ps1',
 'text_contract_check.log','freeze_candidate.ps1',
 'failures/DISK_DELETION_SHORTCUT.md','OBJECT_INDEX.md'
)
$indexLines = @(
 '# C142 candidate_001 object index',
 '',
 'Complete author candidate for coordinator-owned native independent review.',
 'Independent acceptance: false. Terminal handoff verdict: CHECKPOINT.',
 'PROOF.md is the one main manuscript; blueprint.md is its byte-identical copy.',
 '',
 'The snapshot root is results/c142/frozen/candidate_001. REVIEW_READY.json',
 'binds each artifact, all 32 declared historical sources and all current inputs.',
 'CHECKSUMS.sha256 is relative to this snapshot root. No GitHub write was made.',
 '',
 '| Artifact | Purpose |',
 '|---|---|'
)
foreach ($name in $artifactNames) { $indexLines += '| ' + $name + ' | Frozen review artifact; exact hash in REVIEW_READY.json |' }
$indexLines += @('', 'All exact local/remote historical source mappings are in SOURCE_CHECK.json and', 'data/c142.refs/SOURCE_BINDINGS.json. Complete used statements and precise scopes', 'are in DEPENDENCIES.md. The coordinator should provide the full carrying source', 'bytes, not historical verdict labels alone, to the independent native reviewer.', '', 'Preserved working drafts remain in results/c142/drafts; append-only author', 'memory remains in memory/c142. Neither changes the frozen proof. No verified', 'blueprint exists. This ready handoff does not end C142 or unlock its extension.')
[IO.File]::WriteAllText((Join-Path $outputDir 'OBJECT_INDEX.md'), ($indexLines -join [Environment]::NewLine) + [Environment]::NewLine, $enc)
[IO.Directory]::CreateDirectory($archiveDir) | Out-Null
$files = foreach ($name in $artifactNames) {
    $sourcePath = Join-Path $outputDir $name
    $targetPath = Join-Path $archiveDir $name
    [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($targetPath)) | Out-Null
    [IO.File]::Copy($sourcePath, $targetPath, $false)
    $sourceHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    $targetHash = (Get-FileHash -LiteralPath $targetPath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($sourceHash -ne $targetHash) { throw ('Frozen copy mismatch: ' + $name) }
    [pscustomobject]@{name=$name;working_path='results/c142/'+$name;frozen_path='results/c142/frozen/candidate_001/'+$name;bytes=(Get-Item -LiteralPath $targetPath).Length;sha256=$targetHash}
}
$checksumText = (@($files | ForEach-Object { $_.sha256 + '  ' + $_.name }) -join [Environment]::NewLine) + [Environment]::NewLine
[IO.File]::WriteAllText((Join-Path $archiveDir 'CHECKSUMS.sha256'), $checksumText, $enc)
[IO.File]::WriteAllText((Join-Path $outputDir 'CHECKSUMS.sha256'), $checksumText, $enc)
$checksumHash = (Get-FileHash -LiteralPath (Join-Path $archiveDir 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant()
$scope = 'For every real k>0, real unit original d, center c, orthonormal principal frame and positive a1>=a2>=a3>0, equality of the complete complex far fields for the SAME coefficient-one exp(ik d.x) between E and any nonempty bounded path-connected open material D with compact embedded one-sided C-infinity connected complete boundary and connected own exterior implies D=E. No nesting, focal inclusion, competitor symmetry/analyticity, convexity, star shape, smallness, handle restriction, spectral simplicity or direction exception is added. General two-nonellipsoid CB remains outside this theorem.'
$runInputNames = @('AGENTS.md','.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/search-math-results/SKILL.md')
$runInputs = foreach ($name in $runInputNames) { $p=Join-Path $workspace $name; [pscustomobject]@{local_path=$name;bytes=(Get-Item -LiteralPath $p).Length;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()} }
$manifest = [ordered]@{
 activation_id='C142_20261015T170717Z'
 problem_id='c142'
 RH_MODE='RETHLAS_ONLY'
 HISTORY_VISIBILITY='V2_FULL_HISTORY'
 frozen_at_utc=[DateTime]::UtcNow.ToString('o')
 original_T0_utc='2026-10-15T17:07:17.8305450+00:00'
 original_closeout_utc='2026-10-16T02:37:17.8305450+00:00'
 original_hard_stop_utc='2026-10-16T03:07:17.8305450+00:00'
 full_target=$true
 theorem='T_ell'
 scope=$scope
 ready_for_coordinator_owned_native_review=$true
 independent_acceptance=$false
 author_identifies_mathematical_gap=$false
 terminal_handoff_verdict='CHECKPOINT'
 first_open_arrow='exact frozen full T_ell proof and carrying sources -> coordinator-owned independent native review with actual response bound to these bytes'
 requested_model='gpt-6-astra'
 requested_reasoning_effort='ultra'
 requested_service_tier='priority'
 no_fallback=$true
 backend_attestation=$false
 native_verifier_timeout_seconds=3600
 author_review_requests_sent=0
 author_roles_spawned=0
 author_horizon_requests_sent=0
 author_github_writes=0
 run_ended=$false
 extension_started=$false
 extension_gate='LOCKED until full frozen T_ell has actual independent correct with no critical gaps and at least 7200 seconds remain to original closeout'
 proof_sha256=$proofHash
 proof_bytes=(Get-Item -LiteralPath $proofPath).Length
 original_complete_statement_retained=$true
 blueprint_is_identical_delivery_copy=$true
 files=@($files)
 checksum_file=[pscustomobject]@{path='results/c142/frozen/candidate_001/CHECKSUMS.sha256';sha256=$checksumHash}
 exact_sources=@($sourceReport.sources)
 exact_task_and_author_note_inputs=@($sourceReport.inputs)
 exact_run_inputs=@($runInputs)
 source_identity_scope='local bytes match staged immutable declarations; no fresh remote GitHub authentication claimed'
 review_requirements=@('Read full target and all carrying source bytes','Independently reconstruct full coordinate identity, joint spectrum and all degree/multiplicity estimates','Check both actual Green layers, source norms and analytic distance branch on the common disk','Check actual-field identity, outgoing monodromy and all fixed derivative tails','Check both retained phases and full sharp before same-line restriction','Check accessible-wall containment before positive-distance connected-boundary closure','Check alpha=0 directly, exact prolate scope and complete sphere interface','Return actual bound native response; no promotion from author self-audit or old correct labels')
}
$manifestText = ($manifest | ConvertTo-Json -Depth 14) + [Environment]::NewLine
[IO.File]::WriteAllText((Join-Path $archiveDir 'REVIEW_READY.json'), $manifestText, $enc)
[IO.File]::WriteAllText((Join-Path $outputDir 'REVIEW_READY.json'), $manifestText, $enc)
$manifestHash = (Get-FileHash -LiteralPath (Join-Path $outputDir 'REVIEW_READY.json') -Algorithm SHA256).Hash.ToLowerInvariant()
$audit = [ordered]@{checked_at_utc=[DateTime]::UtcNow.ToString('o');artifact_count=@($files).Count;copies_byte_identical=$true;source_bindings_rechecked=$true;proof_sha256=$proofHash;review_ready_sha256=$manifestHash;independent_acceptance=$false}
[IO.File]::WriteAllText((Join-Path $outputDir 'FREEZE_CHECK.json'), ($audit | ConvertTo-Json -Depth 4) + [Environment]::NewLine, $enc)
'Frozen candidate_001: ' + @($files).Count + ' artifacts; proof SHA-256 ' + $proofHash
'REVIEW_READY SHA-256 ' + $manifestHash
