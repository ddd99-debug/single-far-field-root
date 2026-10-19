param([ValidateSet('Ledger','Checksums')][string]$Stage='Ledger')
$ErrorActionPreference='Stop'
$workspaceRoot=(Get-Location).Path
$workspacePrefix=$workspaceRoot.TrimEnd('\','/')+[IO.Path]::DirectorySeparatorChar
$outDir='results/R008_C'

function Read-LocalHash([string]$relativePath) {
    $resolved=(Resolve-Path -LiteralPath $relativePath).Path
    if(-not $resolved.StartsWith($workspacePrefix,[StringComparison]::OrdinalIgnoreCase)) {
        throw "Path outside workspace: $relativePath"
    }
    $item=Get-Item -LiteralPath $resolved
    [pscustomobject]@{path=$relativePath.Replace('\','/'); bytes=$item.Length; sha256=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()}
}
function Write-NewJson([string]$relativePath,$value) {
    if(Test-Path -LiteralPath $relativePath){throw "Preserving existing output: $relativePath"}
    $value | ConvertTo-Json -Depth 15 | Set-Content -LiteralPath $relativePath -Encoding utf8
}

$freeze=Get-Content -Raw -LiteralPath "$outDir/FIRST_REPORT_FREEZE_001.json" | ConvertFrom-Json
$first=Read-LocalHash $freeze.path
$scope=Read-LocalHash $freeze.scope_path
if($first.sha256 -ne $freeze.sha256 -or $scope.sha256 -ne $freeze.scope_sha256){throw 'Frozen first report or scope changed'}
$problem=Read-LocalHash 'data/cb2d/CB2D-R001-20261016.md'
$binding=Get-Content -Raw input/PROJECT_BINDING.json | ConvertFrom-Json
if($problem.sha256 -ne $binding.problem_sha256){throw 'Original problem hash changed'}

if($Stage -eq 'Ledger') {
    $ref='data/cb2d/CB2D-R001-20261016.refs/'
    $specs=@(
        @('input/NEXT_TASK.md','full_instruction','First required input; latest user steering has priority over old stop/Git instructions'),
        @('input/PROJECT_BINDING.json','full_metadata','Original problem/main/activation identity; no new Goal'),
        @('input/RUN_CLOCK.json','full_metadata','Original six-hour clock unchanged'),
        @('input/R007_EXACT_INPUTS.json','parsed_metadata_all_entries','All 151 file entries parsed and hash/byte checked; metadata is not proof reading'),
        @('input/NEXT_TASK_BINDING.json','full_metadata','Task byte provenance'),
        @('input/ENVIRONMENT_READONLY.json','full_metadata','Supplied environment observations only; outside paths in provenance not accessed; no service probe'),
        @('data/cb2d/CB2D-R001-20261016.md','full_proof_context','Authoritative unchanged original problem'),
        @(($ref+'R007/REPORT.md'),'full_context','Read before bearing R007 proof bodies; historical stop not adopted'),
        @(($ref+'R007/PROOF_INVENTORY.md'),'full_catalog','Exact object and version map'),
        @(($ref+'R007/REVIEW_SCOPE.md'),'full_scope','Actual first-report boundaries'),
        @(($ref+'R007/DEPENDENCIES.md'),'full_scope','Targeted dependency interface, not inherited proof acceptance'),
        @(($ref+'R007/results/frozen/MAIN_005/PERSONAL_DERIVATION_005.md'),'full_body','Fresh audit object; only declared source/jet sections independently audited'),
        @(($ref+'R007/results/frozen/B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md'),'full_body','Complete characteristic trace, reflection, numerator and next-jet domains; truncated combined display completed by targeted rereads'),
        @(($ref+'R007/results/frozen/C_SOURCE_CLASS_005/FIRST_REPORT_005.md'),'full_actual_first_report','Read actual frozen report in complete chunks; no inherited acceptance of MAIN005'),
        @(($ref+'R007/results/frozen/C_SOURCE_CLASS_005/REVIEW_SCOPE_005.md'),'full_scope','Earlier C report covers only its exact earlier objects'),
        @(($ref+'R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md'),'full_body','Full history bidisk domain and nondegenerate mechanism; complete reread in overlapping chunks'),
        @(($ref+'R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md'),'full_actual_first_report','Read actual first report; missing section in combined output completed by dedicated reread'),
        @(($ref+'R007/results/frozen/R1_B_CONTINUATION_003/REVIEW_SCOPE_003.md'),'full_scope','Exact B002 review boundary'),
        @(($ref+'R007/results/frozen/A_002/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md'),'full_body','Final characteristic source-domain proof; no whole-target claim imported'),
        @(($ref+'R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md'),'full_body','Original full E/Ec/J/log, actual cut jumps and one-sided trace interface'),
        @(($ref+'R007/results/frozen/C_002/C002_ACTUAL_SOURCE_ATTACK.md'),'full_body','Exact old threshold moment and compact-source failure; no novelty claimed for it'),
        @(($ref+'R007/results/frozen/MAIN_002/PERSONAL_DERIVATION_002.md'),'full_body','Exact old full-resonance cross-term failure; not renamed as new result'),
        @(($ref+'R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md'),'full_body_scope_reuse_only','Same-source/S/original-mu conditional positive Mixed statement retained; no fresh audit of 19 prerequisites'),
        @(($ref+'R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md'),'full_scope','Original scope and exact prior first-report identities; reports themselves not freshly read here'),
        @(($ref+'R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md'),'full_body','Original physical source/radiation conventions and actual pressure-force identity; its external provenance paths not accessed'),
        @('.agents/skills/obtain-immediate-conclusions/SKILL.md','full_skill','Native intermediate conclusion persistence'),
        @('.agents/skills/construct-counterexamples/SKILL.md','full_skill','Precise weakened-sufficiency countertest, not original physical counterexample'),
        @('.agents/skills/search-math-results/SKILL.md','full_skill','General mathematical retrieval only; failed download not retried'),
        @('.agents/skills/direct-proving/SKILL.md','full_skill','Both actually executed mechanisms screened subgoal by subgoal')
    )
    $readRows=foreach($entry in $specs){
        $h=Read-LocalHash $entry[0]
        [pscustomobject]@{path=$h.path;bytes=$h.bytes;sha256=$h.sha256;read_kind=$entry[1];use=$entry[2];individual_read_timestamp=$null;timestamp_note='No invented per-file read timestamp; tool transcript supplies ordering'}
    }
    $idx=Get-Content -Raw input/R007_EXACT_INPUTS.json | ConvertFrom-Json
    $mismatches=@()
    foreach($entry in $idx.files){
        $h=Read-LocalHash ($ref+$entry.path)
        if($h.sha256 -ne $entry.sha256 -or $h.bytes -ne $entry.bytes){$mismatches+=$h.path}
    }
    if($mismatches.Count -ne 0){throw ('R007 mismatches: '+($mismatches -join ', '))}
    $ledger=[pscustomobject]@{
        problem_id=$binding.problem_id; role='C'; created_at_utc=[DateTime]::UtcNow.ToString('o');
        baseline=$idx.baseline; requested_model='gpt-6-astra';requested_effort='ultra';backend_identity='UNKNOWN';
        all_paths_inside_workspace=$true;
        indexed_R007_hash_checks=@($idx.files).Count;indexed_R007_mismatches=0;
        hash_checks_are_not_read_claims=$true;
        read_entries=@($readRows);
        not_newly_read_or_audited=@('MAIN004/A004 proof bodies and their finite-type chain','R005 C nineteen-premise chain and old full first reports','R007 unlisted historical bodies; index hashing does not count as reading');
        R005_reuse='Only the exact same actual source, same S, original mu positive Mixed statement; no new scope or label promotion';
        external_proof_imports=@();
        retrieval_failure='One primary-author PDF authentication failure; no retry, no PDF/text produced, no proof imported';
        source_prior_originals_edited=$false
    }
    Write-NewJson "$outDir/READ_LEDGER_001.json" $ledger
    foreach($name in @('STATE_DELTA_001.json','STATE_DELTA_002.json','ROLE_BINDING_001.json')){
        $null=Get-Content -Raw -LiteralPath "$outDir/$name" | ConvertFrom-Json
    }
    $qa=[pscustomobject]@{
        checked_at_utc=[DateTime]::UtcNow.ToString('o');
        kind='Artifact and source byte checks only; not mathematical verification';
        source_index_count=@($idx.files).Count;source_index_mismatches=0;
        read_ledger_entries=@($readRows).Count;
        original_problem_hash_matches=$true;
        frozen_first_report_unchanged=$true;first_report_sha256=$first.sha256;
        frozen_review_scope_unchanged=$true;
        structured_state_json_parses=$true;
        new_model_or_agent_or_verifier_or_goal_calls=0;
        numerical_claims=0;mathematical_executable_certificates=0;
        latest_result='RESULT_002.md';
        author_proof_scope_addendum='SCOPE_ADDENDUM_002.md';
        final_verdict='CHECKPOINT'
    }
    Write-NewJson "$outDir/QA_LOG_001.json" $qa
    $qa | ConvertTo-Json -Depth 6
}
else {
    $required=@('RESULT_001.md','RESULT_002.md','FIRST_REPORT_001.md','REVIEW_SCOPE_001.md','DIRECT_N2X2_001.md','SCOPE_ADDENDUM_002.md','READ_LEDGER_001.json','STATE_DELTA_001.json','STATE_DELTA_002.json','DEPENDENCY_GRAPH.mmd','QA_LOG_001.json')
    foreach($name in $required){if(-not(Test-Path -LiteralPath "$outDir/$name")){throw "Missing output $name"}}
    Write-NewJson "$outDir/CHECKSUM_SCOPE_001.json" ([pscustomobject]@{
        created_at_utc=[DateTime]::UtcNow.ToString('o');
        scope=@('All files under results/R008_C except CHECKSUMS.sha256 itself','Final local native memory snapshot for cb2d/CB2D-R001-20261016');
        input_integrity_record='INPUT_HASH_CHECK_001.json';
        source_check_count=151;
        source_originals_not_modified=$true;
        mathematical_verification=$false
    })
    $hashList=@(Get-ChildItem -LiteralPath $outDir -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'})
    $hashList+=@(Get-ChildItem -LiteralPath 'memory/cb2d/CB2D-R001-20261016' -File)
    $lines=foreach($item in ($hashList | Sort-Object FullName)){
        $relative=[IO.Path]::GetRelativePath($workspaceRoot,$item.FullName).Replace('\','/')
        $h=Read-LocalHash $relative
        "$($h.sha256)  $relative"
    }
    $checksumPath="$outDir/CHECKSUMS.sha256"
    if(Test-Path -LiteralPath $checksumPath){throw 'Preserving existing checksum manifest'}
    $lines | Set-Content -LiteralPath $checksumPath -Encoding ascii
    $checked=0
    foreach($line in Get-Content -LiteralPath $checksumPath){
        $expected=$line.Substring(0,64)
        $path=$line.Substring(66)
        $actual=Read-LocalHash $path
        if($actual.sha256 -ne $expected){throw "Checksum readback mismatch: $path"}
        $checked++
    }
    [pscustomobject]@{checksum_entries=$checked;checksum_mismatches=0;first_report_unchanged=$true;latest_result='results/R008_C/RESULT_002.md';verdict='CHECKPOINT'} | ConvertTo-Json
}

