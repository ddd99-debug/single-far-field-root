"""Assemble only this run's incomplete working blueprint; never overwrite history."""
from pathlib import Path
here=Path(__file__).resolve().parent
base=here.parent
workspace=Path.cwd().resolve()
assert workspace in here.parents
statement=workspace/'data/c017_original/C017_NATIVE_LEAD_001.md'
reference=workspace/'data/c017_original/C017_NATIVE_LEAD_001.refs/ORIGINAL_STATEMENT.md'
assert statement.read_bytes()==reference.read_bytes()
research=(here/'LEAD_RESEARCH.md').read_text(encoding='utf-8')
hostile=(here/'EXACT_SURFACE_ENERGY.md').read_text(encoding='utf-8')
original=statement.read_text(encoding='utf-8')
blueprint=(
'# Incomplete working blueprint — original target unresolved\n\n'
'Terminal verdict: CHECKPOINT. This file is not a complete proof and must not be submitted as one.\n\n'
+research+'\n\n'+hostile+
'\n\n# theorem original_fixed_incidence_target\n\n## statement\n\n'+original+
'\n\n## proof\n\n'
'Not established. No exact admissible pair for alternative B has been constructed. '
'The preceding general reduction and physical source identities leave exactly one first open arrow: '
'the simultaneous interior plane-wave reproduction constraints on two arbitrary admissible supports, '
'together with their equal radiation, imply equality of those supports. '
'Neither the semidefinite radiation form, the indefinite compact-source energy, nor the '
'two-dimensional time-reversal orbit proves that implication. '
'See RESEARCH_CHECKPOINT.md for the researched impasse and concrete next action.\n'
)
with (base/'blueprint.md').open('x',encoding='utf-8',newline='\n') as f:
    f.write(blueprint)
assert original in (base/'blueprint.md').read_text(encoding='utf-8')
assert not (base/'blueprint_verified.md').exists()
print('Created incomplete blueprint; full original statement preserved; no verified blueprint exists.')

