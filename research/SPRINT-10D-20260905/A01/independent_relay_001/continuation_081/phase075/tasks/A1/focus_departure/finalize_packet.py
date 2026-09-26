"""Assemble the bounded follow-through only after every carrying check passes."""
import json,hashlib
from pathlib import Path
p=Path(__file__).resolve().parent
def rd(name):return json.loads((p/name).read_text(encoding='utf-8'))
a=rd('ACTUAL_REPAIR_BOUNDS.json')
g=rd('GEOMETRY_AUDIT.json')
assert all(a['checks'].values())
assert a['initial_failed_departure']['check_actual_norm_gt15_1']
assert a['initial_failed_departure']['check_actual_increase_gt_0_1']
assert all(g['identity_checks'].values())
assert all(all(r['checks'].values()) for r in g['records'])
assert len(rd('REPAIR_WALL_CERTIFICATE.json')['records'])==4

statement='''# Exact scoped statement: two finite departures beyond both width tests

RH_MODE=RETHLAS_ONLY. This is a scoped physical calculation and theorem, not the original all-obstacle uniqueness/counterpair alternative.

Set k=1,d=e3 and use the same coefficient-one incident plane wave p(x)=exp(ix3). Put c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j). Every written decimal below is an exact rational.

beta3+=[−.08714675663511271,1.2810722682230195,−.2,−.2,−.2,−.2,−.2,−.2,−.2];

beta3−=[−.2,.6055706029476737,−.2,−.2,−.2,−.2,−.2,.9273929928037537,1.8].

The first direction a has a+0=1/2 and a−8=−8/5, all other entries zero. The sole repair b has b+0=7/10,b+1=2/5,b−8=−8/5, all other entries zero. For v=a or b and 0≤t≤1, D±,v(t) is the radial solid about c± with radius6+sum_j(beta3±,j+t v±,j)B_j(omega3). Let f±,v(t) be the actual outgoing sound-soft far field, normalized by u^s(x)=exp(i|x|)f(x/|x|)/|x|+O(|x|^-2), and Delta_v(t)=f+,v(t)−f−,v(t) in L2(S2,dS). Both paths have the same Delta0 at t=0. Set J(t)=||Delta_b(t)||².

Both entire paths remain in the coefficient box[−1/5,9/5]^18. They consist of distinct real-analytic one-sided solids, strictly star-shaped about0, with connected own and common exteriors, support in B10, common inner core closed B_(7/2), union containing closed B5, and reach>3/20. The fixed balls closed B_(1/4)(±(15/2)e3) have respective own clearance≥1/20 and opposite clearance≥29/20.

At both endpoints the positive-axis directed origin-radial defect is18/5>pi. The opposite negative-axis defects are338714675663511271/10^17>pi for a and318714675663511271/10^17>pi for b. Thus both full directed radial widths exceed pi. Each additional maximum-material-speed integral is exactly8/5.

For the COMPLETE actual fields, the exact certificates prove

14.95<||Delta0||<14.98;

||Delta_a(1)||>15.1 and ||Delta_a(1)||−||Delta0||>0.1;

−19<J'(0)<−18.5;

15.4<||Delta_b(1)||<15.55;

||Delta_b(1)||−||Delta0||>0.4 and J(1)−J(0)>12;

4.1<||Delta_b(1)−Delta0−Delta_b'(0)||<4.25.

Consequently J has a minimum at an interior point of(0,1), and J''(t)>30 at some t in(0,1). These are statements along the specified real physical path, not stationarity or curvature claims in every shape direction. Neither endpoint is an equal-far-field pair. Passing the two width tests is not asserted sufficient for a resonant eigenspace or full physical matching.
'''
(p/'STATEMENT.md').write_text(statement,encoding='utf-8')

