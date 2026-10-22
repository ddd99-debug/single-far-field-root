"""One targeted ridge repair at centre15; no parameter sweep."""
from pathlib import Path
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]))
s=(ROOT/'results/c158/scripts/fit_families_008.py').read_text()
s=s.replace('families_008','families_009').replace('for center in [11.,12.,13.,14.,15.,16.]:','for center in [15.]:')
s=s.replace('basis=Vh[S>S[0]*1e-8,:].conj().T','basis=Vh[S>S[0]*1e-8,:].conj().T\n        ridge=1e-6*S[0]')
s=s.replace('zcoef,res,rank,sv=np.linalg.lstsq(A@basis,rhs,rcond=1e-13);c=basis@zcoef;cc.append(c)',
'''Ur,sv,Vhr=np.linalg.svd(A@basis,full_matrices=False)
            zcoef=Vhr.conj().T@((sv/(sv*sv+ridge*ridge))*(Ur.conj().T@rhs))
            rank=len(sv);c=basis@zcoef;cc.append(c)
            print(json.dumps(dict(event='ridge_spectrum',center=center,kappa=k,sigma_min=float(sv[-1]),sigma_max=float(sv[0]),ridge=float(ridge),sampled_fit_l2=float(np.linalg.norm(A@c-rhs)))),flush=True)''')
s=s.replace('fixed_basis_inner_rcond=1e-13','fixed_basis_ridge=float(ridge),ridge_ratio=1e-6')
p=ROOT/'results/c158/scripts/fit_repair_009.py';assert not p.exists();p.write_text(s)
