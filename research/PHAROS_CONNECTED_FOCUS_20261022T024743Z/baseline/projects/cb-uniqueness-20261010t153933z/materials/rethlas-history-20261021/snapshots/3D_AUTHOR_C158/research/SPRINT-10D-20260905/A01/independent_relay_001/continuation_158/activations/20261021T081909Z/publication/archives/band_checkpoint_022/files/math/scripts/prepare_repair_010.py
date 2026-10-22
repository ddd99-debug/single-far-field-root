"""Isolate basis restriction: same ridge as009, include whole fixed dictionary."""
from pathlib import Path
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
s=(ROOT/'results/c158/scripts/fit_repair_009.py').read_text()
s=s.replace('families_009','families_010')
s=s.replace('basis=Vh[S>S[0]*1e-8,:].conj().T','basis=np.eye(Ac.shape[1],dtype=np.complex128)')
s=s.replace('rcond_diagnostic=1e-8','basis_description="entire fixed562-column dictionary",rcond_diagnostic=None')
p=ROOT/'results/c158/scripts/fit_repair_010.py';assert not p.exists();p.write_text(s)
