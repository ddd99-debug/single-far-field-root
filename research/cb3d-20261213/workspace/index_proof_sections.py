"""Index complete readable mathematical sources by their natural proof sections for resumed reading."""
import hashlib
import json
import re
import sqlite3
from collections import defaultdict, Counter
from pathlib import Path
from map_rethlas_history import from_git, structured

root = Path(__file__).resolve().parent
source_db = sqlite3.connect("file:" + (root / "history.sqlite").as_posix() + "?mode=ro", uri=True)
out = sqlite3.connect(root / "proof-sections.sqlite")
out.executescript("""
create table if not exists items (id integer primary key, raw_oid text, kind text, source_key text, path text,
 text_hash text, nbytes integer, notes text, unique(raw_oid,kind,source_key));
create table if not exists blocks (id integer primary key,item_id integer, start_line integer, end_open integer, heading text, body text, body_hash text);
create index if not exists by_item on blocks(item_id,start_line);
create index if not exists by_text on blocks(body_hash);
create virtual table if not exists search using fts5(heading,body,content='blocks',content_rowid='id');
""")
proof_name = re.compile(r"(?i)(proof|derivation|theorem|countertest|counterexample|failure|obstruction|blueprint|candidate|mathematical.adjudication|cauchy.match|actual.(?:field|response|forcing|source|operator)|math[_-]\d|^(?:[NSP]|CLAIMS?|STATEMENT)(?:[._-]|$))")
heads = re.compile(r"^(?:#{1,6} +\S|\\(?:sub)*section\*?\{|(?:Theorem|Lemma|Proposition|Corollary|Step|Claim)\s+\w+[\s.<:(])")
pathmap = defaultdict(list)
for oid,p in source_db.execute("select oid,path from path"):
    parts=p.lower().split("/")
    if not p.startswith("research/") or any(a=="2d" or "cb2d" in a or "cb-2d" in a for a in parts):
        continue
    if parts[-1].endswith((".md",".tex",".txt",".lean")) and (
        proof_name.search(parts[-1]) or parts[-1].endswith(".lean") or "/fact_graph/facts/" in p):
        pathmap[oid].append(p)

rr=json.loads((root/"rethlas-history.json").read_bytes())
requests=defaultdict(list)
for key,r in rr["requests"].items():
    oid,p=min(r["files"],key=lambda a:(len(a[1]),a[1],a[0]))
    requests[oid].append((key,p))
returns=defaultdict(list)
for key,r in rr["returns"].items():
    oid,p=min(r["files"],key=lambda a:(len(a[1]),a[1],a[0]))
    returns[oid].append((key,p))
late={j["payload_blob"]:j["stage"] for j in json.loads((root/"pharos-later-bindings.json").read_bytes())}
def sha(s):
    return hashlib.sha256(s.encode("utf8")).hexdigest()
def add(oid,kind,key,path,body,notes):
    s=body.replace("\r\n","\n").replace("\r","\n")
    digest=sha(s)
    cur=out.execute("insert or ignore into items(raw_oid,kind,source_key,path,text_hash,nbytes,notes) values(?,?,?,?,?,?,?)",
                    (oid,kind,key,path,digest,len(s.encode()),notes))
    if not cur.rowcount:
        return
    iid=cur.lastrowid; lines=s.splitlines(keepends=True)
    begins=[0]+[n for n,x in enumerate(lines) if n and heads.match(x)]+[len(lines)]
    assembled=hashlib.sha256()
    for a,b in zip(begins,begins[1:]):
        if b<=a: continue
        txt="".join(lines[a:b]);assembled.update(txt.encode())
        heading=lines[a].strip()[:240] if heads.match(lines[a]) else ""
        bid=out.execute("insert into blocks(item_id,start_line,end_open,heading,body,body_hash) values(?,?,?,?,?,?)",
                        (iid,a+1,b+1,heading,txt,sha(txt))).lastrowid
        out.execute("insert into search(rowid,heading,body) values(?,?,?)",(bid,heading,txt))
    assert assembled.hexdigest()==digest
saved_requests=set();saved_returns=set()
for ix,(oid,data) in enumerate(from_git(set(pathmap)|set(requests)|set(returns)|set(late))):
    if oid in pathmap:
        p=min(pathmap[oid],key=lambda s:(len(s),s))
        add(oid,"archived-text","file",p,data.decode("utf-8-sig",errors="replace"),
            "Complete normalized source. File name selects reading candidates, not proof status. Exact bytes in the Git object.")
    if oid in requests or oid in returns or oid in late:
        obj=json.loads(data)
        for node in structured(obj):
            st,pr=node.get("statement"),node.get("proof")
            if isinstance(st,str) and isinstance(pr,str):
                k=sha(st)+"/"+sha(pr)
                for expect,p in requests.get(oid,[]):
                    if k==expect:
                        add(oid,"rethlas-proof",k,p,pr,"Exact parsed proof text; review bindings tracked separately.")
                        saved_requests.add(k)
                if oid in late:
                    add(oid,"pharos-late-proof",late[oid],late[oid],pr,"Original full submitted proof including appended evidence.")
            report=node.get("verification_report"); v=node.get("verdict")
            if isinstance(report,dict) and v in {"correct","wrong"}:
                core=dict(verdict=v,verification_report=report,repair_hints=node.get("repair_hints",""))
                k=sha(json.dumps(core,ensure_ascii=False,sort_keys=True,separators=(",",":")))
                for expect,p in returns.get(oid,[]):
                    if k==expect:
                        add(oid,"rethlas-review",k,p,json.dumps(core,ensure_ascii=False,indent=2),
                            "Exact semantic review record. Candidate linkage and byte-bound receipts are separate.")
                        saved_returns.add(k)
    if ix%250==0:out.commit()
out.commit()
assert len(saved_requests)==len(rr["requests"]) and len(saved_returns)==len(rr["returns"])
summary=dict(items=dict(out.execute("select kind,count(*) from items group by kind")),
             blocks=out.execute("select count(*) from blocks").fetchone()[0],
             distinct_block_digests=out.execute("select count(distinct body_hash) from blocks").fetchone()[0],
             normalized_bytes=out.execute("select sum(nbytes) from items").fetchone()[0],
             scope="Navigation of full section texts. Machine parsing and digest checks do not certify semantic reading or proofs.")
(root/"proof-sections-summary.json").write_bytes((json.dumps(summary,indent=2)+"\n").encode())
print(json.dumps(summary))
