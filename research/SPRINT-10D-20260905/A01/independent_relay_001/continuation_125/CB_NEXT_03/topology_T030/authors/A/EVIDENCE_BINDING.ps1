$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$authorRoot = Join-Path $taskWorkspace 'results/c018_topology/T030/authors/A'
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne [IO.Path]::GetFullPath($authorRoot)) { throw 'Run from the authorized generation workspace.' }
$scopePath = Join-Path $authorRoot 'READ_SCOPE_002.json'
if (Test-Path -LiteralPath $scopePath) { throw 'Append-only output already exists; do not overwrite.' }
$bindingTime = [DateTime]::UtcNow.ToString('o')
$readRecords = [Collections.Generic.List[object]]::new()
$initial = Get-Content -Raw -LiteralPath (Join-Path $authorRoot 'INPUT_READ_BINDING_001.json') | ConvertFrom-Json
foreach ($record in $initial) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $taskWorkspace $record.path))
    if (-not $resolved.StartsWith($taskWorkspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read escaped workspace.' }
    $actualHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $resolved).Hash.ToLowerInvariant()
    if ($actualHash -ne $record.sha256) { throw ('Initial full-read bytes changed: ' + $record.path) }
    $readRecords.Add([ordered]@{ path=$record.path; read_status='FULL'; bytes=(Get-Item -LiteralPath $resolved).Length; sha256=$actualHash; hash_matches_initial_binding=$true; evidence='INPUT_READ_BINDING_001.json; necessary alias05 truncation repaired'; role='required_packet_or_baseline'; binding_time_utc=$bindingTime })
}
$fullReads = @(
    @('inputs/continuation_076/phase070/dependencies/C033.md','carrying_complete_proof','afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c'),
    @('results/c018_topology/T030/authors/A/dependencies/C033_COMPLETE_SOURCE.md','byte_exact_carrying_copy_full_reread','afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c'),
    @('inputs/c107/corpus_text/2b0beb34bd05dae4481bd5791b2b28fe9f5b3cd3.txt','C084_R3_STATEMENT_v2','15c035e5eed6c9981aef0d977ac2ccfc61448c3fea51b99e0bfcfcdb63c4202d'),
    @('inputs/c107/corpus_text/4173df8de8edbb183eadc957faa8c5c30aef32c3.txt','C084_R3_PROOF_v2','b6f872f68bcd01a0e5a6ce881bc9a15778786ec68cedd71d7d81b979dfc12667'),
    @('inputs/c107/corpus_text/b3a07c60344912e297b49fa987f471a34bd575cf.txt','C097_E_STATEMENT','5205d0a916297efbedd691ff47263d7cfa5374088e43b6dffaf673fb3233419f'),
    @('inputs/c107/corpus_text/470606ca76b8a16a6e734f92cc86156dea757d00.txt','C097_E_PROOF','1646832cc68b8e1a1f2611b1e042a01c3d402e2b579c2379e5a40a0036370311'),
    @('inputs/c107/corpus_text/5be43f584a38bdfa6849d9447d4a3fdb64c8b926.txt','C088_R2_PROOF','cca6a33e09dafe6bddbe5253c9d8611499cd84d286e34a31ac708bc44fb14083'),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md','local_skill_no_MCP_retry',''),
    @('.agents/skills/construct-counterexamples/SKILL.md','local_skill_no_descendants',''),
    @('.agents/skills/search-math-results/SKILL.md','local_skill_targeted_local_sources_and_generic_background_only',''),
    @('.agents/skills/direct-proving/SKILL.md','local_skill_independent_direct_reconstruction',''),
    @('inputs/c108/C107/CORPUS_INDEX_USAGE.md','index_usage_full_not_corpus_read',''),
    @('results/c018_topology/T030/lead/001_ORIGINAL_WALL_TRACE_TRANSPORT_TEST.md','authorized_current_author_lead',''),
    @('results/c018_topology/T030/lead/002_C084_CONNECTED_PAIR_AND_HIDDEN_CYCLE.md','authorized_current_author_lead',''),
    @('results/c018_topology/T030/lead/004_WHOLE_SOURCE_SEPARATION_TEST.md','authorized_current_author_lead_original_global_s_ambiguity_repaired_in_A009',''),
    @('results/c018_topology/T030/lead/006_GLOBAL_EXTENSION_REPAIR_AND_HIDDEN_PATCH.md','authorized_current_author_lead',''),
    @('results/c018_topology/T030/prompt_lineage/ROOT_STEER_001.md','authorized_root_steer',''),
    @('results/c018_topology/T030/prompt_lineage/ROOT_STEER_002.md','authorized_root_steer',''),
    @('results/c018_topology/T030/authors/B/001_LAWFUL_EXPOSURE_HIDDEN_CONFIGURATION.md','authorized_peer_author_topology_test_only','')
)
foreach ($item in $fullReads) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $taskWorkspace $item[0]))
    if (-not $resolved.StartsWith($taskWorkspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read escaped workspace.' }
    $actualHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $resolved).Hash.ToLowerInvariant()
    if ($item[2] -and $actualHash -ne $item[2]) { throw ('Full-read source binding mismatch: ' + $item[0]) }
    $readRecords.Add([ordered]@{ path=$item[0]; read_status='FULL'; bytes=(Get-Item -LiteralPath $resolved).Length; sha256=$actualHash; role=$item[1]; evidence='Visible full body reads recorded in REQUEST_RECORD.md'; binding_time_utc=$bindingTime; binding_scope='Current closeout bytes; historical binding asserted only where an expected hash is given'; expected_sha256=$item[2] })
}
$limited = @(
    [ordered]@{ path='inputs/c107/CLAIM_INDEX.jsonl'; read_status='PARTIAL'; scope='Targeted C084/C033/C097/C088 navigation; two excessive index displays truncated then narrowed; not a full census or semantic read' },
    [ordered]@{ path='inputs/c107/BLOB_INDEX.jsonl'; read_status='PARTIAL'; scope='Targeted alias/hash provenance only; not full body reading' },
    [ordered]@{ path='inputs/c107/corpus_text/108b97ec614a166f42f315a70afe552e58bfa732.txt'; read_status='PARTIAL'; scope='Wrong continuation_033 keyword preview; unrelated; NOT_USED' },
    [ordered]@{ source_blob='8fc103fb6c8d8dfa0ab44803550f0ce82b436ec5'; read_status='HASH_ONLY'; scope='C084 aggregate SUBMITTED_PROOF index metadata only; body not read' },
    [ordered]@{ source_blob='e0b9a0a76a4fe3141fb94bdaa783395146e1069a'; read_status='HASH_ONLY'; scope='C084 aggregate statement index metadata only; body not read' },
    [ordered]@{ source_blob='8ef590162fde7036b4237ba92ab8bb05310d7bc5'; read_status='HASH_ONLY'; scope='C088 R2 RESULT index metadata only; body not read' },
    [ordered]@{ source='C097 reviewer filenames surfaced by index navigation'; read_status='HASH_ONLY'; scope='Titles/identifiers only; no review body or verdict used' },
    [ordered]@{ path='results/c018_topology/T030/authors/A/LOCAL_ONLY/PUBLIC_SEARCH_001.json'; read_status='PARTIAL'; scope='Actual saved public tool response; search excerpts only, final reread also truncated; no primary proof or mathematical dependency' }
)
$payload = [ordered]@{
    schema='T030-author-read-scope-v2'; binding_time_utc=$bindingTime; role='AUTHOR_A'; not_a_corpus_census=$true;
    required_read_order='Initial packet and all seven exact aliases, repaired alias05, then OBJECT_AND_SCOPE';
    full_reads=$readRecords.ToArray(); limited_reads=$limited;
    explicitly_not_read=@('B002 proof body','GL86 primary article cited inside C097 E','Current nonauthor review reports','Other current B/C proof bodies not named in full_reads');
    evidence_limitation='FULL means complete text displayed/read, not mathematical certification; hashes alone never imply reading or acceptance.'
}
$json = $payload | ConvertTo-Json -Depth 9
$bytes = [Text.UTF8Encoding]::new($false).GetBytes($json + [Environment]::NewLine)
$stream = [IO.File]::Open($scopePath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try { $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
[ordered]@{ output='READ_SCOPE_002.json'; full_reads=$readRecords.Count; limited_reads=$limited.Count; initial_bindings_checked=$initial.Count; selected_proof_source_hashes_checked=7; scope_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $scopePath).Hash.ToLowerInvariant() } | ConvertTo-Json
