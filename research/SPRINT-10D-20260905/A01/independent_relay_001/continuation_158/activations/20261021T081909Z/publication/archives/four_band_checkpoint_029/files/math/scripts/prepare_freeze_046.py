"""Order the complete proof by logical dependency, preserving producer040."""
from pathlib import Path
P=Path(__file__).resolve().parent
s=(P/'freeze_author_040.py').read_text(encoding='utf8')
s=s.replace('    parts.append(red)\n','')
old="    parts.append(shared.replace('Their diagnostics are E0<6.057e-6, E1<.002295.','The present six-family constants are given separately below.'))\n"
assert old in s;s=s.replace(old,'')
anchor="    continuous=read(O/'CONTINUOUS_CERTIFICATE_PROOF_017.md')\n"
s=s.replace(anchor,old+anchor)
s=s.replace('    parts += [completion,cov,closure]','    parts += [red,completion,closure,cov]')
old="CHECKPOINT: author mathematical/numerical package complete; independent native review pending. The original K, unit waves, all0<rho<1, all0<k<=20 and exactly six signed axes are retained. Numerical implementation premises are explicit; no Goal/publication or independent-acceptance action is taken."
new=old+" The proof first fixes the carried dependency boundary, then proves quartic geometry, exact fields and tails, actual node/operation errors, continuous observation and surface norms, the full-Green transfer, executed margins, physical closure and exact coverage. The mathematical main theorem and its proof are last. The verbatim operational task is supplied separately."
assert old in s;s=s.replace(old,new)
p=P/'freeze_author_047.py';assert not p.exists();compile(s,str(p),'exec');p.write_text(s,encoding='utf8')
print('Prepared freeze_author_047.py; no packet or completion claim generated.')
