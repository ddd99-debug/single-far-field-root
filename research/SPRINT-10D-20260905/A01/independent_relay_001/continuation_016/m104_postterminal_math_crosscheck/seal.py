from pathlib import Path
import hashlib,json,datetime

ROOT=Path(__file__).resolve().parent
B=ROOT.parent.parent
C=B/'continuation_016/complete_actual_qtail_candidate'
N=B/'.runtime/verification/results/20260910T213931Z_05f1d1aa2cd7'
def sha(b): return hashlib.sha256(b).hexdigest()
def put(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    assert not p.exists(),str(p)
    p.write_bytes(b)
def js(p,x): put(p,(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode())
catalog=json.loads((C/'INPUT_BINDINGS.json').read_bytes())
ids=['S001','S002','S004','S006','S009','S014','S016','S019']
items=[('native_borel_audit.md',N/'borel_audit/audit.md','complete mathematical report'),('native_composition_crosscheck.md',N/'composition_crosscheck/composition_crosscheck.md','complete mathematical report'),('M104_STATEMENT.md',C/'STATEMENT.md','complete theorem statement'),('M104_FRESH_SCOPE.md',C/'FRESH_SCOPE.md','complete acceptance scope')]
selected=[]
for ident in ids:
    ent=next(x for x in catalog['sources'] if x['id']==ident)
    p=C/ent['public_snapshot_alias']; raw=p.read_bytes()
    assert len(raw)==ent['bytes'] and sha(raw)==ent['sha256']
    assert raw==Path(ent['original_path']).read_bytes()
    items.append((p.name,p,'complete mathematical source'))
    selected.append(ent)
bind=[]
for name,p,role in items:
    raw=p.read_bytes(); dest=ROOT/'sources'/name; put(dest,raw)
    assert dest.read_bytes()==raw
    bind.append(dict(source=str(p),snapshot=dest.relative_to(ROOT).as_posix(),bytes=len(raw),sha256=sha(raw),role=role,reading='complete text actually read; see READING_RECORD'))
js(ROOT/'SOURCE_BINDINGS.json',dict(format='M104-postterminal-author-crosscheck-source-v1',sources=bind,selected_original_catalog_records=selected,catalog_source=str(C/'INPUT_BINDINGS.json'),catalog_sha256=sha((C/'INPUT_BINDINGS.json').read_bytes()),mathematical_acceptance_from_hash=False))
js(ROOT/'READING_RECORD.json',dict(format='actual-reading-record-v1',records=[
dict(tool_chunk='7ee138',read='Initial combined native report read',limitation='Outer result truncated; not relied on as complete coverage alone.'),
dict(tool_chunk='ec4bc9',read='Borel report lines146-165; composition report opening18lines; full report sizes/line counts/hashes'),
dict(tool_chunk='7ec1ff',read='Borel report lines111-146 and actual INPUT_BINDINGS selected records'),
dict(tool_chunk='915f7b',read='Borel report lines1-110, complete untruncated; with two prior ranges covers all165lines'),
dict(tool_chunk='07a958',read='Complete composition report283lines, untruncated'),
dict(tool_chunk='1af1ae',read='Complete S01426777bytes'),
dict(tool_chunk='a752f4',read='Complete S01630068bytes'),
dict(tool_chunk='ff9804',read='Complete S01930820bytes'),
dict(tool_chunk='0cb435',read='Complete S00423551bytes'),
dict(tool_chunk='4e1fcb',read='Complete S00619199bytes'),
dict(tool_chunk='5d3a24',read='Complete S00214348bytes and S0013859bytes'),
dict(tool_chunk='595a29',read='Complete official STATEMENT7567bytes,FRESH_SCOPE11890bytes,S009diff1027bytes')],not_read_or_executed=['M105R live outputs','full raw finite arithmetic certificate and driver in this bounded task','original full moment-instance package in this bounded task','full original T1-T5 source in this bounded task','other native memory/session/transport audits','any mathematical driver execution'],root_reported_terminal=dict(run='20260910T213931Z_05f1d1aa2cd7',status='correct',critical_errors=0,gaps=0,label='ROOT_REPORTED; not a raw terminal receipt or a mathematical premise'),audit_type='AUTHOR post-terminal mathematical crosscheck, not fresh verifier'))
manifest=[]
for p in sorted(ROOT.rglob('*')):
    if p.is_file():
        raw=p.read_bytes();manifest.append(dict(path=p.relative_to(ROOT).as_posix(),bytes=len(raw),sha256=sha(raw)))
js(ROOT/'MANIFEST.json',dict(format='noncircular-file-manifest-v1',entries=manifest))
for e in manifest:
    raw=(ROOT/e['path']).read_bytes();assert len(raw)==e['bytes'] and sha(raw)==e['sha256']
for e in bind:
    raw=Path(e['source']).read_bytes();assert raw==(ROOT/e['snapshot']).read_bytes() and sha(raw)==e['sha256']
js(ROOT/'SEAL.json',dict(at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='SEALED_AUTHOR_CROSSCHECK',manifest_sha256=sha((ROOT/'MANIFEST.json').read_bytes()),audit_sha256=sha((ROOT/'AUDIT.md').read_bytes()),source_count=len(bind),manifest_entries=len(manifest),all_source_bytes_unchanged=True,all_snapshot_readbacks_equal=True,new_gap_found_in_assigned_analytic_chain=False,finite_computation_executed=False,scope='Analytic whole B17 to actual/central type to selected QTAIL contradiction only. Separate root finite/moment reviews not duplicated.'))
print(json.dumps(json.loads((ROOT/'SEAL.json').read_bytes()),indent=2))
