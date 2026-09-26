from pathlib import Path
root=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_075/tasks/B2/global_followthrough')
p=root/'PROOF.md'
s=p.read_text(encoding='utf-8')
block='More explicitly, for smooth a on S2, latitude averaging and two integrations by parts give integral a(omega)exp(it omega dot d)=2pi/(it)[exp(it)a(d)-exp(-it)a(-d)]+O(t^-2). Apply this to a=(d+omega)conjugate(F) after extracting exp(-it). The next outgoing terms have uniformly smooth angular amplitudes and their integrated errors are O(R^-1) by the same identity. '
while block+block in s:s=s.replace(block+block,block)
p.write_text(s,encoding='utf-8')
p=root/'finalize.py';s=p.read_text(encoding='utf-8');s=s.replace("p.write_text(s.replace(old,new),encoding='utf-8')","p.write_text(s if new in s else s.replace(old,new),encoding='utf-8')");p.write_text(s,encoding='utf-8')
print('Repeated explanatory paragraph removed; finalizer now idempotent')
