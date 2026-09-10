# Complete shell and mismatch research candidate M94

All claims below are scoped. No complete original uniqueness proof or physical counterpair is claimed.

# Complete bound source: .runtime\generation\results\relay001\continuation_016\SCOPED_STATEMENT.md

# Statements for separate controller verification

RH_MODE=RETHLAS_ONLY. These are scoped author claims, not the original
terminal theorem. Complete proofs are in PROOF.md, with the same numbering.

1. For a connected exterior Helmholtz field U=c exp(ik d·x)+O(1/|x|),
   c!=0, Re U and Im U are independent over R on every nonempty open subset.
2. For two original smooth sound-soft obstacles with connected individual
   exteriors and the same full complex far field, let E be the unbounded
   common-exterior component. Every nonempty component Q of
   G_j\closure(E) carries at least two independent real H1_0(Q) eigenfunctions
   at k^2. A distinct pair has at least one such component. In consequence
   |Q|>=12 pi^2 (3/5)^(3/2)/k^3. No regularity of partial Q is assumed.
3. The balls of dimensionless radii a and a+pi have identical scattered
   fields for auxiliary j_0 illumination. For a=pi/2, a neighbourhood of
   this ordered nested pair cannot support equal-data pairs for any real
   nonzero epsilon in (1-epsilon)j_0+epsilon p. The formal first-order
   plane-forced inner height has factorially growing even-degree coefficients
   and is not a distribution.
4. Two concentric balls illuminated by the original coefficient-one plane
   wave have identical complex far fields only if their radii are equal.
5. With alpha,beta the first two positive j_1 roots, the entire auxiliary
   wave I_0=j_1(k|x|)[x·e_1+i x·e_2]/|x| produces zero scattered fields for
   the two balls. The intervening shell eigenvalue k^2 has multiplicity
   three, and the field has nonconstant phase. This is not original
   illumination and is not a counterexample to the original target.
6. A differentiable real-wall equal-data deformation of this last seed
   toward (1-epsilon)I_0+epsilon p must satisfy the complete coupled
   equations (M) in PROOF.md. The associated Legendre identity (L) and
   recurrence (REC) are exact. Existence of a rapidly decaying solution of
   (M), nonlinear deformation, and continuation to epsilon=1 are NOT claimed.

The Decimal tables are exploratory observations. They are not included as
claims of interval certification, infinite convergence, or physical equality.
The original target remains unresolved and is reproduced in blueprint.md.

# Complete bound source: continuation_016\mismatch_volume_sharpening\STATEMENT.md

# Sharp two-sign volume obstruction for filled mismatches

RH_MODE=AUDIT_RH. Visibility: the current native definitions and complete
Lemmas 1–2, the exact original-class statement, and the specifically read
primary source recorded in SOURCES_AND_SCOPE.md. Requested configuration:
gpt-6-astra / ultra. Effective backend identity: UNVERIFIED.

This is a new independently derived candidate, awaiting fresh verification.
It does not claim either original inverse-scattering alternative.

## T1. A general variational statement

Let k>0 and let Q be a nonempty bounded open subset of R^3. Define H^1_0(Q)
as the closure of C^\infty_c(Q) in H^1(Q). Suppose there are two linearly
independent real functions u_1,u_2 in H^1_0(Q) satisfying

    integral_Q grad u_j · grad phi = k^2 integral_Q u_j phi
    for every real phi in H^1_0(Q), j=1,2.

Then

    |Q| >= 8 pi^4 / (3 k^3).                                      (1)

No connectedness, Lipschitz boundary, classical boundary trace, or finiteness
of nodal components is assumed in T1. The bound is attained by the abstract
Dirichlet problem on a disjoint union of two balls of radius pi/k.

## T2. The original physical filled-mismatch components

