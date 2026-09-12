from pathlib import Path
import hashlib,json
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
old=p.parent/'phase_002_complex_dipole'
raw=(old/'certify_tail_core.py').read_text(encoding='utf-8')
head=raw.split('\nhomogeneous=[]')[0]
head=head.replace('BASE=Path(__file__).resolve().parent',"BASE=Path(__file__).resolve().parent\nif not str(BASE).startswith(chr(92)*2+'?'+chr(92)): BASE=Path(chr(92)*2+'?'+chr(92)+str(BASE))")
tail='''
assert inv_norm<D(20324) and Cnorm<D('7e-103') and Lnorm<D('5e-100')
assert qD<D('4e-96') and block_delta<D('4e-96')
assert xtail<D('2e-12')
report={'scope':'Fresh finite-core and analytic-tail computation supporting the NEW nodal-angle invariant; no new first-order theorem is claimed','a':ar,'b':br,'J':J,'core_inverse_l1_bound':str(inv_norm),'core_to_tail':str(Cnorm),'tail_to_core':str(Lnorm),'tail_row_bound':str(qD),'block_bound':str(block_delta),'weighted_tail_solution_bound':str(xtail),'core_correction_bound':str(core_error),'H':[{'l':j+2,'enclosure':z.ser()} for j,z in enumerate(core_exact)],'pivots':pivots,'all_assertions_passed':True}
(BASE/'core.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print('fresh core and analytic tail: all assertions passed')
'''
(p/'core.py').write_text(head+tail,encoding='utf-8')
f=(old/'FIRST_ORDER_PROOF.md').read_text(encoding='utf-8').split('# Theorem: full smooth first-order insertion')[0]
f=f.replace('`certify_tail_core.py`','`core.py`').replace('`TAIL_CORE_CERTIFICATE.json`','`core.json`').replace('`certify_tail_core.stdout.log`','`angle.log`').replace('results/c018_original/C018_NATIVE_LEAD_001/phase_002_complex_dipole/certify_tail_core.py','results/c018_original/C018_NATIVE_LEAD_001/phase_004/core.py')
f='Imported carrying derivation with artifact paths remapped to the freshly executed phase004 core. Source phase002 FIRST_ORDER_PROOF.md, through Lemma4; no historical verdict imported. The higher homogeneous-sector certificate is not used.\n\n'+f
(p/'F.md').write_text(f,encoding='utf-8')
(p/'mat.json').write_text(json.dumps({'source_core_sha256':hashlib.sha256(raw.encode()).hexdigest(),'source_first_sha256':hashlib.sha256((old/'FIRST_ORDER_PROOF.md').read_bytes()).hexdigest(),'core_operation':'prefix before homogeneous=[]; remap output BASE; add exact asserted bounds and report','F_operation':'through Lemma4; remap artifact names; add provenance notice'},indent=2),encoding='utf-8')
print('materialized new core.py and carrying F.md within phase004')
