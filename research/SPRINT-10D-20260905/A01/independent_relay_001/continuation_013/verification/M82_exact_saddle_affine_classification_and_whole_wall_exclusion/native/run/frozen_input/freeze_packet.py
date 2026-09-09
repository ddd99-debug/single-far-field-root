"""One-shot private freeze; --check reads only. Manifest base is HERE."""
from pathlib import Path
import argparse, hashlib, json
HERE=Path(__file__).resolve().parent
MAN=HERE/'CHECKSUMS.sha256'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory():
    files=sorted(p for p in HERE.rglob('*') if p.is_file() and p!=MAN)
    assert all('__pycache__' not in p.parts and p.suffix!='.pyc' for p in files)
    return files
def verify():
    listed={}
    for line in MAN.read_text(encoding='utf-8').splitlines():
        wanted,name=line.split('  ',1);p=(HERE/name).resolve()
        assert p.is_relative_to(HERE.resolve()) and name not in listed and p!=MAN
        assert sha(p)==wanted;listed[name]=wanted
    assert set(listed)=={p.relative_to(HERE).as_posix() for p in inventory()}
    cert=json.loads((HERE/'CHECKS.json').read_bytes());run=json.loads((HERE/'RUN_RECORD.json').read_bytes())
    assert cert['all_checks_passed'] and run['actual_exit_code']==0
    assert (HERE/'CHECKS.json').read_bytes()==(HERE/'CHECKS.stdout.json').read_bytes()
    assert not (HERE/'CHECKS.stderr.txt').read_bytes()
    assert cert['source_sha256']==run['script_sha256']==sha(HERE/'check_saddle.py')
    return {'manifest_base':str(HERE),'files_excluding_manifest':len(listed),'all_hashes_match':True,
        'exact_final_file_set':True,'manifest_sha256':sha(MAN),'check_is_read_only':True,
        'statement_sha256':sha(HERE/'STATEMENT.md'),'proof_sha256':sha(HERE/'PROOF.md'),
        'standard_library_check_exit':0,'native_verifier_invoked':False,'original_goal_solved':False}
def main():
    pa=argparse.ArgumentParser();pa.add_argument('--check',action='store_true');a=pa.parse_args()
    if not a.check:
        assert not MAN.exists(),'Never overwrite a frozen manifest'
        raw=''.join(sha(p)+'  '+p.relative_to(HERE).as_posix()+'\n' for p in inventory()).encode()
        with MAN.open('xb') as f:f.write(raw)
    print(json.dumps(verify()))
if __name__=='__main__':main()