Fix the original k>0 and d in S^2. Let D_1,D_2 be bounded open sets with the
original smooth one-sided C^\infty boundary and connected individual
exteriors G_j=R^3\overline(D_j). Neither D_j nor its boundary is required to
be connected. Impose no convexity, symmetry, nesting, size, analyticity or
spectral-multiplicity assumption.

Let U_j=exp(ik d·x)+s_j be the coefficient-one sound-soft physical total
fields, with outgoing scattered fields, and suppose their full complex
far fields agree at this same k,d and normalization. Let E be the unbounded
connected component of G_1 intersect G_2, and define

    C_j = G_j \overline(E).

Every nonempty connected component Q of either C_j satisfies, in fact,

    |Q| > 8 pi^4 / (3 k^3).                                       (2)

If D_1 != D_2, at least one such Q exists. Q may contain bounded cavities
of the common exterior. It is not replaced by D_other\D_j or by a symmetric
difference. No regularity of the boundary of Q or of a nodal component is
assumed.

The strict inequality in T2 uses the verified standard Faber–Krahn
equality implication for arbitrary bounded open domains: equality makes
the domain a ball up to a set of Lebesgue measure zero. A full argument
excluding equality for this connected Q is included in PROOF.md. It does
not infer an actual ball from equality modulo a null set.

## Exact dependency and endpoint

The standard spectral input is Faber–Krahn, with its stated equality
implication. PROOF.md includes the passage from smooth domains to arbitrary
open sets for the inequality, the necessary Sobolev truncation and
restriction arguments, the exact ball constant, and the original physical
construction of the eigenfunctions. It supplies the zero-mean argument
directly; it does not invoke a finite-nodal-domain conclusion.

The book's Krahn–Szego theorem independently corroborates the constant.
This is an application of a classical sharp spectral inequality, not a
new spectral-geometry theorem or a priority claim. No optimal constant or
uniform positive excess is established for the connected physical
mismatch class.

The first unproved original-target arrow remains:

    The necessary constraints on all filled mismatches rule out every
    distinct original-class equal-far-field pair.

That implication is not proved here. The double-ball equality example
is only an interior spectral example, not a physical scattering pair.

# Complete bound source: .runtime\generation\results\relay001\continuation_016_all_mode\SCOPED_STATEMENT.md

# Complete claims submitted for separate controller verification

RH_MODE=RETHLAS_ONLY. Requested model/effort: gpt-6-astra / ultra. Effective
backend identity unverified. These are author claims; no independent verifier
request or acceptance is asserted. The original alternatives remain open.

Let a,b be the first two positive zeros of the spherical Bessel function j1,
h_l=j_l+i y_l the outgoing spherical Hankel function, and P_l the Legendre
polynomial with P_l(1)=1. Set e0=e1=0. At each r=a,b impose, for every j>=0,

    -j(j-1)e_j h_j(r)
      +2(2j+1)sum_{l>=j+2, l-j even}e_l h_l(r)
    =(2j+1)(-i)^j j_j(r)+conjugate(c_j)conjugate(h_j(r)).

1. This full system has exactly one pair (c_l,e_l) such that for every integer
   M>=0, sum_l (1+l)^M[|e_l h_l(a)|+|c_l h_l(a)|] is finite. Its spherical
   expansions give actual smooth outgoing exterior fields and smooth real
   wall heights for the forced m=0,2 first derivative of the degree-one seed
   toward the plane wave. Proof: PROOF.md, Lemmas 1–5 and Theorem 6.
   The finite inequalities are supported by the exact-integer interval source
   certify_linear.py and immutable linear_certificate.json. Infinite estimates
   and reconstruction are proved analytically. This is not nonlinear existence.

