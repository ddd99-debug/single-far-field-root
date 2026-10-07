"""Independent comparisons and residual checks of submitted finite certificates."""
from pathlib import Path
import hashlib, json, sys
from flint import arb, acb, acb_mat, fmpq, ctx
BASE=Path(__file__).resolve().parent
REP=BASE/'replay'
ctx.prec=2048
old=json.loads((REP/'supplied_actual_N_interval_evaluation_v3.json').read_text())
fresh=json.loads((REP/'actual_N_interval_evaluation_v3.json').read_text())
keys=[k for k in old if k not in ('timestamp_utc','script_sha256')]
assert all(old[k]==fresh[k] for k in keys)
assert json.loads((REP/'exact_angular_checks.json').read_text()) == json.loads((REP/'supplied_exact_angular_checks.json').read_text())
assert json.loads((REP/'complex_dipole_certificate.fresh.json').read_text()) == json.loads((REP/'supplied_complex_dipole_certificate.json').read_text())
source=(REP/'actual_N_interval_evaluation_v3.py').read_text(encoding='utf-8')
hash_variants={}
for ending in ('\n','\r\n'):
    for n in range(4):
        raw=source.rstrip('\n').replace('\n',ending)+ending*n
        digest=hashlib.sha256(raw.encode()).hexdigest()
        hash_variants[('LF' if ending=='\n' else 'CRLF')+' trailing '+str(n)]=digest
assert old['script_sha256'] in hash_variants.values(), 'Submitted hash not explained by line endings'
# Execute the exact supplied setup only, stopping before its error-bound/product code.
scope={'__file__':str(REP/'actual_N_interval_evaluation_v3.py')}
exec(compile(source[:source.index('# M33 proves')], 'submitted_v3_finite_setup', 'exec'),scope)
tau, rr, S = (scope[k] for k in ('tau','rr','S'))
N=129
checks=[]
for start in (2,3):
    ids=list(range(start,N+1,2))
    A=acb_mat(len(ids),len(ids)); f=acb_mat(len(ids),1); x=acb_mat(len(ids),1)
    for row,j in enumerate(ids):
        dj=arb(fmpq(j*(j-1),2*(2*j+1)))
        dm=arb(fmpq((j-2)*(j-3),2*(2*j-3)))
        delta=tau[j]-tau[j].conjugate()
        deltam=tau[j-2]-tau[j-2].conjugate()
        e=tau[j]-tau[j-2].conjugate()
        A[row,row]=1+dj*delta/e+dm*deltam/e
        if row: A[row,row-1]=-dm*deltam/e
        if row+1<len(ids): A[row,row+1]=-(1+dj)*delta/e
        f[row,0]=(rr[j-2]-rr[j])/e
        x[row,0]=S[j]
    residual=A*x-f
    assert all(residual[j,0].contains(0) for j in range(len(ids)))
    residual_bounds=[abs(residual[j,0]).upper() for j in range(len(ids))]
    inv=A.inv()
    rowbounds=[sum((abs(inv[j,k]) for k in range(len(ids))),arb(0)) for j in range(len(ids))]
    assert all(x<1000 for x in rowbounds)
    checks.append({'first_degree':start,'dimension':len(ids),'all_finite_residual_balls_contain_zero':True,
                   'residual_absolute_upper_bounds':[str(x) for x in residual_bounds],
                   'inverse_row_norms':[str(x) for x in rowbounds],
                   'note':'Residual containment is a transcription check; interval solve/inverse and analytic tail prove existence.'})
rows={r['degree']:r for r in fresh['rows']}
ratio=arb(rows[75]['tau_real'])*arb(rows[75]['q_a_infinite'])/(-arb(rows[75]['q_b_infinite']))
norm=(4*arb.pi()*80*81/161).sqrt()
norm_lower=abs(arb(rows[80]['forced_C_l_infinite']))*norm
assert norm>10 and norm_lower>arb(10)**103
result={'all_N_mathematical_json_fields_identical':True,'M33_json_identical':True,'angular_json_identical':True,
        'submitted_source_hash':old['script_sha256'],'fresh_source_hash':fresh['script_sha256'],
        'hash_match_variants':[k for k,v in hash_variants.items() if v==old['script_sha256']],
        'finite_system_checks':checks,'l75_ratio':str(ratio),'l80_angular_norm':str(norm),'forced_L2_norm_lower_ball':str(norm_lower),
        'finite_certificate_scope':'Does not prove asymptotic nonrange or second-order nonexistence.'}
(REP/'independent_replay_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='finite_system_checks'},indent=2))
