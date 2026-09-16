#!/usr/bin/env python3
"""Round19: exact inherited-bound arithmetic and complete sampling-functional gate.

Certifies neither the physical finite Schur matrix nor a zero.  All new scalar
arithmetic is rational, with dyadic outward square roots.  The matrices are
read as exact decimal rationals; no floating matrix solver is executed.
"""
from __future__ import annotations
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,math,sys
sys.set_int_max_str_digits(0)
BITS=512
@dataclass(frozen=True)
class I:
    lo:F
    hi:F
    def __init__(self,a,b=None):
        object.__setattr__(self,'lo',F(a));object.__setattr__(self,'hi',F(a if b is None else b))
        if self.lo>self.hi:raise ValueError('reversed interval')
    @staticmethod
    def cast(x):return x if isinstance(x,I) else I(x)
    def __add__(self,o):
        o=I.cast(o);return I(self.lo+o.lo,self.hi+o.hi)
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,o):return self+-I.cast(o)
    def __rsub__(self,o):return I.cast(o)+-self
    def __mul__(self,o):
        o=I.cast(o);v=[self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi];return I(min(v),max(v))
    __rmul__=__mul__
    def inv(self):
        if self.lo<=0<=self.hi:raise ValueError('zero denominator')
        return I(1/self.hi,1/self.lo)
    def __truediv__(self,o):return self*I.cast(o).inv()
    def __rtruediv__(self,o):return I.cast(o)*self.inv()
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        r=I(1);x=self
        while n:
            if n&1:r=r*x
            x=x*x;n>>=1
        return r
    def sqrt(self):
        if self.lo<0:raise ValueError('negative sqrt')
        d=1<<BITS
        l=math.isqrt((self.lo.numerator*d*d)//self.lo.denominator)
        h=math.isqrt((self.hi.numerator*d*d)//self.hi.denominator)
        if F(h*h,d*d)<self.hi:h+=1
        return I(F(l,d),F(h,d))
def inherited(v):return I(F(int(v['lo_integer']),1<<v['binary_scale']),F(int(v['hi_integer']),1<<v['binary_scale']))
def upper(v):return I(inherited(v).hi)
def lower(v):return I(inherited(v).lo)
def show(x):
    if isinstance(x,I):return {'lower':show(x.lo),'upper':show(x.hi)}
    x=F(x)
    with localcontext() as c:c.prec=45;s=str(Decimal(x.numerator)/Decimal(x.denominator))
    return {'numerator':str(x.numerator),'denominator':str(x.denominator),'decimal_display':s}
def sqrt_upper(x):return I(x).sqrt().hi
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load_decimal_matrix(p):
    with p.open() as f:m,n=map(int,f.readline().split());sv=f.read().split()
    if len(sv)!=m*n:raise ValueError(f'bad matrix {p}')
    ds=[Decimal(s) for s in sv];k=max([0]+[-v.as_tuple().exponent for v in ds if v]);den=10**k
    out=[]
    for v in ds:
        t=v.as_tuple();a=int(''.join(map(str,t.digits)))
        out.append((-a if t.sign else a)*10**(t.exponent+k) if v else 0)
    return [out[i*n:(i+1)*n] for i in range(m)],den

def run(root,out):
    inputs=json.loads((root/'INPUT_FILES.json').read_text())
    for n,h in inputs.items():
        if sha(root/n)!=h:raise ValueError('input SHA mismatch '+n)
    c=json.loads((root/'inputs/coupled_parent.json').read_text())
    s=json.loads((root/'inputs/same_phase_parent.json').read_text())
    ab=json.loads((root/'inputs/abel_high_parent.json').read_text())
    if sha(root/'inputs/coupled_parent.json')!=ab['input_sha256']['inputs/coupled_field_parent.json']:
        raise ValueError('parent cross identity')
    src={k:inherited(v) for k,v in s['source'].items()}
    a,b,alpha,v=src['a'],src['b'],src['alpha'],src['v'];pi=(b-a)/2
    geom=c['geometry_comparison'];rad=c['radial_multipliers'];pc=c['principal_comparison'];sy=s['principal_symbol']
    wm=lower(geom['wminus_lower']);wp=lower(geom['wplus_lower'])
    d0=upper(s['normal_correction']['d0'])
    # A safe rational upper enclosing the inherited outer-root norm.
    dp=upper(ab['wall_bounds']['outer']['radial_deviation'])
    rmlo=a-d0;rmhi=a+d0;rplo=b-dp;rphi=b+dp
    amp_m_lo=(a/rmhi/(pi*(1+wm**-2)).sqrt()).lo
    amp_p_lo=(a/rphi/(pi*(1+wp**-2)).sqrt()).lo
    amp_m_hi=(a/rmlo/(pi*(1-wm**-2)).sqrt()).hi
    amp_p_hi=(a/rplo/(pi*(1-wp**-2)).sqrt()).hi
    hfhi=(1+upper(pc['delta_h'])).hi
    hflo=(lower(sy['Hc_lower_bound'])/((-alpha)*v*I('1.00004'))).lo
    Sm=upper(rad['inner_s_bound']).hi;Sp=upper(rad['outer_s_bound']).hi
    Rm=upper(rad['inner_r_bound']).hi;Rp=upper(rad['outer_r_bound']).hi
    Bm=upper(rad['inner_b_bound']).hi;Bp=upper(rad['outer_b_bound']).hi
    C=upper(rad['c_modulus_bound']).hi;tm=upper(pc['moving_output_divided_Hc_bound']).hi
    gmove=(upper(sy['phase_velocity_upper'])*upper(sy['g_mu_derivative_upper'])).hi
    calmin=lower(sy['normalized_bracket_lower_bound']).lo
    detlo=hflo*amp_m_lo*amp_p_lo*calmin
    entries=[amp_m_hi*Sm,amp_m_hi*Rm,v.hi*hfhi*amp_p_hi*Sp,v.hi*hfhi*amp_p_hi*(Rp+tm)]
    frobhi=sqrt_upper(sum(x*x for x in entries));mu=detlo/frobhi
    # Every row here is a row of the SAVED finite candidate inverse, not a physical inverse.
    fc=json.loads((root/'inputs/finite_feedback_parent.json').read_text())
    for local, original in [('schur_inverse_original.txt','schur_inverse.txt'),('schur_Y_original.txt','schur_Y.txt')]:
        if sha(root/'inputs'/local)!=fc['input_sha256'][original]:
            raise ValueError('parent finite-array identity '+original)
    Q,qd=load_decimal_matrix(root/'inputs/schur_inverse_original.txt')
    Y,yd=load_decimal_matrix(root/'inputs/schur_Y_original.txt')
    if len(Q)!=259 or len(Q[0])!=259 or len(Y)!=256 or len(Y[0])!=259:raise ValueError('dimensions')
    weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
    phase_head_rows=[]
    for i,row in enumerate(Q):
        mx=max(abs(x) for x in row[:258]);j=max(range(258),key=lambda j:abs(row[j]))
        phase_head_rows.append({'row':i,'witness_column':j,'absolute_coefficient_lower':show(F(mx,qd)/weights[i])})
    minimum=min(F(max(abs(x) for x in row[:258]),qd)/weights[i] for i,row in enumerate(Q))
    # Full finite-support phase tests: low rows minus Y times high rows.
    # Y is stored transposed. The l1 bound below retains ALL its 256 rows.
    yc=[sum(abs(Y[h][j]) for h in range(256)) for j in range(259)]
    total_test_bounds=[]
    for i,row in enumerate(Q):
        nr=sum(abs(row[j])*((yd if j<258 else 0)+yc[j]) for j in range(259))
        total_test_bounds.append(F(nr,qd*yd)/weights[i])
    testmax=max(total_test_bounds)
    # High-input phase-response norm. Unprojected trace bounds follow the
    # round17 bounds BEFORE P_+; all imaginary outgoing tails remain positive.
    walls=ab['wall_bounds']
    # Keys are checked explicitly below by the caller's inherited schema.
    def wb(j,name):return upper(walls[j][name]).hi
    print('wall keys',list(walls['inner']),flush=True)
    # Names selected from the retained parent, not decimal display fields.
    trace={}
    for label,A0 in [('inner',I('1.0003')),('outer',inherited(geom['B']))]:
        keys=walls[label]
        def pick(*names):
            for name in names:
                if name in keys:return upper(keys[name]).hi
            raise KeyError((label,names,list(keys)))
        U=pick('reference_full_angular_norm')
        er=pick('complete_normalized_real_trace_error')
        ei=pick('complete_normalized_imaginary_trace_bound')
        cjhi=((1 if label=='inner' else src['q'])/(pi*(1-A0**-2)).sqrt()).hi
        trace[label]=cjhi*(U+er+ei)
    phase_I=Bm/v.lo*trace['inner']*(8*C+1)
    phase_G=(hfhi*Bp+gmove*(1+abs(src['u'].hi)/v.lo)/((-alpha).lo*F('0.99996')))*trace['outer']*(8*C+1)
    phaseM=max(phase_I,phase_G)
    # Abel evaluation is of the Hardy-projected output at rho*zeta, not of
    # the physical field at a changed w or mu. Qgrid=1024, rho=1/2.
    Qgrid=1024; rho=F(9,10)
    filter_records=[]
    # Distinct residue classes for every retained phase test; high tests
    # are inner 128..255 and outer 131..258, not amplitude coefficients.
    low_degree=[j if j<128 else j-127 for j in range(258)]+[None]
    high_degree=[128+h if h<128 else h+3 for h in range(256)]
    for rr in [F(9,10), F(1,2)]:
        eps=rr**Qgrid
        dd=(I(eps)/(1-I(eps)**2).sqrt()).hi
        ee=phaseM*testmax*dd
        phigh=[rr**(-m) for m in high_degree]
        # Exact rational absolute row majorant for node-value errors.
        weighted_y=[sum(F(abs(Y[h][j]),yd)*phigh[h] for h in range(256))
                    for j in range(259)]
        per_col=[weighted_y[j]+(rr**(-low_degree[j]) if j<258 else 0)
                 for j in range(259)]
        ampl=[sum(F(abs(row[j]),qd)*per_col[j] for j in range(259))/weights[i]
              for i,row in enumerate(Q)]
        filter_records.append({'rho':show(rr),'single_functional_error':show(dd),
            'all_rows_filter_error_upper':show(ee),
            'point_value_error_amplification_upper':show(max(ampl)),
            'point_value_amplification_by_row':list(map(show,ampl)),
            'point_value_approximation_error': 'NOT_NUMERICALLY_CERTIFIED'})
        if rr==rho:filt,composed,eval_ampl=dd,ee,max(ampl)
    blocklower=mu*mu*minimum*minimum
    gates={
       'positive_actual_amplitudes':min(amp_m_lo,amp_p_lo)>0,
       'actual_principal_determinant_positive_lower':detlo>0,
       'actual_uniform_principal_singular_value_lower':mu>0,
       'all259_test_phase_polynomials_nonzero':minimum>0,
       'DFT_grid_exceeds_entire_test_degree':Qgrid>258,
       'finite_test_head_witness_above_0425':minimum>F('0.425'),
       'Abel_filtered_functional_error_is_finite':filt>0,
       'weighted_all_row_filtered_adjoint_error_below_1e_33':composed<F(1,10**33),
       'outgoing_imaginary_parent_tail_not_zero':all(upper(walls[j]['complete_normalized_imaginary_trace_bound']).hi>0 for j in ['inner','outer'])
    }
    if not all(gates.values()):raise AssertionError(gates)
    result={'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':19,
       'version':'v032_goal20_continuous_adjoint_gate','arithmetic':'exact rational operations; 512-bit outward dyadic square roots',
       'input_sha256':inputs,
       'scope':'Actual principal symbol and complete high-response inherited PDE bounds; exact rational candidate row weights. NOT a finite physical Schur acceptance.',
       'source_bounds':{k:show(x) for k,x in src.items()},
       'actual_principal_matrix':{'row_order':['inner_reality','outer_moving_phase'],'column_order':['y','x'],
          'amplitude_inner_lower':show(amp_m_lo),'amplitude_inner_upper':show(amp_m_hi),
          'amplitude_outer_lower':show(amp_p_lo),'amplitude_outer_upper':show(amp_p_hi),
          'Hfac_lower':show(hflo),'Hfac_upper':show(hfhi),'entry_modulus_bounds':list(map(show,entries)),
          'determinant_modulus_lower':show(detlo),'Frobenius_upper':show(frobhi),'smallest_singular_value_lower':show(mu)},
       'actual_point_sampling_obstruction':{'grid':Qgrid,'all259_preconditioned_phase_rows_nonzero':True,
          'minimum_head_coefficient_lower':show(minimum),'each_row_head_witness':phase_head_rows,
          'minimum_limiting_2Q_alias_block_squared_energy_lower':show(blocklower),
          'full_boundary_sampled_adjoint_tail_l2':'DIVERGES; no finite residual norm',
          'affected_object':'Ideal exact-node unfiltered quadrature extension to all modes, NOT the continuous physical operator or the saved finite matrix theorem',
          'effective_first_alias_block_not_computed':True},
       'bounded_continuous_replacement':{'rho':show(rho),'grid':Qgrid,'max_test_degree':258,
          'single_output_functional_error_l2':show(filt),
          'test_coefficient_l1_upper_by_row':list(map(show,total_test_bounds)),
          'test_coefficient_l1_max':show(testmax),
          'unprojected_complete_high_trace_bounds':{k:show(x) for k,x in trace.items()},
          'complete_high_phase_inner_bound':show(phase_I),'complete_high_phase_outer_bound':show(phase_G),
          'all259_weighted_adjoint_filter_error_upper':show(composed),
          'separate_node_evaluation_error_amplification_upper':show(eval_ampl),
          'alternative_radii':filter_records,
          'Cauchy_projected_Hardy_values_numerically_evaluated':False,
          'filter_is_not_direct_physical_phase_circle_shrink':True,
          'old_pointwise_matrix_error_covered':False},
       'strict_gates':gates,'all_gates_pass':True,
       'physical_stationary_center_computed':False,'complete_physical_primal_and_dual_residuals_certified':False,
       'full_physical_Schur_inverse':False,'new_F_zero':False,'all_c_fin_zero':False,
       'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    out.mkdir(parents=True,exist_ok=True)
    (out/'continuous_adjoint_certificate.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    for name,x in [('detlower',detlo),('principal_sigma_min_lower',mu),('all_rows_head_lower',minimum),('alias_block_energy_lower',blocklower),('test_l1_upper',testmax),('phase_operator_upper',phaseM),('filtered_row_error_upper',composed),('separate_evaluation_error_amplification_upper',eval_ampl)]:
        print(name,show(x)['decimal_display'],flush=True)
    print('FILTER_CERTIFIED; ORIGINAL_POINT_SAMPLING_UNBOUNDED; PHYSICAL_SCHUR_NOT_CERTIFIED')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.root,a.out)
