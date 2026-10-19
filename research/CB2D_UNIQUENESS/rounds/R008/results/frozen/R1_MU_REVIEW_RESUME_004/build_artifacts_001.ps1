$ErrorActionPreference = 'Stop'
$workspace = (Get-Location).Path
$outdir = [IO.Path]::GetFullPath((Join-Path $workspace 'results/R008_R1'))
if (-not $outdir.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Output outside workspace' }
function Write-NewText([string]$Name,[string]$Text) {
    $path=Join-Path $outdir $Name
    $bytes=[Text.UTF8Encoding]::new($false).GetBytes($Text)
    $stream=[IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
    try { $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
function Hash([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
$names=@('FIRST_REPORT_001.md','REVIEW_SCOPE_001.md','BINDING_001.json','FIRST_REPORT_FREEZE_001.json','READ_LEDGER_001.json','DEPENDENCY_GRAPH.mmd','RESULT_001.md','STATE_DELTA_001.json')
foreach ($name in $names) { if (Test-Path -LiteralPath (Join-Path $outdir $name)) { throw "CreateNew preflight: existing $name must not be overwritten" } }
$target='input/frozen_MAIN001/PERSONAL_DERIVATION_001_v2.md'
$targetHash='65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe'
if ((Hash $target) -ne $targetHash) { throw 'Frozen target changed' }
$events=@(Get-Content -LiteralPath (Join-Path $outdir 'READ_EVENTS_001.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
$authorLedger=Get-Content -LiteralPath 'input/frozen_MAIN001/READ_LEDGER_001.json' -Raw | ConvertFrom-Json
$uses=@{
 'data/cb2d/CB2D-R001-20261016.md'='Frozen original hypotheses, actual source and radiation normalization'
 'data/cb2d/CB2D-R001-20261016.refs/R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md'='Original 2D constants and equal-wall radiation diagnostic; unrelated Gram theorem not used as a premise'
 'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md'='Bearing full E/J/log source, actual phases, source-separated domains'
 'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/INTERFACE_CHECK.md'='Bearing actual outer-wall analytic zero germ; other annular/spectral statements read but not imported into mass proof'
 'data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md'='Bearing proper determinant, actual component normalization, canonical R and exact two-phase lift'
 'data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md'='Bearing one-sided smooth source regularity only; corner exclusion not used'
 'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md'='Bearing actual interior identity, complete characteristic jumps, fixed source cut and actual periods'
 'data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_ANGULAR_ARRIVALS_001.md'='Bearing original disk, angular arrival map/probability, three bounded coordinates and reflection'
 'data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_MIXED_COLLAR_004.md'='Bearing actual regular one-sided graph and same-branch/sheet identification'
 'data/cb2d/CB2D-R001-20261016.refs/RECOVERY/reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md'='Primary author erratum: fixed endpoint and complete overlap/period bookkeeping; not inherited verdict'
 'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md'='Bearing complete-phase Goursat/Volterra/two-arm continuation used by B002; unrelated stress test read but not premise'
 'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/A_002/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md'='Bearing actual final-version reference theorem, entire splitting and wall-domain limitation; not the unavailable early-v1 hash'
 'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md'='Bearing full-history Delta-nonzero local continuation; all 500 lines read; unrelated zero-set and singular branches not imported'
 'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md'='Required original R007 R1 historical report; full read, old label not substituted for present reconstruction'
 'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/R1_B_CONTINUATION_003/REVIEW_SCOPE_003.md'='Required old review boundary and exact source-version distinction'
 'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/MAIN_005/PERSONAL_DERIVATION_005.md'='Required original historical main: original-cover comparison debt and source preservation; jet recursion and singular routes NOT premises'
}
$files=@()
foreach ($group in ($events | Group-Object path | Sort-Object Name)) {
    $first=$group.Group[0]
    $hash=Hash $first.path
    if ($hash -ne $first.sha256) { throw "Changed read source: $($first.path)" }
    if (@($group.Group | Where-Object { $_.sha256 -ne $hash }).Count) { throw 'Read-version mismatch' }
    $covered=[Collections.Generic.SortedSet[int]]::new()
    foreach ($event in $group.Group) { for ($line=$event.start_line; $line -le $event.end_line; $line++) { [void]$covered.Add($line) } }
    $intervals=@()
    $begin=0; $last=0
    foreach ($line in $covered) {
        if ($begin -eq 0) { $begin=$line; $last=$line }
        elseif ($line -eq $last+1) { $last=$line }
        else { $intervals+=,@($begin,$last); $begin=$line; $last=$line }
    }
    if ($begin -gt 0) { $intervals+=,@($begin,$last) }
    $expected=@($authorLedger.files | Where-Object path -eq $first.path)
    $expectedHash=if ($expected.Count) { $expected[0].sha256 } else { $null }
    $use=if ($uses.ContainsKey($first.path)) { $uses[$first.path] } else { ($group.Group.use | Select-Object -Unique) -join '; ' }
    $files += [ordered]@{
        path=$first.path;sha256=$hash;bytes=(Get-Item -LiteralPath $first.path).Length
        total_lines=$first.total_lines;actual_read_ranges=$intervals;covered_lines=$covered.Count
        read_level=$(if ($covered.Count -eq $first.total_lines) {'FULL_BODY_READ'} else {'PARTIAL_BODY_READ'})
        dependency_use=$use;read_events=@($group.Group.utc)
        expected_author_ledger_sha256=$expectedHash
        author_ledger_match=$(if ($expectedHash) {$expectedHash -eq $hash} else {$null})
    }
}
$required=@(
 'input/NEXT_TASK.md','input/PROJECT_BINDING.json','input/RUN_CLOCK.json',
 'input/frozen_MAIN001/PERSONAL_DERIVATION_001_v2.md',
 'input/frozen_MAIN001/READ_LEDGER_001.json','input/frozen_MAIN001/RESULT_001.md',
 'input/frozen_MAIN001/STATE_DELTA_001.json','input/frozen_MAIN001/REVISION_NOTE_001.md',
 'input/frozen_MAIN001/FROZEN_MANIFEST.json','input/frozen_MAIN001/MANIFEST_001_v2.json'
)+@($uses.Keys)
foreach ($path in $required) {
    $found=@($files|Where-Object { $_.path -eq $path -and $_.read_level -eq 'FULL_BODY_READ' })
    if ($found.Count -ne 1) { throw "Incomplete required read: $path" }
}
if (@($files | Where-Object { $_.author_ledger_match -eq $false }).Count) { throw 'Author ledger mismatch in read sources' }
$scope=@'
# R008 R1 — 首次冻结审查范围

RH_MODE=AUDIT_RH；finding=AUDIT_FINDING_ONLY；terminal verdict=CHECKPOINT。

唯一审查对象为 input/frozen_MAIN001/PERSONAL_DERIVATION_001_v2.md，
SHA256 65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe。
以本次 FIRST_REPORT_001.md 的精确条件、完整推导与 READ_LEDGER_001.json 为准。

本 R1 没有参与 R008 作者推导。这是原同一非作者上下文因容量中断后的有限续接，
不增添新的审查身份。不读取 R2、新作者稿或本轮其他审查结果。
requested gpt-6-astra/ultra；backend identity UNKNOWN。

## 接受的审查发现

在实际正规 Delta 非零领圈已存在、原 S/R/disk/mu 保持的条件下，
(3.1) 的完整证明链未见断裂。全角核展开、完整两壁残余、
两相内源零迹、单对数可积性、实际整数与反射关系亦已重建。
报告覆盖源表示、实际正规化和规范对数、原覆盖与到达定理、
实际同分支领圈、B002 完整历史继续、cap 提升、Poisson 支配、
H2 复合/DCT 和三个逆坐标恢复原事件。

## 不在该发现中的结论

不确认实际非退化领圈一定存在；不确认 Delta 泛性、原混合类零质量、
全局根轨道、return map、根或 refined lift 闭合、完整 M、一般 N2、X2 或原题。
§4 的 (4.3) 仅按固定场变量、参考 lift 和整数的源历史恒等式检查。
所有其他端、退化、角点、共振核和隐藏流体保留。

R005 C 不参与 (3.1) 的证明。它保留旧 same-source/S/original-mu 原 scope，
本次没有重审其十九前件，也不声称其结论给非退化类正质量。
早期 A002 v1 正文未读；实际读到的最终版与 B002 自身重建各自列 hash。
R007 原 R1 首报按用户要求完整读取，但不作为本次证明的替代品。

## 修补与证书

没有接受所需的审查者修补。展开已有步骤不增加作者假设。
未来任何新稿或修补须新编号另审，不能继承本首报。
没有整题 verify_proof_service、generate_proof、Lean 或外部 correct 证书，
也没有新增模型、子 agent、Goal、Git、服务或物理入射。
native memory 返回只证明实际记忆写入，不是数学验证证书。

本审查是所授权限定分支的一份新非作者全链重建；不代表另一位审查者，
也不是完整 M/N2 或原 CB2D 的两份审查之一。
本角色交付不结束 R008。原 T0、HARD_END 和 activation 不变。
'@
$candidate=Join-Path $outdir 'REPORT_CANDIDATE_003.md'
$reportText=[IO.File]::ReadAllText($candidate)
if (-not $reportText.Contains($targetHash)) { throw 'Report target missing' }
Write-NewText 'FIRST_REPORT_001.md' $reportText
Write-NewText 'REVIEW_SCOPE_001.md' $scope
$reportHash=Hash (Join-Path $outdir 'FIRST_REPORT_001.md')
$scopeHash=Hash (Join-Path $outdir 'REVIEW_SCOPE_001.md')
$binding=[ordered]@{
    role='R1';round='CB2D-R008';RH_MODE='AUDIT_RH';finding_level='AUDIT_FINDING_ONLY';verdict='CHECKPOINT'
    context_id_as_supplied_by_user='01a151df-42b4-7e50-b7f6-a96ddcc74aaf'
    activation_id='CB2D-R008-20261019T012024Z-5719b519';RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
    problem_id='cb2d/CB2D-R001-20261016'
    problem_path='data/cb2d/CB2D-R001-20261016.md'
    problem_sha256=Hash 'data/cb2d/CB2D-R001-20261016.md'
    target_path=$target;target_sha256=$targetHash;target_bytes=17027;target_lines=247
    first_report_sha256=$reportHash;review_scope_sha256=$scopeHash
    requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_identity='UNKNOWN'
    T0='2026-10-19T01:20:24.343136Z';HARD_END='2026-10-19T07:20:24.343136Z'
    original_first_observed_utc='2026-10-19T01:56:07Z';resume_observed_utc='2026-10-19T02:32:55Z'
    first_report_absent_on_resume=$true;capacity_interruption_is_mathematical_rejection=$false
    author_participation=$false;R008_author_memory_read=$false;R2_or_other_R008_reviews_read=$false
    historical_R007_R1_report_read=$true;whole_problem_verifier_called=$false;Lean_called=$false
    new_model_or_subagent_count=0;goal_git_service_actions=0;round_termination_requested=$false
    R005_C_used_for_lower_bound=$false;R005_19_dependencies_reaudited=$false
    actual_collar_existence_is_hypothesis=$true
    early_A002_v1_body_read=$false;actual_final_A002_sha256='113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21'
    first_unsupported_line_inside_conditional_claim=$null
    first_open_arrow='Original fixed unit plane and both complete actual sources exclude the same-S original-mu actual mixed collar/positive-mass witness.'
    mathematical_status=[ordered]@{M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED_BY_THIS_AUDIT';CB2D='UNPROVED';whole_verification='NOT_COVERED';Lean='NOT_COVERED'}
    mandatory_native_memory_init_return='NATIVE_MEMORY_INIT_RETURN_001.json'
    standard_tools='Classical uniformization, analytic-curve normalization, smooth elliptic regularity, Rellich, covering lift, Poisson/Fatou and basic complex analysis, with explicit assumptions in report.'
}
Write-NewText 'BINDING_001.json' ($binding|ConvertTo-Json -Depth 12)
$freeze=[ordered]@{
    frozen_utc=[DateTime]::UtcNow.ToString('o')
    policy='CreateNew plus ReadOnly attributes and SHA256; no report overwrite; future amendments require new number'
    files=@(
        [ordered]@{path='FIRST_REPORT_001.md';sha256=$reportHash}
        [ordered]@{path='REVIEW_SCOPE_001.md';sha256=$scopeHash}
        [ordered]@{path='BINDING_001.json';sha256=Hash (Join-Path $outdir 'BINDING_001.json')}
    )
}
Write-NewText 'FIRST_REPORT_FREEZE_001.json' ($freeze|ConvertTo-Json -Depth 8)
foreach ($name in @('FIRST_REPORT_001.md','REVIEW_SCOPE_001.md','BINDING_001.json')) {
    $item=Get-Item -LiteralPath (Join-Path $outdir $name)
    $item.IsReadOnly=$true
}
$ledger=[ordered]@{
    role='R008_R1';written_utc=[DateTime]::UtcNow.ToString('o');target_sha256=$targetHash
    method='Actual line-numbered displayed intervals; merged only at same SHA256; hashes rechecked at resumption and freeze'
    full_body_count=@($files|Where-Object read_level -eq 'FULL_BODY_READ').Count
    files=$files
    hash_only_not_full_read=@('input/frozen_MAIN001/PERSONAL_DERIVATION_001.md','input/frozen_MAIN001/CHECKSUMS_001.sha256','input/frozen_MAIN001/CHECKSUMS_001_v2.sha256')
    excluded_exploration='Initial combined output including INPUT_VERIFICATION was truncated; not credited as full read. Required bodies were then reread in bounded untruncated intervals. Initial missing root-level binding/clock paths were corrected to input/.'
    excluded_from_dependency_chain=@('R005 C positive-Mixed theorem and its 19-input chain','R007 singular A004/MAIN004/B003/C005 route and MAIN005 new jet recursion','arXiv:2203.06235v3 general access theorem or full paper','R008 author memory/new drafts','other current reviewer results')
    version_boundary='A002 final 113a00de is actually read; early d72e1d8a appears only as historical provenance and is not falsely credited.'
    immutable_source_check='FROZEN_PACKET_CHECK_003.json';resumption_check='RESUMPTION_INTEGRITY_003.json'
}
Write-NewText 'READ_LEDGER_001.json' ($ledger|ConvertTo-Json -Depth 15)
$graph=@'
flowchart TD
    P["Original k,d, unit p, full walls and actual q minus/q plus"] --> SRC["Full E/J/log source; both phases; actual integers"]
    SRC --> OUT["Actual analytic outer zero germ"]
    OUT --> S["Proper determinant component and connected normalization S"]
    SRC --> S
    S --> R["Canonical R, exp R=P, both actual phases zero"]
    R --> MU["Original disk pi and angular mu; bounded z/w/R coordinates"]
    MU --> COL["R003 same-branch regular one-sided collar at a good mixed arrival"]
    SRC --> REF0["N2b fixed cut and actual analytic reference"]
    REF0 --> B["B002 full-history Banach ODE and reflection"]
    COL --> B
    HYP["Additional premise: an actual Delta nonzero contact EXISTS"] --> B
    B --> CAP["Actual analytic cap eta into original S"]
    CAP --> LIFT["Lift f into original disk"]
    MU --> LIFT
    LIFT --> DOM["Poisson domination on full cap; artificial boundary retained"]
    DOM --> COMP["H2 boundary composition and weighted DCT"]
    R --> IDENT["Recover z,w,R itself and original event"]
    COMP --> IDENT
    IDENT --> POS["Conditional lower bound (3.1): audit finding only"]
    SRC --> PAIR["Full-angle tests on both actual walls"]
    POS --> PAIR
    PAIR --> REM["Shared bilinear residuals and reflected conjugate identity"]
    SRC --> RET["(4.3) fixed-variable history increment ONLY"]
    RET -. "no orbit-existence conclusion" .-> OPEN["OPEN: actual source incompatibility"]
    POS --> OPEN
    REM --> OPEN
    C["R005 C: old scope retained; NOT a premise of (3.1)"] -. "historical context only" .-> OPEN
    OPEN -. "unproved" .-> M["M unproved"]
    M -. "additional complete coverage required" .-> N2["General N2 unproved"]
    N2 -. "separate X2 still required" .-> TARGET["Original CB2D unproved"]
'@
Write-NewText 'DEPENDENCY_GRAPH.mmd' $graph
$result=@'
# R008 R1 — 限定分支独立审查返回

终端 verdict：**CHECKPOINT**。审查等级：**AUDIT_FINDING_ONLY**。

精确对象为 MAIN001 v2，SHA256
65b76c9a251297efab6997a5c4d1e82a04cb56ccad62953908896f1ba9b454fe。
在“实际正规 Delta 非零领圈已存在”的明确条件下，
(3.1) 的同一原 S / 原 mu 正质量下界及全部承重链未见断裂。
完整两壁源配对、两相内源零迹、实际层数和反射残余均已重建。

首报 FIRST_REPORT_001.md、范围 REVIEW_SCOPE_001.md、绑定 BINDING_001.json
均以 CreateNew 创建并冻结；FIRST_REPORT_FREEZE_001.json 记录真实时间与 hash。
读取范围和全部来源 hash 见 READ_LEDGER_001.json，依赖图另附。

R005 C 不参与此下界证明，没有把十九前件伪称必要或重新审查。
(4.3) 仅接受为固定变量的源历史增量；不确认根轨道、return map 或全局闭合。
没有接受所需的审查者修补，没有外部 correct / 整题 verifier / Lean 声明。

唯一第一开放箭头：原固定单位平面波与两套完整实际源条件
排除同一原 S、原 mu 上这类实际混合领圈／正质量见证。
现有共同双线性残余和共轭反射不能支付这个箭头。

M、一般 N2、原 CB2D 仍 UNPROVED；X2 本审查 NOT_COVERED。
本角色是限定分支的一份非作者完整重建，不代言另一审查者，
不将其称为完整原题审查。requested gpt-6-astra/ultra，backend UNKNOWN。

同一上下文容量中断后的授权续接已记录；没有重置时钟或改动原件。
实际 native memory 返回保存在本目录；数学审查与字节核验明确区分。
本次子回合返回不结束 R008，不操作外层 Goal 或独立收尾。
'@
Write-NewText 'RESULT_001.md' $result
$delta=[ordered]@{
    role='R008_R1';RH_MODE='AUDIT_RH';verdict='CHECKPOINT';finding_level='AUDIT_FINDING_ONLY'
    target_sha256=$targetHash;first_report_sha256=$reportHash
    proposed_scoped_finding='No unsupported implication found in the explicit actual-collar conditional lower bound and complete-source sampling/reflection chain.'
    first_unsupported_line_inside_claim=$null;reviewer_repairs_required=@()
    hypothesis_not_proved='Existence of an actual regular Delta-nonzero mixed collar'
    return_interface='Fixed-field full-history increment only; no root orbit or return map accepted'
    R005_C=[ordered]@{used_for_bound=$false;reaudited_19_dependencies=$false;status='OLD_SCOPE_UNCHANGED'}
    status=$binding.mathematical_status;first_open_arrow=$binding.first_open_arrow
    canonical_control_edited=$false;root_adjudication_pending=$true;round_termination_requested=$false
    no_external_correct_or_Lean_claim=$true;backend_identity='UNKNOWN'
    same_activation=$binding.activation_id;T0=$binding.T0;HARD_END=$binding.HARD_END
}
Write-NewText 'STATE_DELTA_001.json' ($delta|ConvertTo-Json -Depth 10)
[ordered]@{status='CREATED_AND_FROZEN';first_report_sha256=$reportHash;scope_sha256=$scopeHash;full_read_files=$ledger.full_body_count;freeze_utc=$freeze.frozen_utc;new_files=$names}|ConvertTo-Json -Depth 6
