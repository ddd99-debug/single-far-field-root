"""Verifier-owned local records and extended-path readers; no model calls."""
import json, sys, os, hashlib
from pathlib import Path
from datetime import datetime, timezone
ROOT = Path('\\\\?\\' + os.path.abspath('.'))
RUN = '20261021T103704Z_99a561aecdbb'
OUT = ROOT / 'results' / RUN
MEM = ROOT / 'memory' / RUN
GEN = ROOT / 'data/c158_submission_001/generation'
def read(rel, start=1, end=None):
    p = ROOT / rel
    lines = p.read_text(encoding='utf-8-sig').splitlines()
    print(f'FILE {rel} ({len(lines)} lines)')
    for i in range(start-1, min(end or len(lines),len(lines))):
        print(f'{i+1}: {lines[i]}')
def record(channel, obj):
    MEM.mkdir(parents=True,exist_ok=True)
    with (MEM/(channel+'.jsonl')).open('a',encoding='utf-8') as f:
        f.write(json.dumps({'timestamp_utc':datetime.now(timezone.utc).isoformat(),'channel':channel,'record':obj},ensure_ascii=False)+'\n')
def init():
    OUT.mkdir(parents=True,exist_ok=True)
    MEM.mkdir(parents=True,exist_ok=True)
    for channel in ['statement_checks','reference_checks','verification_reports','failed_checks','events']:
        (MEM/(channel+'.jsonl')).touch(exist_ok=True)
    (MEM/'meta.json').write_text(json.dumps({'run_id':RUN,'statement':'A158 six-axis separation for the original quartic body, all 0<rho<1 and 0<k<=20, strict pairing and complete shell trace-image distance, conditional on explicit arithmetic premises and frozen evidence','input_shape':'proof_markdown_text','RH_MODE':'AUDIT_RH','history_visibility':'submitted proof and supplied frozen evidence only','configured_model':'gpt-6-astra','configured_reasoning_effort':'ultra','helpers':0},indent=2),encoding='utf-8')
    record('events',{'event':'local_memory_initialized','reason':'MCP memory_init returned approval required; approval policy never. Workspace-local record fallback; no remote server invoked.'})
if __name__=='__main__':
    if sys.argv[1]=='init': init()
    elif sys.argv[1]=='read': read(sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1,int(sys.argv[4]) if len(sys.argv)>4 else None)
    elif sys.argv[1]=='inventory':
        for p in ROOT.glob('*'):
            print(p.name)
        total=0; size=0
        for p in GEN.rglob('*'):
            if p.is_file(): total+=1;size+=p.stat().st_size
        print('generation',total,'files',size,'bytes')
        for p in (ROOT/'data/c158_submission_001').iterdir(): print(p.name, p.stat().st_size)
