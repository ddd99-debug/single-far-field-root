"""Assemble scoped proof and exact original target last; no success claim."""
from pathlib import Path
import hashlib
import json

base=Path('results/relay001/continuation_013')
inp=Path('data/relay001/continuation_013.md').read_text(encoding='utf-8')
statement=inp.split('\n',1)[1].split('## Independent research protocol',1)[0].strip()
proof=(base/'PROOF.md').read_text(encoding='utf-8')
final=(proof+'\n\n# Original target theorem — unresolved\n\n## statement\n\n'+statement+
       '\n\n## proof\n\nNo proof of alternative A or counterpair for alternative B is available in this candidate. '
       'The current recurrence argument reaches the explicitly recorded full complex-Dirichlet discrepancy-wall arrow. '
       'The physical two-sphere vortex disproves a proposed bridge and is not an equal-data pair. '
       'The exact original endpoint therefore remains CHECKPOINT.\n')
with (base/'blueprint.md').open('x',encoding='utf-8') as f:f.write(final)
copied=final.split('# Original target theorem — unresolved\n\n## statement\n\n',1)[1].split('\n\n## proof',1)[0]
assert copied==statement
assert not (base/'blueprint_verified.md').exists()
record={'original_statement_preserved':True,'original_target_last':True,
        'statement_sha256_utf8':hashlib.sha256(statement.encode()).hexdigest(),
        'verified_blueprint_created':False,'original_terminal_verdict':'CHECKPOINT'}
with (base/'BLUEPRINT_CHECK.json').open('x',encoding='utf-8') as f:json.dump(record,f,indent=2)
print(json.dumps(record))
