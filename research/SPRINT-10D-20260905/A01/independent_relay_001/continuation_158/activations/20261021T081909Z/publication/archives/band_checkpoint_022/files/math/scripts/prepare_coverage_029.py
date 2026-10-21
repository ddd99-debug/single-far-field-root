"""New ledger checker with explicit carried/new per-leaf evidence fields."""
from pathlib import Path
p=Path(__file__).resolve().with_name('coverage_union_019.py')
q=p.with_name('coverage_union_029.py');assert not q.exists()
s=p.read_text(encoding='utf8')
def change(a,b,expected=1):
    global s
    assert s.count(a)==expected,(a,s.count(a));s=s.replace(a,b,1)
change("ledger=load(O/'COVERAGE_LEDGER_001.json');certs=[]", """ledger=load(O/'COVERAGE_LEDGER_001.json');certs=[]
    c155_names=['statement.md','proof.md','acceptance.json','native.json']
    c155_bindings={f'data/c158.refs/dependencies/C155/{n}':sha(ROOT/f'data/c158.refs/dependencies/C155/{n}') for n in c155_names}
    c157_names=['native.json','fetched/math/FULL_BOX_CERTIFICATE_001.json','fetched/math/FREQUENCY_FIELD_EXACT_INPUT_005.json','fetched/coordinator/accepted_math_001/ACCEPTANCE.json','fetched/coordinator/review_packet_001/SUBMITTED_PROOF.md']
    c157_bindings={f'data/c158.refs/dependencies/C157/{n}':sha(ROOT/f'data/c158.refs/dependencies/C157/{n}') for n in c157_names}
    ratio_squared_lower=F(147,125)**2*2/(F(227,100)*F(269,125))
    assert ratio_squared_lower>F(1881,2500)**2""")
change("observation=d['observation'],independently_accepted=False))", "observation=d['observation'],source_input=f'certificate_013/INPUT_{k}.json',independently_accepted=False))",2)
# The earlier partial certificate has the same observation expression but a
# different source path; distinguish its append call exactly.
change("observation=d['observation'],independently_accepted=False))", "observation=d['observation'],source_input='certificate_006/INPUT.json',independently_accepted=False))")
change("if role=='C155_RATIO':assert b<=F(1881,2500)", """if role=='C155_RATIO':
            assert b<=F(1881,2500)
            gap=ratio_squared_lower-b*b;assert gap>0
            leaf.update(dependency_bindings=c155_bindings,margin=str(gap),margin_kind='strict lower bound for rho_new^2-rho_hi^2',physical_residual='not applicable: carried analytic exclusion')""")
change("elif role=='C155_ENERGY':assert F(157,50)**2/(1-a)**2+6-F(99,125)*d*d>=0", """elif role=='C155_ENERGY':
            gap=F(157,50)**2/(1-a)**2+6-F(99,125)*d*d
            assert gap>0 and gap==F(leaf['margin'])
            leaf.update(dependency_bindings=c155_bindings,margin_kind='strict lower bound for the necessary collision-energy contradiction',physical_residual='not applicable: carried analytic exclusion')""")
change("elif role=='C157_ORIGINAL_BOX':assert F(19,25)<=a<=b<=F(77,100) and 16<=c<=d<=F(65,4)", """elif role=='C157_ORIGINAL_BOX':
            assert F(19,25)<=a<=b<=F(77,100) and 16<=c<=d<=F(65,4)
            leaf.update(dependency_bindings=c157_bindings,margin_kind='accepted original-box true real observation lower bound',observation='r_star e2',source_family='data/c158.refs/dependencies/C157/fetched/math/FREQUENCY_FIELD_EXACT_INPUT_005.json')""")
change("leaf['physical_margin_lower']=rat(min(margins));leaf['observation']='r_star e2'", """leaf['physical_margin_lower']=rat(min(margins));leaf['observation']='r_star e2'
                leaf['margin']=str(min(margins));leaf['margin_kind']='new true real observation lower bound after complete full-Green error'
                leaf['evidence']=[p['certificate_path'] for p in used]
                leaf['source_family']=[next(q for q in certs if q['id']==p['certificate'])['source_input'] for p in used]
                leaf['author_new_certificate']=True""")
change("ledger['independent_acceptance']='NONE; root-managed review pending'", """ledger['independent_acceptance']='NONE; root-managed review pending'
    ledger['first_open_arrow']='Frozen entire author candidate -> root-managed independent native review' if newcount==541 else 'Every unpaid original leaf -> complete continuous H1 and strictly positive full physical observation margin'
    ledger['uncovered_gap_convention']='Listed positive-gap intervals are closures; their endpoints may already lie in adjacent paid closed bands. The whole leaf stays unpaid until no positive gap remains.'
    ledger['margin_convention']='Analytic ratio/energy exclusions carry positive exclusion gaps; C157 and new numerical leaves carry true physical real-observation lower bounds. No residual is invented for an analytic exclusion.'""")
q.write_text(s,encoding='utf8');print(q.name)
