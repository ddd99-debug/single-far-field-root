#!/usr/bin/env python3
"""Round 13: full input-lift bound at the actual endpoint and analytic alias bounds.
No matrix/physical inverse, zero, or nonlinear continuation is accepted here.
The inherited dyadic helper is imported after checking its exact SHA-256.
All arithmetic relevant to inequalities is integer-endpoint, at scale 2**512.
"""
from __future__ import annotations
import argparse,hashlib,importlib.util,json,math
from pathlib import Path
from fractions import Fraction

BASE=Path(__file__).resolve().parents[1]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=False)
    locks=json.loads((BASE/'INPUT_FILES.json').read_text())
    for rel,sha in locks.items():
        if hashlib.sha256((BASE/rel).read_bytes()).hexdigest()!=sha:
            raise ValueError('Input hash mismatch: '+rel)
    spec=importlib.util.spec_from_file_location('locked_arithmetic',BASE/'inputs/interval_helpers_original.py')
    ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
    I,S,expi=ar.I,ar.SCALE,ar.expi
    def iv(d):return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
    def up(x):return I(x).upper()
    def maxup(xs):return I(max(x.hi for x in xs),raw=True)
    def dump(x):return x.dump()
    gates=[]
    def lt(name,x,y):
        ok=x.hi<y.lo;gates.append({'name':name,'left':dump(x),'right':dump(y),'passed':ok})
        if not ok:raise AssertionError((name,x,y))
    def le(name,x,y):
        ok=x.hi<=y.lo;gates.append({'name':name,'left':dump(x),'right':dump(y),'passed':ok})
        if not ok:raise AssertionError((name,x,y))
    old=json.loads((BASE/'inputs/same_phase_certificate_original.json').read_text())
    a=iv(old['source']['a']);A=iv(old['phase']['inner_reference_radius']);d0=iv(old['normal_correction']['d0'])
    N=128;M=192;Q=1024
    # The curve identity is exact at the actual endpoint: w=A*zeta*(1+epsilon), epsilon=(R-a)/a.
    # d0 bounds the entire actual R-a in the larger, previously certified ellipse.
    eps=up(d0/a)
    lt('actual_phase_curve_inside_inherited_radius',A+iv(old['phase']['inner_disk']),iv(old['phase']['density_radius']))
    lt('actual_relative_radius_positive_margin',eps,I('0.000023'))
    en=up((1+eps)**(N-1)+(1/(1-eps))**(N-1)-2)
    lt('entire_head_lift_defect_below_one',en,I(1))
    hinv=up(1/(1-en));graph=up(en/(1-en));shear=up(1+graph)
    actual={
        'scope':'actual operator-defined endpoint, same phase, full H2 Fourier output including all tail frequencies',
        'N':N,'A':dump(A),'a':dump(a),'inherited_entire_radius_deviation':dump(d0),
        'relative_phase_radius_error_upper':dump(eps),
        'entire_polynomial_lift_minus_embedding_H2_operator_upper':dump(en),
        'continuous_head_inverse_H2_operator_upper':dump(hinv),
        'complete_oblique_graph_tail_H2_operator_upper':dump(graph),
        'shear_and_inverse_H2_operator_upper':dump(shear),
        'shear_condition_number_upper':dump(up(shear*shear)),
        'complete_J_inverse_replaced_by_exact_oblique_split':True,
        'discarded_tail_is_zero':False,
        'D_HH_inverse_certified':False,
    }
    # Full physical amplitude row of the new Chebyshev head, not a Fourier coefficient.
    # Rational recurrence in the Legendre basis: x P_l=(l+1)/(2l+1)P_(l+1)+l/(2l+1)P_(l-1).
    def mulx(p):
        q=[Fraction(0)]*(len(p)+1)
        for l,c in enumerate(p):
            q[l+1]+=c*Fraction(l+1,2*l+1)
            if l:q[l-1]+=c*Fraction(l,2*l+1)
        return q
    ts=[[Fraction(1)],[Fraction(0),Fraction(1)]]
    for n in range(1,N-1):
        r=[2*c for c in mulx(ts[-1])]
        for j,c in enumerate(ts[-2]):r[j]-=c
        ts.append(r)
    amp=[]
    for n,p in enumerate(ts):
        c=p[36] if len(p)>36 else Fraction(0)
        amp.append(I(c) if n==0 else 2*I(c)*(1/A)**n)
    an=up(sum((x*x for x in amp),I(0)).sqrt())
    amplitude={
        'scope':'physical standard Legendre coefficient 36 on p0=1, pn=2 A^-n Tn, n>=1',
        'coefficients':[dump(x) for x in amp],
        'unlifted_head_row_l2_norm_upper':dump(an),
        'exact_oblique_lift_row_l2_norm_upper':dump(up(an*hinv)),
        'nonzero_positions':[j for j,x in enumerate(amp) if x.lo>0 or x.hi<0],
        'not_phase_Fourier_coefficient_36':True,
    }
    # Aliasing is proved at the finite *generator centre*. Its polynomial extends beyond
    # the domain certified for the actual infinite endpoint. This distinction is explicit.
    nums=(BASE/'inputs/generator_input.txt').read_text().split()
    if len(nums)!=519:raise ValueError('Expected seven scalars and 512 finite radius coefficients')
    kap=[I(x) for x in nums[7:]]
    uc=I(nums[4]);zr=I(nums[5]);zi=I(nums[6]);v=I('0.1')
    # Use the original physical a and A. Generator rounding of a is not identified with it.
    centre_a_gap=up((a-I(nums[0])).ab())
    Rann=I('1.1');eball=I('0.001');sig=I('1.1015')
    lt('annulus_w_upper',A*Rann*(1+eball),sig)
    lt('annulus_reciprocal_w_upper',Rann/(A*(1-eball)),sig)
    powers=[I(1)]
    for n in range(1,len(kap)):powers.append(powers[-1]*sig)
    ds=[up(sum((absn*(powers[n])*I(n**j) for n,absn in enumerate([x.ab() for x in kap])),I(0))) for j in range(3)]
    image=up(ds[0]/a);lip=up(ds[1]/(a*(1-eball)))
    lt('analytic_annulus_full_polynomial_phase_selfmap',image,eball)
    lt('analytic_annulus_full_polynomial_phase_contraction',lip,I(1))
    # An independent inner unit-circle certificate for the mathematical 12-step iteration.
    ec=I('0.00004');sc=I('1.00035')
    lt('circle_w_upper',A*(1+ec),sc)
    lt('circle_reciprocal_w_upper',1/(A*(1-ec)),sc)
    pc=[I(1)]
    for n in range(1,len(kap)):pc.append(pc[-1]*sc)
    cd0=up(sum((x.ab()*pc[n] for n,x in enumerate(kap)),I(0)))
    cd1=up(sum((n*x.ab()*pc[n] for n,x in enumerate(kap)),I(0)))
    cl=up(cd1/(a*(1-ec)))
    lt('unit_circle_phase_selfmap',cd0/a,ec);lt('unit_circle_phase_contraction',cl,I(1))
    iter12=up(A*ec*cl**12)
    # For every analytic scalar f on Rann^-1<=|zeta|<=Rann:
    # |DFT_Q(f)_l - Fourier_l(f)| <= Mf*(Rann^l+Rann^-l)*Rann^-Q/(1-Rann^-Q).
    invR=1/Rann;qalias=invR**Q
    factors=[up((Rann**l+invR**l)*qalias/(1-qalias)) for l in range(M)]
    # Legendre and Chebyshev coordinate traces, all N columns.
    legmaj=[up((I(n)+I('0.5')).sqrt()*(sig/A)**n) for n in range(N)]
    chebmaj=[I(1)]+[up((Rann*(1+eball))**n+(Rann/(A*A*(1-eball)))**n) for n in range(1,N)]
    def alias_record(maj,rows):
        fs=factors[:rows]
        return {
            'rows':rows,'columns':len(maj),
            'entire_annulus_column_majorants':[dump(x) for x in maj],
            'max_entry_alias_upper':dump(up(maxup(fs)*maxup(maj))),
            'row_sum_alias_operator_upper':dump(up(maxup(fs)*sum(maj,I(0)))),
            'Frobenius_alias_operator_upper':dump(up((sum((x*x for x in fs),I(0))*sum((x*x for x in maj),I(0))).sqrt())),
        }
    # Exact positive Laurent coefficients of P_n(x(w)). No large-n asymptotic is used.
    aj=[I(1)]
    for n in range(1,M):aj.append(up(aj[-1]*Fraction(2*n-1,2*n)))
    Rmin=a*(1-eball);Rmax=a*(1+eball)
    rr=1/(A*A*(1-eball)*(1-eball));rrpow=[I(1)]
    for n in range(1,M):rrpow.append(rrpow[-1]*rr)
    rp=[Rann**j for j in range(M)]
    expo=up(expi(a*(1+2*eball)))
    modes=[];mdr=[];mdmu=[]
    for n in range(M):
        la=up(sum((aj[j]*aj[n-j]*rrpow[j]*rp[abs(n-2*j)] for j in range(n+1)),I(0)))
        mn=up((I(n)+I('0.5')).sqrt()*expo/(1-eball)*la)
        modes.append(mn)
        derivS=I(1) if n==0 else Rmax/I(2*n-1)
        mdr.append(up(mn*((n+1)/Rmin+derivS)))
        # P'_n = sum_(k=n-1,n-3,...) (2k+1) P_k, hence coefficient sum n(n+1)/2.
        if n==0:mdmu.append(I(0))
        else:mdmu.append(up((I(n)+I('0.5')).sqrt()*expo/(1-eball)*I(Fraction(n*(n+1),2))/sig*(sig/(A*(1-eball)))**n))
    def readcomplex(path):
        ss=path.read_text().split();m,n=map(int,ss[:2]);dd=ss[2:]
        if len(dd)!=2*m*n:raise ValueError('Matrix length '+str(path))
        return [[(I(dd[2*(i*n+j)]),I(dd[2*(i*n+j)+1])) for j in range(n)] for i in range(m)]
    source=readcomplex(BASE/'inputs/head128_source_outgoing.txt')
    geom=readcomplex(BASE/'inputs/head128_geometry_outgoing.txt')
    if len(source)!=M or len(source[0])!=3 or len(geom)!=M or len(geom[0])!=N:raise ValueError('Matrices')
    def cab(c):return up((c[0]*c[0]+c[1]*c[1]).sqrt())
    def cadd(c,d):return c[0]+d[0],c[1]+d[1]
    def cmul(c,d):return c[0]*d[0]-c[1]*d[1],c[0]*d[1]+c[1]*d[0]
    totals=[cadd(cadd(row[0],cmul((uc,v),row[1])),cmul((zr,zi),row[2])) for row in source]
    norms=[cab(c) for c in totals];cn=up((uc*uc+v*v).sqrt());zn=up((zr*zr+zi*zi).sqrt())
    delta=up(a*eball)
    aux_m1=[];aux_m0=[]
    for l in [0,3]:
        den=1-2*delta/Rmin-delta*delta*(1+I(l*(l+1))/(Rmin*Rmin))
        lt('auxiliary_ODE_bound_denominator_l'+str(l),I(0),den)
        m1=up((1/(a*a))/den);aux_m1.append(m1);aux_m0.append(up(delta*m1))
    mumax=up((sig+1/sig)/2);p3=up(sig**3);p3d=up(I('7.5')*mumax*mumax+I('1.5'))
    plane=up(expi(Rmax*mumax))
    # Entire residuals of the saved finite source fields. The coefficients are exact rational inputs.
    srcmaj=[up(aux_m0[0]+sum((cab(source[n][0])*modes[n] for n in range(M)),I(0))),
            up(aux_m0[1]*p3+sum((cab(source[n][1])*modes[n] for n in range(M)),I(0))),
            up(plane+sum((cab(source[n][2])*modes[n] for n in range(M)),I(0)))]
    totalmaj=up(aux_m0[0]+cn*aux_m0[1]*p3+zn*plane+sum((norms[n]*modes[n] for n in range(M)),I(0)))
    totaldr=up(aux_m1[0]+cn*aux_m1[1]*p3+zn*mumax*plane+sum((norms[n]*mdr[n] for n in range(M)),I(0)))
    totaldm=up(cn*aux_m0[1]*p3d+zn*Rmax*plane+sum((norms[n]*mdmu[n] for n in range(M)),I(0)))
    Rprime=up(sum((I(Fraction(n*(n+1),2))*kap[n].ab()*powers[n]/sig for n in range(1,len(kap))),I(0)))
    # Since S R'/R = d_w R * w/R, its bound is ds[1]/Rmin, the same contraction estimate.
    chi=up(sig/(Rmin*(1-lip)))
    rprime=up(totaldr*Rprime+totaldm)
    movingload=up(totaldr+chi*rprime)
    geommaj=[up(sum((cab(geom[n][j])*modes[n] for n in range(M)),I(0))+movingload*legmaj[j]) for j in range(N)]
    alias={
        'scope':'only analytic-continuation / exact-node trapezoid error at the polynomial generator centre; not floating evaluation, not endpoint transfer, not omitted outgoing modes',
        'N':N,'M':M,'Q':Q,'zeta_annulus_radius':dump(Rann),'phase_relative_ball_radius':dump(eball),
        'w_and_reciprocal_w_majorant':dump(sig),'original_a_vs_generator_literal_gap':dump(centre_a_gap),
        'centre_is_actual_operator_endpoint':False,
        'geometry_annulus_d0_d1_d2':[dump(x) for x in ds],
        'phase_fixed_point_image_upper':dump(image),'phase_fixed_point_lipschitz_upper':dump(lip),
        'unit_circle_phase_lipschitz_upper':dump(cl),
        'mathematical_12_fixed_point_iterations_w_error_upper':dump(iter12),
        'rounding_of_saved_12_iterations_covered':False,
        'all_nonnegative_rows_alias_factors':[dump(x) for x in factors],
        'legendre_input_map':alias_record(legmaj,N),
        'chebyshev_input_map':alias_record(chebmaj,N),
        'finite_outgoing_trace_matrix':alias_record(modes,M),
        'all_three_finite_source_inner_residuals':alias_record(srcmaj,M),
        'combined_original_finite_field_inner_residual':alias_record([totalmaj],M),
        'all_retained_geometry_inner_equation_residuals':alias_record(geommaj,M),
        'moving_inner_transport_included':True,
        'inner_radial_field_bound':dump(totaldr),'inner_angular_field_bound':dump(totaldm),
        'chi_bound':dump(chi),'whole_inner_residual_derivative_bound':dump(rprime),
        'complete_material_inner_load_factor_bound':dump(movingload),
        'outer_contour_quadrature_certified':False,
        'continuous_finite_PDE_Jacobian_inverse_certified':False,
    }
    cert={'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':13,
          'version':'v026_goal20_oblique_head_reduction','arithmetic':'outward integer dyadic intervals; scale 2^512',
          'input_sha256':locks,'actual_endpoint_oblique_split':actual,'physical_amplitude':amplitude,
          'centre_inner_aliasing':alias,'strict_gates':gates,
          'physical_Schur_complement_certified_invertible':False,
          'current_full_DF_inverse_certified':False,'new_F_zero':False,'all_c_fin_zero':False,
          'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    (args.out/'oblique_head_certificate.json').write_text(json.dumps(cert,indent=2,ensure_ascii=False)+'\n')
    print('ACTUAL_ENDPOINT eps',eps.approx(),'LIFT_DEFECT',en.approx(),'GRAPH_TAIL',graph.approx(),'HEAD_INVERSE',hinv.approx())
    print('ANNULUS phase image',image.approx(),'lip',lip.approx(),'12_ITERATION_ONLY',iter12.approx())
    for key in ['legendre_input_map','chebyshev_input_map','finite_outgoing_trace_matrix','all_three_finite_source_inner_residuals','combined_original_finite_field_inner_residual','all_retained_geometry_inner_equation_residuals']:
        d=alias[key];print('INNER_ALIAS',key,'ENTRY',d['max_entry_alias_upper']['decimal_preview'],'ROW_SUM',d['row_sum_alias_operator_upper']['decimal_preview'])
    print('GATES',len(gates),'ALL_PASS','NO_PHYSICAL_ZERO_CERTIFIED')

if __name__=='__main__':main()
