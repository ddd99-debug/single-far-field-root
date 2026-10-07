"""Freeze the physical editor's source maps and structural checks.

This performs no mathematical/numerical scattering computation.  All paths
are resolved within the C095 stage containing this script.
"""
from pathlib import Path
import csv
import hashlib
import json
import re
from datetime import datetime, timezone

TASK = Path(__file__).resolve().parent
PHASE = TASK.parent.parent
STAGE = PHASE.parent
MAN = PHASE / 'manuscript'
P = STAGE / 'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md'
FILES = [MAN / 'sections/physical_realization.tex',
         MAN / 'appendices/torus_operator.tex',
         MAN / 'appendices/compact_return.tex']
COMMIT = 'b4967d7ef36138eab49376563c45348ac0b0be41'
OLD = 'continuation_093/phase087/SUBMITTED_PROOF_REQ1.md'
AUDIT = '97593d915cfe8ff095c889f64cd5d113aa6d0c26'
EXPECTED = '77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'
assert hashlib.sha256(P.read_bytes()).hexdigest() == EXPECTED
assert len(P.read_text(encoding='utf-8').splitlines()) == 2034

# label: exact old lines, classification, scoped audit cross-reference, note
MAP = {
 'ph:realization': ('1657-1665;1667-1853','E0','C_TORUS C1-C6; E_TERMINAL first report section 4','Reorganized theorem; every operator and synthesis step points to a complete included proof.'),
 'ph:target-illumination': ('1869-1877;1592-1596','E1','C_TORUS C6; D_DEGREE sections 4-5','Displays the normalization of the supplied zonal Herglotz identity; whole analytic quadrature retained.'),
 'ph:feedback': ('1855-1867;1948-1972','E0','C_TORUS C7; D_DEGREE section 5','Only actual outgoing sphere-Cauchy output and finite regular Q fields are remote loads.'),
 'ph:joint-root': ('1594-1638;1906-1921;1948-2000;2023-2027','E1','D_DEGREE sections 3-7; E_TERMINAL synthesis sections 4-5','Historical SECTION condition explicitly discharged by an:local-section and an:control-loops; no audit verdict is a premise.'),
 'ph:physical-endpoint': ('15-17;27;1594-1596;1671-1679;2002-2016;2032-2034','E1','C_TORUS C9 conditional scope retained in provenance; D_DEGREE section 8; E_TERMINAL first report section 5','Replaces historical conditional language only through the exact supplied local-section and joint-root interfaces; all walls and own exteriors checked.'),
 'ph:scaling': ('19-21;2008-2014','E0','D_DEGREE section 8; E_TERMINAL first report section 5','Original fixed k,d, incident amplitude one and factor k^{-1} in far field retained.'),
 'ph:ring-kernel': ('1667-1701','E0','C_TORUS C1','Actual 3D area and full azimuthal integral retained; DLMF formula scoped to positive argument.'),
 'ph:kernel-estimate': ('1703-1723','E1','C_TORUS C1-C2; E_TERMINAL first report section 4','Adds explicit finite-part constant already reconstructed in C1; retains original concentration mass, b/delta derivatives and antipodal endpoint. No stronger diagonal regularity.'),
 'ph:source-area': ('1725-1753','E0','C_TORUS C3','Exact source-area subtraction and circle contact identity; C-to-C norm only.'),
 'ph:disk-inverse': ('1755-1759','E1','C_TORUS C4; E_TERMINAL FINAL_CROSS_MODULE_SYNTHESIS section 3','Original flux/jump proof preserved; exact Fourier multiplier elaboration is supplied in frozen C094, clarifying continuous null-density regularity. Same fixed circle, space and positive parameters.'),
 'ph:cross-interaction': ('1761-1776','E0','C_TORUS C4','All finite cross blocks and complete Neumann inverse retained; sector restriction explicit.'),
 'ph:plane-coefficient': ('1778-1812','E0','C_TORUS C5','Exact coefficient-one load, corrected plus target phase, source-normal and area factors preserved.'),
 'ph:disk-coefficient': ('1814-1835','E1','C_TORUS C5; supplied local DLMF formula files','Expands the exact Y_n series already invoked in P1829; complete tail, all disk modes and fixed positive endpoint tube retained.'),
 'ph:real-controls': ('1837-1853','E0','C_TORUS C6','Real bounded radius offsets and four arccos phases; no argument of variable z.'),
 'ph:green-correction': ('1855-1867','E0','C_TORUS C7','Regular axisymmetric Green correction only; source diagonal not relabeled smooth.'),
 'ph:coefficient-tail': ('1598-1604;1923-1946','E1','C_TORUS C8; D_DEGREE sections 3.1 and 5','Uses supplied imaginary-sphere proof with explicit r*=4L inside 6L; keeps full coefficient estimate and norm-one real projections.'),
 'ph:operator-continuity': ('1865-1867;1948-1972','E0','C_TORUS C8; D_DEGREE section 5','Full logarithmic strip, resolvent, sphere-Cauchy load and X_2L continuity; no nonlinear contraction assumed.'),
 'ph:degree': ('2000;2021-2029','E1','D_DEGREE section 6','Expands the supplied classical signed-count/product/winding proof; exact orientation and both boundary components stated.'),
 'ph:compact-root': ('1974-1998;2025-2027','E1','D_DEGREE sections 6-7; E_TERMINAL synthesis section 5','One explicit joint homotopy from supplied two homotopies; preserves both avoidance inequalities and exact -2 degree.'),
}

