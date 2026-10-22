"""One fresh bounded C081 C4 field diagnostic; no numerical certificate.
Run ONLY with pharos compute, default tier. No subprocesses or downloads.
See stage11n/results/launch-20261021/C_C081_ACTUAL_OUTWARD_RETURN/FORMULATION.md.
"""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
import json
import math
import time
from pathlib import Path
import numpy as np
import scipy.linalg as la
from scipy.linalg.lapack import zgecon

OUT = Path(__file__).resolve().parent
START = time.monotonic()
D = np.array([math.sin(.7), 0., math.cos(.7)])
PI = np.pi
BATCH = 256
GAP = .2
TOP = 2.8
LOG = open(OUT/'progress.log', 'w', buffering=1)

def log(message):
    s = f'{time.monotonic()-START:.3f}s {message}'
    print(s, flush=True)
    LOG.write(s+'\n')

def checktime():
    if time.monotonic()-START > 510:
        raise RuntimeError('Precommitted internal 510-second work limit reached')

def grid(nphi, ntheta, offphi=0., offtheta=0.):
    return np.meshgrid(2*PI*(np.arange(nphi)+offphi)/nphi,
                       2*PI*(np.arange(ntheta)+offtheta)/ntheta, indexing='ij')

def shape(phi, theta):
    a = .8*(1+.15*(np.sin(phi)+.37*np.sin(2*phi+theta)+.23*np.cos(3*phi-2*theta)))
    ap = .12*(np.cos(phi)+.74*np.cos(2*phi+theta)-.69*np.sin(3*phi-2*theta))
    at = .12*(.37*np.cos(2*phi+theta)+.46*np.sin(3*phi-2*theta))
    return a, ap, at

def coords(phi, theta, r):
    erho = np.stack((np.cos(phi), np.sin(phi), np.zeros_like(phi)), axis=-1)
    ephi = np.stack((-np.sin(phi), np.cos(phi), np.zeros_like(phi)), axis=-1)
    er = np.cos(theta)[...,None]*erho
    er[...,2] = np.sin(theta)
    et = -np.sin(theta)[...,None]*erho
    et[...,2] = np.cos(theta)
    x = 3*erho+r[...,None]*er
    return x, er, et, ephi

def wall(phi, theta):
    a, ap, at = shape(phi,theta)
    x, er, et, ep = coords(phi,theta,a)
    xp=(3+a*np.cos(theta))[...,None]*ep+ap[...,None]*er
    xt=a[...,None]*et+at[...,None]*er
    normal=np.cross(xp,xt)
    jac=np.linalg.norm(normal,axis=-1)
    normal/=jac[...,None]
    assert np.min(np.sum(normal*er,axis=-1))>0
    return x,xp,xt,normal,jac

def kernel_matrix(x, y):
    a=np.empty((len(x),len(y)),dtype=complex)
    for j in range(0,len(x),BATCH):
        r=np.linalg.norm(x[j:j+BATCH,None,:]-y[None,:,:],axis=2)
        a[j:j+BATCH]=np.exp(1j*r)/(4*PI*r)
    return a

