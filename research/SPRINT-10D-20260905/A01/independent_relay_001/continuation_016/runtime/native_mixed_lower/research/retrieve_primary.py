"""Public-primary retrieval, lane-contained bytes and extraction; no installation."""
from pathlib import Path
import urllib.request,datetime,json,hashlib,sys,traceback
BASE=Path.cwd(); PID="relay001/continuation_016_mixed_lower"
DEST=BASE/"data"/(PID+".refs")/"retrieval";DEST.mkdir(exist_ok=True)
report={"started_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"requests":[],"python":sys.version}
url="https://arxiv.org/pdf/nlin/0609025"
try:
    request=urllib.request.Request(url,headers={"User-Agent":"Academic proof audit"})
    with urllib.request.urlopen(request,timeout=45) as response: raw=response.read()
    p=DEST/"Pauls_Frisch_nlin0609025.pdf"
    if p.exists():raise FileExistsError(p)
    p.write_bytes(raw)
    report["requests"].append({"url":url,"path":str(p.relative_to(BASE)),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()})
    from pypdf import PdfReader
    reader=PdfReader(p)
    text="\n".join("PAGE "+str(i+1)+"\n"+(page.extract_text() or "") for i,page in enumerate(reader.pages))
    out=DEST/"Pauls_Frisch_nlin0609025.txt";out.write_text(text,encoding="utf-8")
    report["extraction"]={"path":str(out.relative_to(BASE)),"pages":len(reader.pages),"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),"characters":len(text)}
except Exception as exc:
    report["failure"]=repr(exc);traceback.print_exc()
finally:
    report["finished_utc"]=datetime.datetime.now(datetime.timezone.utc).isoformat()
    (BASE/"logs"/PID/"primary_retrieval.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))

