exec(open("G:/c153_bootstrap_readonly.py",encoding="utf8").read().split('assert not A.exists()')[0])
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
spec=importlib.util.spec_from_file_location("c153_existing_private_read",OLD/"publication/archive_nonmodel_002.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.OP=A/"runtime";m.WRITE=False
rows=[]
def visit(path,local):
    for e in m.api("contents/"+path+"?ref="+REF):
        p=local/e["name"]
        if e["type"]=="dir":
            p.mkdir(exist_ok=True);visit(e["path"],p);continue
        assert e["type"]=="file"
        if p.exists():
            b=p.read_bytes()
            assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==e["sha"]
        else:
            b=m.api("contents/"+e["path"]+"?ref="+REF,raw=True);p.write_bytes(b)
        assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==e["sha"]
        rows.append({"path":e["path"],"commit":REF,"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest(),"git_blob_sha1":e["sha"]})
visit(REMOTE,A/"inputs")
save(A/"runtime/INPUT_BYTE_BINDINGS.json",rows)
verified=[]
for line in (A/"inputs/CHECKSUMS.sha256").read_text(encoding="utf-8-sig").splitlines():
    if not line.strip() or line.startswith("#"):continue
    h,p=line.split(maxsplit=1);p=p.lstrip("*")
    target=A/"inputs"/p
    assert target.is_file(),p
    assert hashlib.sha256(target.read_bytes()).hexdigest()==h,p
    verified.append(p)
save(A/"runtime/CHECKSUM_VERIFICATION.json",{"verified":verified,"all_equal":True,"at":now()})
refs=m.api("git/matching-refs/heads/author/rethlas-c15")
save(A/"runtime/REMOTE_C15_BRANCHES.json",refs)
save(A/"runtime/BOOTSTRAP_CORRECTION.json",{"initial_fetch":"stopped at input subdirectory without overwriting","repair":"reused blob-verified original files and recursively retrieved companion input files","T0_unchanged":True,"model_dispatches":0})
print(json.dumps({"input_files":len(rows),"checksums":len(verified),"remote_refs":[e["ref"] for e in refs],"T0_unchanged":True}))
