import json,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent
p=R/'ACTIVATION_BINDING.json'
raw=p.read_bytes()
old=json.loads(raw)
assert old['publication_branch']=='root/cb2d-r002-20261016'
actual=subprocess.check_output(['git','branch','--show-current'],cwd=R.parents[4]).decode().strip()
assert actual=='root/cb2d-r003-20261016'
(R/'ACTIVATION_BINDING_INITIAL_LABEL_ERROR.json').write_bytes(raw)
correction={'observed_at_utc':datetime.now(timezone.utc).isoformat(),'field':'publication_branch','original_incorrect_label':old['publication_branch'],'actual_git_branch':actual,'cause':'Supervisor adaptation replaced uppercase R002 but missed lowercase r002 literal in runner metadata. No Git, native main, problem, Goal, activation or clock identity changed.','original_receipt':'ACTIVATION_BINDING_INITIAL_LABEL_ERROR.json'}
(R/'ACTIVATION_BRANCH_LABEL_CORRECTION.json').write_text(json.dumps(correction,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
old['publication_branch']=actual;old['branch_label_correction_receipt']='ACTIVATION_BRANCH_LABEL_CORRECTION.json'
p.write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(R/'native/generation/runtime/ACTIVATION_BINDING.json').write_bytes(p.read_bytes())
(R/'native/generation/runtime/ACTIVATION_BRANCH_LABEL_CORRECTION.json').write_bytes((R/'ACTIVATION_BRANCH_LABEL_CORRECTION.json').read_bytes())
runner=R/'run_native_resume.py'
runner.write_text(runner.read_text(encoding='utf-8').replace('root/cb2d-r002-20261016','root/cb2d-r003-20261016'),encoding='utf-8')
print(json.dumps(correction))
