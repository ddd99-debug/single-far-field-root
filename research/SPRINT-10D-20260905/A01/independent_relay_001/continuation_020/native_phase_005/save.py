from pathlib import Path
import json,sys
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):
    p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
if __name__=='__main__':
    d=json.loads(sys.stdin.read())
    for k,v in d.items(): put(k,v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=2))
