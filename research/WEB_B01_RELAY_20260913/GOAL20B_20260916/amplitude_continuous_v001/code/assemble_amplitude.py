#!/usr/bin/env python3
"""Combine all512 exact-node records, verify the complete Gaussian rule, and
compare the continuous physical-Legendre36 amplitude to the ORIGINAL machine
row including all finite high-feedback trial coefficients. No inverse is fitted.
"""
from common import *
import argparse

def lastrow(p):
    with Path(p).open() as f:
        m,n=map(int,f.readline().split());lines=0;last=None
        for line in f:
            if line.strip():lines+=1;last=line
    if lines!=m or last is None:raise ValueError('wrong row count '+str(p))
    vals=list(map(F,last.split()))
    if len(vals)!=n:raise ValueError('last row width')
    return m,n,vals

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--bounds',type=Path,required=True)
    ap.add_argument('--nodes-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ar=ap.parse_args();outdir(ar.out)
    aliases=['matrix','L','B','X','xf','Rhat','finite','b1','b5','b9','generator','source192','gauss']
    p,hs=inputs(ar.web_root,aliases);bd=load(ar.bounds);b1=load(p['b1']);b9=load(p['b9']);fc=load(p['finite'])
    for alias,name in [('L','schur_L.txt'),('B','schur_B.txt'),('X','schur_X.txt'),('xf','schur_xf.txt'),('Rhat','schur_inverse.txt')]:
        if fc['input_sha256'][name]!=sha(p[alias]):raise ValueError('finite-array binding '+alias)
    X=rmat(p['X']);xf=[r[0] for r in rmat(p['xf'])];Rhat=rmat(p['Rhat'])
    weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
    acoef=[abs(Rhat[i][258])/weights[i] for i in range(259)]
    if acoef!=[rat(r['amplitude_coefficient_abs']) for r in b1['preconditioned_inner_phase_rows']]:raise ValueError('full inherited amplitude column identity')
    if b9['input_sha256'].get('GOAL20B_20260916/density_jet_v001/run1/density_jet_certificate.json')!=sha(p['b1']):raise ValueError('rankone-to-amplitude linkage')
    if b9['source_intervals']!=load(p['b5'])['source_intervals']:raise ValueError('physical snapshot mismatch')
    sums=[R(0) for _ in range(515)];records={};blockhashes={};nodegates=0
    for f in sorted(ar.nodes_root.glob('nodes_*/amplitude_nodes.json')):
        d=load(f)
        if d['bounds_sha256']!=sha(ar.bounds) or d['version']!=VERSION or not d['all_listed_gates_pass']:raise ValueError('block metadata')
        for rel,hash in d['input_sha256'].items():
            if hs.get(rel)!=hash:raise ValueError('block input mismatch')
        st,en=d['node_range']
        if [r['node'] for r in d['all_node_records']]!=list(range(st,en)):raise ValueError('node coverage in block')
        for r in d['all_node_records']:
            if r['node'] in records:raise ValueError('duplicate node')
            records[r['node']]=r
        if len(d['full_stored_node_quadrature_partial_row'])!=515:raise ValueError('basis length')
        for k,x in enumerate(d['full_stored_node_quadrature_partial_row']):sums[k]=sums[k]+from_record(x)
        nodegates+=len(d['strict_gates']);blockhashes[str(f.relative_to(ar.nodes_root))]=sha(f)
    if set(records)!=set(range(512)):raise ValueError('incomplete direct node coverage')
    intervals=sorted((from_record(r['certified_root_interval']) for r in records.values()),key=lambda q:q.lo)
    for x,y in zip(intervals,intervals[1:]):
        if not x.hi<y.lo:raise ValueError('root intervals not disjoint')
    # Each disjoint interval has a P512 root. Degree512 -> all roots; unique nodes of the true Gaussian rule.
    # Existence has been proved in each original 1e-30 bracket. Now the real
    # mean-value formula improves the root distance WITHOUT moving a node or
    # reevaluating P512. Keep the original bracket, and record the refinement.
    coarse_werr=sum((rat(r['recorded_weight_error_upper']) for r in records.values()),F(0))
    e=rat(bd['root_isolation_radius']);disc=rat(bd['common_Cauchy_disc_radius'])
    M2=rat(bd['Legendre512_second_derivative_real_sup']);werr=F(0);emax=F(0)
    for rec in records.values():
        xn=rat(rec['stored_mu_exact']);wn=rat(rec['stored_weight_exact'])
        dp=from_record(rec['P512_prime_at_stored_point']);pv=from_record(rec['P512_at_stored_point'])
        low=min(abs(dp.lower()),abs(dp.upper()))-M2*e
        if low<=0:raise ValueError('refined denominator')
        enew=R(pv.upperabs()/low).upper()
        if enew>e:raise ValueError('residual refinement exits its proved bracket')
        xx=R(xn-enew,xn+enew);dd=dp.widen(M2*enew)
        wt=2/((1-xx.sq())*dd.sq())
        err=(wt-R(wn)).upperabs();werr+=err;emax=max(emax,enew)
        rec['mean_value_refined_root_radius']=show(enew)
        rec['mean_value_refined_root_interval']=xx.dump()
        rec['refined_exact_weight_interval']=wt.dump()
        rec['refined_recorded_weight_error_upper']=show(err)
    nodefactor=F(73,2)*(2*emax/disc+werr)
    quadfactor=rat(bd['gauss_remainder_factor_including_amplitude_normalization'])
    M=[rat(x) for x in bd['all515_integrand_bounds']]
    fullrow=[s.widen((R(nodefactor+quadfactor)*M[k]).upper()) for k,s in enumerate(sums)]
    m,n,machine=lastrow(p['matrix'])
    if (m,n)!=(771,771):raise ValueError('original full array shape')
    imap=list(range(256))+list(range(384,640))+[768,769,770]
    machinebase=[machine[k] for k in imap]
    lowindices=list(range(128))+list(range(256,384))+[512,513,514]
    highindices=list(range(128,256))+list(range(384,512))
    if (lastrow(p['L'])[2]!=[machinebase[k] for k in lowindices] or
        lastrow(p['B'])[2]!=[machinebase[k] for k in highindices]):raise ValueError('original row not identified with feedback256 L/B')
    basdiff=[fullrow[k]-machinebase[k] for k in range(515)]
    stored_node_diff=[sums[k]-machinebase[k] for k in range(515)]
    trialdiff=[];weighted=R(0);arraypart=R(0)
    for j,lo in enumerate(lowindices):
        d=basdiff[lo];s=stored_node_diff[lo]
        for k,hi in enumerate(highindices):d=d-R(X[k][j])*basdiff[hi];s=s-R(X[k][j])*stored_node_diff[hi]
        trialdiff.append(d);weighted=weighted+weights[j]*R(d.upperabs());arraypart=arraypart+weights[j]*R(s.upperabs())
    rhsdiff=R(0)
    for k,hi in enumerate(highindices):rhsdiff=rhsdiff-R(xf[k])*basdiff[hi]
    nrows=[rat(x['nu_upper']) for x in b9['all259_rankone_intervals_and_error_rows']]
    denom=1-nrows[256]
    if denom<=0:raise ValueError('rankone denominator')
    rows=[]
    for i in range(259):
        new=(R(acoef[i])*weighted).upper()
        new_after=(R(acoef[i]+nrows[i]*acoef[256]/denom)*weighted).upper()
        rhs=(R(acoef[i])*rhsdiff.upperabs()).upper()
        rhs_after=(R(acoef[i]+nrows[i]*acoef[256]/denom)*rhsdiff.upperabs()).upper()
        previous=rat(b9['all259_rankone_intervals_and_error_rows'][i]['after_exact_rankone_inverse_known_error'])
        rows.append({'row':i,'original_amplitude_preconditioner_coefficient_abs':show(acoef[i]),
            'new_continuous_to_machine_amplitude_channel':show(new),
            'new_channel_after_exact_rankone_inverse':show(new_after),
            'known_connected_channels_after_inverse_including_new_amplitude':show((R(previous)+new_after).upper()),
            'new_amplitude_stationary_rhs_channel':show(rhs),'new_rhs_after_rankone_inverse':show(rhs_after)})
    maxraw=max(rat(r['new_continuous_to_machine_amplitude_channel']) for r in rows)
    maxafter=max(rat(r['new_channel_after_exact_rankone_inverse']) for r in rows)
    combined=max(rat(r['known_connected_channels_after_inverse_including_new_amplitude']) for r in rows)
    maxrhs=max(rat(r['new_rhs_after_rankone_inverse']) for r in rows)
    gates=[]
    def lt(name,x,y):
        x,y=F(x),F(y);ok=x<y;gates.append({'name':name,'lhs':show(x),'rhs':show(y),'passed':ok})
        if not ok:raise ArithmeticError(name+': '+str(float(x))+' >= '+str(float(y)))
    lt('full_amplitude_channel_reserved_1e_minus10',maxafter,F('1e-10'))
    lt('known_connected_budget_remains_below_point46',combined,F('.46'))
    lt('stationary_rhs_addition_reserved_1e_minus18',maxrhs,F('1e-18'))
    out={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':10,'version':VERSION,
      'scope':'FULL_ORIGINAL_FINITE_TRIAL_AMPLITUDE_ROW_CONTINUOUS_TO_ORIGINAL_SAVED_MACHINE_ROW',
      'input_sha256':hs,'bounds_sha256':sha(ar.bounds),'node_block_sha256':blockhashes,
      'direct_node_evaluation_records_used':512,'all512_root_intervals_disjoint':True,
      'whole_gauss_node_and_weight_coverage':True,'node_stage_strict_comparisons':nodegates,
      'sum_recorded_weight_error_upper':show(werr),'coarse_bracket_sum_weight_error_upper':show(coarse_werr),'maximum_refined_root_radius':show(emax),'node_perturbation_factor':show(nodefactor),'complete_quadrature_factor':show(quadfactor),
      'node_and_weight_weighted_trial_upper':show((R(nodefactor)*rat(bd['weighted_trial_integrand_sum'])).upper()),
      'quadrature_weighted_trial_upper':bd['complete_weighted_Gauss_remainder_upper'],
      'same_recorded_node_full_function_minus_original_machine_row_weighted_upper':show(arraypart.upper()),
      'complete_original_515_basis_map':imap,
      'all515_exact_stored_node_full_quadrature_intervals':[q.dump() for q in sums],
      'all515_exact_continuous_amplitude_intervals':[q.dump() for q in fullrow],
      'all515_original_machine_row_exact':[show(q) for q in machinebase],
      'all515_continuous_to_machine_difference_intervals':[q.dump() for q in basdiff],
      'all259_feedback_trial_difference_intervals':[q.dump() for q in trialdiff],
      'weighted_full_trial_difference_sum':show(weighted.upper()),'complete_xf_rhs_difference_interval':rhsdiff.dump(),
      'all259_preconditioned_channel_rows':rows,
      'complete_amplitude_channel_before_rankone':show(maxraw),'complete_amplitude_channel_after_rankone':show(maxafter),
      'known_connected_channels_after_rankone':show(combined),'new_stationary_rhs_after_rankone_upper':show(maxrhs),
      'strict_gates':gates,'all_listed_gates_pass':True,
      'infinite_high_amplitude_feedback_dropped':False,
      'stationary_finite_trial_amplitude_to_machine_channel_certified':True,
      'arbitrary_high_input_continuous_error_certified':False,
      'remaining_inner_phase_to_machine_certified':False,'remaining_outer_machine_evaluation_certified':False,
      'full_continuous_feedback_certified':False,'full_physical_Schur_inverse':False,'nonlinear_closure':False,
      'new_physical_F_zero':False,'all_c_fin_zero':False,'original_terminal':'UNRESOLVED',
      'independent_audit':'NOT_RUN','local_RH_action':'NONE','publish_status':'PUBLISH_PENDING'}
    (ar.out/'amplitude_continuous_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
    (ar.out/'all512_gauss_and_field_records.json').write_text(json.dumps({'precision_bits':BITS,'input_sha256':hs,'all_nodes':[records[k] for k in range(512)]},indent=2)+'\n')
    print('AMPLITUDE_BEFORE_RANKONE',show(maxraw)['decimal_display'])
    print('AMPLITUDE_AFTER_RANKONE',show(maxafter)['decimal_display'])
    print('KNOWN_CONNECTED_AFTER_RANKONE',show(combined)['decimal_display'])
    print('NEW_STATIONARY_RHS_AFTER_RANKONE',show(maxrhs)['decimal_display'])
    print('FINITE_TRIAL_AMPLITUDE_TO_MACHINE_ONLY; FULL_SCHUR_NONLINEAR_ZERO_NOT_CERTIFIED')
if __name__=='__main__':main()
