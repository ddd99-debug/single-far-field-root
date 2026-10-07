from pathlib import Path
import hashlib, json, difflib

here = Path(__file__).resolve().parent
relay = here.parent.parent
source = relay / '.runtime/generation/results/relay001/continuation_013_central_range/STATEMENT.md'
raw = source.read_bytes()
digest = lambda b: hashlib.sha256(b).hexdigest()
assert digest(raw) == 'd9c9c77fd751681b104efd222153c696dbc3db00757e20b4a697d5f275df9a95'
old = b'''1. The entire real space of common homogeneous physical tangents is
   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every smooth
   first tangent is Wp_beta=Wp+i beta h1 Psi and
   f_beta,R=f_R+beta y1(R)/kappa_R. This covers all azimuths and both poles.'''
new = b'''1. The entire real space of common homogeneous physical tangents is
   H=i beta h1 Psi, h_R=beta y1(R)/kappa_R, beta real. Hence every actual
   first total derivative for the prescribed linear incident interpolation is
   W_beta=(Wp-U0)+i beta h1 Psi. Define its shifted representative by
   Wp_beta:=W_beta+U0=Wp+i beta h1 Psi. The real boundary speeds are
   f_beta,R=f_R+beta y1(R)/kappa_R. This covers all azimuths and both poles.'''
assert raw.count(old) == 1
normalized = raw.replace(old, new, 1)
out = here / 'NORMALIZED_STATEMENT.md'
with out.open('xb') as f:
    f.write(normalized)
diff = ''.join(difflib.unified_diff(raw.decode('utf-8').splitlines(True), normalized.decode('utf-8').splitlines(True), fromfile='author/STATEMENT.md', tofile='controller/NORMALIZED_STATEMENT.md'))
with (here / 'STATEMENT_NORMALIZATION.diff').open('x', encoding='utf-8', newline='\n') as f:
    f.write(diff)
binding = {
    'source_relative': source.relative_to(relay).as_posix(),
    'source_sha256': digest(raw), 'source_bytes': len(raw),
    'normalized_sha256': digest(normalized), 'normalized_bytes': len(normalized),
    'replacement_count': 1,
    'all_other_original_bytes_preserved': True,
    'original_statement_and_complete_proof_modified': False,
    'status': 'Explicit controller amendment before first M79 fresh submission; not a verifier verdict or mathematical acceptance.'
}
with (here / 'NORMALIZATION_BINDING.json').open('x', encoding='utf-8', newline='\n') as f:
    json.dump(binding, f, ensure_ascii=False, indent=2)
    f.write('\n')
print(json.dumps(binding))
