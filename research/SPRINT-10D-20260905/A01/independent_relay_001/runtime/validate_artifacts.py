from pathlib import Path
import sys,json,hashlib,subprocess,re
sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parents[1]
repo=root.parents[3]
prefix=root.relative_to(repo).as_posix()+'/'
start='025b3c2e8cc54a2b924f5b7866550214164127f1'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=repo)
entries=[]
for line in (root/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    h,name=line.split('  ',1);p=root/name
    assert re.fullmatch('[0-9a-f]{64}',h) and p.resolve().is_relative_to(root.resolve())
    assert sha(p.read_bytes())==h,name
    entries.append(name)
assert len(entries)==len(set(entries))
files=sorted(p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and '.runtime' not in p.relative_to(root).parts and '__pycache__' not in p.parts and subprocess.run(['git','check-ignore','-q','--',str(p)],cwd=repo).returncode!=0)
assert set(entries)==set(files)-{'CHECKSUMS.sha256'},'inventory mismatch'
json_count=py_count=0
for name in files:
    raw=(root/name).read_bytes()
    assert len(raw)<=1_000_000 and b'\0' not in raw,name
    text=raw.decode('utf-8')
    if name.endswith('.json'):json.loads(text);json_count+=1
    if name.endswith('.py'):compile(text,name,'exec');py_count+=1
assert sha((root/'inputs/ORIGINAL_INPUT.md').read_bytes())=='a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3'
assert sha((root/'research/PRELIMINARY_JUDGMENT.md').read_bytes())=='a5cccbb79d3ccaa1f7e2599d8499d8ff3b33fced858ff81800f795fff52f4196'
assert json.loads((root/'runtime/CANDIDATE_INPUT_BINDING_CHECK.json').read_text(encoding='utf-8'))['all_pass']
for item in json.loads((root/'EXPORT_INVENTORY.json').read_text(encoding='utf-8'))['files']:
    assert sha((root/item['export']).read_bytes())==item['sha256'],item['export']
    local=root/item['source_relative_to_relay']
    if local.exists():assert sha(local.read_bytes())==item['sha256'],item['source_relative_to_relay']
runs=json.loads((root/'RUN_MANIFEST.json').read_text(encoding='utf-8'))['native_verifier_runs']
assert len(runs)==4
for run in runs:
    d=root/'verification'/run['candidate'];v=json.loads((d/'verification.json').read_text(encoding='utf-8'))
    assert v['verdict']=='correct' and not v['verification_report']['critical_errors'] and not v['verification_report']['gaps']
    binding=json.loads((d/'NATIVE_RUN_BINDING.json').read_text(encoding='utf-8'))
    assert sha((d/'request.json').read_bytes())==binding['request_sha256']
    assert sha((d/'NATIVE_PROMPT.md').read_bytes())==binding['native_prompt_sha256']
    assert sha((d/'verification.json').read_bytes())==binding['native_verdict_sha256']
assert sha((root/'sphere_test/false_root_enclosure.json').read_bytes())=='d65211234e80268019b0cfe46376f852b6618c66b920533e9ae8e5d1284e7dde'
index_count=None
if '--staged' in sys.argv:
    names=git('diff','--cached','--name-only',start).decode().splitlines()
    assert names and all(n.startswith(prefix) for n in names),'write root violated'
    assert set(n[len(prefix):] for n in names)==set(files),'staged inventory mismatch'
    specs=''.join(':'+prefix+f+'\n' for f in files).encode()
    data=subprocess.check_output(['git','cat-file','--batch'],input=specs,cwd=repo)
    offset=0
    for name in files:
        eol=data.index(b'\n',offset);header=data[offset:eol].decode().split()
        assert header[1]=='blob'
        size=int(header[2]);blob=data[eol+1:eol+1+size];offset=eol+size+2
        assert blob==(root/name).read_bytes(),name
    assert offset==len(data)
    subprocess.run(['git','diff','--cached','--check'],cwd=repo,check=True)
    index_count=len(names)
print(json.dumps({'status':'PASS','checksum_entries':len(entries),'published_files':len(files),'json_files':json_count,'python_syntax_files':py_count,'native_complete_submissions':len(runs),'all_input_bindings':True,'copied_source_hashes':True,'same_binary_sphere_point_hash':True,'staged_blob_byte_matches':index_count,'new_write_root_only':True if index_count else 'not requested','original_goal':'UNRESOLVED'},indent=2))
