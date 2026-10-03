$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$authorDir = Join-Path $taskRoot 'results/c018_topology/T011/authors/C'
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne [IO.Path]::GetFullPath($authorDir)) { throw 'Wrong author directory' }
$utc = [DateTime]::UtcNow.ToString('o')
$publicRows = @()
foreach ($ext in @('pdf','txt')) {
    $local = Join-Path $authorDir ('.public_local_only/BM1988.'+$ext)
    $source = Join-Path $taskRoot ('data/c018_topology/T010.refs/.public_local_only/ROOT_BM1988.'+$ext)
    $hash = (Get-FileHash -LiteralPath $local -Algorithm SHA256).Hash.ToLowerInvariant()
    $sourceHash = (Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant()
    $publicRows += [ordered]@{ file=('.public_local_only/BM1988.'+$ext); original_workspace_path=('data/c018_topology/T010.refs/.public_local_only/ROOT_BM1988.'+$ext); bytes=(Get-Item -LiteralPath $local).Length; sha256=$hash; same_as_inherited_source=($hash -eq $sourceHash); packaging='LOCAL_ONLY; exclude full corpus from ordinary handoff archive' }
}
[ordered]@{role='C'; utc=$utc; new_network_downloads=0; inherited_workspace_copies=$publicRows; theorem='Bierstone-Milman 1988 Theorem 0.2, inherited finite-dimensional arc dependency'; independent_new_theorem_import=$false} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $authorDir 'PUBLIC_SOURCE_BINDING.json') -Encoding utf8
$memoryRecords = @()
foreach ($channel in @('events','immediate_conclusions','big_decisions','counterexamples','failed_paths','proof_steps','branch_states')) {
    $memoryPath = Join-Path $taskRoot ('memory/c018_topology/T011/'+$channel+'.jsonl')
    if (Test-Path -LiteralPath $memoryPath) {
        foreach ($line in Get-Content -LiteralPath $memoryPath) {
            if ($line.Trim()) {
                $entry = $line | ConvertFrom-Json
                if ($entry.record.role -eq 'C') { $memoryRecords += $entry }
            }
        }
    }
}
[ordered]@{role='C'; observation_utc=$utc; export_scope='Only role C append-only T011 records; no meta changed'; entries=$memoryRecords} | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath (Join-Path $authorDir 'NATIVE_MEMORY_RECORDS.json') -Encoding utf8
$account = [ordered]@{
    role='C'; observation_utc=$utc; author_status='Active until actual final; lead closes afterwards';
    requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; fork_context=$false; backend='UNKNOWN';
    native_theorem_search=[ordered]@{ issued=1; returned=1; pending=0; arguments_file='SEARCH_REQUEST_001.json'; actual_return_file='SEARCH_RETURN_001.json'; request_file_status_note='Immutable preparation file says not-yet-issued at creation; separate actual return proves subsequent issue and return'; public_query_only=$true; proof_imported=$false };
    web_search=[ordered]@{ issued=1; returned=1; pending=0; arguments_file='WEB_REQUEST_001.json'; actual_return_file='WEB_RETURN_001.json'; request_file_status_note='Immutable preparation file; actual return recorded separately'; public_query_only=$true; proof_imported=$false };
    memory_search=[ordered]@{ issued=1; returned=1; pending=0; problem_id='c018_topology/T011'; query='H C105 actual zero control arc s0 s*/4 protected range normalized section physical response core'; channels=@('immediate_conclusions','failed_paths','branch_states'); limit_per_channel=4; returned_count=0; record='Initial native event and this observational account; raw result remains in tool transcript' };
    memory_append=[ordered]@{ issued=$memoryRecords.Count; returned=$memoryRecords.Count; pending=0; role_filtered_native_entries='NATIVE_MEMORY_RECORDS.json'; exact_final_receipts=@('MEMORY_RECEIPT_FINAL_001.json','MEMORY_RECEIPT_FINAL_002.json','MEMORY_RECEIPT_FINAL_003.json','MEMORY_RECEIPT_FINAL_004.json') };
    memory_init_calls=0; branch_update_calls=0; branch_state_policy='Native append to branch_states used to honor append-only author restriction';
    descendants_started=0; descendants_pending=0; reviewers_started=0; verification_service_issued=0; verification_submission='NOT_SUBMITTED';
    mathematical_numeric_experiments=0; mathematical_symbolic_program_runs=0; floating_scattering_runs=0; scans_optimization_continuation=0; interval_sweeps=0; certificate_replays=0; Lean_runs=0;
    metadata_programs=[ordered]@{ python_prepared_source='inspect_inputs.py'; python_run='No output or report; underlying first Python exit not captured because final Get-Content supplied shell exit0'; python_version_probe='Returned exit1 with no version'; preserved_error='TOOL_ERROR_001.md'; successful_program='inspect_inputs.ps1'; actual_output='INPUT_IDENTITY_002.log'; report='INPUT_IDENTITY_002.json'; entries_checked=75; all_verified=$true };
    other_tool_observations=@('Initial rg inventory named the not-yet-created author C directory and returned a missing-directory message; directory then created inside authorized path.','Initial aggregate displays truncated; full mathematical proof recovered in contiguous bounded slices and task text reread; manifest parsed and verified.','The first closeout metadata script returned exit1 on an unprefixed Boolean false; the exact one-character repair and error are preserved in TOOL_ERROR_002.md. The repaired closeout run returned exit0.','All shell/tool cells used by this role returned synchronously; no running session ID or unreturned tool call is owned.');
    public_full_corpus='Two inherited BM1988 workspace copies, LOCAL_ONLY, separate hash binding; no newly downloaded paper';
    collar_followthrough='Proposed only; no separate request or derivation was issued before lead stop';
    goal_git_github_config_account_database_service_changes=0; owned_pending_requests=0; hidden_global_requests='UNKNOWN';
    no_hidden_request_marked_returned=$true;
    final_message_returned_at_record=$false; context_closed_at_record=$false; closure_owner='Lead after actual final';
    total_clock_reads_note='Read-only UTC observations, not Goal state or execution backend verification';
}
$account | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $authorDir 'REQUEST_ACCOUNTING.json') -Encoding utf8
$checksums = @()
foreach ($file in Get-ChildItem -LiteralPath $authorDir -File -Recurse | Sort-Object FullName) {
    $rel = $file.FullName.Substring($authorDir.Length+1).Replace('\','/')
    if ($rel.StartsWith('.public_local_only/') -or $rel -eq 'CHECKSUMS.sha256') { continue }
    $checksums += ((Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$rel)
}
[IO.File]::WriteAllLines((Join-Path $authorDir 'CHECKSUMS.sha256'),$checksums,[Text.UTF8Encoding]::new($false))
[ordered]@{utc=$utc; role_C_native_append_entries=$memoryRecords.Count; ordinary_files_bound=$checksums.Count; public_full_corpus_files=$publicRows.Count; owned_pending=0; new_H1=$false; context_self_closed=$false} | ConvertTo-Json
