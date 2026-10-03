# R1 FIRST REPORT — independent nonauthor review of submission02

Audit verdict: **PROVED**, scoped to the independent local theorem and to the old-section application as an implication under its explicitly retained premises.

No carrying mathematical error or unresolved implication was found in the assigned theorem at its declared standard PDE/functional-analysis level. This is one independent reviewer assessment. It is neither verification-service acceptance nor root adjudication, and it does not certify existence of the hypothesized states or any original CB/SC endpoint.

## Identity, byte binding, and immutability

- Assignment: C104 / c018_topology/T009, R1, fresh NONAUTHOR, RH_MODE = AUDIT_RH.
- Requested model: gpt-6-astra; requested reasoning effort: ultra. Backend: UNKNOWN. No configuration inspection or model-routing change was made, and no separately attested backend/model execution record is available to this reviewer.
- fork_context=false as assigned; no descendants or nested model requests.
- Inputs: only the named submission02 STATEMENT.md, SERVICE_PROOF.md, BINDING.json, and CHECKSUMS.sha256.
- STATEMENT.md: 6437 bytes; SHA256 a27e3528d325339dc9671cb58efd71a44b72cdc37b22bca818638c4b956cc20c.
- SERVICE_PROOF.md: 36007 bytes; SHA256 22c14ab78d639aa648f21dd9262e32cf568dafafce176cb3954fde6a3919e3f5.
- BINDING.json SHA256 fd8e453ef69097a3a431f5ef42b38515cb049162520cf2c4587c9f26437f1a12.
- CHECKSUMS.sha256 SHA256 32c2b11d4b7a1e0b67990b902d53f84e9f1b42548a8e9339cee028f7c22e3059.
- The two mathematical-input hashes matched the requested hashes at initial inspection and again at 2026-10-03T12:22:05.3425624Z. I did not read the separately listed PROOF.md, DEPENDENCY_SCOPE.md, OLD_SECTION_APPLICATION.md, or VERSION_SCOPE.md. The appended sections actually present in SERVICE_PROOF.md were reviewed.
- This FIRST_REPORT is written once. Its later computed hash belongs in a separate freeze record; later commentary or addenda must not edit these bytes.

Line references below refer to SERVICE_PROOF.md, numbered 1–343, or to STATEMENT.md as S001–S080 in the local read transcript.

## Exact scope and quantifiers reconstructed

The local class fixes frequency one, the plane p(y)=exp(iy3), v=1/10, u in [2/25,9/100], and chi modulo 2pi. The sources are exactly the stated h0,z and h3,z, with q_z=exp(i chi)(h0,z+zeta h3,z), zeta=u+iv, and epsilon=1-t. The shift z is a real spatial translation: the defined real-space h_l is evaluated at y+z e3. No complex translation or extra complex control is introduced.

For each finite K, both actual walls are smooth real axisymmetric radial graphs, their C3 displacements and |z| have sum at most Kt, and the true volume barycenter of A is zero. The actual exterior Dirichlet solution has zero trace on the entire outer wall. The class does not assume a differentiable selected branch, reflection symmetry, a finite harmonic expansion, or simple spectrum.

The monopole response estimate is for the determined load f=exp(i chi)h0,z/zeta. The later definition of a response for other incident variations is used for f_all in (R), not to assert a positive lower wall norm for a zero or arbitrary unrelated load. I did not broaden that monopole quantifier. The two specified incident variations are entire Helmholtz solutions, as are the source derivatives used in their reconstruction.

For each allowed state and each allowed pair of real axial profiles within Kt of P1,P2 in C2, every real smooth response satisfying both displayed complete response equations is covered. A response is not assumed to exist or be unique. The proof only needs reality, not an additional axial restriction on response speeds. The residue coefficients are well-defined because 1,P1,S,P2,S remain linearly independent for small t. The true s is recovered from the actual inner-wall barycenter functional; it is not an independent discarded gauge.

The conclusions checked are the trace lower bound of order t, the centered-wall lower bound of order t for the monopole, and (R) for all real u/chi rates, even unbounded scaled rates. Constants are existential and uniform for the stated K-class. There is no assertion of a numerical value, actual-state nonemptiness, inverse upper bound, integrability, or global endpoint.

