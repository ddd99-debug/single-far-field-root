from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
assert (ROOT/'results/frozen/MAIN_005/FROZEN_MANIFEST.json').is_file()
specs=[
('MAIN_001','PERSONAL_DERIVATION_001.md','原始主控001，修订前版本保留，不作为最终采用版本','AUTHOR_RESEARCH / SUPERSEDED_BY_V2'),
('MAIN_001','PERSONAL_DERIVATION_001_v2.md','原共振源、齐次迹阻碍、完整Gram与强迫；无源排除','D / AUTHOR_RESEARCH'),
('A_001','PERSONAL_DERIVATION_001.md','真实环域的限定混合端点与完整源切口；另有平面提升强迫','D；仅指定部分获C002检查'),
('B_001','PERSONAL_DERIVATION_001.md','实际路径、反射、绕数与原平面微分测试的核','D / AUTHOR_RESEARCH'),
('C_001','PERSONAL_DERIVATION_001.md','真实比较域谱/源能量与隐藏流体的直接机制','D / AUTHOR_RESEARCH'),
('C_001','CGO_DISK_COUNTERTEST_001.md','原单位平面实际圆场检验候选增长下界；不是等数据对','D / AUTHOR_RESEARCH'),
('C_001','POSITIVE_SOURCE_ENERGY_001.md','正源能量保留完整相容项，未得矛盾','D / AUTHOR_RESEARCH'),
('MAIN_002','PERSONAL_DERIVATION_002.md','第二次合流、完整双点配对及抽象单列反检验','D / AUTHOR_RESEARCH'),
('MAIN_002','ACTUAL_OVAL_COVARIANCE_002.md','固定k实际外壁单源矩高振荡数学检验极限','D；获新R1限定AUDIT_FINDING_ONLY'),
('A_002','PERSONAL_DERIVATION_002.md','非局部Cauchy校正、曲率强迫与薄管补偿','D / AUTHOR_RESEARCH'),
('B_002','PERSONAL_DERIVATION_002.md','完整乘积体项、源整数二次项及共端点抵消','D / AUTHOR_RESEARCH'),
('C_REVIEW_002','FIRST_REPORT_002.md','非作者对A001指定端点公式的真实首报','AUDIT_FINDING_ONLY；须连同措辞附记'),
('C_REVIEW_002','FIRST_REPORT_SCOPE_NOTE_002.md','将检查者自己的iff改为充分范围；原首报不改','SCOPE_CLARIFICATION'),
('C_REVIEW_002','PERSONAL_DERIVATION_002.md','A001限定重建；检查者新增C9未独立再审','SCOPED_RECONSTRUCTION'),
('MAIN_003','PERSONAL_DERIVATION_003.md','反射双端点到物理芽、完整源边界与残余','D / AUTHOR_RESEARCH；跳向约定见MAIN004'),
('A_003','PERSONAL_DERIVATION_003.md','实际源面到达、全Phi加权表示和端点项','D / AUTHOR_RESEARCH'),
('B_003','PERSONAL_DERIVATION_003.md','固定根运输、横截源极限、真实q配对及根返回圈','D；获新R2限定AUDIT_FINDING_ONLY'),
('C_003','PERSONAL_DERIVATION_003.md','不同根开路径、完整原源与条件分片预算','D / AUTHOR_RESEARCH'),
('MAIN_004','PERSONAL_CONFLUENCE_004.md','三种源表达差2U、单圈iB、分片方向与实际再攻击','D / AUTHOR_RESEARCH'),
('R1_COVARIANCE_REVIEW_004','FIRST_REPORT_004.md','新非作者R1的不可回写首报','AUDIT_FINDING_ONLY'),
('R1_COVARIANCE_REVIEW_004','PERSONAL_RECONSTRUCTION_004.md','单源矩极限重建；新增细节不自动获再审','SCOPED_RECONSTRUCTION'),
('R2_TRANSPORT_REVIEW_004','FIRST_REPORT_004.md','新非作者R2的不可回写首报','AUDIT_FINDING_ONLY'),
('R2_TRANSPORT_REVIEW_004','PERSONAL_RECONSTRUCTION_004.md','固定分支运输与完整源端点的条件重建','SCOPED_RECONSTRUCTION'),
('R2_TRANSPORT_REVIEW_004','REVIEWER_SUPPLEMENT_004.md','不同根及非横截路径反检验，审查者新增','D / REVIEWER_ADDITION_NOT_INDEPENDENTLY_REVIEWED'),
('MAIN_005','FINAL_MATHEMATICAL_ADJUDICATION_005.md','原main对实际后到首报的最终数学裁决','FINAL_ADJUDICATION_NOT_NEW_INDEPENDENT_REVIEW')]
rows=[]
for stage,name,scope,status in specs:
 p=ROOT/'results/frozen'/stage/name;b=p.read_bytes()
 rows.append({'stage':stage,'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'scope':scope,'status':status})
meta={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'note':'Canonical locations only. Later stage snapshots retain earlier identical files; their copies do not count as new proofs. All ancillary artifacts remain in per-stage FROZEN_MANIFEST.','proofs':rows}
with (ROOT/'PROOF_INVENTORY.json').open('x',encoding='utf-8') as f:json.dump(meta,f,ensure_ascii=False,indent=2);f.write('\n')
lines=['# R009 证明与审查清单','','本表是索引，不从文件数或hash推出数学验收。完整字节绑定见 PROOF_INVENTORY.json；每阶段的全部正文、失败、读取账本、依赖及接口返回由其 FROZEN_MANIFEST.json 索引。后续快照中重复的旧文件不算新增证明。','','| 冻结对象 | 范围 | 状态 |','|---|---|---|']
for x in rows:lines.append(f"| [{x['stage']}/{Path(x['path']).name}]({x['path']}) | {x['scope']} | {x['status']} |")
lines+=['','R005 C、R007局部继续及R008两项限定结论按原固定版本和准确审查范围引用，见 DEPENDENCIES.md。没有新完整M/N2、X2或原题blueprint；现有检查不构成同一完整分支的两份新非作者全链重建。','', '外层主控读取证据见 results/coordinator/READ_LEDGER_*.json。原生可见提示词、派发、真实thread.started/turn.completed及传输逐字节核对见 runtime/dispatches。私有会话推理未导出；原始CLI日志本地保留并由 delivery/FINAL_MATH_LOCAL_RAW_INDEX.json 定位。','']
with (ROOT/'PROOF_INVENTORY.md').open('x',encoding='utf-8') as f:f.write('\n'.join(lines))
print(json.dumps({'canonical_proof_and_review_objects':len(rows)}))
