from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
stages=['MAIN_002','A_002','B_002','C_REVIEW_002']
for stage in stages:
    c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'))
    assert c['exit_code']==0 and c['final_exists']
    assert (ROOT/'results/frozen'/stage/'FROZEN_MANIFEST.json').exists()
assert not (R/'THIRD_STAGE_PREPARATION.json').exists()
oldpaths=['research/CB2D_UNIQUENESS/rounds/R004/results/lanes/B/MIXED_ACTION_FULL_SOURCE_001.md',
 'research/CB2D_UNIQUENESS/rounds/R004/results/lanes/R004_C_ADVERSARIAL_SOURCE/C_MIXED_ACTION_CHECK_004.md',
 'research/CB2D_UNIQUENESS/rounds/R004/results/math/M_CURVED_REFLECTION_DEFECT_003.md',
 'research/CB2D_UNIQUENESS/rounds/R004/results/math/M_FAILED_PHYSICAL_JET_TRANSFER_004.md']
old=[]
for p in oldpaths:
    b=subprocess.check_output(['git','show','a1d964c5e2ee721773036874f0d5c653997bcc5d:'+p],cwd=REPO)
    assert b==(REPO/p).read_bytes(),'Do not silently change old-source version'
    old.append((p,b))
deliveries=[]
for role in ['main','A','B','C']:
    work=ROOT/'native'/('generation' if role=='main' else role)
    own={'main':'MAIN_002','A':'A_002','B':'B_002','C':'C_REVIEW_002'}[role]
    for stage in stages:
        if stage==own:continue
        src=ROOT/'results/frozen'/stage;dst=work/'input/round3'/stage
        assert not dst.exists();shutil.copytree(src,dst)
        deliveries.append({'role':role,'stage':stage,'path':'input/round3/'+stage,
         'manifest_sha256':hashlib.sha256((src/'FROZEN_MANIFEST.json').read_bytes()).hexdigest()})
    for name in ['INTERFACE_CANDIDATE_003.md','COORDINATOR_SOURCE_SCREEN_002.md']:
        src=ROOT/'input'/name;dst=work/'input/round3'/name
        dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes())
    rows=[]
    for p,b in old:
        dst=work/'input/round3/historical'/Path(p).name;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(b)
        rows.append({'source_ref':'a1d964c5e2ee721773036874f0d5c653997bcc5d','source_path':p,'path':'input/round3/historical/'+Path(p).name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
    (work/'input/round3/HISTORICAL_BINDING.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')

common=f'''这是同一 CB2D-R009 的第三次聚焦实质子回合，不是新轮/恢复轮。activation={clock['activation_id']}，T0={clock['t0_utc']}，绝对HARD_END={clock['hard_end_utc']}，不得重置。原二维main/problem/Goal和全部物理约束不变。只在自己R009工作区写新的003文件；已有001/002和冻结首报不改。不要启动子模型/子agent/验证器，不操作Goal/Git/服务/权限，保持requested gpt-6-astra/ultra，后端权重UNKNOWN。本回合不做memory初始化/搜索重试、不给旧R008补记录、不换通道；数学文件保存不声称native memory成功。

第一、二次实际计算已经都给D级，没有M/N2/S完成。A002已经完成非局部Cauchy校正本身、完整曲率强迫、薄管截断补偿，因此不能再把“尝试非局部反射”作为一项尚未计算的计划。B002已完成双点乘积体项/源弧二次整数/共端点三重抵消。主控002的抽象算子反检验不是原物理实例；另外的ACTUAL_OVAL_COVARIANCE_002.md给原外壁实际单源矩的固定k数学测试极限 -(1/4) integral q_+ |chi|^2，需全文核对其证明和作者范围，不把它当已审源排除。外壁零式的双源乘积为零不迫此单源矩为零。C_REVIEW_002只有A001限定D级非作者检查；其FIRST_REPORT_SCOPE_NOTE修正检查者自己的“当且仅当”措辞，检查者新增C9未再独立审查。

本次集中一个具体跨稿新入口。请全文读input/round3/INTERFACE_CANDIDATE_003.md（外层尚未验证的建议，不是结论），再全文读本职责承担的A002/B002原证明和准确范围。它要检验的是原S反射点sigma(s)是否提供A002缺失的另一个逆端点，并通过实际路径delta=(sigma alpha)逆*alpha把局部Cauchy式合法接到物理内壁。存在端点/存在路径不等于原物理芽相同、无周期或全局H2。若能支付，必须马上用完整原源计算边界迹/跳跃，争取不相容；不要把局部继续本身当默认终点。

沿用原k,d、单位p及其真实共轭相、两张完整原壁q、全部E/Ec/J/log余项、实际层/END/源弧、所有共振核、隐藏流体和原S/原mu。不能构造辅助入射物理匹配、自由密度或参数优化；反检验只针对明确的抽象推断。R005 C和R008所有限定范围不提升。任何达到/继续不改原mu。

input/round3/historical 是按固定数学基线原字节复制的R004旧作用量及曲面反射诊断；按实际承重读，避免重得旧作用常值、曲率链式法则或特征边界障碍后声称新结果。已有同上下文全读且hash相同可复用，账本区分，不让每人通读八轮。

建议30–50分钟给实际推导检查点，不等待建议时长用满；本返回不结束整轮。保存PERSONAL_DERIVATION_003、RESULT_003、READ_LEDGER_003、STATE_DELTA_003、DEPENDENCY_GRAPH_003、CHECKSUMS_003及真实失败式。明确新增信息作用于哪个实际对象、哪些路径/物理边界/原源量已经支付、哪一步仍未证。主目标还是完整M/N2或实际类排除；D级须照实。没有完整原题blueprint不调用整题服务。全M/N2候选才由外层安排两位全新非作者全链重建。

'''
specific={
'main':'''你是原UUID数学main，必须亲自完成第三次跨稿推导。先全文读A002、B002、C的FIRST_REPORT_002+SCOPE_NOTE+本次承担的重建，以及自己002，写准确差分。候选delta是新可检验连接，不是让你等待作者答案。你独立验证Cauchy积分在两端分别满足z=Z与w=W时的PDE、移动端点和沿物理路径z(alpha)的芽粘合；尤其检验物理内壁极限是否保留全部原源跳跃。

若可得到原平面校正的具体物理内壁值，立即计算它与原q_-两相的关系、路径改变的周期、外壁实际源/强迫投影。必须判断这是否超出原零式/Green平衡；不要先假设全内壁覆盖或g_-=0。若该路径连接不合法，给最小失败点，并亲自计算合法替代所留下的源项。A主攻实际运输与源端点，B主攻原平面迹及同源配对，C独立攻击最脆弱的域/周期/源实现步骤。你仍亲自合成，不能以作者返回或C无新错误决定整轮停止。最后给数学上的一项继续/冻结决定及理由；若还有具体可执行的新输入，明确它，不能只列“需要源排除定理”。''',
'A':'''你主攻实际运输和物理内壁到达。你的A002已把局部非齐次修正写清；现在全文读B002的实际反射、路径、源参考部分及本次候选，核对需要的旧B001路径全文可按hash复用。请独立检查delta=(sigma alpha)逆*alpha从sigma(s)到s是否足够构造一个以物理对角为目标的Cauchy芽，而不要求同一局部phi逆越过全域。

重点证明或否定：沿alpha投影到真实内外域的路径上，Riemann积分芽连续粘合并等于原U；到有限层Delta非零collar时如何取端点极限。必须完整代入(1.4)/(1.5)/(1.6)实际源，保留移动端点i f/(2tau)、实际整数和源壁跳跃。可以使用你已经支付的局部解析继续，但不能预设physical-diagonal点属于原S的同一个零分支。若得到一个新的实际边界关系，写出它如何进入原固定源排除；若仍自动，计算完其抵消。不要重写002的曲率首项或一般Cauchy公式作为本回合主交付。''',
'B':'''你主攻原固定平面的具体内壁迹及非局部同源约束。全文读A002（包括完整Cauchy公式和未付物理内壁端点）以及本次候选。你的B001/B002真实反射/路径账本按相同hash复用。独立推导或否定候选 R_epsilon P_epsilon=P_epsilon+integral_delta P_epsilon J(eta_epsilon dw-lambda_epsilon dz)，逐步保留端点。普通平面Cauchy一形式是否在整个产品闭合，与反射差形式在S上可能有周期，必须分开证明。

如果该式合法支付实际内壁一个开弧上的分支值，则用原q_-/barq_-和第二真实壁实际计算，而不是把分支值假设为零或改成模平方。检查delta不同选择、源面穿越、固定END与整数修正如何进入这一原源配对。不能把开弧扩为整内壁，也不能以全壁Green等式代替缺少的局部源限制。目标是得到能够否定真实有限层collar的新输入；失败也要给具体完整残余。不要重复002的乘积核预算、再增加同源矩的名称，或另造辅助物理散射。''',
'C':'''你对这一尚未成熟的跨稿候选作独立反攻击和数学推导；这不是正式验收，也不把你新增的证明记为已独立审查。先全文读A002、B002中实际路径/反射部分（必要时补B001路径全文），以及候选说明。C002对A001的已冻结范围保持不动。

最脆弱的环节是：两个不同投影分支上的实际端点能否通过delta得到同一个原物理芽，而不暗用全局单值反射、proper或无周期。请自己计算参数依赖的Riemann积分、沿z(alpha)的局部重合、源边界极限和可能的周期。若发现反例，仅针对明确抽象断言且不改变原q做物理匹配；不能用非物理模型否定原实际源结论。若它成立，也要继续检查到物理内壁的值是否只是旧U=0的重表示，以及原平面校正的值是否还含未消源项。给精确首个缺口或一个限定证明，随后检验这个限定关系对源不相容有何实际用处。不要因A001已审无误就结束本研究，也不重审旧网络/控制事故。'''
}
rows=[]
for role,body in specific.items():
    stage={'main':'MAIN_003','A':'A_003','B':'B_003','C':'C_003'}[role]
    p=ROOT/'input/prompts'/f'{stage}.md'
    with p.open('x',encoding='utf-8') as f:f.write(common+body+'\n')
    rows.append({'role':role,'stage':stage,'path':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':clock['activation_id'],'saved_before_dispatch':True,'roles':rows,'deliveries':deliveries,'candidate_status':'UNVERIFIED; no implicit acceptance','candidate_sha256':hashlib.sha256((ROOT/'input/INTERFACE_CANDIDATE_003.md').read_bytes()).hexdigest()}
(R/'THIRD_STAGE_PREPARATION.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'roles':rows,'delivery_count':len(deliveries)},ensure_ascii=True))
