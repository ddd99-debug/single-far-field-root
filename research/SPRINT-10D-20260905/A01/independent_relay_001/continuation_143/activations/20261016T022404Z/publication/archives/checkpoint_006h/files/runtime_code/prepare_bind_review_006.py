from pathlib import Path
A=Path(__file__).resolve().parents[1];R=A/'runtime'
s=(R/'bind_review_005.py').read_text(encoding='utf8').replace('005','006')
s=s.replace("scope='T_first_contact_continuation_Q1 under its exact visible-start hypothesis, local full-germ continuation only'","scope='T_three_method_countertests_Q1 only: exact later-glancing rim countertest, nonzero actual quartic-operator wall defect, specified full-flow Sobolev/Fredholm obstruction'")
s=s.replace("'theorems':['T_first_contact_continuation_Q1']","'theorems':['T_three_method_countertests_Q1']")
old=""" 'first-contact forward visibility and actual ambient source traces under the stated visible start',
 'complete Green source deformation and closed exterior initial footprint with all corners',
 'actual smooth timelike mixed construction and full factorial analytic estimate',
 'same incoming full Helmholtz germ and full sharp continued locally through first contact, both zero on the full local complex quartic wall'"""
new=""" 'exact inside-K exit-glancing point remains incident on every sufficiently short exterior closed past rim; per-source at-most-two incidence count only',
 'quartic ladder and original-plane annihilator have nonzero full actual boundary trace for every kappa and delta; signed pairing is automatic',
 'complete specified three-variable tangent flow has real characteristic covectors at target z=2',
 'compactly supported H2 singular sequence proves local estimate failure and conditional non-Fredholmness for the explicitly stipulated global realization, including optional reference-wall trace constraint'"""
assert old in s;s=s.replace(old,new)
s=s.replace("'source period vanishing','future author followthrough'","'source period vanishing','actual physical singularity','failure of all continuation maps or analytic spaces','actual same-data realization of the geometric source','future author followthrough'")
# Verify every supplied original and verifier copy, not only three submitted principal files.
needle="response=json.loads((O/'ACTUAL_RESPONSE.json').read_bytes())"
extra="""provision=json.loads((O/'DEPENDENCY_PROVISION.json').read_bytes())
for row in provision['files']:
    b=(A/'native/generation'/row['path']).read_bytes()
    provided=(Path(provision['workspace'])/row['verification_relative_path']).read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256'] and provided==b
save(O/'CARRYING_FILES_FINAL_BINDING.json',{'at':at,'files':provision['files'],'all_actual_copies_match':True,'count':len(provision['files']),'read_claim':'actually provided; exact reviewer report governs what was audited'})
"""
assert needle in s;s=s.replace(needle,extra+needle)
out=R/'bind_review_006.py';assert not out.exists();compile(s,str(out),'exec');out.write_text(s,encoding='utf8')

