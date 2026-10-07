from pathlib import Path
import hashlib,json
relay=Path(__file__).resolve().parent.parent
c=relay/'continuation_016'
read=lambda p:p.read_text(encoding='utf-8-sig')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
root=c/'two_ball_normal_zero'
phase=c/'two_ball_phase_certificate'
out=c/'complete_phase_candidate'
out.mkdir(exist_ok=True)
statement='# Complete exact physical phase and local second-wall exclusion\n\n'+read(phase/'STATEMENT.md')
statement+='\n# Full original endpoint context (OPEN, not claimed)\n\n'+read(c/'inputs'/'ORIGINAL_PROBLEM.md')
proof='# Complete current phase proof\n\n'+read(phase/'PROOF.md')
for folder,name in [(phase,'ROOT_CERTIFICATE_PROOF.md'),(phase,'SECOND_WALL_STATEMENT.md'),(phase,'SECOND_WALL_PROOF.md'),(c/'translation_identity','STATEMENT.md'),(c/'translation_identity','PROOF.md')]:
    proof+='\n\n# Complete dependency: '+folder.name+'/'+name+'\n\n'+read(folder/name)
assert sha(phase/'root_certificate_library.py')==sha(root/'certify.py')
assert sha(phase/'dyadic_interval.py')==sha(root/'dyadic_interval.py')
for name,value in [('STATEMENT.md',statement),('PROOF.md',proof)]:
    p=out/name
    if p.exists():assert read(p)==value, 'Never silently replace prepared candidate text'
    else:p.write_text(value,encoding='utf-8')
files=[]
for folder,names in [(phase,['root_certificate_library.py','dyadic_interval.py','derivative_budget.py','phase_certificate.py','check_phase_exact.py','phase_certificate_output.txt','phase_certificate_exact.json']),(root,['check_exported_assertions.py','certificate_output.txt','certificate_core_exact.json','certificate_tail_exact.json'])]:
    for name in names:
        p=folder/name;files.append({'path':str(p.relative_to(relay)),'sha256':sha(p)})
scope='''Independently verify the entire exact physical phase statement and its application to every genuine critical circle in the parameter box, using the COMPLETE supplied dependency proofs and code rather than a historical PASS. The new core assertions are uniform over all real (g,mu) in the exact box: 9<|q_mu|^2<10, 23<Im(q_mumu conjugate(q_mu))<25, and 5/2<Im(q_mumu/q_mu)<27/10. Reproduce phase_certificate.py and its exact-JSON checker in a NEW verifier-owned directory with the existing installed Python/NumPy only; the script writes JSON beside its library, so do not run inside frozen author directories. Audit derivative_budget.py completely: separate retained functional norms, Legendre first and second derivative bounds and recurrences, complete polynomial geometric tails of degrees7 and11, uniform differentiated series, whole physical resolvent and normal-trace interpretation. A small undifferentiated q error does not bound derivatives. Check actual raw endpoint inequalities, not displayed floats. root_certificate_library.py is the complete original root certificate renamed without byte changes; its main can also be executed in the new directory to reproduce the physical root if needed. The complete physical-root, translation and smooth second-wall arguments are supplied, and the final application must justify geometry, real pole coordinates, axisymmetry, one-sided smoothness, all-nearby-zero exclusion and scaling to already fixed k,d with coefficient-one incidence. The auxiliary annular example is not a physical counterpair. The later unequal/two/three-ball floating searches are not part of these claims. No global uniqueness or pair of distinct equal-farfield obstacles is claimed; preserve the exact original endpoint as OPEN. Keep all failures/repairs and scopes; do not weaken a statement to obtain PASS. Configured fresh roles gpt-6-astra/ultra, effective backend UNVERIFIED.'''
spec={'candidate':'M93_physical_phase','author_source':str((out/'PROOF.md').relative_to(relay)),'author_source_sha256':sha(out/'PROOF.md'),'statement_source':str((out/'STATEMENT.md').relative_to(relay)),'statement_source_sha256':sha(out/'STATEMENT.md'),'append_complete_files':files,'fresh_scope':scope}
(c/'runtime'/'M93_SPEC.json').write_text(json.dumps(spec,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'spec':str(c/'runtime'/'M93_SPEC.json'),'proof_sha256':sha(out/'PROOF.md'),'statement_sha256':sha(out/'STATEMENT.md'),'accompanying_files':len(files)},indent=2))
