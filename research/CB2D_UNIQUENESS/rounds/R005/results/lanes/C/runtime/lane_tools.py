from pathlib import Path
import hashlib,json,datetime,sys
ROOT=Path.cwd().resolve()
LANE=ROOT/'results/cb2d/CB2D-R001-20261016/lanes/C'
RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
def checked(p):
    p=(ROOT/p).resolve()
    if not p.is_relative_to(ROOT): raise RuntimeError('workspace boundary')
    return p
def record_read(paths):
    with (LANE/'runtime/READING_LEDGER.jsonl').open('a',encoding='utf-8') as out:
        for name in paths:
            p=checked(name); b=p.read_bytes()
            out.write(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),path=p.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(b).hexdigest(),utf8_bytes=len(b),range='full file',status='read in tool output; mathematical use separately scoped'),ensure_ascii=False)+'\n')
def dispatch(n,recipient):
    p=LANE/f'input/dispatch_{int(n):03d}.md'; b=p.read_bytes()
    rec=dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),parent_RUN_ID=RUN_ID,recipient=recipient,mechanism='collaboration.send_message',path=p.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(b).hexdigest(),utf8_bytes=len(b))
    with (LANE/'runtime/DISPATCH_LEDGER.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(rec,ensure_ascii=False)+'\n')
    print(json.dumps(rec,ensure_ascii=False)); print(b.decode('utf-8'))
if __name__=='__main__':
    if sys.argv[1]=='read':record_read(sys.argv[2:])
    elif sys.argv[1]=='dispatch':dispatch(*sys.argv[2:])
