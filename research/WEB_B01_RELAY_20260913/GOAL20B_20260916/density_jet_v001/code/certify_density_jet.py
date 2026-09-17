#!/usr/bin/env python3
"""GOAL20B round 1. Exact inherited-bound calculation, no PDE/root solver.

Certifies the explicit density-jet estimate and ONLY the inner-normal background
channel in the stationary Schur center. It does not certify the full Schur, its
feedback residuals, a Newton contraction, or a zero. The parent PDE evidence is
used with its original author-candidate status. All acceptance arithmetic uses
integers/rationals with outward 512-bit scalar rounding; displays are secondary.
"""
from __future__ import annotations
import argparse, hashlib, json, math, sys
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)
BITS=512; SCALE=1<<BITS

def up(x):
    x=F(x);return F(-((-x.numerator*SCALE)//x.denominator),SCALE)
def down(x):
    x=F(x);return F((x.numerator*SCALE)//x.denominator,SCALE)
def sqrthi(x):
    x=F(x)
    if x<0:raise ValueError('negative square root')
    k=math.isqrt(x.numerator*SCALE*SCALE//x.denominator)
    if F(k*k,SCALE*SCALE)<x:k+=1
    return F(k,SCALE)
def sqrtlo(x):
    x=F(x)
    if x<0:raise ValueError('negative square root')
    return F(math.isqrt(x.numerator*SCALE*SCALE//x.denominator),SCALE)
def exphi(x):
    x=F(x)
    if not 0<=x<=4:raise ValueError('exp majorant range')
    s=t=F(1)
    for k in range(1,257):
        t=up(t*x/k);s=up(s+t)
    return up(s+t*x/257/(1-x/258))
def logint_hi(n):
    # Only needed for 768 = 3*2**8. Full atanh remainders are retained.
    if n!=768:raise ValueError('fixed chord cutoff expected')
    def log_ratio(t):
        t=F(t);s=F(0);power=t
        for k in range(256):
            s=up(s+2*power/(2*k+1));power=up(power*t*t)
        return up(s+2*power/(513*(1-t*t)))
    return up(log_ratio(F(1,2))+8*log_ratio(F(1,3)))
def pi_interval():
    def atan(t,N):
        t=F(t);s=F(0)
        for k in range(N):s+=(-1)**k*t**(2*k+1)/(2*k+1)
        nxt=t**(2*N+1)/(2*N+1)
        return (s,s+nxt) if N%2==0 else (s-nxt,s)
    a,b=atan(F(1,5),128);c,d=atan(F(1,239),40)
    return down(16*a-4*d),up(16*b-4*c)
def interval(rec):
    den=1<<rec['binary_scale'];return F(int(rec['lo_integer']),den),F(int(rec['hi_integer']),den)
def hi(rec):return interval(rec)[1]
def lo(rec):return interval(rec)[0]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def show(x):
    x=F(x)
    with localcontext() as c:
        c.prec=48;s=str(Decimal(x.numerator)/Decimal(x.denominator))
    return {'numerator':str(x.numerator),'denominator':str(x.denominator),'decimal_display':s}
@dataclass
class Mat:
    a:list[list[int]]
    den:int
    @property
    def m(self):return len(self.a)
    @property
    def n(self):return len(self.a[0])
def readmat(path):
    with Path(path).open() as fp:
        m,n=map(int,fp.readline().split());words=fp.read().split()
    if len(words)!=m*n:raise ValueError('matrix dimensions '+str(path))
    ds=[Decimal(x) for x in words]
    k=max([0]+[-x.as_tuple().exponent for x in ds if x]);out=[]
    for x in ds:
        t=x.as_tuple();v=int(''.join(map(str,t.digits)))
        out.append((-v if t.sign else v)*10**(t.exponent+k) if x else 0)
    return Mat([out[i*n:(i+1)*n] for i in range(m)],10**k)

def run(web:Path, spec:Path, out:Path):
    dep=json.loads(spec.read_text())
    for rec in dep['files']:
        p=web/rec['web_relative_path']
        if not p.is_file() or sha(p)!=rec['sha256'] or p.stat().st_size!=rec['bytes']:
            raise ValueError('Input bytes differ: '+str(p))
    def path(alias):return web/next(r['web_relative_path'] for r in dep['files'] if r['alias']==alias)
    same=json.loads(path('same_phase').read_text());abel=json.loads(path('abel_high').read_text())
    finite=json.loads(path('finite_certificate').read_text())
    for alias,n in [('R','schur_inverse.txt'),('X','schur_X.txt'),('Y','schur_Y.txt')]:
        if sha(path(alias))!=finite['input_sha256'][n]:raise ValueError('finite-array binding '+n)
    if same['source']!=abel['source_intervals']:raise ValueError('physical source mismatch')
    src=same['source'];p=same['normal_correction'];a0,a1=interval(src['a']);pi0,pi1=pi_interval()
    d0,d1,d2=[hi(p[x]) for x in ['d0','d1_inflated','d2_inflated']]
    M,Mr=hi(p['density_bound']),hi(p['old_full_inner_defect']);eps=F(1,500)
    Rb=a1+d0;Rlo=a0-d0
    zL=up(2*d0/a0+(d0/a0)**2+(pi1*d1/(2*a0))**2)
    zD=up(2*d0/a0+(d0/a0)**2+(d1/a0)**2)
    Dmin=down(a0*sqrtlo(1-zD));Dmax=up(a1*sqrthi(1+zD))
    chord_min=down(a0*sqrtlo(1-zL));chord_max=up(a1*sqrthi(1+zL))
    eL=up(zL/(1+sqrtlo(1-zL)));eg=exphi(2*a1*eL);eh=exphi(2*d0)
    area=up(Rb*Dmax);Y1=Rb+d1;Y2=Rb+2*d1+d2;Nb=up(Y1/Dmin)
    gi=up((1+d1*d1/(Dmin*Dmin))/(Rlo*Rlo));V=up(sqrthi(2)*Y1*gi*M/eps)
    # The same full chord-normal deviation expression used in the parent.
    dD=up(a1*zD/(1+sqrtlo(1-zD)))
    es=up((pi1*d1*d1/4+Rb*pi1*pi1*(d2+d1)/8)/(Dmin*a0*a0*(1-zL))+dD/(2*a0*Dmin))
    ms=up(1/(2*a0)+es)
    kernel=[up(Nb*Nb/chord_min**3),up(Nb*Nb/chord_min**2),up(3*ms*ms/chord_min),up(3*ms*ms),up(ms*ms*chord_max)]
    k3,k2,k1,k0,kp=kernel;delta=F(1,384);logh=logint_hi(768)
    C2res=up(2*M/eps**2+eh*(M*(Y1*Y1/3+Y2)+V*(3*Y1*Y1+Y2)))
    Qnear=up(pi1*pi1*C2res/8)
    Jnear=up(k3*delta+k2*delta**2/2+k1*delta**3/3+k0*delta**4/4+kp*delta**5/5)
    J0=up(k3*(1/delta-F(1,2))+k2*logh+k1*(2-delta)+k0*(4-delta**2)/2+kp*(8-delta**3)/3)
    J1=up(k3*logh+k2*(2-delta)+k1*(4-delta**2)/2+k0*(8-delta**3)/3+kp*(16-delta**4)/4)
    chord_Euclidean=Rb+pi1*d1/2
    rem=up(area*eg/2*(Qnear*Jnear+(1+eh)*M*J0+eh*V*chord_Euclidean*J1))
    Kd=hi(p['double_kernel_and_adjoint_bound'])
    jet=up((F(1,2)+Kd)*Nb*eh*(M+V))
    nu=up(jet+rem+(F(1,2)+Kd)*M/(2*a0))
    radial=up(Rb/Dmin*nu+2*d1*Mr/(eps*Dmin**2))
    old=hi(p['radial_derivative_upper'])
    gates={}
    def lt(name,x,y):
        gates[name]=F(x)<F(y)
        if not gates[name]:raise ArithmeticError(name)
    lt('inherited_rotated_density_domain_margin',F('1.0006')*exphi(eps),F('1.003'))
    lt('distance_branch',zL,F(1,100));lt('normal_branch',zD,F(1,100))
    lt('positive_chord_cutoff',0,delta);lt('chord_cutoff_below_diameter',delta,2)
    lt('density_jet_radial_correction',radial,F('3.524e-13'))
    lt('improvement_factor_at_least_299',299*radial,old)
    # Complete trace norm for ALL outgoing coefficient modes, not just the high block.
    A=F('1.0003');wall=abel['wall_bounds']['inner']
    nugeom=hi(wall['actual_factor_error']);Va=hi(wall['variable_angular_error'])
    radial_change=up(exphi(a1)*(exphi(2*d0)-1))
    angular=up(sqrthi(2)+Va)
    c0norm=up(1/sqrtlo(pi0*(1-A**-2)))
    Ttrace=up(c0norm*(1+nugeom)*angular*(1+radial_change))
    tau=up(a1/(A*Rlo));lt('real_wall_series_converges',tau,1)
    Tpoint=up(a1/Rlo*(1+radial_change)*sqrthi((1+tau*tau)/(2*(1-tau*tau)**2)))
    ul,uh=interval(src['u']);uc=(ul+uh)/2;ur=(uh-ul)/2;v=F(1,10)
    alphalo=-hi(src['alpha']);s0abs=-lo(src['s0']);si=F('1.0006')
    den=1-2*d0/Rlo-d0*d0*(1+12/Rlo**2);lt('phi3_radial_ODE_denominator',0,den)
    phi=up(d0*s0abs/den);P3=F(5,16)*(si**3+si**-3)+F(3,16)*(si+si**-1)
    planeb=exphi(Rb*(si+1/si)/2)
    print('exact preconditioned inner phase rows',flush=True)
    R,X,Y=readmat(path('R')),readmat(path('X')),readmat(path('Y'))
    if (R.m,R.n,X.m,X.n,Y.m,Y.n)!=(259,259,256,259,256,259):raise ValueError('dimensions')
    weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
    rows=[];rnorms=[];amps=[]
    for i,row in enumerate(R.a):
        products=[sum(x*y for x,y in zip(row,Y.a[h])) for h in range(128)]
        energy=F(sum(x*x for x in row[:128]),R.den**2)+F(sum(x*x for x in products),(R.den*Y.den)**2)
        rn=up(sqrthi(energy)/weights[i]);amp=abs(F(row[258],R.den))/weights[i]
        rows.append({'row':i,'inner_phase_energy_squared_scaled':show(energy/weights[i]**2),'inner_phase_l2_upper':show(rn),'amplitude_coefficient_abs':show(amp)})
        rnorms.append(rn);amps.append(amp)
    print('exact entire finite-support outgoing trials',flush=True)
    norms=[];colrecords=[]
    for j in range(259):
        # Current c, NOT the old matrix-generation center. X is arbitrary exact data.
        sr=siq=F(0)
        for n in range(128):
            yy=F(-X.a[n][j],X.den);xx=F(-X.a[128+n][j],X.den)
            sr+=(xx+uc*yy)**2+v*v*yy*yy;siq+=yy*yy
        if j<128:sr+=uc*uc+v*v;siq+=1
        elif j<256:sr+=1
        norm=up(sqrthi(sr)+ur*sqrthi(siq))
        norms.append(norm);colrecords.append({'column':j,'weight':show(weights[j]),'outgoing_l2_upper':show(norm),'midpoint_squared_energy':show(sr),'u_uncertainty_coefficient_energy':show(siq)})
    sumZ=up(sum(w*n for w,n in zip(weights,norms)))
    trace_sum=up(Ttrace*sumZ+weights[256]*phi*P3+(weights[257]+weights[258])*planeb/F(10**17))
    point_sum=up(Tpoint*sumZ+weights[256]*phi+(weights[257]+weights[258])/F(10**17))
    # Lower bound for the ACTUAL filled-domain Pu b-, from the same parent.
    oldE=hi(same['field_errors']['inner_total'])
    source_s0=src['s0'];source_alpha=src['alpha']
    dmin=down((-hi(source_s0))/(-lo(source_alpha))-(1+max(abs(ul),abs(uh))/v)*oldE/alphalo)
    Pcoef=up((1+max(abs(ul),abs(uh))/v)/alphalo)
    shadow_min=down(dmin-Pcoef*radial);lt('shadow_projected_radial_unit',9,shadow_min)
    amp_factor=up(73*Pcoef*Pcoef/(dmin*shadow_min))
    rows_result=[]
    for i in range(259):
        ep=up(rnorms[i]*trace_sum*radial/v)
        ea=up(amps[i]*amp_factor*point_sum*radial)
        rows_result.append({'row':i,'inner_reality_background_channel':show(ep),'physical_amplitude_background_channel':show(ea),'total_inner_background_channel':show(up(ep+ea))})
    channel=max(F(int(z['total_inner_background_channel']['numerator']),int(z['total_inner_background_channel']['denominator'])) for z in rows_result)
    old_surrogate=up(max(rnorms)*trace_sum*old/v)
    lt('normal_background_channel_reserved_quarter',channel,F(1,4))
    lt('original_coarse_majorant_exceeds_one',1,old_surrogate)
    record={
        'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':1,'version':'density_jet_v001',
        'scope':'Actual current inner Dirichlet NORMAL background correction and its stationary Schur-center channel only; not a full Schur/PDE-zero certificate',
        'arithmetic':'exact rational arithmetic, outward 512-bit elementary bounds, exact integer matrix products',
        'input_snapshot':dep['source_head'],'input_sha256':{r['repository_path']:r['sha256'] for r in dep['files']},
        'density_jet':{k:show(val) for k,val in {
            'density_bound':M,'old_entire_boundary_residual':Mr,'Cauchy_rotation_radius':eps,'chord_cutoff':delta,
            'chord_distance_lower_per_unit':chord_min,'normal_chord_ratio_upper':ms,'Euclidean_chord_upper_per_unit':chord_Euclidean,
            'surface_area_jacobian_upper':area,'normal_vector_norm_upper':Nb,'inverse_metric_upper':gi,'jet_tangent_vector_upper':V,
            'Green_exponential_upper':eg,'entire_interpolant_exponential_upper':eh,'remainder_second_geodesic_derivative':C2res,
            'near_remainder_factor':Qnear,'log_768_upper':logh,'near_integral':Jnear,'far_constant_integral':J0,'far_linear_integral':J1,
            'interpolating_Helmholtz_field_normal_layer_bound':jet,'absolutely_integrable_remainder_bound':rem,
            'complete_normal_correction_upper':nu,'complete_radial_correction_upper':radial,
            'old_radial_bound':old,'old_to_new_bound_ratio_lower':down(old/radial)}.items()},
        'hypersingular_kernel_coefficients':[show(x) for x in kernel],
        'all_mode_trial_bound':{k:show(val) for k,val in {'radial_normalization_variation':radial_change,'all_mode_complete_inner_trace_norm':Ttrace,'real_point_trace_norm':Tpoint,'weighted_outgoing_trial_norm_sum':sumZ,'weighted_trial_trace_norm_sum':trace_sum,'weighted_trial_real_point_bound_sum':point_sum,'actual_Pu_b_lower':dmin,'shadow_Pu_b_lower':shadow_min,'amplitude_difference_factor':amp_factor}.items()},
        'preconditioned_inner_phase_rows':rows,'outgoing_trial_columns':colrecords,'stationary_center_channel_rows':rows_result,
        'stationary_center_inner_background_channel_upper':show(channel),
        'old_coarse_inner_phase_majorant_value_NOT_operator_lower_bound':show(old_surrogate),
        'strict_gates':gates,'all_gates_pass':all(gates.values()),
        'background_actual_inner_trace':'EXACT_ZERO_INHERITED','background_actual_outer_trace':'STRICTLY_NONZERO_INHERITED',
        'full_eta_center':None,'full_eta_feedback':None,'full_physical_Schur_inverse':False,
        'node_values_all_evaluated':False,'new_F_zero':False,'all_c_fin_zero':False,'nonlinear_contraction':False,
        'original_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE',
    }
    out.mkdir(parents=True,exist_ok=True);(out/'density_jet_certificate.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    for name,x in [('complete_radial_correction_upper',radial),('all_mode_complete_inner_trace_norm',Ttrace),('weighted_outgoing_trial_norm_sum',sumZ),('maximum_inner_phase_row_l2',max(rnorms)),('stationary_center_inner_background_channel_upper',channel),('old_coarse_inner_phase_majorant',old_surrogate)]:
        print(name,show(x)['decimal_display'])
    print('ACCEPTED_INNER_BACKGROUND_CHANNEL_ONLY; FULL_SCHUR_AND_F_ZERO_NOT_CERTIFIED')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--inputs',type=Path,default=Path(__file__).resolve().parents[1]/'INPUT_FILES.json')
    args=ap.parse_args();run(args.web_root.resolve(),args.inputs.resolve(),args.out.resolve())
