"""Real quadrature sheets of the analytically continued physical plane on a sphere."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "local-computational-libraries"))
import contourpy
import numpy as np
from flint import arb, arb_mat, ctx


def legendre_matrix(mu, degree):
    nodes = list(map(arb, mu))
    rows = [[arb(1) for _ in nodes], nodes]
    for order in range(1, degree):
        rows.append([((2*order+1)*x*p-order*q)/(order+1)
                     for x, p, q in zip(nodes, rows[-1], rows[-2])])
    return arb_mat(rows)


def series_coefficients(radius, count):
    a = arb(radius)
    sin_a, cos_a = a.sin_cos()
    y0, y1 = -cos_a/a, -cos_a/(a*a)-sin_a/a
    scale = (arb.pi()/(2*a)).sqrt()
    result = []
    derivative = []
    for order in range(count):
        j = scale * a.bessel_j(arb(order) + arb(1)/2)
        inv = 1/(j*j+y0*y0)
        qr = -(2*order+1)*j*j*inv
        qi = (2*order+1)*j*y0*inv
        dr = (2*order+1)*y0*inv/(a*a)
        di = (2*order+1)*j*inv/(a*a)
        turn = order % 4
        result.append([(qr,qi),(-qi,qr),(-qr,-qi),(qi,-qr)][turn])
        derivative.append([(dr,di),(-di,dr),(-dr,-di),(di,-dr)][turn])
        y0, y1 = y1, (2*order+3)*y1/a - y0
    return result, derivative


def radial_matrices(radii, coeff, derivative):
    re, im = [], []
    for radius in radii[:-1]:
        r = arb(float(radius))
        s, c = r.sin_cos()
        x0, x1 = s/r, s/(r*r)-c/r
        y0, y1 = -c/r, -c/(r*r)-s/r
        rr, ii = [], []
        for order, (cr, ci) in enumerate(coeff):
            rr.append(cr*x0-ci*y0)
            ii.append(cr*y0+ci*x0)
            x0, x1 = x1, (2*order+3)*x1/r-x0
            y0, y1 = y1, (2*order+3)*y1/r-y0
        re.append(rr)
        im.append(ii)
    re.append([z[0] for z in derivative])
    im.append([z[1] for z in derivative])
    return arb_mat(re), arb_mat(im)


def convert(matrix):
    arr = np.array([[float(matrix[i,j].mid()) for j in range(matrix.ncols())]
                    for i in range(matrix.nrows())])
    maxrad = max(float(matrix[i,j].rad())/(1+abs(arr[i,j]))
                 for i in range(matrix.nrows()) for j in range(matrix.ncols()))
    return arr, maxrad


def topology(wave, mu, radius, phases, a):
    hits, close = [], []
    for phase in phases:
        field = np.ascontiguousarray(wave.real*np.cos(phase)+wave.imag*np.sin(phase))
        # Rowwise positive scaling for interpolation within deeply evanescent fields.
        size = np.max(abs(field), axis=1)
        field = field / np.maximum(size, 1e-100)[:,None]
        level = contourpy.contour_generator(x=mu, y=radius, z=field, name="serial")
        lines = level.lines(0)
        best = 0.
        for line in lines:
            if len(line) < 3:
                continue
            if min(line[0,1],line[-1,1]) <= radius[0]+1e-9:
                continue
            if max(line[0,1],line[-1,1]) >= a-1e-9:
                continue
            left, right = min(line[0,0],line[-1,0]), max(line[0,0],line[-1,0])
            if left < -1+1e-8 and right > 1-1e-8:
                hits.append(dict(phase=float(phase),end_radii=line[[0,-1],1].tolist(),
                                 radial_range=[float(min(line[:,1])),float(max(line[:,1]))],
                                 length=int(len(line))))
            if left < -1+1e-8 or right > 1-1e-8:
                best = max(best, float(np.ptp(line[:,0])))
        close.append((best,float(phase)))
    return hits, sorted(close,reverse=True)[:5]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--a",type=float,required=True)
    p.add_argument("--qmax",type=float,default=75.)
    p.add_argument("--angles",type=int,default=129)
    p.add_argument("--phases",type=int,default=83)
    p.add_argument("--precision",type=int,default=224)
    p.add_argument("--step",type=float,default=0.5)
    p.add_argument("--output",type=Path,required=True)
    args = p.parse_args()
    a = args.a
    ctx.prec=args.precision
    count=int(np.ceil(1.8*args.qmax+a+36))
    mu=-np.cos(np.linspace(0,np.pi,args.angles))
    radius=np.unique(np.r_[np.linspace(a*a/args.qmax,a,
                                       int(np.ceil((a-a*a/args.qmax)/0.13))+1),
                            a*a/np.linspace(a,args.qmax,
                                           int(np.ceil((args.qmax-a)/args.step))+1)])
    radius = np.r_[radius[radius < a-1e-10],a]
    start=time.time()
    legs=legendre_matrix(mu,count-1)
    coeff,derivative=series_coefficients(a,count)
    cr,ci=radial_matrices(radius,coeff,derivative)
    re,e0=convert(cr*legs)
    im,e1=convert(ci*legs)
    wave=re+1j*im
    phase_matrix=radius[:-1,None]*mu[None,:]
    wave[:-1]=(wave[:-1]+np.exp(1j*phase_matrix))/(a-radius[:-1,None])
    hits,close=topology(wave,mu,radius,np.pi*np.arange(args.phases)/args.phases,a)
    result=dict(a=a,k=1,plane="exp(i z)",qmax=args.qmax,degree=count-1,phase_count=args.phases,
                mu_nodes=len(mu),r_nodes=len(radius),r_min=float(radius[0]),precision=ctx.prec,
                relative_ball_radii_final_series=[e0,e1], pole_to_pole_components=hits,
                widest_nonterminal_contours=close,elapsed=time.time()-start,
                scope="Contour discovery on finite grids. Ball radii cover truncated scattered sums before conversion, no tail or continuum verification.")
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print(json.dumps(dict(a=a,hits=len(hits),best=close[0],radii=[e0,e1],seconds=result["elapsed"])),flush=True)


if __name__ == "__main__":
    main()

