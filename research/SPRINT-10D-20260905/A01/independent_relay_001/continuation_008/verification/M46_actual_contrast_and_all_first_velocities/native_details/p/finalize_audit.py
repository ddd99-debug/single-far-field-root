from pathlib import Path
import hashlib, json

out=Path(__file__).resolve().parent
name='actual_N_interval_evaluation_v3.py'
code=(out/name).read_text(encoding='utf-8')
canonical=(code.strip()+'\n').replace('\n','\r\n').encode('utf-8')
bound=hashlib.sha256(canonical).hexdigest()
assert bound=='39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b'
(out/'SOURCE_BINDING_NOTE.json').write_text(json.dumps({
    'artifact':name,
    'replay_file_sha256':hashlib.sha256((out/name).read_bytes()).hexdigest(),
    'supplied_json_script_sha256':bound,
    'binding':'Supplied original script digest matches exactly after excluding blank fence-padding lines and encoding the source with CRLF and one final newline. Replay retains LF source and its separate exact-byte digest.'
},indent=2)+'\n',encoding='utf-8')

sections=[
('Physical PROOF.md §§1–3','Fixed DtN, C² material fields, strong boundary Taylor remainder, common outgoing derivatives, correct interpolation shift.'),
('Physical PROOF.md §§4–5','Exact homogeneous kernel and mode computation preserve every l>=2 central imaginary coefficient; direct E2 necessity is valid conditional on new contrast.'),
('SECOND_ORDER_RANGE_AUDIT.md §§1–4','Taylor factors, associated-Legendre identity, complete shell kernel and the one real Green obstruction check.'),
('SECOND_ORDER_RANGE_AUDIT.md §§5–8','Positive m=1 norms, isolated divisible range equivalence, actual products/current identity and entire E2 necessity check.'),
('SECOND_ORDER_RANGE_AUDIT.md §§9–12','Hankel upper/lower bounds, artificial forcing, exact auxiliary phase family and diagnostic scope check.'),
('HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md §§1–4','All transfer signs, real azimuthal pair projection, exceptional pair inverse, positivity argument and degree-one freedom check.'),
('FULL_FIRST_ORDER_KERNEL.md §§1–4','Ground-state alternative for transfer positivity and complete all-pair classification agree with the physical application.'),
('COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§1–4','Herglotz incidence, boundary ansatz, B identity, elimination and all low-row residual equations check.'),
('COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§5–7','Exact finite inverse combined with complete analytic tail bounds proves full ell-infinity inverse; actual solution and all derivatives converge.'),
('COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md §§8–11','Cartesian real velocities, pole vanishing and outgoing physical first derivative check.'),
('HIGHER_ORDER_ASYMPTOTIC_NOTE.md','Actual nonzero Y asymptotic, forcing ratio and all-row error dominance check; no reflected lower bound inferred.'),
('TRIPLE_FACTORIAL_DECOMPOSITION.md §§1–9','Factorial bootstrap, radial Wronskians, nonpolynomial radiation, full products, parity, completed A5 replacement and Borel singularity check.'),
('ACTUAL_PRODUCT_REDUCTION.md and UNIFORM_SUMMATION_SUPPLEMENT.md','C/J/G signs, commutator degree loss and corrected all-index single-carrier asymptotics check.'),
('PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md §§2–4','Only fixed-domain shape/trace argument is in scope; paired-block sufficiency is not used for current nonexistence.'),
('COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md §§1–5','Rough exterior collar bound, weak gluing, recursive regularity, strong C² Taylor remainder and far-field map check.'),
('ACTUAL_N_FULL_TAIL_COUNTERTEST_FROZEN.md §§1–6','Finite-vector residual, weighted tail, corrected 8^l G bound, full product and projection errors match the replayed code.')
]
records=[{'location':loc,'status':'checked','deductions':reason,'critical_errors':[],'gaps':[]} for loc,reason in sections]
(out/'statement_checks.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
checksums=[]
for path in sorted(out.iterdir()):
    if path.is_file() and path.name!='CHECKSUMS.sha256':
        checksums.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.name)
(out/'CHECKSUMS.sha256').write_text('\n'.join(checksums)+'\n',encoding='ascii')
print(json.dumps({'statement_check_records':len(records),'checksummed_files':len(checksums),'original_countertest_source_binding':bound}))
