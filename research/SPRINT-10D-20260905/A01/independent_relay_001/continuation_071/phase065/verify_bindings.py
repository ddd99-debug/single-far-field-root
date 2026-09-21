from pathlib import Path
import datetime,hashlib,json,sys
p=Path(__file__).resolve().parent
workspace=p.parents[3]
checks=[]
for name in ['REQUEST_BINDING.json','REQUEST_BINDING_REQ2.json']:
    data=json.loads((p/name).read_bytes())
    entries=data.get('files',[])+data.get('dependencies',[])
    if 'statement' in data: entries += [data['statement'],data['proof'],data['request']]
    for e in entries:
        q=Path(e['path'])
        if not q.is_absolute(): q=p/q
        q=q.resolve()
        assert q.is_relative_to(workspace),str(q)
        b=q.read_bytes()
        assert len(b)==e['bytes'],str(q)
        assert hashlib.sha256(b).hexdigest()==e['sha256'],str(q)
        checks.append({'binding':name,'path':q.relative_to(workspace).as_posix(),'bytes':len(b),'sha256':e['sha256']})
for n in [1,2]:
    suf='' if n==1 else '_REQ2'
    req=json.loads((p/f'request{n}_actual.json').read_bytes())
    sb=(p/f'SUBMITTED_STATEMENT{suf}.md').read_bytes()
    pb=(p/f'SUBMITTED_PROOF{suf}.md').read_bytes()
    assert req['statement'].encode('utf8')==sb
    assert req['proof'].encode('utf8')==pb
    response=p/f'resp{n}_structured.json'
    if response.exists():
        r=json.loads(response.read_bytes())
        assert r['statement'].encode('utf8')==sb
        w=json.loads((p/f'resp{n}_wrapper.json').read_bytes())
        assert w.get('structuredContent',r)==r
        assert json.loads((p/f'resp{n}_textblock0_exact.txt').read_bytes())==r
        checks.append({'request':n,'returned_statement_match':True,'text_structured_wrapper_match':True,'verdict':r['verdict']})
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'all_pass':True,'checks':checks,'not_mathematical_premise':True}
target=p/(sys.argv[1] if len(sys.argv)>1 else 'BINDINGS_RECHECK.json')
assert target.resolve().is_relative_to(p)
target.write_bytes(json.dumps(out,indent=2).encode('utf8'))
print(json.dumps({'file':target.name,'checks':len(checks),'all_pass':True,'utc':out['utc']}))
