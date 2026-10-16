$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
if(-not $taskRoot.Replace('\','/').EndsWith('/rounds/R003/runtime/native/generation')){throw 'wrong workspace'}
$pre='results/cb2d/CB2D-R001-20261016/'
$ref='data/cb2d/CB2D-R001-20261016.refs/'
$utf=[Text.UTF8Encoding]::new($false)
$nl=[string][char]10
function Put-Text($path,$body){$parent=Split-Path $path;[IO.Directory]::CreateDirectory((Join-Path $taskRoot $parent))|Out-Null;[IO.File]::WriteAllText((Join-Path $taskRoot $path),$body,$utf)}
function Put-Json($path,$value){Put-Text $path (($value|ConvertTo-Json -Depth 30)+$nl)}
function Bytes-Hash($bytes){$alg=[Security.Cryptography.SHA256]::Create();try{([BitConverter]::ToString($alg.ComputeHash([byte[]]$bytes))).Replace('-','').ToLowerInvariant()}finally{$alg.Dispose()}}
function File-Info($rel){$b=[IO.File]::ReadAllBytes((Join-Path $taskRoot $rel));[ordered]@{path=$rel;bytes=$b.Length;sha256=(Bytes-Hash $b)}}
# Parse our own literal metadata only; the failed Python entrypoint is not used.
$src=[IO.File]::ReadAllText((Join-Path $taskRoot 'runtime/M_assemble_delivery.py'))
function Literal-Rows($block){
 foreach($line in ($block -split [char]10)){
  if($line.Trim().StartsWith('(')){
   $vals=@([regex]::Matches($line,'"[^"]*"')|ForEach-Object{$_.Value|ConvertFrom-Json})
   if($vals.Count){[pscustomobject]@{values=$vals;line=$line}}
  }
 }
}
$block=[regex]::Match($src,'(?s)rows=\[(.*?)\n\]').Groups[1].Value
$rows=@()
foreach($r in (Literal-Rows $block)){
 $v=$r.values;$p=$v[1]
 if($r.line.Contains(',REF+')){$p=$ref+$p}elseif($r.line.Contains(',P+')){$p=$pre+$p}
 $i=File-Info $p
 $rows+=,[ordered]@{id=$v[0];transfer=$v[2];status=$v[3];clause=$v[4];scope=$v[5];path=$p;bytes=$i.bytes;sha256=$i.sha256}
}
if($rows.Count-ne 23){throw "unexpected dependency row count $($rows.Count)"}
Put-Json ($pre+'DEPENDENCY_MANIFEST.json') $rows
$dep=@'
# R003 逐项证明依赖

CHECKPOINT。D0等为迁移分类，不是证明等级。RETHLAS_VERIFIED 与 HORIZON_LEAN_VERIFIED 均未取得。原完整目标 UNRESOLVED，服务/形式化 NOT_COVERED。

主链：完整原源/实际S/规范R/单侧迹 → 特定角向mu → 非原子性和固定F → M005_v2 → M006。M007孤立零屏障只需同一连通S、规范R、两相源式和有限源连续性；结合M006前四节得非孤立尾部限制。A耗尽分数矩、N=0逃逸、条件回路、C应力及失败稿不承重M006/M007。B002共同作用保留为额外实际约束。

| ID | 完整来源与 SHA256 | 状态 | 准确使用条款 | 假设/边界 |
| --- | --- | --- | --- | --- |
'@
$tr=@'
# R003 读取与迁移表

CHECKPOINT。本表定义：D0=完整核对的原条款不变复用；D1=本轮完整推导的新必要限制；D2=条件/作者研究，不晋升完整分支；D3=定位失败或不适用的推理；UNKNOWN=未读、未建立或不可观测。分类不替代审查等级。

| ID/分类 | 来源 | 实际读取范围 | 改变与实际用途 |
| --- | --- | --- | --- |
'@
foreach($r in $rows){
 $dep+=$nl+"| $($r.id) | $($r.path) ; $($r.sha256) | $($r.status) | $($r.clause) | $($r.scope) |"
 $tr+=$nl+"| $($r.id) / $($r.transfer) | $($r.path) | 主控FULL；自有稿为完整作者推导；源具体范围另表 | $($r.clause)；$($r.scope) |"
}
$dep+=$nl+$nl+@'
M006 未加版本的 M005 引用在本最终链绑定 M005_v2 准确 hash。旧 v1 和 reviewer-authored smooth extension 均保留，后者不使用。角向稿 Green 共轭周期依常规为 -2pi，含额外正极点比较已按主来源及独立报告核对；见 ROOT_ADJUDICATION。primary 完整假设和实际范围见 QUANTIFIER_AND_LITERATURE；模型标签不是证明。

唯一第一未证箭头：完整原固定源的两相式、共同作用常数及同一实际 S 的耦合到达约束，推出一般 N2 的“正质量混合源端／非孤立共同源零点角点尾部”剩余情形不可能。
'@
$tr+=$nl+$nl+@'
| 其它来源/记录 | 分类 | 处理 |
| --- | --- | --- |
| R002 L/FIRST_REPORT 与 ISOLATED_END_ADDENDUM | D0/范围读取 | 全文已读，仅划定孤立穿孔和审查范围；M007不要求端为穿孔 |
| R001 ROOT_TWO_PHASE_CONTACT、ROOT_ERRATA | D0 | 全文读取，原物理相位和隐藏流体约束不变 |
| Hardy后续作者版、M012/M013/M014 | UNKNOWN/NOT_USED | 未承重，不从摘要迁移 |
| B/RADIAL_MECHANISM_STRESS_003 | D3/OUT_OF_SCOPE | 停止的辅助物理旁算，原件及纠正留证，不作依赖/进展 |
| reviewer-authored smooth extension | D2/NOT_USED | 保留作者等级，未自审晋升 |
| R001早期缺失明文、R002 dispatch013差异及L通知缺失 | UNKNOWN | 不补造、不改写 |
| provider权重或取消回执 | UNKNOWN | 仅报告实际native配置及接口返回 |

晚期读取合并追加于runtime/M_READING_LEDGER.jsonl，记录时间不是虚构的原阅读时间。各角色具体范围保留在自身表；不把ACQUIRED_NOT_READ当证明背书。
'@
Put-Text ($pre+'DEPENDENCIES.md') ($dep+$nl)
Put-Text ($pre+'TRANSFER_LEDGER.md') ($tr+$nl)
$readRows=@()
foreach($r in $rows){$readRows+=,@($r.path,'FULL','Actual complete root read or root-authored full proof')}
$readRows+=,@('AGENTS.md','FULL','Current native contract and user overrides')
$readRows+=,@('data/cb2d/CB2D-R001-20261016.md','FULL; final reread','Original complete target')
$readRows+=,@('runtime/A/downloads/Sunder_Riesz_representation.txt','1-276','Complete compact-metric representation proof')
$readRows+=,@('runtime/A/downloads/Rainer_Riemann_surfaces.txt','481-940','Complete bearing cover and lifting proof')
$readRows+=,@('runtime/A/downloads/Nemes_1606.07961.txt','60-313;398-447;650-747;929-961;1032-1115;1762-1826;1934-2070','Complete bearing remainder proof for supplementary growth/diagnostic')
foreach($x in @('joined_scope/R2','collar_growth/R3','corner_scope/R2','defect_scope/R3','final_source_scope/R2','final_source_scope/R3')){$readRows+=,@(($pre+'reviews/'+$x+'/FIRST_REPORT.md'),'FULL; truncated aggregates reread by subranges','Root reconstruction after freeze')}
foreach($r in $readRows){
 $i=File-Info $r[0]
 $entry=[ordered]@{round='R003';role='M';recorded_utc=[DateTime]::UtcNow.ToString('o');path=$i.path;sha256=$i.sha256;bytes=$i.bytes;range=$r[1];actual_use=$r[2];time_note='Late consolidation of actual readings; not invented original read UTC'}
 [IO.File]::AppendAllText((Join-Path $taskRoot 'runtime/M_READING_LEDGER.jsonl'),(($entry|ConvertTo-Json -Compress -Depth 8)+$nl),$utf)
}
$parts=@()
$partBlock=[regex]::Match($src,'(?s)parts=\[(.*?)\n\]').Groups[1].Value
foreach($r in (Literal-Rows $partBlock)){$parts+=,@(($ref+$r.values[0]),$r.values[1])}
$partBlock=[regex]::Match($src,'(?s)for f,scope in \[(.*?)\n\]:').Groups[1].Value
foreach($r in (Literal-Rows $partBlock)){$parts+=,@(($pre+$r.values[0]),$r.values[1])}
$parts+=,@('data/cb2d/CB2D-R001-20261016.md','ORIGINAL COMPLETE TARGET — UNRESOLVED, exact original bytes')
if($parts.Count-ne 24){throw "unexpected proof parts $($parts.Count)"}
$intro=[regex]::Match($src,'(?s)intro="""(.*?)"""').Groups[1].Value
$stream=[IO.MemoryStream]::new();$ib=$utf.GetBytes($intro);$stream.Write($ib,0,$ib.Length)
$pm=@();$ix=0
foreach($p in $parts){
 $ix++;$path=$p[0];$scope=$p[1]
 $head=$utf.GetBytes((@('','','---','','# 部件 '+$ix+': '+$path,'','作用域：'+$scope,'','<!-- BEGIN EXACT ORIGINAL BYTES -->','','')-join $nl))
 $stream.Write($head,0,$head.Length)
 $i=File-Info $path;$b=[IO.File]::ReadAllBytes((Join-Path $taskRoot $path));$off=$stream.Position
 $stream.Write($b,0,$b.Length)
 $tail=$utf.GetBytes($nl+$nl+'<!-- END EXACT ORIGINAL BYTES -->'+$nl);$stream.Write($tail,0,$tail.Length)
 $pm+=,[ordered]@{path=$path;bytes=$b.Length;sha256=$i.sha256;offset=$off;scope=$scope}
}
$compiled=$stream.ToArray();$stream.Dispose()
[IO.File]::WriteAllBytes((Join-Path $taskRoot ($pre+'PROOF.md')),$compiled)
foreach($p in $pm){$seg=[byte[]]::new($p.bytes);[Buffer]::BlockCopy($compiled,[int]$p.offset,$seg,0,[int]$p.bytes);if((Bytes-Hash $seg)-ne$p.sha256){throw "part mismatch $($p.path)"}}
$manifest=[ordered]@{assembled_at_utc=[DateTime]::UtcNow.ToString('o');terminal_verdict='CHECKPOINT';original_target_sha256=(File-Info 'data/cb2d/CB2D-R001-20261016.md').sha256;compiled_sha256=(Bytes-Hash $compiled);compiled_bytes=$compiled.Length;all_parts_exact=$true;parts=$pm}
Put-Json ($pre+'PROOF_MANIFEST.json') $manifest
$ev=$pre+'evidence/';[IO.Directory]::CreateDirectory((Join-Path $taskRoot $ev))|Out-Null;$evInfos=@()
foreach($n in @('ACTIVATION_BINDING.json','CHILD_MODEL_RECEIPTS.json','MEMORY_INIT_RESPONSE.json','DISPATCH_LEDGER.jsonl','M_READING_LEDGER.jsonl')){
 [IO.File]::WriteAllBytes((Join-Path $taskRoot ($ev+$n)),[IO.File]::ReadAllBytes((Join-Path $taskRoot ('runtime/'+$n))))
 $evInfos+=,(File-Info ($ev+$n))
}
Put-Json ($ev+'SNAPSHOT.json') ([ordered]@{captured_at_utc=[DateTime]::UtcNow.ToString('o');files=$evInfos;note='Actual native snapshots, not provider weights attestation; live supervisor files may update.'})
Put-Text 'runtime/PROGRESS.md' @"
# R003 live progress

Recorded UTC: $([DateTime]::UtcNow.ToString('o')); T0=11:20:10Z; HARD_END=15:20:10Z unchanged.
Same main/problem; initial A/B/C launch actual astra/ultra evidence preserved. The 80-minute synthesis is SYNTHESIS_001.
Main derived M006 exact harmonic defect/integer tail and M007 same-S isolated-zero barrier/Jacobian bound.
A's action variation cancels; circuit remains conditional. B retains full action/deck source terms. C's sole X2 stress route reaches its nonzero affine-period boundary.
After confluence M completed common-factor diagnostic M008 and SUP011 actual endpoint-jet probe M009; n D H and nonlocal terms survive.
R2 and R3 independently froze exact final-source reports; necessary restrictions only, no complete N2/X2 or original proof.
Exact-byte compendium, dependencies and stop evidence are being finalized. No verifier/Horizon/Git/Goal action.
"@
Put-Json 'runtime/M_ASSEMBLY_VALIDATION.json' ([ordered]@{utc=[DateTime]::UtcNow.ToString('o');parts=$pm.Count;compiled_bytes=$compiled.Length;compiled_sha256=$manifest.compiled_sha256;all_parts_exact=$true;dependency_rows=$rows.Count})
Get-Content runtime/M_ASSEMBLY_VALIDATION.json

