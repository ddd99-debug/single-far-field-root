#!/usr/bin/env python3
"""All-direction operator neighborhood at the SAME verified Round-9 endpoint.

Only standard-library outward 512-bit dyadic arithmetic is used. Original raw
certificates are read as proof inputs, not rerun. This certifies explicit majorants
and a compact strong-to-weak derivative, NOT a zero or inverse of that derivative.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math
from fractions import Fraction
from pathlib import Path

V=Path(__file__).resolve().parents[1]
for entry in json.loads((V/'INPUT_FILES.json').read_text()):
    p=V/entry['path']
    if hashlib.sha256(p.read_bytes()).hexdigest()!=entry['sha256']:
        raise RuntimeError('Input hash mismatch: '+str(p))
spec=importlib.util.spec_from_file_location('locked_arithmetic',V/'inputs/interval_helpers_original.py')
ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,S=ar.I,ar.SCALE
iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True)
ub=lambda x:I(x).upper()
cm=lambda x:ub(x.r.ab()+x.i.ab())
read=lambda name:json.loads((V/'inputs'/name).read_text())

def pnorm(x,subtract_one=False):
    coeff=list(map(int,x['midpoint_integers']))
    if subtract_one: coeff[0]-=S
    return I(sum(map(abs,coeff))+int(x['global_weighted_l1_error_integer']),raw=True)

def save(name,x,out):
    out[name]=x.dump() if isinstance(x,I) else x
    if isinstance(x,I):print(name,x.approx(),flush=True)

def full_sums(t,N):
    """Exact infinite sum of (1+n+n^2)t^n, n>=N, interval-evaluated."""
    return ub(t**N*((1+N+N*N)/(1-t)+(1+2*N)*t/(1-t)**2+t*(1+t)/(1-t)**3))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();args.out.mkdir(exist_ok=False,parents=True)
    mat=read('material_refined_original.json');ep=read('true_endpoint_original.json')
    cr=read('endpoint_candidate_root_original.json');outer=read('outer_arrays_original.json')
    co=read('constants_original.json')['constants'];can=read('candidate_M256_original.json')
    a,b,q,alpha,beta=[iv(co[n]) for n in ('a','b','q','alpha','beta')]
    v=I(Fraction(1,10));uc=I('1.545345');du,dx,dy=[iv(x) for x in cr['source_du_dx_dy']]
    u=I(can['unknowns'][64])+du;cz=ub(u.ab()+v)
    H=I('9.92');s=I('1.001');rho=I('1.0033');rho_out=I('1.0003')
    dr=I('.0001');inner_dr=I('.01');delta=I('.0001');N=192
    # Endpoint is enclosed by the full unit-parameter family from the existing proof.
    base=[iv(x) for x in mat['unit_parameter_family']['family_d0_d1_d2']]
    d0,d1,d2=[ub(x+delta) for x in base]
    assert s.hi < iv(mat['s']).lo
    # Uniform ball in sum (1+n+n^2) s^n |eta_n| <= delta.
    pi=I(Fraction(355,113));lam=1/(2*a)
    zL=ub(2*d0/a+(d0/a)**2+(pi*d1/(2*a))**2)
    zD=ub(2*d0/a+(d0/a)**2+(d1/a)**2)
    assert zL.hi<I('.01').lo and zD.hi<I('.01').lo
    Dmin=a*(1-zD).sqrt();Dmax=a*(1+zD).sqrt();area=(a+d0)*Dmax
    eL=zL/(1+(1-zL).sqrt());dD=a*zD/(1+(1-zD).sqrt())
    es=(pi*d1*d1/4+(a+d0)*pi*pi*(d2+d1)/8)/(Dmin*a*a*(1-zL))+dD/(2*a*Dmin)
    eta=ub(2*ar.expi(2*a*eL)*area*(lam+es+es/(a*(1-zL).sqrt())))
    assert eta.hi<I(1).lo
    Binv=ub(2/(1-eta))
    Rb=a+d0;Rp=(d1+d2)/(2*s);ms=(s+1/s)/2;rlo=b-dr;tH=H*Rb/(rlo*s)
    assert tH.hi<I(1).lo
    aa=[I(Fraction(math.comb(2*n,n),4**n)) for n in range(N)]
    positive=[];rot=[];cheb=[];terms=[]
    for n in range(N):
        val=sum((aa[j]*aa[n-j]*(s**(2*(n-2*j)) if n>=2*j else (1/s)**(2*(2*j-n))) for j in range(n+1)),I(0))
        positive.append(val);rot.append(ub(s**n*((2*n+1)/val).sqrt()))
        c=I(0)
        for j in range(n//2+1):
            num=math.comb(2*j,j)*math.comb(2*(n-j),n-j)*(2 if n-2*j else 1)
            c+=I(Fraction(num,4**n))*(1/H)**(2*j)
        cheb.append(ub(c))
        hn=ar.expi(dr)*(cm(ar.pol(n,b))+dr*ar.expi(b+dr))
        jn=ar.expi(Rb*Rb/(2*(2*n+3)))
        ac=Rb*(n+Rb*Rb/(2*n+3))+lam*Rb*Dmax+n*ms*Rp
        bc=I(0) if n==0 else I(2*n+1)/I(2*n-1)*s*rot[n-1]*n*Rp
        terms.append(ub(hn*jn*tH**n/(rlo*(2*n+1))*(rot[n]*ac+bc)*cheb[n]))
    hn=ar.expi(dr)*(ar.expi(b*b/(N+1))+dr*ar.expi(b+dr))
    jn=ar.expi(Rb*Rb/(2*(2*N+3)))
    br=Rb/2+Rb**3/((2*N+1)*(2*N+3))+lam*Rb*Dmax/(2*N+1)+ms*Rp/2+s*Rp*N/(2*N-1)
    tail=ub(hn*jn*br/rlo*4/(1-1/(H*H)).sqrt()*tH**N/(1-tH)*(N+1+tH/(1-tH)).sqrt().sqrt())
    ME=ub(Binv*(sum(terms,I(0))+tail))
    # SAME endpoint finite representation: Uhat + A1hat + Qhat, never a refit.
    majors={k:iv(x) for k,x in mat['radial_majorants'].items()}
    Mhat=ub(majors['U']+majors['A1']+majors['Vsecond'])
    rstar=iv(cr['entire_inner_defect_bound'])
    A1=ub(Mhat/inner_dr/(1-d0/inner_dr)**2)
    A2=ub(2*Mhat/inner_dr**2/(1-d0/inner_dr)**3)
    LE=ub(ME/delta)
    LW=ub(ME*A1+LE*rstar)
    Lrepresentation=ub(LE*rstar)
    QW=ub(ME*(A2+2*A1/delta+4*rstar/delta**2))
    # Actual outer-root factor, formed from the saved correlated P/Q radial jets.
    pjets=cr['radial_jets']['p'];qjets=cr['radial_jets']['balanced_q'];J=len(pjets)-1
    outerM={k:iv(x) for k,x in outer['majorants'].items()}
    radii={k:I(x) for k,x in outer['majorant_radii'].items()}
    fac={'current':I(1),'b_inc':du.ab(),'plane':dx.ab()+dy.ab(),'V':I(1),'Q':I(1)}
    rootball=I('1e-7');rootstar=iv(ep['endpoint_actual_root_norm']);Cstar=iv(ep['endpoint_current_complete_Dirichlet_correction'])
    p3norm=I(Fraction(5,8))*H**3+I(Fraction(3,8))*H
    # P3=(5 T3+3 T1)/8 (exact, both positive).
    Lu=ub((1+u.ab()/v)/(-alpha));Lq=ub(1/v+beta*p3norm*Lu)
    gamma=ub((-alpha)+beta*cz*p3norm)
    Hc=ub((-alpha)*v+beta*v*(uc-u).ab()*p3norm)
    def d_tail(rr):
        return ub(sum((fac[k]*outerM[k]/radii[k]*(rr/radii[k])**J*((J+1)-J*rr/radii[k])/(1-rr/radii[k])**2 for k in fac),I(0)))
    pdiff=ub(pnorm(pjets[1],True)+sum((j*pnorm(pjets[j])*rootball**(j-1) for j in range(2,J+1)),I(0))+Lu*d_tail(rootball))
    qder=ub(sum((j*pnorm(qjets[j])*rootball**(j-1) for j in range(1,J+1)),I(0))+Lq*d_tail(rootball))
    Cder=ub(Cstar/dr/(1-rootball/dr)**2)
    nu=ub(pdiff+Lu*Cder);assert nu.hi<I('.01').lo
    Ur=ub(gamma*(1+pdiff)+cz*qder+Cder)
    Fstar=iv(read('round09_ACCEPTANCE_original.json')['new_complete_complex_outer_trace_norm_upper'])
    assert Fstar.hi<I('1.6866e-7').lo
    UB=ub(Fstar+Ur*(rootball+rootstar))
    composition=ub(1/(1-rootstar/dr))
    Lg=ub(Hc/((-alpha)*v)/(1-nu)*Ur*composition*LW)
    # Entire complexified product ball: all geometry directions and all original sources.
    epsG=I('1e-17');epsU=I('1e-21');epsZ=I('1e-33')
    theta=epsG/delta
    shape_delta=ub(ME*(A1*epsG+rstar*theta/(1-theta)))
    Binner=ub(majors['B']/(1-d0/inner_dr));Pinner=ub(majors['P']/(1-d0/inner_dr))
    Bfield=ub(outerM['b_inc']+ME*Binner)
    Pfield=ub(outerM['plane']+ME*Pinner)
    Dfield=ub(shape_delta+epsU*Bfield+2*epsZ*Pfield)
    Dc=ub(Dfield/(1-rootball/dr));Dcr=ub(Dfield/dr/(1-rootball/dr)**2)
    # Extra factor 2 safely covers simultaneous analytic continuations of real and imaginary parts.
    dP=ub(2*Lu*Dc+2*epsU/((-alpha)*v)*(UB+Dc))
    dPr=ub(2*Lu*Dcr+2*epsU/((-alpha)*v)*(Ur+Dcr))
    lip=ub(nu+dPr)
    atzero=ub(pnorm(pjets[0])+Lu*Cstar+dP)
    assert (atzero+lip*rootball).hi < rootball.lo
    assert lip.hi<I('.1').lo
    newroot=ub(atzero/(1-lip))
    Hcball=ub(Hc+beta*v*epsU*p3norm)
    real_phase_margin=(-alpha)*v-beta*v*((uc-u).ab()+epsU)
    real_gap=b-rootball-(a+d0)
    assert real_phase_margin.lo>0 and real_gap.lo>0 and a.lo>d0.hi
    Mg=ub(2*Hcball/v*(UB+Dc))
    # All positive normalized rows, not a finite row list; the amplitude row is separate.
    tq=rho_out/(q*H);assert tq.hi<I(1).lo
    norm_high=ub((2/(1-tq)+7)/(q*H**3))
    norm_low=ub(ar.maximum(3*q/H,5/H**2))
    norm_all=ub(ar.maximum(norm_high,norm_low))
    Lt=ub(norm_all*Lg)
    ratio=s/rho;embed=full_sums(ratio,0)
    samples={}
    for nn in [512,2048,8192,16384,32768,65536]:
        samples[str(nn)]={'unit_column_phase':ub(Lg*(1+nn+nn*nn)*ratio**nn).dump(),
                         'unit_column_all_positive_rows':ub(Lt*(1+nn+nn*nn)*ratio**nn).dump(),
                         'whole_input_tail_phase':ub(Lg*full_sums(ratio,nn)).dump(),
                         'whole_input_tail_all_positive_rows':ub(Lt*full_sums(ratio,nn)).dump()}
    res={'scope':'All directions at the SAME Round-9 endpoint; uniform current geometry map and joint analytic neighborhood; compactness in the surplus-width pair, no zero certificate',
         'arithmetic':'512-bit outward dyadic integer intervals',
         'norm_geometry':'G_s=sum (1+n+n^2) s^n |eta_n|; standard Legendre coefficients',
         'norm_strong_input':'X_rho=sup rho^n |eta_n|; rho=1.0033',
         'norm_weak_output':'max(low rows 1,2; X_1.0003 of high rows q^(-n-1) g_(n+3); amplitude row)',
         's':s.dump(),'rho':rho.dump(),'rho_out':rho_out.dump(),'H':H.dump(),
         'base_endpoint_rotated_derivative_bounds':[x.dump() for x in base],
         'ball_rotated_derivative_bounds':[x.dump() for x in [d0,d1,d2]],
         'all_mode_energy':{'N':N,'positive_Pn':[x.dump() for x in positive],
           'rotated_factors':[x.dump() for x in rot],'Chebyshev_conversion':[x.dump() for x in cheb],
           'finite_mode_contributions':[x.dump() for x in terms],'entire_tail_per_density':tail.dump()},
         'full_tail_examples':samples,
         'current_full_DF_inverse':False,'all_c_fin_zero':False,'new_physical_zero':False,
         'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    for name,x in [('propagator_geometry_radius',delta),('distance_branch_zeta',zL),('normal_branch_zeta',zD),
        ('uniform_boundary_contraction',eta),('uniform_boundary_inverse',Binv),('entire_mode_ratio',tH),
        ('uniform_current_Dirichlet_map',ME),('endpoint_finite_field_inner_majorant',Mhat),
        ('endpoint_old_full_material_defect',rstar),('inner_radial_derivative_bound',A1),('inner_radial_second_bound',A2),
        ('propagator_first_operator_derivative',LE),('full_Euler_geometry_derivative_operator',LW),
        ('omitted_material_term_operator_bound',Lrepresentation),('Euler_bilinear_geometry_Hessian',QW),
        ('endpoint_root_derivative_defect',nu),('whole_outer_radial_derivative',Ur),
        ('full_current_reduced_geometry_derivative_Gs_to_AH',Lg),('joint_geometry_radius',epsG),
        ('joint_u_radius',epsU),('joint_each_z_component_radius',epsZ),('joint_field_change_bound',Dfield),
        ('joint_root_map_lipschitz',lip),('joint_root_norm',newroot),('real_phase_sign_margin',real_phase_margin),('real_wall_gap_lower',real_gap),('joint_phase_ball_bound',Mg),
        ('positive_row_normalization_bound',norm_all),('full_current_geometry_derivative_Gs_to_positive_rows',Lt),
        ('strong_input_to_Gs_embedding',embed),('full_current_geometry_derivative_Xrho_to_positive_rows_bound',ub(Lt*embed)),
        ('joint_Taylor_remainder_prefactor',Mg)]:save(name,x,res)
    res['strict_gates']={
      'all_geometry_ball_has_full_layer_inverse':eta.hi<I(1).lo,
      'full_mode_series_converges':tH.hi<I(1).lo,
      'joint_whole_outer_root_maps_into_itself':(atzero+lip*rootball).hi<rootball.lo,
      'joint_whole_outer_root_contracts':lip.hi<I(1).lo,
      'strict_width_margins':s.hi<rho.lo and rho_out.hi<(q*H).lo,
      'real_flux_weight_and_nested_walls':real_phase_margin.lo>0 and real_gap.lo>0 and a.lo>d0.hi,
      'tail_65536_all_positive_norm_less_than_1e_35':iv(samples['65536']['whole_input_tail_all_positive_rows']).hi<I('1e-35').lo,
      'bounded_two_sided_inverse_on_this_strong_to_weak_pair':'EXCLUDED_BY_COMPACTNESS_NOT_A_NUMERICAL_GATE'}
    assert all(x is True for k,x in res['strict_gates'].items() if isinstance(x,bool))
    (args.out/'uniform_geometry_certificate.json').write_text(json.dumps(res,indent=2)+'\n')
    print('ALL_STRICT_GATES_PASSED; NO_ZERO_OR_NEWTON_CONTRACTION_CLAIM',flush=True)
if __name__=='__main__':main()
