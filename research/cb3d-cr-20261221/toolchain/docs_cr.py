from collect_cr_20261221 import *
from collections import defaultdict,Counter
def rd(f):return f.read_text('utf8')
S=json.loads(rd(P/'status.json'));L=S['reviews']
def name(t):return t.removeprefix('review-')
def link(f,text):return '['+text+']('+quote(f,safe='/#.-_')+')'
def clean(t):return " ".join(t.replace('|','／').split())
def links():
 files={q.relative_to(P).as_posix() for q in P.rglob('*') if q.is_file()}
 named=defaultdict(list)
 for n in sorted(files):
  if n.startswith(('author/','replay/')):named[n.split('/')[-1]].append(n)
 table=[];paths=Counter()
 for m in sorted(files):
  if '/' not in m or not (m.endswith('.md') and m.startswith(('author/','review-','checks/')) and not m.endswith('/prompt.md')):continue
  for x in set(re.findall(r'\[[^\]\n]*?\]\(([^ )\n]+)\)',rd(P/m))):
   if x.startswith(('https://','http://','#','mailto:')):continue
   x=x.split('#')[0]
   if not x or not x.endswith(('.md','.py','.txt','.json','.tsv','.log')):continue
   f=posixpath.normpath(posixpath.join(posixpath.dirname(m),x))
   if f in files:continue
   opts=named.get(x.split('/')[-1],[])
   if m.startswith('checks/') and x in ('verification.json','prompt.md'):opts=[m.split('/')[1]+'/'+x]
   if not opts:paths[x]+=1
   table.append((m,x,' | '.join(opts) or 'unresolved'))
 tab(P/'original-links.tsv',['source','relative_link','reader_lookup_only'],sorted(table))
 print('link lookups',len(table),'unresolved',paths.most_common(30))
def reviews():
 out=['# 独审版本索引','', '本表按送审时间排序。编号是目录名去掉 review- 前缀。每项范围以原始题面和回执为准。通过只覆盖该输入，复用时请先读[audit.md](audit.md)。全题保持 OPEN。','', '共 121 份原始请求。服务绑定完整的回执有 109 份，未绑定的工作进程文件单列。逐项输入散列见 [native-inputs.tsv](native-inputs.tsv)，标识和收发时刻见 [status.json](status.json)。','', '|UTC 起始|输入和证明|状态和原件|送审范围|','|---|---|---|---|']
 bad=['# 驳回、传输问题及未完成的核验','','按收到的原始范围列出定位。没有回执的工作进程结果仅作反查。修复关系和历史通过后降级的两份稿件见 [audit.md](audit.md)。','']
 for t,i in sorted(L.items(),key=lambda z:z[1]['started_utc']):
  v=i['verdict'];q=P/t
  col={'correct':'通过','wrong':'驳回','error':'无完整回执'}[v]
  if t in S['superseded']:col='历史通过，停用'
  tags=[link(t+'/statement.md','题面'),link(t+'/manuscript.md',name(t)),link(t+'/request.json','输入')]
  if v=='error':tags2=[link(t+'/transport.json',col),link(t+'/error.json','错误')]
  else:tags2=[link(t+'/binding.json',col),link(t+'/return.json','原回执')]
  b=None
  if (q/'verification.json').is_file():
   b=json.loads(rd(q/'verification.json'))
   tags2.append(link(t+'/verification.json',('未绑定 '+b['verdict']) if v=='error' else '独审'))
  if (P/'checks'/t).is_dir():tags2.append(link('checks/'+t,'附算'))
  out.append('|'+i['started_utc'][11:19]+'|'+' · '.join(tags)+'|'+' · '.join(tags2)+'|'+clean(i['scope'])+'|')
  if v=='correct' and t not in S['superseded']:continue
  bad+=['## '+name(t),'',' · '.join(tags+tags2),'']
  if v=='error':bad+=[json.loads(rd(q/'transport.json'))['diagnostic'],'']
  if t in S['superseded']:bad+=['后续发现 RI5 需要实际增量的投影估计。此版本不再单独承重。','']
  if b:
   vrep=b['verification_report']
   for obj in vrep.get('critical_errors',[])+vrep.get('gaps',[]):
    bad+=['- **'+clean(obj.get('location',''))+'**　'+clean(obj.get('issue',obj.get('description','原文见回执'))),'']
 write(P/'review-index.md','\n'.join(out))
 write(P/'findings.md','\n'.join(bad))
def author():
 out=['# 作者稿及计算输入','','按来源目录排列。每篇的独审范围以 [逐次送审索引](review-index.md) 内对应的冻结组合稿为准。仅在作者目录出现的草稿没有自动通过。带 before 的历史稿保留修订前原貌。不要运行提交、恢复或重试服务的脚本。','']
 desc={'cr-20261221':'整合、真实压力、场与形变代价','cr-edge-20261221':'交缝展开、刚性、角带及移动边界','cr-flow-20261221':'几何更新、物理估计、反例检验','cr-outer-20261221':'外包络、完整谱、通道和射流构造'}
 for d in sorted((P/'author').iterdir()):
  out+=['## '+desc[d.name],'','['+d.name+'](author/'+d.name+')','']
  for f in sorted(d.rglob('*')):
   if f.suffix not in ('.md','.py','.log','.txt'):continue
   m=re.search(r'^#{1,6}\s+(.+)$',rd(f)[:4000],re.M)
   title=clean(m[1]) if m else ''
   out+=['- '+link(f.relative_to(P).as_posix(), f.name)+('　'+title if title else '')]
  out+=['']
 out+=['检索输入、数据表、其他文件以及完整散列见 [author-files.tsv](author-files.tsv)。原稿引用的相对链接参考 [original-links.tsv](original-links.tsv)。']
 write(P/'author-index.md','\n'.join(out))
reviews();author();links()
