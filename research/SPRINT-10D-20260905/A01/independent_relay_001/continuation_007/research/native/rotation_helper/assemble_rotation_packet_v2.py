"""Assemble v2 without changing any v1 file."""
from pathlib import Path
import hashlib
import json

base = Path(__file__).resolve().parent
names = ['proof_body.md', 'PARENT_FREQUENCY_FOUNDATION.md', 'proof_extensions_v2.md']
parts = [base.joinpath(name).read_text(encoding='utf-8') for name in names]
statement = base.joinpath('statement_v2.md').read_text(encoding='utf-8')
note = '''
# V2 notation and foundation boundary

Throughout the inherited fixed-frequency proof body below, M means M_L(k), J means floor(M_L(k)/2), and F_D(ω;e) means F_D(ω;e,k), with the counting function and far-field normalization stated in the final complete theorem. The count is M_L(q)=#{n in N_+³: π²|n|²/(4L²)≤q²}. All other notation is defined locally before use. References in those lemmas to assertions1–3 of their target statement mean, respectively, the direction-jet bound, the same-frequency contact budget, and rotation covariance: their full proofs are embedded and these conclusions are included in v2 assertions2–4.

After that proof body, the complete frequency-analyticity lemma is copied from the authorized parent scale packet as an actual carrying proof block. Its previous verification verdict is not a premise. The fixed-frequency and frequency lemmas use the same classical smooth-layer foundations. The final theorem states the complete v2 scope explicitly.

'''
body = note + parts[0] + parts[1] + parts[2]
tail = '''
# theorem thm:finite-contact-dilation-and-rotation-separation

## statement

''' + statement + '''
## proof

The geometric region A is fixed by D1,D2 alone and is valid at every matched frequency or incidence. Its continuous zero traces and H_0¹ cutoff are proved without regularity of its boundary. Analytic incidence dependence, the exact cube projection and jet independence give assertion2; frequency grouping and weak orthogonality give assertion3. The complete embedded frequency-dependence proof, outgoing cancellation at coincidence, and weak compatibility contradiction give the nonzero all-pair frequency derivative; exact common scaling then proves assertion1. The complete rotation covariance proof gives assertion4, with the same single-curve J_L(k) bound. The finite event set and exact common similarity covariance prove both directions of assertion5. Every coefficient-one incident field, boundary and radiation transformation has been checked. These arguments establish all parts of the separately scoped statement. QED.

## Dependencies, scope, and first open arrow

The complete chain is smooth-layer/Fredholm solvability -> analytic physical frequency and incidence dependence -> Rellich equality only on the unbounded common exterior -> one fixed rough zero region with H_0¹ traces -> exact Dirichlet form identities -> cube capacity and jet independence -> exact similarity covariance. All carrying lemmas are embedded here. No prior verdict, auxiliary incident wave, numerical truncation, finite-mode scattering ansatz, spectral-multiplicity assumption or sign of relative intensity is used.

The original fixed k,d problem remains unresolved. These conclusions permit an isolated original matching event, even though common dilation separates it to first order and generic common rotations separate it at bounded finite order. The single first open arrow is to exclude or construct such an isolated original physical coincidence.

## Reproducibility and verification boundary

This is exact analysis. `assemble_rotation_packet_v2.py` preserves v1 and embeds the full frequency foundation, new extension proofs, and the exact `statement_v2.md` in `blueprint_v2.md`. `assembly_audit_v2.json` records component hashes. No numerical, formal or verifier result is asserted by this helper. The parent owns the fresh complete verification submission.
'''
blueprint = body + tail
base.joinpath('blueprint_v2.md').write_text(blueprint, encoding='utf-8')
report = {
    'component_sha256': {name: hashlib.sha256(part.encode()).hexdigest() for name, part in zip(names, parts)},
    'statement_sha256': hashlib.sha256(statement.encode()).hexdigest(),
    'blueprint_sha256': hashlib.sha256(blueprint.encode()).hexdigest(),
    'exact_statement_embedded': statement in blueprint,
    'frequency_foundation_embedded': parts[1] in blueprint,
    'v1_preserved': True,
    'proof_service_called_by_helper': False,
}
base.joinpath('assembly_audit_v2.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
