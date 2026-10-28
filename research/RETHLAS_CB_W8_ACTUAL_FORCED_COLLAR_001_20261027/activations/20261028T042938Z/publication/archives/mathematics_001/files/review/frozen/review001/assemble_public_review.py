"""Assemble this one public review and check its file identities.

This is local document/hash handling, not a mathematical checker or a native
registration client. It imports no third-party packages and makes no network calls.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
INPUT = ROOT / 'input'

def digest(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'sha256': sha256(b).hexdigest()}

def write_json(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

bindings = json.loads((INPUT / 'frozen/SOURCE_BINDINGS.json').read_text(encoding='utf-8-sig'))
manifest = json.loads((INPUT / 'frozen/FREEZE_MANIFEST.json').read_text(encoding='utf-8-sig'))
source_checks = []
for rec in bindings:
    p = INPUT / 'sources' / rec['local_alias']
    actual = digest(p)
    source_checks.append({'path': p.relative_to(ROOT).as_posix(), 'expected_bytes': rec['bytes'],
                          'expected_sha256': rec['sha256'], **actual,
                          'match': actual['bytes'] == rec['bytes'] and actual['sha256'] == rec['sha256']})
frozen_checks = []
for rec in manifest['files']:
    p = INPUT / 'frozen' / rec['path']
    actual = digest(p)
    frozen_checks.append({'path': p.relative_to(ROOT).as_posix(), 'expected_bytes': rec['bytes'],
                          'expected_sha256': rec['sha256'], **actual,
                          'match': actual['bytes'] == rec['bytes'] and actual['sha256'] == rec['sha256']})
assert all(x['match'] for x in source_checks + frozen_checks), 'Input binding mismatch'

snapshot = {p.relative_to(ROOT).as_posix(): digest(p)
            for p in sorted(INPUT.rglob('*')) if p.is_file()}
st = digest(INPUT / 'frozen/MATHEMATICAL_STATEMENT.md')
pr = digest(INPUT / 'frozen/PROOF.md')
assert st['sha256'] == manifest['statement_sha256']
assert pr['sha256'] == manifest['proof_sha256']

# Ranges below are the reviewer's actual displayed/read ranges, not source-ledger claims.
full_reads = [
 'input/TASK.txt', 'input/NATIVE_REGISTRATION_STATUS.json',
 'input/frozen/REVIEW_SCOPE.md', 'input/frozen/MATHEMATICAL_STATEMENT.md',
 'input/frozen/PROOF.md', 'input/frozen/ACTUAL_FORCING_AND_MATCHING.md',
 'input/frozen/RANGE_AND_BUDGET.md', 'input/frozen/FIRST_UNPROVED_ARROW.md',
 'input/frozen/DEPENDENCIES.md', 'input/frozen/SOURCE_BINDINGS.json',
 'input/frozen/FREEZE_MANIFEST.json', 'input/frozen/READING_LEDGER.md',
 'input/frozen/authors/author_001/DEPENDENCIES.md',
 'input/frozen/authors/author_002/DEPENDENCIES.md',
 'input/frozen/authors/author_002/ACTUAL_FORCING_AND_MATCHING.md',
 'input/frozen/authors/author_002/RANGE_AND_BUDGET.md',
 'input/frozen/authors/author_002/FIRST_UNPROVED_ARROW.md',
 'input/sources/W6_MATHEMATICAL_STATEMENT.md', 'input/sources/W6_DEPENDENCIES.md',
 'input/sources/W6_SOURCE_BINDINGS.json', 'input/sources/W7_STATEMENT.md',
 'input/sources/W7_REVIEW_RAW.json', 'input/sources/W7_NATIVE.json',
 'input/sources/W7_SUBMISSION_BINDING.json', 'input/sources/W7_DEPENDENCIES.md',
 'input/sources/W7_EXTERNAL_REFS.json', 'input/sources/W7_RESULT.md',
 'input/sources/W7_ROUTES.md', 'input/sources/W7_FORCED_AUDIT.md',
 'input/sources/W7_LITERATURE.md', 'input/sources/W7_ARCHITECTURE.md'
]
partial_reads = {
 'input/sources/BE009.md': [[1,180],[374,1124],[1184,1254]],
 'input/sources/AFFC.md': [[1,275],[763,1197]],
 'input/sources/AC6.md': [[1,310],[576,832],[905,1107]],
 'input/sources/W4_SUBMITTED_STATEMENT.md': [[1,156]],
 'input/sources/W4_SUBMITTED_PROOF.md': [[1,552]],
 'input/sources/W6_PROOF.md': [[283,536]],
 'input/sources/W7_PROOF.md': [[1,1544]]
}
read_records = []
for name in full_reads + list(partial_reads):
    p = ROOT / name
    line_count = len(p.read_text(encoding='utf-8-sig').splitlines())
    read_records.append({'path': name, **digest(p), 'total_lines': line_count,
                         'personally_read_ranges': [[1,line_count]] if name in full_reads else partial_reads[name],
                         'read_mode': 'direct_tool_display',
                         'complete_file_read': name in full_reads})

# Author texts were personally read in their combined frozen carriers.
# Check exact text containment after line-ending normalization and removal only
# of outer empty lines. Individual byte hashes remain independent and unchanged.
embedded = []
for author in ['author_001', 'author_002']:
    for name in ['MATHEMATICAL_STATEMENT.md','PROOF.md']:
        p = INPUT / 'frozen/authors' / author / name
        carrier = INPUT / 'frozen' / name
        small = p.read_text(encoding='utf-8-sig').strip('\n')
        large = carrier.read_text(encoding='utf-8-sig')
        at = large.find(small)
        assert at >= 0, (author, name, 'not exact normalized embedded text')
        first = large[:at].count('\n') + 1
        count = len(small.splitlines())
        embedded.append({'path': p.relative_to(ROOT).as_posix(), **digest(p),
                         'personally_read_ranges': [[1,count]],
                         'read_mode': 'exact_normalized_text_in_personally_read_carrier',
                         'normalization': 'CRLF/LF and outer empty lines only; no mathematical text changes',
                         'whole_file_byte_identity_claimed': False,
                         'carrier': carrier.relative_to(ROOT).as_posix(),
                         'carrier_lines': [first,first+count-1],
                         'separate_file_display_claimed': False})
p = INPUT / 'frozen/authors/author_001/ACTUAL_FORCING_AND_MATCHING.md'
assert p.read_bytes() == (INPUT / 'frozen/ACTUAL_FORCING_AND_MATCHING.md').read_bytes()
embedded.append({'path': p.relative_to(ROOT).as_posix(), **digest(p),
                 'personally_read_ranges': [[1,len(p.read_bytes().splitlines())]],
                 'read_mode': 'exact_byte_identical_to_personally_read_main_companion',
                 'carrier': 'input/frozen/ACTUAL_FORCING_AND_MATCHING.md',
                 'separate_file_display_claimed': False})

claims = []
def claim(label, locations, reconstruction, scope, source_interfaces, novelty):
    claims.append({'claim': label, 'locations': locations, 'assessment': 'checked_within_stated_scope',
                   'independent_reconstruction': reconstruction, 'exact_scope': scope,
                   'source_interfaces': source_interfaces, 'novelty': novelty,
                   'terminal_contribution': 'Supporting calculation only; no certified portion of S/48.'})

claim('I.1 / II.1: physical moments and right inverse',
      'Statement 81-98, 275-298; PROOF 15-42, 635-656',
      'The zero-Dirichlet spherical Bessel modes have H1 zero extensions. Their angular integral is delta_ij and N fixes the radial integral. Change of variables cancels det(DT*) in the moment density, giving m_i(phi_j composed T*^-1)=delta_ij. The density itself would not be the right inverse. The numerator sin(z)-z cos(z) locates the first zero between pi and 3pi/2. The root-map Lipschitz bound gives radius <9pi/(4k); the W band has core distance >29/(4k), giving the stated positive separation.',
      'The actual fixed physical root map and original source cavity; complex-linear moments, real modes, no inverse on the moment nullspace.',
      'BE009 398-503, 509-512, 645-670; AC6 fixed torus definitions.',
      'Repairs the W7 statement-level omission; standard change of variables, not a new response estimate.')
claim('I.1 / II.1: complete physical geometry',
      'PROOF 44-74, 658-694; RANGE_AND_BUDGET actual path and costs',
      'The compact smooth autonomous vector field generates global inverse flows. Displacement is at most lambda||f||; the separation from B_a is at least delta-2a||f||>127delta/128. Singular values in [exp(-K),exp(K)] imply the conservative C and j bounds exp(+-5K), exp(+-3K). Taylor expansion of the flow plus the source tangent-ball inequality and inverse Lipschitz bound yields reach at least r0 exp(-2K)/(exp(K)+r0 a||D2W||exp(3K)). All walls and rounded lips are transported, without applying a plateau formula off its plateau.',
      'Every lambda in the original [0,a], fixed h and delta. Constants are finite and may be large. Original source geometry remains an inherited premise.',
      'BE009 398-503, 1184-1254; AFFC 1017-1197; W4 proof 288-435; AC6 21-104, 623-626, 905-1107.',
      'Reconstruction and explicit finite constants; much of the geometry already occurs in W7 G/M.')
claim('I.1: full outgoing inverse and observation',
      'Statement 58-79; PROOF 76-87; II.2',
      'The Laplace exterior DtN gives the coercive reference; the mass and Helmholtz-minus-Laplace boundary operator are compact. Positive imaginary outgoing Hankel multipliers annihilate every spherical coefficient of a kernel element. Exterior extension and unique continuation on the connected full fluid give zero kernel. Compact parameter covering yields qualitative smooth inverse dependence. Observation extends only outgoing differences and retains all modes.',
      'Full zero-material-wall H1 space, complete plane load and sphere DtN. No bounded-interior Dirichlet inversion, complement continuation or small inverse price follows.',
      'BE009 505-644; W7 R reconstructed independently.',
      'Standard full scattering argument; not carrying novelty.')
claim('I.2 / II.2: moving housing source',
      'PROOF 89-119, 696-741',
      'Zero extension of the actual sound-soft housing field is H1. Integration by parts with the fluid-outward normal opposite to the housing material normal gives B V_H=L_p-r, hence B s=r, with r integrating J_H(q_H composed Xi) over the entire open virtual cap. This is the total current housing field, not a transported old q.',
      'The complete housing cap, including fringes. Incident plane amplitude remains one; full background and resonant components remain in s.',
      'BE009 645-707 for original interface; W7 R/H for comparison, rederived here.',
      'Exact moving-housing reformulation; does not inherit the old small aperture forcing bound.')
claim('I.2 / II.2: conormal, area and full derivative load',
      'PROOF 121-148, 708-785; main companion section 1',
      'Differentiate the normalized inverse-transpose normal and surface Jacobian: dot(nu)=-(I-nu nu^T)DW^T nu, dot(J_H)=J_H div_Gamma W. Differentiating grad(U) composed Xi gives dot(q)=partial_nu dot(U_material)-q nu.DW.nu. Combining yields beta=J_H[partial_nu U_Eulerian_prime+div_Gamma(q W_T)] composed Xi. Differentiation of B s=r gives h=r_prime-B_prime s with both gradient strain and positive k^2 j_prime mass terms.',
      'Actual smooth finite geometry and full physical material derivative. The plane loading is fixed because the flow is identity near sphere45.',
      'AC6 671-832 for conventions; direct product/chain rules; W7 R/H recomputed.',
      'Explicit retained forcing, largely an elaboration of W7; no norm payment.')
claim('I.2: stress jump at virtual cap and edges',
      'PROOF 150-164; II.6 1061-1131',
      'Across the virtual cap grad(s)_outside-grad(s)_inside=-q_H nu_H. The stress tensor contraction therefore has jump q_H W.grad(z), with the stated sign. Surface integration by parts keeps the tangential boundary term. At a physical rim the zero material trace of z removes that term; artificial edge terms cancel only after compatible full assembly. A weak extension/exhaustion handles a tangential meeting without postulating a globally smooth zero-extended housing trace.',
      'Bilinear stress and full cap plus wall assembly. Neither an isolated cap nor a single artificial edged face is a free-standing substitute.',
      'Direct gradient jump and integration by parts; BE009 complete cap geometry; W7 H recomputed.',
      'Explicit cancellation interface; no conclusion that the normal wall load vanishes.')
claim('I.3: fixed endpoint comparison',
      'PROOF 166-202',
      'With the admissible trial s0, subtraction gives residual r_lambda-r0-(B_lambda-B0)s0. Applying the complete inverse and observation is exact. Its absolute estimate retains the full old field and complete inverse; the unfavourable upper bound has no lower-bound interpretation.',
      'A legitimate comparison on the same pulled fluid. It proves neither the desired response bound nor path failure.',
      'Complete weak equations and source data, not a historical label.',
      'Diagnostic identity; no paid gain.')
claim('I.4.1: positive local subdivision and complete trace spaces',
      'PROOF 204-251; main companion section 3',
      'Choose auxiliary cells inside44/k with bounding cube side d_i<=pi exp(-4K)/(2k). Zero-extension Poincare with P_i=d_i/pi gives Re B_i(v,bar(v))>=beta_i(||grad(v)||^2+k^2||v||^2), beta_i=exp(-5K)/(2(1+k^2 P_i^2)). The bounded form constant M=exp(5K) then gives the stated H_i and P_i estimates. The trace space is the full quotient by H1_0, with material-zero constraints, not independent H1/2 face data at edges.',
      'Pole-free auxiliary local Dirichlet solves for every frozen lambda; no physical subdivision or change of h. A virtual cap may remain an interior source, avoiding a cusp split.',
      'Geometry from I.1; elementary Poincare and complex Lax-Milgram with conjugated tests.',
      'Useful explicit construction relative to supplied W7, but its source and coupling prices remain unpaid.')
claim('I.4.1: source reactions and conormal definition',
      'PROOF 252-270; main companion 155-169',
      'For v_i=H_i g_i+P_i r_i define N_i(phi)=B_i(v_i,t)-r_i(t) for a compatible lift t. Independence follows by the interior equation. Symmetry and the zero trace of P_i r_i give N_i=Lambda_i g_i-r_i(H_i phi). The source reaction has a minus sign. Full cell functionals assemble on the compatible skeleton; arbitrary restriction to a nonsmooth edged face is not asserted.',
      'Every source, cap and high mode remains. The exact face-sum interpretation is fixed by the statement and companion.',
      'Direct local variational reconstruction.',
      'Explicit all-source bookkeeping; not response attenuation.')
claim('I.4.2: endpoint cut values and complete residual',
      'PROOF 272-324',
      'Solving each positive local problem with the old compatible cut values gives an H1 trial. Values match but normal derivatives generally do not. The residual is minus the assembled outward conormal jumps, including the inner-minus-exterior DtN reaction at sphere44. The exterior extension is outgoing, so its sphere45 residual is zero. The tube example illustrates failure of automatic flux matching, not a counterexample to the frozen path.',
      'Trial-field construction only. There is no artificial bounded-domain pole or omitted sphere response.',
      'I.4.1 local solves and exact exterior DtN.',
      'Concrete comparison elaboration; no terminal contribution.')
claim('I.4.3: common-exterior comparison and all commutators',
      'PROOF 326-378',
      'On the exterior of41/k, d_lambda is the difference of the two outer-minus-housing differences. Choose eta=0 inside41/k and eta=1 outside43/k, set b=s0+eta d_lambda, and solve local problems with its traces. Outside44/k use s0+d_lambda. These pieces glue and give O(tilde(s_lambda)-s0)=Delta G exactly. The shell forcing -(Delta eta)d-2 grad(eta).grad(d), full metric defect, source increment and mass term all remain in the interior equation.',
      'Only the common exterior is identified; no total field is continued through another body. Exact observation cancellation concerns an admissible comparison, not the physical correction.',
      'Complete outgoing housing/outer fields and I.4.1.',
      'Specific construction beyond an unnamed residual; cancellation pays no response budget.')
claim('I.4.3: exact conormal increments and their bounds',
      'PROOF 380-407; FIRST_UNPROVED_ARROW',
      'Use H_lambda phi as the same lifting in both conormal definitions. The zero-trace correction pairs to zero with H_lambda phi, leaving D_lambda(s0,H_lambda phi)+B_lambda(eta d_lambda,H_lambda phi)-(r_lambda-r0)(H_lambda phi). Sphere44 additionally contributes -Lambda44 Tr(d_lambda). Cauchy-Schwarz gives (4.13), with eps_j||k s0|| and all lifting factors, not just a homogeneous DtN change.',
      'Complete cell quotient duals, every source reaction and receiver increment. This finite bound contains uncalibrated actual fields.',
      'Direct subtraction and bilinear symmetry.',
      'Explicit coupled increment; no certified useful size.')
claim('I.4.4: full transpose, sign and null-observation invariance',
      'PROOF 409-435',
      'ell=r-B tilde(s), B(s-tilde(s))=ell, and F_lambda-F0=Delta G-O(s_lambda-s0). With O Delta tilde(s)=Delta G and ell=-sum J, obtain F_lambda-F0=O B^-1 sum J. Define B(t,z_zeta)=zeta(Ot) using raw complex-linear duality; this gives the displayed cut sum. Changing a trial by w with O w=0 changes its residual by -B w but cannot improve the exact observed correction.',
      'Full Y dual, all annular/angular modes and coupled mouths. Algebraic cancellation is not a bound.',
      'Entire complete form; no reduced three-column transpose.',
      'Exact observation-attached representation; no carrying estimate.')
claim('I.5 / II.3: limiting energy and right inverse',
      'PROOF 437-460, 787-843',
      'The energy is the sum of every disk mode weighted by sqrt(lambda_j) and the zero-extended half-space Fourier energy. With conjugated test the D0+Lambda_H form is this norm squared. Riesz representation gives inverse norm one in precisely this energy and its dual. The complex bilinear representation uses a conjugated test rather than changing the linearity of the functional.',
      'The complete limiting Laplace cell only. No finite rounded cell is identified with it and no surviving forcing is discarded.',
      'BE009 894-927 and the proof of cell identification 929-1013 read for its limitations.',
      'Existing energy inverse restated in the exact norm.')
claim('I.5 / II.4: finite-cell quotient and physical A_p rho_p',
      'PROOF 462-504, 845-949',
      'A finite actual patch with a nonempty material Dirichlet piece has finite Poincare and cap trace constants c_p,d_p. Its full trace energy quotient has a harmonic minimizing lift. Under x=x_p+rho_p t, field=A_p times scaled field and unamplified tests, gradient, mass and surface factors are A_p rho_p, A_p k^2 rho_p^3 and rho_p^2. Division by A_p rho_p gives the dual bound |A_p|^-1[rho_p^-1/2||C_prime grad(s)||+k^2 c_p rho_p^1/2||j_prime s||+d_p||beta||].',
      'Finite geometry-dependent constants; all zero-trace interior forcing and mass coupling remain. The optional finite-cell coercivity inequality is conditional, not enforced by changing parameters.',
      'Direct scaling and complete quotient-space definition, with BE009 limiting norm kept separate.',
      'Explicit induced physical forcing norm; it is not calibrated relative to S/48.')
claim('I.6: full tube block and forced Wronskian',
      'PROOF 506-542; main companion section 4',
      'For each circular transverse mode the two-end conormal matrix is rho^2 kappa times the coth/csch block. Differentiating the Dirichlet Green solution gives the negative source contributions at both outward ends. Zero kappa uses the finite limiting formula; imaginary kappa is subject to the stated pole qualification. Green/Wronskian subtraction retains actual source times comparison field and comparison residual times actual field.',
      'Circular formulas are diagnostic blocks, not imposed on the deformed rounded physical cell. Every reflected/high mode and both ends remain.',
      'BE009 760-893, 929-1013; direct one-dimensional Green identity.',
      'Standard complete block, with explicit source retention; no new decay bound.')
claim('I.7: complete physical boundary stress response',
      'PROOF 544-585',
      'Differentiate F and solve the full transpose. Combining B V_H=L_p-r with the stress formula cancels the artificial cap representation and gives zeta(dot(F))=integral over the entire material wall of (W.nu)q_u q_z minus zeta(V_lambda). Integration in lambda keeps the supremum over the full unit Y dual outside the integral for the exact secant. Moving it inside is only an upper bound.',
      'Actual complete field, adjoint and outer response; zero tangential artifacts do not imply zero normal load.',
      'I.2 stress jump and the complete weak equations; W7 R/H independently recomputed.',
      'Representation already present in substance in W7; no paid response.')
claim('I.8: finite result and claimed scope',
      'PROOF 587-614; Statement 141-172',
      'The local solves and exact representations give the stated finite constructions. They leave actual endpoint, cell, cut and transpose norms uncalibrated. Nothing asserts a favorable complete inverse, a portion of the response allowance, or a lower bound on the actual path error.',
      'Classification D; analytic constructions on a symbolically frozen instance. No numerical scattering result.',
      'All preceding Part I calculations.',
      'Methodological and diagnostic contribution, not a terminal theorem.')
claim('II.5: localization and corrected conormal',
      'PROOF 951-1012; main companion section 1; author_002 companion',
      'For h(t)=integral(P.grad(t)+q t)+cap beta t, the corrected outward flux is n.(C grad(v)-P); here P=-C_prime grad(s), so it is n.(C grad(dot(s))+C_prime grad(s)). Ordinary cuts sum to zero and a separated cap sums to beta. Localization gives h(eta t)+integral v C grad(eta).grad(t)-integral t C grad(v).grad(eta). If eta is not constant near the sphere the full DtN commutator must also be retained, as the main companion explicitly does.',
      'Consistent full-packet reading: the short local companion formula is used with the main proof sphere qualification, not for an arbitrary cutoff at the sphere.',
      'Direct distributional equation and product rule.',
      'Exact localization accounting, no omission of a forcing term.')
claim('II.5: disk traces, edges and physical output restoration',
      'PROOF 989-1012; main companion sections 2-4',
      'Use the complete H00^(1/2) disk trace sequence with sqrt(lambda_j) weights and the dual inverse weights. Physical value and flux norms carry squared factors rho and rho^3 respectively. Corrected flux scales as rho/A_p, so a cut pairing restores A_p rho_p, while a separated Poisson observation restores A_p rho_p^2 and its physical Jacobian. These are compatible full traces, not arbitrary unrelated edged face functions.',
      'No finite-mode truncation and no improvement by renaming A_p. Changing normalization cancels in the physical output.',
      'Complete modal energy and direct physical scaling.',
      'Normalization audit; no physical attenuation.')
claim('II.5: forced weighted identity and general Wronskian',
      'PROOF 1014-1059',
      'With a real weight constant near the outer sphere, conjugated weighted testing gives (5.4). This version explicitly takes Re of the right-hand forcing. Internal corrected conormals cancel only after assembly; inlet/cap terms remain. Green identity gives the complete Wronskian (5.5), including h_D(V_plus) and -integral v L V_plus. The old receiver compactness argument uses homogeneity and cannot absorb a normalized surviving source.',
      'This main-proof identity is correct as written. It does not cure the distinct missing Re in the main companion section 5.',
      'BE009 708-893 and 929-1013; direct weighted integration by parts.',
      'Forced extension of bookkeeping, without a forced receiver estimate.')
claim('II.6: cap Wronskian cancellation',
      'PROOF 1061-1131',
      'Insert the Eulerian conormal-area derivative in h(z), apply the cap stress jump, and integrate the tangential surface divergence. The surviving cap expression is partial_nu(H_Eulerian_prime) z-H_Eulerian_prime partial_nu(z), together with the negative full material-wall stress. The physical rim trace vanishes; artificial edge integrals q W_T.mu z are kept until cancellation.',
      'An exact bilinear identity; neither its terms nor its sum are shown small or of a favorable sign.',
      'II.2 and I.2 cap calculation, with complete physical boundary.',
      'Source-specific cancellation description; not a paid estimate.')
claim('II.7: old interior and moved-housing exterior comparison',
      'PROOF 1133-1192; Statement 316-333',
      'The old s0 has an H1 zero material extension, so its housing trace g0 is H1/2 after extension through blocked portions. Retain s0 inside the housing and use the actual moved-housing exterior Poisson extension of the pulled fixed trace. Equal boundary values give global H1 gluing. One can justify it by adding an exterior zero-trace correction to the old field across the smooth housing, without assuming the intersection region has a Lipschitz cusp boundary.',
      'Actual current housing exterior, with no continuation of a total field through a solid and no assertion that the zero-extended cap datum is smooth.',
      'Smooth housing trace/extension and complete exterior uniqueness.',
      'A different explicit comparison construction, not automatic flux matching.')
claim('II.7: exact residual, volume load, cap reaction and sphere',
      'PROOF 1193-1234; Statement equation (S)',
      'Subtract the exact old weak equation: ell=-D_lambda^I(s0,.)+cap[tilde(q_lambda)-tilde(q0)+(tilde(Lambda_lambda)-tilde(Lambda0))g0]. Integrating its volume part gives div[(C-I)grad(s0)]+k^2(j-1)s0 and the cap density tilde(q_lambda)+tilde(Lambda_lambda)g0-n_I.C grad(s0). Use either this strong split or the weak form, not both source copies. All exterior pieces are exact outgoing solutions so sphere45 has zero residual. The response identity contains the additional moved-Poisson increment.',
      'Complete conormal/DtN functional including physical area, possibly in a trace dual rather than L2. The u0-V_H alternative has residual -D_lambda u0 and the retained outer increment.',
      'Direct weak subtraction, normal signs and outgoing extension.',
      'Explicit residual distribution and missing price; no vanishing physical response.')
claim('II.8: old-field volume majorant',
      'PROOF 1236-1289, especially (8.3)',
      'On K=I intersect supp(W) the physical supported modes vanish. BE009 (4.2) yields O(h^(3/2)+|u|) lift error, with old root |u|=O(h^3), and (5.4) gives the old background O(h^(3/2)). AFFC (6.6) bounds gamma0=t_h alpha0 by C_c+e_c(h), with e_c=2(Delta_b+k Delta_G C_c)/(k g_K). Three-column Cauchy-Schwarz gives (8.3). The sharper OLD receiver lift h^(3/2)exp(-mu/h), after multiplication by gamma/t_h, is h^(-3/2)gamma, not h^(3/2)gamma.',
      'Old endpoint of the original fixed-housing compact parameter box only. Actual root-map/k norm conversions are retained. The W band need not lie wholly in the old receiver; no migration of that bound occurs.',
      'BE009 505-707, 708-807; AFFC 763-903, especially (6.6).',
      'Useful explicit historical majorant screening; possibly large and not a path lower bound.')
claim('II.8: trace majorant and full Poisson output',
      'PROOF 1291-1336, (8.4)-(8.5)',
      'The exact old measure decomposition g0 dS=sum gamma_j mu_hj+dnu_bg and all three TV bounds give sqrt(3)(C_c+e_c)M_TV+C_bg,tr h^3. This L1 bound supports separated kernel observation but cannot by itself bound a positive-order DtN difference in the required trace dual. The moved Poisson output integrates the actual kernel, g0 and J_H, restoring A_p rho_p^2 and all angular/annular modes.',
      'No unsupported L1-to-H1/2 upgrade, no differentiated C0 transfer error and no reselected h or amplitude.',
      'BE009 645-707, 929-1124; AFFC 763-903; W6 proof 448-500 for the exact historical measure interface.',
      'Quantifies available old information and its limitation; no carrying estimate.')
claim('II.9-10: noninferences and conditional consumer',
      'PROOF 1338-1390; RANGE_AND_BUDGET scalar allowance',
      'The same-instance scalar bounds give e_in/S>=2/5-33/128-1/32-1/192=203/1920. If the still-open increment were <=S/48, then ||F_a||_X<=5S/96 and e_in/2-5S/96>=S/1280. Complete-field continuity on the compact source-plus-collar path would give a first half crossing with e_out>=203S/3840. At an intermediate collar point the actual residual is F_lambda-Q_tail(lambda), so F_lambda alone is not the stopping criterion.',
      'A conditional implication only. No half-level, endpoint reentry, incoming56 price, or exact CB endpoint follows now.',
      'W6 statement R1-R4 and proof 283-330; W4 same-instance source applicability; AC6 original selectors.',
      'Inherited arithmetic consumer, not a new achieved half-step.')
claim('Range and costs: original frozen interval and actual debit',
      'RANGE_AND_BUDGET entire file; author_002 RANGE_AND_BUDGET',
      'The source leg uses t in [3/5,1] with unchanged Eulerian velocity; fixed right composition only rebases maps. The collar debit through lambda is lambda||W||_C^m. The source upper cost is (2/5)C_src,m from the actual root/radius velocity formulas. The displayed cutoff chain rule retains every delta^-j, physical k power and f derivative. Auxiliary partitions and comparisons add no physical motion.',
      'Finite fixed-order costs at the frozen positive geometry. No small global safe-ball test is imposed as a necessary condition, and no reentry certificate is inferred.',
      'AFFC 1017-1197; W4 proof 288-435; AC6 671-832; direct Faà di Bruno/product rule.',
      'Correct cost bookkeeping; does not pay a response budget.')

critical = [{
 'location': 'input/frozen/ACTUAL_FORCING_AND_MATCHING.md:274-280, especially line 280; identical author_001 companion:274-280',
 'issue': 'The asserted final equality in the weighted energy identity omits Re on the assembled complex cut pairing. The left side is Re B(v,exp(2 psi) conjugate(v)), and the middle expression is real, but the last side is -sum_c <J_c,Tr_c(exp(2 psi) conjugate(v))> with explicitly raw complex bilinear pairings. From Bv=-sum J one obtains the real part of that sum, not the sum itself.',
 'classification': 'Incorrect algebraic inference in a submitted supporting identity; not a counterexample to the actual physical path.',
 'evidence': 'Take the permitted real weight psi=0. For the full outgoing correction v, real C,j give Im B(v,conjugate(v))=-Im<Lambda45 g,conjugate(g)>=-k/(16 pi^2)||F_v||_L2(S2)^2 in the packet FF4 convention. Thus the unprojected right side generally contains a negative imaginary radiation term. Equality with its real part would require zero radiated correction, which the packet has neither assumed nor proved. No nonzero value of this particular frozen correction has been numerically or analytically certified by this review.',
 'scope': 'Localized to the last equality of the main companion weighted identity. PROOF Part II (5.4), lines 1019-1029, correctly takes Re of the forcing. Other identities are assessed individually; this report does not create partial registered acceptance.',
 'repair_hint': 'In a later authorized revision, replace the last side by -Re sum_c <J_c,Tr_c(exp(2 psi) conjugate(v))>. If a complex identity is intended, keep the full complex boundary term and the imaginary weighted cross term as well. Keep every source/cut contribution, retain the separate radiation identity, and leave the S/48 estimate open.'
}]
claims.append({
 'claim': 'Main companion section 5: forced weighted energy equality',
 'locations': 'ACTUAL_FORCING_AND_MATCHING.md 274-280; exact author_001 duplicate',
 'assessment': 'incorrect_as_written',
 'independent_reconstruction': critical[0]['evidence'],
 'exact_scope': critical[0]['scope'],
 'source_interfaces': 'Statement 58-66, 68-78; complete outgoing DtN energy; PROOF 1019-1029.',
 'novelty': 'A standard weighted identity, not a new carrying mechanism.',
 'terminal_contribution': 'No budget is paid; the omitted real part invalidates this supporting equality as submitted.'
})

first_arrow = {
 'statement': 'sup_{||zeta||_{Y*}<=1} |sum_c <J_(a,c), Tr_c z_(a,zeta)>| <= S/48',
 'definitions': 'B_a(t,z_(a,zeta))=zeta(Ot). J is the assembled compatible-skeleton residual of the specific PROOF I.4.3 local-solve comparison, including every source reaction and -Lambda44 Tr(d_a) on the receiver.',
 'equivalent_goal': '||F_a-F0||_Y <= S/48 by PROOF I (4.14).',
 'status': 'UNPROVED_AND_EXPLICITLY_NOT_CLAIMED',
 'not_a_supporting_gap': True,
 'distinction': 'This first unpaid carrying arrow is different from the first erroneous supporting equality in the companion. Neither missing payment nor a large upper bound proves actual path impossibility.'
}
review = {
 'packet': 'W8_PACKET001', 'review': 'W8_PUBLIC_REVIEW',
 'review_type': 'one independent nonauthor public mathematical assessment',
 'RH_MODE': 'AUDIT_RH',
 'allowed_history_visibility': 'Supplied input/TASK.txt, input/frozen and input/sources only; installed method skills. No external worker history or private memory.',
 'independence': 'Reviewer authored neither submitted proof. No other model, child, reviewer, search agent, native verifier or formalizer was invoked.',
 'verdict': 'wrong',
 'summary': 'The submitted supporting claims contain one retained algebraic error: the main companion weighted energy identity equates a real energy with an unprojected complex cut pairing. The other inspected supporting deductions are valid at their expressly scoped hypotheses, including the old-field majorants and conditional consumer. The open S/48 budget is not counted as a proof gap, because it is explicitly unclaimed. Classification D and no carrying payment remain the appropriate contribution description.',
 'critical_errors': critical, 'gaps': [],
 'repair_hints': critical[0]['repair_hint'] + ' No frozen file was repaired and no second review was performed.',
 'exact_per_claim_scope': claims,
 'novelty': {
   'basis': 'Comparison with the supplied W7 G/M/R/A/H/E and historical proof interfaces only; no claim of literature-wide priority.',
   'assessment': 'Modest constructive/diagnostic elaboration: self-contained moment repair, explicit positive finite subdivision, actual quotient-dual forcing norms and two fully specified comparison residuals. The energy inverse, stress/transpose and common-exterior cancellation are standard or already present in substance. None supplies a newly paid carrying estimate.',
   'not_inferred_from_correctness': True
 },
 'terminal_contribution': {
   'classification': 'D', 'description': 'NO_NEW_CARRYING_ESTIMATE',
   'certified_fraction_of_S_over_48': 0,
   'zero_fraction_meaning': 'No positive fraction is certified; this is not a measurement that the physical response is zero.',
   'half_level_certified': False, 'new_endpoint_certified': False,
   'endpoint_reentry_certified': False, 'path_impossibility_proved': False,
   'global_CB_result': False
 },
 'first_unpaid_arrow': first_arrow,
 'inherited_scope': {
   'W7': 'Actual verdict wrong; accepted=false; no partial acceptance and no mathematical premise imported from favorable review prose.',
   'W6': 'Public correct limited to R1-R4 and their stated supporting deductions; native BLOCKED. Only the actual scalar and stated historical representation interfaces used here were consumed.',
   'source_existence': 'Original W1/six-root/source-existence and W4 applicability interfaces retain their historical scoped status. No global re-certification or promotion of these foundations.',
   'source_majorants': 'BE009/AFFC estimates apply to the original fixed-housing/fixed-route compact source box and old endpoint. No differentiation of C0 error or transfer to moving collar is inferred.'
 },
 'external_reference_check': {
   'new_external_paper_theorems_consumed': [],
   'method': 'Exact local source statements and consumed proof interfaces were read and compared. W7 literature/architecture reports were diagnostic only; none of their published-paper theorems is adopted as a W8 premise.',
   'arxiv_tool_available_in_discovery': False,
   'arxiv_queries': 0, 'web_queries': 0,
   'reason_no_external_lookup': 'No new external-paper theorem is cited as a premise of W8. Embedded historical bibliography is inside the expressly retained source-existence boundary, not silently re-certified.',
   'unverified_diagnostic_citations': 'The external papers described in W7 diagnostic notes were not newly checked. Their titles and reports supply no proof or novelty priority claim in this review.'
 },
 'native_registration': 'BLOCKED',
 'native_registration_detail': 'BLOCKED_INHERITED_NOT_RETRIED',
 'native_accepted': False, 'fact_id': None,
 'native_registration_attempts': 0,
 'statement_sha256': st['sha256'], 'statement_bytes': st['bytes'],
 'proof_sha256': pr['sha256'], 'proof_bytes': pr['bytes'],
 'source_hashes_verified': len(source_checks), 'frozen_manifest_entries_verified': len(frozen_checks),
 'hashes_are_proof': False,
 'reproducibility': 'Read REPORT.md and READ_LEDGER.json, then check the displayed formulas at the exact cited lines. assemble_public_review.py only reproduces documents and file-identity checks; it does not verify the mathematics. HASH_AUDIT.json retains byte/hash results. No numerical PDE computation is claimed.',
 'review_complete': True, 'second_review_performed': False
}

read_paths = {x['path'] for x in read_records + embedded}
ledger = {
 'packet': 'W8_PACKET001', 'review': 'W8_PUBLIC_REVIEW',
 'line_numbering': '1-based, inclusive; decoded text line numbers. File hashes are over actual bytes, without line-ending normalization.',
 'personally_read': read_records, 'personally_read_embedded_author_texts': embedded,
 'byte_checked_only_files': [{'path': p, **meta} for p,meta in snapshot.items() if p not in read_paths],
 'truncation_recovery': [
   'W7 proof 209-312 explicitly reread after an initial display truncation; the complete G/M/R/A/H/E range 1-1544 was displayed and read.',
   'W6 proof 330-536 explicitly reread alone after combined-output truncation.'
 ],
 'limits': [
   'No personal full-file read is claimed for BE009, AFFC, AC6, W4 source files or W6 proof; the consumed exact intervals are listed.',
   'W7 proof appended metadata 1545 onward was not separately fully read in that carrier; separate W7 dependencies and external-reference files were read completely.',
   'Author/coordinator reading ledgers and old reviews were read as provenance, never adopted as this reviewer\'s reading or as proofs.',
   'No outside workspace source, external paper, numerical field array or historical private memory was read.',
   'Historical source-existence foundations beyond the declared interfaces remain inherited, not newly certified.'
 ],
 'skills_read_in_order': [
   'C:/Users/dell/.codex/skills/rh-workflow/SKILL.md',
   '.agents/skills/verify-sequential-statements/SKILL.md',
   '.agents/skills/check-referenced-statements/SKILL.md',
   '.agents/skills/synthesize-verification-report/SKILL.md'
 ],
 'operational_override': 'User public fallback prohibits native memory/validation/output persistence and other models. Skills supplied mathematical method only.'
}

write_json('PUBLIC_REVIEW.json', review)
write_json('READ_LEDGER.json', ledger)
write_json('HASH_AUDIT.json', {'checked_at_utc': datetime.now(timezone.utc).isoformat(),
                             'source_bindings': source_checks, 'frozen_manifest': frozen_checks,
                             'all_match': True, 'complete_input_snapshot': snapshot,
                             'embedded_author_text_checks': embedded})

# Append a machine-consistent per-claim account to the one human-readable report.
report_intro = (OUT / 'REPORT_BODY.md').read_text(encoding='utf-8')
parts = [report_intro.rstrip(), '\n## Sequential per-claim findings\n',
         'These local assessments explain the review; they are not partial registered acceptances. Locations without a filename refer to `input/frozen/PROOF.md`.\n']
for c in claims:
    parts.extend([f"### {c['claim']}\n", f"**Location:** {c['locations']}. **Assessment:** {c['assessment']}.\n",
                  c['independent_reconstruction'] + '\n', '**Exact scope:** ' + c['exact_scope'] + '\n',
                  '**Source interface:** ' + c['source_interfaces'] + '\n',
                  '**Novelty:** ' + c['novelty'] + ' **Terminal contribution:** ' + c['terminal_contribution'] + '\n'])
(OUT / 'REPORT.md').write_text('\n'.join(parts).rstrip() + '\n', encoding='utf-8')

state = {
 'packet': 'W8_PACKET001', 'review_state': 'COMPLETE_ONE_PUBLIC_REVIEW_STOP',
 'public_verdict': 'wrong', 'terminal_verdict': 'AUDIT_FAILED',
 'terminal_verdict_scope': 'Submitted supporting-proof correctness audit; not a refutation of the mathematical path.',
 'RH_MODE': 'AUDIT_RH', 'native_registration': 'BLOCKED', 'native_accepted': False,
 'fact_id': None, 'critical_error_count': 1, 'gap_count': 0,
 'first_unpaid_arrow': first_arrow['statement'],
 'claimed_mathematical_budget': 'D; no fraction of S/48 certified',
 'frozen_packet_modified': False, 'canonical_control_modified': False,
 'new_native_attempts': 0, 'other_models_or_children': 0,
 'numerical_scattering_or_formalization': 'NOT_RUN',
 'publication_performed': False, 'second_review_performed': False,
 'done_when': 'One complete public supporting-claim assessment and requested local artifacts written with actual byte hashes; now stop.',
 'done_when_satisfied': True
}
write_json('REVIEW_STATE.json', state)
write_json('STATE_DELTA.json', {
 'scope': 'Review-local record only; not a canonical project-state update',
 'public_review': 'W8_PUBLIC_REVIEW', 'public_verdict': 'wrong',
 'terminal_verdict': 'AUDIT_FAILED', 'classification': 'D',
 'native_registration': 'BLOCKED', 'native_accepted': False, 'fact_id': None,
 'canonical_changes': [], 'promoted_claims': [], 'route_changes': [],
 'first_unpaid_arrow': first_arrow['statement'], 'stop_after_this_report': True
})
(OUT / 'RESULT.md').write_text(
    '# One public review result\n\nTerminal verdict: **AUDIT_FAILED** (supporting-proof audit). '
    'Public verdict: **wrong**.\n\nSee [REPORT.md](REPORT.md) and [PUBLIC_REVIEW.json](PUBLIC_REVIEW.json) for the single complete assessment. '
    'One missing-real-part error is retained at main companion lines 274-280. '
    'Classification D; no carrying budget paid. This is not a path refutation. '
    'Native registration remains BLOCKED; native_accepted=false; fact_id=null.\n', encoding='utf-8')
(OUT / 'DEPENDENCY_GRAPH.mmd').write_text('''flowchart TD
  H[Inherited original source-existence scope unchanged] --> G[Actual frozen geometry and complete fields]
  B[BE009 and AFFC exact old-box interfaces] --> M[Old endpoint majorants only]
  G --> F[Full forcing and finite-cell duals]
  F --> C[Two admissible comparisons and complete residuals]
  M --> C
  C --> T[Full transpose cut-sum identity]
  T -. unpaid .-> U[Joint cut sum at a bounded by S/48]
  W6[W6 scoped scalar packet] --> Q[Conditional actual first half]
  U -. conditional .-> Q
  X[Companion 274-280 missing real part] --> V[Public verdict wrong]
  N[Native BLOCKED] --> V
''', encoding='utf-8')

# Local artifact consistency only. No native schema-validation tool or registration.
loaded = json.loads((OUT / 'PUBLIC_REVIEW.json').read_text(encoding='utf-8'))
assert loaded['verdict'] == ('wrong' if loaded['critical_errors'] or loaded['gaps'] else 'correct')
assert loaded['repair_hints'] and loaded['native_registration'] == 'BLOCKED'
assert loaded['native_accepted'] is False and loaded['fact_id'] is None
assert not (OUT / 'verification.json').exists()
for p in OUT.glob('*.json'):
    json.loads(p.read_text(encoding='utf-8'))
unchanged = all(digest(ROOT / p) == meta for p,meta in snapshot.items())
assert unchanged, 'Input changed during artifact assembly'
(OUT / 'LOCAL_CHECK_LOG.txt').write_text(
    f"Sources matching bindings: {len(source_checks)}/{len(source_checks)}\n"
    f"Frozen manifest entries matching: {len(frozen_checks)}/{len(frozen_checks)}\n"
    f"Author text embeddings checked (line-ending/outer-empty-line normalization where needed): {len(embedded)}\n"
    f"Statement: {st['bytes']} bytes SHA256 {st['sha256']}\n"
    f"Proof: {pr['bytes']} bytes SHA256 {pr['sha256']}\n"
    'JSON parse and public-verdict consistency: PASS\n'
    'Input snapshot unchanged after writing review: PASS\n'
    'No native calls, verification.json, numerical PDE calculation or formal proof performed.\n'
    'These are file-integrity checks only, not proof of mathematical correctness.\n', encoding='utf-8')
checksum_lines = [f"{digest(p)['sha256']}  {p.relative_to(OUT).as_posix()}"
                  for p in sorted(OUT.rglob('*')) if p.is_file() and p.name != 'CHECKSUMS.sha256']
(OUT / 'CHECKSUMS.sha256').write_text('\n'.join(checksum_lines) + '\n', encoding='utf-8')
print(json.dumps({'public_verdict': 'wrong', 'critical_errors': len(critical), 'gaps': 0,
                  'per_claim_findings': len(claims), 'source_bindings_matched': len(source_checks),
                  'frozen_entries_matched': len(frozen_checks), 'inputs_unchanged': unchanged,
                  'native_registration': 'BLOCKED', 'report': str(OUT / 'REPORT.md')}, indent=2))
