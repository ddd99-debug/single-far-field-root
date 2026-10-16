import sys,json,hashlib,datetime,pathlib
root=pathlib.Path.cwd().resolve()
ledger=root/'runtime/R3/READ_LEDGER.jsonl'
for spec in sys.argv[1:]:
    parts=spec.split('::')
    p=(root/parts[0]).resolve()
    if not p.is_relative_to(root): raise RuntimeError('Outside workspace')
    data=p.read_bytes(); lines=data.decode('utf-8-sig').splitlines()
    ranges=[]
    if len(parts)==1: ranges=[(1,len(lines))]
    else:
        for pair in parts[1].split(','):
            a,b=pair.split('-');ranges.append((int(a),min(int(b),len(lines))))
    record={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'review':'R003/R3','path':p.relative_to(root).as_posix(),'sha256':hashlib.sha256(data).hexdigest(),'line_count':len(lines),'ranges':ranges}
    with ledger.open('a',encoding='utf-8') as f:f.write(json.dumps(record)+'\n')
    print(json.dumps(record))
    for a,b in ranges:
        print('\n'.join(f'{i}: {lines[i-1]}' for i in range(a,b+1)))
