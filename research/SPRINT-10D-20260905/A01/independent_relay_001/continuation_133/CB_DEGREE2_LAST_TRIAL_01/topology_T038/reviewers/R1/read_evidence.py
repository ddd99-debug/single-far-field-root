import pathlib, sys, hashlib, json, datetime
ROOT = pathlib.Path(__file__).resolve().parents[5]
OUT = pathlib.Path(__file__).resolve().parent
PACKET = ROOT / 'results/c018_topology/T038/review_packet001'
INPUTS = {ROOT/'data/c018_topology/T038.md', ROOT/'data/c018_topology/T038.refs/USER_TASK.md'}
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
if sys.argv[1] == '--inventory':
    records = [{'path': str(p.relative_to(ROOT)).replace('\\','/'), 'bytes': p.stat().st_size, 'sha256': digest(p)} for p in sorted(PACKET.rglob('*')) if p.is_file()]
    records += [{'path': str(p.relative_to(ROOT)).replace('\\','/'), 'bytes': p.stat().st_size, 'sha256': digest(p)} for p in sorted(INPUTS)]
    (OUT/'INITIAL_INVENTORY.json').write_text(json.dumps(records, indent=2)+'\n',encoding='utf-8')
    expected={'CHECKSUMS.sha256':'3ff93f2136c9726e34cdfe98425619204014f3b1627ec23940df0e68527d32f3','STATEMENT.md':'df8316ea68e613fd3c6f65641d140350370812918941ca1dd675c23b9f179309','PROOF.md':'7876876b56e1adc96e808253d992a62635e8574d741acf219134591a65929ba4','FAMILY_FREEZE.json':'500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009'}
    print(json.dumps({f:{'actual':digest(PACKET/f),'expected':h,'match':digest(PACKET/f)==h} for f,h in expected.items()},indent=2))
else:
    p=(ROOT/sys.argv[1]).resolve()
    assert p in INPUTS or p.is_relative_to(PACKET)
    assert 'exact_checks' not in p.parts
    lines=p.read_text(encoding='utf-8-sig').splitlines()
    start=int(sys.argv[2]) if len(sys.argv)>2 else 1
    end=min(int(sys.argv[3]),len(lines)) if len(sys.argv)>3 else len(lines)
    record={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'path':str(p.relative_to(ROOT)).replace('\\','/'),'sha256':digest(p),'start':start,'end':end,'total_lines':len(lines)}
    print(json.dumps(record))
    for i in range(start-1,end): print(f'{i+1:04d}: {lines[i]}')
    with (OUT/'READ_LOG.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(record)+'\n')
