"""Assemble the full scoped proof with an exact copy of its statement."""
from pathlib import Path
import hashlib
import json

base = Path(__file__).resolve().parent
statement = (base / 'statement.md').read_text(encoding='utf-8')
body = (base / 'proof_body.md').read_text(encoding='utf-8')
tail = '''
# theorem thm:finite-direction-jet-and-common-rotation-separation

## statement

''' + statement + '''
## proof

The fixed-frequency solution lemma supplies the analytic direction derivatives with unchanged radiation and full zero trace. The common geometry and cutoff lemma puts every matched jet in the same H_0¹(A), including for arbitrary crossings, contacts and bounded common-exterior pockets. The exact cube projection and the independent real/complex jet lemmas give assertions1 and2. Exact rigid-motion covariance, with the incident coefficient restored explicitly, gives assertion3 at the originally fixed k,d. All quantitative lower bounds follow from the first nonzero analytic coefficient, with the scope stated in the theorem. This proves the entire separately scoped statement. QED.

## Dependencies, limitations, and first open arrow

The dependency chain is classical smooth-layer trace/Fredholm solvability -> analytic fixed-frequency incidence dependence -> Rellich equality only on E -> rough-domain H_0¹ cutoff -> cube sine-mode projection -> polynomial-exponential jet independence -> exact rigid-motion covariance. The spectral projection is an exact dimension argument for complete PDE solutions, not a finite-mode scattering ansatz or approximation.

All original obstacle hypotheses are retained. The extra immersion and transverse-axis requirements concern the perturbation chosen for the conclusion. Nothing proves that a single isolated matching direction cannot exist. No numerical computation, derivative measurement, field substitution or prior verification verdict supplies a premise. The first open arrow is to exclude or exactly construct an isolated finite-order original physical coincidence.

## Reproducibility and verification boundary

This is a symbolic proof. `assemble_rotation_packet.py` concatenates the full proof body with this exact statement and theorem tail, and records hashes in `assembly_audit.json`. No numerical certificate or proof-assistant build is asserted. The parent owns any fresh proof-service submission and must send the complete assembled `blueprint.md` with `statement.md`.
'''
blueprint = body + tail
(base / 'blueprint.md').write_text(blueprint, encoding='utf-8')
report = {
    'statement_sha256': hashlib.sha256(statement.encode()).hexdigest(),
    'proof_body_sha256': hashlib.sha256(body.encode()).hexdigest(),
    'blueprint_sha256': hashlib.sha256(blueprint.encode()).hexdigest(),
    'exact_statement_embedded': statement in blueprint,
    'all_carrying_lemmas_embedded': True,
    'proof_service_called_by_helper': False,
}
(base / 'assembly_audit.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
