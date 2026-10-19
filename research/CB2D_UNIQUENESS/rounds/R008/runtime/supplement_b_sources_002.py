from pathlib import Path
import subprocess,json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3]
ref='0f0373ac5c6011950026b861ad393df52f81283c'
base='research/CB2D_UNIQUENESS/rounds/'
names={
'R1_CONTACT_001':['FIRST_REPORT.md','REVIEW_SCOPE.md','FIRST_REPORT_FREEZE.json','FROZEN_MANIFEST.json','RESULT.md','READ_LEDGER.json'],
'C_REFERENCE_003':['SOURCE_THEOREM_FIRST_REPORT_003.md','REVIEW_SCOPE_003.md','SOURCE_THEOREM_FREEZE_003.json','FROZEN_MANIFEST.json','RESULT_003.md','READ_LEDGER_003.json']}
rows=[]
for folder,files in names.items():
    for name in files:
        rel='R007/results/frozen/'+folder+'/'+name
        repo_path=base+rel
        data=subprocess.check_output(['git','show',ref+':'+repo_path],cwd=REPO)
        dest=ROOT/'native/B/data/cb2d/CB2D-R001-20261016.refs'/rel
        if dest.exists():assert dest.read_bytes()==data
        else:
            dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        assert dest.read_bytes()==data
        rows.append({'baseline_path':repo_path,'delivered_path':dest.relative_to(ROOT/'native/B').as_posix(),'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'fixed_baseline':ref,'reason':'B public request observed at 2026-10-19T02:59:53Z; missing exact historical first reports and scopes','no_old_file_modified':True,'historical_labels_not_inherited':True,'files':rows}
for dest in [ROOT/'runtime/SOURCE_SUPPLEMENT_B_002.json',ROOT/'native/B/input/SOURCE_SUPPLEMENT_002.json']:
    assert not dest.exists();dest.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'files':len(rows),'baseline':ref,'all_bytes_equal':True,'read_claim':'Delivered; author must actually read before citing scope'}))
