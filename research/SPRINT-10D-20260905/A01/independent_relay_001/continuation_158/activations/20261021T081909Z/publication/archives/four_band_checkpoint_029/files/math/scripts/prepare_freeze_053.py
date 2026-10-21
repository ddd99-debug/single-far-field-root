"""Add the actual budget table and explicit evidence boundaries to a new producer."""
from pathlib import Path
P=Path(__file__).resolve().parent
s=(P/'freeze_author_047.py').read_text(encoding='utf8')
anchor="    # Check every carried immutable binding and every restored additional file."
insert="""    graph=load(C/'GRAPH_CONSISTENCY_048.json')
    assert len(graph['graphs'])==42
    for record in graph['graphs']:assert sha(ROOT/record['path'])==record['sha256']
    runtime=load(C/'RUNTIME_OBSERVATION_051.json')
    assert runtime['status']=='OBSERVED_RUNTIME_METADATA_NOT_CONFORMANCE_ATTESTATION'
"""
assert anchor in s;s=s.replace(anchor,insert+anchor)
s=s.replace("    current('DEPENDENCIES.md',revision,dep)","    dep+='\\nThe actual per-family budget table is supplied in BUDGETS_052.md; all displayed bounds round outward from exact rationals. GRAPH_CONSISTENCY_048.json records the42 current graph identities with their declared parameter substitutions. RUNTIME_OBSERVATION_051.json records runtime metadata only, not arithmetic conformance.\\n'\n    current('DEPENDENCIES.md',revision,dep)")
s=s.replace("    parts += [red,completion,closure,cov]","    budgets=read(O/'BUDGETS_052.md').replace('The first five-family source class has','Centres11,12,13,14,16 use')\n    closure+='\\nThe far fields are smooth functions of the observation direction: the full Green far-field representation integrates smooth factors exp(-i*k*theta.y) and their normal derivatives against smooth boundary traces on the compact surface. Differentiation under those finite integrals is valid. Thus inequality of the complete far-field functions implies a strictly positive L2 norm of their difference, as used in the pairing and distance formulas.\\n'\n    parts += [budgets,red,completion,closure,cov]")
s=s.replace("'COVERAGE_PROOF_028.md','DEPENDENCIES_022.md']","'COVERAGE_PROOF_028.md','DEPENDENCIES_022.md','BUDGETS_052.md']")
p=P/'freeze_author_054.py';assert not p.exists();compile(s,str(p),'exec');p.write_text(s,encoding='utf8')
print('Prepared freeze_author_054.py; completion gate unchanged.')
