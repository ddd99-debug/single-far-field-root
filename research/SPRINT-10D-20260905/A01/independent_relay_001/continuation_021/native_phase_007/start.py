from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
put('NEXT_ACTION.md', '''# Chosen actual physical test

Same problem and native session, phase007. Original goal UNRESOLVED.

Proposed claim: the ACTUAL inner outgoing single layer of the analytic six-control family has a complete multipole bound which continues it to the exterior of a contracting centered ball, while retaining its exact outgoing branch and the full canonical first field. More precisely, under the rotation-width smallness condition used for the actual shell, seek |a_l| <= C exp(C delta) b0^l exp[-delta sqrt(l(l+1))]/(2l+1)!! with b0 independent of delta. This would give a physical outgoing continuation for r>b0 exp(-delta), not merely a bounded-shell inverse.

The old growing-radius result controls the OUTER regular source. It asserts the inner source is outgoing on the true exterior, but does not supply the contracting inner singularity enclosure or its complex angular continuation domain. I will derive these for the same densities, with the actual inner normal sign, and then test whether complex self-intersections or characteristic wall points lie in a component of this justified domain connected to the real wall. An intersection in an inaccessible complex component is not an obstruction.

This is chosen as a possible repair of the previously unjustified global radial complex domain. It is not a claim that incidence is entire, that the six-control family fails, or that the original plane endpoint has been reached. No old verdict is used as a proof premise.
''')
put('RESUME.md', '''# Active phase007

Read complete phase006 S, P0, RESULT, RESUME, ATTACK and dependency state. Native memory initialized for the same problem. No initial judgment or B comparison repeated. Chosen next action is NEXT_ACTION.md. Prove a shrinking source enclosure for the actual outgoing field, then test component accessibility for complex-wall arguments. Original goal remains UNRESOLVED. All phase001--006 files remain immutable.
''')
prior=p.parent/'phase_006'
old={str(f.relative_to(p.parent)):hashlib.sha256(f.read_bytes()).hexdigest() for f in prior.iterdir() if f.is_file()}
put('old.json',json.dumps(old,indent=2))