2. For that selected first derivative, any second derivative on the original
   affine incident path must satisfy the exact real-wall equations (N),(N1),
   (N13) in NONLINEAR.md, including smooth polar division. Its scalar degree-one
   compatibility holds identically by the shell flux identity. For l>=2 put
   D_l=y_l(a)j_l(b)-y_l(b)j_l(a), and expand the actual quadratic source as
   g_r=sum g_(r,l) sqrt(1-t^2)P_l'(t). Every D_l is nonzero, and the scalar
   outgoing coefficient is r_l+i s_l with r_l,s_l given by (RS). The real
   coefficient trace r_l h_l(a) is rapid. Smooth outgoing scalar solvability
   is equivalent to (QTAIL), the rapidity of s_l h_l(a). The actual (QTAIL)
   is not proved or refuted. Proof: NONLINEAR.md, Proposition 7 and Lemma 8.

3. Analytic auxiliary scalar wall data plus exact degree-one compatibility
   do not in general imply a smooth outgoing scalar solution. The explicit
   data g_a=0 and g_b=rho[(1/2)(1-t+1/4)^(-3/2)-1/2] have superpolynomially
   growing necessary outgoing traces. These are auxiliary data, not asserted
   to be the actual quadratic source. Proof: NONLINEAR.md, Lemma 8a.

4. Adding the unforced radial first derivative i tau h1 q, with real tau,
   changes only degree one of the scalar second-order source. It cannot
   alter any l>=2 term in (QTAIL). This does not classify all homogeneous
   sectors. Proof: NONLINEAR.md, Proposition 9.

5. The actual quadratic scalar sources from claim 1 have factorial angular
   coefficient bounds. Therefore J=i sum_{l>=2}s_l j_l R_l exp(i phi),
   with s_l from claim 2 and R_l=rho P_l', is an entire Helmholtz field.
   Replacing the auxiliary affine illumination by
   (1-epsilon)U0+epsilon p+epsilon^2(1-epsilon)J/2 gives the same endpoints
   and first derivative but changes its second derivative. The scalar
   second-order block then has total field J+sum r_l h_l R_l exp(i phi),
   whose scattered part is smooth and outgoing. This solves only that block
   on the explicitly changed interpolation. Proof: NONLINEAR.md, Proposition 10.

The rounded second-order tables are diagnostic observations only. Their large
finite coefficients are not a no-go theorem. The coupled second-order block,
nonlinear integration and continuation to epsilon=1 are not claimed solved.
No original obstacle pair is constructed, and no original uniqueness theorem
is asserted. The original statement is reproduced in full at the end of
blueprint.md. Do not label that file verified without the required full proof
and independent verification.

# Complete bound source: continuation_016\second_order_shell_probe\STATEMENT.md

# Second-order multiple-eigenshell probe

Status: **CANDIDATE, awaiting fresh verification**. The exact statements below are conditional necessary conditions. The numerical findings are **DIAGNOSTIC_ONLY**. The original fixed-plane far-field injectivity problem remains **OPEN**.

Let k=1, d=e_z, p=exp(iz), t=cos(theta), s=sqrt(1-t^2), and let alpha<beta be the first two positive zeros of j_1. Set U_0=j_1(r)s exp(i phi) and I_epsilon=(1-epsilon)U_0+epsilon p. Write q_i=j_1'(r_i), where r_i is alpha or beta. This q_i is a real nonzero scalar; the full radial derivative is q_i s exp(i phi).

Assume a twice differentiable family of two nested smooth zero walls and a common total field has expansions

    r_i(epsilon,t,phi)=r_i+epsilon H_i+epsilon^2 K_i+o(epsilon^2),
    U_epsilon=U_0+epsilon W+epsilon^2 V+o(epsilon^2),

with real smooth H_i,K_i and sufficient smooth dependence to take the indicated boundary traces. Assume W=p-U_0+an outgoing field and V is outgoing and smooth up to r=alpha. These are hypotheses for the particular affine-illumination construction, not a reduction of arbitrary original obstacle pairs to this family.

