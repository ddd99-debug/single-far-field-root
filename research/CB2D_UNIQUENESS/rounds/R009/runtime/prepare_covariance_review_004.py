from pathlib import Path
import json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
SOURCE=ROOT/'native/A';DEST=ROOT/'native/R1'
assert not DEST.exists(),'Do not replace an existing reviewer workspace'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
assert (R/'dispatches/MAIN_002/COMPLETION.json').is_file()
DEST.mkdir()
(DEST/'AGENTS.md').write_bytes((SOURCE/'AGENTS.md').read_bytes())
for name in ['.agents','mcp']:
 shutil.copytree(SOURCE/name,DEST/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for name in ['data/cb2d','memory','input/frozen_MAIN_002','runtime','results/R009_R1']:
 (DEST/name).mkdir(parents=True,exist_ok=True)
problem=SOURCE/'data/cb2d/CB2D-R001-20261016.md'
(DEST/'data/cb2d/CB2D-R001-20261016.md').write_bytes(problem.read_bytes())
rows=[]
for name in ['PERSONAL_DERIVATION_002.md','ACTUAL_OVAL_COVARIANCE_002.md','RESULT_002.md','FROZEN_MANIFEST.json']:
 src=ROOT/'results/frozen/MAIN_002'/name;b=src.read_bytes()
 (DEST/'input/frozen_MAIN_002'/name).write_bytes(b)
 rows.append({'source':str(src),'relative':'input/frozen_MAIN_002/'+name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
for src in [ROOT/'TASK.md',ROOT/'MATH_AND_SOURCES.md',ROOT/'MANIFEST.json',R/'RUN_CLOCK.json',R/'ACTIVATION_BINDING.json']:
 (DEST/'input'/src.name).write_bytes(src.read_bytes())
(DEST/'input/FROZEN_REVIEW_BINDING.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
prompt=f'''你是 CB2D-R009 的全新非作者 R1，执行一项已成熟D级命题的针对性独立重建，不是整题或完整分支验收。仍属 activation={clock['activation_id']}，唯一T0={clock['t0_utc']}，硬截止={clock['hard_end_utc']}；不重置时钟。原main UUID=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，原Goal=01a142a2-c65a-7932-8fcb-cc05c5f7674b，本角色不是替代main/problem/Goal。

problem_id=cb2d/CB2D-R001-20261016；先读 data/cb2d/CB2D-R001-20261016.md。准确待审对象是input/frozen_MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md（全文），其完整Hankel源与相位前件见同目录PERSONAL_DERIVATION_002.md（按实际承重全文读取），版本由FROZEN_REVIEW_BINDING.json固定。RESULT只表示作者自报，不是证据。不读取其他作者或检查者结论来取代自己的重建。无需通读八轮历史；R005 C/R008全链不在本对象承重范围，也不宣称重审。

具体命题：在原严格嵌套同数据条件假设、原k,d/单位平面与两张真实壁下，K_epsilon(x,y)=int_Gamma- f_epsilon,- G_k(a,x) conjugate G_k(a,y)-int_Gamma+ f_epsilon,+同核，其中f=(q,bar q)，x,y取原物理外壁；g_N=chi(s) exp(iNs)仅为该核的数学检验函数。作者声称 N^2 double_integral g_N(x) conjugate g_N(y) K_epsilon(x,y) -> -(1/4) int_Gamma+ f_epsilon,+ |chi|^2，可选chi令右侧非零，而对应两独立源变量的线性矩乘积差仍为零。这是对非法合并两个源变量的实际源诊断，不是原N2物理反例、不是新的物理入射，不声称M/N2排除。

请独立重建：固定原频率Hankel核的log系数与完整余项；任意光滑弧长的余项二阶弱导数一致L1界；对数核截断Fourier系数/误差、图外估计和全壁L2误差；严格分离内壁的任意阶衰减；Fubini与物理同点log平方可积/连续；两相和原q非零弧的选择。尤其检查C.7中的任意阶误差措辞是否成立、是否需要额外曲率或解析假设、实际q不变和数学测试非物理辅助入射的区别。所有必要修正以你自己的新证明明确区分，不能默认为已独立接受。

首报必须先写FIRST_REPORT_004.md并冻结hash，指出最早不成立或未证的一行；无问题也只给准确有限范围的AUDIT_FINDING_ONLY。随后另写PERSONAL_RECONSTRUCTION_004.md、RESULT_004.md、READ_LEDGER_004.json、STATE_DELTA_004.json、CHECKSUMS_004.sha256，保存真正阅读/计算和失败。若首报需纠正，只另加SCOPE_NOTE或修订，不覆盖原件。该定理若成立也只维持D，不凭技术完整性升级I/S/T；M/N2/X2/原题均不能由此闭合。没有完整原题blueprint，不调用整题验证器。

只在当前cwd的results/R009_R1及原获准自身memory接口保存。本轮新review memory_init若依原生规范需要可以调用一次并保存真实请求/返回；如审批拒绝，保留拒绝，不重试、不换通道、不直接写库；继续本次已授权的数学文件工作并准确记录缺项。禁止补旧R008失败追加。requested gpt-6-astra/ultra，不降级/付费；后端权重UNKNOWN。不启动模型/子agent，不操作Goal/Git/共享服务，不读cwd外文件，不改变旧轮。此检查约15–30分钟，但不强迫用满，返回不结束R009。'''
p=ROOT/'input/prompts/R1_COVARIANCE_REVIEW_004.md'
with p.open('x',encoding='utf-8') as f:f.write(prompt+'\n')
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'workspace':str(DEST),'saved_before_dispatch':True,'not_dispatched_by_preparation':True,'role':'R1','stage':'R1_COVARIANCE_REVIEW_004','prompt':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'input_files':rows,'scope':'targeted D proposition, not complete branch'}
(R/'R1_REVIEW_PREPARATION.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'prepared':True,'prompt_sha256':out['sha256'],'dispatched':False}))