class Field:
    def __init__(self,nphi,ntheta):
        self.name=f'{nphi}x{ntheta}'
        pp,tt=grid(nphi,ntheta)
        a,_,_=shape(pp,tt)
        self.y=coords(pp,tt,.4*a)[0].reshape(-1,3)
        x=wall(pp,tt)[0].reshape(-1,3)
        mat=kernel_matrix(x,self.y)
        anorm=la.norm(mat,1)
        rhs=-np.exp(1j*(x@D))
        lu,piv=la.lu_factor(mat,overwrite_a=False,check_finite=False)
        self.c=la.lu_solve((lu,piv),rhs,check_finite=False)
        rcond,info=zgecon(lu,anorm,norm='1')
        coll=mat@self.c-rhs
        self.solve={'nphi':nphi,'ntheta':ntheta,'n_sources':len(self.c),
                    'sigma':.4,'rcond_estimate':float(rcond),'gecon_info':int(info),
                    'collocation_max':float(np.max(np.abs(coll))),
                    'coefficient_l1':float(np.sum(np.abs(self.c))),
                    'coefficient_linf':float(np.max(np.abs(self.c))),
                    'max_source_radius':float(np.max(np.linalg.norm(self.y,axis=1)))}
        np.savez_compressed(OUT/f'sources_{self.name}.npz',phi=pp,theta=tt,
                            y=self.y,c=self.c,d=D,a=a)
        log(self.name+' solve '+json.dumps(self.solve))
        del mat,lu

    def values(self,x,dirs=()):
        x=np.asarray(x).reshape(-1,3)
        dirs=[np.asarray(z).reshape(-1,3) for z in dirs]
        val=np.empty(len(x),complex)
        der=[np.empty(len(x),complex) for z in dirs]
        for j in range(0,len(x),BATCH):
            xx=x[j:j+BATCH]
            diff=xx[:,None,:]-self.y[None,:,:]
            rr=np.linalg.norm(diff,axis=2)
            ker=np.exp(1j*rr)/(4*PI*rr)
            p=np.exp(1j*(xx@D))
            val[j:j+BATCH]=p+ker@self.c
            if dirs:
                gradker=ker*(1j-1/rr)/rr
                for k,vec in enumerate(dirs):
                    vec=vec[j:j+BATCH]
                    dot=np.einsum('bji,bi->bj',diff,vec,optimize=False)
                    der[k][j:j+BATCH]=1j*(vec@D)*p+(gradker*dot)@self.c
        return val,der

    def farfield(self,omega):
        ans=np.empty(len(omega),complex)
        for j in range(0,len(omega),BATCH):
            ans[j:j+BATCH]=np.exp(-1j*(omega[j:j+BATCH]@self.y.T))@self.c
        return ans

def wall_diagnostic(f):
    pp,tt=grid(160,64,1/3,1/5)
    x,xp,xt,nn,jac=wall(pp,tt)
    v,der=f.values(x,(xp,xt,nn))
    reshape=lambda t:t.reshape(pp.shape)
    v=reshape(v);rp,rt,qn=map(reshape,der)
    weight=jac*(2*PI/160)*(2*PI/64)
    ans={'sample_count':int(v.size),'residual_max_sample':float(np.max(abs(v))),
         'residual_l2_quadrature':float(np.sqrt(np.sum(abs(v)**2*weight))),
         'residual_phi_max_sample':float(np.max(abs(rp))),
         'residual_theta_max_sample':float(np.max(abs(rt))),
         'q_min_modulus_sample':float(np.min(abs(qn))),
         'q_max_modulus_sample':float(np.max(abs(qn))),
         'q_l2_quadrature':float(np.sqrt(np.sum(abs(qn)**2*weight))),
         'surface_area_quadrature':float(np.sum(weight))}
    np.savez_compressed(OUT/f'wall_{f.name}.npz',phi=pp,theta=tt,residual=v,
                        residual_phi=rp,residual_theta=rt,q=qn,jacobian=jac)
    return ans

