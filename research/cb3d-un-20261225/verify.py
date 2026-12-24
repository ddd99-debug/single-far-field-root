"""Check archived bytes, native receipt bindings and elementary constants. Python 3.10+."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import zipfile
import re
from fractions import Fraction as F

BASE=Path(__file__).resolve().parent

def sha(b):
    return hashlib.sha256(b).hexdigest()

def require(flag, text):
    if not flag:
        raise ValueError(text)

def verify(files, repo=None):
    def rd(f):
        return files[f].decode("utf8").replace("\r\n","\n")
    expected={x[66:]:x[:64] for x in rd("SHA256SUMS").splitlines()}
    require(set(expected)==set(files)-{"SHA256SUMS"},"inventory")
    for p,h in expected.items():
        require(sha(files[p])==h,p)
    for i in sorted({p.rsplit("/",1)[0] for p in files if p.endswith("/binding.json")}):
        j=lambda p:json.loads(rd(i+"/"+p+".json"))
        b=j("binding")
        statement=rd(i+"/statement.md")
        proof=rd(i+("/blueprint_verified.md" if b["verdict"]=="correct" else "/blueprint.md"))
        require(sha(statement.encode())==b["statement_sha256"],i+" statement")
        require(sha(proof.encode())==b["proof_sha256"],i+" proof")
        request=j("request")
        require(request==dict(statement=statement,proof=proof),i+" request")
        prompt=f'Run_id: {b["run_id"]}. Statement: {statement}. Proof:\n{proof}\n\nUse AGENTS.md to verify the above proof for the statement.'
        require(rd(i+"/prompt.md")==prompt,i+" prompt")
        reply=j("return")
        worker=j("verification")
        require(reply["statement"]==statement and b["verdict"]==worker["verdict"],i+" status")
        for k in ("verification_report","repair_hints","verdict"):
            require(reply.get(k)==worker.get(k),i+" "+k)
        if b["verdict"]=="correct":
            require(not worker["verification_report"].get("critical_errors") and not worker["verification_report"].get("gaps"),i+" nonempty objections")
        print(i,b["verdict"],b["proof_sha256"])
    require(statement==rd("statement.md") and proof==rd("radiation.md"),"last native manuscript")
    for p in files:
        if not p.endswith(".md") or p.startswith("native/"):
            continue
        for link in re.findall(r"\[[^]\n]+\]\(([^)\n]+)\)",rd(p)):
            if "://" in link or link.startswith("#") or ".md" not in link:
                continue
            import posixpath
            dest=posixpath.normpath(posixpath.join(posixpath.dirname(p),link.split("#")[0]))
            require(dest in files,p+" -> "+link)
    rows=[z.split("\t") for z in rd("sources.tsv").splitlines()[1:]]
    for key,commit,path,digest in rows:
        require(re.fullmatch("[0-9a-f]{40}",commit) and re.fullmatch("[0-9a-f]{64}",digest),key)
        if repo:
            data=subprocess.check_output(["git","--git-dir="+str(repo),"show",commit+":"+path])
            require(sha(data)==digest,"frozen source "+key)
    require(next(x[-1] for x in rows if x[0]=="CR-PROBLEM")==sha(files["problem.md"]),"problem")
    # The seed comparison uses only 3 < pi < 22/7 and b > 2 pi.
    upper=1+F(7,1)/(1-F(12,36))
    lower=1+F(2*36,3)
    require(lower-upper>4*F(22,7),"eight-mode bound")
    require(F(12,1)/(1+36)<F(8,3),"triplet at the second positive root")
    print("verified",len(files),"files",len(rows),"source rows", "with source bytes" if repo else "without source bytes")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip",type=Path,help="read archive instead of this directory")
    parser.add_argument("--git-dir",type=Path,help="optional repository containing frozen history")
    a=parser.parse_args()
    if a.zip:
        with zipfile.ZipFile(a.zip) as z:
            require(z.testzip() is None and len(set(z.namelist()))==len(z.namelist()),"zip")
            content={p:z.read(p) for p in z.namelist()}
    else:
        content={p.relative_to(BASE).as_posix():p.read_bytes() for p in BASE.rglob("*") if p.is_file() and p.name!="CB-UN-20261225.zip" and "__pycache__" not in p.parts}
    verify(content,a.git_dir)