texts = {p: p.read_text(encoding='utf-8') for p in FILES}
labels = {}
for p, s in texts.items():
    for m in re.finditer(r'\\label\{([^}]+)\}', s):
        assert m[1] not in labels, ('duplicate', m[1])
        labels[m[1]] = (p, s.count('\n', 0, m.start()) + 1)

rows = []
for key, (oldlines, cls, review, note) in MAP.items():
    p, line = labels[key]
    lines = texts[p].splitlines()
    start = line
    while start > 1 and not re.search(r'\\begin\{(?:lemma|proposition|corollary)\}', lines[start-1]):
        start -= 1
    end = next(j + 1 for j in range(line - 1, len(lines)) if '\\end{proof}' in lines[j])
    rows.append(dict(new_file=p.relative_to(PHASE).as_posix(), new_label=key,
        new_lines=f'{start}-{end}', frozen_commit=COMMIT, frozen_path=OLD,
        old_actual_line_ranges=oldlines, c094_commit=AUDIT,
        c094_scoped_crosscheck=review, classification=cls,
        status='DRAFT_READY_FOR_NONAUTHOR_REVISION_REVIEW', reviewer_notes=note))

extras = [
 ('sections/physical_realization.tex','ph:section','1-33','15-17;1657-1679;1960','E0','Physical definitions; disk h disambiguates central a; scattered-only outgoing convention.'),
 ('sections/physical_realization.tex','ordered finite choices','166-204','9-17;1592-1604;1839-1877;1906-1921;1948-1980','E1','Explicit fixed L/sphere then t,rho, then quadrature/positive tubes/count, then ONE finite R before ALL N; C094 D section 4.'),
 ('appendices/torus_operator.tex','ph:torus-appendix / ph:cfie','1-41','1659-1679','E0','Actual 3D normal, area, CFIE and invariant-density restriction.'),
 ('appendices/compact_return.tex','SECTION discharge concluding paragraph','300-312','10-17;1594-1648;1908-1921;2016;2034','E1','Historical conditional scope changed only after exact Module II section supplied; retains necessity of full local-input ball.'),
]
for f, key, lines, oldlines, cls, note in extras:
    p = MAN / f
    a = texts[p].splitlines()
    if key == 'ph:section' or key == 'ph:torus-appendix / ph:cfie':
        first_result = next(i+1 for i,x in enumerate(a)
          if re.search(r'\\begin\{(?:proposition|lemma|corollary)\}', x))
        lines = f'1-{first_result-1}'
    if key == 'ordered finite choices':
        first = next(i+1 for i,x in enumerate(a)
          if x.startswith('\\subsection{Fixing the geometry'))
        last = next(i+1 for i,x in enumerate(a)
          if i+1>first and x.startswith('\\begin{proposition}'))-1
        lines = f'{first}-{last}'
    if key == 'SECTION discharge concluding paragraph':
        first = next(i+1 for i,x in enumerate(a) if x.startswith('The hypotheses of Proposition'))
        lines = f'{first}-{len(a)}'
    rows.append(dict(new_file='manuscript/'+f,new_label=key,new_lines=lines,
      frozen_commit=COMMIT,frozen_path=OLD,old_actual_line_ranges=oldlines,
      c094_commit=AUDIT,c094_scoped_crosscheck='C_TORUS/D_DEGREE/E_TERMINAL, with role limitations retained',
      classification=cls,status='DRAFT_READY_FOR_NONAUTHOR_REVISION_REVIEW',reviewer_notes=note))

