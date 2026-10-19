from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
SOURCE=ROOT/'native/B';DEST=ROOT/'native/R2'
assert not DEST.exists(),'Preserve unique new reviewer identity'
c=json.loads((R/'dispatches/B_003/COMPLETION.json').read_text(encoding='utf-8'))
assert c['exit_code']==0 and c['final_exists']
assert (ROOT/'results/frozen/B_003/FROZEN_MANIFEST.json').is_file()
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
DEST.mkdir();(DEST/'AGENTS.md').write_bytes((SOURCE/'AGENTS.md').read_bytes())
for name in ['.agents','mcp']:
 shutil.copytree(SOURCE/name,DEST/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for name in ['data/cb2d','memory','input/frozen_B_003','input/frozen_A_002','input/historical','runtime','results/R009_R2']:
 (DEST/name).mkdir(parents=True,exist_ok=True)
(DEST/'data/cb2d/CB2D-R001-20261016.md').write_bytes((SOURCE/'data/cb2d/CB2D-R001-20261016.md').read_bytes())
rows=[]
def copy(src,rel,origin):
 b=src.read_bytes();p=DEST/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 rows.append({'source':origin,'relative':rel,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
for stage,names in [('B_003',['PERSONAL_DERIVATION_003.md','RESULT_003.md','READ_LEDGER_003.json','FROZEN_MANIFEST.json']),('A_002',['PERSONAL_DERIVATION_002.md','FROZEN_MANIFEST.json'])]:
 for name in names:copy(ROOT/'results/frozen'/stage/name,'input/frozen_'+stage+'/'+name,'R009/results/frozen/'+stage+'/'+name)
hist=[
 'R002/results/math/M_GLOBAL_LOG_LIFT_004.md',
 'R002/results/lanes/I/INTERFACE_CHECK.md',
 'R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md',
 'R003/results/math/M_ANGULAR_ARRIVALS_001.md',
 'R003/results/math/M_MIXED_COLLAR_004.md',
 'R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md',
 'R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md',
 'R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.sha256']
for rel in hist:
 repo_rel='research/CB2D_UNIQUENESS/rounds/'+rel
 b=subprocess.check_output(['git','show','a1d964c5e2ee721773036874f0d5c653997bcc5d:'+repo_rel],cwd=REPO)
 src=SOURCE/'data/cb2d/CB2D-R001-20261016.refs'/rel
 assert b==src.read_bytes(),'Historical reference mismatch: '+rel
 copy(src,'input/historical/'+rel,'a1d964c5e2ee721773036874f0d5c653997bcc5d:'+repo_rel)
for src in [ROOT/'TASK.md',R/'RUN_CLOCK.json',R/'ACTIVATION_BINDING.json']:
 copy(src,'input/'+src.name,str(src))
(DEST/'input/FROZEN_REVIEW_BINDING.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
prompt=f'''你是 CB2D-R009 全新非作者 R2，独立检查一个已冻结的有限D级运输命题。不是整题/完整M/N2审查，不是替代main/problem/Goal。activation={clock['activation_id']}，原T0={clock['t0_utc']}，绝对截止={clock['hard_end_utc']}。原main=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，原Goal=01a142a2-c65a-7932-8fcb-cc05c5f7674b。

problem_id=cb2d/CB2D-R001-20261016；先读data/cb2d/CB2D-R001-20261016.md。目标全文是input/frozen_B_003/PERSONAL_DERIVATION_003.md，精确字节见input/FROZEN_REVIEW_BINDING.json。它是作者稿，RESULT/旧标签不作证明。另给A002完整Cauchy正文与按固定数学基线验证的少量历史承重文件；按实际依赖读，不通读八轮、不从作者一致意见推出成立。

独立从头重建：同一实际S、交换共轭sigma、原G×G*总对数覆盖中的delta=(sigma alpha)^-1*alpha；产品方形同伦、实际R中点等于log|z-a0|^2，而不只是坐标相同；全源Riemann闭形式在覆盖中的合法性；两不同局部逆截面的移动端点与原物理芽匹配；已实现有限层Delta非零collar上的固定路径族极限、完整源积分换序与两端半项。随后重建原固定平面的反射差形式、非闭ambient二形式、按路径内壁迹、全E/Ec/J/log源表示及实际q开弧配对、闭圈与不同根的作用范围。任一方法若只付局部芽，不许改成全环域单值H2或源排除。评估作者对两张真实壁的使用是否准确保留，及其所谓未付残余是否真正完整。

对旧来源：完整阅读本次实际承重的S/全源定义及R007 B002作者局部继续证明，并核对其准确首报范围和冻结hash，不能单靠correct/AUDIT标签。你可以把已规定的原S存在及旧局部继续作为明确继承前件，不要求重做全部十九C依赖；必须区分“核对旧接口/假设吻合”与“新独立接受旧完整链”。R005 C/原mu零质量不在本检查结论中。源边界过程不得借一般光滑壁解析性、无共振、proper、有限覆盖、全局单值反射、无周期或自由q。

请先写并冻结FIRST_REPORT_004.md及hash，列真正非主导挑战、最早不成立/未付行、准确覆盖；无错误也只能给AUDIT_FINDING_ONLY。再写PERSONAL_RECONSTRUCTION_004.md、RESULT_004.md、READ_LEDGER_004.json、STATE_DELTA_004.json、CHECKSUMS_004.sha256。若修补或新增证明，和被审作者原证分开，不能把你的新增立即标成独立接受；首报不覆盖，修订另存。没有完整原题blueprint，不调用整题验证。成功只检查D级命题，绝不能据此给M/N2/X2/原题完成或原mu质量零。

当前模型为gpt-6-astra/ultra，后端权重UNKNOWN，不降级、不额外付费。只在自身cwd的results/R009_R2及获准自身memory接口写入，不读cwd外。若原生规范需要，可对本次全新review的同problem memory_init调用一次并保存真实请求返回；若审批拒绝，保留失败，不重试/换通道/直接写库，继续已授权数学文件工作，不能补旧R008的失败追加。禁止启动模型/子agent/验证器，禁止Goal/Git/服务/权限/共享配置操作。约20–35分钟给实际检查，不等用满；返回不结束R009。'''
p=ROOT/'input/prompts/R2_TRANSPORT_REVIEW_004.md'
with p.open('x',encoding='utf-8') as f:f.write(prompt+'\n')
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'workspace':str(DEST),'saved_before_dispatch':True,'not_dispatched_by_preparation':True,'role':'R2','stage':'R2_TRANSPORT_REVIEW_004','prompt':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'input_files':rows,'scope':'targeted D transport/source-boundary proposition; no complete branch claim'}
(R/'R2_REVIEW_PREPARATION.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'prepared':True,'prompt_sha256':out['sha256'],'dispatched':False}))
