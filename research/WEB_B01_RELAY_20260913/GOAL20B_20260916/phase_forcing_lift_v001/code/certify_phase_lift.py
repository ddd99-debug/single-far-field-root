"""Finite-response array checks and its exact finite-functional action on
inherited full PHYSICAL forcing enclosures. No full phase remainder acceptance.
"""
from pathlib import Path
import argparse,json
from integer_matrices import *

def file_reports(run,kind,total):
    records=[];next_start=0
    for p in sorted(run.glob(f'{kind}_*/stage.json')):
        d=json.loads(p.read_text())
        if d['start']!=next_start or d['kind']!=kind or not d['allocation_pass']:raise ValueError('missing/failed stage')
        if sha(p.parent/'residual.interval.txt')!=d['complete_residual_sha256']:raise ValueError('stage content mismatch')
        next_start+=d['count'];records.extend(d['absolute_row_sum_bounds'])
    if next_start!=total:raise ValueError(f'incomplete {kind} rows: {next_start}/{total}')
    return [rational(x)for x in records]

def main():
    p=argparse.ArgumentParser();p.add_argument('--run',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();refuse(a.out)
    v=Path(__file__).resolve().parents[1];inp=v/'inputs'
    proposed=json.loads((inp/'PROPOSAL.json').read_text())
    for e in proposed['outputs']:
        if sha(inp/e['path'])!=e['sha256']:raise ValueError('proposal changed')
    parent=json.loads((inp/'modal_response_parent.json').read_text());nu=json.loads((inp/'rankone_parent.json').read_text());amp=json.loads((inp/'amplitude_feedback_parent.json').read_text())
    if parent['campaign_round']!=16 or not parent['all_required_gates_pass']:raise ValueError('parent status')
    if parent['input_sha256']['inputs/rankone.json']!=sha(inp/'rankone_parent.json'):raise ValueError('nu binding')
    if parent['input_sha256']['inputs/amplitude_feedback.json']!=sha(inp/'amplitude_feedback_parent.json'):raise ValueError('amplitude/source binding')
    old='WEB-B01-R026/v031_goal20_schur_feedback/run1/'
    for s in ('feedback256/schur_inverse.txt','feedback256/schur_Y.txt'):
        if amp['input_sha256'][old+s]!=proposed['source_files'][s]:raise ValueError('preconditioner identity')
    physical=parent['physical_high_correction_and_feedback']
    ri,ro=map(rational,physical['updated_primal_components']);rfi,rfo=map(rational,physical['updated_high_rhs_components'])
    qnorm=rational(physical['full_actual_high_correction_operator']['norm8_upper'])
    qfnorm=rational(physical['full_actual_high_rhs_correction']['norm8_upper'])
    eta=rational(physical['stationary_centre_defect_unchanged']);eta_amp=rational(physical['absolute_amplitude_feedback_upper'])
    T,_=read_exact_dyadic(inp/'phase_response_T384.dyadic.txt');K,_=read_exact_dyadic(inp/'finite_high_inverse_K384.dyadic.txt')
    inv_rows=file_reports(a.run,'inverse',512);response_rows=file_reports(a.run,'response',259)
    q=max(inv_rows);rho=max(response_rows)
    if q>=1:raise ArithmeticError('finite inverse defect >=1')
    knorm=Fraction(max_row_sum(K),UNIT);Ainv=knorm/(1-q)
    residual_to_exact=rho*Ainv
    nus=[rational(x['nu_upper'])for x in nu['all259_rankone_intervals_and_error_rows']]
    if len(nus)!=259 or not 0<=nus[256]<1:raise ValueError('rank-one inclusion')
    lo=1-nus[256]
    rows=[];types=[]
    for row in T:
        ti=sqrt_up(Fraction(sum(int(x)**2 for x in row[:256]),UNIT**2))
        to=sqrt_up(Fraction(sum(int(x)**2 for x in row[256:]),UNIT**2))
        types.append((ti,to))
    for i,(ti,to) in enumerate(types):
        ai=ti+nus[i]*types[256][0]/lo;ao=to+nus[i]*types[256][1]/lo
        # Actual original nu remains unknown. This upper bound is uniform over
        # its original joint enclosure; no central value is selected.
        fee=ai*ri+ao*ro;feerhs=ai*rfi+ao*rfo
        rows.append({'row':i,'raw_inner_l2':pack(ti),'raw_outer_l2':pack(to),
          'after_actual_rankone_inner_l2_upper':pack(ai),'after_actual_rankone_outer_l2_upper':pack(ao),
          'complete_physical_forcing_component_bound':pack(fee),'complete_physical_high_rhs_component_bound':pack(feerhs),
          'array_residual_l1_row_bound':pack(response_rows[i])})
    fees=[rational(x['complete_physical_forcing_component_bound'])for x in rows];rhs=[rational(x['complete_physical_high_rhs_component_bound'])for x in rows]
    F=max(fees);Ff=max(rhs);remaining=1-eta-eta_amp-F
    gates={'all512_inverse_rows_checked':len(inv_rows)==512,'all259_response_rows_checked':len(response_rows)==259,
        'finite_inverse_defect_lt_1e_minus_10':q<Fraction(1,10**10),'finite_response_residual_lt_1e_minus_8':rho<Fraction(1,10**8),
        'original_rankone_denominator_positive':lo>0,'physical_partial_fee_lt_one_twentieth':F<Fraction(1,20),
        'physical_remainder_budget_positive':remaining>0,'parent_finite_weights_and_preconditioners_bound':True}
    result={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':17,'version':'phase_forcing_lift_v001',
      'scope':'Exact finite-supported response T applied to full physical forcing; complete uncomputed remainder retained. Finite-array inverse certificate is separate from the physical D inverse.',
      'arithmetic':'Exact integers; outward 192-bit dyadic interval matrix products and outward 256-bit square roots. Binary64 proposal is not accepted without these checks.',
      'input_hashes':{p.name:sha(p)for p in inp.iterdir()if p.is_file()},
      'norms':{'high_input':'max(||y||l2/8,||x||l2)','high_output':'max(||inner||l2/8,||outer||l2)','finite_input_weights':[8]*128+[1]*128+[10**6,100,10]},
      'selection':{'out_inner_frequencies':[128,383],'out_outer_frequencies':[131,386],'input_modes_for_array_diagnostic':[128,383]},
      'finite_array_only':{'left_inverse_defect':pack(q),'inverse_candidate_inf_norm':pack(knorm),'true_saved_finite_inverse_inf_upper':pack(Ainv),'phase_response_residual_inf':pack(rho),'distance_to_exact_saved_finite_response_inf_upper':pack(residual_to_exact),'inverse_defect_rows':[pack(x)for x in inv_rows],'physical_PDE_inverse_claimed':False},
      'all259_response_row_bounds':rows,
      'physical_parent_inputs':{'r_inner_unweighted':pack(ri),'r_outer_unweighted':pack(ro),'rf_inner_unweighted':pack(rfi),'rf_outer_unweighted':pack(rfo),'Dinv_r_original_norm_upper':pack(qnorm),'Dinv_rf_original_norm_upper':pack(qfnorm),'eta_stationary':pack(eta),'full_amplitude_feedback':pack(eta_amp),'rankone_denominator_lower':pack(lo)},
      'complete_physical_extracted_phase_component_upper':pack(F),'maximum_phase_component_row':fees.index(F),
      'complete_physical_extracted_phase_rhs_component_upper':pack(Ff),'maximum_phase_rhs_component_row':rhs.index(Ff),
      'known_fees_stationary_plus_amplitude_plus_extracted_phase':pack(eta+eta_amp+F),
      'remaining_complete_phase_remainder_budget':pack(remaining),
      'sufficient_remainder_dual_norm_if_scalar_bound_used':pack(remaining/qnorm),
      'actual_remaining_dual_norm_computed':False,'complete_phase_feedback_accepted':False,
      'full_physical_Schur_inverse_certified':False,'physical_point_updated':False,'new_F_zero':False,'all_c_fin_zero':False,
      'nonlinear_zero_certified':False,'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE',
      'strict_gates':gates,'all_required_gates_pass':all(gates.values()),'publish_status':'PUBLISH_PENDING'}
    (a.out/'phase_forcing_lift_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    for k in ['complete_physical_extracted_phase_component_upper','complete_physical_extracted_phase_rhs_component_upper','known_fees_stationary_plus_amplitude_plus_extracted_phase','remaining_complete_phase_remainder_budget','sufficient_remainder_dual_norm_if_scalar_bound_used']:print(k,result[k]['decimal_display'])
    print('FINITE_INVERSE_DEFECT',pack(q)['decimal_display']);print('FINITE_RESPONSE_RESIDUAL',pack(rho)['decimal_display']);print('COMPLETE_PHASE_FEEDBACK_ACCEPTED False')
    if not all(gates.values()):raise ArithmeticError('listed finite/component gate not met')
if __name__=='__main__':main()
