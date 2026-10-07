from pathlib import Path
p=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2/global_followthrough/PROOF.md')
s=p.read_text(encoding='utf-8')
old='The corresponding current cross flux is -4pi Im F(d), canceling the positive outgoing k integral|F|^2.'
new='More explicitly, for smooth a on S2, latitude averaging and two integrations by parts give integral a(omega)exp(it omega dot d)=2pi/(it)[exp(it)a(d)-exp(-it)a(-d)]+O(t^-2). Apply this to a=(d+omega)conjugate(F) after extracting exp(-it). The next outgoing terms have uniformly smooth angular amplitudes and their integrated errors are O(R^-1) by the same identity. The corresponding current cross flux is -4pi Im F(d), canceling the positive outgoing k integral|F|^2.'
assert old in s
p.write_text(s if new in s else s.replace(old,new),encoding='utf-8')
root=p.parent
import hashlib
(root/'CHECKSUMS.sha256').write_text('\n'.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.relative_to(root).as_posix() for f in sorted(root.rglob('*')) if f.is_file() and f.name!='CHECKSUMS.sha256')+'\n',encoding='ascii')
print('Standalone packet hashed')
