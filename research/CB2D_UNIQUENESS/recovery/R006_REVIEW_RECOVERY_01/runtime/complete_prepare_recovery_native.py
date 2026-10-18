"""Continue the failed preparation stage without recreating any identity or clock."""
from pathlib import Path
import json,hashlib,shutil,subprocess,datetime
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];R=ROOT/'runtime'
OLD=REPO/'research/CB2D_UNIQUENESS/rounds/R006';OG=OLD/'runtime/native/generation';G=ROOT/'native/generation'
BASE='f2dca3b52dd6849c7c80390443edceaec896e717';PID='cb2d/CB2D-R001-20261016';branch='root/cb2d-r006-review-recovery-01-20261018'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
def extended(p):return Path('\\\\?\\'+str(p.resolve()))
assert git('rev-parse','HEAD').decode().strip()==BASE
assert git('branch','--show-current').decode().strip()==branch
assert G.exists() and (R/'NATIVE_MEMORY_CONTINUITY.json').exists() and not (R/'ACTIVATION_BINDING.json').exists()
refs=G/'data'/f'{PID}.refs'
shutil.copytree(extended(OG/'data'/f'{PID}.refs'),extended(refs),dirs_exist_ok=True)
# Execute only the unchanged remaining preparation section, already saved before its first attempt.
source=(R/'prepare_recovery_native.py').read_text(encoding='utf-8')
tail=source[source.index("inventory=json.loads((OLD/"):]
old_files=json.loads((R/'OLD_ROUNDS_BYTE_BASELINE.json').read_text(encoding='utf-8'))['files']
exec(compile(tail,str(R/'prepare_recovery_native.py')+' [continuation from inventory]', 'exec'))
put(R/'PREPARATION_COMPLETED.json',{'at_utc':now(),'continued_after':'PREPARE_FIRST_FAILURE.json','clock_reset':False,'new_main_created':False})
