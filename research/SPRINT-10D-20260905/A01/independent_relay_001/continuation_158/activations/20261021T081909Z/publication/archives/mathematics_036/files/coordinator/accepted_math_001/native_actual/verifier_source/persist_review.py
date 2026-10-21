"""Persist the native verifier's reasoning, in submitted proof order."""
from audit_local import ROOT, OUT, MEM, record
import json

items=[
('Statement and dependency boundary',[
 'The target is the original quartic sublevel set and its homothetic copies, with identical coefficient-one incident waves and the complete complex far-field functions.',
 'Quantifiers retain all six signed coordinate axes, every 0<rho<1 and every 0<k<=20. The pairing and distance assertions are pointwise in these parameters.',
 'Arithmetic assumptions concern binary64 basic operations, sqrt, gradual underflow, classical real dot products/FMA and exact integer/Fraction operations. Compiler, hardware and Lean attestation are expressly outside the theorem.',
 'Old C155/C157 verdicts are not logical premises of this audit. Their actual carrying arguments and the current source graphs were inspected.',
 'The supplied generation contains the current mathematical evidence. Missing archival packaging records are separated from the mathematical implication for these actual bytes.'
 ]),
('Carried C155: quartic geometry and analytic rotation family',[
 'The original radial quartic equation has the positive branch used in the proof; the circumscribed and inscribed radii concern the original body.',
 'The degree-four trigonometric Bernstein estimate controls complex rotation of the actual quartic radial graph, rather than a substituted obstacle.',
 'The stated rotation strip and chord estimates keep the complex distance square root on one holomorphic branch and keep all singular denominators separated.',
 'The geometric maps H_z and the co-rotated F_z are distinguished. In particular the incident trace is evaluated at H_z; it is not replaced by an incorrectly rotated fixed incident function.',
 'Real-rotation covariance is used only where the real change of variables and Jacobian are legitimate.'
 ]),
('Carried C155: actual boundary operator and density',[
 'The operator is I/2 plus the stated weakly singular compact term on the fixed L2 sphere space; its pulled-back surface density includes the Jacobian.',
 'Cutoff, Schur estimates and finite-rank approximation yield Schatten class p>2 and the required S3 holomorphy on the strip.',
 'Real rotations give unitary conjugation. The regularized determinant is constant on the real interval and then throughout the connected strip by the identity theorem.',
 'Nonvanishing of this determinant gives invertibility throughout the strip; this is stronger than an unsupported local perturbation argument.',
 'The det3 regularizing factor is entire. No logarithmic power series valid only at operator norm below one is used globally.',
 'The bilinear transpose equation for the weighted density is consistent with the representation and yields the asserted holomorphic actual-density continuation.'
 ]),
('Carried C155: all-order harmonic estimate and full outgoing tail',[
 'The rotational averaging estimates control the complete harmonic row, with all m present, including the square-root multiplicity factor.',
 'The bound b0<125/147 is strict. Thus rho<=rho_new=(147/125)r_c still gives rho*b0<r_c at the stated endpoint.',
 'The finite spherical Hankel formula, coefficient ratios and Wronskian normalization agree with the source definitions; the outgoing branch is used.',
 'The estimate is for the actual density, and the geometric tail includes the entire infinite harmonic expansion rather than a fixed truncation.',
 'Both double-layer and single-layer terms are retained when continuing the field inward to the permitted sphere.'
 ]),
('Carried C155: same-branch escape and ratio exclusion',[
 'The real boundary zero provides the analytic germ on the complexified quartic branch.',
 'The continuation path remains on that branch and in the previously established holomorphy domain; it is not an arbitrary complex solution of the quartic equation.',
 'Along the specified escape the incident exponential grows, whereas the full represented outgoing field has the proved algebraic bound.',
 'This contradiction establishes the small-ratio exclusion for the same physical incident field, including its closed endpoint and the stated incidence scope.'
 ]),
('Carried C155/C154: collision symmetry projection and energy',[
 'A far-field collision gives equality in the exterior by Rellich and unique continuation, hence a shell Dirichlet solution.',
 'The particular projected component is nonzero: otherwise the corresponding nonzero entire incident difference would be outgoing, contradicting exterior uniqueness.',
 'The even symmetry and coordinate difference remove harmonic degrees zero and one from this component after the specified zero extension; they do not remove those degrees from arbitrary shell functions.',
 'The angular Rayleigh contribution is at least six. The radial Dirichlet inequality supplies pi squared divided by the radial thickness squared.',
 'The strict radial comparison, with equality possible only on a set of directions of measure zero, yields k^2 R^2>pi^2/(1-rho)^2+6 under collision.',
 'The low-frequency exclusion combines this necessary condition with the small-ratio theorem and retains the k_new endpoint.'
 ]),
('Carried C157: original closed box only',[
 'The author proof and submitted appendix preserve rho in [19/25,77/100] and k in [16,65/4]. No changed C158 coefficients, graph or frequency range inherit the C157 estimate.',
 'The supplied frequency source field has degree five in its coefficients and a separate finite frequency expansion used solely for residual certification.',
 'Its surface geometry, analytic continuation, interpolation, weighted integration, value tail and derivative tail establish a continuous H1 residual, rather than a sampled maximum alone.',
 'The corrected point audit uses the full weighted reduction with its absolute operation count. The old audit 002 is superseded.',
 'Independent reconstruction checked all 192 recorded surface stripes and all 32 stored point rectangles. The rounded final C157 l1 reduction fits strictly within the adopted DCT error slack.',
 'The exact G,T,error and margin equal the stored full-box values; the strict physical margin is greater than 701/1000.',
 'Some historical archival driver/benchmark files are absent from this supplied subset; the old archival combiner was not claimed to have been replayed. The direct A158 proof below does not require the C157 physical-box result.'
 ]),
('Primary-paper identity and its applied scope',[
 'Spence et al. define the multiplier using the radial derivative, -i*kappa times the field and the dimension-three field/radius term.',
 'Their integrated identity on a smooth truncation gives the stated nonnegative bulk integral and boundary expression. The truncation avoids the origin.',
 'The outgoing expansion makes the outer sphere contribution tend to zero.',
 'The exterior inner normal is the negative of the obstacle normal, which fixes the sign of the boundary quadratic form.',
 'The proof uses the identity to bound a genuine exterior PDE solution. It does not substitute a fitted matrix inverse for a PDE estimate.'
 ]),
('Complete shared quartic geometry: real geometry',[
 'The inequalities for sum x_j^4 give B_rstar contained in K contained in B_R. The positive diagonal Hessian and nonzero boundary gradient give strict convexity and smoothness.',
 'The inner-ball support inequality yields y dot nu>=rstar; divergence and the enclosing ball yield area below (17/5)^2.',
 'Convexity supplies the lower distance from a source in alpha K to the boundary, and the radius bound supplies the upper distance.',
 'The six maximal-coordinate charts cover the actual surface. Overlap seams have surface measure zero and remain included by continuity.',
 'Projection perpendicular to the radial chart vector yields the minimum metric singular value R/3.',
 'Implicit differentiation gives s_u=-s*u*c. The inequality b*u^2<=2*a gives b*c<=2 and hence each real chart derivative norm below .787.',
 'The resulting .787 squared bound is for the true chart area Jacobian.'
 ]),
('Complete shared quartic geometry: one-coordinate holomorphy',[
 'The scaled quartic coefficient perturbations follow from the binomial expansion and the stated uniform bounds on the real positive root.',
 'On the .07 root circle the unperturbed lower bound strictly exceeds the coefficient perturbation bound; the exact rational checks confirm the positive gap.',
 'The other three roots are outside the circle, so Rouche gives one simple root and local holomorphy.',
 'The discs centered on the real interval patch by agreement with the positive branch and the identity theorem, including chart endpoints.',
 'The derived bounds on s, displacement, F_s and F_u give |y-y0|<.105 and each complex chart derivative norm below four.',
 'These are one-coordinate slice bounds, not an unsupported simultaneous polydisc estimate.'
 ]),
('Complete shared quartic geometry: complex source distances',[
 'For a real base displacement and complex perturbation, completing the square gives Re r^2>r0^2/2-eps^2.',
 'Each actual source class satisfies the strict Dc squared lower bound, so the positive-real square root is holomorphic and does not vanish.',
 'The algebraic identity for the imaginary part of a complex square root gives |Im r|<=|Im displacement|.',
 'Differentiating r^2 yields the asserted derivative bound. The scalar majorant decreases with r0, so its maximum is attained at the lower distance bound.'
 ]),
('Ellipse and integration bridge',[
 'The parameter-two ellipse about a halfwidth 1/16 panel lies within 3/64 of the real panel. The end-cap distance is h*(5/4-cos theta), so the real endpoint discs also cover the caps.',
 'Laurent coefficient bounds and Gauss-node aliasing give the stated one-dimensional interpolation error.',
 'The exact squared-cardinal identity and Cauchy-Schwarz give Lambda_40<9.',
 'Tensor telescoping requires only one complex coordinate at a time and gives 80*M*2^-40.',
 'A squared modulus of a degree-39 tensor interpolant has degree at most 78 separately. The 40-node product Gauss-Chebyshev rule is exact for its weighted integral.',
 'The Chebyshev weight is at least one, and the physical Jacobian is bounded separately; hence the discrete weighted estimate controls the ordinary physical integral.'
 ]),
('Exact PDE fields and residual polynomials',[
 'Every frozen source is strictly inside K. A finite sum of outgoing fundamental solutions plus exp(i*kappa*y1) is therefore an exact exterior total Helmholtz field with incident coefficient one.',
 'Frequency-polynomial coefficients are constant under spatial differentiation; there is no extra spatial PDE residual.',
 'Only the boundary trace expansion is truncated. The underlying PDE field remains the full exponential kernel.',
 'Differentiating B_q retains the q=0 amplitude derivative, and differentiating I_q retains the previous-q incident term.',
 'The positive exponential tail inequality follows by comparing (Q+1+m)! to (Q+1)!*m!. Differentiating the omitted powers produces h*L_(Q-1), giving the stated direct derivative-tail bound.',
 'The exact positive-series exponential majorant includes its geometric remainder and is used only for its checked argument range.'
 ]),
('Power-to-Chebyshev conversion and complex polynomial suprema',[
 'Expanding cos(theta)^l into exponentials gives the stated dyadic conversion coefficients, with the different zero-mode factor retained.',
 'For degrees through 23 the entries are exact nonnegative dyadics and each row sums to one; exact Fraction checks reproduce this.',
 'The sum of real and imaginary absolute Chebyshev coefficients bounds the entire polynomial over every real zeta in [-1,1].',
 'The complex spatial majorants include the full coefficient-modulus sum, kernel amplitude, exp(c*eps), all finite powers and differentiated powers.',
 'The resulting M0,M1 separately bound the polynomial and its chart derivatives, so no derivative of a value interpolation error is substituted.'
 ]),
('Input-node and DCT-entry errors',[
 'Machin alternating rational brackets control PI and PI/2; every reciprocal factorial conversion is checked against its exact rational.',
 'The explicit reduction and Horner graph, its gamma bound and Taylor remainder give sincos error below 2^-40 on the checked phase range.',
 'The integer quadrant can choose either adjacent value at a tie because the actual reduced argument bound, rather than a particular tie choice, is used.',
 'Gauss node phase error, cosine error, exact panel centers, scaling and final addition give the surface input allowance 2^-44+2^-51.',
 'Point rho constants are explicitly converted from Fractions, while kappa centers and halfwidths are exact dyadics; the complete affine graphs fit within 2^-42 for each point input.',
 'The DCT phase multiplication and scale give an entry error below 2^-41 relative to the exact cosine matrix. Exact orthogonality is not attributed to the computed matrix.'
 ]),
('Arithmetic invariants: scalar Ball operations',[
 'The interval represents the intended exact value and its separate radius bounds the computed error; upward quantization of radii preserves the invariant.',
 'Addition and multiplication include inherited errors, cross products, relative rounding and absolute underflow.',
 'Division uses b_min>e_b, and sqrt uses the difference-of-squares denominator with exact rational lower square-root brackets.',
 'Each clip narrows only a proved exact range, leaves the computation error intact and is not a change to actual floating output.',
 'The actual audits execute the required division and sqrt positivity checks.'
 ]),
('Arithmetic invariants: orbit-summed surface graph',[
 'Actual coefficients are identical within each group of eight; the evaluator sums kernels and multiplies by the per-source group representative, not by an already multiplied group total.',
 'The eight-term sum error and 562-term dot error include every product/addition path with arbitrary association or FMA and do not assume cancellation.',
 'The audit follows the real/imaginary combinations, frequency convolution, incident terms and each chart derivative.',
 'The degree-23 conversion uses length-24 dot bounds and then separately pays the absolute component sums and l1 reduction.',
 'The source-coordinate clips and each family-specific distance clip follow from exact source tests. Old J/Q docstrings do not determine the executed constants.'
 ]),
('Arithmetic invariants: point Horner and two-stage DCT',[
 'The point graph evaluates the full kernel and the actual degree-nine coefficient polynomial, with two square roots in rstar and both input errors paid.',
 'The summed Horner recurrence includes the zeta input error, product rounding, coefficient additions and N absolute underflow terms per stage.',
 'The full weighted real reduction uses gamma_(2N+3) and the 4N+10 absolute operation allowance; the incident one addition is separately included.',
 'The exact first-transform size bound follows from the required computed-node modulus below two.',
 'Both transform stages include DCT matrix entry errors and dot rounding. The node-to-coefficient l1 amplification is at most 961.',
 'The stored coefficient lower bound is reconstructed with Fractions on every point rectangle, after all node, DCT and interpolation errors.'
 ]),
('Exact observation geometry',[
 'The witness x0=rstar*e2 lies on the actual quartic boundary.',
 'The coordinate support bound z2<alpha*rstar gives the stronger real observation distance .353; the enclosing norm gives the upper bound 1.717.',
 'Complex rho discs of radius .03 avoid zero and move the witness by less than .044; the squared-distance lower bound gives complex modulus greater than .245.',
 'The exp((c+.5)*.044) bound is below three throughout all six families.',
 'For complex kappa with rho real the distance remains real, and the source coefficient polynomials acquire exactly the stated 1.06-to-the-j growth factor.'
 ]),
('Continuous spatial interpolation and symmetry assembly',[
 'The actual grid is 16 panels per full chart coordinate with 40 nodes per coordinate on each executed patch.',
 'The two incidence-coordinate faces use transverse sign symmetry with multiplicity four. The transverse maximal-coordinate domain uses multiplicity eight.',
 'These images cover all six faces with disjoint interiors. A transformation that swaps chart derivatives preserves their squared pair norm.',
 'No symmetry reversing the incident coordinate is used to reduce the e1 surface data.',
 'All 256 patch indices, multiplicities and stored dyadic maxima are reconstructed for every family.',
 'Minkowski, the physical area bound and the inverse chart metric yield the stated G and T formulas, including value and derivative interpolation and frequency tails.'
 ]),
('Six source families and separately paid budgets',[
 'Each actual input has 4496 sources in 562 exact eight-source orbits and ten coefficient rows.',
 'Families 11,12,13,14,16 use alpha=.750001,D=.196,Dc=.09. Family 15 uses its actual shifted dictionary with alpha=.700001,D=.235,Dc=.128.',
 'All source inclusions, strict distance comparisons and coefficient budgets are checked using actual dyadics and exact integer/Fraction operations.',
 'The coefficient-modulus bounds use strict dyadic square-root upper brackets, not a sampled norm.',
 'Each family has its own M0,M1,V,W and operation allowances; no old fit, inverse or condition number is used as a proof premise.',
 'The 42 graph identities check the declared substitutions, including the distinct source geometry for family 15.'
 ]),
('Continuous observation rectangles',[
 'The real trace has the explicit holomorphic extension made from real coefficient polynomials times cos and sin, divided by the chosen complex distance.',
 'The Mr and Mk bounds hold on separate complex slices with the other parameter real.',
 'Eight rho intervals of width 1/96 and 32 kappa intervals of width 1/32 cover each full closed rectangle.',
 'The rho ellipse parameter six and kappa ellipse parameter three fit inside the stated discs.',
 'Telescoping in the specified order gives EP=E_k+Lambda_16*E_r with Lambda_16<6; simultaneous complex parameters are not required.',
 'All 256 DCT coefficient matrices and rectangle index sets are reconstructed per family, including endpoints and seams.'
 ]),
('Actual budget tables',[
 'The exact analytic and operation audits for every family reproduce the submitted rational outputs.',
 'The displayed decimal upper bounds are diagnostic outward values; sign decisions use the exact Fractions.',
 'The larger family-15 coefficient budget is paired with its own deeper-source geometry and charged through its own continuous and arithmetic bounds.',
 'Runtime version metadata is not treated as proof of arithmetic conformance.'
 ]),
('Reduction to a closed physical rectangle',[
 'The cubic is strictly increasing above five; the exact sign evaluations bracket s_star and give rho_new>1881/2500>3/4.',
 'The rational pi and R bounds imply k_new>29/2.',
 'For rho>=5/6 and k<=20 the necessary collision energy condition is contradicted strictly.',
 'Thus the remaining physical parameters lie in the closed rectangle [3/4,5/6] times [29/2,20]; endpoints are not discarded.',
 'Scaling preserves the unit incident amplitude and maps kappa=rho*k. The rectangular envelope does not replace the true slanted image.'
 ]),
('Full-Green transfer: normal derivative estimate',[
 'Expanding the multiplier boundary term with the exterior inner normal gives the stated Q, including the positive h*kappa squared term.',
 'Tangential and normal derivatives are orthogonal on the real boundary, giving rstar*X^2<=2*B*X+R*T^2 after dropping only a nonnegative term.',
 'Solving the quadratic and using the stated radius/frequency bounds gives X<=39*G+(17/5)*T.',
 'The zero-error case follows directly from the quadratic; a strict inequality is not incorrectly asserted there.'
 ]),
('Full-Green transfer: actual surface kernel integrals',[
 'The radial area density is r(theta)^3/(y dot nu)<.9 for the true quartic surface.',
 'For z=x/rho the lower bound Z>.943 and R<.89 give the squared-distance majorant a+b*(1-mu), with positive a and b.',
 'Integrating this bound with the real radial area density yields I2<28 and I4<1400. The logarithmic comparison is justified by a positive exponential partial series.',
 'The normal derivative kernel includes both kappa/r and 1/r^2 terms; its norm is below eleven, and the single-layer norm is below 9/20.',
 'The exterior representation w=Dg-Sq therefore yields |w(z)|<=29*G+(8/5)*T on the full required scope.'
 ]),
('Executed physical certificates',[
 'For each band, subtract the proved exterior PDE error from the continuous finite-field real lower bound, comparing both fields with the same unique physical solution.',
 'All six full physical JSON objects reconstruct exactly; each rational margin is strictly positive.',
 'The smallest displayed lower margin is .3037559656 for center 15, and the exact margin exceeds that value.',
 'The full rho range [3/4,5/6] is included for every closed band.',
 'The verifier additionally reevaluated 18 full surface patches and 18 full observation rectangles across all six families. Their recorded results match bit for bit. This is a partial, not all-node, floating replay.'
 ]),
('Physical closure: trace equivalence and scaling',[
 'The difference U_D-U_K is outgoing because the same incident terms cancel.',
 'Zero far field implies zero exterior difference by Rellich and unique continuation; zero outer trace implies the same conclusion by exterior Dirichlet uniqueness.',
 'Thus a nonzero outer trace is equivalent to inequality of the complete far-field functions, without excluding shell or obstacle eigenfrequencies.',
 'The scaled total field solves the D_rho problem with incident exp(i*k*x1), not a rescaled-amplitude wave.',
 'The witness value on the actual outer wall therefore certifies the original physical trace.'
 ]),
('Physical closure: exact pairing and complete trace-image distance',[
 'Green on the bounded shell gives zero imaginary outer flux of U_D because the inner Dirichlet factor is zero.',
 'Green on the truncated exterior for the outgoing difference, with normal -nu on its inner boundary, gives positive imaginary outer-wall flux k times the full far-field norm squared.',
 'Subtracting produces Im integral conjugate(f)*g=-k*||DeltaF||^2 with no extra 4*pi factor in the specified normalization.',
 'For every member of the complete shell Dirichlet eigenspace, Green second identity gives orthogonality of f to its outer normal trace.',
 'Taking the imaginary part and using Cauchy-Schwarz gives the asserted distance lower bound for every trace-image member and hence for the infimum.',
 'Nonzero continuous f has positive L2 norm; the far field is smooth, so inequality of the full functions gives positive L2 difference norm.',
 'No simplicity, selected eigenmode, resonance deletion or common positive global bound is introduced.'
 ]),
('Physical closure: signed-axis covariance',[
 'Signed real coordinate permutations preserve K and D_rho, the Laplacian, zero boundary data and the outgoing radiation condition.',
 'The transformed incident plane wave has direction S*d and still coefficient one.',
 'Exterior uniqueness gives the field and complete far-field covariance formulas.',
 'Mapping e1 to each signed coordinate axis transfers separation to exactly the six specified experiments, without complex conjugation.'
 ]),
('Complete exact coverage: original Cartesian partition',[
 'The sorted rational breakpoints and consecutive closed intervals give exactly 1122 distinct product cells whose union is the full reduced rectangle.',
 'The area check is supplementary to the exact index-set comparison.',
 'On a positive-coordinate cell [a,b] times [c,d], the product image is exactly [a*c,b*d] by monotonicity and connectedness.',
 'All 44 ratio leaves, 531 energy leaves and six original C157 leaves meet their precise respective hypotheses.',
 'A zero rational energy gap still gives a strict true exclusion because the pi and R comparisons are strict.',
 'The other 541 leaves are retained, with product envelope [54549/5000,247/15]; failing an exclusion test is not used as evidence for collision.'
 ]),
('Complete exact coverage: closed-band unions',[
 'The six consecutive closed bands have union [21/2,33/2] and include every unpaid product interval.',
 'The full rho scope and transfer frequency limit apply to every used band.',
 'Every cell intersection is reconstructed exactly and the sorted union reaches the right endpoint without a positive gap.',
 'A finite minimum of positive band margins gives a positive leaf margin.',
 'Different adjacent candidate coefficients need not agree: each certificate bounds the same unique physical solution, so no piecewise PDE field is glued.',
 'The exact ledger reconstructs with all 541 new responsibilities paid and zero unpaid leaves.'
 ]),
('Direct whole-target rectangular coverage cross-check',[
 'For k<=20, k^2*R^2<320. For rho>=33/40, the collision-energy right side exceeds 401734/1225>320, including rho=33/40 and k=20.',
 'Combined with the small-ratio and low-frequency C155 exclusions, remaining parameters lie in [3/4,33/40] times [29/2,20].',
 'Their frequency products lie in [87/8,33/2], which is contained in the full six-band union.',
 'This rho interval lies inside every certificate rectangle and 33/2<50/3 respects the transfer bound.',
 'Thus C155 plus the six new bands alone prove the full e1 target, with all boundaries included, independently of the C157 physical-box result.'
 ]),
('Reproduction scope and main A158 theorem',[
 'Six exact physical reconstructions, 25 exact audit/reduction/coverage reconstructions, and the independent C157 core assembly completed in fresh verifier-owned copies.',
 'The sampled floating replay covers 28800 surface nodes and 4608 point nodes; it supplies additional reproducibility evidence but is not the continuous proof or a full-node replay.',
 'The continuous and arithmetic arguments, not the spot replay, bridge all stored node data to every surface point and every frequency/observation rectangle.',
 'The main theorem follows through either the exact ledger or the direct rectangular route, then trace equivalence, six-axis covariance and the shell identities.',
 'No mathematical error or unresolved mathematical gap was found in the claimed implication under the explicit arithmetic premises and supplied frozen data.',
 'First unsupported mathematical implication: none identified. Root adjudication/publication and implementation-conformance attestation are not claimed by this verification.'
 ])]

