"""Prepare wider fixed-subspace families covering the entire unpaid envelope."""
from pathlib import Path
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
s=(ROOT/'results/c158/scripts/fit_family_004.py').read_text()
s=s.replace('families_004','families_008').replace('J=9;h=.25','J=9;h=.5')
s=s.replace('for center in [12.5,16.5]:','for center in [11.,12.,13.,14.,15.,16.]:')
s=s.replace('Q_suggested=12','Q_suggested=14').replace('h=[1,4]','h=[1,2]')
s=s.replace('rcond_diagnostic=1e-8','rcond_diagnostic=1e-8,fixed_basis_inner_rcond=1e-13')
p=ROOT/'results/c158/scripts/fit_families_008.py';assert not p.exists();p.write_text(s)
