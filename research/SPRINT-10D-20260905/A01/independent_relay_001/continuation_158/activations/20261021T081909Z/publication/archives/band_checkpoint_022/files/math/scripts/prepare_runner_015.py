"""Preserve failed014; strip extended prefix only when passing local entry paths."""
from pathlib import Path
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
for old,new in [('precheck_batch_014.py','precheck_batch_015.py'),('points_batch_014.py','points_batch_015.py')]:
    s=(ROOT/'results/c158/scripts'/old).read_text()
    s=s.replace("runpy.run_path(str(","runpy.run_path(str(")
    s=s.replace(",run_name='__main__')", ".removeprefix(chr(92)*2+'?'+chr(92)),run_name='__main__')")
    if old.startswith('precheck'):
        s=s.replace("    runpy.run_path(str(O/f'audit_{k}.py')", "    if not (O/f'IEEE_{k}.json').exists():runpy.run_path(str(O/f'audit_{k}.py')")
        s=s.replace('BENCHMARK_014.json','BENCHMARK_015.json')
    p=ROOT/'results/c158/scripts'/new;assert not p.exists();p.write_text(s)