1. Taylor expansion forces

       W_i=-q_i s exp(i phi)H_i,
       V_i+G_i=-q_i s exp(i phi)K_i,
       G_i=H_i W_r,i-(H_i^2/r_i)q_i s exp(i phi).

   If G_{i,1} is the azimuthal coefficient of exp(i phi), and b_{i,l} is the P_l^1(t) coefficient of -Im G_{i,1}, then the central outgoing coefficient V_1=sum_{l>=1}v_l h_l P_l^1 satisfies

       [ y_l(alpha)  j_l(alpha) ] [ Re v_l ] = [ b_alpha,l ],
       [ y_l(beta)   j_l(beta)  ] [ Im v_l ]   [ b_beta,l  ].

   Convention: h_l=j_l+i y_l and P_l^1=-s P_l'. The determinant is nonzero for every l>=2. The l=1 compatibility is

       beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1=0.

2. This l=1 compatibility follows automatically from the shell current identity for **every actual smooth first-order W satisfying the first Taylor boundary condition with real H**. It is not a new first-order or second-order obstruction.

3. For the selected first-order ansatz

       W_0=exp(irt)+sum c_l h_l P_l,
       W_2=s^2 E_r(t),    E_r(t)=sum_{l>=2} e_l h_l(r)P_l''(t),
       W_1=-j_1(r)s,

   where all other azimuthal modes vanish, put E_{r,rad}=sum e_l h_l'(r)P_l'' and choose H_-=-s conjugate(E_r)/q_r, H=H_- exp(-i phi)+conjugate(H_-) exp(i phi). If the first-order boundary matching is exact, these are the required real smooth heights. The central second-order forcing is

       F_r(t):=-Im G_{r,1}/s
        =q_r^{-1} Im[(1-t^2) conjugate(E_r) E_{r,rad}+E_r W_{r,0}],

       b_{r,l}=-(2l+1)/(2l(l+1)) integral_{-1}^1
                        (1-t^2) F_r(t) P_l'(t) dt.

   For a finite ansatz, H remains smooth, but W_0 may differ from s^2 conjugate(E_r). Writing that defect as delta_r gives the exact defect identity

       beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1
       =(3/4) [ beta^2 integral Im(conjugate(delta_beta) W_{r,0}(beta)) dt
                 -alpha^2 integral Im(conjugate(delta_alpha) W_{r,0}(alpha)) dt ].

4. For l>=2 define

       D_l=y_l(alpha)j_l(beta)-y_l(beta)j_l(alpha),
       R_l=Re(h_l(alpha)conjugate(h_l(beta)))/|h_l(alpha)|^2,
       eta_l=b_beta,l-R_l b_alpha,l,
       A_l=|h_l(alpha)|^2/|D_l|.

   Then the exact outgoing solution of this central modal equation obeys

       Re(v_l h_l(alpha))=-|h_l(alpha)|^2 eta_l/D_l.

   Smoothness requires A_l eta_l to decay faster than every inverse power of l. For approximations b_{i,l}^{(N)} with certified errors epsilon_{i,l}, the exact conditional lower bound is

       |Re(v_l h_l(alpha))|
       >= A_l (|eta_l^{(N)}|-epsilon_beta,l-|R_l|epsilon_alpha,l)_+.

   Uniform errors ||F_i-F_i^(N)||_infinity<=e_i give

       epsilon_{i,l} <= sqrt(2(2l+1)/(3l(l+1))) e_i.

   A further explicit bound from errors in E,E_rad,W_r0 is proved in PROOF.md. No such infinite-system errors have been established here. A large finite list of coefficients, even if rigorous, does not contradict smoothness; a nondecaying unbounded sequence would be needed.

The actual finite computations use the original free-tail construction at N=16,24,32,36 and 480 Decimal digits. N=36 was repeated at 640 digits. All 79 degrees l=2..80 agree at the 45-decimal scientific output precision in the eight audited numerical fields. This is a floating-point consistency result, not an interval enclosure or proof of an infinite solution.

# Original endpoint, still OPEN

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.