proof=(p/'PROOF.md').read_text(encoding='utf-8')
proof=proof.replace("the repaired endpoint's physical certificate below settles the specified path once complete.","the completed exact physical certificate settles the specified repaired path below.")
proof=proof.replace('Every numerical carrying claim is made only after those exact outward checks complete.','All exact outward checks have now completed successfully; ACTUAL_REPAIR_BOUNDS.json contains the enclosing integer numerators and true threshold comparisons.')
cut='\n## 7. Completed actual-field certificates and the path turnaround'
if cut in proof:proof=proof.split(cut)[0]
proof+=cut+'\n\n'
proof+='The four repair wall rows, the additional first-departure plus row, both all-angle integrations and the exact geometry/identity audit have completed. Every threshold check in assemble_repair_bounds.py is true, including both initial-departure checks. Exact interval endpoints are the stored integer numerators divided by2^256; the following rounded displays merely identify their scale.\n\n'
for name,v in a['actual'].items():
 proof+=f"{name}: display enclosure[{v['display_lo']:.16g},{v['display_hi']:.16g}].\n\n"
i=a['initial_failed_departure']
proof+=f"First-departure endpoint: display enclosure[{i['actual_norm']['display_lo']:.16g},{i['actual_norm']['display_hi']:.16g}]; actual norm increase display enclosure[{i['actual_increase']['display_lo']:.16g},{i['actual_increase']['display_hi']:.16g}]. Its initial negative slope remains a finite diagnostic here; only the repair's initial derivative has been promoted by a complete physical derivative certificate.\n\n"
proof+='For the repair, the exact comparisons give J\'(0)<−18.5 and J(1)−J(0)>12. Continuity on[0,1] gives a minimizer, strict initial descent excludes0, and J(1)>J(0) excludes1. Thus a minimum occurs in(0,1). The ordinary mean-value theorem gives t1 in(0,1) with J\'(t1)=J(1)−J(0)>12. Applying it to J\' on[0,t1] gives t2 in(0,t1) with J\'\'(t2)=(J\'(t1)−J\'(0))/t1>30.5, in particular>30. Section3 proved the required actual C2 dependence. This locates no particular t2 and asserts no global shape-space minimum.\n\n'
proof+='## 8. Scoped main theorem\n\n## statement\n\n'+statement.split('\n',2)[2]+'\n## proof\n\nSections1–2 prove the exact input, legal geometry, width witnesses and material cost. Section3 proves the full physical derivative and residual-to-field estimates, using the complete carrying foundations and the explicit repaired Hankel/complex-tube lemmas. Sections4 and7 supply the executed outward interval certificates and all threshold comparisons. The last paragraph of Section7 proves the interior-turnaround conclusion. This proves exactly the scoped statement, without resolving the original input.\n'
(p/'PROOF.md').write_text(proof,encoding='utf-8')

failed='''# Preserved hostile tests and first failed implications

The first direction and the sole compensating repair are both retained, with exact input coefficients, all computed derivative columns, raw finite solves and independent exact enclosure programs. No third shape direction or optimizer campaign was attempted. At the lead's later request exactly one additional finite solve at t=3/4 on the same repaired segment was run and separately saved.

First direction a: finite current half-J slope−4.144943828520049; finite t=.001 norm14.963269271462233; t=.5 norm14.952319328181538; endpoint norm15.200729775235006. The actual endpoint, now enclosed with whole-wall plus all-angle/PDE estimates, has norm>15.1 and norm increase>0.1. The first slope's negativity is only a finite diagnostic in this follow-through.

Repair b: finite current half-J slope−9.39694084046666; finite t=.001 norm14.96291889500173; t=.5 norm14.94163116897602; endpoint norm15.47721284557668; finite nonlinear remainder4.1638629513432575. Its actual initial J' is between−19 and−18.5, yet its actual endpoint norm increases by>0.4, its squared cost increases by>12, and its actual nonlinear remainder is between4.1 and4.25. Thus a stronger initial descent and the phase-sensitive j1 compensation do not repair this finite departure.

Both paths pass the ENTIRE legal coefficient-box test and have endpoint pole witnesses proving both directed widths>pi. The failed implication is that this necessary-width crossing plus negative current first variation yields a finite contraction. The exact data establish its failure for the tested repair. They do not exclude all other legal continuations beyond the width barrier.

The t=3/4 diagnostic has trial norm15.149237805370122, greater than the starting trial14.963545787465849, while its two axis widths are3.2 and3.36214675663511271. This one point is not a promising trial contraction. It has no additional whole-wall certificate in this packet. No conclusion excludes a contracting parameter elsewhere on the same segment.

The first packet's missing positive-amplitude identity was a carrying-text gap. It is repaired by ADDENDUM_FOUNDATION_REPAIR.md, with a complete all-n identity, complex radius/exponential estimates, Legendre ellipse estimate and Cauchy tails. The frozen packet was not edited or silently overwritten.

The first remaining physical arrow is control of the complete matching map beyond both necessary width thresholds sufficient to obtain or exclude a distinct exact equal-data endpoint. The present tested endpoints supply neither such endpoint nor such exclusion.
'''
(p/'FAILED_ATTEMPTS.md').write_text(failed,encoding='utf-8')