for n,(loc,steps) in enumerate(items,1):
    record('statement_checks',{'index':n,'location':loc,'status':'checked','deductions':[{'step':j,'finding':s,'status':'supported'} for j,s in enumerate(steps,1)],'critical_errors':[],'gaps':[]})

refs=[
 {'location':'Spence et al., Lemmas 2.2, 2.4, 2.5 and carried coercivity use','source':'https://people.bath.ac.uk/eas25/scom.pdf','local_source':'data/c158.refs/external/scom.pdf and scom.txt','match':'Primary definitions, multiplier identity, outgoing sphere limit, normal conventions and the relevant local proofs match. The present domain is smooth and strictly star-shaped, and truncations avoid the origin. Both Green terms are retained.','arxiv_search':'Attempted first with the full used statement; connector denied the call because approval is required and policy is never. No nonexistent-reference inference was drawn.','fallback':'Built-in web search and primary PDF, compared with supplied primary text.','critical_errors':[],'gaps':[]},
 {'location':'C155: trigonometric Bernstein inequality and Riesz interpolation formula','source':'https://arxiv.org/pdf/1903.10801','match':'Queffelec and Zarouf, Bernstein inequalities for polynomials, Theorems 1.1 and 1.2: degree-n trigonometric derivative bound n times the real supremum and the exact Riesz coefficients. The finite-dimensional Hilbert-valued extension follows by duality. Degree four and the complex rotation use fit the hypotheses.','arxiv_search':'Attempted first with the full cited statement; connector approval block.','fallback':'Built-in web search, primary arXiv PDF.','critical_errors':[],'gaps':[]},
 {'location':'C155: regularized determinant det3','source':'https://arxiv.org/html/2202.12923v2','match':'Koutsonikos-Kouloumpis and Lesch: det_m for Schatten-class operators is defined by the entire regularizing factor, is entire in scalar parameter and its zeros detect noninvertibility. Lemma 5 logarithmic series has the additional norm<1 hypothesis; that local series is not applied globally in the supplied proof. The supplied finite-rank/Schur argument uses the valid entire definition.','arxiv_search':'Attempted first with the full cited statement; connector approval block.','fallback':'Built-in web search, primary arXiv full text.','critical_errors':[],'gaps':[]},
 {'location':'C155: spherical Bessel/Hankel finite expansion and Wronskian','sources':['https://dlmf.nist.gov/10.47','https://dlmf.nist.gov/10.49','https://dlmf.nist.gov/10.50'],'match':'Definitions use outgoing h_l^(1); finite Hankel coefficients and the j_l,y_l Wronskian give W(j_l,h_l^(1))=i/z^2. Normalization agrees with the supplied tail and coefficient identities.','method':'Primary DLMF equations checked; these are reference-work formulas rather than external-paper theorem retrieval.','critical_errors':[],'gaps':[]},
 {'location':'Elementary analytic/PDE tools and supplied carried theorems','match':'Green identities, smooth exterior uniqueness, Rellich, unique continuation, Cauchy estimates, Rouche, finite cosine orthogonality and exact series comparisons were checked at their actual applications. The supplied C155 and C157 proofs were read as dependencies, rather than accepted from their old verdict metadata.','critical_errors':[],'gaps':[]}
]
for r in refs: record('reference_checks',r)
record('failed_checks',{'location':'independent C157 core reconstruction, initial equality check','classification':'verifier-check assumption corrected; not a mathematical error','issue':'The first reconstruction incorrectly expected the saved certified bound to have been formed from an exact coefficient l1 reduction. C157 saved a floating raw_lower with the final reduction paid in its DCT allowance.','resolution':'Reconstructed all 32 exact coefficient sums and verified the raw reduction discrepancy plus actual audited DCT error is strictly below the adopted 1e-7 allowance; all saved lower bounds and physical G,T,margin then reconstructed.','resolved':True})
record('events',{'event':'native_sequential_and_reference_checks_persisted','statement_items':len(items),'deduction_checks':sum(len(s) for _,s in items),'reference_items':len(refs),'critical_errors':0,'gaps':0,'helpers_used':0})

lines=['# A158 independent sequential verification','','RH_MODE = AUDIT_RH. History visibility: submitted proof and supplied frozen evidence only. No model helper was invoked. Configured model/effort: gpt-6-astra / ultra.','','The following records follow the submitted mathematical order. Substeps record the checked deductions; executed exact checks and raw replay logs accompany this file.','']
for n,(loc,steps) in enumerate(items,1):
    lines.extend([f'## {n}. {loc}',''])
    lines.extend(f'{j}. {s}' for j,s in enumerate(steps,1))
    lines.append('')
lines.extend(['## Reference checks',''])
for r in refs:
    lines.append(f"- **{r['location']}**: {r['match']}")
    if 'source' in r: lines.append(f"  Primary source: {r['source']}")
    if 'sources' in r: lines.append('  Primary sources: '+', '.join(r['sources']))
    if 'arxiv_search' in r: lines.append('  '+r['arxiv_search'])
    lines.append('')
(OUT/'SEQUENTIAL_REVIEW.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({'statement_items':len(items),'deduction_checks':sum(len(s) for _,s in items),'reference_items':len(refs)}))
