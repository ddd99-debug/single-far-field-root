"""Refit true plane-wave ring sources on frozen smooth toroidal wall candidates."""
from pathlib import Path
import json
from toroidal_pure_plane_collocation import np, trig_basis
from scipy.special import ellipkm1


def geometry(theta, x):
    basis = trig_basis(theta, (len(x)//2 - 1)//2)
    h = basis.shape[1]
    a = 2.45 + .85*np.tanh(basis@x[:h])
    b = a + 2.95 + 1.55*np.tanh(basis@x[h:])
    return a,b


def columns(major, theta, x, source_theta, source_rad, count):
    rho_y = major + source_rad*np.cos(source_theta)
    z_y = source_rad*np.sin(source_theta)
    a,b = geometry(theta,x)
    radii = np.r_[a,b]
    angles = np.tile(theta,2)
    rho = major+radii*np.cos(angles)
    z = radii*np.sin(angles)
    grid = 1-np.cos(2*np.pi*np.arange(count)/count)
    mat = np.empty((len(z),len(z_y)),dtype=complex)
    for start in range(0,len(z),8):
        sl = slice(start,min(start+8,len(z)))
        near = (rho[sl,None]-rho_y)**2+(z[sl,None]-z_y)**2
        far = (rho[sl,None]+rho_y)**2+(z[sl,None]-z_y)**2
        static = 2*ellipkm1(near/far)/(np.pi*np.sqrt(far))
        dist = np.sqrt(near[:,:,None]+2*(rho[sl,None]*rho_y)[:,:,None]*grid)
        mat[sl] = static+(np.expm1(1j*dist)/dist).mean(axis=2)
    return mat,np.exp(1j*z)


def stats(error):
    err = np.abs(error).reshape(2,-1)
    return dict(rms=np.sqrt((err**2).mean(axis=1)).tolist(),maximum=err.max(axis=1).tolist())


def main():
    folder=Path(__file__).resolve().parent/"pure-plane-toroidal-screen-20261203"
    results=[]
    for f in sorted(folder.glob("r*-s*-n*.json")):
        rec=json.loads(f.read_text())
        for rings in [64,96]:
            x=np.asarray(rec["coefficients"])
            source=2*np.pi*(np.arange(rings)+.021)/rings
            rs=.80*geometry(source,x)[0]
            train=2*np.pi*(np.arange(2*rings)+.17)/(2*rings)
            hold=2*np.pi*(np.arange(263)+.43)/263
            mat,p=columns(rec["major"],train,x,source,rs,384)
            val,pval=columns(rec["major"],hold,x,source,rs,768)
            n=len(train)
            a_pair=np.linalg.lstsq(mat,-p,rcond=1e-12)[0]
            a_inner=np.linalg.lstsq(mat[:n],-p[:n],rcond=1e-12)[0]
            rr=dict(shape=f.name,rings=rings,pair=stats(val@a_pair+pval),
                    inner_only=stats(val@a_inner+pval),norm_pair=float(np.linalg.norm(a_pair)),
                    norm_inner=float(np.linalg.norm(a_inner)))
            results.append(rr)
            print(f.name,rings,rr["pair"]["rms"],rr["inner_only"]["rms"],flush=True)
            (folder/"adaptive_ring_refit.json").write_text(json.dumps(results,indent=2))
if __name__ == "__main__":
    main()