result='''# Bounded focus result

Verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY; history-aware after authorized first-round closure. Original all-obstacle problem: UNRESOLVED. Author calculations are not independent verifier acceptance.

The prescribed finite departure and its sole requested repair both pass the legal box and both necessary directed-width tests. Both fail as actual finite contractions. The first endpoint has actual norm>15.1 and increase>0.1. For the repair, actual J'(0) lies between−19 and−18.5, but the endpoint norm lies between15.4 and15.55, increases by>0.4, and squared cost increases by>12. Its actual nonlinear remainder lies between4.1 and4.25. The repair therefore has an interior one-parameter minimum and J''>30 somewhere. Every bound includes full own-wall feedback and all-angle error.

The exact endpoint axis widths are3.6 and3.38714675663511271 for the first path, and3.6 and3.18714675663511271 for the repair. Each additional maximum-material-speed cost is exactly1.6. Passing these necessary tests does not imply resonant matching. Protected balls, real analyticity, positive reach, support and connected exteriors persist along both whole paths.

ADDENDUM_FOUNDATION_REPAIR.md closes the first packet's identified Hankel/Cauchy foundation gap without editing the frozen packet. STATEMENT.md and PROOF.md contain the complete scoped claim and proof. ACTUAL_REPAIR_BOUNDS.json contains exact enclosing numerators and all true comparisons. FAILED_ATTEMPTS.md preserves both failures and the sole repair. All input, raw output, code and logs are retained.

The lead-requested single t=3/4 diagnostic on the same repair segment also increases in the finite trial norm (15.1492378054 versus14.9635457875). It is diagnostic only and does not rule out a useful interior point elsewhere. No third shape direction was attempted.

First open arrow: control the complete physical matching map beyond both necessary width thresholds sufficiently to obtain or exclude a distinct exact equal-data endpoint. No verifier, descendant/model session, Git/Goal/service or installation action occurred.
'''
(p/'RESULT.md').write_text(result,encoding='utf-8')

state={'terminal_verdict':'CHECKPOINT','RH_MODE':'RETHLAS_ONLY','exposure':'HISTORY_AWARE_AFTER_FIRST_ROUND_CLOSURE','original_status':'UNRESOLVED','claim_scope':'Exact two legal finite departures beyond both necessary width tests, complete physical endpoint failures and current repair derivative/remainder','first_open_arrow':'Control the full physical matching map beyond both width thresholds enough to obtain or exclude a distinct exact equal-data endpoint.','repair_count':1,'descendants':0,'verifier_calls':0,'frozen_initial_packet_modified':False,'exact_checks':a['checks'],'initial_endpoint_checks':{k:v for k,v in i.items() if k.startswith('check_')},'foundation_gap_repaired':'ADDENDUM_FOUNDATION_REPAIR.md','outputs':['STATEMENT.md','PROOF.md','RESULT.md','FAILED_ATTEMPTS.md','ACTUAL_REPAIR_BOUNDS.json','ASSEMBLED_FOCUS_REVIEW_PROOF.md']}
(p/'STATE_DELTA.json').write_text(json.dumps(state,indent=2),encoding='utf-8')
(p/'DEPENDENCY_GRAPH.mmd').write_text('''flowchart TD
  Original[Original exact input remains unresolved] --> Scoped[Scoped finite departure question]
  Frozen[Unchanged beta3 and base trial coefficients] --> Exact[Exact geometry and identity audit]
  Foundation[Complete old fixed-domain and multiplier proofs] --> Transfer[Current derivative and full PDE error transfer]
  Repair[New Hankel amplitude and complex tube addendum] --> Walls[Whole-wall rational Taylor certificates]
  Exact --> Walls
  Walls --> Transfer
  Angles[Exact all-angle trial integration] --> Bounds[Actual endpoint derivative and remainder enclosures]
  Transfer --> Bounds
  Exact --> Widths[Both endpoint directed widths exceed pi]
  Widths --> Failure[Both prescribed finite endpoints fail contraction]
  Bounds --> Failure
  Bounds --> Turn[Actual interior path minimum and positive curvature somewhere]
  Failure --> Open[Full physical matching beyond width barrier remains open]
''',encoding='utf-8')

