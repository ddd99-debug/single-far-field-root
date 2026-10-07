"""Stage-specific adaptation of the already used private archive flow only.

This prepares helper source, not a mathematical approval, Git object or upload.
The original author head is kept distinct from the mathematical parent.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
R = Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
OLD = R / 'continuation_122/CB_4H/resume_bridge001/runtime/publication'
BASE = '1bc1f1b5c3f710a6e8e904b095733426ce0031ef'
STAGE = 'continuation_123/CB_NEXT_01'
sha = lambda b: hashlib.sha256(b).hexdigest()
record = {'at': datetime.now(timezone.utc).isoformat(), 'stage': 'CB-NEXT-01', 'sources': [], 'changes': [], 'remote_writes': 0, 'approval_generated': False}

def replace_once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    record['changes'].append({'old': old, 'new': new})
    return text.replace(old, new)

def save_adapt(source, name, modify):
    raw = source.read_bytes()
    text = modify(raw.decode('utf-8'))
    dest = H / name
    assert not dest.exists(), str(dest)
    dest.write_text(text, encoding='utf-8', newline='\n')
    record['sources'].append({'original': str(source), 'original_sha256': sha(raw), 'adapted': name, 'adapted_sha256': sha(dest.read_bytes())})

def contract(t):
    t = t.replace("BASE = '609bc2a1521f1570cff4396a03b8b1db42061381'", "BASE = '" + BASE + "'")
    t = t.replace("STAGE = 'continuation_122/CB_4H/resume_bridge001'", "STAGE = '" + STAGE + "'")
    t = t.replace('c122-root-approval-pin-v1', 'cb-next-01-root-approval-pin-v1')
    t = t.replace('c122-whitespace-adjudication-v1', 'cb-next-01-whitespace-adjudication-v1')
    t = t.replace('C122 guard', 'CB-NEXT-01 guard').replace('Actual C122 diagnostics', 'Actual CB-NEXT-01 diagnostics')
    return t

def publisher(t):
    t = replace_once(t, 'from c122_contract import approval_guard, whitespace_guard', 'from cb_next_01_contract import approval_guard, whitespace_guard')
    t = replace_once(t, "p.BASE='609bc2a1521f1570cff4396a03b8b1db42061381'", "p.BASE='" + BASE + "'\nORIGINAL_AUTHOR_HEAD='609bc2a1521f1570cff4396a03b8b1db42061381'")
    t = replace_once(t, "ARCHIVE_REF='archive/a01-c122-bridge-01-20261007'", "ARCHIVE_REF='archive/a01-cb-next-01-20261007'")
    t = t.replace('continuation_122/CB_4H/resume_bridge001', STAGE)
    t = t.replace('<!-- A01-C122-BRIDGE-01-T -->', '<!-- A01-CB-NEXT-01 -->')
    t = replace_once(t, 'p.check_pr(pr,p.BASE); p.guards_match', 'p.check_pr(pr,ORIGINAL_AUTHOR_HEAD); p.guards_match')
    t = replace_once(t, "decode().split()[0]==p.BASE,'Original author ref changed'", "decode().split()[0]==ORIGINAL_AUTHOR_HEAD,'Original author ref changed'")
    t = replace_once(t, "'original_author_head':p.BASE", "'original_author_head':ORIGINAL_AUTHOR_HEAD")
    t = t.replace('Archive C122 bridge review and bounded followthrough checkpoint', 'Archive CB-NEXT-01 bounded complete-plane zero-wall research')
    t = t.replace('Frozen author proofs, failed attempts and actual review/submission disposition', 'Exact author derivations, failed attempts and actual review/submission disposition')
    t = t.replace('C122-BRIDGE-01', 'CB-NEXT-01').replace('bridge122.index', 'cb-next-01.index')
    t = t.replace('current C122 diagnostics', 'current CB-NEXT-01 diagnostics')
    return t

save_adapt(OLD / 'c122_contract.py', 'cb_next_01_contract.py', contract)
save_adapt(OLD / 'publish_private_ref.py', 'publish_private_ref.py', publisher)
(H / 'PUBLICATION_ADAPTATION.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'sources_adapted': len(record['sources']), 'mathematical_parent': BASE, 'original_author_head_preserved': True, 'remote_writes': 0, 'approval_generated': False}))
