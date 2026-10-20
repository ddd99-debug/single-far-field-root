from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil,difflib
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z')
O=A/'native/generation/results/c155';old=O/'review_001';P=O/'review_002'
sha=lambda b:hashlib.sha256(b).hexdigest();now=lambda:datetime.now(timezone.utc).isoformat()
response=json.loads((old/'ACTUAL_RESPONSE.json').read_bytes())
assert response['verdict']=='wrong' and (old/'ACCEPTANCE.json').exists()
assert json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())['native_verifications_inflight']==0
problems=response['verification_report'].get('critical_errors',[])+response['verification_report'].get('gaps',[])
assert len(problems)==2,'Inspect any additional issue before using the one concentrated repair'
text=json.dumps(problems)
assert 'conjugation' in text and 'definitions' in text
assert not P.exists();P.mkdir()
def save(name,v):(P/name).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
def write(name,s):(P/name).write_text(s,encoding='utf8',newline='\n')
statement=(old/'STATEMENT.md').read_text(encoding='utf8')
definitions='''For Claim 3 the exact bilinear test convention is, with s=|xi|,

    H_n(t)=i t^(n+1) h_n^(1)(t)/(2n-1)!!, (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    c_n=4 pi i^n k^n/(2n-1)!!.

Thus M_lm=int_Gamma gamma t^+_lm and
int_Gamma gamma t^-_nnu=c_n conjugate(Y_nnu(d)).
Every residual pairing in Claim 3 is bilinear int gamma e; with the
linear-first Hilbert convention it is <gamma,conjugate(e)>.

'''
needle='Claim 1 (new all-order actual-response bound).'
assert statement.count(needle)==1;statement=statement.replace(needle,definitions+needle)
proof=(old/'PROOF.md').read_text(encoding='utf8')
alpha='''For each actual obstacle E used here, write

    alpha_E(k,d)=limsup_(l->infinity) ||M_l(E;k,d)||_2^(1/l),

where M_l is the complete degree-l moment row of its actual normal density,
with the exact normalization above. A zero row has root zero; l=0 is not
part of this limsup. This notation asserts no frequency independence.

'''
needle='## 8. Prospective physical range and remaining task'
assert proof.count(needle)==1;proof=proof.replace(needle,alpha+needle)
dual='''## 0. Complete test definitions and actual known moments

All surface test pairings below are complex bilinear, int_Gamma gamma t.
Hilbert inner products, when explicitly bracketed, are linear in their
first variable. Set s=|xi|>=rho r_*>0 and use the exact functions

    J_l(t)=(2l+1)!! t^(-l)j_l(t),
    H_n(t)=i t^(n+1)h_n^(1)(t)/(2n-1)!!, with (-1)!!=1,
    t^+_lm(xi)=s^l J_l(ks) conjugate(Y_lm(xihat)),
    t^-_nnu(xi)=s^(-n-1) H_n(ks) conjugate(Y_nnu(xihat)),
    mu_nnu=conjugate(Y_nnu(d)),
    c_n=4 pi i^n k^n/(2n-1)!!.

The first pairing equals M_lm by definition. To prove the second, expand
the actual identity S_Gamma gamma=p in any strict ball |x|<rho r_*.
The uniformly convergent separated addition theorem gives, for each n,nu,

    i k j_n(kr) int_Gamma gamma(xi) h_n^(1)(ks)
                       conjugate(Y_nnu(xihat))dS_xi
       =4 pi i^n j_n(kr) mu_nnu.

Since j_n(kr) is a nonzero analytic function of r, equality on an open
radial interval implies the coefficient identity without division at any
selected Bessel zero. Therefore the Hankel moment is
4 pi i^(n-1) mu_nnu/k. Multiplying by i k^(n+1)/(2n-1)!! proves

    int_Gamma gamma t^-_nnu=c_n mu_nnu.

This uses the actual original interior single-layer identity, not an
auxiliary incidence or a freely chosen density. Both phases in J_l and
the original outgoing phase in H_n are retained. All n and nu, including
n=0, are included. For the inner expansion in section 3, substituting
H_n shows explicitly that the coefficient (2n-1)!!/k^n times j_n(kr)
multiplies t^- to give exactly i k j_n(kr) h_n^(1)(ks), as required.

'''
needle='## 1. One fixed actual observation operator'
assert proof.count(needle)==1;proof=proof.replace(needle,dual+needle)
wrong='gives M_l=A_l+<gamma,e_l>. The new independently obtained ROT then gives'
right='''gives, componentwise,

    M_lm=A_lm+int_Gamma gamma e_lm
          =A_lm+<gamma,conjugate(e_lm)>.

Thus the row residual is the vector of these bilinear integrals, not
<gamma,e_lm>. Its norm is bounded by ||gamma||_2 ||e_l||_(L2 row) by
Cauchy--Schwarz. The new independently obtained ROT then gives'''
assert proof.count(wrong)==1;proof=proof.replace(wrong,right)
oldstatement=(old/'STATEMENT.md').read_text(encoding='utf8')
assert proof.count(oldstatement)==1;proof=proof.replace(oldstatement,statement)
write('STATEMENT.md',statement);write('PROOF.md',proof)
for name in ('DEPENDENCIES.md','SCOPE.md','FIRST_UNPROVED.md','SOURCE_BINDINGS.json','DEPENDENCY_BINDINGS.json','EXACT_ARITHMETIC_APPENDIX.md'):
 shutil.copyfile(old/name,P/name)