## Dependencies and regularity boundary

I reconstructed using the displayed radial ODE/recurrences, exact rational algebra, the outgoing Green kernel and jump relation, exterior uniqueness, standard local elliptic estimates on smooth uniformly controlled domains, compactness, traces, and Green's formula. No public paper, prior project verdict, certificate, old inverse, author report, peer report, or service verdict was used.

The standard analytic facts needed have their usual applicable hypotheses here:

1. Smooth closed surfaces with a uniform C2 neighborhood of a sphere admit the combined-layer boundary operator on L2. The weakly singular kernels, including Jacobians, satisfy the displayed uniform bounds.
2. The exterior Helmholtz Dirichlet problem has the outgoing uniqueness property. Smooth boundary data give the corresponding classical solution, with local Sobolev regularity up to its real boundary.
3. A uniformly controlled C2,1 collar gives the H3 Dirichlet estimate for H^{5/2} boundary data; a C3 bound supplies that control. Uniform H2 Dirichlet estimates on a fixed smooth shell require uniformly Lipschitz elliptic coefficients, which the pulled coefficients possess.
4. H1 bounded sets on the fixed bounded shell are precompact in L2, and H2 functions have gradient traces in H^{1/2}. H3 in dimension three embeds in C^{1,alpha} for alpha<1/2.

These are standard PDE-level dependencies, not claims of formal verification. No smoothness beyond the uniform C3 wall budget is required for the estimates actually used. Individual actual walls are smooth; their higher derivatives need not be uniformly bounded.

## 1. Exact seed, endpoints, and the complete spectrum

I independently reconstructed the polynomial calculation by reducing r^2 to s_* r-p_*, applying the given A_l,B_l recurrence, forming the determinant A_l,1 B_l,0-B_l,1 A_l,0, and substituting s_*^2=(2p_*^2+35p_*+75)/5. Exact BigInt rational arithmetic reproduces every Q0,...,Q6 printed in lines 21–25. Source, returned output, and failed preliminary tool attempts are preserved alongside this report.

The endpoint argument is valid without approximate root locations. The positive integral of x^4(1-x)^4/(1+x^2) is 22/7-pi; the eight-term alternating integral lower bound is 135904/45045>3. Hence pi^2<10, which gives 0<T<5 from its explicit formula. Since ab=T and b>6, a<5/6. For the tighter outer bound, use the actual rational upper bound on pi:

    pi^2+T < (22/7)^2+5 = (27/7)^2,
    b = pi+sqrt(pi^2+T) < 22/7+27/7 = 7.

Thus the apparent use of a crude square-root bound in line 7 is not a gap. The stated strict endpoints follow from the available inequalities.

Q1,Q2 are positive; Q4,Q5 are negative. For Q6, dividing its positive part by p_*^2 and using 0<p_*<5 gives at most

    163863*5 + (189126/5)*25 + (5901/5)*125
    = 1912470 < 3206385.

Consequently Q6<0. For every l>=7, the radial energy identity has strictly positive potential l(l+1)-r^2, because r<=b<7 and l(l+1)>=56. It excludes every remaining possible resonant degree, including all azimuthal components. The fixed-degree radial Dirichlet solution space is one-dimensional. The axial eigenspace is therefore exactly two-dimensional, and the full seed eigenspace has dimension eight; no simple-eigenvalue assumption is hidden here.

The Wronskian sign is correct:

    phi_l'(a) = j_l'(a)y_l(a)-y_l'(a)j_l(a) = -a^-2.

For real r>0, H_l(r) cannot vanish because j_l,y_l have nonzero Wronskian. Dividing H_l(b) by H_l(a) gives Im E_l=-phi_l(b)/|H_l(a)|^2. At a resonant degree, the real Bessel vectors are proportional; the Wronskian gives phi_l'(b)=-1/(b^2 E_l). E0=a/b, and the explicit l=3 polynomials give the displayed real E3.

Finally,

    j_l(b)-E_l j_l(a) = i phi_l(b)/H_l(a),

