"""Confined byte binding, full structural evidence audit, and pre-run adaptation."""
from pathlib import Path
from fractions import Fraction
import hashlib,json,difflib,datetime
ROOT=Path.cwd().resolve()
PID='relay001/continuation_016_mellin_borel'
REF=ROOT/'data'/f'{PID}.refs'
OUT=ROOT/'results'/PID
LOG=ROOT/'logs'/PID
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,b):
    p=p.resolve();assert p.is_relative_to(OUT) or p.is_relative_to(LOG)
    p.parent.mkdir(parents=True,exist_ok=True)
    assert not p.exists(),str(p)
    p.write_bytes(b)
bindings=[]
for line in (REF/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    expected,name=line.split(None,1);name=name.strip().replace('\\','/')
    p=(REF/name).resolve();assert p.is_relative_to(REF)
    b=p.read_bytes();assert sha(b)==expected.lower(),name
    bindings.append({'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':sha(b)})
manifest=json.loads((REF/'REFS_BINDINGS.json').read_text(encoding='utf-8-sig'))
# Check every staged binding; origin paths are never resolved or read.
manifest_checked=[]
def walk(v):
    if isinstance(v,dict):
        if 'staged_relative_path' in v:
            p=(REF/v['staged_relative_path']).resolve();assert p.is_relative_to(REF)
            b=p.read_bytes();assert len(b)==v['bytes'] and sha(b)==v['sha256']
            manifest_checked.append(v['staged_relative_path'])
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
walk(manifest)
evidence=[]
for p in sorted(REF.rglob('*.json')):
    j=json.loads(p.read_text(encoding='utf-8-sig'))
    def leaves(v):
        if isinstance(v,dict):return sum(leaves(x) for x in v.values())
        if isinstance(v,list):return sum(leaves(x) for x in v)
        return 1
    row={'path':str(p.relative_to(REF)),'all_leaf_values_parsed':leaves(j),'sha256':sha(p.read_bytes())}
    if isinstance(j,dict) and j.get('block')=='02' and 'blocks' in j:
        Q=int(j['arithmetic_scale']);assert Q==10**110
        def interval(v):
            lo,hi=map(int,v);assert lo<=hi;return lo,hi
        roots=[interval(v) for v in j['root_intervals']]
        assert Fraction(4)<Fraction(roots[0][0],Q)<Fraction(roots[0][1],Q)<Fraction(9,2)
        assert Fraction(77,10)<Fraction(roots[1][0],Q)<Fraction(roots[1][1],Q)<8
        for pair in j['root_endpoint_function_intervals']:
            lo,hi=map(interval,pair);assert lo[1]<0<hi[0] or hi[1]<0<lo[0]
        degrees=[];nrows=0;mx=0
        for block in j['blocks']:
            ns=block['degrees'];assert ns==list(range(2+block['parity'],130,2))
            assert len(ns)==len(block['pivots'])==len(block['multipliers'])==len(block['inverse_row_bound_numerators'])
            for piv in block['pivots']:
                re,im=map(interval,piv);assert not(re[0]<=0<=re[1] and im[0]<=0<=im[1])
            for z in block['multipliers']:
                for v in z:interval(v)
            for value in block['inverse_row_bound_numerators']:
                value=int(value);assert 0<value<13*Q;mx=max(mx,value)
            degrees+=ns;nrows+=len(ns)
        assert sorted(degrees)==list(range(2,130))
        assert mx==int(j['computed_inverse_bound_numerator'])
        assert Fraction(*map(int,j['tail_exact_rational']))<Fraction(1,10**100)
        row.update({'all_rows_checked':nrows,'all_pivots_exclude_zero':True,'maximum_inverse_numerator':str(mx),'scale':str(Q),'mathematical_scope':'Stored enclosures structurally checked; rerun source independently supplies arithmetic.'})
    evidence.append(row)
adapt=[]
for name,dest in [('mixed_code/certify_blocks.py','certify_blocks.py'),('local_mellin/exact_attacks.py','local_mellin_exact.py')]:
    original=(REF/name).read_bytes();new=original
    if 'certify' in name:
        old=b'continuation_016_mixed_lower';assert new.count(old)==1
        new=new.replace(old,b'continuation_016_mellin_borel')
    else:
        assert new.count(b"with_name('exact_output.json')")==1
        new=new.replace(b"with_name('exact_output.json')",b"with_name('local_mellin_exact_output.json')")
    save(OUT/'archive'/('staged_'+dest),original)
    save(OUT/dest,new)
    diff=''.join(difflib.unified_diff(original.decode().splitlines(True),new.decode().splitlines(True),fromfile=name,tofile=dest))
    save(OUT/'archive'/(dest+'.adaptation.diff'),diff.encode())
    adapt.append({'source':name,'original_sha256':sha(original),'adapted':str((OUT/dest).relative_to(ROOT)),'adapted_sha256':sha(new),'diff':str((OUT/'archive'/(dest+'.adaptation.diff')).relative_to(ROOT))})
report={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'bindings':bindings,'manifest_staged_entries_checked':manifest_checked,'complete_json_structure_checks':evidence,'adaptations_saved_before_execution':adapt,'scope':'No status or source label is a proof premise. No origin path read. No source executed by this preparation script.'}
save(LOG/'source_binding_and_adaptation.json',(json.dumps(report,indent=2)+'\n').encode())
print(json.dumps({'bound_files':len(bindings),'manifest_entries':len(manifest_checked),'json_files_fully_parsed':len(evidence),'adaptations':adapt},indent=2))
