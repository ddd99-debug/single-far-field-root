"""N-only read-only corpus inspection; writes only its own append-only audit log."""
import sys,json,re,hashlib,datetime
from pathlib import Path
W=Path.cwd().resolve()
OUT=W/'results/c018_topology/T012/corpus_gate'
IN=W/'inputs/c107'
def rows(name):
    with (IN/name).open(encoding='utf-8') as f:
        for line in f: yield json.loads(line)
def emit(x): print(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False))
def safe(p):
    p=(W/p).resolve(); p.relative_to(W); return p
def run():
    mode=sys.argv[1]
    if mode=='lookup':
        pat=re.compile(sys.argv[2],re.I); cap=int(sys.argv[3]) if len(sys.argv)>3 else 80; count=0
        for r in rows('BLOB_INDEX.jsonl'):
            aliases=[a for a in r['aliases'] if pat.search(a['path'])]
            if aliases:
                count+=1
                if count<=cap: emit(dict(oid=r['blob_oid'],lines=r['line_count'],bytes=r['bytes'],aliases=aliases,minimal=r['minimal_locatable_commits'],order=r['earliest_order'],pre=r['pre_C106_reachable']))
        emit({'matching_blobs':count,'displayed':min(count,cap),'limit':cap})
    elif mode in ('read','headings'):
        source=sys.argv[2]
        if re.fullmatch('[0-9a-f]{40}',source): p=IN/'corpus_text'/f'{source}.txt'
        else: p=safe(Path(source))
        raw=p.read_bytes(); lines=raw.decode('utf-8-sig').splitlines()
        a=int(sys.argv[3]) if len(sys.argv)>3 else 1; b=int(sys.argv[4]) if len(sys.argv)>4 else len(lines)
        emit({'source':str(p.relative_to(W)),'sha256':hashlib.sha256(raw).hexdigest(),'total_lines':len(lines),'range':[a,min(b,len(lines))]})
        for i in range(a-1,min(b,len(lines))):
            if mode=='read' or re.match(r'\s*(#{1,6} |\\(?:sub)*section|\\begin\{(?:lemma|theorem|proposition))',lines[i]): emit(f'{i+1}: {lines[i]}')
    elif mode=='units':
        pat=re.compile(sys.argv[2],re.I); cap=int(sys.argv[3]) if len(sys.argv)>3 else 100; count=0
        for r in rows('CLAIM_INDEX.jsonl'):
            if pat.search(r['heading']):
                count+=1
                if count<=cap: emit({k:r[k] for k in ('id','path','heading','minimal_locatable_commits','pre_C106_reachable')})
        emit({'matching_units':count,'displayed':min(count,cap),'limit':cap})
    elif mode=='inventory':
        scope=json.loads((IN/'CORPUS_SCOPE.json').read_text(encoding='utf-8-sig'))
        refs=json.loads((IN/'REMOTE_REFS.json').read_text(encoding='utf-8-sig'))
        graph=json.loads((IN/'COMMIT_PARENTS.json').read_text(encoding='utf-8-sig'))
        emit({k:v for k,v in scope.items() if k not in ('PR_heads_open_closed','heads_increment_classification')})
        emit({'remote_refs':refs,'graph_vertices':len(graph),'known_missing_parent_vertices':sorted({p for ps in graph.values() for p in ps}-set(graph))})
    else: raise ValueError(mode)
if __name__=='__main__':
    import io,contextlib
    buffer=io.StringIO();error=None
    try:
        with contextlib.redirect_stdout(buffer):run()
    except Exception as ex:error=repr(ex)
    output=buffer.getvalue()
    with (OUT/'N_SCRIPT_REQUEST_OUTPUT.jsonl').open('a',encoding='utf-8') as f:
        f.write(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'argv':sys.argv,'output':output,'error':error},ensure_ascii=False)+'\n')
    print(output,end='')
    if error: raise RuntimeError(error)
