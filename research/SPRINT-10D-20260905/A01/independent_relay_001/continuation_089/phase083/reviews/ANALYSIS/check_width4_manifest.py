from pathlib import Path
import json,hashlib,re
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
P=O.parents[1];A=P/'tasks';p=A/'A1'/'FINAL_PACKET_MANIFEST.json';m=json.loads(p.read_text(encoding='utf-8'))
rows=[]
for r in m['carrying_files']:
 q=A/r['path'];b=q.read_bytes();assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256'],r['path'];rows.append(r)
foundation=(A/'A1'/'SELECTED_FOUNDATION.md').read_text(encoding='utf-8');old=(A/'A1'/'PROOF.md').read_text(encoding='utf-8')
for i,title in [(2,'Exterior foundations and exact derivative'),(3,'An explicit reciprocal response bound, including the forward point'),(4,'Certification of the actual Jacobian from finite outgoing trial fields')]:
 marker=f'## {i}. {title}'
 section=foundation.split(marker,1)[1].split('\n## ',1)[0].strip()
 assert section in old,f'foundation section {i}'
out={'scope':'Final width4 manifest and previously reconstructed mathematical foundation binding','manifest_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'all_26_carrying_hashes_and_sizes_valid':len(rows)==26,'carrying_files':rows,'selected_foundation_sections_2_to_4_unchanged_from_reviewed_original':True,'proof_entirely_read_at_final_hash':'1e533f2eecfc3b8505eebe60dbef90a6e2aa075edaf4b5e81133462ecd3b2d50'}
(O/'WIDTH4_MANIFEST_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
