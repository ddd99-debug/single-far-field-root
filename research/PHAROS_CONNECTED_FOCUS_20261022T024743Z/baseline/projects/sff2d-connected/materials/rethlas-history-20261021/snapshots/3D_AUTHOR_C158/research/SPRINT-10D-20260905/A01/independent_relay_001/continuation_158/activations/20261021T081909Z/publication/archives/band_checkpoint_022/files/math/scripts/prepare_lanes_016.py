"""Prepare two bounded serial numerical lanes; no model delegation."""
from pathlib import Path
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
s=(ROOT/'results/c158/scripts/run_owned_002.py').read_text()
old="""        d=json.loads(registry.read_text(encoding='utf8')) if registry.exists() else dict(schema='c158-owned-computations-v1',history=[])
        d['history'].append(r)
        tmp=registry.with_suffix('.tmp');tmp.write_text(json.dumps(d,indent=2)+'\\n',encoding='utf8');tmp.replace(registry)"""
new="""        import msvcrt
        with (OUT/'OWNERSHIP_REGISTRY.lock').open('a+b') as lock:
            lock.seek(0,2)
            if lock.tell()==0:lock.write(b'0');lock.flush()
            lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_LOCK,1)
            try:
                d=json.loads(registry.read_text(encoding='utf8')) if registry.exists() else dict(schema='c158-owned-computations-v1',history=[])
                d['history'].append(r)
                tmp=registry.with_suffix('.tmp');tmp.write_text(json.dumps(d,indent=2)+'\\n',encoding='utf8');tmp.replace(registry)
            finally:
                lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1)"""
assert old in s;s=s.replace(old,new)
p=ROOT/'results/c158/scripts/run_owned_003.py';assert not p.exists();p.write_text(s)
for label,keys in [('a',[11,13,15]),('b',[12,14,16])]:
    text='''"""Serial surface production for already frozen and audited C158 families."""
from pathlib import Path
import runpy,json,time
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
O=ROOT/'results/c158/certificate_013'
'''+f'for k in {keys!r}:\n'+'''    print(json.dumps(dict(event='SURFACE_FAMILY_START',family=k)),flush=True)
    # This is a new complete evaluation; benchmark nodes are deliberately not reused.
    assert (O/f'IEEE_{k}.json').exists() and (O/f'ANALYTIC_{k}.json').exists()
    runpy.run_path(str(ROOT/f'results/c158/scripts/surface_013_{k}.py').removeprefix(chr(92)*2+'?'+chr(92)),run_name='__main__')
    print(json.dumps(dict(event='SURFACE_FAMILY_DONE',family=k)),flush=True)
'''
    p=ROOT/f'results/c158/scripts/surfaces_lane_{label}_016.py';assert not p.exists();p.write_text(text)
