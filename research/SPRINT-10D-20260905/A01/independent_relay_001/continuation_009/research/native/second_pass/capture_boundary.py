from pathlib import Path
import hashlib,json
root=Path.cwd().resolve()
out=root/'results/relay001/continuation_009_second_pass'
out.mkdir(parents=True,exist_ok=True)
oldareas=[root/p for p in ('results/relay001/continuation_009','memory/relay001/continuation_009','logs/relay001/continuation_009','data/relay001/continuation_009.refs')]
provided=[root/'data/relay001/continuation_009_second_pass.md']+list((root/'data/relay001/continuation_009_second_pass.refs').rglob('*'))
paths=set(p for p in provided if p.is_file())
for area in oldareas:
    paths.update(p for p in area.rglob('*') if p.is_file())
records=[]
for p in sorted(paths,key=lambda x:str(x)):
    rel=p.resolve().relative_to(root).as_posix()
    records.append({'path':rel,'size':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(out/'FROZEN_INPUT_BASELINE.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'frozen_files_baselined':len(records)}))
