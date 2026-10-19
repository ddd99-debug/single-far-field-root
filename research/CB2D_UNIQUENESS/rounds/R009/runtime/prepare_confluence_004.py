from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';WORK=ROOT/'native/generation'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
dest=WORK/'input/confluence4';assert not dest.exists();dest.mkdir()
rows=[]
for stage in ['A_003','B_003','C_003']:
 c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'));assert c['exit_code']==0 and c['final_exists']
 for name in ['PERSONAL_DERIVATION_003.md','RESULT_003.md','READ_LEDGER_003.json','FROZEN_MANIFEST.json']:
  src=ROOT/'results/frozen'/stage/name;b=src.read_bytes();p=dest/stage/name;p.parent.mkdir(exist_ok=True);p.write_bytes(b)
  rows.append({'source':src.relative_to(ROOT).as_posix(),'delivered':p.relative_to(WORK).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
for name in ['EXTERNAL_SCOPE_SCREEN_003.md','COORDINATOR_DERIVATION_003_PRELIM.md']:
 src=ROOT/'results/coordinator'/name;b=src.read_bytes();p=dest/name;p.write_bytes(b)
 rows.append({'source':src.relative_to(ROOT).as_posix(),'delivered':p.relative_to(WORK).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(dest/'INPUT_BINDING.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
prompt=f'''这是同一 R009 原 native main 的004数学合流，不是新轮，不重置时间。activation={clock['activation_id']}，唯一T0={clock['t0_utc']}，绝对截止={clock['hard_end_utc']}。继续原problem、原main UUID、原Goal，不操作身份/Goal/Git/服务。只在本cwd results/R009_MAIN新增004文件，001–003及旧冻结不改。仍用gpt-6-astra/ultra，后端权重UNKNOWN，不派模型/子agent/验证器，不做memory/search重试或旧R008补写。

你已独立推导003，但此前没有收到三位作者003的最终稿。现在input/confluence4给A、B、C冻结最终全文、真实阅读账本和版本manifest。必须亲自全文读三个PERSONAL_DERIVATION_003，与自己的003逐式核对；不得把作者一致当独立审查。另有外层未审算稿及仅作作用域筛查的外部文献短记：没有引入任何新承重外部定理；不能把非局部反射的一般构造声称文献首创。两个新非作者定向检查正在独立运行（一个仅审你的ACTUAL_OVAL_COVARIANCE002，一个仅审B003），此处尚不提供其首报，不能预期通过。它们也不是完整M/N2验收。

要完成的数学工作是把003真正新支付的连接与没有支付的原源限制区分清楚，并实算跨稿残项的关系。A的完整Phi加权路径表达、B的J(Phi_w dw-Phi_z dz)表达和你的表达应在同一实际delta上逐项比对；差是哪个原U积分，哪些端点/单侧极限与Fubini已支付，哪些只对所选紧子弧。C新加的(33)–(35)分片Green预算含值跳和法向跳，请你亲自核对方向、同端点闭圈与不同投影根的移动相对路径，以及完整源代入。原physical tube若自交或分支多值，不能把它直接当单值H2域，必须分片并保留人工边界；局部贴片不能代替覆盖真实整个环域。检查是否仍有具体且真正新的可执行原源输入能让某个残项有与实际两壁不相容的值/符号；若有，立即做这项具体计算，不只写下一计划。若所有现有路径已经回到相容的Sq=p或完整预算，明确数学原因，并决定冻结这一路，不以作者返回或审查无错误决定整轮结束。

需要正面回答：
1. 最强新增公式到底作用于原S上的什么有限路径/到达类，在哪一步使用单位原p和真实第二壁？它没有排除原mu正质量的理由是什么？
2. D级实际单源矩非零命题与这里仍为双源变量的配对有没有合法连接？不能把二源tensor换成同源对角，也不为凑结果再造一个矩。
3. 同端点闭圈的反射差、不同根的相对路径差、物理gamma贡献各有哪些真实已付/未付量？不要用单圈非零证明反射差非零，也不从R有界推proper/有限覆盖。
4. 给唯一第一未证箭头和一项有数学依据的继续或CHECKPOINT决定。若没有可执行额外输入，照实冻结，不制造弱子类或以用满六小时为目标。但必须完成上述实际合流计算，不能以“需要新的源定理”本身作为新结果。

保持原k,d、单位p、同一q/S/原mu、两张完整壁、两相、全部E/Ec/J/log与实际整数、全部共振核、隐藏流体。X2不能套嵌套环域场。R005 C和R008两项限定结论及conditional正mu界均按原范围，不提升。UNIQUENESS_ONLY，不新增辅助入射物理散射或自由密度匹配。

保存PERSONAL_CONFLUENCE_004.md（含具体推导，不只是汇总表）、RESULT_004.md、READ_LEDGER_004.json、STATE_DELTA_004.json和CHECKSUMS_004。主张明确分T/S/I/D；新推导未经独立检查，保留作者级。可在约20–40分钟内给结论，若实际已完成不等用满；返回仅结束这个子回合，不操作整轮停止。最终交付将另结合真实审查范围，不补造过去合流或首报。'''
p=ROOT/'input/prompts/MAIN_004.md'
with p.open('x',encoding='utf-8') as f:f.write(prompt+'\n')
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'saved_before_dispatch':True,'not_dispatched_by_preparation':True,'role':'main','stage':'MAIN_004','prompt':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'deliveries':rows}
(R/'MAIN_CONFLUENCE_004_PREPARATION.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'prepared':True,'prompt_sha256':out['sha256'],'input_files':len(rows),'dispatched':False}))
