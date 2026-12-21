from pathlib import Path
from hashlib import sha256
O=Path(__file__).parent
s=(O.parent/"mt-edge-20261221/edge-thick-oblique.md").read_bytes()
assert sha256(s).hexdigest()=='3447b9681b94954d9909449b720df8a033a084063b0a33d2231370ab8166227e'
s=s.decode()
f=O/'arbitrary.md'
a=f.read_text('utf8')
assert '(O3)' not in a
a+=s[s.index('Let $G$ be holomorphic on this tube'):s.index('For the two exceptional coefficients use the polynomial')]
a+='\n### Angular extension\n\n'
a+=s[s.index("Fix one $m$ and omit"):s.index("Let $P_m$ be $P_{\\rm all}$")]
a=a.replace('and $p=p_m$','').replace('and $p=p_m$.','.')
f.write_bytes(a.encode())