# Small exact projections suffice for independent checking; originals remain intact.
fixture={}
for name in ['REPAIR_RESPONSE.json','DEPARTURE_RESPONSE.json']:
 d=rd(name)
 fixture[name]={'M':d['M'],'current_beta_strings':d['current_beta_strings'],'eta_rational':d['eta_rational'],'base':[{'coeffs':s['coeffs']} for s in d['base']],'selected_derivative_coeffs':d['selected_derivative_coeffs'],'rows':[{'beta_rational':d['rows'][-1]['beta_rational'],'shapes':[{'coeffs':s['coeffs']} for s in d['rows'][-1]['shapes']]}]}
fixture['CURRENT_WALL_CERTIFICATE_beta3_records']=json.loads((p.parent/'CURRENT_WALL_CERTIFICATE.json').read_text(encoding='utf-8'))['records'][2:]
(p/'CARRYING_INPUT_FIXTURE.json').write_text(json.dumps(fixture,separators=(',',':')),encoding='utf-8')

parts=['# Standalone carrying proof for the bounded focus departure\n\nThe original target remains unresolved. Every new numerical carrying statement is scoped below. The frozen first packet is preserved; its missing analytic majorant foundation is explicitly supplied.\n']
for label,path in [('EXACT SCOPED STATEMENT',p/'STATEMENT.md'),('COMPLETE FIXED-DOMAIN MULTIPLIER AND GEOMETRY FOUNDATIONS',p.parent/'CARRYING_FOUNDATIONS.md'),('COMPLETE FOUNDATION REPAIR',p/'ADDENDUM_FOUNDATION_REPAIR.md'),('NEW COMPLETE PHYSICAL PROOF',p/'PROOF.md')]:
 parts.append('\n\n# '+label+'\n\n'+path.read_text(encoding='utf-8'))
for name in ['interval_support.py','norm_support.py','repair_wall_certificate.py','base_wall_certificate_reproducer.py','initial_endpoint_certificate.py','repair_norm_certificate.py','initial_norm_certificate.py','assemble_repair_bounds.py']:
 parts.append('\n\n# Complete executable source: '+name+'\n\n```python\n'+(p/name).read_text(encoding='utf-8')+'\n```\n')
parts.append('\n\n# Exact input fixture projection\n\nThe following exact rational strings are a checked projection of the preserved complete input files. Only unused diagnostics and unselected derivative columns are omitted. The base wall records are the unchanged beta3 endpoint certificates from the frozen first packet, whose proof is the same whole-wall algorithm supplied here. The coefficients and geometry exactly match by GEOMETRY_AUDIT.json.\n\n```json\n'+(p/'CARRYING_INPUT_FIXTURE.json').read_text(encoding='utf-8')+'\n```\n')
for name in ['GEOMETRY_AUDIT.json','REPAIR_WALL_CERTIFICATE.json','INITIAL_ENDPOINT_PLUS_CERTIFICATE.json','REPAIR_NORM_CERTIFICATE.json','INITIAL_NORM_CERTIFICATE.json','ACTUAL_REPAIR_BOUNDS.json']:
 parts.append('\n\n# Exact output: '+name+'\n\n```json\n'+(p/name).read_text(encoding='utf-8')+'\n```\n')
