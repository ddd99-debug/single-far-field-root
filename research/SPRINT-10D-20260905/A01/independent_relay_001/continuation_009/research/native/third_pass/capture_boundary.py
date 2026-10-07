from pathlib import Path
import hashlib,json
root=Path.cwd().resolve()
out=root/'results/relay001/continuation_009_third_pass'
paths=set()
for pid in ('continuation_009','continuation_009_second_pass'):
    for prefix in ('results','memory','logs'):
        paths.update(p for p in (root/prefix/'relay001'/pid).rglob('*') if p.is_file())
    paths.update(p for p in (root/'data/relay001'/(pid+'.refs')).rglob('*') if p.is_file())
    p=root/'data/relay001'/(pid+'.md')
    if p.is_file(): paths.add(p)
paths.add(root/'data/relay001/continuation_009_third_pass.md')
paths.update(p for p in (root/'data/relay001/continuation_009_third_pass.refs').rglob('*') if p.is_file())
records=[{'path':p.relative_to(root).as_posix(),'size':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(paths,key=str)]
(out/'FROZEN_INPUT_BASELINE.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'frozen_files_baselined':len(records)}))
