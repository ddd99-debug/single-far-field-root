from pathlib import Path
import json,hashlib,shutil
ROOT=Path(__file__).resolve().parent
OLD=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_POST_PHAROS_20261024/activations/20261024T035853Z')
A=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_W1_RECOVERY_20261024/activations/20261024T053315Z')
assert json.loads((A/'RUN_CONTRACT.json').read_bytes())['status']=='INPUT_READY'
def sv(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
s=(ROOT/'prepare_activation.py').read_text(encoding='utf8').split('allq=json.loads',1)[1]
s='allq=json.loads'+s
s=s.replace(".mkdir(parents=True);(w/'results/staged_002').mkdir(parents=True)",".mkdir(parents=True,exist_ok=True);(w/'results/staged_002').mkdir(parents=True,exist_ok=True)")
s=s.replace("assert src is not None,x['sha256'];b=src.read_bytes();", "src=src or Path(r'\\\\wsl.localhost\\Ubuntu-24.04\\home\\ddd\\src\\Pharos\\runtime\\ops\\pause-upload-20261023T163013Z\\restored-paused-20261023t163013z')/x['representative'];b=src.read_bytes();")
s=s.replace("'guard':guard,", "")
exec(compile(s,'remaining_prepare','exec'))
