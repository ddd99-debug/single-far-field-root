from pathlib import Path
import hashlib,json,uuid,datetime,subprocess
R=Path(__file__).resolve().parents[1]
P=R/'input/USER_REQUEST.md'
def put(name,obj):
 p=R/name;p.parent.mkdir(parents=True,exist_ok=True)
 if p.exists():raise RuntimeError('immutable output already exists: '+str(p))
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
b=P.read_bytes()
put('input/USER_REQUEST_MANIFEST.json',{'file':'input/USER_REQUEST.md','sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'encoding':'UTF-8','line_endings':'LF','terminal_newline':b.endswith(b'\n'),'provenance':'Exact visible current user instruction; Markdown file adds one terminal newline; not a recovered prior dispatch.'})
now=datetime.datetime.now(datetime.timezone.utc)
end=now+datetime.timedelta(minutes=90)
activation='CB2D-R006-REVIEW-RECOVERY-01-'+str(uuid.uuid4())
put('runtime/RUN_CLOCK.json',{'activation_id':activation,'activation_id_kind':'locally generated recovery control identity, not a native execution turn ID','t0_utc':now.isoformat(),'hard_end_utc':end.isoformat(),'t0_epoch':now.timestamp(),'hard_end_epoch':end.timestamp(),'max_seconds':5400,'old_R006_window_resumed':False,'goal_resume_requested':False,'native_research_started':False})
put('runtime/DISPATCH_GATE.json',{'activation_id':activation,'status':'CLOSED','reason':'Control gate not yet verified','at_utc':now.isoformat(),'math_dispatch_count':0})
put('runtime/OWNED_TASKS.json',{'activation_id':activation,'tasks':[],'note':'No recovery native main, checker, model author, verifier, or other service has been launched.'})
print(json.dumps({'activation_id':activation,'prompt_sha256':hashlib.sha256(b).hexdigest(),'t0_utc':now.isoformat(),'hard_end_utc':end.isoformat()},ensure_ascii=False))
