import pathlib, sys, hashlib, json, datetime
OUT=pathlib.Path(__file__).resolve().parent
ROOT=OUT.parents[5]
PACKET=ROOT/'results/c018_topology/T038/review_packet002'
OLD=ROOT/'results/c018_topology/T038/review_packet001'
PRIOR=OUT.parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
if sys.argv[1]=='--inventory':
    prior_scope=json.loads((PRIOR/'READ_SCOPE.json').read_text(encoding='utf-8'))
    prior={x['path']:x for x in prior_scope}
    records=[]
    for p in sorted(PACKET.rglob('*')):
        if not p.is_file():continue
        rel=p.relative_to(PACKET).as_posix()
        rec={'packet_relative_path':rel,'bytes':p.stat().st_size,'sha256':digest(p)}
        if rel.startswith('packet001/'):
            old=OLD/rel[len('packet001/'):]
            rec['equal_to_prior_packet_bytes']=p.read_bytes()==old.read_bytes()
            assert rec['equal_to_prior_packet_bytes']
            pr=prior[old.relative_to(ROOT).as_posix()]
            rec['prior_semantic_status']=pr['semantic_status']
            rec['prior_ranges']=pr['read_ranges'];rec['total_lines']=pr['total_lines']
            rec['prior_sha256']=pr['sha256']
            assert rec['sha256']==pr['sha256']
        records.append(rec)
    (OUT/'INVENTORY_AND_REUSE.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
    expected={'CHECKSUMS.sha256':'3acf32deeded4e531084e61ef256c47343a0078fe1cdcc9b3f7e9caa103442b1','STATEMENT.md':'ed80084818cde5ce0ae68874a3c72cf4f8d8a60196d4a3c4d8891ab20bc26e6b','PROOF.md':'68fa453773d7a9af0af20bfcbeee56f91ef87d78a99f8012fa4b7aa315549bdc','OLD_FAMILY_IDENTIFICATION.json':'fa41eef7ca212abae055f0dc35e3eceeb670cf90c7bdb31c6302bd10e1eb1acd'}
    print(json.dumps({k:{'actual':digest(PACKET/k),'expected':h,'match':digest(PACKET/k)==h} for k,h in expected.items()},indent=2))
    print(json.dumps({'old_copies_byte_equal':sum('equal_to_prior_packet_bytes' in x for x in records),'prior_full_semantic':sum(x.get('prior_semantic_status')=='FULL' for x in records)}))
else:
    p=(PACKET/sys.argv[1]).resolve()
    assert p.is_relative_to(PACKET)
    assert 'exact_checks' not in p.parts
    lines=p.read_text(encoding='utf-8-sig').splitlines()
    start=int(sys.argv[2]) if len(sys.argv)>2 else 1
    end=min(int(sys.argv[3]),len(lines)) if len(sys.argv)>3 else len(lines)
    rec={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'packet_relative_path':p.relative_to(PACKET).as_posix(),'sha256':digest(p),'start':start,'end':end,'total_lines':len(lines)}
    print(json.dumps(rec))
    for i in range(start-1,end):print(f'{i+1:04d}: {lines[i]}')
    with (OUT/'READ_LOG.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(rec)+'\n')
