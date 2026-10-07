from pathlib import Path
import hashlib,json,datetime
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def sha(x): return hashlib.sha256(x.read_bytes()).hexdigest()
old8=p.parent/'phase_008'
old=json.loads((old8/'old.json').read_bytes())
changes=[n for n,h in old.items() if not (p.parent/n).is_file() or sha(p.parent/n)!=h]
phase8=[]
for line in (old8/'CHECKSUMS.sha256').read_text().splitlines():
    h,n=line.split('  ',1)
    if not (old8/n).is_file() or sha(old8/n)!=h: phase8.append(n)
req=json.loads((p/'req1.json').read_bytes())
assert req['statement'].encode('utf-8')==(p/'S.md').read_bytes()
assert req['proof'].encode('utf-8')==(p/'P.md').read_bytes()
bind=json.loads((p/'bind1.json').read_bytes())
bind_changes=[n for n,v in bind.items() if sha(p/n)!=v['sha256']]
carry=(old8/'S1.md').read_bytes().decode('utf-8')+'\n\n'+(old8/'P.md').read_bytes().decode('utf-8')
assert carry.encode('utf-8')==(p/'C.md').read_bytes()
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'earlier_files_checked':len(old),'earlier_changes':changes,'phase008_files_checked':len((old8/'CHECKSUMS.sha256').read_text().splitlines()),'phase008_changes':phase8,'submitted_files_changed':bind_changes,'req_statement_and_proof_exact':True,'carrying_S1_P_exact':True,'response_status':'pending at this integrity snapshot','backend_identity':'UNVERIFIED'}
(p/'integrity0.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
assert not changes and not phase8 and not bind_changes,out
print(json.dumps(out))
