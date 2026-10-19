$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$dir=Join-Path $base 'results/R008_R2/PZERO_AUDIT_002'
function ReadJson([string]$p) { Get-Content -LiteralPath $p -Raw | ConvertFrom-Json -AsHashtable -DateKind String }
function SafePath([string]$p) {
    $a=if ([IO.Path]::IsPathRooted($p)) {[IO.Path]::GetFullPath($p)} else {[IO.Path]::GetFullPath((Join-Path $base $p))}
    if (-not $a.StartsWith($base+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {throw "Outside cwd: $p"}
    return $a
}
function Hash([string]$p) {(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
function NewText([string]$name,[string]$value) {
    $f=[IO.File]::Open((Join-Path $dir $name),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
    try {$bytes=[Text.UTF8Encoding]::new($false).GetBytes($value);$f.Write($bytes,0,$bytes.Length)} finally {$f.Dispose()}
}
function NewJson([string]$name,$value) {NewText $name (($value|ConvertTo-Json -Depth 30)+[Environment]::NewLine)}
function CheckRows($rows,[string]$group) {
    foreach($r in $rows) {
        $p=SafePath $r.path
        if ((Hash $p) -ne $r.sha256) {throw "$group changed: $($r.path)"}
        if ($r.Contains('bytes') -and (Get-Item -LiteralPath $p).Length -ne $r.bytes) {throw "$group length changed: $($r.path)"}
    }
    return [ordered]@{group=$group;count=@($rows).Count;all_pass=$true}
}
$binding=ReadJson (Join-Path $dir 'BINDING_002.json')
$integrity=ReadJson (Join-Path $dir 'INPUT_INTEGRITY_002.json')
$ledger=ReadJson (Join-Path $dir 'READ_LEDGER_002.json')
$checks=@()
$checks+=CheckRows $binding.source_targets 'three explicit targets'
$checks+=CheckRows $binding.frozen_artifacts 'frozen new report and reconstruction'
$checks+=CheckRows $binding.control_inputs 'unchanged binding clock authorization'
$checks+=CheckRows $integrity.packet_checks 'complete frozen package'
$checks+=CheckRows $ledger.full_text_sources '35 complete read sources'
$checks+=CheckRows $integrity.prior_actual_full_reads '36 own previous complete reads'
$checks+=CheckRows @($binding.old_first_report) 'own MAIN001 first report'
$oldRows=@()
foreach($line in (Get-Content -LiteralPath (Join-Path $base 'results/R008_R2/CHECKSUMS.sha256'))) {
    $oldRows += @{path='results/R008_R2/'+$line.Substring(66);sha256=$line.Substring(0,64)}
}
$checks+=CheckRows $oldRows '61 old MAIN001 archive entries'
foreach($r in $binding.frozen_artifacts) {
    if (-not (Get-Item -LiteralPath (SafePath $r.path)).IsReadOnly) {throw "Not readonly: $($r.path)"}
}
if (-not (Get-Item -LiteralPath (Join-Path $dir 'BINDING_002.json')).IsReadOnly) {throw 'Binding not readonly'}
$native=@()
foreach($f in (Get-ChildItem -LiteralPath (Join-Path $dir 'native_returns') -File)) {
    $r=ReadJson $f.FullName
    if ($r.isError) {throw "Native error: $($f.Name)"}
    $s=$r.structuredContent
    if ($f.Name -eq 'MEMORY_INIT_002.json') {
        if ($s.problem_id -ne 'cb2d/CB2D-R001-20261016') {throw 'Wrong problem id'}
        if (-not (Test-Path -LiteralPath (SafePath $s.meta_path))) {throw 'Native meta absent'}
        $native += [ordered]@{file=$f.Name;kind='memory_init';real_return_ok=$true;local_path_verified=$true}
    } else {
        if ($s.status -ne 'ok') {throw "Bad native status: $($f.Name)"}
        $p=SafePath $s.path
        $stamp=$s.entry.timestamp_utc
        $found=@(Get-Content -LiteralPath $p | Where-Object {$_.Contains($stamp)} | ForEach-Object {$_|ConvertFrom-Json -AsHashtable -DateKind String})
        if ($found.Count -ne 1 -or $found[0].channel -ne $s.channel) {throw "Native record readback mismatch: $($f.Name)"}
        $native += [ordered]@{file=$f.Name;kind=$s.channel;timestamp_utc=$stamp;real_return_ok=$true;local_record_readback=$true}
    }
}
$formats=@()
foreach($f in (Get-ChildItem -LiteralPath $dir -Filter *.md)) {
    $t=[IO.File]::ReadAllText($f.FullName)
    if ([regex]::IsMatch($t,'[\x00-\x08\x0B\x0C\x0E-\x1F]')) {throw "Control character: $($f.Name)"}
    if ([regex]::Matches($t,'\\\[').Count -ne [regex]::Matches($t,'\\\]').Count) {throw "Display delimiter: $($f.Name)"}
    if ([regex]::Matches($t,'\\\(').Count -ne [regex]::Matches($t,'\\\)').Count) {throw "Inline delimiter: $($f.Name)"}
    $formats += @{file=$f.Name;pass=$true}
}
$now=[DateTime]::UtcNow.ToString('o')
NewJson 'ARCHIVE_PRECHECK_002.json' ([ordered]@{
    checked_at_utc=$now
    nature='Byte integrity, local native record readback and formatting only; no mathematical service certificate'
    groups=$checks;frozen_core_readonly=$true;native_returns=$native;format_checks=$formats;all_pass=$true
    operational_errors_preserved=@(
        'freeze_report_002 failed on basename/full-path schema before creating binding',
        'freeze_report_003 failed parsing replacement text before executing any script action',
        'freeze_report_004 succeeded at 03:42:47.1662833Z',
        'One functions.exec archive-script composition failed JavaScript parsing before any tool or filesystem action; successful script composed anew'
    )
    mathematical_correction_or_addendum_required=$false
})
NewJson 'STATE_DELTA.json' ([ordered]@{
    created_at_utc=$now;problem_id='cb2d/CB2D-R001-20261016'
    activation_id='CB2D-R008-20261019T012024Z-5719b519'
    RH_MODE='AUDIT_RH';evidence='AUDIT_FINDING_ONLY';terminal_verdict='CHECKPOINT'
    local_review_complete=$true;root_adjudication_pending=$true
    finding='No break found within the precise conditional open-P-zero chain and residual identities'
    first_open_arrow='Homogeneous whole-actual-interval original-source control of bar P near a stationary zero, sufficient for uniqueness'
    local_increment='Full C1/C11 matrix removes old extra open-Delta and phase-nondegeneracy premises within open P=0'
    M='unproved';N2='conditional local open-P=0 only; complete N2 unproved';X2='not covered';original_problem='unproved'
    reviewer_repair='none';external_correct_or_Lean=$false;old_MAIN001_changed=$false;round_closed=$false
    T0_utc='2026-10-19T01:20:24.343136Z';HARD_END_utc='2026-10-19T07:20:24.343136Z'
    native_real_returns_verified=$native.Count;backend_identity='UNKNOWN'
})
$result=@"
# RESULT — R008 R2 PZERO_AUDIT_002

RH_MODE=AUDIT_RH. Evidence: **AUDIT_FINDING_ONLY**.
唯一终态：**CHECKPOINT**。限定局部对象的独立重建完成，待原主控裁决。

精确对象为冻结的 OPEN_P_ZERO_THEOREM_002、SINGULAR_REACH_RESIDUAL_002
及 ANTECEDENTS_AND_SCOPE_002；全部 hash/bytes 相符。
数学发现以 FIRST_REPORT_002.md、REVIEW_SCOPE_002.md 和 BINDING_002.json 为准。

- 实际 regular mixed collar、完整原两相历史、整个 open P=0 区间及 q/A/v/rho 非零条件下，完整继续链未找到断裂。
- 新矩阵只在该开放类去掉旧 A004 的额外 open Delta 和相位非退化前提。旧公式、固定 cubic 和标准继续方法不列为新全局源估计。
- 一般邻域保留 M dot Y=r+e2 dot bar P，第二相残余和分部积分后 Dchi[Hcal]=1，不能短时吸收。
- 第一开放箭头是整个实际区间上的原源齐次唯一性控制；未证不等于为假。
- 一般奇异正质量排除、完整 M/N2、X2 和原 CB2D 未证；没有服务 correct 或 Lean 认证。

完整重建见 RECONSTRUCTION_002_A/B/C.md。
读取账本列 35 份完整来源：本次全文 22 份，同 R2 先前完整读取且 hash 未变的复用 13 份。
冻结包 76 项字节及旧 MAIN001 61 项均核验通过。
未读新作者 memory 或另一新审查意见；R005 C 正质量及其 19 前件不是本命题前件。

首报/范围/绑定实际冻结于 **2026-10-19T03:42:47.1662833Z**。
首报 SHA256：49f545ff0b1249347d1717a5d156852af88dff77ce975d41e5c438beb863564b
绑定 SHA256：a11d0b7aaf2f0050a86d50c5757f6af562e0d34306010d9f10b6650c5b8bc90b

本次归档前回读时间：$now。
7 份真实 native 返回成功，初始化路径及 6 条实际追加记录已回读。
ARCHIVE_PRECHECK_002.json 保存核验明细。CHECKSUMS.sha256 随本次归档新建，
覆盖此目录内生成时的全部其他文件；脚本随后逐条回读，实际工具返回核验数量及结果。
所有产物最终设为只读，不覆盖旧稿或旧日志。

两次冻结脚本失败均发生在冻结前，错误原件保留，第三次成功；
归档脚本的一次工具组合语法失败发生在任何文件操作前。
这些是归档实现问题，没有数学改证；没有新增修补或扩张旧首报。

请求 gpt-6-astra/ultra，后端 UNKNOWN。原时钟、activation、problem_id 不变。
本子返回不结束 R008，不改 main/Goal/Git，不提交整题验证。
"@
NewText 'RESULT.md' ($result+[Environment]::NewLine)
NewJson 'ARCHIVE_INFO_002.json' ([ordered]@{
    generated_at_utc=[DateTime]::UtcNow.ToString('o')
    checksum_file='CHECKSUMS.sha256'
    coverage='All files recursively in this PZERO_AUDIT_002 folder at generation except CHECKSUMS.sha256 itself'
    checksum_path_base='workspace cwd'
    existing_files_overwritten=$false
    self_hash='Returned by actual successful archive tool output'
    artifact_readonly_after_success=$true
})
$files=@(Get-ChildItem -LiteralPath $dir -Recurse -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object FullName)
$lines=@($files|ForEach-Object {(Hash $_.FullName)+'  '+[IO.Path]::GetRelativePath($base,$_.FullName).Replace('\','/')})
NewText 'CHECKSUMS.sha256' (($lines -join [Environment]::NewLine)+[Environment]::NewLine)
foreach($line in (Get-Content -LiteralPath (Join-Path $dir 'CHECKSUMS.sha256'))) {
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') {throw 'Malformed checksum'}
    $expected=$Matches[1];$p=SafePath $Matches[2]
    if ((Hash $p) -ne $expected) {throw "Checksum mismatch: $p"}
}
foreach($f in (Get-ChildItem -LiteralPath $dir -Recurse -File)) {$f.IsReadOnly=$true}
[ordered]@{
    completed_at_utc=[DateTime]::UtcNow.ToString('o');terminal_verdict='CHECKPOINT';evidence='AUDIT_FINDING_ONLY'
    checksum_entries=$lines.Count;checksum_readback_all_pass=$true
    checksum_sha256=(Hash (Join-Path $dir 'CHECKSUMS.sha256'))
    native_real_returns_verified=$native.Count;old_MAIN001_entries_unchanged=$oldRows.Count
    first_report_sha256=(Hash (Join-Path $dir 'FIRST_REPORT_002.md'))
    all_new_artifacts_readonly=$true;round_closed=$false
}|ConvertTo-Json -Depth 5

