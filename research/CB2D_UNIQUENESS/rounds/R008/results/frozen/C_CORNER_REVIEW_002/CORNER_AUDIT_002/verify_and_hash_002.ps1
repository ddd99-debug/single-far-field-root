$ErrorActionPreference='Stop'
$auditWorkspace=(Get-Location).Path
$auditOut=Join-Path $auditWorkspace 'results/R008_C/CORNER_AUDIT_002'
$auditUtf8=New-Object System.Text.UTF8Encoding($false)
function New-AuditJson([string]$Name,$Data){
    $auditTarget=Join-Path $auditOut $Name
    if(Test-Path -LiteralPath $auditTarget){throw "Append-only collision: $Name"}
    [IO.File]::WriteAllText($auditTarget,($Data|ConvertTo-Json -Depth 30),$auditUtf8)
}
function Audit-Hash([string]$Relative){
    $auditPath=[IO.Path]::GetFullPath((Join-Path $auditWorkspace $Relative))
    if(-not $auditPath.StartsWith($auditWorkspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Outside workspace'}
    (Get-FileHash -LiteralPath $auditPath -Algorithm SHA256).Hash.ToLower()
}
$auditFreeze=Get-Content -Raw (Join-Path $auditOut 'FIRST_REPORT_FREEZE_002.json')|ConvertFrom-Json
$auditFreezeChecks=@(foreach($f in $auditFreeze.files){[pscustomobject]@{path=$f.path;expected=$f.sha256;actual=(Audit-Hash $f.path);match=((Audit-Hash $f.path)-eq $f.sha256)}})
if(@($auditFreezeChecks|Where-Object {-not $_.match}).Count){throw 'Frozen report changed'}
$auditOld=@(
    @('results/R008_C/FIRST_REPORT_001.md','87ca0d241dda9103352e11575ee55a9c057b48ded99a272d73a8069c8e159b4a'),
    @('results/R008_C/REVIEW_SCOPE_001.md','ff292559acc970ebbb613a4e746af3e3b4c46ef07c5a757902e5f45a652f21df'),
    @('results/R008_C/DIRECT_N2X2_001.md','d176a73a4fefac0df0bfba79019c11bee1ded75c3a928f83f16aba818e040f62'),
    @('results/R008_C/READ_LEDGER_001.json','ab6d508f96f2620e94fd902cae4e30e2c905b7c693f1adace86ef4578b537483')
)
$auditOldChecks=@(foreach($p in $auditOld){$h=Audit-Hash $p[0];[pscustomobject]@{path=$p[0];expected=$p[1];actual=$h;match=($h -eq $p[1])}})
if(@($auditOldChecks|Where-Object {-not $_.match}).Count){throw 'Protected C artifact changed'}
$auditLedger=Get-Content -Raw (Join-Path $auditOut 'READ_LEDGER_002.json')|ConvertFrom-Json
foreach($e in $auditLedger.entries){if((Audit-Hash $e.path)-ne $e.sha256){throw "Read object changed: $($e.path)"}}
$auditManifest=Get-Content -Raw input/frozen_A004_R008/FROZEN_MANIFEST.json|ConvertFrom-Json
foreach($e in $auditManifest.files){$p='input/frozen_A004_R008/'+$e.path;if((Audit-Hash $p)-ne $e.sha256 -or (Get-Item -LiteralPath $p).Length -ne $e.bytes){throw "Input changed: $p"}}

$auditJsonCount=0
Get-ChildItem -LiteralPath $auditOut -Filter '*.json' | ForEach-Object {Get-Content -Raw -LiteralPath $_.FullName|ConvertFrom-Json|Out-Null;$auditJsonCount++}
$auditEdges=@()
$auditNodes=@{}
foreach($line in (Get-Content -LiteralPath (Join-Path $auditOut 'DEPENDENCY_GRAPH_003.mmd'))){
    if($line -match '^\s*(\w+)\s+(?:-->|-\..*?\.->)\s*(\w+)\s*$'){
        $auditEdges+=,@($Matches[1],$Matches[2]);$auditNodes[$Matches[1]]=$true;$auditNodes[$Matches[2]]=$true
    }
}
$auditDegree=@{};foreach($n in $auditNodes.Keys){$auditDegree[$n]=0}
foreach($e in $auditEdges){$auditDegree[$e[1]]++}
$auditQueue=New-Object 'System.Collections.Generic.Queue[string]'
foreach($n in $auditNodes.Keys){if($auditDegree[$n]-eq 0){$auditQueue.Enqueue($n)}}
$auditOrder=@()
while($auditQueue.Count -gt 0){$n=$auditQueue.Dequeue();$auditOrder+=$n;foreach($e in $auditEdges){if($e[0]-eq $n){$auditDegree[$e[1]]--;if($auditDegree[$e[1]]-eq 0){$auditQueue.Enqueue($e[1])}}}}
if($auditOrder.Count -ne $auditNodes.Count){throw 'Corrected dependency graph contains a cycle'}

$auditMemory=@(foreach($ch in @('events','proof_steps','failed_paths','counterexamples','verification_reports','branch_states')){
    $p="memory/cb2d/CB2D-R001-20261016/$ch.jsonl"
    [pscustomobject]@{path=$p;bytes=(Get-Item -LiteralPath $p).Length;sha256=(Audit-Hash $p)}
})
New-AuditJson 'MEMORY_SNAPSHOT_BINDING_003.json' ([ordered]@{at_utc=(Get-Date).ToUniversalTime().ToString('o');append_only=$true;snapshot_not_future_immutability=$true;raw_returns=@('NATIVE_MEMORY_RETURNS_002.json','NATIVE_MEMORY_RETURNS_003.json');files=$auditMemory})
New-AuditJson 'FINAL_QA_002.json' ([ordered]@{
    at_utc=(Get-Date).ToUniversalTime().ToString('o');proof_verification_claim=$false
    frozen_report_checks=$auditFreezeChecks;protected_old_artifacts=$auditOldChecks
    read_ledger_entries_rechecked=$auditLedger.entries.Count;frozen_packet_files_rechecked=$auditManifest.files.Count
    parsed_json_files_before_this_log=$auditJsonCount
    corrected_graph='DEPENDENCY_GRAPH_003.mmd';corrected_graph_acyclic=$true;graph_nodes=$auditNodes.Count;graph_edges=$auditEdges.Count;topological_order=$auditOrder
    original_graph_preserved=$true;archive_note='ARCHIVE_ADDENDUM_003.md'
    runtime_refusal=$false;whole_problem_verifier_called=$false;new_model_or_agent=$false;new_goal_or_goal_operation=$false
    current_workspace_only=$true;return_does_not_end_R008=$true
    live_memory_note='Old historical manifests are not rewritten when native append-only memory grows. New snapshot bindings capture the present bytes.'
})
New-AuditJson 'CHECKSUM_SCOPE_002.json' ([ordered]@{scope='All files in this audit directory at manifest generation, except CHECKSUMS.sha256 itself';live_native_memory='Covered by immutable snapshot bindings and exact raw tool-return files, not a promise that live append-only channels never grow';no_mathematical_numeric_claim=$true})

$auditChecksumPath=Join-Path $auditOut 'CHECKSUMS.sha256'
if(Test-Path -LiteralPath $auditChecksumPath){throw 'Append-only checksum collision'}
$auditFiles=@(Get-ChildItem -LiteralPath $auditOut -File | Sort-Object Name)
$auditChecksumLines=@(foreach($f in $auditFiles){(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLower()+'  '+$f.Name})
[IO.File]::WriteAllText($auditChecksumPath,($auditChecksumLines -join "`n")+"`n",$auditUtf8)
foreach($line in (Get-Content -LiteralPath $auditChecksumPath)){
    if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Bad checksum line'}
    if((Get-FileHash -LiteralPath (Join-Path $auditOut $Matches[2]) -Algorithm SHA256).Hash.ToLower()-ne $Matches[1]){throw 'Final checksum mismatch'}
}
[pscustomobject]@{status='ok';frozen_reports_unchanged=$auditFreezeChecks.Count;protected_old_artifacts_unchanged=$auditOldChecks.Count;frozen_inputs=$auditManifest.files.Count;read_ledger_entries=$auditLedger.entries.Count;final_output_checksums=$auditFiles.Count;checksum_manifest_sha256=(Get-FileHash -LiteralPath $auditChecksumPath -Algorithm SHA256).Hash.ToLower();corrected_graph_acyclic=$true;mathematical_evidence='AUDIT_FINDING_ONLY'}|ConvertTo-Json
