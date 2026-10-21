"""Check all six actual graphs differ only by the declared family parameters."""
from pathlib import Path
import ast,json,hashlib
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158';C=O/'certificate_013'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def normalized(path,key):
    s=path.read_text(encoding='utf8');before=s
    # Names select only the corresponding frozen input/evaluator/output.
    s=s.replace(f'_{key}.', '_11.').replace(f'_{key} as ev','_11 as ev').replace(f'_{key} import','_11 import')
    substitutions={
        f'KAP={key}.0':'KAP=11.0', f'K0={key}.0':'K0=11.0',
        f'kap=B(F({key}))':'kap=B(F(11))',f'k0=F({key});':'k0=F(11);',
        f'B(F({key}))':'B(F(11))',
        f'kap=B(F({2*key-1},2),F({2*key+1},2),':'kap=B(F(21,2),F(23,2),',
        f'F({2*key+1},2)*eps':'F(23,2)*eps',
        f'ka=F({2*key-1},2)+':'ka=F(21,2)+',
        f'kappa=[[{2*key-1},2],[{2*key+1},2]]':'kappa=[[21,2],[23,2]]',
        f'kappa_interval=[[{2*key-1},2],[{2*key+1},2]]':'kappa_interval=[[21,2],[23,2]]',
    }
    if key==15:
        substitutions.update({'alpha=F(700001,1000000)':'alpha=F(750001,1000000)',
                              'F(235,1000)':'F(196,1000)','F(128,1000)':'F(90,1000)'})
    used=[]
    for a,b in substitutions.items():
        if a in s and a!=b:used.append([a,b]);s=s.replace(a,b)
    tree=ast.parse(s)
    return ast.dump(tree,include_attributes=False),used
def main():
    out=C/'GRAPH_CONSISTENCY_048.json';assert not out.exists()
    patterns=[(C,'ev_{}.py'),(C,'audit_{}.py'),(C,'point_ev_{}.py'),(C,'point_audit_{}.py'),
              (O/'scripts','analytic_013_{}.py'),(O/'scripts','surface_013_{}.py'),(O/'scripts','point_013_{}.py')]
    records=[]
    for folder,pattern in patterns:
        base=folder/pattern.format(11);target,_=normalized(base,11)
        for key in range(11,17):
            p=folder/pattern.format(key);value,changes=normalized(p,key)
            assert value==target,('unexpected graph difference',p.name)
            records.append(dict(family=key,path=p.relative_to(ROOT).as_posix(),sha256=sha(p),
                normalized_AST_sha256=hashlib.sha256(value.encode()).hexdigest(),declared_substitutions=changes))
    result=dict(status='EXACT_SOURCE_GRAPH_PARAMETER_IDENTITY',graphs=records,
        common_surface=dict(J=9,Q=14,degree=23,source_count=4496,orbit_size=8,grouped_dot_length=562,conversion_dot_length=24),
        source_classes={'11,12,13,14,16':dict(alpha=[750001,1000000],D=[196,1000],Dc=[90,1000]),
                        '15':dict(alpha=[700001,1000000],D=[235,1000],Dc=[128,1000])},
        scope='Graph identity only. Each actual coefficient/input, analytic majorant and forward-error recurrence is separately paid; identity does not import an old margin or compiler/hardware conformance.',
        script_sha256=sha(O/'scripts/graph_consistency_048.py'),independent_acceptance=False)
    out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(status=result['status'],checked_graphs=len(records))),flush=True)
if __name__=='__main__':main()
