"""Include the checked direct whole-target cover, preserving the full ledger."""
from pathlib import Path
P=Path(__file__).resolve().parent
s=(P/'freeze_author_057.py').read_text(encoding='utf8')
s=s.replace("'NODE_ERROR_SHARPENING_008.md','FREQUENCY_UNION_012.md']","'NODE_ERROR_SHARPENING_008.md','FREQUENCY_UNION_012.md','RECTANGLE_COVER_SIMPLIFICATION_030.md']")
s=s.replace("    runtime=load(C/'RUNTIME_OBSERVATION_051.json')","    direct=load(C/'DIRECT_COVER_059.json')\n    for name,digest in direct['binding'].items():assert sha(ROOT/name)==digest\n    runtime=load(C/'RUNTIME_OBSERVATION_051.json')")
s=s.replace("    current('DEPENDENCIES.md',revision,dep)","    dep+='\\nDIRECT_RECTANGLE_COVER_059.md supplies a second whole-target coverage proof using C155 and the six new positive bands. The original1122-leaf provenance proof and all six original C157 responsibilities remain unchanged. The alternative implication does not require the C157 physical-box theorem; the supplied C157 methods/proof bodies and their exact scopes are still documented. The coordinator RECTANGLE_COVER_SIMPLIFICATION_030.md was read and checked as author research.\\n'\n    current('DEPENDENCIES.md',revision,dep)")
s=s.replace("    current('COVERAGE_PROOF.md',revision,cov)","    direct_proof=read(O/'DIRECT_RECTANGLE_COVER_059.md')\n    cov+='\\n\\nThe following supplemental implication has all six numerical premises discharged by the completed physical certificates listed above. It preserves the original ledger and supplies a direct global cross-check.\\n\\n'+direct_proof\n    current('COVERAGE_PROOF.md',revision,cov)")
s=s.replace("'BUDGETS_052.md','REPRODUCTION_055.md']","'BUDGETS_052.md','REPRODUCTION_055.md','DIRECT_RECTANGLE_COVER_059.md']")
s=s.replace('Scaling identifies this trace with the original U_(rho K). The full Rellich/uniqueness argument',
    'Scaling identifies this trace with the original U_(rho K). As a separate global coverage check, the C155 energy inequality excludes rho>=33/40, and the remaining rectangle maps into[87/8,33/2], contained in the same six closed bands at all its rho values. Thus the new bands together with C155 also give the full e1 implication directly, without requiring the C157 physical-box premise. The original ledger and old theorem scopes remain intact. The full Rellich/uniqueness argument')
p=P/'freeze_author_061.py';assert not p.exists();compile(s,str(p),'exec');p.write_text(s,encoding='utf8')
print('Prepared freeze_author_061.py; six positive margins, completed full ledger and worker exit gates unchanged.')