def band(f,nphi=64,ntheta=32,shift=0.,label='main'):
    pp,tt=grid(nphi,ntheta,shift,shift)
    a,_,_=shape(pp,tt)
    xwall=coords(pp,tt,a)[0]
    zeta=np.exp(1j*(xwall@D))
    ss=np.linspace(0,1,65)
    rr=(a[...,None]+GAP)+(TOP-a[...,None]-GAP)*ss
    pb=np.broadcast_to(pp[...,None],rr.shape)
    tb=np.broadcast_to(tt[...,None],rr.shape)
    x,er,_,_=coords(pb,tb,rr)
    v,der=f.values(x,(er,))
    v=v.reshape(rr.shape);vr=der[0].reshape(rr.shape)
    w=np.real(np.conj(zeta[...,None])*v)
    wr=np.real(np.conj(zeta[...,None])*vr)
    up=(w[...,:-1]<0)&(w[...,1:]>=0)
    down=(w[...,:-1]>0)&(w[...,1:]<=0)
    counts=np.sum(up|down,axis=-1)
    raymin=np.min(w,axis=-1);raymax=np.max(w,axis=-1)
    idx=np.unravel_index(np.argmax(raymin),raymin.shape)
    ans={'grid':[nphi,ntheta,65],'offset_cells':shift,
         'value_real_range':[float(np.min(w)),float(np.max(w))],
         'radial_real_derivative_range':[float(np.min(wr)),float(np.max(wr))],
         'positive_sampled_fibers':int(np.sum(raymin>0)),
         'negative_sampled_fibers':int(np.sum(raymax<0)),
         'fibers_without_sampled_sign_change':int(np.sum(counts==0)),
         'fibers_with_upcrossing':int(np.sum(np.any(up,axis=-1))),
         'fibers_with_downcrossing':int(np.sum(np.any(down,axis=-1))),
         'upcrossing_brackets':int(np.sum(up)),'downcrossing_brackets':int(np.sum(down)),
         'max_crossings_per_fiber':int(np.max(counts)),
         'max_positive_fiber_min':float(raymin[idx]),
         'max_positive_fiber_angles':[float(pp[idx]),float(tt[idx])],
         'lower_wall_real_range':[float(np.min(w[...,0])),float(np.max(w[...,0]))],
         'outer_wall_real_range':[float(np.min(w[...,-1])),float(np.max(w[...,-1]))]}
    np.savez_compressed(OUT/f'band_{label}_{f.name}.npz',phi=pp,theta=tt,r=rr,
                        zeta=zeta,U=v,Ur=vr,W=w,Wr=wr,counts=counts)
    if label=='main':
        ii,jj,kk=np.where(up)
        if len(ii):
            proot=pp[ii,jj];troot=tt[ii,jj]
            left=rr[ii,jj,kk].copy();right=rr[ii,jj,kk+1].copy()
            zz=zeta[ii,jj]
            for step in range(16):
                mid=(left+right)/2
                vx,_=f.values(coords(proot,troot,mid)[0])
                pos=np.real(np.conj(zz)*vx)>0
                right=np.where(pos,mid,right);left=np.where(pos,left,mid)
            mid=(left+right)/2
            xx,er,_,_=coords(proot,troot,mid)
            vx,dx=f.values(xx,(er,))
            phase=np.conj(zz)*vx;dphase=np.conj(zz)*dx[0]
            ans['partial_upcrossing_roots']={
                'count':int(len(ii)),
                'radius_range':[float(np.min(mid)),float(np.max(mid))],
                'scalar_residual_max_sample':float(np.max(abs(phase.real))),
                'remaining_imag_range':[float(np.min(phase.imag)),float(np.max(phase.imag))],
                'remaining_imag_abs_min_sample':float(np.min(abs(phase.imag))),
                'remaining_imag_abs_max_sample':float(np.max(abs(phase.imag))),
                'remaining_imag_sample_rms':float(np.sqrt(np.mean(phase.imag**2))),
                'radial_real_derivative_range':[float(np.min(dphase.real)),float(np.max(dphase.real))],
                'root_bracket_max_width':float(np.max(right-left))}
            np.savez_compressed(OUT/f'partial_roots_{f.name}.npz',iphi=ii,itheta=jj,
                                phi=proot,theta=troot,r=mid,left=left,right=right,
                                phase=phase,radial_phase_derivative=dphase)
        else:
            ans['partial_upcrossing_roots']={'count':0}
    log(f.name+' '+label+' band '+json.dumps(ans))
    return ans,v,vr

