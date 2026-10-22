"""Fixed symmetric dictionary, polynomial frequency coefficients; diagnostics only."""
from fit_symmetric_001 import matrix,diagnostic,points,ROOT
import numpy as np,json,time,hashlib
O=ROOT/'results/c158/families_010';O.mkdir(exist_ok=True)
def main():
    src=np.load(ROOT/'results/c158/fit_002/anchor_16.5_1e-08.npz')['sources']
    xx=points(65,33);test=points(59,29)
    J=9;h=.5;nodes=np.cos((2*np.arange(J+1)+1)*np.pi/(2*(J+1)))
    for center in [15.]:
        t0=time.perf_counter();cc=[]
        Ac=matrix(xx,src,center)
        U,S,Vh=np.linalg.svd(Ac,full_matrices=False)
        basis=np.eye(Ac.shape[1],dtype=np.complex128)
        ridge=1e-6*S[0]
        for j,z in enumerate(nodes):
            k=center+h*z;A=matrix(xx,src,k);rhs=-np.exp(1j*k*xx[:,0])
            Ur,sv,Vhr=np.linalg.svd(A@basis,full_matrices=False)
            zcoef=Vhr.conj().T@((sv/(sv*sv+ridge*ridge))*(Ur.conj().T@rhs))
            rank=len(sv);c=basis@zcoef;cc.append(c)
            print(json.dumps(dict(event='ridge_spectrum',center=center,kappa=k,sigma_min=float(sv[-1]),sigma_max=float(sv[0]),ridge=float(ridge),sampled_fit_l2=float(np.linalg.norm(A@c-rhs)))),flush=True)
            print(json.dumps(dict(event='fit',center=center,j=j,kappa=k,rank=int(rank),l1=float(sum(abs(c))))),flush=True)
        coef=np.linalg.solve(np.polynomial.polynomial.polyvander(nodes,J),np.array(cc))
        budget=np.sum(abs(coef),axis=1)
        fullcoef=np.repeat(coef/8,8,axis=1)
        fullsrc=src.reshape(-1,3)
        rec=dict(status='EXACT_DYADIC_CANDIDATE_NOT_CERTIFIED',J=J,Q_suggested=14,kappa0=[int(center*2),2],h=[1,2],
            interval=[str(center-h),str(center+h)],source_count=len(fullsrc),
            sources_hex=[[float(v).hex() for v in row] for row in fullsrc],
            coefficient_components_hex=[[[float(z.real).hex(),float(z.imag).hex()] for z in row] for row in fullcoef],
            exact_symmetry='each consecutive8 sources is sign2/sign3/swap orbit with identical dyadic coefficients',
            coefficient_l1_diagnostic=budget.tolist(),basis_description="entire fixed562-column dictionary",rcond_diagnostic=None,fixed_basis_ridge=float(ridge),ridge_ratio=1e-6)
        out=O/f'family_{center}.json';assert not out.exists()
        out.write_text(json.dumps(rec,indent=2)+'\n')
        np.savez(O/f'family_{center}.npz',sources=src,coefficients=coef)
        samples=[]
        for z in np.linspace(-1,1,17):
            k=center+h*z;c=np.polynomial.polynomial.polyval(z,coef)
            bd,tan=diagnostic(test,src,c,k)
            row=dict(zeta=float(z),kappa=float(k),sampled_boundary_max=bd,sampled_tangent_max=tan)
            samples.append(row);print(json.dumps(dict(event='check',center=center,**row)),flush=True)
        report=dict(status='FLOATING_DIAGNOSTIC_ONLY',input_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),samples=samples,
            budget=float(sum(budget)),max_boundary=max(r['sampled_boundary_max'] for r in samples),
            max_tangent=max(r['sampled_tangent_max'] for r in samples),elapsed_seconds=time.perf_counter()-t0)
        (O/f'diagnostic_{center}.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(dict(event='summary',center=center,**{k:v for k,v in report.items() if k!='samples'})),flush=True)
if __name__=='__main__':main()

