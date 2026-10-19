$ErrorActionPreference = 'Stop'
$outDir = 'results/R011_MAIN'
$utf8 = [System.Text.UTF8Encoding]::new($false)
function Save-NewJson([string]$path, $obj) {
    $bytes = $utf8.GetBytes(($obj | ConvertTo-Json -Depth 30) + "`n")
    $stream = [System.IO.File]::Open($path, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write)
    try { $stream.Write($bytes, 0, $bytes.Length) } finally { $stream.Dispose() }
}
function Info([string]$path) {
    [ordered]@{path=$path.Replace('\','/');sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $path).Length}
}
$now = [DateTime]::UtcNow.ToString('o')
$binding = Get-Content input/PROJECT_BINDING.json -Raw | ConvertFrom-Json
$clock = Get-Content input/RUN_CLOCK.json -Raw | ConvertFrom-Json
if ($binding.RUN_ID -ne '01a142a8-a0ec-7a13-bc4a-d08725f2f8cf' -or $binding.problem_id -ne 'cb2d/CB2D-R001-20261016') { throw 'Binding mismatch' }
if ([DateTime]::UtcNow -ge [DateTimeOffset]::Parse($clock.hard_end_utc).UtcDateTime) { throw 'Hard end reached' }
$manifestRows = @()
$summaries = @()
foreach ($root in @('input/inbox/R1_002','input/inbox/C_002','input/inbox/MAIN_002')) {
    $manifest = Get-Content "$root/FROZEN_MANIFEST.json" -Raw | ConvertFrom-Json
    $packetRows = @(foreach ($f in $manifest.files) {
        $path = Join-Path $root $f.path
        $item = Info $path
        $item.packet = $root
        $item.expected_sha256 = $f.sha256
        $item.expected_bytes = $f.bytes
        $item.match = ($item.sha256 -eq $f.sha256 -and $item.bytes -eq $f.bytes)
        [pscustomobject]$item
    })
    if (@($packetRows | Where-Object {-not $_.match}).Count -ne 0) { throw "Frozen packet mismatch: $root" }
    $manifestRows += $packetRows
    $summaries += [pscustomobject]@{packet=$root;count=$packetRows.Count;all_match=$true;manifest=(Info "$root/FROZEN_MANIFEST.json")}
}
if ($manifestRows.Count -ne 54) { throw 'Unexpected current manifest cardinality' }
$expected = @{
    'input/inbox/A_001/PERSONAL_DERIVATION_001.md'='f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131'
    'input/inbox/R1_002/FIRST_REPORT_002.md'='de51cf82a7b7b3e317ebd51a2bd4f85a6b4c54b6cf390ac70b9159285f60191d'
    'input/inbox/R1_002/RECONSTRUCTION_002.md'='68640f1e34749bf950a521ff0fb2fc1969db32e811a00cfe55df0e1508408810'
    'input/inbox/C_002/PERSONAL_DERIVATION_002.md'='0baa80d1839a0dbf87c9ef6e189996172b050474c6dfe373fb002cf61e1c447a'
    'input/inbox/MAIN_002/PERSONAL_DERIVATION_002.md'='ca8e5ba990d4a188f197c32292f84fdfa2a1353c3f1fb4bdbc025dbbc6d3da7c'
}
foreach ($p in $expected.Keys) { if ((Info $p).sha256 -ne $expected[$p]) { throw "Explicit proof binding mismatch: $p" } }
$preserve = @(foreach ($row in ($manifestRows | Where-Object {$_.packet -eq 'input/inbox/MAIN_002'})) {
    $rel = $row.path.Substring('input/inbox/MAIN_002/'.Length)
    $own = Info "$outDir/$rel"
    [pscustomobject]@{path=$own.path;sha256=$own.sha256;matches_frozen=($own.sha256 -eq $row.sha256 -and $own.bytes -eq $row.bytes)}
})
if (@($preserve | Where-Object {-not $_.matches_frozen}).Count -ne 0) { throw 'Prior main artifact changed' }
$fullUses = [ordered]@{
    'AGENTS.md'='本地完整契约；当前人类有界/文件/禁重试条款优先'
    'input/NEXT_TASK.md'='完整当前授权和 X0 主目标'
    'input/RUN_CLOCK.json'='同一 T0 和绝对截止'
    'input/PROJECT_BINDING.json'='同一身份及精确原题绑定；不是后端权重证明'
    'input/FAILURE_AND_PERSISTENCE_LIMITS.md'='拒绝/缺失与冻结路线边界，不重试'
    'data/cb2d/CB2D-R001-20261016.md'='本次再次完整读不变原题'
    '.agents/skills/direct-proving/SKILL.md'='本地直接核算步骤；不执行被当前授权禁止的 MCP 动作'
    '.agents/skills/identify-key-failures/SKILL.md'='本地失败合流框架；文件保存而非记忆成功声明'
    'input/inbox/R1_002/FROZEN_MANIFEST.json'='全部16条绑定；source字段不访问'
    'input/inbox/R1_002/FIRST_REPORT_002.md'='限定新非作者首报及真实时间；非完整X0'
    'input/inbox/R1_002/RECONSTRUCTION_002.md'='全文重建：原A §§5–7和承重前件；审查者展开不另升格'
    'input/inbox/R1_002/REVIEW_SCOPE_002.json'='准确范围、无修补/新增假设及不覆盖项'
    'input/inbox/R1_002/READ_LEDGER_002.json'='审查者真实读取范围；不继承为本人当前读取'
    'input/inbox/R1_002/RESULT.md'='审查者交付状态，不替代证明'
    'input/inbox/C_002/FROZEN_MANIFEST.json'='全部23条绑定'
    'input/inbox/C_002/PERSONAL_DERIVATION_002.md'='全电流/壁法向/容量/商极点/联合曲率/完整夹持源，作者级'
    'input/inbox/C_002/CROSS_CHALLENGE_002.md'='参与作者针对MAIN001/B001的准确挑战范围'
    'input/inbox/C_002/CASE_COVERAGE_002.md'='X0/N2与X2隐藏他壁项的覆盖边界'
    'input/inbox/C_002/RESULT_002.md'='作者阶段结论，不代替正文'
    'input/inbox/MAIN_002/FROZEN_MANIFEST.json'='全部15条及原001/002保存绑定'
    'input/inbox/MAIN_002/PERSONAL_DERIVATION_002.md'='本次全文重读准确冻结终稿；真实壁交叉项/完整胞腔源/未付匹配'
    'input/inbox/COORDINATOR_002/COORDINATOR_COMPLEMENTARY_BALANCE_002.md'='完整读原作者笔记，保留错误行而不使用'
    'input/inbox/COORDINATOR_002/COORDINATOR_COMPLEMENTARY_BALANCE_002_ERRATUM_001.md'='完整读单列法向平面项勘误，亲算符号'
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md'='本次新全文读R1实际用的有限阶自含证明；历史来源表非本人历史阅读'
}
$entries = @()
foreach ($p in $fullUses.Keys) {
    $item = Info $p
    $item.scope = 'FULL_THIS_STAGE'
    $item.range = 'FULL'
    $item.use = $fullUses[$p]
    $entries += [pscustomobject]$item
}
$old1 = Get-Content "$outDir/READ_LEDGER_001.json" -Raw | ConvertFrom-Json
$old2 = Get-Content "$outDir/READ_LEDGER_002.json" -Raw | ConvertFrom-Json
$reuse = @{
    'input/inbox/A_001/PERSONAL_DERIVATION_001.md'='Prior FULL MAIN002, current reread lines 235-412: original count/spectral/area statement and proof.'
    'input/inbox/B_001/PERSONAL_DERIVATION_001.md'='Prior FULL MAIN002 final version including section 5.7; no new full read. Actual real-phase pole and average only.'
    'input/inbox/C_001/PERSONAL_DERIVATION_001.md'='Prior FULL MAIN002; full capacity/body/source constraints, author status only.'
    'results/R011_MAIN/PERSONAL_DERIVATION_001.md'='Prior author full text preserved: cut actions and nonholomorphic Hopf forcing; no new full read.'
}
foreach ($e in $old2.entries) {
    $p = $e.path.Replace('\','/')
    if ($e.scope -eq 'REUSED_FULL_PRIOR_STAGE_HASH_MATCH' -and $p -like '*refs/R001/*') { $reuse[$p]=$e.use }
}
foreach ($p in $reuse.Keys) {
    $previous = @($old2.entries | Where-Object {$_.path.Replace('\','/') -eq $p})
    if ($previous.Count -eq 0) { throw "No prior reading evidence for $p" }
    $item=Info $p
    if ($item.sha256 -ne $previous[0].sha256) { throw "Reuse hash mismatch: $p" }
    $item.scope = 'REUSED_FULL_PRIOR_HASH_VERIFIED'
    $item.current_reread = $(if ($p -eq 'input/inbox/A_001/PERSONAL_DERIVATION_001.md') {'lines 235-412 only'} else {'none; prior full evidence reused'})
    $item.prior_ledger = "$outDir/READ_LEDGER_002.json"
    $item.use = $reuse[$p]
    $entries += [pscustomobject]$item
}
foreach ($row in $manifestRows) {
    if (@($entries | Where-Object {$_.path -eq $row.path}).Count -eq 0) {
        $entries += [pscustomobject]@{path=$row.path;sha256=$row.sha256;bytes=$row.bytes;scope='INDEX_AND_HASH_ONLY';range=$null;use='完整manifest字节核对，不声称全文阅读/运行脚本/继承作者账本'}
    }
}
$metadata=@(
    [ordered]@{path="$outDir/READ_LEDGER_001.json";scope='PARTIAL_CURRENT_METADATA';range='first 35 lines plus displayed path/scope/range projection; JSON parsed for exact reuse checks';use='本人原已冻结读证，不声称本次全文语义读'},
    [ordered]@{path="$outDir/READ_LEDGER_002.json";scope='PARTIAL_CURRENT_METADATA';range='first 70 lines plus displayed reuse entries/properties; JSON parsed for exact reuse checks';use='本人原已冻结完整读取证据与hash'}
)
foreach ($e in $metadata) { $item=Info $e.path; $item.scope=$e.scope;$item.range=$e.range;$item.use=$e.use;$entries += [pscustomobject]$item }
$receipt=[ordered]@{created_utc=$now;packets=$summaries;verified_entries=$manifestRows.Count;all_match=$true;entries=$manifestRows;prior_main_integrity=$preserve;all_prior_main_unchanged=$true;hash_is_not_reading=$true}
Save-NewJson "$outDir/INPUT_CHECK_003.json" $receipt
$ledger=[ordered]@{
    schema='R011_MAIN_READ_LEDGER_003';created_utc=$now;problem_id=$binding.problem_id;RUN_ID=$binding.RUN_ID;activation_id=$binding.activation_id
    observation_note='本阶段实际读取；未记录单文件语义读取秒数，不回填旧读时。初次列表输出截断未算读取；后续每份承重正文完整显示。'
    entries=$entries;manifest_check='INPUT_CHECK_003.json';manifest_entry_count=54;all_manifest_match=$true
    reading_limits=@('Only current workspace read. Manifest external source strings not followed.','R1 read ledger is reviewer evidence, not transferred own reads.','No R005 C nineteen-input reread or scope expansion.','Old same-context full reads reused only with matching hash and explicit clauses.','No native memory/search retry, no external theorem import, no model/verifier call.')
    reviewer_acceptance='A001 sections 5-7 original scope only; one fresh nonauthor audit, not two full-branch reconstructions'
}
Save-NewJson "$outDir/READ_LEDGER_003.json" $ledger
$state=[ordered]@{
    created_utc=$now;round='CB2D-R011';stage='MAIN_003';RUN_ID=$binding.RUN_ID;problem_id=$binding.problem_id;activation_id=$binding.activation_id
    T0_utc=$clock.t0_utc;HARD_END_utc=$clock.hard_end_utc;RH_MODE='RETHLAS_ONLY';requested_model='gpt-6-astra';requested_effort='ultra';backend_weights='UNKNOWN';configuration_evidence='Visible human authorization and current local binding; no server-side weight attestation claimed.'
    terminal_verdict='CHECKPOINT';mathematical_recommendation='Bounded freeze of current R011 chain; coordinator owns actual closure.'
    claim_delta=@(
        [ordered]@{claim='A001 §§5–7 exact count and strict spectral/area violating family';from='AUTHOR_RESEARCH; prior MAIN002 review PENDING';to='Scoped root acceptance at AUDIT_FINDING_ONLY';author_sha256=$expected['input/inbox/A_001/PERSONAL_DERIVATION_001.md'];review_sha256=$expected['input/inbox/R1_002/FIRST_REPORT_002.md'];reconstruction_sha256=$expected['input/inbox/R1_002/RECONSTRUCTION_002.md'];scope='|X|=2m; N_<(Dj;k²)>=3m; N_<(Omega;k²)>=6m; strict area 6pi m/12pi m; no full X0';repairs_required=$false},
        [ordered]@{claim='C002 and MAIN003 source/current/normal matching confluence';to='AUTHOR_RESEARCH / D';new_independent_review=$false;new_physical_exclusion=$false}
    )
    grades=[ordered]@{T=0;S='one spectral/area violating family; no duplicated count for corollaries';I=0;D='executed source/phase failures retained';main003_new_exclusion_families=0}
    targets=[ordered]@{X0='UNPROVED';general_X2='UNPROVED';N2='UNPROVED';M='UNPROVED';original_CB2D='UNPROVED'}
    strongest_paid_relation='Exact scoped spectral/area bounds; full source cancellation leaves two-color pointwise conormal matching.'
    first_open_arrow='Exclude simultaneous full-arc matching of all actual two-color cells to the original unit-plane envelope Cauchy data and original qj.'
    new_author_cross_formula='Pairing actual cell boundary source lambdaC with clamped source f_eta=L h_eta gives zero, including both full original sources and the entire resonance kernel; it does not annihilate positive phase energy.'
    historical_scopes='R005 C same-source/S/original-mu positive mixed witness only; R007/R008/R010 unchanged; R009 route frozen.'
    no_calls=[ordered]@{models=$true;agents=$true;memory=$true;search=$true;verifier=$true;Git=$true;Goal=$true;services=$true;configuration=$true}
    native_persistence='NOT_PERFORMED; prior denials/absences retained, no bypass or invented success'
    old_001_002_files_unchanged=$true;input_manifest_entries_checked=54;all_checked_match=$true
    independent_full_branch_reviews='NOT_TRIGGERED: no complete candidate';RETHLAS_VERIFIED=$false;HORIZON_LEAN_VERIFIED=$false
    control_or_publication_claim='None. Coordinator must record actual supported-interface pause/publication/readback separately.'
}
Save-NewJson "$outDir/STATE_DELTA_003.json" $state
$files=@(Get-ChildItem -LiteralPath $outDir -File | Where-Object {$_.Name -match '_003\.(md|json|mmd|ps1)$'} | Sort-Object Name)
$lines=@(foreach($f in $files){((Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant())+'  '+$f.Name})
$bytes=$utf8.GetBytes(($lines -join "`n")+"`n")
$stream=[System.IO.File]::Open("$outDir/CHECKSUMS_003.sha256",[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
[pscustomobject]@{created_utc=$now;manifest_checked=$manifestRows.Count;all_match=$true;prior_main_preserved=$preserve.Count;read_entries=$entries.Count;output_checksums=$files.Count;result_hash=(Info "$outDir/RESULT_003.md").sha256;confluence_hash=(Info "$outDir/PERSONAL_CONFLUENCE_003.md").sha256} | ConvertTo-Json -Depth 6