def witness(f):
    pp=np.array([PI/2,PI/2,3*PI/2,3*PI/2])
    tt=np.array([0.,PI,0.,PI])
    a,_,_=shape(pp,tt)
    rr=a[:,None]+GAP+(TOP-a[:,None]-GAP)*np.linspace(0,1,1025)
    pb=np.broadcast_to(pp[:,None],rr.shape);tb=np.broadcast_to(tt[:,None],rr.shape)
    xx,er,_,_=coords(pb,tb,rr)
    vx,dx=f.values(xx,(er,))
    vx=vx.reshape(rr.shape);dx=dx[0].reshape(rr.shape)
    zz=np.exp(1j*(coords(pp,tt,a)[0]@D))
    ww=np.conj(zz[:,None])*vx;dw=np.conj(zz[:,None])*dx
    ans=[]
    for i in range(4):
        ans.append({'phi':float(pp[i]),'theta':float(tt[i]),'r_start':float(rr[i,0]),
                    'min_W_sample':float(np.min(ww[i].real)),
                    'max_W_sample':float(np.max(ww[i].real)),
                    'min_abs_U_sample':float(np.min(abs(vx[i]))),
                    'radial_real_derivative_range':[float(np.min(dw[i].real)),float(np.max(dw[i].real))],
                    'imaginary_range':[float(np.min(ww[i].imag)),float(np.max(ww[i].imag))]})
    np.savez_compressed(OUT/f'witness_{f.name}.npz',phi=pp,theta=tt,r=rr,zeta=zz,U=vx,Ur=dx,W=ww.real)
    return ans,vx,dx

def far(f):
    mu,wt=np.polynomial.legendre.leggauss(64)
    ph=2*PI*np.arange(128)/128
    mm,pp=np.meshgrid(mu,ph,indexing='ij')
    omega=np.stack((np.sqrt(1-mm*mm)*np.cos(pp),np.sqrt(1-mm*mm)*np.sin(pp),mm),axis=-1)
    ff=f.farfield(omega.reshape(-1,3)).reshape(mm.shape)
    norm=float(np.sqrt(np.sum(abs(ff)**2*wt[:,None])*(2*PI/128)))
    eps=float(np.sum(abs(f.c))*math.exp(3.5)*3.5**49/math.factorial(49))
    fw=f.farfield(D[None,:])[0]
    ans={'FF4_l2_quadrature':norm,'FF4_max_sample':float(np.max(abs(ff))),
         'finite_source_Taylor48_uniform_tail_expression':eps,
         'finite_source_L2_quadrature_tail_expression':2*math.sqrt(4*PI)*eps,
         'forward_complex':[float(fw.real),float(fw.imag)],
         'optical_identity_defect_diagnostic':float(fw.imag-norm**2/(16*PI*PI))}
    np.savez_compressed(OUT/f'far_{f.name}.npz',omega=omega,F=ff,mu=mu,weights=wt)
    return ans,ff

def main():
    summary={'status':'NUMERICAL_DIAGNOSTIC_NOT_CERTIFICATE','k':1.,'d':D.tolist(),
             'phase_reference':'exp(i d0 dot X_a(phi,theta))','g':GAP,'b_max':TOP,
             'source_placement_fraction':.4,'models':{},
             'actual_inverse_bound_available':False,'actual_error_certified':False}
    previous=None
    for nphi,ntheta in [(64,20),(80,24)]:
        checktime();f=Field(nphi,ntheta)
        wd=wall_diagnostic(f);log(f.name+' wall '+json.dumps(wd))
        bd,v,vr=band(f)
        wi,wv,wr=witness(f);log(f.name+' witnesses '+json.dumps(wi))
        fd,ff=far(f);log(f.name+' far '+json.dumps(fd))
        model={'solve':f.solve,'wall':wd,'band':bd,'witnesses':wi,'farfield':fd}
        summary['models'][f.name]=model
        if previous is not None:
            pv,pvr,pwv,pwr,pff=previous
            summary['two_resolution_differences']={
                'band_U_sup_sample':float(np.max(abs(v-pv))),
                'band_Ur_sup_sample':float(np.max(abs(vr-pvr))),
                'witness_U_sup_sample':float(np.max(abs(wv-pwv))),
                'witness_Ur_sup_sample':float(np.max(abs(wr-pwr))),
                'farfield_sup_sample':float(np.max(abs(ff-pff)))}
            shifted,_,_=band(f,32,16,.5,'shifted')
            model['shifted_band']=shifted
        previous=(v,vr,wv,wr,ff)
        summary['elapsed_seconds']=time.monotonic()-START
        (OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
        checktime()
    summary['complete']=True
    summary['elapsed_seconds']=time.monotonic()-START
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    log('COMPLETE '+json.dumps(summary['two_resolution_differences']))

if __name__=='__main__':
    main()
