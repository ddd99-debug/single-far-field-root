$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outDir = Join-Path $workspace 'results/c140'
$readyPath = Join-Path $outDir 'REVIEW_READY.json'
if (Test-Path -LiteralPath $readyPath) { throw 'A frozen REVIEW_READY already exists; do not overwrite it.' }
$utf8 = [System.Text.UTF8Encoding]::new($false)
$lf = [string][char]10
function Write-Utf8([string]$path, [string]$body) {
    $absolute = [System.IO.Path]::GetFullPath($path)
    if (-not $absolute.StartsWith($outDir + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw 'Output path escaped results/c140.'
    }
    [System.IO.File]::WriteAllText($absolute, $body, $utf8)
}
function Sha256([string]$path) {
    return (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
}
function Git-Blob([byte[]]$bytes) {
    $prefix = [System.Text.Encoding]::ASCII.GetBytes('blob ' + $bytes.Length + [char]0)
    $hash = [System.Security.Cryptography.SHA1]::Create().ComputeHash([byte[]]($prefix + $bytes))
    return ([System.BitConverter]::ToString($hash)).Replace('-','').ToLowerInvariant()
}
$binding = Get-Content -LiteralPath 'data/c140.refs/SOURCE_BINDINGS.json' -Raw | ConvertFrom-Json
$sourceRows = @()
foreach ($s in $binding.sources) {
    $relative = 'data/c140.refs/' + $s.local_name
    $bytes = [System.IO.File]::ReadAllBytes((Join-Path $workspace $relative))
    $sha = Sha256 $relative
    $blob = Git-Blob $bytes
    if ($sha -ne $s.sha256 -or $bytes.Length -ne $s.bytes -or $blob -ne $s.git_blob_sha1) {
        throw ('Source binding mismatch: ' + $relative)
    }
    $sourceRows += [ordered]@{
        local_path=$relative; commit=$s.ref; repository_path=$s.path;
        bytes=$bytes.Length; sha256=$sha; git_blob_sha1=$blob;
        matches_declared_binding=$true
    }
}
$inputBinding = Get-Content -LiteralPath 'data/c140.refs/INPUT_BINDING.json' -Raw | ConvertFrom-Json
foreach ($s in $inputBinding.files) {
    if ($s.file -eq 'TASK.md') { $relative='data/c140.md' }
    else { $relative='data/c140.refs/'+$s.file }
    $bytes=[System.IO.File]::ReadAllBytes((Join-Path $workspace $relative))
    $sha=Sha256 $relative
    $blob=Git-Blob $bytes
    if ($sha -ne $s.sha256 -or $bytes.Length -ne $s.bytes -or $blob -ne $s.git_blob_sha1) {
        throw ('Input binding mismatch: '+$relative)
    }
    $sourceRows += [ordered]@{
        local_path=$relative; commit=$s.ref; repository_path=$s.path;
        bytes=$bytes.Length; sha256=$sha; git_blob_sha1=$blob;
        matches_declared_binding=$true; evidence_role='input or unaccepted proposal'
    }
}
$proposalRows=@()
foreach($name in @('COORDINATOR_P1_ESTIMATE_001.md','COORDINATOR_COMPACT_END_LEMMA_001.md','COORDINATOR_WRONSKIAN_DENOMINATOR_001.md')) {
    $relative='data/c140.refs/'+$name
    $proposalRows += [ordered]@{
        local_path=$relative; bytes=(Get-Item -LiteralPath $relative).Length;
        sha256=(Sha256 $relative); accepted_premise=$false;
        evidence_role='unaccepted coordinator derivation read and assessed'
    }
}
$request = Get-Content -LiteralPath 'data/c140.refs/C048_req1.json' -Raw | ConvertFrom-Json
$response = Get-Content -LiteralPath 'data/c140.refs/C048_resp1_body.json' -Raw | ConvertFrom-Json
$statementText=[System.IO.File]::ReadAllText((Join-Path $workspace 'data/c140.refs/C048_S.md'))
$proofText=[System.IO.File]::ReadAllText((Join-Path $workspace 'data/c140.refs/C048_P.md'))
if($request.statement -cne $statementText -or $request.proof -cne $proofText) {
    throw 'C048 request 1 does not bind exactly to the carrying statement/proof.'
}
if($response.statement -cne $request.statement -or $response.verdict -ne 'correct') {
    throw 'C048 actual response does not match its request statement/verdict.'
}
$sourceCheck=[ordered]@{
    check_kind='local byte and exact request/response binding; no fresh remote authentication';
    all_declared_bindings_match=$true; sources=$sourceRows;
    coordinator_proposals=$proposalRows;
    C048_request_1=[ordered]@{
        statement_exact=$true; proof_exact=$true; response_statement_exact=$true;
        actual_verdict=$response.verdict;
        critical_errors=@($response.verification_report.critical_errors);
        gaps=@($response.verification_report.gaps);
        C140_used_scope='statement (A), empty common outside obstacle only'
    }
}
Write-Utf8 (Join-Path $outDir 'SOURCE_CHECK.json') ($sourceCheck | ConvertTo-Json -Depth 12)

$proofPath=Join-Path $outDir 'PROOF.md'
$current=[System.IO.File]::ReadAllText($proofPath)
$marker='# theorem T_pro — exact final target'
if($current.Contains($marker)) { throw 'Final theorem already appended; inspect rather than duplicate.' }
$task=[System.IO.File]::ReadAllText((Join-Path $workspace 'data/c140.md'))
$finalHeading=@'

# theorem T_pro — exact final target

## statement

The complete original input follows verbatim. Its unique mathematical target
is T_pro in §1, with every stated quantifier and CB hypothesis retained.
Its historical operational text is reproduced for exact binding and is not
executed in place of the user's finite C140 run instructions.

'@
$finalProof=@'

## proof

Set f=sqrt(a_parallel^2-a_perp^2), q=kf and x0=a_parallel/f.
Sections 1–4 establish the actual coefficient-one axial field, its complete
all-mode analytic continuation off the physical focal segment, and its
correlated complex phase bounds. Section 5 pays all finite segment ends,
all radial-infinity ends and local ramification, then proves the real
positive common-germ classification; its final constant classification uses
only the accurately bound C048 confocal assertion. Section 6 compares the
actual competitor on its connected own exterior with the segment removed,
constructs the requisite germs on a dense set of its actual wall, and closes
the entire boundary and material argument. Hence equal complete complex far
fields imply D=E for every parameter and competitor in the exact statement.
This is the complete author proof proposed for independent review; acceptance
is not inferred before the coordinator's actual review returns.
'@
$fence=[string]::new([char]96,4)
$complete=$current.TrimEnd()+$lf+$finalHeading.TrimStart()+$lf+$fence+'text'+$lf+$task
if(-not $task.EndsWith($lf)) { $complete+=$lf }
$complete+=$fence+$lf+$finalProof+$lf
Write-Utf8 $proofPath $complete
[System.IO.File]::Copy($proofPath,(Join-Path $outDir 'blueprint.md'),$false)
if(-not [System.IO.File]::ReadAllText($proofPath).Contains($task)) { throw 'Original statement text missing.' }

$now=[DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ')
$state=[ordered]@{
    problem_id='c140'; run_id='C140_20261015T110126Z';
    RH_MODE='RETHLAS_ONLY'; HISTORY_VISIBILITY='V2_FULL_HISTORY';
    terminal_verdict='CHECKPOINT'; phase='REVIEW_READY';
    T0_utc='2026-10-15T11:01:26Z'; hard_end_utc='2026-10-15T15:01:26Z';
    author_freeze_utc=$now; target='T_pro exactly as data/c140.md';
    candidate_object='complete full-target theorem with carrying P1 and P2 proofs';
    author_candidate_complete=$true; independently_verified=$false;
    accepted_scope_delta=@(); canonical_claim_changes=@();
    author_claims=@('P1 full focal-complement continuation and all derivative tails',
                   'full actual outgoing/sharp phase estimate',
                   'P2 positive-real common-germ classification',
                   'T_pro arbitrary stated smooth CB competitor');
    first_open_arrow='frozen complete T_pro packet -> coordinator-dispatched independent native review';
    mathematical_gap_identified_by_author=$false;
    verifier_dispatched_by_author=$false; horizon_started=$false;
    goal_timer_branch_config_changes=$false; next_round_started=$false;
    checkpoint_90_minute='not yet due at early mature-candidate handoff; no future observation fabricated';
    requested_model='gpt-6-astra'; requested_effort='ultra'; requested_tier='priority';
    backend_attestation_claimed=$false
}
Write-Utf8 (Join-Path $outDir 'STATE_DELTA.json') ($state | ConvertTo-Json -Depth 10)

$allArtifacts=@(Get-ChildItem -LiteralPath $outDir -File | Where-Object {
    $_.Name -notin @('ARTIFACT_INDEX.json','REVIEW_READY.json','CHECKSUMS.sha256')
} | Sort-Object Name | ForEach-Object {
    [ordered]@{path='results/c140/'+$_.Name; bytes=$_.Length; sha256=(Sha256 $_.FullName)}
})
$index=[ordered]@{
    problem_id='c140'; author_freeze_utc=$now;
    mathematical_object='full T_pro author candidate'; terminal_verdict='CHECKPOINT';
    artifacts=$allArtifacts; source_check='results/c140/SOURCE_CHECK.json';
    proof_and_blueprint_byte_identical=((Sha256 $proofPath) -eq (Sha256 (Join-Path $outDir 'blueprint.md')));
    original_complete_input_in_final_statement=$true
}
Write-Utf8 (Join-Path $outDir 'ARTIFACT_INDEX.json') ($index | ConvertTo-Json -Depth 10)

$reviewFiles=@('STATEMENT.md','PROOF.md','DEPENDENCIES.md','DOMAIN_AND_ENDS.md',
               'RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd',
               'FAILURE_AND_REPAIR_RECORDS.md','SELF_AUDIT.md',
               'SOURCE_CHECK.json','ARTIFACT_INDEX.json',
               'exact_recurrence_check.js','EXACT_RECURRENCE_LOG.json')
$frozen=@($reviewFiles | ForEach-Object {
    $path=Join-Path $outDir $_
    [ordered]@{path='results/c140/'+$_; bytes=(Get-Item -LiteralPath $path).Length; sha256=(Sha256 $path)}
})
$carrying=@('C048_S.md','C048_P.md','C048_req1.json','C048_resp1_body.json','C048_resp1.json','C048_ACCEPT.md',
            'C139_PROOF.md','C139_DEPENDENCIES.md','C139_review_001_ACTUAL_RESPONSE.json','C139_NEXT_DECISION.md')
$requiredSources=@($sourceRows | Where-Object {
    $leaf=Split-Path $_.local_path -Leaf
    $leaf -in $carrying
})
$ready=[ordered]@{
    schema='c140-review-ready-v1'; problem_id='c140'; ready=$true;
    author_freeze_utc=$now; T0_utc='2026-10-15T11:01:26Z';
    hard_end_utc='2026-10-15T15:01:26Z';
    RH_MODE='RETHLAS_ONLY'; HISTORY_VISIBILITY='V2_FULL_HISTORY';
    object_kind='complete full-target candidate, not intermediate-only';
    target_id='T_pro'; statement='results/c140/STATEMENT.md';
    proof='results/c140/PROOF.md'; dependencies='results/c140/DEPENDENCIES.md';
    target_author_proof_complete=$true; target_independently_verified=$false;
    terminal_verdict='CHECKPOINT'; independent_review_status='not dispatched by author; no response claimed';
    dispatch_owner='coordinator only'; native_verifier_timeout_seconds=3600;
    requested_model='gpt-6-astra'; requested_effort='ultra'; requested_tier='priority';
    backend_attestation_claimed=$false;
    max_active_model_roles=3; max_native_review_inflight=1;
    frozen_artifacts=$frozen; required_full_source_bytes=$requiredSources;
    original_input=@($sourceRows | Where-Object {$_.local_path -eq 'data/c140.md'});
    background_unaccepted_proposals=$proposalRows;
    review_priorities=@('all-n low/high projection bounds and factorial actual plane coefficients',
                        'outgoing replacement recurrence, normal convergence, holomorphy at infinity',
                        'combined monodromy on C minus [-1,1]',
                        'actual fixed-boundary variational normalization and scaled ODE',
                        'full correlated outgoing and sharp growth',
                        'compact closure, nonzero finite-end costs, ramification and floor envelope',
                        'arbitrary CB own-exterior comparison and exact C048 confocal use');
    first_open_arrow='exact frozen full T_pro packet -> independent native review';
    no_hidden_acceptance=$true; no_horizon_request=$true; no_goal_or_branch_change=$true
}
Write-Utf8 $readyPath ($ready | ConvertTo-Json -Depth 14)
$checksumLines=@(Get-ChildItem -LiteralPath $outDir -File | Where-Object {
    $_.Name -ne 'CHECKSUMS.sha256'
} | Sort-Object Name | ForEach-Object { (Sha256 $_.FullName)+'  '+$_.Name })
Write-Utf8 (Join-Path $outDir 'CHECKSUMS.sha256') (($checksumLines -join $lf)+$lf)
[ordered]@{
    author_freeze_utc=$now; terminal_verdict='CHECKPOINT';
    proof_sha256=(Sha256 $proofPath);
    ready_sha256=(Sha256 $readyPath);
    files_hashed=$checksumLines.Count;
    source_bindings_verified=$sourceRows.Count;
    actual_C048_request_and_return_binding=$true;
    full_target_candidate=$true; independently_verified=$false
} | ConvertTo-Json