so the complete plane coefficient is exactly (2l+1)i^{l+1}phi_l(b)/H_l(a). Degrees seven and eight are both nonzero. Their use later is a bounded functional of a complete equation, not a truncated forward model.

## 2. Full exterior operator and physical normal regularity

The outer and inner surfaces have a uniformly positive separation for small t. All outgoing potentials here are defined in the entire connected exterior of A. Only their traces are taken on B; nothing is evaluated through the opponent's solid.

For the combined trace operator, N is the unnormalized material normal and J its length. Orthogonality of N to the tangent plane makes N(omega).(X(theta)-X(omega)) quadratic at the diagonal. Taylor expansion for two C2-close embeddings preserves this cancellation in their difference. Hence both kernel differences are bounded by C times the C2 displacement times |theta-omega|^-1. This is integrable uniformly on the two-dimensional sphere in both variables, so the complete L2 operator norm tends to zero by Schur's inequality.

On the sphere the eigenvalue is

    i a^2 H_l(a)(j_l'(a)-i j_l(a)).

Neither factor vanishes. Its large-l limit is 1/2: the leading product from H_l j_l' is l/(2l+1), and the remaining term tends to zero. Together with finitely many nonzero lower degrees, this proves bounded invertibility on the entire spherical L2 space. A small operator-norm perturbation gives a uniform actual inverse. This inverse is the exterior combined-field inverse, not a shell spectral inverse or high-row inverse.

Evaluation of the resulting potential on B has a smooth separated kernel. Both that evaluation operator and its dependence on geometry converge in norm. Thus E_S is uniformly bounded on L2, and E_S d_n/t_n converges whenever d_n/t_n converges. The proof does not incorrectly apply unnormalized continuity to a normalized residual.

For clarity, the normal-regularity step can be reconstructed entirely within an exterior collar. The explicit comparisons in section 3 have boundary discrepancies O(t) in C3. Their outgoing corrections have L2 layer densities O(t), giving O(t) bounds of every needed derivative on a fixed surface separated from A. Choose a fixed sufficiently thin collar between A and such a nearby outer surface. Its Dirichlet Poincare constant is uniformly small, so -Delta-1 is coercive there after lifting the boundary data. The H1 estimate is O(t). Uniform H3 Dirichlet regularity then yields an O(t) H3 correction on a smaller collar, from the H^{5/2} traces and uniform C2,1 graph control. Sobolev embedding gives uniform convergence of its first derivatives up to A. This supplies explicitly the interior-norm control used in line 59 without encountering a shell resonance. It is a standard justification of the stated collar estimate, not a new assumption or a changed mathematical object.

At B the separated potential gives derivative convergence directly. Therefore the actual material normal data converge uniformly to gamma(1+zeta P3) and alpha+zeta beta P3. The real projection gives b_R tending uniformly to alpha, so b_R and its actual-surface integral are nonzero for small t. All multiplication factors and the entire physical wall operator L_S are uniformly L2 bounded.

## 3. Actual compactness, the source center, and the affine state equation

A uniform bound on the C3 norms of rho_i/t gives a C2-convergent subsequence on the compact sphere. z/t and the source parameters have convergent subsequences as well. Reality and axiality are preserved. The exact first moment is proportional to integral mu(a+rho_A)^4, so its first-order limit imposes integral mu H_A=0. No assumed O(t) convergence of u or chi is needed.

The comparison identity

    phi_l = -i H_l(a)j_l + i j_l(a)H_l

constructs V_l,z independently of the unknown field. Its sole multipole singularity is -z e3, strictly inside A for small t. It solves Helmholtz everywhere in the actual exterior, and V_l,z-h_l,z is outgoing. Exterior uniqueness therefore proves (3) on the full domain.

On each seed sphere, both the angular-shift and phase derivatives multiply the zero boundary value. The radial first-order displacement is H_i+Z mu, with a plus sign, because the field is evaluated at y+z e3. Thus (4) and (5) have the stated factors gamma, alpha, beta. The explicit collar Taylor remainder divided by t vanishes uniformly. Applying E_S to these normalized data is legitimate by section 2.

The complete actual zero, divided by t exp(i chi), gives

    L0 k + zeta_* L3 k + exp(-i chi_*) M0p = 0.

All actual walls, source terms, center motion and angular modes remain. Using each current parameter's exactly resonant seed avoids a spurious assumption about parameter convergence rates.

## 4. Value-trace lower bound

Failure of a uniform order-t estimate produces a sequence with normalized monopole trace tending to zero. Since zeta is bounded away from zero, L0 k=0. For each degree outside {0,3}, reality of both geometric coefficients and Im E_l!=0 force both coefficients to vanish. At the two resonant degrees the real equation gives

    k_A=x0+x3 P3,
    k_B=x0+(bE3/a)x3 P3.

The first-moment condition then forces Z=0. Multiplication by P3 raises the degree of k by at most three, so L3 k has degree at most six. The affine state equation contradicts the nonzero degree-seven coefficient of M0p. This contradiction proves the stated uniform existential constants even if the class is empty for some sufficiently small t. It does not prove class nonemptiness.

## 5. Full shell eigenfunctions, mass normalization, normals, and Green rows

For each positive-t actual zero, Re U and Im U are independent real axial eigenfunctions of the actual shell at eigenvalue one. If they were dependent, a constant phase would make U real on the shell. Analyticity propagates this through the connected exterior. For a fixed state, all regular finite source modes and the outgoing scattered part are O(1/|y|), whereas the plane contributes t and it along the two paths given in line 115. No single phase makes both limiting nonzero values real. This proves independence using the actual field.

After pulling a hypothetical three-dimensional actual axial eigenspace to the fixed shell, energy bounds and compactness would give three L2-orthonormal seed eigenfunctions. That contradicts the independently established axial dimension two. Hence the actual axial eigenspace is exactly two-dimensional for sufficiently small states. The proof makes no claim that all seven spatial l=3 directions persist.

For any mass-orthonormal actual basis the pulled weak equation and A_n,J_n tending to I,1 give strong L2 convergence. The energy identity then gives convergence of the H1 seminorm and hence strong H1 convergence. Uniform H2 estimates hold because A_n are uniformly C1 elliptic. In

    -Delta(u_j,n-u_j)
      = J_n u_j,n-u_j + div((A_n-I)grad u_j,n),

the last term tends to zero in L2 by C1 coefficient convergence and the uniform H2 bound. The fixed-domain H2 estimate upgrades convergence to strong H2. The gradient trace theorem and the actual inverse-transpose normal and area factors give the required true normal convergence in L2. This is sufficient for every divided-by-t Green integral; no higher normal convergence is tacitly used.

The unshifted seed eigenfunctions, though singular at the origin, are defined on the entire actual shell, since the origin lies inside A. Green's formula uses the shell normal -nu_A on its inner boundary and +nu_B on its outer boundary. It gives exactly the difference of the two integrals in lines 129–130. Taylor expansion of the explicit seed traces yields H_i, not k_i, in the resulting rows. A change from the limiting normalized basis to the seed basis is invertible, so every entry D_ij=0 is retained.

For the hypothetical kernel tangent above, direct Legendre integration gives D00=D03=0, including the exact mixed-row cancellation, and

    D33=(4pi/7)[a^-2-(b^2 E3^2)^-1]x0.

The strict rational bound |E3|/(a/b)<775/11232<1 was checked exactly. Thus the bracket is nonzero. These rows correctly force x0=0 while leaving the paired P3 tangent, which the independent full plane argument already excludes. There is no replacement of eigenspace mass normalization by an informal two-vector guess.

## 6. Complete high/core reconstruction and the weighted constant

For a complex function F, R_zeta F and S_zeta F are real and F=R_zeta F+zeta S_zeta F. Decomposing exp(-i chi)U this way gives two real shell solutions vanishing at both walls. For the inner-zero solution belonging to an entire Helmholtz incident f, Green gives the complex equalities

    integral_B b_R M_S f = integral_B b_I M_S f = 0.

For w=P_A[a_S y], Green instead gives

    integral_B b_R E_S(a_S y) = integral_A a_R a_S y,

and the analogous I identity. Taking S of the R identity and R of the I identity cancels the inner integrand because a_S=a_R+zeta a_I and y is real. These are exactly the weighted-zero identities for A_S y and e_S(f). This verifies both actual datasets, not just one scalar conservation condition.

Consequently C0=-omega_1 C1-omega_2 C2, with actual surface area and actual b_R. Since the denominator tends to alpha times the area of the b sphere, it is uniformly nonzero; omega_j tends to zero.

Let v_f=M_S(exp(-i chi)f)-E_S(a_S y). The recovered real k=-R_zeta v_f/b_R makes the R component of v_f+b_S k vanish. Its S component is

    J_b v_f = (e_S(f)-A_S y)/c0.

Therefore the full phase-restored residual is exactly

    L_S(y,k)+M_S f
      = -exp(i chi)zeta/c0 * sum C_j(Pj,S-omega_j).

This checks the phase, sign, normalization, all high rows, and the weighted constant in (10).

The true barycenter derivative is |A|^-1 integral y3 y dS because the base barycenter is zero. Divergence gives ell_S(tau_A)=1. With D=partial_3-i, Dp=0 and Dq_z=partial_z q_z. Since U vanishes on each actual wall, DU has wall values exp(i chi)a_S tau_A and exp(i chi)b_S tau_B. Its differentiated scattered part remains outgoing. Exterior uniqueness gives L_S(tau_A,tau_B)=epsilon M_S Dq_z with the positive sign in (11). Splitting (y,k)=X+s tau now proves (12). In particular the translation example has X=C=0 and s=-t as claimed; centering alone cannot remove s.

## 7. Centered-wall lower bound without an inverse upper estimate

The derivative recurrence for j_l P_l is exact. Resonance removes the -i h0 and -i h3 terms after applying M0. The remaining W0 has only degrees 1,2,4, with

    (W0)_4=-(4/7)exp(i chi)zeta H3(a)phi4(b)/H4(a).

The coefficient is nonzero and uniformly bounded away from zero on the compact source cylinder. The degree-four functional first controls s in any real combination of W0 and the two degree-one/two residue columns. After subtracting that term, orthogonality controls the two real residue coefficients. This establishes (14) as a forward finite-column bound.

Actual profiles, weighted constants, source parameters, normal data and E_S all converge in precisely the norms needed to perturb this finite family. Hence (15) follows from the exact equation and the uniform forward L_S bound. It is not an assumed inverse estimate.

If the centered monopole walls were o(t), the monopole trace upper bound from the explicit comparisons and (15) imply C,s=O(t). The proof correctly retains nonzero subsequential limits c and A. Dividing the full equation by t and multiplying by zeta_* exp(-i chi_*) gives (16), including the square zeta_*^2/c0 on the residue. The weighted constant disappears only after the justified bounded C/t limit and omega_j tending to zero.

Every extra term in (16) has degree at most four. The nonreal E_l multipliers force both real wall limits to have zero coefficient for every l>=5. Thus k has degree at most four. The already established affine state equation would then have its non-plane part supported in degrees at most seven, contradicting degree eight of the plane. This proves the wall-only lower estimate even when the core is nonzero. No core-only conclusion follows.

## 8. All-order real obstruction and arbitrary rate cost

First, the general-rate trace algebra is exact. At an actual zero, M_SH=-tF_S, with F_S=M_Sp/epsilon. Also

    M_SH3=-(t/zeta)F_S-M_S f0,
    M_S(iH)=-itF_S.

Since 1/zeta=(u-iv)/(u^2+v^2), direct substitution yields

    M_S f_all=(1-A_rate+i B_rate)F_S-kappa A_rate B_S
             =F_S+A_rate G_S+B_rate I_S.

All rates multiplying physical responses remain real. Combining with the independently checked reconstruction puts +s W_S on the left of (18).

For the infinite-degree obstruction, take L0 k=c M0p+Q with Q of degree at most four and real bounded axial k. For every l>=5, the radial determinant is nonzero. Taking imaginary parts cancels that determinant exactly and gives

    gamma k_A,l=(2l+1) Im[c i^(l+1) conjugate(H_l(a))].

The sign gamma is correct: Im(-gamma E_l k_A,l)=gamma phi_l(b)k_A,l/|H_l(a)|^2. No uniform lower bound on these small determinants is necessary.

I checked the complete Frobenius series, not a finite Bessel asymptotic fit. For the irregular exponent -l-1 the consecutive absolute coefficient ratio at fixed a is

    a^2 / (2m |2l-2m+1|).

For 1<=m<=l, m(2l-2m+1) is concave with endpoint minimum l. For m>=l+1, m(2m-2l-1) is increasing and at its first point is l+1. Thus every ratio is at most a^2/(2l), including beyond the apparent transition in the irregular series. The full infinite relative remainder is O(1/l). The regular series has ratio a^2/[2m(2l+2m+1)] and the same conclusion. There is no unexamined late tail.

Writing c i^(l+1)=A_l+iB_l gives the right side as (2l+1)(B_l j_l(a)-A_l y_l(a)). Boundedness of the real function gives |k_A,l|<=(2l+1)||k_A||infinity. On odd l, A_l equals plus or minus Re c; on even l it equals plus or minus Im c. The irregular magnitude grows faster than any polynomial while the regular magnitude tends to zero. Each parity subsequence separately excludes its corresponding nonzero component. Hence c=0. This addresses both phases of a general complex c.

For a limit of actual states, the normalized columns in (22) converge as whole L2 functions. If a real relation among F,G_*,iF,W_* has nonzero G_* coefficient, solving for L0k gives exactly (19), with the displayed phase-reduced c and degree-at-most-four Q. The all-order result forces c=0, then finite support of k, then the degree-eight contradiction with the actual affine state. If the G_* coefficient is zero, degree eight forces the F and iF coefficients to vanish, and degree four forces the W_* coefficient to vanish. This proves real independence at every possible normalized actual-state limit.

The uniform estimate (23) follows by contradiction with unit real coefficient vectors and normalized C3 state compactness. It does not follow merely from four individual lower norms, and it does not assume bounded scaled rates. By homogeneity it holds for every real coefficient vector, however large. Apply it to (1,A_rate,B_rate,s), then use the uniformly bounded residue profiles and the forward L_S operator in (18). This proves exactly (R), with the stated square root, for arbitrarily unbounded real rates and recovered s.

When both core coordinates vanish, the weighted constant vanishes too and the same bound is a centered-wall lower cost. This is a restriction on any feasible complete tangent, not a claim that such a tangent is feasible or infeasible.

## 9. Geometry, original data, special trial, and conditional application

Positive radii and the strict gap follow from small Kt. A radial displacement cut off near the origin extends each boundary graph to a smooth diffeomorphism of a ball. Each material is therefore ball-like, simply connected, and has spherical boundary. Radial escape and motion on a containing large sphere show its entire exterior is connected. This establishes the described selected SC/CB membership, without claiming a theorem about arbitrary topology. Outside B, the actual total field agrees with the B-obstacle solution by outgoing exterior uniqueness. The two real zero walls are preserved.

Surface Jacobians are uniformly bounded above and below, so actual-surface and radial-pullback L2 norms are uniformly equivalent. A fixed continuous embedding from a stronger norm gives only the stated lower-bound implication.

For the special real-rate trial, A_rate=1 and B_rate=0 correspond to

    dotu=(u^2+v^2)/(epsilon t u),
    dotchi=v/(epsilon t u).

Its trace is -kappa M_S f0/t. Therefore scaling any monopole response by -kappa/t gives the indicated complete response, and its centered-wall lower cost is positive uniformly in u. This uses real linearity of the response equations, not a complex inverse or uniqueness assumption.

With an orthogonal O satisfying Oe3=d and positive original frequency k, y=kO^T x gives y3=k d.x and transforms the equation back to Delta_x+k^2. Outgoing conditions, both wall zero traces, topology and the centering convention transform correctly. Lengths and the relevant norms rescale by fixed powers of k. This does not make the t<1 auxiliary illumination a single original plane.

The appended old-section application is explicitly conditional. Under its displayed iteration estimates, A_*e0<1/2 implies (A_*e0)^{2^n-1}<=1, so the two geometric-series bounds with ratios 2^-40 and 2^-25 follow. The fixed retained width and margins, also assumed there, support Cauchy estimates on a common smaller neighborhood. The meridian divided difference extends at both poles; transport and inversion of a near-identity sphere map give O(t) radial C3 displacements. For transported fixed Legendre profiles the same O(t) geometric control gives the required C2 profile control. Volume and first-moment formulas give a true barycenter shift O(t). Translating by -z e3 and multiplying the field by exp(-iz) preserves the plane and gives exactly the stated q_z.

This verifies the conversion of the written estimates and geometric premises into the new theorem's budgets. I have not independently established that the original corrected C095 construction, its analytic norm/certificate hypotheses, full high solver, or selected exact control zeros actually exist and satisfy those premises. Their validity and precise historical realization are explicitly retained assumptions of this application, not evidence supplied by the standalone theorem. No such historical input is indispensable for the independent local theorem. An unconditional claim of an attained old subclass would require those exact construction and certificate inputs and is outside this review.

## Errors, gaps, first unsupported arrow, and repairs

- Within the independently stated local theorem and the conditional implication: no carrying error or gap identified.
- First unsupported arrow within that theorem: none found.
- First unestablished extension outside scope: the independent local theorem does not establish the complete old construction/certificate premises or nonemptiness of the actual state class. Those cannot be promoted from this report.
- Required mathematical repair to the frozen object: none identified. I did not write or accept a carrying patch.
- The primary logical limitations are real: no actual-state or response existence, no new nonlinear continuation, no inverse upper estimate, no endpoint pair, and no global CB/SC result are obtained.

## Exposure, tools, computation, and request accounting

Before this first report I read only the four authorized packet files and my own outputs. The first combined packet display was truncated at the tool-display layer; subsequent numbered reads covered all 343 proof lines and all 80 statement lines. The binding metadata was inspected as expressly authorized; its prior-packet metadata was not used as mathematical evidence. No author directory, top-level RESULT, prior-stage report, source note, other review directory, peer report, or verifier report was inspected. I did not search shared memory.

The only memory operations were append-only, role-tagged memory_append calls for problem_id c018_topology/T009: one start event and two verification_reports records before this report. They returned success. No memory_init, metadata reset, history rewrite, or branch alteration was performed. The expressly authorized shared append-only memory is the sole write location outside the assigned R1 artifact directory.

Actual local operations were limited to input reads, line numbering, hashes, the clock printed with the final hash check, creating/inspecting the assigned R1 directory, writing review evidence, and the following small exact arithmetic:

1. Wrote exact_algebra.py containing a rational recurrence/check script. The attempted command returned exit code 9009 and no output. That script did not successfully run; no Python result is claimed.
2. A first JavaScript wrapper failed before execution with SyntaxError: Unexpected identifier '$', caused by unescaped nested template literals. Its exact failed request is saved separately.
3. Saved a corrected exact_algebra.js and executed its body with the existing functions.exec V8 Function constructor. It uses BigInt fractions and no external/project-code imports. All rational checks passed; the complete returned output is saved.

There were no new numerical scattering calculations, floating-point root searches, scans, optimizations, continuation runs, external/model tests, downloads, installs, service changes, verification-service calls, formalization runs, descendants, or asynchronous mathematical requests. There were no Goal, Git/GitHub, account/configuration, database, or archive actions.

Evidence includes exact_algebra.js, exact_algebra_v8_output.txt, exact_algebra.py, python_attempt.json, algebra_requests_and_errors.txt, failed_js_request.txt, authorized_packet_read_raw.json, and separate binding/freeze/account records. The JavaScript function body can be rerun in a BigInt-capable V8 runtime to reproduce the exact arithmetic; the analytic arguments above are the evidence for the PDE, infinite-degree, and compactness claims.

No model, tool computation, reviewer, or verification-service request is pending. The remaining administrative actions are recording this report's hash, appending its role-tagged memory pointer, returning it to the lead, and awaiting the lead's close_agent. The R1 context has not been closed by this report, and no lead closure or final acceptance is claimed.
