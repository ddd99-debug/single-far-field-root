"""Make immutable-source navigation without copying or promoting old results."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
def lp(p):
 s=str(Path(p).absolute());return Path(s if s.startswith('\\\\?\\') else '\\\\?\\'+s)
A=lp(Path(__file__).resolve().parents[1]);G=A/'native/generation';C=A/'coordinator'
dest=C/'DEPENDENCY_LINKS_040.md';assert not dest.exists()
rows=[]
for x in json.loads((C/'DEPENDENCY_MATERIALIZATION.json').read_bytes())['objects']:
 p=G/x['restored_path'];b=p.read_bytes();assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']
 rows.append(dict(local_reference=x['restored_path'].replace('\\','/'),commit=x['commit'],path=x['path'],url=x['url'],bytes=x['bytes'],sha256=x['sha256'],kind=x['group']))
for x in json.loads((G/'data/c158.refs/ADDITIONAL_DEPENDENCIES_003.json').read_bytes())['files']:
 p=G/'data/c158.refs/dependencies/C157/fetched'/x['logical_path'];b=p.read_bytes()
 assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']
 rows.append(dict(local_reference=p.relative_to(G).as_posix(),commit=x['remote_commit'],path=x['remote_path'],
  url='https://github.com/ddd99-debug/single-far-field-root/blob/'+x['remote_commit']+'/'+x['remote_path'],
  bytes=x['bytes'],sha256=x['sha256'],kind='C157 source-method additional body'))
intro="""# C158 immutable dependency navigation

This index resolves the original source paths used by the frozen proof. It is a byte/provenance map, not a new acceptance verdict. The actual mathematical dependency boundary is DEPENDENCIES_070.md.

C155 supplies the small-ratio and low-frequency exclusions and the strict necessary collision-energy inequality, with its full proof and original scope. The direct rectangular coverage proof uses C155 plus the six new C158 certificates; it does not require the C157 physical-box theorem. The historical 1122-leaf ledger also retains six original C157 box responsibilities in their unchanged scope. C157 source, arithmetic and interpolation arguments are reused only where their exact formulas were checked; new coefficients, geometries and errors have new C158 certificates.

Source bodies below are already frozen at the listed private commits. No old proof is edited or accepted again by this navigation file. Whole-file primary-paper copies used for local review are not republished; the external source is Spence et al., DOI [10.1002/cpa.20378](https://doi.org/10.1002/cpa.20378), with the actual applied identities and hypotheses reproduced in the C158 proof.

"""
lines=[intro]
for r in rows:lines.append('- ['+r['local_reference']+']('+r['url']+') — SHA-256 '+r['sha256'])
dest.write_text('\n'.join(lines)+'\n',encoding='utf8')
(C/'DEPENDENCY_LINKS_040.json').write_text(json.dumps(dict(at=datetime.now(timezone.utc).isoformat(),records=rows,all_local_raw_bindings_equal=True,new_mathematical_acceptance=False),indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(immutable_links=len(rows),old_source_writes=0)))
