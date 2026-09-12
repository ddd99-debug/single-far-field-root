"""Materialize the precise analytic closure; do not modify staged/frozen inputs."""
from pathlib import Path
import hashlib, json
base = Path(__file__).resolve().parent
out = Path('\\\\?\\' + str(base))
root = Path.cwd()
src = root / 'staged_continuation/phase_003/additional/m46.md'
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '33d77fd9d070692ce8db6bf64dad14e21c9c7d6d42216f9bc2eb66b9124a2464'
lines = raw.decode('utf-8-sig').splitlines()
# Inclusive, one-based source lines; supporting definitions precede uses.
parts = [
 ('Triple factorial classes and actual comparison', 4989, 5486),
 ('Full scalar radiation bootstrap and actual signed load', 2342, 2674),
 ('Actual local Bessel symbols and six radiation terms', 1987, 2191),
 ('Actual first endpoint densities', 2280, 2337),
 ('Exact standing normal derivative symbol', 1896, 1980),
 ('Full angular conversion and signed commutator tails', 384, 753),
 ('Compact beta proof of cubic-sector asymptotics', 1125, 1628),
 ('Completed product transfer and all remainder bounds', 1634, 1868),
 ('Localized Neumann transfer and full output estimates', 2918, 3176),
 ('Actual signed two-radius asymptotic assembly', 1, 379),
 ('Physical quadratic normalization and outgoing necessity', 5490, 5907),
]
chunks = []
manifest = []
for title, first, last in parts:
    piece = '\n'.join(lines[first-1:last])+'\n'
    manifest.append({'title':title,'first_line':first,'last_line':last,
                     'normalized_excerpt_sha256':hashlib.sha256(piece.encode()).hexdigest()})
    # Only remove inherited Markdown fence delimiters; retain all mathematical text.
    piece = '\n'.join(s for s in piece.splitlines() if s.strip() not in ('```','```text'))
    chunks.append('# Carrying text: '+title+'\n\n'+piece+'\n')
intro = ('# Complete analytic dependency closure for the new tilt theorem\n\n'
         'All source texts below were read as falsifiable mathematical proofs. '
         'Historical verdicts and historical operational instructions are not premises. '
         'The new proof P1, placed after these definitions, explicitly replaces the old '
         'M33 existence/inverse-certificate dependency by the assumed smooth first field '
         'and a direct tail bootstrap. No numerical premise remains. '
         'Only the formulas and estimates used by that proof are imported; unrelated '
         'old standalone claims are not part of the selected statement.\n\n')
proof = intro+'\n'.join(chunks)+'\n'+(out/'P1.md').read_text(encoding='utf-8')
statement = (out/'S1.md').read_text(encoding='utf-8')
(out/'closure.json').write_text(json.dumps({'source':str(src.relative_to(root)),
 'source_sha256':hashlib.sha256(raw).hexdigest(),'parts':manifest,
 'proof_characters':len(proof),'finite_certificates_used':False},indent=2),encoding='utf-8')
(out/'proof1.md').write_text(proof,encoding='utf-8')
(out/'req1.json').write_text(json.dumps({'statement':statement,'proof':proof},ensure_ascii=False),encoding='utf-8')
print(json.dumps({'proof_characters':len(proof),'proof_sha256':hashlib.sha256(proof.encode()).hexdigest(),'parts':len(parts)}))
