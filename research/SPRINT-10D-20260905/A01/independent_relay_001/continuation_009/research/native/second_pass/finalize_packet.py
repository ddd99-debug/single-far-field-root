"""Assemble a transparently incomplete blueprint and audit the declared freeze.

No environment modification, no verifier emulation, no old-file writes.
Run `assemble` first and `checksums` after all new memory/review writes finish.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path.cwd().resolve()
PID = 'relay001/continuation_009_second_pass'
OUT = ROOT/'results'/PID
AREAS = [ROOT/p/PID for p in ('results','memory','logs')]
AREAS.append(ROOT/'data'/(PID+'.refs'))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_json(path, value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def check_boundary():
    baseline=json.loads((OUT/'FROZEN_INPUT_BASELINE.json').read_text(encoding='utf-8'))
    changes=[]
    for item in baseline:
        p=(ROOT/item['path']).resolve()
        p.relative_to(ROOT)
        if not p.is_file():
            changes.append({'path':item['path'],'finding':'missing'})
        elif p.stat().st_size!=item['size'] or sha(p)!=item['sha256']:
            changes.append({'path':item['path'],'finding':'byte_change','current_sha256':sha(p)})
    result={'checked_at_utc':datetime.now(timezone.utc).isoformat(),
            'baseline_file_count':len(baseline),'changed_or_missing_count':len(changes),
            'changes':changes,'all_baselined_bytes_preserved':not changes}
    write_json(OUT/'FROZEN_CHECK.json',result)
    if changes:
        raise RuntimeError('Frozen boundary discrepancy; inspect FROZEN_CHECK.json')
    return result

def assemble():
    problem=(ROOT/'data'/(PID+'.md')).read_text(encoding='utf-8')
    original=problem.split('## Independent research protocol',1)[0].rstrip()
    packets=['PHYSICAL_FAMILY_ATTACK.md','JET_TOPOLOGY_ATTACK.md','FORMAL_EXTENSION_ATTACK.md']
    chunks=['# Unresolved original-target working blueprint\n\n'
            'Terminal verdict: **CHECKPOINT**. This file is an assembly of actual '
            'scoped research proofs, followed by the original target verbatim. '
            'It is expressly incomplete as a proof of that target and has not '
            'been sent to the whole-problem verifier. No verified blueprint exists.\n\n'
            'The retained phase comparison and exact execution/verification boundaries '
            'are in RESULT.md, RETAINED_PROOF_COMPARISON.md and VERIFICATION_STATUS.json. '
            'The following complete scoped packets retain their own hypotheses, '
            'source statements, proofs and limitations.\n']
    for name in packets:
        chunks.append('\n---\n\n<!-- source packet: '+name+'; SHA256 '+sha(OUT/name)+' -->\n\n')
        chunks.append((OUT/name).read_text(encoding='utf-8').rstrip()+'\n')
    marker='# theorem thm:original_target\n\n## statement\n\n'
    chunks.append('\n---\n\n'+marker+original+'\n\n## proof\n\n'
        'No complete proof of alternative A or exact physical pair for alternative B '
        'has been obtained. The scoped arguments above do not resolve this statement. '
        'For the selected construction, the first open arrow is formal auxiliary '
        'two-boundary solvability with order-dependent entire-field estimates to a '
        'convergent globally entire incident-field family with exact two-boundary zeros. '
        'The subsequent coefficient-one plane endpoint and original obstacle '
        'admissibility requirements are also unproved. No extra hypothesis is being '
        'added to this original statement.\n')
    blueprint=''.join(chunks)
    (OUT/'blueprint.md').write_text(blueprint,encoding='utf-8')
    recovered=blueprint.split(marker,1)[1].split('\n\n## proof\n\n',1)[0]
    assert recovered==original
    assert not (OUT/'blueprint_verified.md').exists()
    result={'blueprint_complete_original_proof':False,'original_statement_text_exact':True,
            'original_statement_sha256':hashlib.sha256(original.encode()).hexdigest(),
            'scoped_packets':[{ 'file':n,'sha256':sha(OUT/n)} for n in packets],
            'frozen_check':check_boundary()}
    write_json(OUT/'ASSEMBLY_CHECK.json',result)
    print(json.dumps(result,indent=2))

def checksums():
    frozen=check_boundary()
    excluded={OUT/'CHECKSUMS.sha256',ROOT/'logs'/PID/'native.log',ROOT/'logs'/PID/'run_status.json'}
    scope=('The manifest covers current second-pass result, memory, log and reference '
           'files, including supplied references and preserved versions. Excluded: '
           'this manifest itself, and controller-owned live logs native.log and '
           'run_status.json. Their final bytes may be written after this process. '
           'Old first-pass and initial supplied-file preservation is independently '
           'checked by FROZEN_CHECK.json against the 70-file baseline.\n')
    (OUT/'CHECKSUMS_SCOPE.md').write_text(scope,encoding='utf-8')
    paths=sorted({p for area in AREAS for p in area.rglob('*') if p.is_file() and p not in excluded},
                 key=lambda p:p.relative_to(ROOT).as_posix())
    lines=[sha(p)+'  '+p.relative_to(ROOT).as_posix() for p in paths]
    (OUT/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    assert all(sha(ROOT/line[66:])==line[:64] for line in lines)
    print(json.dumps({'manifest_files':len(paths),'hash_verification':True,
                      'frozen_files':frozen['baseline_file_count'],
                      'frozen_changes':frozen['changed_or_missing_count']}))

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'assemble'
    if mode=='assemble':
        assemble()
    elif mode=='checksums':
        checksums()
    else:
        raise SystemExit('Use assemble or checksums')
