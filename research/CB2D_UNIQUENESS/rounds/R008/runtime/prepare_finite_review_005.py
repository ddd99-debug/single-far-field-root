from pathlib import Path
import json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';N=ROOT/'native/R1'
stage='R1_FINITE_REVIEW_005'
c=json.loads((R/'dispatches/MAIN_003/COMPLETION.json').read_text(encoding='utf-8'))
assert c['exit_code']==0 and c['final_exists']
sources={'MAIN_003':'frozen_MAIN003_for_finite','A_RESUME_003':'frozen_A004_for_finite'}
for name,destname in sources.items():
    source=ROOT/'results/frozen'/name;dest=N/'input'/destname
    assert source.is_dir() and not dest.exists();shutil.copytree(source,dest)
targets={}
for rel in ['frozen_MAIN003_for_finite/PERSONAL_DERIVATION_003.md','frozen_MAIN003_for_finite/LATE_INPUT_ADJUDICATION_003.md','frozen_A004_for_finite/A004_FULL_DERIVATION.md']:
    p=N/'input'/rel;targets['input/'+rel]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
target_text='\n'.join(f"- {p}: SHA256={a['sha256']}, bytes={a['bytes']}" for p,a in targets.items())
prompt=f'''同一 R008 原生 R1 的新非作者限定审查，RH_MODE=AUDIT_RH。你此前 MAIN001 下界首报已冻结，保持原件；本次不改其范围，也不是给那份首报补造结论。本次没有参与下面的新角点或临界集组合的作者工作。不读取 C 对当前 A004 的新审查或其他新审查意见，独立重建这份新对象。

原 problem_id=cb2d/CB2D-R001-20261016；原 main、problem、Goal 不变。核对原授权/PROJECT_BINDING/RUN_CLOCK，继续 activation=CB2D-R008-20261019T012024Z-5719b519，T0=2026-10-19T01:20:24.343136Z，HARD_END=2026-10-19T07:20:24.343136Z。不补时、不创建身份。gpt-6-astra/ultra，后端身份 UNKNOWN。只读写本工作区，native memory 同 problem；不启动模型/子 agent/验证器/Goal/Git/服务/收费/权限操作。UNIQUENESS_ONLY，无辅助入射或物理匹配。

精确审查对象（三件一起，不能只审最后的标准推论）：
{target_text}

核验两个完整冻结包。完整读取上述三篇、当前 RESULT/CONFLUENCE_v2 和实际读取/状态/依赖表。主文旧状态叙述按后到 LATE_INPUT 补充读取；原字节保持不回填。本次要核查的成熟限定作者链是：当前 A004 的同一 S 正规有限角点高层排除，接上 MAIN003 §2 的离散 critical-set 首退出，从而推出对每个有限 B，原 S 上 max(|z|,|w|)<=B 时 R 有界；并核查其对原 good arrival 的有限基底加权尾结论(2.3)。这不是完整 M/N2，也不是新全局 proper 投影或全局有限层数。

完整重建实际承重证明，不借你旧 MAIN001 标签或其他报告：A004 的真实路径出口->实际整区间->一个解析源点->完整单源面比较->Delta 分叉->固定原平面相位->旧 OPEN/P!=0 历史定理->实际 q/bar q 解析；随后重新证明整个 Z={{H=H#=0,H_z H_w=0}} 局部离散，含 H 重复因子、特征线/交换反射与 Goursat 复发；最后逐一检查 SAME S 的球面首退出极限。不要把旧物理对角障碍用于离对角点。

实际前件在 refs 中：原全源/M004/N2b/M008单侧正则性，R005 MIXED_FINITE_FIBERS_003 和 M006_MIXED_HIGH_SHEET_COMPACTNESS，R007完整参考/两臂运输/B002/B003/旧A004及精确历史首报。已在你自己上下文完整读过且当前 hash 未变的正文可据实际账本复用；新承重全文必须读完。新A004的密度 addendum、MAIN003 critical连接都没有继承独立接受。R005 C十九前件不作此有限基底定理前件，不重新全面建库。

重点挑战：实际第一方程图是否保持原分量/正规化/整数；路径是否漏出口；固定源点后所比较的是沿原图传播的 s_j* 而非原始聚点自己移动；单侧C-infinity参考在整个球面/角点是否一致有界；整个critical集是否真无曲线成分及无有限积聚；原 normalization的内部proper性是否被误用成坐标proper；退出路径上的L0/n是否真的同一；有限S点界到实际到达边值及加权积分的传递是否付清。保留完整两相、原 q、全部原壁、E/Ec/J/log、源余项、实际层数、共振核和隐藏流体。

主文 §§3–4、§7 的两条无穷源攻击可只作为明确未付尾估计与范围核对，不把所有环域公式自动登记为本次独立验收。完整 M/N2/X2/原题和无穷加权尾都不是所审定理；ordinary corner nullity不随之而来。不得将只剩无穷加权支持解释为它的质量已零。

若发现第一断裂，给准确位置、实际缺口、影响及是否需要作者改证。若未发现，给完整独立重建、精确量词和未覆盖范围，不能仅说同意。你的新修补另编号未审，不改作者字节，不混入首报接受。不要宣称新颖性或外部 correct/Lean。

在 results/R008_R1/FINITE_BASE_AUDIT_002/ 保存不可覆盖 FIRST_REPORT_002.md、REVIEW_SCOPE_002.md、BINDING_002.json、完整独立重建、READ_LEDGER_002、依赖图、RESULT_002、hash和实际native返回。证据等级至多 AUDIT_FINDING_ONLY；仅原主控裁决采用。建议 35–65 分钟按实际完成；不凑时长，返回不结束整轮。没有完整原题 blueprint，不提交整题验证服务。
'''
p=ROOT/'input/prompts'/f'{stage}.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
record={'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'R1','stage':stage,'targets':targets,'prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'prompt_bytes':p.stat().st_size,'native_session':json.loads((R/'sessions/R1.json').read_text(encoding='utf-8')),'independence':'No current C/A004 review imported','whole_M_or_N2_review':False,'not_dispatched_by_this_script':True}
(R/'FINITE_REVIEW_PREPARATION_005.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
