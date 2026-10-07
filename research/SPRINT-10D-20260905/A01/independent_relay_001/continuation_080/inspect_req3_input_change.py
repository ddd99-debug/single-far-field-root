from pathlib import Path
import difflib,hashlib,json
D=Path(__file__).resolve().parent; N=D.parent/'.runtime/c018_native_lead_001/generation/results/c018_original/C018_NATIVE_LEAD_001/phase_074'
old=json.loads((D/'request_snapshots/req3/request.json').read_bytes()); new=json.loads((N/'req3.json').read_bytes())
print(json.dumps({'old_keys':list(old),'new_keys':list(new),'current_binding':json.loads((N/'REQ3_INPUT_BINDING.json').read_bytes())},indent=2))
for key in ('statement','proof'):
 print(key,hashlib.sha256(old[key].encode()).hexdigest(),hashlib.sha256(new[key].encode()).hexdigest())
 print('\n'.join(difflib.unified_diff(old[key].splitlines(),new[key].splitlines(),fromfile='pre_dispatch_frozen/'+key,tofile='actual_dispatched/'+key,lineterm='')))
for key in new:
 if key not in ('statement','proof') and old.get(key)!=new[key]:print(key,repr(old.get(key)),repr(new[key]))
