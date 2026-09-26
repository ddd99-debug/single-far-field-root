from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

root = Path(__file__).resolve().parent
proof2 = (root / 'PROOF_v2.md').read_text(encoding='utf-8')
old_ratio = 'every ratio c_m/c_M is bounded, and z^{m-M}->0 for m<M.'
new_ratio = 'every ratio c_m/c_M with m!=0 is bounded, and z^{m-M}->0 for m<M with m!=0.'
old_source = 'For any smooth exterior w with boundary trace g, zero extension through a physical obstacle has, for compactly supported test psi, the complete signed source'
new_source = 'For any smooth exterior homogeneous Helmholtz solution w, satisfying (Delta+k^2)w=0 in the exterior and having boundary trace g, zero extension through a physical obstacle has, for compactly supported test psi, the complete signed source'
assert proof2.count(old_ratio) == 1
assert proof2.count(old_source) == 1
proof3 = proof2.replace(old_ratio, new_ratio).replace(old_source, new_source)
# Preserve the internal title as well: the lead requested exactly two textual repairs.
(root / 'PROOF_v3.md').write_text(proof3, encoding='utf-8')
(root / 'STATEMENT_v3.md').write_bytes((root / 'STATEMENT_v2.md').read_bytes())
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
binding = {
    'created_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'Exactly two wording repairs to preserved v2; statement unchanged; no additional mathematics',
    'internal_title_note': 'PROOF_v3 retains its v2 statement-title reference because STATEMENT_v3 is byte-identical to v2 and only the two authorized proof sentences were changed.',
    'repairs': [
        {'section': '5a', 'old': old_ratio, 'new': new_ratio},
        {'section': '8', 'old': old_source, 'new': new_source}
    ],
    'files': [{'path': p.name, 'sha256': sha(p)} for p in [root/'STATEMENT_v2.md',root/'PROOF_v2.md',root/'STATEMENT_v3.md',root/'PROOF_v3.md']]
}
(root/'REVIEW_BINDING_v3.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
checksums = [sha(p)+'  '+p.relative_to(root).as_posix() for p in sorted(root.rglob('*'))
             if p.is_file() and p.name != 'CHECKSUMS.sha256']
(root/'CHECKSUMS.sha256').write_text('\n'.join(checksums)+'\n',encoding='utf-8')
print(json.dumps(binding,indent=2))
