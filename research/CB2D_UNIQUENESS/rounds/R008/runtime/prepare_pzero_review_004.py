from pathlib import Path
import datetime, hashlib, json, shutil

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'runtime'; N=ROOT/'native/R2'; stage='R2_PZERO_REVIEW_004'
c=json.loads((R/'dispatches/B_SINGULAR_002/COMPLETION.json').read_text(encoding='utf-8'))
assert c['exit_code']==0 and c['final_exists']
src=ROOT/'results/frozen/B_SINGULAR_002'; dest=N/'input/frozen_B002_R008'
assert src.is_dir() and not dest.exists()
shutil.copytree(src,dest)
refs='data/cb2d/CB2D-R001-20261016.refs'
source_refs=ROOT/'native/B'/refs; target_refs=N/refs
copied=[]
for sub in ['R007/results/frozen/R1_CONTACT_001','R007/results/frozen/C_REFERENCE_003']:
    for p in (source_refs/sub).rglob('*'):
        if not p.is_file(): continue
        q=target_refs/p.relative_to(source_refs)
        if q.exists(): assert q.read_bytes()==p.read_bytes(),q
        else:
            q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(p.read_bytes())
            copied.append({'path':q.relative_to(N).as_posix(),'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'bytes':q.stat().st_size})
targets={}
for name in ['OPEN_P_ZERO_THEOREM_002.md','SINGULAR_REACH_RESIDUAL_002.md','ANTECEDENTS_AND_SCOPE_002.md']:
    p=dest/name; targets['input/frozen_B002_R008/'+name]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
lines='\n'.join(f'- {p}: SHA256={a["sha256"]}, bytes={a["bytes"]}' for p,a in targets.items())
prompt=f'''同一二维 R008 原生 R2，RH_MODE=AUDIT_RH；本次是一个新局部对象的非作者完整重建。你自己的 MAIN001 首报和补记已封存，不修改或扩张其范围。你未参与本次矩阵候选或 B002 作者证明；不要读别的新审查意见。

保持 problem_id=cb2d/CB2D-R001-20261016、原 main/Goal、activation=CB2D-R008-20261019T012024Z-5719b519。T0=2026-10-19T01:20:24.343136Z，HARD_END=2026-10-19T07:20:24.343136Z，不补时或新建身份。先核对现有绑定/用户恢复授权。gpt-6-astra/ultra，后端身份 UNKNOWN；只读写本 cwd，同 problem 原生 memory；不启动模型、子 agent、Goal、Git、服务、整题验证、账户收费或权限操作。保留 UNIQUENESS_ONLY 和原固定单位平面波，不开物理旁算。

精确对象：
{lines}

完整核验冻结包及其 RESULT、读取表、后到来源补记。完整重建正文，不继承任何作者/旧审查标签。原 R007 final A004 已有 open P=0 的二阶公式，且其旧定理还假设整个 open Delta=0 和相位非退化；新候选可能的增量仅为用 C_1(Y)=C_1,1(Y)=0 的全矩阵去掉那些额外前提。不能把旧导数公式或标准 Picard/Schwarz 推论说成首次发现或新全局源估计。

检查开放 P=0 命题的全部链：完整原参考 Xcal、两相 J/E/Ec/log/真实整数；fixed-END P 导数 dot P=F_1,11+kappa rho L_1；全矩阵 [[C_1,1,C_1,2],[C_1,11,C_1,12]] 和 r=(-L_2,kappa(Y_2-z)L_2)；初始行列式 -bar A overline(F_1,11)；二阶/三阶评价在固定 bidisk 的界；边界初值 Picard、整个实际开弧上的迹唯一性、正确侧 Schwarz、两相恢复、原 q/bar q 及物理两臂运输。特别查 C_2(Y)=0 是在实际匹配后恢复，不能声称任意邻近状态自动保持；ph 的体强迫、原环域场和外壁内零场不得混淆。

还须独立重算其一般奇异邻域失败式：M dot Y=r+(0,dot bar P)、第二相投影 0=R_2+(delta/s)dot bar P、实际 N=delta Q 仅是迹恒等式、比较式积分分部后的瞬时系数 Dchi[Hcal]=1。判断作者是否准确保留缺口，是否仍偷偷由正测度零集推整弧。若这些只是标准推论，应按原样记录而非源排除。检查旧 cubic 的固定历史意义，不自动推广到移动全历史。

需要的旧完整正文与精确首报在 data/cb2d/CB2D-R001-20261016.refs 内。可复用你实际已全文读且 hash 未变的正文账本；新承重全文必须读。两份旧参考/运输报告已按 B 来源补件复制，字节若已存在只核对不覆盖。仍缺的前件请准确列出，不能从标签继承。

若发现断裂，先冻结第一处、受影响结论和需要的改证；任何你新增修补另编号且未审，不混入接受。否则给完整独立重建与精确量词。此对象不是一般奇异正质量排除、完整 M/N2 或 X2，更不是原题 blueprint。证据最多 AUDIT_FINDING_ONLY，交原主控裁决。

只在 results/R008_R2/PZERO_AUDIT_002/ 新增不可覆盖 FIRST_REPORT_002.md、独立重建、REVIEW_SCOPE_002、BINDING_002、READ_LEDGER、依赖图、RESULT、hash 和真实 native 返回。建议按实际完成 30–55 分钟，不凑时长；子返回不结束 R008。
'''
p=ROOT/'input/prompts'/f'{stage}.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':stage,'targets':targets,'source_supplements':copied,'prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'prompt_bytes':p.stat().st_size,'native_session':json.loads((R/'sessions/R2.json').read_text(encoding='utf-8')),'not_dispatched_by_this_script':True,'complete_M_or_N2':False}
(R/'PZERO_REVIEW_PREPARATION_004.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
