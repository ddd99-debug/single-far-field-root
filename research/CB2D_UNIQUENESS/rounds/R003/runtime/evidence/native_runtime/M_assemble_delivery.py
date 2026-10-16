from pathlib import Path
import json, hashlib, datetime
ROOT=Path.cwd().resolve()
assert str(ROOT).replace("\\","/").endswith("/rounds/R003/runtime/native/generation")
R=ROOT/"results/cb2d/CB2D-R001-20261016"
REF="data/cb2d/CB2D-R001-20261016.refs/"
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def write(rel,text):
 p=ROOT/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding="utf-8",newline="\n")
def dump(rel,obj):write(rel,json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
def info(rel):
 p=ROOT/rel;b=p.read_bytes();return {"path":rel,"bytes":len(b),"sha256":sha(b)}
P="results/cb2d/CB2D-R001-20261016/"
# Full actual reads already performed, consolidated now without inventing an earlier read UTC.
newreads=[
("AGENTS.md","FULL","Current native contract, user overrides and bounded stop"),
("data/cb2d/CB2D-R001-20261016.md","FULL; final reread","Original complete target and exact bytes"),
(REF+"R002/results/lanes/I/INTERFACE_CHECK.md","FULL 1-137","Actual analytic outer wall, all-kernel and signed full source sequence"),
("runtime/A/downloads/Sunder_Riesz_representation.txt","1-276","Complete compact-metric Riesz statement and proof"),
("runtime/A/downloads/Rainer_Riemann_surfaces.txt","481-940","Complete bearing cover and lifting proof; not global finite coordinate degree"),
("runtime/A/downloads/Nemes_1606.07961.txt","60-313;398-447;650-747;929-961;1032-1115;1762-1826;1934-2070","Full bearing K/Hankel remainder proof and constants, supplementary growth/diagnostic only"),
]
for f in ["SOURCE_GROWTH_FOLLOWUP_003.md","MIXED_COLLAR_BRIDGE_004.md","CORNER_NEGATIVE_CORRESPONDENCE_005.md","CORNER_ARC_EXTENT_ADDENDUM_006.md"]:
 newreads.append((P+"lanes/A/"+f,"FULL","Actual prior complete root read and final source synthesis"))
for f in ["SOURCE_FLUX_DRAFT_001.md","DECK_COCYCLE_005.md"]:
 newreads.append((P+"lanes/B/"+f,"FULL","Actual prior complete root read; signed periods and retained source terms"))
for f in ["SOURCE_BOUNDARY_ADVERSARIAL_001.md","X2_STRESS_AIRY_SCREEN_001.md"]:
 newreads.append((P+"lanes/C/"+f,"FULL","Actual prior complete root read; sole X2 method screen, author scope"))
for path in ["joined_scope/R2","collar_growth/R3","corner_scope/R2","defect_scope/R3","final_source_scope/R2","final_source_scope/R3"]:
 newreads.append((P+"reviews/"+path+"/FIRST_REPORT.md","FULL; truncated aggregates reread by explicit subranges","Root complete reconstruction after immutable first-report freeze"))
for rel,rng,use in newreads:
 entry={"round":"R003","role":"M","recorded_utc":now(),"range":rng,"actual_use":use,
        "time_note":"Consolidation of actual visible full/ranged readings; not a claimed original read timestamp",**info(rel)}
 with (ROOT/"runtime/M_READING_LEDGER.jsonl").open("a",encoding="utf-8") as f:f.write(json.dumps(entry,ensure_ascii=False)+"\n")
# Exact dependency boundary; old proofs are reuse.
rows=[
("R002-I-interface",REF+"R002/results/lanes/I/INTERFACE_CHECK.md","D0","Reuse, full proof","Analytic outer wall only; all resonant kernel; every integer b_m including fixed c0","Original smooth wall, actual q, unit p; no inner analyticity"),
("R002-I-source",REF+"R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md","D0","Reuse, full proof","Complete entire H,H# and V,V# with actual regular terms and logarithms","Only V on true exterior product; reflected phase not outgoing"),
("R002-M004",REF+"R002/results/math/M_GLOBAL_LOG_LIFT_004.md","D0","Reuse, full proof","Actual connected normalized S, canonical R, both source equalities","Conditional strict nesting; normalization proper, coordinates not assumed proper"),
("R002-N2b",REF+"R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md","D0","Reuse, full proof","Both mixed remainders, moving endpoints, full actual unwrapped integer","No analytic smooth-wall continuation; reflection swaps ordered endpoints"),
("R002-M008",REF+"R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md","D0","Reuse, full proof","Finite one-sided source regularity; physical diagonal barrier where qH!=0","No barrier at arbitrary off-diagonal point"),
("R001-B",REF+"R001/results/math/B/BOUNDARY_JET_PROOF_001.md","D0","Reuse, full proof","Fixed-real-phase actual wall normal finite order; analytic actual interior zero arc","No finite type for H or determinant on source torus"),
("A001",P+"lanes/A/BOUNDARY_MEASURE_001.md","D1","AUDIT_FINDING_ONLY R1/R2","Exhaustion probability, harmonic tests; direct Perron proof","Not identified with angular mu; no source-kernel UI"),
("M001",P+"math/M_ANGULAR_ARRIVALS_001.md","D1","AUDIT_FINDING_ONLY R1/R2","Actual finite angular arrival probability; no-growth genericity","Countable Q list; exceptional ends retained; Green period convention note"),
("B002",P+"lanes/B/SOURCE_ACTION_002.md","D1","AUDIT_FINDING_ONLY R2","Common actual primitive; full signed source action","Unknown real c_minus; no positivity"),
("M002",P+"math/M_ACTION_DECK_COCYCLE_002.md","D1","AUDIT_FINDING_ONLY R2","Exact quadratic actual action deck relation","Constants not known nonzero; no undamped averaged identity"),
("M003",P+"math/M_GENERIC_SOURCE_ARRIVALS_003.md","D1","AUDIT_FINDING_ONLY R2","Same angular marginal domination, nonatoms, generic actual source/diagonal avoidance","No global quantitative sublevel bound"),
("M004-new",P+"math/M_MIXED_COLLAR_004.md","D1","AUDIT_FINDING_ONLY R3","Fixed multiplicity-reducing F and genuine one-sided mixed collar","Actual fixed local integer, no physical wall crossing"),
("M005-v2",P+"math/M_CORNER_ORIENTATION_005_v2.md","D1","AUDIT_FINDING_ONLY R2_final/R3_final","Typical negative source orientation; fixed C2 graph, connected Lipschitz epigraph","Arbitrary contacts retained; no complete circle map; exact v2 only"),
("M006",P+"math/M_HARMONIC_DEFECT_006.md","D1","AUDIT_FINDING_ONLY R2_final/R3_final","D1-D5, same-angular-measure integer tail and Sigma concentration","Corner-only positivity is conditional; bind geometric dependency to M005_v2"),
("M007",P+"math/M_ISOLATED_SOURCE_BARRIER_007.md","D1","AUDIT_FINDING_ONLY R2_final/R3_final","Full-complex isolated joint zero => uniform local actual R; Jacobian bound","No assumption that actual common zeros are always isolated"),
("A003",P+"lanes/A/SOURCE_GROWTH_FOLLOWUP_003.md","D1","AUDIT_FINDING_ONLY R3 collar_growth","Complete four-term source product constant16; actual N=0 pointwise escape exclusion","Supplementary; fractional means for A exhaustion mu only"),
("A004",P+"lanes/A/MIXED_COLLAR_BRIDGE_004.md","D3","Author failed closure","q=Lq+2i Mprime retains full nonlocal remainder","No source vanishing/sign from mixed graph"),
("A005",P+"lanes/A/CORNER_NEGATIVE_CORRESPONDENCE_005.md","D2","Author only","Full endpoint/action cancellation; conditional closed negative-circuit obstruction","M005_v1 smooth wording not inherited; C2 first derivatives suffice; closed circuit unpaid"),
("A006",P+"lanes/A/CORNER_ARC_EXTENT_ADDENDUM_006.md","D2","Author only","Length restriction for an actually existing negative corner arc","Does not create arc through arbitrary contact set or close exceptional ends"),
("B005",P+"lanes/B/DECK_COCYCLE_005.md","D2","Author only","Actual source-loop deck coefficients","Ambient nontriviality not nonvanishing on selected S"),
("C-X2",P+"lanes/C/X2_STRESS_AIRY_SCREEN_001.md","D3","Author method screen","Nonzero actual force => affine Airy monodromy; same-data balance","R001 force identity reuse; no full X2 exclusion; no hidden-field identification"),
("M008-failed",P+"math/FAILED_COMMON_SOURCE_FACTOR_008.md","D3","Author failed closure","Entire Helmholtz/Herglotz does not alone ensure isolated joint zeros; factor K remains","Pure function diagnostic, not actual q or physical obstacle"),
("M009-failed",P+"math/FAILED_ENDPOINT_JET_BRIDGE_009.md","D3","Author failed closure","I=nH; full endpoint and n D H survive; high-order recurrence","No fixed-phase q flatness established"),
]
dep="# R003 逐项证明依赖\n\nCHECKPOINT。精确版本/范围如下；D0等是本表的迁移分类，不是证明等级。RETHLAS_VERIFIED 与 HORIZON_LEAN_VERIFIED 均未取得。完整原目标 UNRESOLVED，服务/形式化 NOT_COVERED。\n\n"
dep+="最终主链：原问题与 R002-I/source/M004/N2b/one-sided traces → M001 的特定角向 mu → M003 非原子性和 M004-new 固定 F → M005-v2 → M006；M007 的孤立零屏障只需同一连通 S、全局 R、两相完整源式和有限源连续性，结合 M006 前四节给非孤立尾部限制。A 的耗尽矩、N=0逃逸、条件回路、C应力及失败稿不承重 M006/M007。共同作用由 B002 保留为尚未产生矛盾的额外实际约束。\n\n"
dep+="| ID | 完整准确来源与 SHA256 | 状态 | 使用的准确条款 | 假设/边界 |\n| --- | --- | --- | --- | --- |\n"
manifest=[]
for ident,path,tag,status,clause,limit in rows:
 i=info(path);manifest.append({"id":ident,"transfer":tag,"status":status,"clause":clause,"scope":limit,**i})
 dep+=f"| {ident} | [{path}]({ROOT.as_posix()}/{path})；{i['sha256']} | {status} | {clause} | {limit} |\n"
dep+="\n原始源文献完整假设和实际阅读范围见 QUANTIFIER_AND_LITERATURE；主控和角色读取表是阅读证据，另一模型的 correct 标签不是证明。原 M005_v1 的 C-infinity 外延跳步已保留，v2不使用审查者补写的光滑延拓。M006的未加版本引用明确绑定表内 v2 hash。所有首次报告与新版本不互相自动继承。\n\n唯一第一未证箭头：完整原固定源的两相式、共同作用常数及同一实际 S 的耦合到达约束，推出一般 N2 的“正质量混合源端／非孤立共同源零点角点尾部”剩余情形不可能。\n"
write(P+"DEPENDENCIES.md",dep)
dump(P+"DEPENDENCY_MANIFEST.json",manifest)
transfer="# R003 读取与迁移表\n\nCHECKPOINT。本表定义：D0=已完整核对的原条款不变复用；D1=本轮已写完整推导且边界明确的新必要限制；D2=条件/作者研究，不能用于完整分支晋升；D3=已定位失败或不适用的推理；UNKNOWN=未读、未建立或不可观测。分类不替代独立审查等级。\n\n| ID/分类 | 来源 | 实际读取范围 | 改变与实际用途 |\n| --- | --- | --- | --- |\n"
for ident,path,tag,status,clause,limit in rows:
 transfer+=f"| {ident} / {tag} | {path} | 主控 FULL；作者稿另有原生全文 memory；源证明范围见读取表 | {clause}；{limit} |\n"
transfer+="\n| 项目 | 分类 | 处理 |\n| --- | --- | --- |\n| R002 L/FIRST_REPORT 与 ISOLATED_END_ADDENDUM | D0/范围读取 | 全文已读，仅划定孤立穿孔/审查范围；M007不假设所有端是穿孔 |\n| R001 ROOT_TWO_PHASE_CONTACT 与 ROOT_ERRATA | D0 | 全文读取；实际相位有限阶与隐藏流体边界按准确条款复用 |\n| Hardy source_scope 后续版本、M012/M013/M014 | UNKNOWN/NOT_USED | 未承重，不从摘要迁移 |\n| B/RADIAL_MECHANISM_STRESS_003 | D3/OUT_OF_SCOPE | 停止的辅助物理旁算；保留原件与纠正，不作数学依赖或进展 |\n| reviewer-authored smooth extension | D2/NOT_USED | 独立于冻结首报保存；未自审晋升 |\n| R001早期缺失明文、R002 dispatch013差异/L通知缺失 | UNKNOWN/历史保留 | 不补造、不改写 |\n| 当前 provider backend权重或取消回执 | UNKNOWN | 只报告实际 native model/effort 和 collaboration工具返回 |\n\n主控实际读取的晚期合并记录追加于 runtime/M_READING_LEDGER.jsonl，标明记录时间不是虚构的原阅读时间。检索请求、真实返回与证明全文均另存原生 memory/公开证据，不记录私有推理载荷。\n"
write(P+"TRANSFER_LEDGER.md",transfer)
# Assemble immutable full proof parts; no rewriting or shortened proof substitutes.
parts=[
(REF+"R001/results/math/B/BOUNDARY_JET_PROOF_001.md","D0 exact original-wall foundation"),
(REF+"R002/results/lanes/I/INTERFACE_CHECK.md","D0 exact analytic outer wall and full source sequence"),
(REF+"R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md","D0 complete actual source"),
(REF+"R002/results/math/M_GLOBAL_LOG_LIFT_004.md","D0 actual component and logarithm"),
(REF+"R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md","D0 full source jumps"),
(REF+"R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md","D0 one-sided source regularity and scoped diagonal barrier"),
]
for f,scope in [
("lanes/A/BOUNDARY_MEASURE_001.md","Scoped exhaustion measure; distinct from angular mu"),
("math/M_ANGULAR_ARRIVALS_001.md","Scoped angular measure; exact original frozen text, period convention in ROOT_ADJUDICATION"),
("lanes/B/SOURCE_ACTION_002.md","Scoped common action"),
("math/M_ACTION_DECK_COCYCLE_002.md","Scoped deck relation"),
("math/M_GENERIC_SOURCE_ARRIVALS_003.md","Scoped same-angular genericity"),
("math/M_MIXED_COLLAR_004.md","Scoped mixed collar"),
("math/M_CORNER_ORIENTATION_005_v2.md","Final reviewed C2 version"),
("math/M_HARMONIC_DEFECT_006.md","Final reviewed same-angular defect; geometric reference binds preceding v2"),
("math/M_ISOLATED_SOURCE_BARRIER_007.md","Final reviewed global isolated-source barrier"),
("lanes/A/SOURCE_GROWTH_FOLLOWUP_003.md","Supplementary scoped reviewed source growth"),
("lanes/A/MIXED_COLLAR_BRIDGE_004.md","Author failed bridge; not a main theorem premise"),
("lanes/A/CORNER_NEGATIVE_CORRESPONDENCE_005.md","Author conditional result, not independently promoted"),
("lanes/A/CORNER_ARC_EXTENT_ADDENDUM_006.md","Author conditional arc result, not a main theorem premise"),
("lanes/B/DECK_COCYCLE_005.md","Author additional source formula"),
("lanes/C/X2_STRESS_AIRY_SCREEN_001.md","Author sole X2 failed mechanism"),
("math/FAILED_COMMON_SOURCE_FACTOR_008.md","Author intermediate function diagnostic only"),
("math/FAILED_ENDPOINT_JET_BRIDGE_009.md","Author failed actual endpoint-jet bridge"),
]:
 parts.append((P+f,scope))
parts.append(("data/cb2d/CB2D-R001-20261016.md","ORIGINAL COMPLETE TARGET — UNRESOLVED, exact original bytes"))
intro="""# CB2D-R003 完整证明与失败稿逐字节汇编

CHECKPOINT。这是成熟必要限制及其依赖/失败尝试的完整汇编，不是原完整 CB2D 的证明或已验证 blueprint。准确作用域、审查和第一未证箭头见 RESULT、NEW_RELATION、DEPENDENCIES、ROOT_ADJUDICATION。原始目标原字节置于最后；其证明仍未完成。各历史/作者部件自带时间性状态，最终当前状态由上述准确哈希裁定，不改写原件。

每部件的原始全部字节直接拼接；标题和边界标记由汇编器额外插入。PROOF_MANIFEST.json 记录偏移、长度和哈希，可以独立逐字节验证。早期原文中的“pending”保留为历史状态。B 的停止辅助物理旁算不进入证明汇编。

"""
buf=bytearray(intro.encode("utf-8")); pm=[]
for ix,(path,scope) in enumerate(parts,1):
 b=(ROOT/path).read_bytes()
 header=f"\n\n---\n\n# 部件 {ix}: {path}\n\n作用域：{scope}\n\n<!-- BEGIN EXACT ORIGINAL BYTES -->\n\n".encode()
 buf.extend(header);offset=len(buf);buf.extend(b)
 pm.append({**info(path),"offset":offset,"scope":scope})
 buf.extend(b"\n\n<!-- END EXACT ORIGINAL BYTES -->\n")
compiled=bytes(buf)
(R/"PROOF.md").write_bytes(compiled)
for p in pm:assert compiled[p["offset"]:p["offset"]+p["bytes"]]==(ROOT/p["path"]).read_bytes()
dump(P+"PROOF_MANIFEST.json",{"assembled_at_utc":now(),"terminal_verdict":"CHECKPOINT","original_target_sha256":sha((ROOT/"data/cb2d/CB2D-R001-20261016.md").read_bytes()),"compiled_sha256":sha(compiled),"compiled_bytes":len(compiled),"all_parts_exact":True,"parts":pm})
# Freeze source and launch evidence snapshots rather than hashing future supervisor updates as immutable.
E=R/"evidence";E.mkdir(exist_ok=True)
for name in ["ACTIVATION_BINDING.json","CHILD_MODEL_RECEIPTS.json","MEMORY_INIT_RESPONSE.json","DISPATCH_LEDGER.jsonl","M_READING_LEDGER.jsonl"]:
 (E/name).write_bytes((ROOT/"runtime"/name).read_bytes())
dump(P+"evidence/SNAPSHOT.json",{"captured_at_utc":now(),"files":[info((E/n).relative_to(ROOT).as_posix()) for n in ["ACTIVATION_BINDING.json","CHILD_MODEL_RECEIPTS.json","MEMORY_INIT_RESPONSE.json","DISPATCH_LEDGER.jsonl","M_READING_LEDGER.jsonl"]],"note":"Actual local native evidence; provider weights UNKNOWN; supervisory live files may later update."})
progress=f"""# R003 live progress

Recorded UTC: {now()}; T0=2026-10-16T11:20:10Z; HARD_END=2026-10-16T15:20:10Z unchanged.

- Same native main and problem memory confirmed in R003 workspace. Initial authors A/B/C were dispatched with saved complete visible prompts and actual launch evidence.
- The approximately 80-minute mathematical synthesis is preserved as SYNTHESIS_001.
- Main derived M006 bounded-resolvent harmonic defect, exact integer-tail constant and actual two-source sublevel restriction.
- Main derived M007 global path-to-anchor isolation barrier and differentiated source Jacobian bound.
- A's complete endpoint/action calculation does not yield positive variation; conditional negative circuit still needs legal closure.
- Main completed materially different common-factor/Herglotz diagnostic M008 and the actual SUP011 endpoint-jet probe M009. The latter retains n D H and every nonlocal/endpoint term.
- R2 and R3 independently froze exact final source-scope first reports. Both reconstruct only scoped necessary restrictions; full N2/X2 and target remain unresolved.
- Preparing exact-byte PROOF compendium, dependencies and stop evidence. No whole-proof verifier or Horizon call; no Git/Goal action.
"""
write("runtime/PROGRESS.md",progress)
print(json.dumps({"utc":now(),"parts":len(pm),"compiled_bytes":len(compiled),"compiled_sha256":sha(compiled),"dependency_rows":len(rows),"new_read_records":len(newreads)},ensure_ascii=False))

