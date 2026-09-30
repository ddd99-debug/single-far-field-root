from pathlib import Path
import re,json,hashlib,difflib
O=Path(__file__).resolve().parent
if not str(O).startswith('\\\\?\\'):O=Path('\\\\?\\'+str(O))
P=O.parents[1];A=P/'tasks'/'A3'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
norm=lambda s:s.replace('\r\n','\n').strip()
p=A/'FULL_PROOF_WITH_INPUTS.md';s=p.read_text(encoding='utf-8');parts=re.split(r'\n# Packet component: ',s)[1:];rows=[]
for part in parts:
 name,body=part.split('\n',1);h=re.search(r'SHA256: ([0-9a-f]{64})',body).group(1)
 assert sha(A/name)==h,name
 assert norm((A/name).read_text(encoding='utf-8')) in norm(body),name
 rows.append({'name':name,'sha256':h})
assert len(rows)==12
e=P/'ANGULAR_COMPLETE_PACKET.md';text=e.read_text(encoding='utf-8');old=(P/'ANGULAR_ENERGY_OBSTRUCTION.md').read_text(encoding='utf-8')
assert norm(text).startswith(norm(old))
blocks=re.findall(r'```[^\n]*\n(.*?)\n```',text,re.S)
assert len(blocks)==3
assert json.loads(blocks[0])['beta_after']==json.loads((P/'ESCAPE_CORRECTION.json').read_text(),parse_float=str)['beta_after']
diff=list(difflib.unified_diff((P/'escape_angular_certificate.py').read_text(encoding='utf-8').splitlines(),blocks[1].splitlines(),fromfile='audited',tofile='embedded',lineterm=''))
(O/'ANGULAR_ASSEMBLY_CODE_DIFF.txt').write_text('\n'.join(diff),encoding='utf-8')
assert norm(blocks[1])==norm((P/'escape_angular_certificate.py').read_text(encoding='utf-8'))
assert json.loads(blocks[2])==json.loads((P/'ESCAPE_ANGULAR_CERTIFICATE.json').read_text(encoding='utf-8'))
out={'scope':'Complete assembled A3 and separate angular packets preserve independently reviewed proof and full exact computational closure','A3_full_sha256':sha(p),'A3_components':rows,'angular_complete_sha256':sha(e),'angular_original_proof_sha256':sha(P/'ANGULAR_ENERGY_OBSTRUCTION.md'),'angular_code_output_and_exact_geometry_embedded':True,'combined_draft_sha256':sha(P/'DRAFT_COMBINED_STATEMENT.md'),'combined_scope_review':'A six endpoint decreases; B selected endpoint4-to5 radial correction, pending final minimal binding; C endpoint0 all real smooth linear controls; D all real smooth small graphs and any fixed Cm neighborhood, no assertion for fixed finite chart; E separate old width3.2 pair only.'}
(O/'FULL_PACKET_ASSEMBLY_REVIEW.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
