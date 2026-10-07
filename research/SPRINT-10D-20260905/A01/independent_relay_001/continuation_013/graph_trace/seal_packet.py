"""One-time seal; --check is read-only. Never edit a frozen namespace."""
from pathlib import Path
from hashlib import sha256
import argparse,json
from prepare_packet import W,OUT,PID,OLD,preservation,digest,rel,inside,entries
MAN=OUT/'CHECKSUMS.sha256'
LIVE={W/'logs'/PID/'native.log',W/'logs'/PID/'run_status.json'}
ROOTS=[OUT,W/'memory'/PID,W/'logs'/PID,W/'data'/Path(PID+'.refs')]
EXTRA=[W/'AGENTS.md',W/'data'/Path(PID+'.md')]
EXTRA += [W/'.agents/skills'/s/'SKILL.md' for s in [
    'construct-counterexamples','obtain-immediate-conclusions','search-math-results']]
EXTRA += [W/'results/relay001'/name/'CHECKSUMS.sha256' for name,_,_ in OLD]
def inventory():
    found=set()
    for root in ROOTS:
        for p in inside(root).rglob('*'):
            if p.is_file():
                p=inside(p)
                if p!=MAN and p not in LIVE:found.add(p)
    for p in EXTRA:found.add(inside(p))
    return sorted(found,key=rel)
def check():
    report=preservation()
    bad=[]
    names=set()
    for expected,name in entries(MAN):
        p=inside(W/name);names.add(p)
        if not p.is_file():bad.append({'path':name,'error':'missing'})
        elif digest(p)!=expected:bad.append({'path':name,'error':'hash mismatch'})
    inv=set(inventory())
    extra=[rel(p) for p in inv-names]
    absent=[rel(p) for p in names-inv]
    assert not bad and not extra and not absent,(bad,extra,absent)
    assert digest(OUT/'PROOF.md')==digest(OUT/'blueprint.md')
    assert not (OUT/'blueprint_verified.md').exists()
    print(json.dumps({'read_only_check':True,'passed':True,'manifest_sha256':digest(MAN),
        'manifest_entries':len(names),'manifest_self_excluded':True,
        'runtime_exclusions':[rel(p) for p in sorted(LIVE)],
        'old_manifest_entries_checked':report['old_listed_total'],
        'old_manifest_hashes_match':True,'helper_entries_checked':report['helper']['checked_count'],
        'staged_present_entries_checked':report['staged_provenance']['checked_count'],
        'staged_missing_provenance_entries':len(report['staged_provenance']['missing']),
        'unmanifested_owned_files':extra,'native_verifier_invoked':False},indent=2))
def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args()
    if not args.check:
        if MAN.exists():raise FileExistsError('Already frozen')
        preservation()
        for name in ['RESULT.md','STATEMENT.md','PROOF.md','blueprint.md','STATE_DELTA.json',
                     'DEPENDENCY_GRAPH.mmd','RESUME.md','FAILURES.md','INTEGRITY_REPORT.json']:
            assert (OUT/name).is_file(),name
        data=''.join(digest(q)+'  '+rel(q)+'\n' for q in inventory())
        MAN.write_text(data,encoding='utf-8',newline='')
    check()
if __name__=='__main__':main()