parts.append('\n\n# Final scoped theorem and conclusion\n\n'+statement+'\nThe full preceding proof, finite rational code and exact interval outputs prove this statement only. No original equal-data counterpair or all-class uniqueness theorem is asserted.\n')
(p/'ASSEMBLED_FOCUS_REVIEW_PROOF.md').write_text(''.join(parts),encoding='utf-8')

repro='''# Reproduction and immutable dependency boundary

Use C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe. No installation is needed.

Within this directory run geometry_audit.py, repair_wall_certificate.py, initial_endpoint_certificate.py, repair_norm_certificate.py, initial_norm_certificate.py, assemble_repair_bounds.py, then finalize_packet.py. The wall runs take several minutes. All carrying arithmetic after finite trial selection is integer/rational standard-library code with explicit analytic remainders. Re-running floating-point departure_response.py or repair_response.py is unnecessary for validating the stored exact trial fields; they document how the selectors were obtained.

Original complete raw inputs are DEPARTURE_RESPONSE.json and REPAIR_RESPONSE.json. CARRYING_INPUT_FIXTURE.json is an exact projection that retains every trial coefficient, geometry coefficient and selected derivative used in the proof. No rounded display substitutes for its rational strings or the output integer numerators.

Read-only dependencies are the frozen A1 CARRYING_FOUNDATIONS.md, CURRENT_RESPONSE.json, CURRENT_WALL_CERTIFICATE.json and earlier input/source paths documented in the selector and geometry-audit source. The addendum closes the explicitly identified missing majorant proof. The standalone assembled proof embeds the complete relevant foundations, new proof, exact projected data, arithmetic/certificate source and outputs. base_wall_certificate_reproducer.py is an optional complete rerun of the unchanged beta3 base certificate using the same new wall kernel and retained exact base coefficients; it is provided for reproduction, not claimed as an additional executed run. C2 supplies only the interpretation of the necessary width tests, not any numerical premise in the new exact pole calculation.

The checksum file covers every top-level focus artifact except itself. Running finalize_packet.py again regenerates derived reporting files, so regenerate the checksum file afterward. First-round A1 files are never rewritten.
'''
(p/'REPRO.md').write_text(repro,encoding='utf-8')
workspace=p.parents[6]
dependencies=[]
for file,purpose in [(workspace/'data/c018_original/C018_NATIVE_LEAD_001.md','Original exact problem, remains unresolved'),(p.parent/'CARRYING_FOUNDATIONS.md','Complete fixed-domain outgoing geometry and multiplier proofs'),(p.parent/'CURRENT_RESPONSE.json','Unchanged beta3 geometry and exact current trial coefficients'),(p.parent/'CURRENT_WALL_CERTIFICATE.json','Unchanged completed beta3 whole-wall certificate records'),(p.parent/'current_response.py','Finite selector functions only, not numerical proof premises'),(p.parent.parents[2]/'phase_074/updated_finite_response.py','Finite selector helpers only'),(p.parent.parent/'C2/PROOF.md','Authorized post-closure interpretation of necessary width tests')]:
 dependencies.append({'path':str(file.relative_to(workspace)).replace('\\','/'),'sha256':hashlib.sha256(file.read_bytes()).hexdigest(),'purpose':purpose})
(p/'DEPENDENCIES.json').write_text(json.dumps(dependencies,indent=2),encoding='utf-8')
hashes=[]
for file in sorted(p.iterdir()):
 if file.is_file() and file.name!='CHECKSUMS.sha256':hashes.append(hashlib.sha256(file.read_bytes()).hexdigest()+'  '+file.name)
(p/'CHECKSUMS.sha256').write_text('\n'.join(hashes)+'\n',encoding='utf-8')
print(json.dumps({'checks':'all passed','assembled_bytes':(p/'ASSEMBLED_FOCUS_REVIEW_PROOF.md').stat().st_size,'file_count':len(hashes),'verdict':'CHECKPOINT'},indent=2))