# Exact secondary provenance for every audit-supplied E1 elaboration.
# These rows record supplied calculations, never use a review verdict as a premise.
secondary = [
 ('ph:kernel-estimate','reviews/C_TORUS/FIRST_REPORT.md','58-64',
  'Explicit log(8b) finite-part formula and its elementary subtraction proof, supplied C094 elaboration of P1703-1723.'),
 ('ph:kernel-estimate','reviews/C_TORUS/FIRST_REPORT.md','94-104',
  'Explicit delta-downarrow-zero concentration primitive and independent derivative of the finite part; original 1/b term retained.'),
 ('ph:disk-inverse','reviews/C_TORUS/FIRST_REPORT.md','132-141',
  'Exact circle CFIE multiplier clarifying continuous null-density injectivity for the same original operator and space.'),
 ('ph:disk-inverse','reviews/E_TERMINAL/FINAL_CROSS_MODULE_SYNTHESIS.md','43-64',
  'Complete layer-mode formulas, multiplier, and explanation why this elaborates rather than replaces the original flux/jump proof.'),
 ('ph:compact-root','reviews/D_DEGREE/FIRST_REPORT.md','112-125',
  'Single explicit homotopy, both product-boundary inequalities, usual annulus orientation and signed degree -2.'),
 ('ph:compact-root','reviews/D_DEGREE/FIRST_REPORT.md','127-135',
  'Explicit exclusion of a boundary limiting lambda in the same complete-function compact limit.'),
 ('ph:disk-coefficient','reviews/C_TORUS/dlmf_y_integer.tex','1-7',
  'Supplied primary DLMF 10.8.1 formula bytes: expanded exact Y_n series invoked at P1829; direct uniform tail proof remains in manuscript.'),
]
for key, path, oldlines, note in secondary:
    primary = next(r for r in rows if r['new_label']==key)
    oldfile=STAGE/'input/c094_audit'/path
    count=len(oldfile.read_text(encoding='utf-8').splitlines())
    start,end=map(int,oldlines.split('-'))
    assert start<=count
    end=min(end,count)
    rows.append(dict(new_file=primary['new_file'],new_label=key+' [secondary provenance]',
      new_lines=primary['new_lines'],frozen_commit=AUDIT,
      frozen_path='continuation_094/phase088/'+path,
      old_actual_line_ranges=f'{start}-{end}',c094_commit=AUDIT,
      c094_scoped_crosscheck=path,classification='E1',
      status='DRAFT_READY_FOR_NONAUTHOR_REVISION_REVIEW',reviewer_notes=note))

layout_receipt=TASK/'LAYOUT_REVISION_RECEIPT.json'
if layout_receipt.exists():
    for item in json.loads(layout_receipt.read_text(encoding='utf-8'))['changes']:
        rows.append(dict(new_file=item['file'],new_label=item['label']+' [E0 layout repair]',
          new_lines=item['new_lines'],frozen_commit=COMMIT,frozen_path=OLD,
          old_actual_line_ranges=item['old_proof_lines'],c094_commit=AUDIT,
          c094_scoped_crosscheck='No mathematical revision; source mapping unchanged',
          classification='E0',status='DRAFT_READY_FOR_NONAUTHOR_REVISION_REVIEW',
          reviewer_notes='Split overfull display only; prior bytes/hashes and exact diff retained in task revisions.'))

