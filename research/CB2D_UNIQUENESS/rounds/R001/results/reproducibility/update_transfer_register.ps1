$ErrorActionPreference = 'Stop'
$runRoot = (Get-Location).Path
$resultRoot = Join-Path $runRoot 'results/cb2d/CB2D-R001-20261016'
$refRoot = Join-Path $runRoot 'data/cb2d/CB2D-R001-20261016.refs'
$rows = @(Get-Content -Raw (Join-Path $resultRoot 'SOURCE_READING_REGISTER.json') | ConvertFrom-Json)
function Set-Reading($label,$class,$range,$reader,$clauses,$changes,$use) {
  $row = $rows | Where-Object label -eq $label
  if (-not $row) { throw "Missing existing label: $label" }
  $row.transfer_class=$class; $row.reading_range=$range; $row.reader=$reader
  $row.exact_clauses=$clauses; $row.dimension_changes=$changes; $row.actual_use=$use
}
Set-Reading 'C142/candidate_001/files/math/STATEMENT.md' 'D2/D3' 'FULL_READ statement only' 'root' '三维椭球参照全源与全径向-角乘积延拓假设' '二维整数Hankel对数分支；不能迁移椭球模态' '范围筛选，不导入三维结论'
Set-Reading 'C142/candidate_001/files/math/DEPENDENCIES.md' 'D2/D3' 'FULL_READ dependency index' 'root' '完整依赖边界及原壁入口链' '标记二维未支付的合法延拓前提' '依赖审计，不代替证明'
Set-Reading 'C142/candidate_001/files/math/PROOF.md' 'D0/D2/D3' 'B: headings screened; complete sections6-7 only' 'B' '抽象紧cut比较、可达原壁入口；未读全部椭球谱证明' '抽象复曲线机制可分离；物理乘积域不可直接迁移' '方法审计，不承重本轮命题'
Set-Reading 'C142/extension_candidate_001/files/math/extension/STATEMENT.md' 'D3' 'FULL_READ with extension proof' 'B' '特定三维四次体的乘积延拓排除' '不是二维定理' '范围警戒'
Set-Reading 'C140/PROOF.md' 'D0/D2/D3' 'root: lines1-27,153-249(section2),465-618(section5),731-772(target)' 'root' '抽象曲线比较、合法入口；三维基准核和径向单值性' '二维不能沿用紧径向cut乘积域' '范围和方法筛选；未导入其物理定理'
Set-Reading 'C141/PROOF.md' 'D0/D2/D3' 'root: lines579-688(section6),739-801(sections7.2-7.3),880-953(scope/target)' 'root' '复角曲线入口与三维二次曲面直线族' 'Q in C2没有相应复直线族；二维Hankel仍有log分支' '范围筛选；未读全部模态证明，不作前提'
Set-Reading 'Pharos04/RESULTS_INDEX.md' 'D2' 'root: first70 lines plus targeted whole-source/source-cost index matches' 'root' '来源索引中完整源、模态及相位费用条目' '索引不是证明' '定向发现，不作数学前提'
Set-Reading 'Pharos05/ACTUAL_GRAPH_24e75b775030b033.md' 'D2/D3' 'root: statement lines10-231; proof section6 lines594-635 and sections10-11 lines904-1015' 'root' '三维圆领圈/解析余弦相位与斜率额外假设' 'R3中的平面几何不等于二维散射；未迁移圆领圈' '范围筛选；未使用未读递推证明'
Set-Reading 'Pharos07/RESULT.md' 'D2' 'FULL_READ result only' 'root' '历史结果及适用范围' '未把历史标签作为证明' '定向找原证据'
Set-Reading 'Pharos07/RESULTS_INDEX.md' 'D2' 'FULL_READ index only' 'root' '源刚性和完整源费用索引' '索引不是证明' '定向获取round29/33和MAIN'
Set-Reading 'Pharos07/FULL_STAGE_OBJECT_INDEX.json' 'D2' 'schema plus exact targeted object matches; not all mathematical files' 'root' '固定ref/path/hash对象索引' '不包含自动有效的二维结论' '获取精确来源，不作证明'
$adds = @(Get-Content (Join-Path $refRoot 'SOURCE_ADDITIONS.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
foreach($a in $adds) {
  $label = $a.local_path -replace '^sources/',''
  if ($rows.label -contains $label) { continue }
  $rows += [pscustomobject]@{label=$label;ref=$a.ref;path=$a.path;sha256=$a.sha256;local_path=('data/cb2d/CB2D-R001-20261016.refs/'+$a.local_path);transfer_class='UNKNOWN';reading_range='ACQUIRED_NOT_READ';reader='none';exact_clauses='未读';dimension_changes='未评估';actual_use='未导入';independent_audit='NOT_YET_REVIEWED'}
}
Set-Reading 'T030/dependencies/C033_COMPLETE.md' 'D0/D1' 'FULL_READ 1-150; full local frequency proof' 'root,B,C; both first reviewers' '任意维调和Dirichlet有限阶；切向接触排除基础' '二维Helmholtz使用三维harmonic lift；原3D结论不自动迁移' 'REUSE；S1/S3独立复核，B另有自含Carleman证明'
Set-Reading 'T030/STATEMENT.md' 'D0/D1/D2' 'FULL_READ statement only' 'root' '三维全壁support和源scalar localization' '声明不代替2D证明' '范围审计；未借此升级一般唯一性'
Set-Reading 'Pharos07/round29/CANDIDATE_STATEMENT.md' 'D1' 'FULL_READ statement' 'root' '三维平移/轴旋转辐射Gram退化的轴对称例外' '二维无平行旋转轴例外；二维通量常数重算' '方法REUSE，S8严格二维范围证明'
Set-Reading 'Pharos07/round29/CANDIDATE_PROOF.md' 'D1' 'complete sections2,3,6: lines238-483 and802-978' 'root' '完整源Green式、实际流盒/常模刚性、全壁约束' 'gamma=1/(8pi), beta=1/(4pi)；全壁落直线矛盾' 'S8承重方法来源，二维从头重证；不主张首次性'
Set-Reading 'Pharos07/round33/ACTUAL_NATIVE_STATEMENT.md' 'D2' 'FULL_READ statement' 'root' '调制共轭的全谱核和完整非齐次源费用' '二维常数变化；校正场仍非出射' '限制可能捷径；未导入全谱定理'
Set-Reading 'Pharos07/round33/ACTUAL_NATIVE_PROOF.md' 'D2' 'complete sections3-6: lines245-522; rest not read' 'root' '共轭算子PDE及源强迫校正' '实际源差不能变成齐次出射谱问题' '失败路线诊断；未使用未读后续谱证明'
Set-Reading 'Pharos07/MAIN_01_COMPACT_RELATIVE_SOURCE.md' 'D1/D2/D3' 'complete sections18-20a: lines1369-end' 'root' '三维横截面紧支撑无散度场/压缩应力及有限柱费用' '二维横截线无非零紧支撑无散度场；|s|²~1/|t|导致log费用' 'S9二维准确方法边界；非一般乘子方法不可能定理'
$rows | ConvertTo-Json -Depth 15 | Set-Content -Encoding utf8 (Join-Path $resultRoot 'SOURCE_READING_REGISTER.json')
$lines = [System.Collections.Generic.List[string]]::new()
$lines.Add('# 三维—二维迁移账')
$lines.Add('')
$lines.Add('D0=维数无关逐步复用；D1=须重证二维系数/空间/拓扑；D2=方法启发；D3=失败或作用域警戒；UNKNOWN=未读证据。取得文件、读声明、完整读承重证明节与独立审查分开；历史接受标签不是证明。原始35条SOURCE_CATALOG保持原字节。')
$lines.Add('')
$lines.Add('| 来源/精确条款 | 分类/实际阅读范围/读者 | 固定定位 | 二维变化与实际用途 |')
$lines.Add('|---|---|---|---|')
foreach($r in $rows) { $lines.Add('| '+$r.label+'：'+$r.exact_clauses+' | '+$r.transfer_class+'；'+$r.reading_range+'；'+$r.reader+' | ref `'+$r.ref+'`；path `'+$r.path+'`；SHA256 `'+$r.sha256+'` | '+$r.dimension_changes+'；'+$r.actual_use+' |') }
$lines.Add('')
$lines.Add('另见 runtime/REMOTE_PLANAR_INDEX.md 与 refs/BRANCH_SCREEN_INDEX.json 的固定分支索引。screened_planar_statement_v3.md 与 screened_conformal_transport007.md 已全文范围筛选：前者明确R3与曲率/壁jet额外假设，后者是三维meridian Legendre算子且统一逆缺口未支付；D2/D3，不以名称推断二维适用。')
$lines.Add('')
$lines.Add('标准源恒等式、Rellich、两相独立、双重谱必要条件、C033/T030有限阶与相切机制均标为REUSE。本轮二维增量主要为完整填充比较单元覆盖、两相阶数gcd限制、径向monodromy及实际源缺陷配对、全平面严格辐射Gram和指定条带族log费用。新颖性仅相对于已读本轮材料，不声称文献首次。')
$lines.Add('')
$lines.Add('两份S1-S7首报已分别独立冻结，状态AUDIT_FINDING_ONLY；S8/S9另包独立复核，最终状态见reviews/ROOT_ADJUDICATION.md。未读或仅筛选的旧文件不承重任何本轮结论。表中NOT_YET_REVIEWED字段保留历史来源自身未作全篇审查的含义，不替代本轮命题审查状态。')
$lines | Set-Content -Encoding utf8 (Join-Path $resultRoot 'TRANSFER_LEDGER.md')
[pscustomobject]@{entries=$rows.Count;still_unread=@($rows|Where-Object transfer_class -eq 'UNKNOWN').Count;catalog_unmodified=$true} | ConvertTo-Json
