from pathlib import Path
import json, hashlib, requests, subprocess
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):
    p=Path('\\\\?\\'+str(p))
def put(name,s):
    (p/name).write_bytes(s.encode('utf-8'))
put('NEXT_ACTION.md', '''# Phase005 mathematical decision

Proposed claim: every smooth real azimuthal-order-one first wall direction v_a,v_b carrying a full compatible first Helmholtz field W at the complex dipole shell is tangent to an EXACT small-parameter family of real nested walls with Dirichlet eigenvalue 1 of multiplicity three. Six quadratic outer-wall controls should solve the nonlinear spectral matrix equation. The eigenfield can be normalized to have Eulerian derivative W, including its exact coefficient-one plane insertion.

I will then test the actual spectral eigenfield's continuation, using its boundary normal densities, into a globally entire incidence plus one outgoing field on the true exterior. The selected spectral construction is not itself a physical scattering construction. The exact required global moment condition must be derived and its domain tested on the actual constructed fields.

This would remove the nonlinear real-shell/PDE compatibility problem at nonzero parameter. M48/P3 supply compatible formal jets and finite-order scattering realizations; they do not assert an exact nonlinear spectral family. Phase004 excludes particular global-complex LOG completions; the present additive real-shell construction does not impose that global field domain.

Counterattack: retain the analytic spectral family as the main candidate, and test whether an actual flat-in-parameter spatially nonanalytic wall perturbation, followed by the same exact spectral correction, preserves every jet while preventing exterior extension of its actual nonzero eigenfield. This tests a claimed implication on actual coupled walls, not a freely prescribed residual. It must not be substituted for deciding the analytic candidate's entire-incidence condition.

Original fixed k,d, coefficient-one plane target remains UNRESOLVED. RH_MODE=RETHLAS_ONLY; Astra/ultra configured; effective backend identity UNVERIFIED. No frozen outputs are changed.
''')
put('RESUME.md','''# Phase005 live resume

Phase004 A2, RESULT, RESUME, REPAIR, corrected map and actual resp2/resp4 have been read. No initial judgment or B review repeated. Native memory initialized. NEXT_ACTION.md selects exact nonlinear spectral continuation plus an actual global source-extension test. Work in progress; no new proof accepted yet.
''')
sources=[]
for aid,n in [('0705.1263','H07'),('1505.02453','H15')]:
    u='https://arxiv.org/pdf/'+aid
    r=requests.get(u,timeout=90)
    r.raise_for_status()
    (p/(n+'.pdf')).write_bytes(r.content)
    z=subprocess.run(['D:/texlive/2023/bin/windows/pdftotext.exe','-layout',str(p/(n+'.pdf')),str(p/(n+'.txt'))],capture_output=True,text=True)
    sources.append(dict(arxiv_id=aid,url=u,sha256=hashlib.sha256(r.content).hexdigest(),extract_exit=z.returncode,stderr=z.stderr))
put('src.json',json.dumps(sources,indent=2))
print(json.dumps(sources))
