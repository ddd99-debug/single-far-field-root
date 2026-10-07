"""Exact finite algebra check and extraction of already downloaded DLMF pages.

Uses only the installed Python standard library. No network or installation.
This does not verify the full recursive argument or the original problem.
"""
from pathlib import Path
from fractions import Fraction as Q
from html.parser import HTMLParser
import json

ROOT = Path.cwd().resolve()
REF = ROOT / 'data/relay001/continuation_009_second_pass.refs/lead_sources'
LOG = ROOT / 'logs/relay001/continuation_009_second_pass'
LOG.mkdir(parents=True, exist_ok=True)

class Extract(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lines = []
        self.inmath = 0
        self.skip = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ('script', 'style'):
            self.skip += 1
        if tag == 'math':
            self.inmath += 1
            if 'alttext' in attrs:
                self.lines.append('\nMATH ' + attrs['alttext'] + '\n')
        if tag in ('p','section','h1','h2','h3','tr'):
            self.lines.append('\n')
    def handle_endtag(self, tag):
        if tag == 'math':
            self.inmath -= 1
        if tag in ('script','style'):
            self.skip -= 1
    def handle_data(self, data):
        if not self.inmath and not self.skip:
            self.lines.append(data)

for stem in ('dlmf_10_19', 'dlmf_10_49'):
    parser = Extract()
    parser.feed((REF/(stem+'.html')).read_text(encoding='utf-8'))
    (REF/(stem+'.txt')).write_text(''.join(parser.lines), encoding='utf-8')

def oddfact(n):
    ans = 1
    for j in range(n, 0, -2):
        ans *= j
    return ans

def moment(exponents):
    """Normalized integral of x^a y^b z^c on S2."""
    if any(e % 2 for e in exponents):
        return Q(0)
    ans = Q(1, oddfact(sum(exponents)+1))
    for e in exponents:
        ans *= oddfact(e-1)
    return ans

def project(A):
    # c_i = 3 E[theta_i (theta_x+i theta_y) (theta^T A theta)].
    vals = []
    for i in range(3):
        pair = []
        for j in range(2):
            total = Q(0)
            for p in range(3):
                for q in range(3):
                    ex = [0,0,0]
                    for v in (i,j,p,q):
                        ex[v] += 1
                    total += 3*A[p][q]*moment(ex)
            pair.append(total)
        vals.append(pair)
    return vals

records = []
for p,q in ((0,0),(0,1),(1,1),(0,2),(1,2)):
    M = [[Q(0) for _ in range(3)] for _ in range(3)]
    M[p][q] = M[q][p] = Q(1)
    trace = sum(M[i][i] for i in range(3))
    A = [[(5*M[i][j]-(trace if i == j else 0))/2 for j in range(3)] for i in range(3)]
    actual = project(A)
    expected = [[M[i][0], M[i][1]] for i in range(3)]
    assert actual == expected
    records.append({'basis_entry':[p,q], 'projected_coefficients':[[str(v) for v in row] for row in actual], 'exact_match':True})

result = {'scope':'Five-basis exact rational check of real quadratic degree-one correction; not a full proof verifier.',
          'arithmetic':'fractions.Fraction, exact spherical monomial moments',
          'records':records, 'all_equal':True,
          'extracted_sources':['dlmf_10_19.txt','dlmf_10_49.txt']}
(LOG/'lead_exact_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
