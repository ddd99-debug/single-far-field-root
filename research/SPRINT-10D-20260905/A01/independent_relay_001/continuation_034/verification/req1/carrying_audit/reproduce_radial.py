"""Reproduce the five nonresonance enclosures solely from the user packet."""
from pathlib import Path
import hashlib
import json

p = Path(__file__).resolve().parent
packet = p.parent / 'prompt.md'
text = packet.read_text(encoding='utf-8')
heading = '## Complete extracted radial definitions used by that program'
source = text.split(heading, 1)[1].split('```python\n', 1)[1].split('\n```', 1)[0]
(p / 'radial_definitions.py').write_text(source, encoding='utf-8')
ns = {}
exec(compile(source, str(p / 'radial_definitions.py'), 'exec'), ns)
a, b, jy = ns['a'], ns['b'], ns['jy']
ja, ya = jy(a, 6)
jb, yb = jy(b, 6)
vals = {}
for degree in (1, 2, 4, 5, 6):
    enclosure = jb[degree] * ya[degree] - yb[degree] * ja[degree]
    assert not enclosure.lo <= 0 <= enclosure.hi
    vals[str(degree)] = enclosure.out()
bound = ns['UP'].multiply(b.hi, b.hi)
assert bound < ns['D'](49)
result = {
    'source': 'embedded radial definitions in current prompt only',
    'packet_sha256': hashlib.sha256(packet.read_bytes()).hexdigest(),
    'embedded_source_sha256': hashlib.sha256(source.encode()).hexdigest(),
    'phi_l_b': vals,
    'b_squared_upper': str(bound),
    'all_five_exclude_zero': True,
    'b_squared_less_than_49': True,
}
(p / 'radial_reproduction.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))
