"""Freeze the explicit reproduction boundary in a new packet producer."""
from pathlib import Path
P=Path(__file__).resolve().parent
s=(P/'freeze_author_054.py').read_text(encoding='utf8')
s=s.replace("    parts += [budgets,red,completion,closure,cov]","    parts += [budgets,red,completion,closure,cov,read(O/'REPRODUCTION_055.md')]")
s=s.replace("'DEPENDENCIES_022.md','BUDGETS_052.md']","'DEPENDENCIES_022.md','BUDGETS_052.md','REPRODUCTION_055.md']")
s=s.replace("    copy(ROOT/'data/c158.md',packet/'ORIGINAL_TASK.md')","    copy(ROOT/'data/c158.md',packet/'ORIGINAL_TASK.md')\n    copy(O/'REPRODUCTION_055.md',packet/'REPRODUCTION.md')")
s=s.replace('For read-only exact reconstruction, from payload/ run Python3.12 with numpy\navailable: python results/c158/scripts/recheck_band_037.py 11, and similarly',
    'For read-only exact reconstruction on Windows, from payload/ run Python3.12:\npython results/c158/scripts/recheck_band_037.py 11, and similarly')
s=s.replace('band through the owned wrapper with a new log label.','band through the owned wrapper with a new log label in the research workspace; use the standard-library read-only command described in the packet REPRODUCTION.md for its immutable payload.')
p=P/'freeze_author_057.py';assert not p.exists();compile(s,str(p),'exec');p.write_text(s,encoding='utf8')
print('Prepared freeze_author_057.py with actual theorem, complete bodies and Windows reproduction boundary.')