write('REPAIR.md','''# C155 single concentrated repair after first actual native wrong

The complete original author packet and review_001 remain unchanged.
The first native rejection is preserved with its actual run, checks and binding.
This revision is authored by the coordinator who participated in the proof;
the coordinator is not the independent verifier.

1. Supply t^+, t^-, H_n and c_n explicitly in statement and Part C.0.
   Derive their exact known moments from the original interior single-layer
   identity on an open ball; no division at a Bessel zero and no omitted modes.
2. Correct Part D's conjugated Hilbert residual to the actual bilinear
   surface integral, equivalently <gamma,conjugate(e)> under the declared
   linear-first convention. Its Cauchy--Schwarz bound is unchanged.
3. Define the diagnostic root rate alpha before its first use. This
   clarifies notation; it does not assert a new frequency-independence theorem.

The four intended claims, parameter ranges, full C154 carrying proof,
complex-rotation analysis, physical Green bridge and exact arithmetic
are unchanged. No assumption is added and no target is weakened.
Global W/DC remains unproved beyond the stated proper range.
This revised packet has NO inherited acceptance; a fresh full native review
must reconstruct the entire chain and this repair.
''')
diff=''.join(difflib.unified_diff((old/'PROOF.md').read_text(encoding='utf8').splitlines(True),proof.splitlines(True),fromfile='review_001/PROOF.md',tofile='review_002/PROOF.md'))
write('PROOF_DIFF.patch',diff)
save('REPAIR_BINDING.json',{'at':now(),'concentrated_repair_number':1,'old_run':json.loads((old/'NATIVE_CALL_STARTED.json').read_bytes())['native_run_id'],'old_return_sha256':sha((old/'NATIVE_VERIFICATION.json').read_bytes()),'old_proof_sha256':sha((old/'PROOF.md').read_bytes()),'new_proof_sha256':sha((P/'PROOF.md').read_bytes()),'rejection_preserved':True,'old_statement_sha256':sha((old/'STATEMENT.md').read_bytes()),'new_statement_sha256':sha((P/'STATEMENT.md').read_bytes()),'complete_old_carrying_body_byte_text_unchanged':proof.split('# BEGIN COMPLETE UNCHANGED C154 CARRYING BODY')[1].split('# END COMPLETE UNCHANGED C154 CARRYING BODY')[0]==(old/'PROOF.md').read_text(encoding='utf8').split('# BEGIN COMPLETE UNCHANGED C154 CARRYING BODY')[1].split('# END COMPLETE UNCHANGED C154 CARRYING BODY')[0],'new_acceptance':'NONE'})
save('REQUEST.json',{'at':now(),'role':'fresh_non_author_native_verifier','statement_file':'STATEMENT.md','proof_file':'PROOF.md','instruction':'Independently reconstruct the complete four-claim proof and all supplied dependencies. This is the single concentrated repair after review_001 wrong: explicit tests/phase constants, exact bilinear residual and alpha definition were supplied. Do not inherit any verdict; check entire physical/operator/tail chain. Global remaining C155 is not claimed.','requested_model':'gpt-6-astra','requested_reasoning_effort':'ultra','max_native_inflight':1,'authors_are_not_final_reviewers':True,'dispatch_status':'NOT_DISPATCHED'})
request={'statement':statement,'proof':proof};save('NATIVE_REQUEST.json',request)
save('WIRE_BODY_BINDING.json',{'native_interface_fields':['statement','proof'],'statement_utf8_sha256':sha(statement.encode()),'proof_utf8_sha256':sha(proof.encode()),'saved_statement_raw_sha256':sha((P/'STATEMENT.md').read_bytes()),'saved_proof_raw_sha256':sha((P/'PROOF.md').read_bytes()),'decoded_proof_byte_equal_to_saved':proof.encode()==(P/'PROOF.md').read_bytes(),'actual_built_native_prompt_not_yet_observed':True})
save('FROZEN_MANIFEST.json',{'at':now(),'files':[{'path':p.name,'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())}for p in sorted(P.iterdir())if p.is_file()],'self_hash_excluded':True,'model_dispatched':False})
print(json.dumps({'repair':str(P),'proof_bytes':len(proof.encode()),'new_acceptance':'NONE'}))
