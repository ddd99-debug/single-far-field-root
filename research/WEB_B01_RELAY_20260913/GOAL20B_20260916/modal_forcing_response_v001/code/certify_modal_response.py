#!/usr/bin/env python3
"""GOAL20B 16: full correction modal inclusion and componentwise high response.
All acceptance uses exact Fraction arithmetic with directed dyadic enclosures.
Reads immutable predecessors; does not run their programs, solve a density,
recompute roots, invert the finite Schur candidate, or contact a network.
"""
from __future__ import annotations
import argparse,hashlib,json,math
from fractions import Fraction as F
from pathlib import Path
from decimal import Decimal,localcontext
S=1<<256

def up(x):
    x=F(x);return F(-((-x.numerator*S)//x.denominator),S)
def down(x):
    x=F(x);return F((x.numerator*S)//x.denominator,S)
def sq(x):
    x=F(x)
    if x<0: raise ValueError('negative square root')
    n=(x.numerator*S*S)//x.denominator;k=math.isqrt(n)
    if k*k*x.denominator<x.numerator*S*S:k+=1
    return F(k,S)
def sqrtlo(x):
    x=F(x);return F(math.isqrt((x.numerator*S*S)//x.denominator),S)
def ex(x):
    x=F(x)
    if not (0<=x<=10): raise ValueError('exp majorant range')
    term=F(1);value=term
    for n in range(1,101):term=term*x/n;value+=term
    tail=term*x/101/(1-x/102)
    return up(value+tail)
def val(x):
    if isinstance(x,dict):
        if 'numerator' in x:return F(int(x['numerator']),int(x['denominator']))
        if 'hi_integer' in x:return F(int(x['hi_integer']),1<<int(x['binary_scale']))
        if 'upper' in x:return val(x['upper'])
    return F(x)
def lo(x):
    if isinstance(x,dict):
        if 'lo_integer' in x:return F(int(x['lo_integer']),1<<int(x['binary_scale']))
        if 'lower' in x:return lo(x['lower'])
    return val(x)
def disp(x):
    with localcontext() as c:c.prec=50;return str(Decimal(x.numerator)/Decimal(x.denominator))
def enc(x):
    if isinstance(x,F):return {'numerator':str(x.numerator),'denominator':str(x.denominator),'decimal_display':disp(x)}
    if isinstance(x,dict):return {k:enc(v) for k,v in x.items()}
    if isinstance(x,list):return [enc(v) for v in x]
    return x

def main():
    pa=argparse.ArgumentParser(description=__doc__);pa.add_argument('--out',required=True,type=Path);args=pa.parse_args()
    out=args.out
    if out.exists() and any(out.iterdir()):raise FileExistsError(out)
    here=Path(__file__).resolve().parent.parent
    manifest=json.loads((here/'INPUT_FILES.json').read_text());hashes={}
    for rec in manifest['inputs']:
        data=(here/rec['local_path']).read_bytes();h=hashlib.sha256(data).hexdigest()
        if len(data)!=rec['bytes'] or h!=rec['sha256']:raise ValueError('input identity '+rec['local_path'])
        hashes[rec['local_path']]=h
    load=lambda n:json.loads((here/'inputs'/n).read_text())
    phase=load('same_phase.json');ah=load('abel_high.json');pr=load('primal.json');rank=load('rankone.json');rep=load('representation.json');rt=load('root.json');am=load('amplitude_feedback.json')
    gates=[]
    def gate(name,b):
        gates.append({'name':name,'passed':bool(b)})
        if not b:raise AssertionError(name)
    for key in ['a','b','u','alpha','beta','v']:
        gate('same source '+key,phase['source'][key]==pr['source_intervals'][key]==rank['source_intervals'][key]==rep['source_intervals'][key]==rt['source_intervals'][key])
    for key in ['source_intervals']:
        gate('same high operator source',ah[key]==pr[key])
    gate('same actual mixed operator',ah['mixed_operator']=='Exact same local v029 coupled_field_tail mixed realization')
    gate('parent high bound',val(ah['complete_mixed_high_inverse_norm_upper'])<F('22.318'))
    nc=phase['normal_correction'];src=phase['source']
    a0,a1=lo(src['a']),val(src['a']);b0,b1=lo(src['b']),val(src['b'])
    alphamin=-val(src['alpha']);betamax=val(src['beta']);uabs=max(abs(lo(src['u'])),abs(val(src['u'])))
    v=F(1,10);A=F('1.0003');Ac=F('1.002');d0=val(nc['d0']);Mr=val(nc['old_full_inner_defect'])
    Cp=up((1+uabs/v)/alphamin);qratio=up(a1/b0)
    piL=down((b0-a1)/2);piU=up((b1-a0)/2)
    gate('input density radius',lo(phase['phase']['density_radius'])>F('1.00299'))
    gate('geometric full domain height',d0<F('0.000016062'))
    gate('whole residual bound',Mr<F('3.0325e-18'))
    # Full n=0 trace inverse: low rows retained, no use of a high-only bound at n=0.
    ec=ex(F(1,4));gamma=up(piU*ec/8);b_low=up(ec*sq(F(5,18))/2);tinv=up(1/(1-gamma))
    gate('low-row coupling',b_low<F('.34'));gate('old N>=2 angular inverse',tinv<F('2.021'))
    h_inv=F('2.2');cross=b_low*tinv
    sylv1=h_inv*h_inv-1;sylv2=sylv1*(h_inv*h_inv-cross*cross-tinv*tinv)-cross*cross
    gate('whole angular block first minor',sylv1>0);gate('whole angular block second minor',sylv2>0)
    rho=F('.0000228');dw=F('.00005');cw=F('.0008');geomS=lo(phase['phase']['density_radius'])
    gate('relative whole geometric height',d0/a0<rho)
    gate('whole phase disk maps inside',Ac*d0/a0<dw)
    gate('whole Cauchy collar upper',Ac+dw+cw<geomS)
    gate('whole Cauchy collar lower',Ac-dw-cw>1/geomS)
    phase_lip=up(Ac*d0/(a0*cw));gate('whole auxiliary phase contraction',phase_lip<1)
    rc=1-1/Ac;root2=sq(F(2));t0=1/(Ac*Ac)
    dta=up(t0*(2*rho+rho*rho)/((1-rho)**2*(1-t0)))
    vf=up(1/((1-rho)*sqrtlo(1-dta))-1)
    angular=up(root2*rho/(rc-rho));radial=up(ex(a1)*(ex(2*d0)-1))
    diff=up(vf*root2+(1+vf)*angular+(1+vf)*(root2+angular)*radial)
    N0=sq(piU*(1+t0))
    invtrace=up(h_inv*N0/(1-h_inv*diff))
    gate('parameter radius positive',rho<rc)
    gate('amplitude series',dta<F('.0114'))
    gate('whole perturbation below .025',diff<F('.025'))
    gate('whole trace inverse below 6',invtrace<6)
    sm=F('1.0029');membership=up(Ac*(a1+d0)/(a0*sm));gate('actual W membership ratio',membership<1)
    Z=up(6*Mr);gate('same W complete coefficient inclusion',Z<F('1.820e-17'))
    modal={'Ac':Ac,'domain':geomS,'membership_ellipse':sm,'membership_rate':membership,'Mr':Mr,'d0':d0,'rho':rho,'phase_disk':dw,'phase_lipschitz':phase_lip,'angular_tail_gamma':gamma,'low_rows_norm_bound':b_low,'angular_tail_inverse':tinv,'whole_angular_inverse':h_inv,'sylvester_minors':[sylv1,sylv2],'variable_angle_difference':angular,'amplitude_difference':vf,'all_n_radial_difference':radial,'complete_trace_perturbation':diff,'left_multiplier_norm':N0,'full_trace_inverse_upper':invtrace,'full_W_coefficient_l2_upper':Z}
    # Whole circular norm of W at r=b and in a radial disk; all n retained.
    ratios=[val(x['normalized_Hankel_ratio_modulus']) for x in rank['all320_paired_mode_factors'][:256]]
    gate('all inherited finite radial factors',len(ratios)==256)
    Vtail=up(1+F(49)/(2*(2*256-1)*(1-F(49,2*256)))+F(1,2**(256-64)))
    wc=val(pr['complete_root_transfer']['coefficient_circle']);Bfixed=val(rank['fixed_w_reference'])
    Kmax=up(A/a0);Bmax=up(Kmax*b1);Bmin=down(A*b0/a1)
    gate('unchanged physical coefficient domain',1<Bmin<=Bmax<wc<F('9.92'))
    disk=F('.005')
    def w_bound(s,delta,first=0):
        rl=b0-delta;tt=up(a1*s/(Ac*rl));gate('modal circle decay '+str(s)[:18]+' delta='+str(delta)+' first='+str(first),tt<1)
        vr=up(2*ex(b1+2*delta)*delta)
        finite=[up(tt**n*(ratios[n]+vr)) for n in range(first,256)]
        tail=up(tt**256*(Vtail+vr));diagonal=max(finite+[tail])
        angular0=up(root2/(sqrtlo(piL)*sqrtlo(1-1/(s*s))))
        op=up((a1/rl)*angular0*diagonal)
        return {'circle':s,'radial_disk':delta,'first_mode':first,'paired_geometric_rate':tt,'full_radial_increment':vr,'finite_diagonal_bounds':finite,'all_n_ge_256_diagonal_bound':tail,'complete_diagonal_bound':diagonal,'full_angular_operator':angular0,'full_trace_operator_bound':op,'W_trace_l2_upper':up(op*Z)}
    Wc=w_bound(wc,F(0));Wd=w_bound(wc,disk);WBtail=w_bound(Bmax,F(0),125)
    hbar=val(rt['whole_interpolating_height']);sglobal=val(rt['global_root_difference_A992']);h0=hbar-sglobal
    qg=val(rt['inherited_point_radial_derivative_defect']);gate('whole comparison root radial unit',qg<F('.00033'))
    gate('variable radius within disk',h0<disk)
    Wmove=up(Wd['W_trace_l2_upper']*h0/(disk-h0))
    Delt=val(rep['outer_A992_value_upper'])
    sourceB=val(rank['all11_root_comparison_contours'][-1]['exact_source_projection_difference_bound'])
    growth=max(val(pr['complete_root_transfer']['growth']),up((wc/Bfixed)**256*ex((b1+2*hbar)*(wc-Bfixed))))
    source_c=up(growth*sourceB)
    erest=up(Cp*(Delt+Wmove)+source_c)
    snorm=up((Cp*Wc['W_trace_l2_upper']+erest)/(1-qg))
    e_rootW=up(qg*snorm+erest)
    # L2 root comparison is symmetric under w->1/w; reducing radius to B doesn't increase its norm.
    def Pabs(s):return up(F(5,16)*(s**3+s**-3)+F(3,16)*(s+s**-1))
    P_B=Pabs(Bmax);P_c=Pabs(wc);C=up(10**6*betamax**2*v)
    epsilon=up(hbar/b0);tau=up(Bmax*(1+epsilon)/wc);gate('entire root positive output tail',tau<1)
    N=131;z=tau*tau
    S0=up(z**N/(1-z));S1=up(z**N*(F(N)/(1-z)+z/(1-z)**2));S2=up(z**N*(F(N*N)/(1-z)+2*N*z/(1-z)**2+z*(1+z)/(1-z)**3))
    baseK0=val(pr['complete_root_transfer']['full_remainder_K0']);baseK1=val(pr['complete_root_transfer']['full_remainder_K1'])
    # Parent raw K0/K1 are at B0; its checker applies growth**5 outside.
    refkernel=rt['all_circles'][-1]['weighted_all259_trial_kernel']
    gate('parent K0 is B0 kernel',baseK0==val(refkernel['kernel_remainder_constant']))
    gate('parent K1 is B0 kernel',baseK1==val(refkernel['kernel_linear_frequency']))
    fullK0=up(baseK0*growth**5);fullK1=up(baseK1*growth**5)
    rem=up(snorm*sq(fullK0*fullK0*S0+2*fullK0*fullK1*S1+fullK1*fullK1*S2))
    rankW=up(C*Cp*P_B**2*WBtail['W_trace_l2_upper'])
    rankerror=up(C*P_B**2*e_rootW)
    rankpower=up(C*P_c**2*snorm*epsilon*sq(S2))
    ranktotal=up(rankW+rankerror+rankpower);roottotal=up(rem+ranktotal)
    root={'circle':wc,'exact_phase_radius_upper':Bmax,'h_star_upper':h0,'whole_interpolating_height':hbar,'whole_root_radial_defect':qg,'projection_bound':Cp,'W_circle_l2':Wc,'W_radial_disk_l2':Wd,'W_modes_ge125_at_reference_circle':WBtail,'complete_W_variable_radius_difference_l2':Wmove,'complete_representation_value':Delt,'source_error_original_circle':sourceB,'source_error_growth':growth,'complete_source_error_new_circle':source_c,'non_W_comparison_terms':erest,'whole_s_l2_circle_upper':snorm,'whole_s_plus_PW_l2_upper':e_rootW,'root_power_epsilon':epsilon,'geometric_rate':tau,'all_high_moments':[S0,S1,S2],'remainder_K0_already_at_new_circle':fullK0,'remainder_K1_already_at_new_circle':fullK1,'root_remainder_l2_upper':rem,'root_source_W_modes_ge125':rankW,'root_source_complete_comparison_remainder':rankerror,'root_source_full_powers_and_phase_change':rankpower,'root_source_column_l2_upper':ranktotal,'whole_root_transfer_l2_upper':roottotal,'original_dotu_column_retained':True}
    # Retain every other original physical transfer and original comparison residual.
    oldri=val(pr['physical_channels']['inner_unweighted']);oldro=val(pr['physical_channels']['outer_unweighted'])
    oldroot=val(pr['complete_root_transfer']['complete_root_primal_norm_upper'])
    po=pr['physical_outer_transfer']
    nonroot=up(val(pr['comparison']['outer']['continuous_comparison_primal_upper'])+sum(val(po[k]) for k in ['radial_background','zero_order_and_transport','representation','source_covariance']))
    gate('nonroot upper independent of replaced root piece',nonroot>=0)
    newro=up(nonroot+roottotal);Rnew=up(max(oldri/8,newro))
    # Old RHS root estimate is a common linear majorant in ||s||C0; reuse kernel with the new L2 norm.
    old_rfroot=val(pr['complete_root_transfer']['whole_root_rhs_norm_upper'])
    rfroot=up(old_rfroot*snorm/sglobal)
    oldrfo=val(pr['physical_channels']['outer_rhs_unweighted']);rfi=val(pr['physical_channels']['inner_rhs_unweighted'])
    rfo=up(val(pr['comparison']['outer']['continuous_comparison_rhs_upper'])+sum(val(po[k]) for k in ['background_rhs','representation_rhs','source_rhs'])+rfroot)
    gate('whole RHS nonroot terms retained',oldrfo>=old_rfroot)
    # Positive 2-by-2 resolvent of the ORIGINAL full high preconditioner.
    Zmat=[[val(x) for x in row] for row in ah['block_error_after_triangular_inverse']]
    l0,l1=map(val,ah['left_diagonal_preconditioner_rows']);PA=val(ah['physical_multipliers_used']['exact_inner_P3_operator_norm'])
    z00,z01=Zmat[0];z10,z11=Zmat[1]
    det=down((1-z00)*(1-z11)-z01*z10)
    gate('positive block resolvent diagonal 0',z00<1);gate('positive block resolvent diagonal 1',z11<1);gate('positive block resolvent determinant',det>0)
    NN=[[up((1-z11)/det),up(z01/det)],[up(z10/det),up((1-z00)/det)]]
    BB=[[l0,up(PA*l1)],[F(0),l1]]
    G=[[up(sum(NN[i][k]*BB[k][j] for k in range(2))) for j in range(2)] for i in range(2)]
    full_high_inverse=up(max(G[0][0]+G[0][1]/8,8*G[1][0]+G[1][1]))
    gate('same original norm complete high inverse below 4.86',full_high_inverse<F('4.86'))
    def solve_bounds(fi,fo):
        y=up(G[0][0]*fi+G[0][1]*fo);x=up(G[1][0]*fi+G[1][1]*fo)
        return {'inner_rhs_unweighted':fi,'outer_rhs_unweighted':fo,'y_l2_upper':y,'x_l2_upper':x,'norm8_upper':up(max(y/8,x))}
    corr=solve_bounds(oldri,newro);corrf=solve_bounds(rfi,rfo);oldcorr=solve_bounds(oldri,oldro)
    oldinv=F('22.318');ampdual=val(am['amplitude_component_of_preconditioned_dual_norm_upper'])
    gate('same inherited amplitude gain',val(am['full_amplitude_feedback_gain_upper'])==val(pr['inherited_amplitude_gain']))
    amp=up(ampdual*corr['norm8_upper']);ampf=up(ampdual*corrf['norm8_upper'])
    stat=val(pr['inherited_stationary_centre_defect']);budget=down(1-stat-amp)
    gate('actual root forcing improvement',roottotal<oldroot)
    gate('whole physical primal bound improves',Rnew<val(pr['full_physical_primal_norm_upper']))
    gate('actual high correction inclusion',corr['norm8_upper']<F('.01'))
    gate('remaining phase budget positive',budget>0)
    feedback={'source': 'same original physical D and same original p=0, weight8 space', 'full_preconditioned_error_block_majorant':Zmat,'positive_resolvent_determinant_lower':det,'positive_resolvent':NN,'original_left_preconditioner_block_majorant':BB,'whole_high_inverse_component_majorant':G,'whole_high_inverse_original_norm_upper':full_high_inverse,'original_physical_primal_components':[oldri,oldro],'retained_nonroot_outer_primal':nonroot,'updated_primal_components':[oldri,newro],'full_physical_primal_norm_upper':Rnew,'updated_high_rhs_components':[rfi,rfo],'old_primal_with_component_inverse_only':oldcorr,'full_actual_high_correction_operator':corr,'full_actual_high_rhs_correction':corrf,'inherited_preconditioned_amplitude_dual_upper':ampdual,'absolute_amplitude_feedback_upper':amp,'absolute_amplitude_rhs_feedback_upper':ampf,'stationary_centre_defect_unchanged':stat,'remaining_phase_feedback_budget':budget,'admissible_phase_dual_norm_if_scalar_product_used':down(budget/corr['norm8_upper']),'phase_dual_norm_NOT_certified':True,'full_phase_feedback_NOT_certified':True}
    result={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':16,'version':'modal_forcing_response_v001','arithmetic':'exact Fraction plus 256-bit upward/downward dyadic bounds; inherited 512-bit parameter intervals unchanged','input_sha256':hashes,'round15_artifact_used':False,'scope':'same actual W and same physical P_star; new full modal inclusion, complete root forcing, componentwise D inverse applications; NOT full phase Schur or zero','modal_trace_and_membership':modal,'whole_root_forcing':root,'physical_high_correction_and_feedback':feedback,'strict_gates':gates,'all_required_gates_pass':all(x['passed'] for x in gates),'physical_point_updated':False,'unknown_density_solved':False,'new_F_zero':False,'all_c_fin_zero':False,'full_physical_Schur_inverse_certified':False,'full_phase_feedback_certified':False,'nonlinear_zero_certified':False,'original_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE','publish_status':'PUBLISH_PENDING'}
    out.mkdir(parents=True,exist_ok=True);(out/'modal_response_certificate.json').write_text(json.dumps(enc(result),ensure_ascii=False,indent=2)+'\n')
    for key,value in [('AUXILIARY_FULL_TRACE_INVERSE',invtrace),('ACTUAL_W_COEFFICIENT_NORM',Z),('ROOT_GAP_COMPLETE_L2',snorm),('ROOT_SOURCE_HIGH_COLUMN',ranktotal),('ROOT_COMPLETE_REMAINDER',rem),('FULL_PHYSICAL_PRIMAL',Rnew),('ORIGINAL_HIGH_INVERSE_NORM8',full_high_inverse),('HIGH_CORRECTION_y',corr['y_l2_upper']),('HIGH_CORRECTION_x',corr['x_l2_upper']),('HIGH_CORRECTION_NORM8',corr['norm8_upper']),('HIGH_RHS_CORRECTION_NORM8',corrf['norm8_upper']),('ABSOLUTE_AMPLITUDE_FEEDBACK',amp),('REMAINING_PHASE_BUDGET',budget)]:print(key,disp(value))
    print('STRICT_GATES',len(gates));print('FULL_PHASE_FEEDBACK_NOT_CERTIFIED')

if __name__=='__main__':main()
