$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$authorOutput = [IO.Path]::GetFullPath((Join-Path $taskWorkspace 'results/c018_topology/T023/authors/B'))
$workspacePrefix = $taskWorkspace.TrimEnd('\') + '\'
if (-not $authorOutput.StartsWith($workspacePrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output is outside the workspace' }
$recordPath = Join-Path $authorOutput 'SOURCE_BINDING_001.json'
$logPath = Join-Path $authorOutput 'BINDING_LOG_001.txt'
if ((Test-Path -LiteralPath $recordPath) -or (Test-Path -LiteralPath $logPath)) { throw 'Append-only binding already exists' }
$manifestPath = Join-Path $taskWorkspace 'INPUT_MANIFEST_C118.json'
$manifestObject = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
$readSpecs = @(
    @('data/c018_topology/T023/refs/USER_TASK.md', 'FULL'),
    @('data/c018_topology/T023/refs/USER_AUTHORIZATION.md', 'FULL'),
    @('BOUNDARY_C118.json', 'FULL'),
    @('INPUT_MANIFEST_C118.json', 'Parsed full JSON; targeted entries inspected; initial raw display truncated'),
    @('results/c018_topology/T023/ACTUAL_OBJECT_AND_SPACES.md', 'FULL version001 read before mathematics'),
    @('results/c018_topology/T023/owner_trial_scope_001.md', 'FULL; optional AUTHOR comparison only'),
    @('results/c018_topology/T023/owner_actual_linear_trial_002.md', 'FULL; optional AUTHOR comparison only'),
    @('results/c018_topology/T023/lead/001_REAL_NORMAL_TRIAL.md', 'FULL'),
    @('results/c018_topology/T023/lead/002_PHYSICAL_STEP_DEFECT_AND_SOURCE_COST.md', 'FULL'),
    @('results/c018_topology/T023/lead/003_LINEAR_TRIAL_EXACT_COMPARISON.md', 'FULL'),
    @('results/c018_topology/T023/lead/004_TWO_PRECONDITIONED_TRIALS_COMPARISON.md', 'FULL'),
    @('results/c018_topology/T023/authors/A/001_SCOPE_AND_FIRST_CALCULATION.md', 'FULL; no other current A proof read'),
    @('results/c018_topology/T023/authors/C/001_ACTUAL_TRIAL_AND_FIRST_CALCULATION.md', 'FULL; later C budget filenames only inventoried'),
    @('inputs/c118/C117/RESULT.md', 'FULL; no verdict inheritance'),
    @('inputs/c118/C117/ROOT_MATHEMATICAL_ADJUDICATION.md', 'FULL; no verdict inheritance'),
    @('inputs/c118/C117/RESUME.md', 'FULL; operational report only, no live external verification'),
    @('inputs/c118/C117/topology_T022/ACTUAL_FAMILY_AND_SOURCE.md', 'FULL'),
    @('inputs/c118/C117/topology_T022/NATURAL_CONTROL_DRIFT.md', 'FULL'),
    @('inputs/c118/C117/topology_T022/lead/001_ENDPOINT_COMPARISON_TEST.md', 'FULL; reread after a combined-output truncation'),
    @('inputs/c118/C117/topology_T022/lead/002_COMPLETE_NORM_AND_TRANSPORT_TEST.md', 'FULL; reread after a combined-output truncation'),
    @('inputs/c118/C117/topology_T022/lead/003_DOMAIN_COMPARISON_AND_CURRENT_SELECTION.md', 'FULL; reread after a combined-output truncation'),
    @('inputs/c118/C117/topology_T022/lead/004_NATURAL_NORMALIZED_GEOMETRY_TEST.md', 'FULL; reread after a combined-output truncation'),
    @('inputs/c118/C117/topology_T022/lead/005_ACTUAL_ANCHOR_DUAL_SUBSTITUTION.md', 'FULL; reread after a combined-output truncation'),
    @('inputs/c118/C117/topology_T022/lead/007_SPHERICAL_FORWARD_CONSTANTS.md', 'FULL; scalar guard not a carrying premise'),
    @('inputs/c118/C117/topology_T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md', 'FULL'),
    @('inputs/c118/C117/topology_T022/authors/A/010_ANCHOR_PAIRING_DOUBLE_COMMUTATOR_AND_DEFECT.md', 'FULL'),
    @('inputs/c118/C117/topology_T022/authors/B/007_ACTUAL_ANCHOR_COMMUTATOR_AND_FEEDBACK_TEST.md', 'FULL before finite-control comparison'),
    @('inputs/c117/C116/topology_T021/review_packet001/A002_COMPLETE_RESPONSE.md', 'FULL'),
    @('inputs/c117/C116/topology_T021/review_packet001/C095_infinite_inverse.tex', 'FULL'),
    @('inputs/c117/C116/topology_T021/review_packet001/C095_central.tex', 'FULL'),
    @('inputs/c117/C116/topology_T021/review_packet001/C095_analytic_foundations.tex', 'PARTIAL: complete radial/Sobolev preliminary proof lines1-75; complete variational through complex-Q proofs lines291-1060; complete local-input/iteration proofs lines1062-1201. CFIE/source-continuation/trial and later fixed-first-field portions not used or claimed read'),
    @('inputs/c117/C116/topology_T021/review_packet001/C095_certificate.tex', 'FULL certificate specification; not replayed'),
    @('inputs/c112/C111/topology_T016/packet001/dependencies/C095_CERT.json', 'FULL raw old output; not replayed'),
    @('inputs/c117/C116/topology_T021/review_packet001/C105_PROOF.md', 'PARTIAL: full PartIII sections1-7, PartIV sections1-3, PartV physical recovery, PartVII full current core/constant/center; initial definitions, other parts and embedded complete corpus not claimed read. U14-U16 reread separately after combined truncation'),
    @('inputs/c117/C116/topology_T021/review_packet001/C110_CENTER_REPAIR.md', 'FULL; reread separately after combined-output truncation'),
    @('inputs/c117/C116/topology_T021/review_packet001/C111_STATEMENT.md', 'FULL'),
    @('inputs/c117/C116/topology_T021/review_packet001/C111_PROOF.md', 'FULL in sequential chunks after initial combined-output truncation; executable source and raw C111 output not rerun or fully inspected'),
    @('inputs/c117/C116/topology_T021/review_packet001/C112_OFF_ZERO_PDE.md', 'FULL'),
    @('inputs/c108/C107/CORPUS_INDEX_USAGE.md', 'FULL index policy; no index rebuild'),
    @('inputs/c108/C107/REUSE_AND_CORRECTIONS.md', 'PARTIAL: targeted inverse/high/tail/flux matches and complete A-uniform-inverse entry; no corpus-wide novelty audit'),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md', 'FULL local skill; persistence adapted to current no-retry authorization'),
    @('.agents/skills/construct-counterexamples/SKILL.md', 'FULL local skill; physical structural-smallness countertest only')
)
$bindingRecords = foreach ($spec in $readSpecs) {
    $relative = $spec[0]
    $resolved = [IO.Path]::GetFullPath((Join-Path $taskWorkspace $relative))
    if (-not $resolved.StartsWith($workspacePrefix, [StringComparison]::OrdinalIgnoreCase)) { throw "Read path outside workspace: $relative" }
    $item = Get-Item -LiteralPath $resolved
    $digest = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
    $match = @($manifestObject.entries | Where-Object { $_.staged_path -eq $relative })
    $frozen = if ($match.Count -gt 0) { $match[0] } else { $null }
    $status = if ($null -eq $frozen) { 'CURRENT_LOCAL_HASH_ONLY' } elseif ($digest -eq $frozen.sha256 -and $item.Length -eq $frozen.bytes) { 'MANIFEST_EXACT' } else { 'MISMATCH' }
    [ordered]@{ path=$relative; read_scope=$spec[1]; bytes=$item.Length; sha256=$digest; binding_status=$status; source_commit=$frozen.source_commit; source_repo_path=$frozen.source_repo_path; manifest_sha256=$frozen.sha256; acceptance_inherited=$false }
}
$mismatches = @($bindingRecords | Where-Object { $_.binding_status -eq 'MISMATCH' }).Count
$record = [ordered]@{
    schema='c118-author-B-targeted-read-binding-v1'
    observed_utc=[DateTime]::UtcNow.ToString('o')
    baseline='dd1c01d1ab9afba4d86927998f8b404a08c9c816'
    author='B'; requested_model='gpt-6-astra'; requested_effort='ultra'; backend='UNKNOWN'
    workspace=$taskWorkspace; output_directory=$authorOutput
    manifest_entries_parsed=$manifestObject.entries.Count
    records_count=@($bindingRecords).Count; mismatches=$mismatches
    records=@($bindingRecords)
    scope_note='Hashes bind bytes at this observation; current author files are not claimed frozen historical inputs. Byte matching is not mathematical verification. No private transcript or hidden instruction was exported.'
}
$json = $record | ConvertTo-Json -Depth 7
[IO.File]::WriteAllText($recordPath, $json + [Environment]::NewLine, [Text.UTF8Encoding]::new($false))
$log = "UTC: $($record.observed_utc)`nManifest entries parsed: $($record.manifest_entries_parsed)`nRead records: $($record.records_count)`nMismatches: $mismatches`nNo mathematical computation or certificate replay performed.`n"
[IO.File]::WriteAllText($logPath, $log, [Text.UTF8Encoding]::new($false))
Write-Output $log
if ($mismatches -ne 0) { exit 2 }
