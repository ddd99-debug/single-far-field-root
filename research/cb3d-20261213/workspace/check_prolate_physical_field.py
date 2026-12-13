"""Independent outgoing ring-source collocation checks for the separated physical field."""
from pathlib import Path
import json
import numpy as np
from physical_prolate_plane_sheet_search import ROOT, columns
from scipy.special import spherical_jn, spherical_yn
from numpy.polynomial.legendre import legvander


def positions(c, a, mu):
    return np.sqrt(a*a-c*c)*np.sqrt(1-mu**2), a*mu


def rings(rho, height, source_rho, source_height):
    angles = (np.arange(224)+.5)*2*np.pi/224
    cos_angles = np.cos(angles)
    result = []
    for x, z in zip(rho, height):
        r = np.sqrt((x-source_rho[:,None])**2 + (z-source_height[:,None])**2
                    + 2*x*source_rho[:,None]*(1-cos_angles[None,:]))
        result.append(np.mean(np.exp(1j*r)/r,axis=1))
    return np.array(result)


def main():
    records = []
    for c,a in [(.01,4.),(2.,4.),(7.,9.),(9.,12.),(15.,21.)]:
        mu = np.cos(np.linspace(.03,np.pi-.03,103))
        mid, end = a+.8, a+2.4
        data, flux, wr = columns(c,a,(a+c)/2,end,66,24,mu,19,1e-12)
        grid, field, _, _ = data[1]
        targets = [0,6,18]
        record={"c":c,"a":a,"flux":flux,"wronskian":wr,"fits":[]}
        for depth, nodes in [(.78,52),(.84,78)]:
            source_mu = np.cos(np.pi*(np.arange(nodes)+.5)/nodes)
            sr, sz = positions(c,a,source_mu)
            sr *= depth
            sz *= depth
            solve_mu=np.cos(np.pi*(np.arange(2*nodes)+.5)/(2*nodes))
            br,bz=positions(c,a,solve_mu)
            lhs=rings(br,bz,sr,sz)
            coeff, _, rank, _=np.linalg.lstsq(lhs,-np.exp(1j*bz),rcond=1e-13)
            errors=[]
            for ix in targets:
                tr,tz=positions(c,grid[ix],mu)
                val=np.exp(1j*tz) + rings(tr,tz,sr,sz) @ coeff
                errors.append(float(np.max(abs(val-(grid[ix]-a)*field[ix]))))
            record["fits"].append(dict(source_scale=depth,nodes=nodes,rank=int(rank),wall_max=errors[0],
                                       off_wall_max=errors[1:],source_coefficient_norm=float(np.linalg.norm(coeff))))
        if c==.01:
            l=np.arange(45)
            for ix in [6]:
                rr,zz=positions(c,grid[ix],mu)
                r=np.sqrt(rr*rr+zz*zz); angles=zz/r
                h=spherical_jn(l,a)+1j*spherical_yn(l,a)
                weight=-(2*l+1)*(1j)**(l%4)*spherical_jn(l,a)/h
                farh=spherical_jn(l[None,:],r[:,None])+1j*spherical_yn(l[None,:],r[:,None])
                sphere=np.exp(1j*zz) + (legvander(angles,len(l)-1)*farh)@weight
                record["near_sphere_reference_max"]=float(np.max(abs(sphere-(grid[ix]-a)*field[ix])))
        records.append(record)
        print(c,a,record["fits"],flush=True)
    file=ROOT/"actual-prolate-20261203"/"independent-collocation.json"
    file.write_text(json.dumps(records,indent=2)+"\n",encoding="utf-8")


if __name__=="__main__":
    main()

