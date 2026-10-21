"""Targeted source-radius shift for the isolated centre15 representation failure."""
from pathlib import Path
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
s=(ROOT/'results/c158/scripts/fit_families_008.py').read_text()
s=s.replace('families_008','families_011').replace('for center in [11.,12.,13.,14.,15.,16.]:','for center in [15.]:')
s=s.replace("['sources']","['sources']*(14/15)",1)
s=s.replace('source_count=len(fullsrc),','source_count=len(fullsrc),source_alpha_suggested=[700001,1000000],source_shift_diagnostic="14/15 of old source dictionary; physical K unchanged",')
p=ROOT/'results/c158/scripts/fit_repair_011.py';assert not p.exists();p.write_text(s)
# New ownership wrapper declares concrete numerical output directories before execution.
w=(ROOT/'results/c158/scripts/run_owned_001.py').read_text()
w=w.replace("label=sys.argv[2];args=sys.argv[3:]","label=sys.argv[2];declared=sys.argv[3];args=sys.argv[4:]\n    op=Path(declared).resolve()\n    if not op.is_relative_to(OUT):raise RuntimeError('output outside C158')")
w=w.replace("output_directory='results/c158',log=", "output_directory=str(op.relative_to(ROOT)),declared_outputs=[str(op.relative_to(ROOT))+'/**'],log=")
q=ROOT/'results/c158/scripts/run_owned_002.py';assert not q.exists();q.write_text(w)
