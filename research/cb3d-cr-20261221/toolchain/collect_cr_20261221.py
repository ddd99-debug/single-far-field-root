"""Collect CR source byte copies. Run only on the author workstation. No service requests, commits or uploads."""
from assemble_cr_20261221 import *
import collections
G=Path("G:/cb3d-rh-20261129/upstream-rethlas/agents/generation")
MID='cr-20261221'
O=G/'results'/'cb3d'/MID
R=G/'data'/'cb3d'/(MID+'.refs')
I=G/'data'/'cb3d'/(MID+'.md')
START='2026-12-21T10:11:10Z'
DEADLINE='2026-12-21T18:11:10Z'
BASELINK=REPO+'/blob/'+BASE+'/'
def cp(f,t):
 assert f.is_file() and not f.is_symlink()
 assert t.resolve().is_relative_to(P.resolve()) and not t.is_symlink()
 raw=f.read_bytes()
 t.parent.mkdir(exist_ok=True,parents=True)
 if not t.exists() or t.read_bytes()!=raw:t.write_bytes(raw)
 assert raw==t.read_bytes()
 return sha(raw)
def tab(t,h,seq):
 t.parent.mkdir(exist_ok=True,parents=True)
 lines=['\t'.join(map(str,r)) for r in [h,*seq]]
 assert all(z.count('\t')==len(h)-1 and '\n' not in z for z in lines)
 write(t,'\n'.join(lines))
def collect(final=False):
 P.mkdir(parents=True,exist_ok=True)
 cp(I,P/"problem.md")
 cp(R/'prompt.txt',P/'prompt.txt')
 assert (R/'prompt.txt').read_bytes()==Path("E:/CB3D_crossing_robin_8h_prompt_zh.txt").read_bytes()
 assert I.read_bytes()==(R/'MT-problem.md').read_bytes()
 cp(ROOT/'verify-cr-package.py',P/'verify-package.py')
 data=[]
 for d in sorted(O.parent.glob("cr-*20261221")):
  assert (I.parent/(d.name+'.md')).read_bytes()==I.read_bytes()
  assert (I.parent/(d.name+'.refs')/'prompt.txt').read_bytes()==(R/'prompt.txt').read_bytes()
  for f in sorted(d.rglob('*')):
   rel=f.relative_to(d)
   if not f.is_file() or rel.parts[0].startswith("review-") or '__pycache__' in rel.parts:continue
   assert f.suffix in {".txt",".md",".json",".jsonl",".py",".tsv"} or f.name in {"cap_ray.log","contact_series.log","lattice-checked.log","parabola-check.log"}
   t=P/'author'/d.name/rel
   h=cp(f,t)
   data.append((t.relative_to(P).as_posix(),f.relative_to(G).as_posix(),f.stat().st_size,h))
 tab(P/'author-files.tsv',('path','source_relative_to_generation','bytes','sha256'),data)
 reviews={}
 records=[]
 bps=[]
 for q in sorted(O.glob("review-*")):
  tag=q.name
  def js(n):return json.loads((q/n).read_bytes()) if (q/n).exists() else {}
  sc=js('scope.json')
  rid=sc['problem_id']
  info={**sc,'title_zh':sc['scope']}
  expected=I.parent/(Path(rid).name+'.md')
  assert expected.read_bytes()==(q/'statement.md').read_bytes()
  proof=list((G/'results'/rid).glob('blueprint*.md'))
  assert len(proof)==1 and proof[0].read_bytes()==(q/'manuscript.md').read_bytes(),rid
  bps.append((rid,proof[0].relative_to(G).as_posix(),tag+'/manuscript.md',sc['proof_sha256'],expected.relative_to(G).as_posix(),tag+'/statement.md',sc['statement_sha256']))
  a=js("binding.json")
  b=js("transport.json")
  v=a.get("verdict") or ("error" if js("error.json") else "started" if js("started.json") else "prepared")
  assert not (final and v=="started")
  if v=='error' and final:assert b
  if a:info.update(run_id=a['run_id'],binding=tag+'/binding.json',finished_utc=a["finished"])
  if b:info.update(run_id=b['run_id'],transport=tag+'/transport.json',finished_utc=js('error.json')['time'])
  info.update(verdict=v)
  if js('started.json'):info.update(started_utc=js('started.json')['started'])
  reviews[tag]=info
  for f in sorted(q.glob('*')):
   assert f.name in ('manuscript.md','statement.md','prompt.md','request.json','return.json','binding.json','verification.json','error.json','response-body.json','scope.json','transport.json','started.json')
   cp(f,P/tag/f.name)
 tab(P/'native-inputs.tsv',('problem_id','source_blueprint','manuscript','sha256','source_data','statement','statement_sha256'),bps)
 for d in sorted((G/'memory/cb3d').glob('cr-*')):
  if not re.fullmatch(r'cr(?:-outer|-edge|-flow)?-20261221(?:-review-.*)?',d.name):continue
  for f in sorted(d.glob("*")):
   assert f.suffix in {'.json','.jsonl'} and f.is_file()
   t=P/'native'/d.name/f.name
   h=cp(f,t)
   n=len(list(native_entries(f.read_bytes()))) if f.suffix=='.jsonl' else 0
   records.append((t.relative_to(P).as_posix(),n,h))
 tab(P/'native-files.tsv',('path','entries','sha256'),records)
 assert len(records)==11*(4+len(reviews))
 # Historical author material retrieved from previous rounds remains bound to the source hashes.
 fields=[]
 src=list(csv.DictReader((O/'sources.tsv').open(encoding='utf8'),delimiter='\t'))
 for s in src:
  alias=s['alias'];p=R/alias
  assert sha(p.read_bytes())==s['sha256'] and len(p.read_bytes())==int(s['bytes'])
  fields.append((alias,BASELINK+s['git_path']+('#L'+s['line'] if s['line'] else ''),s['bytes'],s['sha256']))
 assert set(f.name for f in R.glob('*'))=={s['alias'] for s in src}|{'prompt.txt'}
 tab(P/'baseline.tsv',('alias','source','bytes','sha256'),fields)
 print('author',len(data),'native records',sum(v[1] for v in records),'reviews',list(collections.Counter(x['verdict'] for x in reviews.values()).items()),'baseline',len(fields))
 meta=dict(project='CB3D',stage='CR',problem='INCOMPLETE — OPEN',terminal_proof=False,formalization='NOT_LEAN_FORMALIZED',status='paused_open' if final else 'draft',baseline=BASE,branch=REF,archive=PREFIX,utc_start=START,utc_cutoff=DEADLINE,utc_collected=now(),scope={x:'OPEN' for x in ('CB','N','X','mirror','half_turn_T','axial_N2')},native='Rethlas only',reviews=reviews,superseded=['review-price','review-minimum'],author_count=len(data),native_record_count=sum(v[1] for v in records),counts=dict(collections.Counter(x['verdict'] for x in reviews.values())))
 write(P/'status.json',json.dumps(meta,ensure_ascii=False,indent=2))
 return meta

if __name__=="__main__":
 collect('--final' in sys.argv)