with (TASK/'SOURCE_MAP.csv').open('w',newline='',encoding='utf-8') as out:
    writer=csv.DictWriter(out,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
classrows=[dict(change_id=f'PH-{i:03d}',classification=r['classification'],
      location=r['new_file']+'#'+r['new_label'],old_lines=r['old_actual_line_ranges'],
      description=r['reviewer_notes'],new_bearing_math='NONE_IDENTIFIED_BY_AUTHOR_EDITOR',
      status=r['status']) for i,r in enumerate(rows,1)]
with (TASK/'CHANGE_CLASSIFICATION.csv').open('w',newline='',encoding='utf-8') as out:
    writer=csv.DictWriter(out,fieldnames=list(classrows[0]));writer.writeheader();writer.writerows(classrows)

checks=[]
for p,s in texts.items():
    stack=[]
    for m in re.finditer(r'\\(begin|end)\{([^}]+)\}',s):
        if m[1]=='begin': stack.append(m[2])
        else:
            assert stack and stack[-1]==m[2], (p,m[2],stack)
            stack.pop()
    assert not stack,(p,stack)
    braces=0
    for m in re.finditer(r'(?<!\\)[{}]',s):
        braces+=1 if m[0]=='{' else -1
        assert braces>=0,(p,'brace underflow')
    assert braces==0,(p,'brace balance',braces)
    refs=re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',s)
    assert all(r in labels for r in refs if r.startswith('ph:')),(p,'missing physical label')
    assert all(r in {'an:local-section','an:control-loops'} for r in refs if not r.startswith('ph:'))
    checks.append(dict(file=p.relative_to(PHASE).as_posix(),bytes=p.stat().st_size,
      lines=len(s.splitlines()),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
      balanced_environments=True,balanced_braces=True,all_physical_references_present=True,
      external_interfaces=sorted(set(r for r in refs if not r.startswith('ph:')))))
result=dict(utc=datetime.now(timezone.utc).isoformat(),scope='STRUCTURAL_EDITORIAL_CHECK_ONLY',
    mathematical_verification='NOT_PERFORMED_BY_THIS_SCRIPT',
    external_interfaces='Must be supplied and cross-checked in assembled manuscript',
    frozen_proof_sha256=EXPECTED,source_map_rows=len(rows),files=checks)
(TASK/'STATIC_QA.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
inputs=[STAGE/'USER_ATTACHMENT.md',STAGE/'BOUNDARY.json',STAGE/'input/ORIGINAL_PROBLEM.md',
        STAGE/'input/frozen_candidate/SUBMITTED_STATEMENT_REQ1.md',P,
        STAGE/'input/frozen_candidate/ERRATA.md']
for rel in ['AUDIT_REPORT.md','PARAMETER_DEPENDENCY.md',
 'reviews/C_TORUS/FIRST_REPORT.md','reviews/D_DEGREE/FIRST_REPORT.md',
 'reviews/E_TERMINAL/FIRST_REPORT.md','reviews/E_TERMINAL/POST_FIRST_COMPARISON.md',
 'reviews/E_TERMINAL/FINAL_CROSS_MODULE_SYNTHESIS.md',
 'reviews/C_TORUS/dlmf_j_series.tex','reviews/C_TORUS/dlmf_y_integer.tex',
 'reviews/C_TORUS/dlmf_y_zero.tex','reviews/C_TORUS/dlmf_wronskian.tex']:
    inputs.append(STAGE/'input/c094_audit'/rel)
(TASK/'READ_BINDING.json').write_text(json.dumps(dict(
    scope='Actual input-byte hashes for the read coverage record',
    files=[dict(path=p.relative_to(STAGE).as_posix(),bytes=p.stat().st_size,
       lines=len(p.read_text(encoding='utf-8').splitlines()),
       sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in inputs]),indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))

manifest=[]
for p in FILES+sorted(TASK.rglob('*')):
    if p.is_file() and p not in {TASK/'CHECKSUMS.sha256',TASK/'run_packet.log'}:
        manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(PHASE).as_posix())
(TASK/'CHECKSUMS.sha256').write_text('\n'.join(manifest)+'\n',encoding='utf-8')
