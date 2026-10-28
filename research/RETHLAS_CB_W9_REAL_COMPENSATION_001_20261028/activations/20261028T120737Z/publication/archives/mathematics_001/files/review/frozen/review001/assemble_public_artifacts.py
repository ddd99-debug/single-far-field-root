"""Serialize this reviewer's one completed PUBLIC assessment; no native service.

This is an artifact writer and elementary rational/byte checker, not a model,
proof verifier, PDE solver, registration client, or second mathematical review.
Run from this workspace: python results/W9_PUBLIC_REVIEW/assemble_public_artifacts.py
"""
import hashlib
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_json(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

baseline = {p.relative_to(ROOT).as_posix(): digest(p) for p in (ROOT / 'input').rglob('*') if p.is_file()}
bindings = json.loads((ROOT / 'input/frozen/SOURCE_BINDINGS.json').read_text(encoding='utf-8-sig'))
binding_checks = []
for b in bindings:
    p = ROOT / 'input/sources' / b['local_alias']
    binding_checks.append(dict(local_alias=b['local_alias'], ref=b['ref'], original_path=b['path'],
                               expected_sha256=b['sha256'], actual_sha256=digest(p),
                               actual_bytes=p.stat().st_size,
                               matches=digest(p) == b['sha256'] and p.stat().st_size == b['bytes']))
assert len(binding_checks) == 31 and all(b['matches'] for b in binding_checks)

hash_paths = ['input/frozen/MATHEMATICAL_STATEMENT.md', 'input/frozen/PROOF.md']
hash_paths += [f'input/frozen/authors/author_{i:03d}/{name}.md' for i in (1, 2)
               for name in ('MATHEMATICAL_STATEMENT', 'PROOF')]
hashes = {p: baseline[p] for p in hash_paths}
assert hashes[hash_paths[0]] == '4e2a1fa2a534ef35ad35d0ccf62518713a5f0ed4257e312fd636c6f9f45923fe'
assert hashes[hash_paths[1]] == 'f1a376684a6a7b71943b04c840826799f4b722d941b727bd9721c60d58b5e756'

gap = {
    'id': 'G1',
    'location': 'input/frozen/PROOF.md:464; author_002 PROOF.md:173, P5 immediately after (P5.1)',
    'issue': "The current proof says that inserting the lift sources 'exhibits the nonzero root-support body/moment terms'. The calculation establishes the terms in the identity, but does not establish nonvanishing of those corrections for the frozen instance/direction. Neither a sign, a nonzero integral nor a lower bound is supplied. Author_001 PROOF.md:240 (assembled PROOF.md:247) explicitly says these terms have NOT been proved nonzero at the frozen instance. That qualification does not delete the different assertion in the other current proof.",
    'classification': 'unsupported stronger supporting assertion; missing evidence, not an established false value',
    'first_unsupported_implication': 'Nonzero lift source / absence of a support-based vanishing argument -> nonzero integrated root-control body or moment correction.',
    'reconstruction': "With H_li=integral sigma_l V.grad(w_i) and K_l=integral sigma_l V.grad(U), the valid identities are Z'=C_wall-H^T Z-ZH and q=q_wall-ZK. Nonzero Z sigma does not imply H^T Z+ZH or ZK is nonzero. The allowed xi=0 case has V=W and these body terms vanish by the stated support separation; the packet neither proves nor claims that this case is the actual one. Even xi!=0 would not exclude integral cancellation. Thus no counterexample to the particular instance is asserted, but the claimed nonvanishing has not been proved.",
    'impact': 'Localized to the nonvanishing assertion. The body-correct identities, full homogeneous-field cancellation, adjoint prices, finite-window bounds and classification D do not require nonvanishing. Under the requested all-support rule this gap nevertheless prevents a correct verdict for the entire current packet.',
    'repair_hint': "In a later authorized revision, replace 'nonzero' by 'present, not justified to vanish' and explicitly retain the frozen-instance nonvanishing qualification, or supply a proof for precisely the claimed correction at this instance. If only the nonzero PDE lift sources Z sigma were intended, identify those sources explicitly and distinguish them from the integrated derivative corrections. No change is made by this review."
}

claims = []
def claim(cid, location, title, steps, scope, sources, novelty='Reconstruction or explicit refinement of the bound local interfaces; no literature-wide novelty claim.', assessment='checked_within_stated_scope'):
    claims.append(dict(id=cid, location=location, claim=title, assessment=assessment,
                       independent_reconstruction=steps, exact_scope=scope, dependencies=sources,
                       novelty=novelty, terminal_contribution='Supporting calculation only; no positive portion of the S/48 budget certified.'))

claim('S0', 'MATHEMATICAL_STATEMENT.md:1-137 and 142-473', 'Frozen instance and separation of submitted support from the final target', [
    'Extracted the same k>0, d, unit plane, positive finite n,h,delta,a, original profile/cutoffs, rows, feedback, beta(1), u1 and original source-existence boundary.',
    'The final target appended to author_002 is expressly not established. Its proposed tests are not premises.',
    'The density moments are defined in the current statement, unlike the omitted definitions in the rejected W7 statement; all three components, hidden fluid, complete DtN and full observations remain.'
], 'A conditional-on-the-retained-source, finite-instance support audit. No fresh certification of the historical source construction or final target.', ['Both current statements', 'W4 statement:1-155', 'W6 statement:1-81', 'W7 statement:1-131', 'W8 statement:1-351'])

claim('A1.1', 'PROOF.md:12-40', 'Physical density transport, right inverses, and identical Schur coordinates', [
    'Change variables x=T_*(y): integral [(phi_i/J_*) composed T_*^-1] [phi_j composed T_*^-1] dx=delta_ij. The density and right inverse are different objects.',
    'Transporting sigma with the inverse determinant and e by composition keeps each moment exactly fixed under pullback, including root controls.',
    "The Eulerian derivatives are sigma'=-div(sigma V), e'=-V.grad(e), in the distributional/weak sense for the zero-extended modes.",
    'The constant reference change identifies the full forms, moments, lifts, Z and b entry by entry. It does not introduce an untracked congruence.'
], 'Real physical deformations with the original labeled real modes and transported densities; not arbitrary replacement moments.', ['BE009:490-670', 'AFFC section 6', 'W7 PROOF G.3/R.2'])

claim('A1.2', 'PROOF.md:42-64', 'Bilinear differentiation and full response sign', [
    "Differentiating C=j J^-1 J^-T yields C'=(div V)I-DV-DV^T; j'=div V. The full sphere DtN and unit-plane load are fixed.",
    "The moment derivative of a pulled lift is zero; its complement equation is B(w'_j,t)=-B_V(w_j,t). Orthogonality cancels the lift-derivative terms in Z', giving Z'_ij=B_V(w_i,w_j).",
    "B U=L_p gives U'=-B^-1 B_V U. Since F compares outer minus inner fields, D_comp=O B^-1 B_V U-V0."
], 'Entrance derivative on the complete outgoing weak space; complement differentiation only where its original inverse exists.', ['BE009 sections 4-5', 'W7 PROOF:790-898', 'AC6 sections 5/7'])

claim('A1.3', 'PROOF.md:66-106', 'Physical cavity normalization and the actual six-real Jacobian', [
    "The differentiated radial equation gives integral_0^R r^2 j1(kr)^2 dr=R^3 j1'(z1)^2/2. With normalized angular modes this yields q0^2=2k^2/R^3 and R^3 q0^2=2k^2.",
    'A quadratic form vanishing on the positive-cutoff open patch vanishes identically, so the six-quadratic Gram H is positive definite; L_root=-2k^2 H.',
    'The current matrix M uses the complete actual lifts at beta(1),u1. Source first-derivative convergence and root thresholds give its inverse; the limiting matrix is not substituted for M.',
    'AFFC compact beta/A boxes include the endpoint. The source inverse is converted with the recorded input/output norm factors; ||A||op<=||A||F<=sqrt(3)||A||op justifies the conservative 3/(k^2 q_min) ceiling.',
    'Multiplying xi=-M^-1 g gives exactly six real entrance cancellations, with no remaining adjustable direction.'
], 'Original selected h and its actual six-root branch. No new small-h choice, numerical six-vector or finite-lambda retuning is inferred.', ['BE009:505-644', 'AFFC:763-903,1128-1138', 'AC6:1021-1089'])

claim('A1.4', 'PROOF.md:108-153', 'Full collar energy and Frobenius control price', [
    'The full inlet residual has dual norm at most tau_in |q0| sqrt(3/(4pi)) A_in^(3/4). The pointwise angular sum bound makes this an operator bound for all unit coefficient vectors.',
    'The reference coefficient defect adds eps_B sqrt(1+k^2). Applying the full complementary inverse gives ||w-phi||_(C^3->H1)<=e.',
    'The forward H1 change has square price P^2=(1+eta)^3/(1-eta)^2<=27/2. The three column energies therefore give E_W^2<=3P^2 e^2.',
    'The supported modes are separated from W by (29-9pi)/(4k)>0. This does not locate the entire ambient control cutoff outside W.',
    'Entrywise |B_W(w_i,w_j)|<=c_W e_i e_j gives ||g||F<=c_W sum e_i^2, without a missing or extra sqrt(3). The torus curvature and cutoff derivative bounds give the stated D_W,j_W,c_W^+ and hence |xi|<=3J_F c_W^+ P^2 e^2.'
], 'The whole support of W, with ordinary H1 lift errors; no receiver-only exponential estimate is extended to this support.', ['BE009 sections 3-4', 'W7 PROOF G.3', 'ENTRY_CALIBRATION_WORKING.md'])

claim('A1.5', 'PROOF.md:155-197', 'Original complex coefficient ball, linked load and Cauchy prices', [
    'BE009 uses the complete receiver, curved transmission, all high modes and cell matching on the complex-u coefficient ball r_h=c_old h^2. These are analytic coefficient problems, not complex physical obstacles.',
    'Its half-ball derivative argument at |u1|<=C_A h^3 needs 2 C_A h<=c_old. AFFC/AC6 retain the original full transfer and root thresholds. No sharper hidden selector is introduced; the exact margin d_u=r_h-|u1| remains visible.',
    'Banach-valued Cauchy on a unit complex direction gives ||D_u Hhat[xi]||Y<=H_hol |xi|/d_u. This is derived from the original uniform analytic bound, never by differentiating E_plus.',
    'FF4=4pi ordinary far field, bhat=4pi Fhat(-d), Ghat=Fhat*Fhat. The sphere norm has weight 1+l^2(l+1)^2; its evaluation constant squared is at most 1/(2pi) by telescoping.',
    'Therefore ||dot Ghat||<=H_* C_X/(8pi^2) and the linked plane/Gram price is (C_ev+k H_* Gamma/(8pi^2)) C_X.'
], 'Only root derivatives in the original fixed-housing coefficient family. The new collar derivative requires the separate complement calculation.', ['BE009:708-1000', 'AFFC:763-903', 'AC6:1042-1089'])

claim('A1.6a', 'PROOF.md:199-247', 'Constrained-lift and body/moment corrections', [
    "From complement differentiation, b'_i=-B_V(w_i,v_bg) and alpha'=-Z^-1 q, where q_i=B_V(w_i,U).",
    'Expanding the divergence of V(grad s.grad t-k^2st)-(V.grad s)grad t-(V.grad t)grad s gives the strain integrand plus (V.grad s)Lt+(V.grad t)Ls.',
    'The fluid outward normal is -nu, hence the zero-wall flux is +(V.nu)q_s q_t. The body terms enter with a minus sign after rearrangement.',
    "Using Lw_i=sum_l Z_li sigma_l and LU=0 gives Z'=C_wall-H^T Z-ZH, q=q_wall-ZK and gamma'=-t Z^-1 q_wall+tK.",
    'Pure-collar body terms vanish by support separation. Root-control terms must be retained; this author correctly declines to claim they are nonzero at the instance.'
], 'Exact identities on all walls and actual moment supports. Presence, not nonvanishing or favorable sign, is established.', ['BE009:645-707', 'Current PROOF (1.2),(6.1)-(6.5)'])

claim('A1.6b', 'PROOF.md:249-281', 'Full transpose and complete wall response', [
    'For a bounded complex-linear zeta, B(t,z)=zeta(Ot). The adjoint here is a transpose for the bilinear form; it is not an illicit Hermitian replacement.',
    'Expansion into complement and lift parts retains all mixed terms. The cancelled real Schur derivative leaves -ik gamma^T dot Ghat eta, a transpose product.',
    'Both full fields U and z are homogeneous in the physical interior. Their body sources cancel on recombination, yielding zeta(D_comp)=integral_all_walls(V.nu)q_U q_z-zeta(V0).',
    'All six control wall responses and the outer term remain in the signed dual formula; cancellation of Re Z alone bounds none of them.'
], 'Full Y dual and all physical walls; no positivity, omission of mixed terms or three-mode approximation.', ['Current PROOF section 6', 'BE009 section 5'])

claim('A1.7', 'PROOF.md:283-287; ACTUAL_COMPENSATION_AND_RESPONSE.md:12-158', 'Complete finite upper prices and their limits', [
    'The zero extension of the unchanged housing field has zero moments. Its exact aperture residual and the complex complement inverse give an H1 correction; the second L4 trace/area factor gives B_hol=K0 M_W tau_out^2 Q_C A_out^(3/2). Cauchy then prices the root background derivative.',
    'The physical complementary inverse costs at most P^2 M_W. For completeness the reverse change also fits P: its mass price is (1-eta)^-3 and gradient price at most (1+eta)/(1-eta)^2, each <=P^2 for 0<=eta<=1/2.',
    'The direct collar normalized-column derivative has price C_obs P^3 M_W c_W^+ e/t; the operator error e already covers all coefficient vectors, so no extra column factor is required there.',
    'The loaded derivative keeps background, all three columns, linked load/Gram and -V0. Triangle inequalities give A1_sep with the stated 4pi factors.',
    'Full elimination gives K_full=P^2 M_W+W_H^2 J_Z/t^2, U_H=U_bg+W_H Gamma/t, and c_V<=c_W^++(5+3k^2)||DX||. Thus A1_full is another upper bound, and their minimum is valid.'
], 'Finite symbolic upper bounds at entrance with named unpaid trace, inverse and kernel prices. A1 is not certified small.', ['BE009 sections 4-7', 'AFFC sections 6/8', 'Current response companion author_001'])

claim('A2.1', 'PROOF.md:296-335', 'Independent reference-space construction and loaded physical sources', [
    'Rechecked m_i(e_j)=delta_ij and transport of both e and sigma on E_* directly, independently of the untuned-reference presentation.',
    'Full test-space decomposition t=(t-sum m_j(t)w_j)+sum m_j(t)w_j gives B(w_j,t)=sum_i Z_ij m_i(t).',
    'The complementary background has source -sum b_i sigma_i, so U=w alpha+v_bg is homogeneous exactly when Z alpha=b.',
    'Plane reciprocity gives b=4pi F_h(-d); the radiation form gives Z=Re Z-ik F_h*F_h. Real moments and bilinear symmetry force this Gram to be real symmetric as well as Hermitian.'
], 'Complete physical source and original coefficient-one plane; no independent source vector.', ['BE009:645-707', 'Current P1'])

claim('A2.2', 'PROOF.md:337-374', 'Actual direction, physical k and entrance C^m control', [
    'Independently repeated the physical radial factor and weighted Gram sign; M is the actual derivative in six real coordinates, not the limiting Gram.',
    'The full supported-mode separation and lift estimate give Ebar_W^2=3Q_*^2 C_lift^2(h^(3/2)+C_Ah^3)^2.',
    'Using the Frobenius-orthonormal basis, ||g||2<=c_W Ebar_W^2 and |xi|<=J_* c_W Ebar_W^2. Source-norm alternatives require the same finite identity-map conversion factors specified in author_001/preflight.',
    'Triangle and Euclidean Cauchy-Schwarz give ||X||Cm<=P_m |xi|; derivatives of the actual radial and angular cutoffs and physical k scales are retained.'
], 'A control price only; no response budget follows from small control or from inverse existence.', ['BE009 sections 3-4', 'AFFC sections 6/8', 'Current P2'])

claim('A2.3a', 'PROOF.md:376-398', 'Complete normalized loaded derivative', [
    'At fixed t=h^3 exp(-mu_ch/h), H=w/t, P=OH, F=ordinary_far_field(H), K=(Z/t^2)^-1, gamma=t alpha.',
    "Differentiating yields H'=-T_N D H, b'_i=-D(w_i,v_bg), G'=F'^* F+F*F' and gamma'=K(4pi F'(-d)+ik G'gamma).",
    'Insertion into F_comp gives exactly -V0-dot Bobs-dot P gamma-PK(4pi dot F(-d)+ik dot G gamma), agreeing with O B^-1 D U-V0.'
], 'All three coefficients, background, load and radiation Gram on the same endpoint; real physical derivative of a Hermitian Gram.', ['BE009 section 5', 'Current P3'])

claim('A2.3b', 'PROOF.md:400-415', 'Correlated rearrangement and strict ordinary-far-field L2 contraction', [
    'Use J_infty P=F and ||J_infty||<=1/(4pi) to move precisely the F*dot F gamma term into R_Y dot P gamma.',
    'Writing K^-1=A-ikG with A real symmetric gives K-K*=2ik K*GK.',
    'For Q=F K F*, Q-Q*=2ik Q*Q and (I+ikQ)*(I+ikQ)=I-k^2 Q*Q<=I.',
    'Applying J_infty to the relevant response term yields this L2 contraction. It does not imply contractivity of R_Y in the annular-plus-spherical-H2 Y norm, or bound the remaining linked bracket.'
], 'Ordinary far field in L2(S2) only; no annular or angular-derivative gain.', ['Current P3', 'BE009 radiation identity'], novelty='An explicit source-correlated rearrangement in this W9 packet; the passive resolvent identity is algebraic, and no full-Y carrying improvement follows.')

claim('A2.3c', 'PROOF.md:417-422', 'Full-inverse transpose consistency', [
    'For p_zeta,i=zeta(P_i), solving the full transpose equation gives z=z_N+H K p_zeta; the t factors cancel exactly.',
    'Testing the complete strain against U and z recovers all four complement/lift pairings.',
    'The lift/lift term gamma^T(dot Z/t^2)Kp_zeta is -ik gamma^T dot G Kp_zeta, without conjugating gamma.'
], 'Bilinear transpose with complex-linear duals; Hermitian radiation identities remain separate.', ['Current P1/P3', 'Current author_001 section 6'])

claim('A2.4', 'PROOF.md:424-450; ACTUAL_COMPENSATION_AND_RESPONSE.md:197-216', 'Correlated upper bound A_corr', [
    'The original endpoint reserves yield ||K||<=2/(kg_K), ||P||<=C_P, |gamma|<=C_gamma and ||F||<=C_P/(4pi).',
    'The original analytic coefficient ball prices only the root contribution. The unchanged zero-extended housing background reproduces the dual aperture and second-trace proof on that ball.',
    'Direct collar derivatives are priced with the actual complement inverse and full H1 field norms, giving L_P and L_B; no receiver theorem is applied to a new collar force.',
    'The remaining plane evaluation uses spherical H2. The term dot F*F gamma costs L_P ||F gamma||/(4pi), and R_Y costs 1+k C_P kappa C_F/(4pi), producing (P4.1).',
    "The phrase 'before h' in line 450 is valid only for the predetermined outer rule/profile/reserves, not an h-independent evaluated amplitude. Here I is the actual residual of the selected D_*(h); AC6:1091-1103 applies the rule only after h. RANGE_AND_BUDGET.md:200 gives the compatible formulation. No independence of a from h, or new selector threshold, is used in this review."
], 'Finite uncalibrated upper bound. The original rule is fixed in advance; its actual frozen value a cannot be reselected.', ['BE009 sections 6-7', 'AFFC section 6', 'AC6:130-207,983-1107', 'W4 PROOF:93-112', 'W6 PROOF:29'])

claim('A2.5a', 'PROOF.md:452-464', 'Body-stress identity and the unsupported nonvanishing assertion', [
    'The divergence identity and material-normal sign in (P5.1) check, with zero contribution near the artificial sphere.',
    'Lift-source substitution produces the same H/K body corrections as author_001, and density differentiation includes both Z prime sigma and -Z div(V sigma).',
    'The next assertion that these root-support body/moment terms are nonzero is not proved. See G1. Source nonvanishing and term nonvanishing are distinct statements.'
], 'Identity supported; frozen-instance nonvanishing unsupported. No lower bound, actual zero value, or path obstruction is established.', ['BE009 section 5', 'Current PROOF:231-247,454-464'], assessment='gap_G1')

claim('A2.5b', 'PROOF.md:466-489; ACTUAL_COMPENSATION_AND_RESPONSE.md:218-244', 'Full physical adjoint and finite wall/raw prices', [
    'Interior compact tests show that both full U and z have zero body source, hence (P5.2) follows despite the individual inhomogeneous lifts.',
    'Cauchy-Schwarz against |V.nu| gives ||D_comp||<=||V0||+E_U E_ad. This is a bound on the full response, not a positive-energy interpretation of its bilinear wall product.',
    'The actual smooth finite wall atlas yields a finite homogeneous-field conormal trace price C_q. It may depend badly on h. Applying ||U||<=kappa_0||L_p|| and ||z||<=kappa_0 C_O gives A_adj.',
    'The strain form bound gives A_raw without wall regularity. The original AFFC full inverse, with physical change-of-variable factors, is used only at entrance.',
    'The minimum of A_corr,A_adj,A_raw remains a valid upper bound even though G1 is not proved: none of these estimates needs nonvanishing. Real energy takes Re of the whole pairing, so the W8 missing-Re identity is not repeated.'
], 'Finite named physical prices, not a uniform-in-h certificate or a paid signed response.', ['Current P3/P5', 'AFFC (8.6)', 'W8 forcing companion:274-280 only as rejected provenance'])

claim('A2.6', 'PROOF.md:491-516', 'Affine composition, material/Eulerian acceleration and second derivative', [
    'Affineness of T_u gives Y_lambda=Id+lambda X exactly; Psi_lambda=Xi_lambda composed Y_lambda, not the autonomous flow of W+X.',
    'Expanding Xi_lambda(x+lambda X(x)) gives material acceleration DW W+2DW X. Subtracting D(W+X)(W+X) yields Eulerian time acceleration DW X-DX W-DX X.',
    "With A=D(W+X), B2=D(DW W+2DW X), direct determinant and inverse differentiation gives j''=(tr A)^2-tr(A^2)+tr B2 and C''=j''I-2tr A(A+A^T)+2A^2+2(A^T)^2+2AA^T-B2-B2^T.",
    "Twice differentiating the full equation gives U''=2B^-1 B' B^-1 B' U-B^-1 B''U, with the opposite inner-observation sign in (F_comp)'' and the additional -dot V_outer.",
    "Where a complement inverse exists, lift differentiation gives Z''_ij=B''(w_i,w_j)-2B'(w_i,T_N B'w_j); Re Z' at zero does not remove this term."
], 'The exact affine real-control path and its full operator. No commutation of supports or constant real Schur part beyond entrance.', ['Current affine definition', 'Current P6'], novelty='Explicit path-specific second-order computation; no finite response payment.')

claim('R1', 'RANGE_AND_BUDGET.md:12-41; PRE_REVIEW_ERRATUM_001.md:1-36', 'Physical derivative scaling and corrected independent C^m bounds', [
    'Q_alpha(x)=k^-1 Qbar_alpha(kx), so D_x^j costs k^(j-1); differentiating chi_rad(s/k) retains its inverse k factors.',
    'The inverse/composition partition sums bound every derivative x_j^b. Summing gives one upper bound for the summed C^m norm.',
    'Independently triangle and Euclidean Cauchy-Schwarz give |xi|(sum ||X_alpha||Cm^2)^(1/2). The current display states two separate upper bounds.',
    'The preserved draft incorrectly ordered the two majorants. The erratum and final text correct that error before this review. No current assertion of that ordering is rejected here.'
], 'Same specified C^m convention, with finite conversion for other conventions. Draft is provenance, not a current claim.', ['Actual current author_001 range (1.1)-(1.4)', 'Preserved draft range:1-43', 'AUTHOR_SELF_CHECK.md'])

claim('R2', 'RANGE_AND_BUDGET.md:43-77,202-213', 'Two sufficient geometric windows and original root range', [
    'Author_001 takes the minimum of a, the complex-ball margin, a real derivative-margin condition, and 1/(2||DX||). For xi=0 the control restrictions disappear.',
    'The exact quadratic exit time from the original |u|<=C_Ah^3 root ball is correctly solved; a tangent boundary direction can give zero. It is not used to claim a new root for lambda>0.',
    'Author_002 uses r_safe=min(r_map,r_u) and d_safe/(2|xi|). This gives a real diffeomorphic coefficient path with reserve; it need not satisfy s||DX||<1.',
    'The latter inverse is T_* T_u^-1, so its cost recipe does not require the optional Neumann inverse bound for Id+sX.'
], 'Positive local ranges at the inherited endpoint only. Neither author proves coverage of a, and their lambda_* symbols are not interchangeable.', ['BE009 control map and complex ball', 'AFFC/AC6 retained selector', 'AUTHOR_PREFLIGHT_001 item 8'])

claim('R3', 'RANGE_AND_BUDGET.md:79-131,211-227', 'Complete geometry, channel clearance, reach, normals and area', [
    'Flow and inverse-flow differentiation give the stated finite partition recurrences. Global diffeomorphisms transport every wall, channel, hidden fluid and connected component and preserve B_a as a set.',
    'The protected root map preserves the housing. Collar displacement gives gap>=delta-(s+a)||f||>127delta/128 without assuming the whole lip lies in a translation plateau.',
    'The normal-chord inequality and Taylor remainder give reach>=r*/[L^2(L+r*M2)] and clearance>=b*/L in author_001.',
    'With separate L,I,M, a sharper intermediate normal-chord denominator is I^2(L+r0 M). The author_002 denominator L I^2(1+r0 I M) is conservative because L I>=1.',
    'Normal transforms by J^-T and normalization, area by det J |J^-T nu|, and zero-wall conormal by |J^-T nu| times the reference normal derivative of the new pulled solution.'
], 'Entire embedded boundary and ambient maps on the stated geometric intervals; no endpoint field qualification follows from geometric legality.', ['W7 PROOF G.1-G.8', 'BE009 section 9', 'AFFC section 8', 'Current ranges'])

claim('R4', 'RANGE_AND_BUDGET.md:133-166,260-304', 'All physical prefix and compensation costs', [
    'Rebasing at 3/5 preserves source Eulerian velocity; its actual remaining debit is integral_(3/5)^1 ||v_src||, bounded by (2/5)C_src,m. Earlier debits are not erased.',
    'Differentiating the exact source root equation gives U1=J_L F10. Full coefficient, inverse and moment recursions supply F10; no C0 error is differentiated.',
    'The patched radius velocity carries k^(j-1) h^(2-2j) times the original beta derivative and cutoff constants. Multiplication by DT and composition with T^-1 produce the stated binomial/partition sums.',
    'The new Eulerian velocity is W+(Xi_s)_*(X composed Y_s^-1). Inverse, product and composition recurrences include derivatives of DXi, Xi^-1 and Y^-1, including higher orders.',
    'Integrating those majorants yields the displayed costs, in the stated summed or max-derivative conventions with norm conversions.'
], 'Finite fixed-order physical costs on the established interval; neither summability of an iteration nor an affordable response is claimed.', ['AFFC:1017-1197', 'W4 PROOF:288-435', 'W7 PROOF G.4/G.8', 'Current ranges'])

claim('R5', 'RANGE_AND_BUDGET.md:229-258', 'Complete full-inverse window and Taylor remainder', [
    'The exact coefficient derivatives are finite on the compact geometric interval. Thus ||B_s-B_0||<=s b1 in the fixed E_* H1 norm.',
    'For s<=min(lambda_geo,1/(2kappa_0 b1)), the Neumann inverse is <=2kappa_0. This uses the full inverse, not a supposed continued moment-complement inverse.',
    'The differentiated full equation and fixed load give K2=L_resp+C_O||L_p||[16kappa_0^3 b1^2+4kappa_0^2 b2]. Taylor integration gives remainder <=lambda^2 K2/2 only in that interval.',
    'For the inherited outer normal graph, physical speed is f nu0.nu_lambda, not f itself. With a_b=|D Psi_b^-T nu0|, the zero-wall conormal is a_b times the reference derivative and nu0.nu_b=1/a_b. Their product cancels; the separate area factor remains det(DPsi_b) a_b. AC6 therefore supplies the L_resp actually needed.',
    'Evaluating a^2 K2/(2S) is merely a formal budget entry until lambda_*>=a is proved or another interval bound supplied.'
], 'Positive sufficient full-operator window and finite unpaid remainder. No hidden continuation to a.', ['AC6:637-789', 'Current P6', 'Current range (R1)-(R2)'])

claim('R6', 'RANGE_AND_BUDGET.md:168-185,194-200,306-323; FIRST_UNPROVED_ARROW.md', 'Original selector, conditional scalar consumer and exactly one first unpaid arrow', [
    'The original first-even n and dyadic h intersection retains the full beta/A box, root/complement thresholds, all aperture/Gram errors and complete E_plus including the background and gamma_3.',
    'None of those predicates is an estimate of the new correlated collar derivative, its finite affine remainder or the window-to-a ratio.',
    'The inherited scalar entry is 2/5-33/128-1/32-1/192=203/1920. If the full increment at a were <=S/48, then the endpoint bound would be 5S/96, leaving S/1280 below e_in/2.',
    'Before a, the actual residual is F_comp-Q_tail. Coverage of a, finite remainder and all prefix/compensation debits remain subsequent obligations.',
    'The first unpaid research arrow is the complete source-correlated full-Y estimate with positive downstream reserve, e.g. ||D_comp||Y<=A_pay and a A_pay/S<1/48. Its omission is not a defect in this expressly scoped D submission.'
], 'Conditional arithmetic and explicit nonclaims only. No second halving, attained endpoint, physical obstruction or global CB result.', ['AC6 section 8', 'W4 scoped source family', 'W6 PROOF:283-329', 'W8 range:26-67'])

claim('C0', 'ENTRY_CALIBRATION_WORKING.md:1-44; AUTHOR_PREFLIGHT_001.md:1-86', 'Coordinator calibration and integration claims', [
    'The 27/2 change-of-variable square factor and three-mode sum give 81/2 times the squared old lift error; the Frobenius estimate and full response sign agree with the independent derivations.',
    'The working note correctly refuses a receiver exponential estimate on all of supp W and does not equate a control price with a response price.',
    'Preflight distinguishes both author-specific lambda_* and A1 definitions, preserves the erratum, and keeps the full affine path, body terms, exact load and unpaid prices.',
    'Author preflight and self-check are not independent acceptance. Their caveats cannot silently amend author_002 P5 nonvanishing; G1 remains in the frozen current proof.'
], 'Mathematical content of the author notes only; no independent corroboration inferred from author-side checks.', ['Current author notes', 'Independent reconstructions above'])

references = [
    dict(source='BE009.md', read_ranges=[[1,1279]], used_interface='Original real control map and complete moment complement; actual Jacobian/root; physical sources, radiation and plane load; fixed-housing complex-u receiver/cell/full observation bounds; finite geometry.', fit='Applied at beta(1),u1 inside the original selected box. No collar-force derivative imported from the homogeneous receiver theorem. No fresh foundation/existence certification.'),
    dict(source='AFFC.md', read_ranges=[[1,1322]], used_interface='Original rows/feedback/positive-strength balancing, compact beta/A boxes, exact interpolation, normalized full Gram/load/background errors, full inverse and physical cost recursions.', fit='Original source endpoint and source prefix only. No arbitrary housing perturbation or continued Schur invertibility attributed to these results.'),
    dict(source='AC6.md', read_ranges=[[1,1107]], used_interface='Profile/gap/reserves, complete outer operator and scalar normal-graph response, original n/h selector retaining all native thresholds.', fit='Outer L_resp is used on its original graph interval with correct speed and conormal factors. The actual a is evaluated from the selected source residual, not independently of h.'),
    dict(source='W4_SUBMITTED_STATEMENT.md / W4_SUBMITTED_PROOF.md', read_ranges={'statement':[[1,155]], 'proof':[[1,435],[500,728]]}, used_interface='Scoped retained physical source family, original-selector binding and physical prefix prices.', fit='Historical source/first-half boundary only; proof 436-499 terminal restart is not consumed or newly audited. Historical identifiers in metadata are not new W9 facts.'),
    dict(source='W6_MATHEMATICAL_STATEMENT.md / W6_PROOF.md / W6_DEPENDENCIES.md', read_ranges={'statement':[[1,81]],'proof':[[1,109],[283,536]],'dependencies':[[1,13]]}, used_interface='Frozen instance audit, full loaded conventions and exact scalar entry/consumer arithmetic.', fit='Public R1-R4 scope remains limited, native BLOCKED. No other W6 claim is promoted.'),
    dict(source='W7_PROOF.md / W7_STATEMENT.md / W7_DEPENDENCIES.md', read_ranges={'proof':[[1,977]],'statement':[[1,131]],'dependencies':[[1,108]]}, used_interface='G/M/R collar map/support, pushforward and complete weak/Schur algebra; old R.6 compensation route.', fit='Used passages reconstructed. Entire W7 remains wrong, no partial acceptance. Repeating its IFT is not W9 progress.'),
    dict(source='W8 source packet', read_ranges='Exact individually read ranges in READ_LEDGER.json', used_interface='Same physical instance, full observations, forced/body-term conventions, old support limitations, scalar scope and rejection provenance.', fit='The missing-Re weighted identity is not adopted. Its failure was checked directly on the actual formula. W8 remains wrong, without partial acceptance.'),
]

repair = gap['repair_hint']
summary = ('The one independent PUBLIC review is wrong: zero critical errors and one gap in a current supporting assertion. '
           'Author_002 P5 labels the root-control body/moment corrections nonzero without establishing that property for the frozen instance. '
           'The exact identities and the other scoped support were reconstructed separately. The open S/48 budget is expressly unclaimed and is not counted as a gap. '
           'The pre-review correction of author_001 range (1.4) is valid; its preserved draft error is provenance only.')
first_arrow = dict(
    statement='Complete actual source-correlated full-Y response with positive downstream reserve at the unchanged frozen instance.',
    sufficient_consumer='||D_comp||_Y <= A_pay and a*A_pay/S < 1/48; rho=1/48-a*A_pay/S > 0.',
    exact_response='D_comp=-V0-dot Bobs-(I+ik P K F* J_infty)dot P gamma-P K[4pi dot F(-d)+ik dot F* F gamma].',
    downstream_unpaid=['lambda_* >= a or another complete interval bound', 'a^2*K2/(2S) <= rho', 'retain Q_tail before a and all physical source-prefix/compensation costs', 'any actual endpoint reentry and successor qualifications'],
    counted_as_review_gap=False)
novelty = dict(
    relative_to_supplied_history='The packet explicitly computes the fixed six-real direction, its physical normalization/energy price, root Cauchy prices, body corrections, a correlated radiation rearrangement and exact affine second-order and finite-window/cost formulas.',
    already_present_or_standard='The complete weak inverse/transpose, Schur identities, cavity root IFT, compensation equation in W7 R.6, change of variables and inverse differentiation are not new carrying results.',
    literature_wide='Not assessed; no new external-paper theorem is imported or searched.',
    useful_budget_gain='None certified, including after the ordinary-far-field L2 contraction.')
terminal = dict(classification='D / NO_NEW_CARRYING_ESTIMATE', paid_S_over_48='No positive portion certified',
                second_halving=False, new_endpoint=False, physical_obstruction=False, general_CB=False,
                explanation='A finite upper price, an inverse, a local legal window, or an unproved nonvanishing assertion is neither a response payment nor evidence of path failure.')

payload = dict(
    review_id='W9_PUBLIC_REVIEW', packet='W9_PACKET001', review_kind='ONE independent nonauthor PUBLIC mathematical assessment',
    RH_MODE='AUDIT_RH', allowed_history='Supplied local task, current frozen packet, pre-review erratum, preserved draft for provenance, and bound local source interfaces only.',
    verdict='wrong', summary=summary, critical_errors=[], gaps=[gap], repair_hints=repair,
    exact_scope='All current submitted supporting assertions in both statements/proofs/response/range companions and coordinator mathematical notes, relative to the explicit retained source-existence and original-selector boundaries. No original-source foundation recertification.',
    statement_sha256=hashes['input/frozen/MATHEMATICAL_STATEMENT.md'], proof_sha256=hashes['input/frozen/PROOF.md'],
    actual_statement_proof_sha256=hashes,
    claims=claims, reference_checks=references,
    external_paper_check=dict(status='NOT_APPLICABLE', reason='No external-paper statement is newly adopted as a black box in this scoped W9 argument. Bound local originals were read and compared. Embedded historical bibliographies are outside the newly certified dependency boundary.', arxiv_theorem_queries=0, web_queries=0),
    novelty=novelty, terminal_contribution=terminal,
    first_unsupported_submitted_implication=gap['first_unsupported_implication'], first_unpaid_arrow=first_arrow,
    native_registration='BLOCKED', inherited_native_status='BLOCKED_INHERITED_NOT_RETRIED', native_accepted=False, fact_id=None,
    new_native_registration_attempts=0, terminal_verdict='AUDIT_FAILED',
    historical_status_preserved={'W7':'wrong; no partial acceptance', 'W8':'wrong; no partial acceptance', 'W6':'public R1-R4 only; native BLOCKED'},
    method=['verify-sequential-statements', 'check-referenced-statements', 'synthesize-verification-report'],
    operational_override='The explicit user PUBLIC fallback overrides only blocked native persistence requirements. No memory, native validation/output, facts, database or alternative registration route was called.',
    review_count=1, other_models_or_agents=0, formalization='NOT_RUN', publication='NOT_RUN',
    model_policy='No model-backed helper was launched or downgraded. This artifact does not claim independent telemetry of the hosting model/reasoning configuration.',
    frozen_packet_edited=False, second_review_started=False)

# Inclusive personally displayed/read line intervals. No author ledger is copied as our own.
coverage = {
 'input/TASK.txt': [[1,323]],
 'input/NATIVE_REGISTRATION_STATUS.json': [[1,12]],
 'input/ACTUAL_DISPATCH_STAGED_002.md': [[1,11]],
 'input/frozen/REVIEW_SCOPE.md': [[1,23]],
 'input/frozen/READING_SCOPE.md': [[1,28]],
 'input/frozen/PRE_REVIEW_ERRATUM_001.md': [[1,36]],
 'input/frozen/MATHEMATICAL_STATEMENT.md': [[1,473]],
 'input/frozen/PROOF.md': [[1,516]],
 'input/frozen/ACTUAL_COMPENSATION_AND_RESPONSE.md': [[1,246]],
 'input/frozen/RANGE_AND_BUDGET.md': [[1,323]],
 'input/frozen/FIRST_UNPROVED_ARROW.md': [[1,52]],
 'input/frozen/AUTHOR_PREFLIGHT_001.md': [[1,86]],
 'input/frozen/ENTRY_CALIBRATION_WORKING.md': [[1,44]],
 'input/frozen/DEPENDENCIES.md': [[1,97]],
 'input/frozen/SOURCE_BINDINGS.json': [[1,296]],
 'input/frozen/authors/author_001/DEPENDENCIES.md': [[1,39]],
 'input/frozen/authors/author_002/DEPENDENCIES.md': [[1,47]],
 'input/frozen/authors/author_001/AUTHOR_SELF_CHECK.md': [[1,18]],
 'input/frozen/authors/author_001/drafts/pre_self_check/RANGE_AND_BUDGET.md': [[1,43]],
 'input/sources/BE009.md': [[1,1279]],
 'input/sources/AFFC.md': [[1,1322]],
 'input/sources/AC6.md': [[1,1107]],
 'input/sources/W4_SUBMITTED_STATEMENT.md': [[1,155]],
 'input/sources/W4_SUBMITTED_PROOF.md': [[1,435],[500,728]],
 'input/sources/W6_MATHEMATICAL_STATEMENT.md': [[1,81]],
 'input/sources/W6_PROOF.md': [[1,109],[283,536]],
 'input/sources/W6_DEPENDENCIES.md': [[1,13]],
 'input/sources/W7_STATEMENT.md': [[1,131]],
 'input/sources/W7_PROOF.md': [[1,977]],
 'input/sources/W7_DEPENDENCIES.md': [[1,108]],
 'input/sources/W7_REVIEW_RAW.json': [[1,27]],
 'input/sources/W8_MATHEMATICAL_STATEMENT.md': [[1,351]],
 'input/sources/W8_PROOF.md': [[1,165],[544,617],[635,786],[1236,1390]],
 'input/sources/W8_DEPENDENCIES.md': [[1,40]],
 'input/sources/W8_ACTUAL_FORCING_AND_MATCHING.md': [[1,301]],
 'input/sources/W8_RANGE_AND_BUDGET.md': [[1,132]],
 'input/sources/W8_REVIEW_REPORT.md': [[1,57]],
}
embeddings = []
for name in ('MATHEMATICAL_STATEMENT','PROOF','ACTUAL_COMPENSATION_AND_RESPONSE','RANGE_AND_BUDGET','DEPENDENCIES','FIRST_UNPROVED_ARROW'):
    combined_path = f'input/frozen/{name}.md'
    combined = (ROOT / combined_path).read_text(encoding='utf-8-sig').splitlines()
    for a in (1,2):
        path = f'input/frozen/authors/author_{a:03d}/{name}.md'
        own = (ROOT/path).read_text(encoding='utf-8-sig').splitlines()
        # Ignore only terminal blank lines when locating an embedded author's exact text.
        while own and not own[-1].strip():
            own.pop()
        matches = [i for i in range(len(combined)-len(own)+1) if combined[i:i+len(own)] == own]
        assert len(matches)==1, (path,matches)
        total = len((ROOT/path).read_text(encoding='utf-8-sig').splitlines())
        coverage[path] = [[1,total]]
        embeddings.append(dict(path=path, read_via=combined_path, combined_range=[matches[0]+1,matches[0]+len(own)],
                               equality='Exact lines after CRLF/LF normalization, apart from terminal blank lines', bytes_hash=baseline[path]))

entries=[]
for path,sha in sorted(baseline.items()):
    p=ROOT/path
    total=len(p.read_text(encoding='utf-8-sig').splitlines())
    ranges=coverage.get(path,[])
    assert all(1<=a<=b<=total for a,b in ranges),(path,total,ranges)
    missing=[]
    cursor=1
    for a,b in ranges:
        if a>cursor: missing.append([cursor,a-1])
        cursor=b+1
    if cursor<=total: missing.append([cursor,total])
    embedded=next((e for e in embeddings if e['path']==path),None)
    entries.append(dict(path=path, sha256=sha, bytes=p.stat().st_size, total_lines=total,
                        personally_read_ranges=ranges, not_read_as_contiguous_passages=missing,
                        status='full_text_read' if not missing else ('partial_text_read' if ranges else 'inventory_and_hash_only'),
                        read_via=embedded,
                        note=('Also keyword-scanned selected matching lines; no full-report reading is claimed.' if path=='input/sources/W8_REVIEW_REPORT.md' else
                              'Original draft: provenance only, not a current mathematical claim.' if '/drafts/' in path else '')))

read_ledger=dict(review_id='W9_PUBLIC_REVIEW', range_convention='Inclusive 1-based lines of UTF-8 text; line endings normalized only for line coverage, not hashing.',
    author_ledgers_used_as_personal_reading=False,
    reading_method='Personally displayed passages read and reconstructed in this one conversation. Truncated displays of current range/dependencies and W7/W8 passages were reread. Full combined current texts were read in order; exact embedded author equality was separately checked.',
    skill_instructions_read=['.agents/skills/verify-sequential-statements/SKILL.md','.agents/skills/check-referenced-statements/SKILL.md','.agents/skills/synthesize-verification-report/SKILL.md','C:/Users/dell/.codex/skills/rh-workflow/SKILL.md'],
    skill_note='Workflow instructions only; no out-of-workspace mathematical evidence or runtime work. User restrictions override native operations.',
    entries=entries, source_binding_checks=binding_checks,
    source_scope='Unused historical proof sections and metadata are explicitly left unread; hashing them is not a reading claim. No whole-history theorem certification follows from reading a source.',
    native_registration='BLOCKED', native_accepted=False, fact_id=None)

# Elementary independent arithmetic, used only for the corresponding scalar checks.
entry=Fraction(2,5)-Fraction(33,128)-Fraction(1,32)-Fraction(1,192)
endpoint=Fraction(1,32)+Fraction(1,48)
margin=entry/2-endpoint
assert entry==Fraction(203,1920) and endpoint==Fraction(5,96) and margin==Fraction(1,1280)
assert 1-2*Fraction(1,256)==Fraction(127,128)
for ell in range(1,101):
    assert Fraction(2*ell+1,ell**2*(ell+1)**2)==Fraction(1,ell**2)-Fraction(1,(ell+1)**2)
checks=[
    f'Bound source byte/hash matches: {len(binding_checks)}/31',
    f'Exact embedded current author texts: {len(embeddings)}/12',
    f'Entry lower fraction: {entry}', f'Conditional endpoint upper fraction: {endpoint}',
    f'Conditional half-level margin: {margin}', 'Gap fraction: 127/128',
    'Evaluation-series telescoping identity: exact rational spot checks ell=1..100; general identity proved algebraically in the review, not inferred from these samples.',
    'No scattering numerics, mesh, physical six-vector or calibrated A1 computed.',
]

write_json('PUBLIC_REVIEW.json',payload)
write_json('READ_LEDGER.json',read_ledger)

report = [
    '# W9_PACKET001 — one independent nonauthor public review',
    '', '**Public verdict: wrong.** There are zero critical errors and one gap in the current supporting text: author_002 P5 asserts nonzero root-support body/moment corrections without proving their nonvanishing at the frozen instance. This is separate from the expressly unclaimed S/48 budget. The corrected author_001 range display passes; its preserved draft error is not a current finding.',
    '', '**Native registration: BLOCKED; native_accepted=false; fact_id=null.** This is the single authorized PUBLIC assessment. No native memory, validation, output-registration, alternative registration route, database, other model, subagent, search agent, verifier, Goal, Pharos, Horizon, formalization or publication was used. Neither proof was authored by this reviewer. No frozen file was edited. The audit lane terminal verdict is **AUDIT_FAILED**, which is not a refutation of the physical path.',
    '', 'RH_MODE=AUDIT_RH. The three installed verification skills supplied sequential checking, reference/interface comparison, and strict report synthesis. The user explicitly disabled their blocked native persistence requirements. All mathematical evidence is from the allowed local packet. No external-paper result is newly adopted; the sources\' embedded historical bibliographies are not silently recertified.',
    '', 'The hypotheses retain the original k,d, coefficient-one plane, finite n and positive h,delta,a, original real profile/cutoffs, source routes/rows/feedback, beta(1), actual root u1, complete fluid, all walls, full sphere DtN and complete annular/FF4 observations. The new path is exactly Xi_lambda composed T_(u1+lambda xi) composed T_u1^-1 with xi=-M^-1g. The review is relative to the explicitly retained source-existence and original-selector boundary. Reading BE009/AFFC does not create new acceptance of their entire historical foundation.',
    '', '**Retained gap G1.** ' + gap['location'] + '.',
    '', gap['issue'], '', gap['reconstruction'], '', gap['impact'],
    '', '**Repair hint, not applied:** ' + repair,
    '', 'In particular, an invertible Z does make each lift source Z sigma nonzero as a distribution. It does not make its contraction with V.grad(w_i) or V.grad(U), or the integrated correction, nonzero. The current sentence needs that distinction. Author_001\'s explicit qualification and author-side self-check are correct at their own scope; they do not silently rewrite author_002\'s current proof.',
    '', 'The amplitude chronology was also checked: the outer rule/profile/reserves are specified before h; the evaluated value a=(I(h),V0)_R/(4v0^2) comes from the selected actual source residual. PROOF line 450 is read only as the advance specification of the rule, consistent with RANGE_AND_BUDGET line 200 and AC6 section 8. It supplies no h-independent amplitude or extra small-h permission. No subsequent deduction here needs such independence.',
    '', '**Pre-review erratum.** The old draft\'s chain comparing two upper bounds is unjustified. The final author_001 range (1.4) already separates them. The partition recursion proves the first bound, and triangle/Cauchy-Schwarz independently proves the second, so their minimum is valid. The draft and final files remain unchanged; no draft defect is counted against the corrected current display.',
    '', '**First unpaid research arrow.** The actual source-correlated full-Y derivative must be bounded with a positive downstream reserve:',
    '', '```text', first_arrow['exact_response'], first_arrow['sufficient_consumer'], '```',
    '', 'This is one first unpaid arrow. Coverage of a and a^2 K2/(2S)<=rho are later obligations, together with Q_tail before a and the full physical debits. The failure to pay them is explicitly outside the submitted theorem and is not included in the gap count. The first unsupported assertion *inside* the submitted support is instead G1 (presence of body terms -> nonvanishing).',
    '', '**Novelty and terminal contribution.** ' + novelty['relative_to_supplied_history'] + ' ' + novelty['already_present_or_standard'] + ' ' + novelty['literature_wide'],
    '', 'The terminal contribution remains D / NO_NEW_CARRYING_ESTIMATE: no positive portion of S/48, no second half-level, no new endpoint, no physical obstruction, and no general CB result. Ordinary-far-field L2 contraction does not supply a full-Y gain. A large sufficient upper bound proves no lower bound on actual loss.',
    '', 'W7 and W8 remain wrong with no partial acceptance. W6 remains within public R1-R4 and native BLOCKED. W4 is used only for the retained source-family/first-half/cost boundary. Neither old verdicts nor current author preflight are proof premises.',
    '', '**Actual byte binding.** Hashes below identify the reviewed bytes; they do not prove the mathematics.',
    '', '| File | SHA256 |', '|---|---|',
]
for path,sha in hashes.items(): report.append(f'| `{path}` | `{sha}` |')
report += ['', '**Sequential reconstruction and per-claim scope.** Locations below refer to the assembled current files unless an author file is named. Each entry has its own dependency boundary; favorable entries do not create partial native acceptance.']
for c in claims:
    report += ['', f"**{c['id']} — {c['claim']}**", '', f"Location: {c['location']}. Assessment: {c['assessment']}.", '']
    for i,step in enumerate(c['independent_reconstruction'],1): report.append(f'{i}. {step}')
    report += ['', '**Exact scope:** '+c['exact_scope'], '', '**Dependencies:** '+'; '.join(c['dependencies'])+'.',
               '', '**Novelty:** '+c['novelty'], '', '**Terminal contribution:** '+c['terminal_contribution']]
report += ['', '**Local reference/interface checks.** No unlocated external theorem was used to fill a gap. The required arXiv-then-web procedure has no newly imported external-paper statement to process in this scope.']
for r in references:
    report += ['', '**'+r['source']+'** — '+r['used_interface'], '', r['fit']]
report += ['', '**Reading and reproduction.** READ_LEDGER.json gives inclusive personally read ranges, exact author-text embedding checks, actual bytes/hashes and unread ranges separately. All 31 SOURCE_BINDINGS entries match local bytes. Current mathematical texts and required notes were read completely; only actually used historical interfaces and explicit provenance passages were consumed. Old reports were not used to replace deductions.',
           '', 'The script assemble_public_artifacts.py serializes this one completed assessment and checks only exact elementary fractions, text embedding, byte bindings and JSON structure. LOCAL_CHECKS.log records its output. It is not a second review, PDE verification or native validator. CHECKSUMS.sha256 covers the output artifacts (excluding itself) and all input bytes, with workspace-relative paths. No numerical response, certified small A1, or physical six-vector has been computed.',
           '', 'One review is complete. No repair, resubmission, second review or new research route is started.', '']
(OUT/'REPORT.md').write_text('\n'.join(report),encoding='utf-8')

# Ordinary serialization/integrity checks, not a blocked native validator.
for name in ('PUBLIC_REVIEW.json','READ_LEDGER.json'):
    json.loads((OUT/name).read_text(encoding='utf-8'))
assert payload['verdict']=='wrong' and payload['critical_errors']==[] and len(payload['gaps'])==1
assert payload['native_accepted'] is False and payload['fact_id'] is None
assert payload['repair_hints']
assert baseline=={p.relative_to(ROOT).as_posix():digest(p) for p in (ROOT/'input').rglob('*') if p.is_file()}
checks += ['PUBLIC_REVIEW and READ_LEDGER JSON parse: PASS', 'Strict verdict rule (0 critical errors; 1 gap -> wrong): PASS',
           'All input files unchanged during artifact generation: PASS', 'Native attempts / new facts / other models / second reviews: 0']
(OUT/'LOCAL_CHECKS.log').write_text('\n'.join(checks)+'\n',encoding='utf-8')
state=dict(review_id='W9_PUBLIC_REVIEW',packet='W9_PACKET001',RH_MODE='AUDIT_RH',review_status='COMPLETE',review_count=1,
           verdict='wrong',terminal_verdict='AUDIT_FAILED',critical_error_count=0,gap_count=1,
           exact_scope=payload['exact_scope'],first_unsupported_submitted_implication=gap['first_unsupported_implication'],
           first_unpaid_arrow=first_arrow,terminal_contribution=terminal,
           native_registration='BLOCKED',inherited_native_status='BLOCKED_INHERITED_NOT_RETRIED',native_accepted=False,fact_id=None,
           prohibited_operations_attempted=[],other_models_or_agents=0,goal_created=False,formalization='NOT_RUN',publication='NOT_RUN',
           frozen_packet_edited=False,second_review_started=False,
           input_integrity='All input bytes unchanged during output generation; input hashes also recorded in CHECKSUMS.sha256.',
           output_integrity='Ordinary JSON/byte checks only; no native verification validator.',
           actual_statement_proof_sha256=hashes,
           artifacts=['REPORT.md','PUBLIC_REVIEW.json','READ_LEDGER.json','REVIEW_STATE.json','CHECKSUMS.sha256','assemble_public_artifacts.py','LOCAL_CHECKS.log'],
           stopping_reason='The one requested public report is complete. The unsupported nonvanishing assertion is reported, not repaired; no second review is authorized.')
write_json('REVIEW_STATE.json',state)
json.loads((OUT/'REVIEW_STATE.json').read_text(encoding='utf-8'))
manifest_paths=[ROOT/p for p in sorted(baseline)]
manifest_paths += sorted(p for p in OUT.iterdir() if p.is_file() and p.name!='CHECKSUMS.sha256')
manifest='\n'.join(f'{digest(p)}  {p.relative_to(ROOT).as_posix()}' for p in manifest_paths)+'\n'
(OUT/'CHECKSUMS.sha256').write_text(manifest,encoding='utf-8')
print('\n'.join(checks))
print(f'Wrote one public review: {len(claims)} scoped claim records; verdict wrong; native BLOCKED.')
