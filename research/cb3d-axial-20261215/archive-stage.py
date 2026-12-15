"""Freeze this independent research stage. Verify the independent inputs against native artifacts."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZIP_DEFLATED, ZipFile
from datetime import datetime,timezone
import shutil, json, sys
p=Path(__file__).resolve().parent
service=Path("C:/Users/dell/src/Rethlas/agents/verification")
gen=Path('G:/cb3d-rh-20261129/upstream-rethlas/agents/generation')
stage='cb3d/axial-20261215'
items=[
    ('II','axial-annulus.md','annulus-review-01'),
    ('I A','reference-theorem.md','reference-review-01'),
    ('I B 初稿','nonflatness.md','nonflat-review-01'),
    ('I B 修订稿','nonflatness-v2.md','nonflat-review-02')
]
def d(b):return sha256(b).hexdigest()
def load(f):return json.loads(f.read_bytes())
def save(f,data):f.write_bytes((json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf8'))
def fetch_audits():
    audits=[]
    for label,src,folder in items:
        path=p/folder
        if not (path/'binding.json').is_file():
            print('pending',folder)
            continue
        b=load(path/'binding.json')
        result=load(path/'response-body.json')
        req=load(path/'request.json')
        proof=(p/src).read_bytes()
        assert req['proof'].encode('utf8')==proof
        assert d(proof)==b['proof_sha256']
        assert req['statement']==req['proof'].replace('\r\n','\n').split('\n## Statement\n',1)[1].split('\n## Proof\n',1)[0].strip()
        assert d(req['statement'].encode())==b['statement_sha256']
        assert d((path/'response-body.json').read_bytes())==b['body_sha256']
        assert result==load(path/'verification.json')
        assert result['verdict']==b['verdict']
        assert b['critical_errors']==result['verification_report']['critical_errors']
        assert b['gaps']==result['verification_report']['gaps']
        assert b['input_strings_present_in_native_prompt'] and b['response_equals_native_result']
        prompt=(path/'prompt.md').read_bytes().decode().replace('\r\n','\n')
        assert req['proof'] in prompt and req['statement'] in prompt
        for f,v in b['service_sources_sha256'].items():
            assert v==d((path/f).read_bytes())==d((service/'results'/b['run_id']/f).read_bytes())
        mem=service/'memory'/b['run_id']
        (path/'checks').mkdir(exist_ok=True)
        channel={}
        for nm in ('meta.json','statement_checks.jsonl','reference_checks.jsonl','verification_reports.jsonl','failed_checks.jsonl','events.jsonl'):
            f=mem/nm
            shutil.copy2(f,path/'checks'/nm)
            if nm.endswith('jsonl'):
                channel[nm[:-6]]=len([json.loads(l) for l in f.read_bytes().splitlines() if l.strip()])
        if src!='nonflatness.md':assert not b['critical_errors'] and not b['gaps'] and b['verdict']=='correct'
        a={'label':label,'file':src,'folder':folder,'run':b['run_id'],'proof_sha256':b['proof_sha256'],'verdict':b['verdict'],'gaps':len(b['gaps']),'errors':len(b['critical_errors']),'rows':channel}
        audits.append(a)
        print(a['label'],a['verdict'],a['gaps'],a['errors'],channel['statement_checks'],channel['reference_checks'])
    return audits
audits=fetch_audits()
if '--final' not in sys.argv:sys.exit(0)
assert len(audits)==4
assert load(p/'nonflat-review-01'/'request.json')['statement']==load(p/'nonflat-review-02'/'request.json')['statement']
verified_files=[a['file'] for a in audits if a['verdict']=='correct' and not a['gaps'] and not a['errors']]
assert 'nonflatness-v2.md' in verified_files
# Collect the native stage memory without editing the historical problem.
for f in (gen/'memory'/stage).glob('*'):
    if f.is_file():
        (p/'native-memory').mkdir(exist_ok=True)
        shutil.copy2(f,p/'native-memory'/f.name)
assert (p/'problem.md').read_text('utf8')==(gen/'data'/(stage+'.md')).read_text('utf8')
state={'project':'ddd99-debug/single-far-field-root','baseline':'c6c6416a2a35d112d3bf56412c0e37d8910d69b1','stage':'axial-20261215','status':'PAUSED_AFTER_INDEPENDENT_STAGE','prior_goal_resumed':False,'followup_started':False,'general_axial':'OPEN','general_N':'OPEN','general_X':'OPEN','exact_counterexample':False,'lean':'NOT_LEAN_FORMALIZED','verified_partial_proofs':verified_files,'native_checks':audits,'verifier':{'endpoint':'http://127.0.0.1:8092/verify','model':'gpt-6.3-astra','effort':'max','revision':'887cc46427636bbdd235160a112f9a30ae81d040','dirty_preserved':True},'upstream_and_generation_mcp_revision':'e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7','generator_checkout_local_modifications_preserved':True,'timestamp_utc':datetime.now(timezone.utc).isoformat()}
save(p/'state.json',state)
line=['# 数学审核与输入核对','',
'所有数学请求都送到原生 Rethlas 独立核验服务。核验正文从原题物理条件和承重引理开始。复核顺序、引用检查和每个原始结论均保留。下列数字统计原生核验的 JSONL 记录条数。数学范围以每个目录中的 request.json 所载完整陈述为准。','',
'| 稿件 | 原生运行 | 结论 | 缺口 | 关键错误 | 正文检查 | 引用检查 | 绑定 |','|---|---|---|---:|---:|---:|---:|---|']
for a in audits:
    f=a['folder']
    line.append('| [{label}]({file}) | [{run}]({folder}/verification.json) | {verdict} | {gaps} | {errors} | [{s}]({folder}/checks/statement_checks.jsonl) | [{r}]({folder}/checks/reference_checks.jsonl) | [SHA-256]({folder}/binding.json) |'.format(**a,s=a['rows']['statement_checks'],r=a['rows']['reference_checks']))
line+=['','## 输入与修订','','I B 两版陈述逐字相同。首版第 I.4 节没有保证达到负目标之前已离开共同流体。修订版用 I.3 的连通分支上界作统一实缩放，使目标在该分支内确实不可达。两版请求、返回、失败检查与逐条记录均保留。核验信息按原件给出，旧版不列入最后成果。','','II 的式 (11) 中按雅可比换元先得到含权 A 的积分上界。在轴向窄窗，A 最终不超过 1，因而可以放宽成逆权上界。离轴窗口内的权有统一正上下界。合订版末页说明这个估计。','','## 运行信息','','核验模型为 gpt-6.3-astra，推理强度 max。核验服务在本机使用已定制的 887cc46。只读比较时官方上游为 e7e48a6，生成侧的原生 MCP 位于该检出。两处原有修改都予以保留。没有启动 Horizon、Lean 或旧长期任务。没有建立自动续跑。','','## 原文回执','']
for a in audits:
    f=a['folder']
    line+=['### '+a['label'],'',f"[完整请求]({f}/request.json) · [审核回执]({f}/response-body.json) · [逐条记录]({f}/checks/statement_checks.jsonl) · [失败检查]({f}/checks/failed_checks.jsonl)",'',load(p/f/'response-body.json')['verification_report']['summary'],'',f"正文 SHA-256 为 `{a['proof_sha256']}`。",'']
line+=['## 校验说明','','本机核对了送审正文与本地原稿逐字一致、服务保存的提示同时含完整陈述和完整正文、服务结果与 HTTP 返回逐字段一致，以及各文件摘要。便携包不复制进程原始日志，日志摘要仍在 binding.json。完整日志在本机对应审核目录的 log.md。','']
(p/'audit.md').write_text('\n'.join(line),encoding='utf8')
for row in (p/'baseline/sources.tsv').read_text('utf8').splitlines()[1:]:
    _,_,fn,h,_=row.split('\t')
    assert d((p/'baseline'/fn).read_bytes())==h,fn
assert (p/'output/pdf/CB-axial-stage.pdf').is_file()
assert (p/'README.md').exists()
assert (p/'layout-check.json').exists()
entries=[]
for f in sorted(p.rglob('*')):
    if not f.is_file():continue
    rel=f.relative_to(p).as_posix()
    if rel.startswith(('tmp/','__pycache__/')) or f.name in ('log.md','SHA256SUMS','CB-axial-stage.zip') or f.suffix in ('.zip','.pyc'):continue
    entries.append((rel,f))
(p/'SHA256SUMS').write_bytes(''.join(d(f.read_bytes())+'  '+rel+'\n' for rel,f in entries).encode())
entries.append(('SHA256SUMS',p/'SHA256SUMS'))
zipname=p/'CB-axial-stage.zip'
with ZipFile(zipname,'w',ZIP_DEFLATED,compresslevel=8) as z:
    for rel,f in entries:z.write(f,'CB-axial-stage/'+rel)
with ZipFile(zipname,'r') as z:
    assert z.testzip() is None and len(z.namelist())==len(entries)
    for rel,f in entries:assert z.read('CB-axial-stage/'+rel)==f.read_bytes()
print('archive',len(entries),zipname.stat().st_size,d(zipname.read_bytes()))
