from pathlib import Path
import datetime
import difflib
import hashlib
import json
import shutil

task = Path(__file__).resolve().parent
phase = task.parents[1]
root = phase.parent
backup = task / 'r1_scope_before'
assert not backup.exists(), 'This is a one-time recorded transformation.'
backup.mkdir()
paths = [
    phase / 'manuscript/sections/central.tex',
    phase / 'manuscript/appendices/analytic_foundations.tex',
]
records = [
    'SOURCE_MAP_ANALYTIC.csv', 'CHANGE_CLASSIFICATION_ANALYTIC.csv',
    'OUTPUT_BINDING.json', 'AUTHOR_FREEZE.json', 'CHECKSUMS.sha256',
    'RESULT.md', 'STATE_DELTA.json', 'build_source_map.py', 'SYNTAX_QA.json',
]
for path in paths:
    shutil.copyfile(path, backup / path.name)
for name in records:
    shutil.copyfile(task / name, backup / name)

old_central = r'''Choose a compact modulus interval $I\Subset(0,1)$ containing
$\bar q$, a positive number $\sigma_*$, and widths $H_0,H_\infty$
with'''
new_central = r'''Choose a sufficiently small compact modulus interval
$I\Subset(0,1)$ with $\bar q\in\operatorname{int}I$, fixed
independently of $\lambda$, a positive number $\sigma_*$, and
widths $H_0,H_\infty$ with'''
old_foundations = r'''$\sigma=H-\log(1/Q)\ge\sigma_*>0$ and $H,Q$ in fixed compact
intervals. For the orders $r=0,4$ needed here,'''
new_foundations = r'''$\sigma=H-\log(1/Q)\ge\sigma_*>0$ and $H,Q$ in fixed compact
intervals. Here $X=X_1$ is the outer revolved embedding defined
from \eqref{an:meridian-factors}, and
$\tau=H=\sigma+\log(1/Q)$. The controlled annulus supplies
$X_z(\theta)=R_{-z}X_1(R_z\theta)$ for $|\operatorname{Im}z|\le H$;
thus this is the outer conormal estimate at its actual terminal
rotation width. For the orders $r=0,4$ needed here,'''
changes = []
for path, old, new in zip(paths, [old_central, old_foundations],
                          [new_central, new_foundations]):
    before = path.read_bytes()
    text = before.decode('utf-8')
    assert text.count(old) == 1, str(path)
    after = text.replace(old, new).encode('utf-8')
    path.write_bytes(after)
    rel = str(path.relative_to(phase)).replace('\\', '/')
    diff = ''.join(difflib.unified_diff(
        text.splitlines(keepends=True), after.decode().splitlines(keepends=True),
        fromfile='before/' + rel, tofile='after/' + rel))
    (task / (path.stem + '_R1_SCOPE.diff')).write_text(diff, encoding='utf-8', newline='\n')
    changes.append({'file': rel, 'classification': 'E1',
                    'before_sha256': hashlib.sha256(before).hexdigest(),
                    'after_sha256': hashlib.sha256(after).hexdigest(),
                    'new_estimate': False})

map_path = task / 'build_source_map.py'
text = map_path.read_text(encoding='utf-8')
old = "'an:local-section':('1590-1648;1420-1436;1491-1524',B+' §§7-8; '+E+' §3','E1','Complete theorem interface; H0>Hinfinity explicitly states the positive width loss already supplied in the iteration; actual construction in appendix.'),"
new = "'an:local-section':('1590-1648;1357-1357;1420-1436;1491-1524',B+' §§7-8; '+E+' §3','E1','Complete theorem interface; H0>Hinfinity states the supplied positive width loss. R1 scope clarification restores a sufficiently small modulus interval with qbar in its interior, fixed independently of lambda, as in P1357/P1493 and required by P1422-P1430; actual construction in appendix.'),"
assert text.count(old) == 1
text = text.replace(old, new)
old = "'an:leibniz':('1353-1376;1493-1499',P,'E1','P1364 explicit correction: operator derivatives vs full Leibniz product, P1-P8, only r=0,4.'),"
new = "'an:leibniz':('1070-1090;1099-1110;1353-1376;1493-1499',P,'E1','P1364 explicit correction: operator derivatives vs full Leibniz product, P1-P8, only r=0,4. R1 scope clarification identifies the actual outer embedding X=X1 and terminal rotation width tau=H=sigma+log(1/Q), supplied by P1099-P1110/P1357-P1376; no arbitrary embedding or excess-width assertion.'),"
assert text.count(old) == 1
map_path.write_text(text.replace(old, new), encoding='utf-8', newline='\n')

source = root / 'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md'
assert hashlib.sha256(source.read_bytes()).hexdigest() == '77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'
receipt = {
    'observed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'requested_by': 'Lead, after independent R1 scope comments',
    'scope': 'Two faithful E1 scope clarifications only; no mathematical repair',
    'frozen_v002_touched': False,
    'frozen_candidate_touched': False,
    'changes': changes,
    'source_ranges': {
        'an:local-section': ['1357', '1422-1430', '1493', '1501'],
        'an:leibniz': ['1072-1090', '1099-1110', '1357-1376'],
    },
    'M1_identified': False,
    'status': 'AUTHOR_E1_CLARIFICATION_COMPLETE_PENDING_NONAUTHOR_RECHECK',
}
(task / 'R1_SCOPE_RECEIPT.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
print(json.dumps(receipt, indent=2))
