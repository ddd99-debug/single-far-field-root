Run_id: 20260910T114756Z_14f6466eda6f. Statement: # Complete shell and mismatch research candidate M94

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
. Proof:
# Complete shell and mismatch research candidate M94

All claims below are scoped. No complete original uniqueness proof or physical counterpair is claimed.

# Complete bound source: .runtime\generation\results\relay001\continuation_016\PROOF.md

# Incoming-spectrum construction attempt and its exact scope

RH_MODE=RETHLAS_ONLY. History visibility: current input; selected complete
references exposed only after the timestamped native preliminary judgment;
public primary literature; fresh work in this lane. Requested mathematical
roles: gpt-6-astra / ultra. Effective backend identity: UNVERIFIED.

This is an author research checkpoint, not a proof of either original
alternative. The main target is reproduced verbatim at the end of blueprint.md.
The controller owns separate fresh verification; no verifier acceptance is
asserted here. Priority is not claimed for the spectral observations.

# Definitions and foundational dependencies

Throughout, k and d are precisely the prescribed positive real number and
unit direction. Write p(x)=exp(ik d·x), U_D=p+s_D, and normalize
s_D(r theta)=exp(ikr)F_D(theta)/r+O(r^-2). The error is uniform in real theta.
An obstacle always has the original smooth one-sided boundary and connected
individual exterior; it and its boundary need not be connected.

The following standard foundations are used with these exact scopes.

* Exterior Rellich uniqueness: an outgoing Helmholtz solution outside a ball
  with zero far field vanishes outside that ball. Unique continuation then
  gives equality on the connected component under consideration, and only
  on that component. A direct proof projects onto orthonormal spherical
  harmonics: radiation selects h_l^(1)(kr); its nonzero leading coefficient
  makes every radial coefficient zero. The full statement and this proof
  were read in David Colton, *Inverse Acoustic and Electromagnetic Scattering
  Theory*, MSRI Publications 47 (2003), Theorem 3.1,
  paper_id=Colton-MSRI47-2003, arXiv id=not applicable. Its connected-exterior
  conclusion is instantiated separately on the unbounded common component.
* A distributional solution of Delta+k^2 on an open set is analytic; on a
  connected open set, vanishing on a nonempty open subset implies vanishing
  everywhere. The assertions apply to real and imaginary components.
* Smooth exterior Dirichlet solutions have continuous zero trace and smooth
  Cauchy data on each original smooth boundary. Zero extension across that
  boundary lies in H1 locally. We use the Sobolev chain rule, approximation
  in H1_0, Plancherel, Bessel's inequality, and the variational min-max
  definition of Dirichlet eigenvalues on bounded open sets. No smooth trace
  theorem on a possibly irregular mismatch boundary is assumed.

The selected local_fiber and data_radius proofs supplied a useful complete
restriction argument; it is restated below. Their verdicts and their proposed
compactness conclusions are not premises. The spatial_boundary package
disclosed that the independently chosen stress approach was duplicate work.
That route was closed rather than promoted or reaudited.

# Lemma 1: a plane-wave total field cannot have constant complex phase locally

## statement

Let G be a connected exterior open set containing the complement of a ball.
Suppose U solves Helmholtz in G and
U(x)=c exp(ik d·x)+O(1/|x|), uniformly at infinity, where c is a nonzero
complex constant. Then Re U and Im U are linearly independent over R on
every nonempty open subset of G.

## proof

A nontrivial real linear relation would say Im(z U)=0 on that subset for
some nonzero complex z. This real Helmholtz solution vanishes throughout G
by unique continuation. But along x=r d it equals
Im(z c exp(ikr))+O(1/r). There is a sequence r tending to infinity along
which the first term equals |zc|, a contradiction. In particular no
constant-phase interior eigenfunction can agree with a physical total field
on an exterior open set. This argument also applies to an incident field
c p plus any fixed finite spherical standing-wave sum, since the latter
is O(1/r). It does not say that that modified incidence is the original one.

# Lemma 2: two independent eigenfunctions on every nonempty filled mismatch

## statement

For an original equal-data pair, let E be the unbounded component of
G_1 intersect G_2 and set C_j=G_j\closure(E). Every nonempty connected
component Q of either C_j is bounded and carries at least two linearly
independent real H1_0(Q) eigenfunctions of -Delta at eigenvalue k^2.
For a distinct pair at least one such Q exists. No regularity of partial Q
is asserted.

## proof

Outside a ball containing both obstacles, the common exterior is connected
and its scattered fields agree by Rellich. Continuation gives U_1=U_2 on E.
The boundary of E is contained in the union of the two original boundaries:
away from that union, a small ball is either within an obstacle or within
one common-exterior component, so cannot cross partial E.

Extend U_j by zero into closure(D_j), obtaining continuous local H1 V_j.
On partial E its value is zero: on its own boundary this is the prescribed
trace; at a point on the other boundary in G_j, take limits from E and
use U_1=U_2. Hence V_j vanishes on partial C_j and on partial Q.
Also Q is bounded since all sufficiently distant points belong to E.

Here is the full restriction justification. For epsilon>0 the set
{x in Q: |V_j(x)|>=epsilon} is compactly contained in Q, by boundedness,
continuity and the zero boundary value. The truncation
(1-epsilon/|V_j|)_+ V_j on Q, extended by zero, can be multiplied by a
smooth cutoff in Q equal to one on that set. It is therefore in H1_0(Q).
Its gradients converge to those of V_j on Q, by the Lipschitz chain rule
and dominated convergence; the gradient of each real component of an H1
function is zero almost everywhere on its zero level set. Thus these
truncations converge in H1 to U_j on Q extended by zero. This establishes
H1_0 membership without a trace theorem for Q.

Both real components satisfy the weak Helmholtz equation on Q. They are
independent there by Lemma 1 applied in the original connected G_j. They
are therefore two independent real Dirichlet eigenfunctions. Finally,
D_other\closure(D_j) is contained in C_j. Distinct smooth one-sided
obstacles, being regular open, have at least one nonempty such difference.
This proves the last assertion. Bounded common-exterior cavities may be
part of Q; Q is not silently replaced by a symmetric difference.

# Proposition 3: an original-class spectral volume obstruction

## statement

Each Q in Lemma 2 satisfies

    |Q| >= C_k := 12 pi^2 (3/5)^(3/2) / k^3.

More generally, a bounded open Q carrying m real orthonormal H1_0(Q)
eigenfunctions at the same eigenvalue k^2 has volume at least
6 pi^2 m (3/5)^(3/2)/k^3. This is a nonsharp necessary condition, not a
uniqueness conclusion or a volume estimate on arbitrary symmetric differences.

## proof

Orthonormalize the eigenfunctions and extend each by zero. With the unitary
Fourier transform define g(xi)=sum_{j=1}^m |hat w_j(xi)|^2. Plancherel and
the weak energy identity give integral g=m and integral |xi|^2 g=m k^2.
Bessel's inequality in L2(Q), applied to exp(i xi·x), gives the pointwise cap

    0 <= g(xi) <= c := |Q|/(2 pi)^3.

Choose R so c |B_R|=m. Put g_0=c 1_(B_R). Inside the ball both
(|xi|^2-R^2) and g-g_0 are nonpositive; outside both are nonnegative.
Consequently integral (|xi|^2-R^2)(g-g_0)>=0. Their equal masses imply

    m k^2 >= integral |xi|^2 g_0 = (3/5) m R^2.

Since R^3=6 pi^2 m/|Q|, rearranging proves the general assertion. Lemma 2
permits m=2. No numerical computation or imported sharp spectral inequality
is needed. Two eigenfunctions, rather than merely one complex function,
are crucial to this factor of two.

# Lemma 4: exact radial counterpair under an auxiliary incident wave

## statement

Use dimensionless radial coordinate r=k|x| and let a>0, b=a+pi. For the
incident standing wave j_0(r)=sin(r)/r, the balls of radii a/k and b/k
have exactly the same outgoing scattered field. Their common total field
outside the smaller ball is

    U_0(r)=exp(-ia) sin(r-a)/r,
    s_0(r)=-sin(a) exp(i(r-a))/r.

These are legitimate scattering solutions on the complete individual
exteriors, but their incident wave is not p. They are not alternative B.

## proof

The radial Helmholtz equation is u''+2u'/r+u=0 in dimensionless variables.
Both displayed terms solve it for r>0, and subtraction gives
U_0-j_0=s_0 by the addition formula for sin. The scattered term is a
single outgoing spherical wave. Both boundary values are zero, and the
two balls are bounded, open, smooth, with connected exteriors. Exterior
uniqueness identifies the fields. At fixed physical k the far field is
-sin(a)exp(-ia)/k for both balls. The singularity at the origin lies
inside both obstacles, so no incorrect PDE domain is being substituted.
The sole terminal admissibility failure is the prescribed illumination.

# Proposition 5: the radial seed cannot be smoothly turned into the plane wave

## statement

Take a=pi/2 and b=3pi/2 in Lemma 4. There is a C1 geometric neighbourhood
of this ordered pair of strictly nested balls such that no pair in that
neighbourhood has equal far fields for the incidence

    I_epsilon=(1-epsilon)j_0(k|x|)+epsilon p(x),  real epsilon != 0.

In particular this construction cannot start a smooth homotopy to the
original incidence. No neighbourhood uniform over arbitrary geometries
or eigenvalue multiplicities is asserted.

## proof

On the shell a<r<b, separate spherical harmonics and put z=r u_l. Its
radial operator is -z''+l(l+1)z/r^2 on (a,b), with zero endpoints.
For l=0 the first eigenvalue is 1 and the next is 4. For l>=1,
one-dimensional Poincare and r<=b give a first eigenvalue at least
1+2/b^2. Thus the physical shell has first eigenvalue k^2, simple, and
second eigenvalue at least k^2+8k^2/(9pi^2).

Small C1 diffeomorphisms T of the closed shell preserve a strict lower
bound lambda_2(T shell)>k^2. Explicitly, if ||DT-I||<=delta<1, pullback
of Rayleigh quotients bounds every eigenvalue from below by
(1-delta)^3/(1+delta)^5 times the original eigenvalue. This follows from
the determinant bounds and the singular-value bounds on DT and its inverse;
min-max transfers the estimate to lambda_2. Choose delta small enough
that the displayed second-eigenvalue gap remains positive. Close smooth
normal graphs of the two separate spheres admit such a shell map and
remain strictly nested.

If their far fields agreed for I_epsilon, the smaller obstacle's total
field would be a nonzero Dirichlet eigenfunction on the intervening shell.
It has asymptotic epsilon p+O(1/|x|). Lemma 1 would give two independent
real eigenfunctions at k^2, implying lambda_2<=k^2. This contradicts the
gap. This proof uses the actual physical PDE on each exterior for the
stated modified incidence, not a generic interior eigenfunction.

# Proposition 6: the explicit infinite-mode failure of the same radial homotopy

## statement

Even a formal first derivative of that radial construction toward p forces
nonsmooth wall heights. Every isolated angular mode can be matched, but
the height coefficients grow faster than any polynomial in the degree.
Therefore the modewise solution is not a distribution on the sphere.

## proof

All heights below are dimensionless: a perturbed physical radius is
(a+epsilon H_a(theta))/k. A hypothetical derivative W has m=0 component

    W(r,t)=sum_l [B_l j_l(r)+c_l h_l^(1)(r)] P_l(t),
    B_l=(2l+1)i^l,   l>=1,   t=theta·d.

The degree-zero difference p-j_0 has no bearing on the argument. Possible
nonaxisymmetric heights have separate homogeneous angular equations; their
addition cannot alter these necessary axisymmetric coefficients.

Taylor expansion of the two moving zero boundary values gives
W(a)=-exp(-ia)H_a/a and W(b)=exp(-ia)H_b/b. Thus Im(exp(ia)W) is zero
on both spheres. In every degree l>=1 the shell has no eigenvalue 1, by
the preceding radial estimate, so this imaginary component is identically
zero in that sector. Writing h_l=j_l+i y_l and
alpha_l=Re(exp(ia)B_l), beta_l=Im(exp(ia)B_l) forces

    c_l=-i exp(-ia) beta_l,
    exp(ia)W_l=alpha_l j_l+beta_l y_l,
    H_(a,l)=-a[alpha_l j_l(a)+beta_l y_l(a)],
    H_(b,l)= b[alpha_l j_l(b)+beta_l y_l(b)].

These equations solve each fixed degree exactly. At a=pi/2 and even l,
alpha_l=0 and |beta_l|=2l+1. In this case y_0(a)=0, y_1(a)=-1/a,
y_2(a)=-3/a^2. The recurrence y_(l+1)=(2l+1)y_l/a-y_(l-1) shows
inductively for l>=2 that y_l<0, |y_l|>|y_(l-1)|, and
|y_(l+1)| >= (l/a)|y_l|, using a<2. Therefore

    |H_(a,l)| >= 3(2l+1)(l-1)! / a^(l-1),  even l>=2.

Spherical harmonic coefficients of a distribution on a compact sphere
grow at most polynomially; this follows directly from finite distributional
order and the polynomial derivative bounds for the harmonics. The
Legendre normalization changes these bounds only by polynomial factors.
Hence no smooth real height, or even distributional height, has the
required coefficients. Also c_l=-B_l on even degrees, so the corresponding
outgoing far-field coefficients do not belong to L2. No convergent physical
outgoing derivative is hidden in this formal series.

The executable Decimal calculation reproduces the factorial growth, but
the recurrence inequality is the proof. It is false to infer a smooth
all-mode solution merely from solvability in every finite collection of
degrees. That is the exact implication this construction refutes.

# Lemma 7: changing only the radii cannot solve the original problem

## statement

Two concentric nonempty balls have identical full complex far fields for
the original p only if their radii are equal.

## proof

The plane-wave expansion has nonzero degree-zero and degree-one
coefficients. For a dimensionless sphere radius x, each scattered
coefficient is -B_l j_l(x)/h_l(x). Since h_l has no positive real zero,
equality of the original far fields forces equality of these ratios for
l=0,1. For real x, 2j_l/h_l=1+bar h_l/h_l. The exact formulas

    h_0(x)=-i exp(ix)/x,
    h_1(x)=-exp(ix)(1+i/x)/x

give bar h_0/h_0=-exp(-2ix) and
bar h_1/h_1=exp(-2ix)(x-i)/(x+i). Degree zero fixes exp(-2ix);
degree one then fixes (x-i)/(x+i), an injective function of positive
real x by cross multiplication. Thus the radii are equal. This is a
scoped physical obstruction, not a reduction of the original class to balls.

# Lemma 8: an exact seed that survives the multiplicity countertest

## statement

Let alpha and beta be the first two positive roots of j_1(r), equivalently
tan(r)=r in (pi,3pi/2) and (2pi,5pi/2). Choose real unit vectors e_1,e_2
perpendicular to the fixed d and to each other, and define

    I_0(x)=j_1(k|x|) [(x·e_1)+i(x·e_2)]/|x|.

This is an entire Helmholtz field. Both balls of radii alpha/k and beta/k
have exactly zero scattered field for this same incident wave. Their
intervening shell has eigenvalue k^2 of multiplicity three. I_0 does not
have constant complex phase there. Again this is an auxiliary incident
wave and is not a counterexample to the original target.

## proof

The identity I_0=-k^-1(partial_(e1)+i partial_(e2))j_0(k|x|) proves the
PDE and the removable value at the origin. On each sphere the radial
factor is zero, so the scattered field is identically zero on its full
connected exterior. Smoothness, boundedness and both complete boundary
conditions hold exactly.

The roots exist and are unique in the stated intervals since tan(r)-r
is strictly increasing there, with negative value at the left endpoint
and tending to infinity at the right endpoint. No positive j_1 zero
precedes alpha or lies between alpha and beta. At a root j_1'=cos(r)!=0.
Also beta-alpha=pi+arctan(beta)-arctan(alpha) lies in (pi,2pi).

In the separated shell operator -z''+l(l+1)z/r^2, the l=1 solution
z=r j_1(r) has no interior zero, so it is a first radial eigenfunction
at 1. For example, the identity
integral [|f'|^2+(2/r^2-1)|f|^2]=integral z^2 |(f/z)'|^2
first for compact tests and then by density proves its ground-state
property; the equality case is one-dimensional. For l>=2 the potential
increases by a strictly positive quantity, so no eigenvalue there equals
1. In l=0, the first eigenvalue (pi/(beta-alpha))^2 is below 1 and the
second is above 1. The l=1 harmonic space has dimension three. Thus the
multiplicity is exactly three. Values on the e_1 and e_2 axes exhibit
independent real and imaginary parts of I_0.

This explicitly defeats an attempted repair based only on excluding
constant-phase or simple eigenfields. It does not satisfy the original
incoming-wave hypothesis: I_0=O(1/|x|) and contains incoming spherical
components as well as outgoing ones.

# Construction attempt 9: the multiple-eigenshell all-mode problem

## hypotheses and exact necessary equations

Try to deform both real smooth spherical walls while changing illumination
by I_epsilon=(1-epsilon)I_0+epsilon p. Only epsilon=1 would recover the
original incident field; the incoming part of I_0 cannot be absorbed into
an outgoing scattered field. All k values stay fixed. Coordinates here
are merely the orthonormal basis (e_1,e_2,d) at that prescribed d and the
dimensionless r=k|x|; a dimensionless height H corresponds to H/k physically.

Suppose a differentiable equal-data family of this form exists near zero,
with dimensionless real wall heights H_alpha,H_beta and differentiable
outgoing scattered fields. Their derivatives have the same far field,
so Rellich makes the outgoing derivative common for r>beta. Continuation
on the nested base exteriors gives one W=p-I_0+s^(1) for r>alpha. Taylor
expansion at the two zero walls requires

    W(r,theta,phi)=-j_1'(r) sin(theta) exp(i phi) H_r(theta,phi),
    r=alpha,beta.                                      (T)

No sufficiency or nonlinear existence theorem is hidden in this Taylor
statement. It is necessary for the particular C1 construction attempted.

Let W_0 be the m=0 azimuthal component and W_2 exp(2i phi) its m=2
component. Since H_r is real and j_1'(r) is real, (T) implies

    W_2(r,t)=conjugate(W_0(r,t)),  r=alpha,beta,  t=cos(theta).  (C)

The actual plane forcing is entirely in m=0; the term -I_0 is in m=1
and vanishes on both base walls. Consequently put

    W_0(r,t)=exp(irt)+sum_(l>=0) c_l h_l(r)P_l(t),
    W_2(r,t)=sum_(l>=2) e_l h_l(r)P_l^2(t),
    P_l^2(t)=(1-t^2)P_l''(t).                           (S)

Here h_l is the outgoing spherical Hankel function, and the superscript
2 on P_l^2 means associated Legendre order, not a square. The superscript
on W_2 labels the azimuthal mode. No finite expansion is an original plane
wave or a full solution of (C).

The exact polynomial identity

    P_l^2=-l(l-1)P_l+2 sum_(j<=l-2, l-j even)(2j+1)P_j    (L)

follows from the Legendre ODE and the telescoping derivative recurrence
P'_(l+1)-P'_(l-1)=(2l+1)P_l. It is also checked with Fraction arithmetic
for degrees 2 through 30 in the source code; the recurrence proves all
degrees. Under rapid coefficient decay, substituting (S) into (C) gives
for EVERY j>=0 and for BOTH r=alpha,beta

    -j(j-1)e_j h_j(r)
       +2(2j+1) sum_(l>=j+2, l-j even) e_l h_l(r)
    =(2j+1)(-i)^j j_j(r)+conjugate(c_j)conjugate(h_j(r)).   (M)

Set e_0=e_1=0. A sufficient smooth-trace condition is

    for every integer M>=0,
    sum_l (1+l)^M (|e_l h_l(alpha)|+|c_l h_l(alpha)|)<infinity. (R)

Together with the exact equations, this condition gives smooth traces
and the corresponding outgoing exterior fields. Condition (C), with
smooth m=2 data, ensures that W_0 vanishes to the required second angular
order at the poles. One can then recover smooth real heights by writing
H_r=H_-(t)exp(-i phi)+conjugate(H_-(t))exp(i phi), where
H_-=-W_0/(j_1'(r)sqrt(1-t^2)). The division is justified by the smooth
m=2 vanishing; it is not justified for arbitrary finite residual data.
Other azimuthal modes can be zero apart from the already included -I_0.
Thus (M),(R), not a formal mode count, are a concrete linear construction
target with the correct first-order outgoing and real-height requirements.

## actual countertests and repairs

The first test set every coefficient above N to zero and also truncated
the incident plane expansion. Equations j=N down to 2 give two-by-two
systems for e_j and conjugate(c_j). The remaining j=0,1 equations are
compatibility conditions and generally fail. At N=24 the exploratory
inner-wall coefficient magnitude was about 1.03e64. This hard cutoff
does not disprove (M),(R); it imposes an unjustified terminal condition
on the tail. It was preserved as version 1 and not called a no-go theorem.

The repair retained two free m=2 traces in degrees N+1,N+2 while enforcing
all equations j=0,...,N at both walls. The two free complex tail values
were chosen to cancel the two low-degree compatibility residuals. This
produces a different finite problem; its first unenforced modes and the
entire omitted plane-wave tail are still present. At 480 Decimal digits,
the first unenforced inner-wall coefficient residual for N=20,24,28,32,36
was approximately 1.001, 0.01512, 1.029e-4, 3.634e-7, 7.330e-10.
The low coefficient e_2 stabilized in these runs near
0.4734368352062741446+0.1171464738477140559 i. These are numerical
observations, not enclosures, convergence proofs, or far-field certificates.
The maximum recorded inner m=2 trace coefficient near 1.855 does not
bound any Sobolev norm or the infinite tail.

Both directions were actually tested: the simple-seed failure led to the
multiple-eigenvalue object, and the hard-cutoff failure led to a materially
different free-tail solve. No monotonicity in N is asserted from the
early values. Reducing a residual on a growing finite set is insufficient
to establish (R), and convergence of a few low coefficients is insufficient
to pass an infinite equation to the limit.

An equivalent exact recurrence can aid a continuation of the attempt.
Subtract (M)/(2j+1) from the corresponding degree j+2 equation, with
z_j=conjugate(c_j)/(2j+1), to obtain the following orientation of the
difference (degree j minus degree j+2):

    -[j(j-1)/(2j+1)] e_j h_j(r)
    +[(j+3)(j+4)/(2j+5)] e_(j+2) h_(j+2)(r)
    =(-i)^j (2j+3)j_(j+1)(r)/r
       +z_j conjugate(h_j(r))-z_(j+2)conjugate(h_(j+2)(r)). (REC)

This uses j_j+j_(j+2)=(2j+3)j_(j+1)/r. Solving the two-radius recurrence
requires selecting a solution satisfying (R); a terminal zero condition
at an arbitrary degree is not that selection. No proof of existence,
uniqueness, or nonexistence of this admissible infinite solution has been
obtained here. In particular we have not shown that the promising free-tail
head is the trace of any actual smooth shape derivative.

## first unresolved implication and terminal boundary

The one first open arrow for the selected construction is:

    The exact degree-one seed and prescribed plane forcing in (M)
    imply an all-degree solution (c_l,e_l) satisfying (R).

It is neither proved nor refuted. A proof would still be a linear result.
Integrating it into exact nonlinear zero walls and continuing the
illumination to epsilon=1 while preserving smoothness, nestedness,
distinctness, the full physical exterior domains and outgoing radiation
would still be required. No local lemma, eigenfunction, interpolating
illumination, or rounded finite-mode match is presented as alternative B.
None of the arguments excludes all arbitrary original equal-data pairs,
so alternative A also remains unproved.

# Special-function conventions used in the equations and code

For integer l>=0 and real r>0 the regular solution is

    j_l(r)=r^l sum_(m>=0) (-r^2/2)^m / [m! (2l+2m+1)!!].

The other real solution starts with y_0=-cos(r)/r and
y_1=-cos(r)/r^2-sin(r)/r, and obeys
y_(l+1)=(2l+1)y_l/r-y_(l-1). Set h_l=j_l+i y_l. Its exact outgoing form is

    h_l(r)=(-i)^(l+1) exp(ir)/r
           sum_(m=0)^l (l+m)!/[m!(l-m)!] (i/(2r))^m.

The power series and finite expression solve
r^2 f''+2r f'+[r^2-l(l+1)]f=0 by substitution and adjacent-coefficient
cancellation. Their normalizations agree with l=0,1 above and the
three-term recurrence; this specifies the functions without a numerical
special-function library. The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows
from the ODE and these normalizations, so h_l has no positive real zero.
Legendre polynomials have P_0=1,P_1=t and
(l+1)P_(l+1)=(2l+1)tP_l-lP_(l-1). Rodrigues' formula followed by l
integrations by parts gives integral_(-1)^1 exp(irt)P_l(t)dt=2 i^l j_l(r).
Legendre orthogonality therefore yields the complete plane expansion
exp(irt)=sum_(l>=0)(2l+1)i^l j_l(r)P_l(t), with smooth convergence at
each bounded real r. These derivations also specify all phases in (M).

# Reproducibility

Run, from this generation workspace, the already installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016/spectral_diagnostics.py

It uses only Python standard-library Decimal, Fraction, pathlib, json and
sys. The current precision is 480 decimal digits; pi is computed by ten
Gauss-Legendre iterations and the two roots by Newton iteration using
Decimal sine/cosine series. These operations round and are not interval
arithmetic. The code writes raw JSON to this lane's logs. Versions 1 and 2,
their actual outputs, and the final stdout are retained. Reproduction of
finite polynomial identities is exact; the decimal diagnostics are not.
No package or runtime was installed or replaced.

# Complete bound source: continuation_016\mismatch_volume_sharpening\PROOF.md

# Complete applicability proof

All measures are three-dimensional Lebesgue measure. All Sobolev spaces
and weak tests in this proof are real unless stated otherwise. "Domain"
means a nonempty connected open set; a general open set may be disconnected.
An equality assertion below explicitly says whether it is pointwise,
almost everywhere, or an equality of sets modulo measure zero.

## 1. The precise standard spectral input

For a bounded nonempty open set O define

    lambda_1(O) =
        inf { integral_O |grad f|^2 / integral_O f^2 :
              0 != f in H^1_0(O) }.

The Faber–Krahn inequality says that lambda_1(O) is no smaller than the
first Dirichlet eigenvalue of a ball having volume |O|. We use its standard
equality implication for a bounded connected open O:

    equality implies |O symmetric_difference B|=0
    for some ball B of volume |O|.                              (FK-eq)

These are Theorem 5.1.2 and Remark 5.1.14 of Levitin–Mangoubi–Polterovich,
*Topics in Spectral Geometry*, the author-hosted version TSG230529.pdf,
printed pp.152 and 159. The full intervening proof, including its
coarea/rearrangement steps and the critical-set warning, was actually read.
The stronger capacity characterization is not needed here.

For clarity about rough boundaries, even the inequality on smooth bounded
domains suffices to deduce the following variational version:

    integral_O |grad f|^2 >=
        pi^2 (4 pi/(3 |O|))^(2/3) integral_O f^2,
        f in H^1_0(O).                                         (FK)

Here O is any nonempty bounded open set, with no boundary assumption.
Indeed, first take f in C^\infty_c(O). There is a bounded smooth open
set S compactly contained in O and containing supp f. One construction
takes a compactly supported smooth bump in O equal to one near supp f,
and a regular superlevel between zero and one. Its boundary is a compact
smooth manifold; S has finitely many components. Apply the smooth-domain
inequality to each component of S. Every component has volume at most
|O|, so adding the resulting energy inequalities proves (FK) for f.
For arbitrary f in H^1_0(O), take C^\infty_c(O) approximants and pass to
the limit in the H^1 and L^2 norms. This argument uses neither a trace
operator on partial O nor approximation of the boundary of O.

The value of the constant can be checked independently. On B_a in R^3,
the function

    phi(x) = sin(pi |x|/a)/|x|,
    phi(0) = pi/a,

is positive inside, smooth at zero, zero at the sphere, and satisfies
-Delta phi=(pi/a)^2 phi. It is in H^1_0(B_a). For compact smooth f inside
the ball, integration by parts gives the ground-state identity

    integral |grad f|^2 - (pi/a)^2 integral f^2
       = integral phi^2 |grad(f/phi)|^2 >= 0.

Density, together with the admissible test phi, proves
lambda_1(B_a)=pi^2/a^2. Since |B_a|=4 pi a^3/3, this gives (FK) exactly.
The use of the standard trace characterization on the smooth ball is
harmless; no such characterization is used on O.

The input (FK-eq) concerns the variational eigenvalue on a possibly rough
bounded connected domain. This is not a claim about a classical trace.
A first variational eigenfunction exists there: extend a normalized
minimizing sequence by zero into a containing ball, use weak H^1
compactness and the compact H^1_0(ball) to L^2(ball) embedding, and use
closedness of the zero-extension image of H^1_0(O). Absolute value yields
a nonnegative minimizer. Interior elliptic regularity and the strong
maximum principle make it positive on connected O. This is precisely
the Dirichlet setting to which the source's Faber–Krahn equality discussion
applies. We import its equality implication as a standard theorem; we
do not claim to have re-proved the Euclidean isoperimetric rigidity
underlying that implication.

## 2. Sobolev facts needed at zero sets

If f_n tends to f in H^1, then |f_n| tends to |f| in H^1. Here is a useful
justification of the only subtle gradient step. After passing to an
almost-everywhere convergent subsequence,

    grad |f_n| - grad |f|
      = sign(f_n)(grad f_n-grad f)
        + (sign(f_n)-sign(f)) grad f

almost everywhere, with sign(0)=0. The first term tends to zero in L^2.
In the second, signs converge where f is nonzero; where f=0, grad f=0
almost everywhere. Dominated convergence applies to |grad f|^2.
Every subsequence has such a further subsequence, so convergence holds
for the original sequence. The identity grad f=0 almost everywhere on
{f=0} is the Sobolev level-set chain rule.

Consequently positive part, negative part and the operation
min(a,b)=(a+b-|a-b|)/2 are continuous in H^1. Positive and negative parts
of an H^1_0 function remain in H^1_0, by approximation and this continuity.
Also (v-epsilon)_+ tends to v in H^1 as epsilon decreases to zero when
v is nonnegative. Its gradient is 1_{v>epsilon} grad v, and the same
zero-level-set fact justifies dominated convergence.

We need the following restriction fact without assuming continuity at
the outer boundary. If v is nonnegative, v in H^1_0(Q), and v is continuous
inside Q, put O={x in Q:v(x)>0}. Then the restriction v|O belongs to
H^1_0(O), and its zero extension back to Q is v.

To prove this, choose phi_n in C^\infty_c(Q) tending to v in H^1(Q), and
put b_n=min(v,(phi_n)_+). These are nonnegative H^1 functions supported
in the compact set supp phi_n, and b_n tends to v in H^1(Q). For fixed
n and epsilon>0, (b_n-epsilon)_+ has compact support in

    supp phi_n intersect {v>=epsilon},

which is compactly contained in O, because v is continuous inside Q.
A compactly supported H^1 function in O is in H^1_0(O): extend it by
zero where it already vanishes near the complement and mollify inside
O. Thus (b_n-epsilon)_+ is in H^1_0(O). First let epsilon decrease to
zero and then let n tend to infinity. The zero extensions are Cauchy
in H^1(Q), and hence their restrictions are Cauchy in H^1(O).
Closedness of H^1_0(O) proves the assertion. No assertion about the
regularity or the number of components of partial O is involved.

## 3. Zero-mean eigenfunction and its two signs: proof of T1

Let W be the real span of the independent u_1,u_2. Integration
I(w)=integral_Q w is a well-defined real linear functional on W:
boundedness of Q and Cauchy–Schwarz give

    |I(w)| <= |Q|^(1/2) ||w||_L2(Q).

Since dim W=2 and the codomain has dimension one, its kernel contains
a nonzero w. Every such w is still an eigenfunction at k^2. Its integral
is zero. It cannot be nonnegative or nonpositive almost everywhere unless
it is zero, so both

    w_+=max(w,0),  w_-=max(-w,0)

are nonzero in L^2(Q). Interior Helmholtz regularity supplies a smooth
representative of w on Q. Therefore O_+={w>0} and O_-={w<0} are bounded
nonempty open sets. Section 2 proves w_+ in H^1_0(O_+) and
w_- in H^1_0(O_-), without requiring a classical trace on either.

They are also admissible tests in the weak equation for w on Q. Testing
with w_+ gives

    integral_{O_+} |grad w_+|^2 = k^2 integral_{O_+} w_+^2.        (3)

Testing with w_- gives the same identity with minus signs on both sides,
which cancel:

    integral_{O_-} |grad w_-|^2 = k^2 integral_{O_-} w_-^2.        (4)

There is no integration by parts over a nodal boundary in this argument.
Applying (FK) to (3) and (4), and using the nonzero L^2 norms, yields

    k^2 >= pi^2 (4 pi/(3 |O_+|))^(2/3),
    k^2 >= pi^2 (4 pi/(3 |O_-|))^(2/3).

Thus each of the two sign sets has volume at least

    V_k := 4 pi^4/(3 k^3).

Because they are disjoint subsets of Q, |Q|>=|O_+|+|O_-|>=2V_k.
No estimate on the measure of the zero set was needed. In particular,
the proof does not assume it has measure zero and does not count
connected nodal components. This proves T1.

The constant is sharp for the abstract, possibly disconnected statement.
Take two disjoint balls of radius a=pi/k and the positive radial first
eigenfunction on each ball, extended by zero onto the other component.
These are two independent real H^1_0 eigenfunctions at k^2. Their
integrals agree by translation; their difference has mean zero.
The total volume is exactly 2V_k. This is solely an interior spectral
example. No physical exterior field, incident plane wave, or equal-data
obstacle pair is supplied by it.

## 4. Check of the native physical input, including all restriction steps

Write p(x)=exp(ik d·x). The full equal-far-field hypothesis makes the
outgoing difference s_1-s_2 zero outside a ball by exterior Rellich
uniqueness. Interior unique continuation then yields U_1=U_2 on E, the
unbounded connected component of the common exterior, and only on E.
Both uses are for the physical solutions in the original class.

The real and imaginary parts of each U_j are independent on every
nonempty open subset of its connected G_j. In fact, a nontrivial real
relation gives Im(z U_j)=0 there for a nonzero complex z. Unique
continuation for this real Helmholtz solution extends that relation to
all G_j. Along x=r d, however,

    Im(z U_j(r d)) = Im(z exp(ikr)) + O(1/r).

Choose r tending to infinity with arg z+kr=pi/2 modulo 2pi. The first
term is then |z|, a contradiction. The connectedness used here is that
of G_j, not of D_j, its boundary, or the whole common exterior.

All sufficiently distant points belong to E, so C_j=G_j\overline(E)
is bounded and open. Every nonempty component Q of C_j is open and
connected. The boundary of E is contained in partial D_1 union partial
D_2. To see this, a point away from those two boundaries has a small
connected ball either disjoint from the common exterior or contained
in one of its components; it cannot be a boundary point of E.

Let V_j equal U_j on G_j and zero on overline(D_j). Smooth original
boundaries and the zero Dirichlet condition give a continuous,
locally H^1 function V_j on R^3. On partial E it is zero: on its own
boundary this is the prescribed value; at a point on the other
boundary lying in G_j, take a sequence from E, use U_1=U_2 there,
and pass to the continuous boundary values. Points on both original
boundaries also have value zero.

For a component Q of an open set C_j one has partial Q subset partial
C_j. Indeed, a point of C_j has a connected ball in C_j, so cannot be
a limit point of a different component. In addition,

    partial C_j subset partial G_j union partial E.

It follows that V_j vanishes on partial Q.

Here is a detailed H^1_0(Q) argument. For epsilon>0, let

    K_epsilon={x in Q: |V_j(x)|>=epsilon}.

This set is compact in Q: it is bounded, and a convergent sequence
in it cannot have its limit on partial Q, where continuity forces
|V_j|=0. The radial truncation

    T_epsilon(z)=(1-epsilon/|z|)_+ z,   T_epsilon(0)=0,

is a Lipschitz map on R^2 identified with C. Choose a smooth cutoff
compact in Q which is one near K_epsilon. Multiplying
T_epsilon(V_j) by this cutoff yields the same function on Q and a
compactly supported H^1 function in Q, since V_j is locally H^1.
It therefore lies in H^1_0(Q). The differential of T_epsilon is uniformly
bounded, tends to the identity at every z!=0, and the two component
gradients of V_j vanish almost everywhere on {V_j=0}. The Sobolev
chain rule and dominated convergence show that these truncated
functions tend to U_j|Q in H^1(Q). Hence U_j|Q is in complex H^1_0(Q).
Its real components are in real H^1_0(Q).

The Helmholtz equation holds against compact tests in Q. By density,
continuity of the energy pairing and the L^2 pairing extends it to
all H^1_0(Q) tests. The independence already proved on every exterior
open subset applies to Q. This verifies all hypotheses of T1 and
recovers the non-strict bound for each physical Q.

For completeness, a distinct pair has such a Q. Smooth one-sided
obstacles are regular open: D_j=int(overline(D_j)). If both differences
D_2\overline(D_1) and D_1\overline(D_2) were empty, their closures
would agree, and regular openness would give D_1=D_2. Thus at least
one difference is a nonempty open set. It is contained in G_j and
disjoint from overline(E), since its points lie in the interior of the
other obstacle. It is consequently contained in C_j. This does not
assert that all of C_j is such a difference; filled cavities remain
included.

## 5. Equality is impossible for the physical connected Q: proof of T2

For the mean-zero w obtained from the real components of U_j, Section 4
gives a continuous global representative before restricting to Q. Its
restriction vanishes on partial Q. Choose any connected component
A of {x in Q:w(x)>0} and any connected component B of {x in Q:w(x)<0}.
Both exist by Section 3 and are nonempty bounded open sets.

The boundary of A can meet Q only where w=0. Indeed a boundary point
in Q with w>0 has a connected small ball in {w>0}, which would lie
in a single component, and could not be a boundary point of A.
Continuity excludes w<0 at such a boundary point. On partial Q
the value is also zero. Therefore w is continuous and zero on
partial A; the analogous statement holds on partial B.

The same compact-superlevel truncation argument from Section 4,
now for the real function w on A or B, proves

    w|A in H^1_0(A),    w|B in H^1_0(B).

Their weak equations and tests give Rayleigh quotient k^2 on each.
Applying (FK) shows |A|>=V_k and |B|>=V_k. This selects just one
component of each sign, and never assumes that there are only finitely
many components.

Suppose for contradiction that |Q|=2V_k. Since A and B are disjoint
subsets of Q, necessarily

    |A|=|B|=V_k,   |Q\(A union B)|=0.

Their test functions give lambda_1(A)<=k^2 and lambda_1(B)<=k^2.
Their exact volumes and Faber–Krahn give the reverse inequalities.
Thus both attain Faber–Krahn equality. By (FK-eq), there are equal
balls B_+ and B_- with

    |A symmetric_difference B_+|=0,
    |B symmetric_difference B_-|=0.

Their interiors must be disjoint: an intersection of two open balls,
if nonempty, has positive measure, contradicting A intersect B empty
and the two null symmetric differences.

It follows that Q is contained in overline(B_+) union overline(B_-).
If a point of the open set Q lay outside that closed union, a small
ball around it in Q would have positive measure outside A union B,
contradicting the displayed exhaustion up to measure zero.

For two balls with disjoint interiors, the interior of the union
of their closures is precisely the union of their open interiors.
When their closures touch, the only additional candidate is their
single point of tangency, but no full neighborhood of that point
is contained in the closed union (a perpendicular displacement leaves
both balls). Since Q is open, it is therefore contained in
B_+ union B_-. As Q meets both balls and is connected, this is
impossible. We have proved strict inequality (2).

This proof neither upgrades equality modulo a null set to literal
equality of A and a ball, nor imports a Lipschitz boundary for A.
Only the null-set rigidity of Faber–Krahn is required; capacity
theory is not used in the topological argument.

## 6. Comparison, independent cross-check, and limitations

The new lower constant 8 pi^4/3 exceeds the former
12 pi^2 (3/5)^(3/2). Their ratio is

    (2 pi^2/9) (5/3)^(3/2) > 1.

The calculation is exact and does not depend on a numerical scan.
For comparison only, two independent eigenfunctions at k^2 imply
lambda_2(Q)<=k^2 by min-max; the classical Krahn–Szego theorem
(source Theorem 5.1.20) gives the same non-strict volume constant.
Its Remark 5.1.21 also states nonattainment on connected domains.
The proof above does not use Courant's theorem or infer a finite
number of nodal components from that cross-check.

The inequality is a necessary condition on the full component Q.
It is not a lower bound on an arbitrary symmetric difference, does
not remove bounded cavities, and does not yield a contradiction for
all possible large or geometrically complicated competitors.
No quantitative gap above 2V_k is claimed for connected Q, and no
optimality claim is made for the physical multiplicity-constrained
class. The disconnected equality example is not a counterpair for
the prescribed plane-wave scattering problem.

No numerical or native verification was run in this independent
derivation. The candidate and its source interface remain subject
to fresh verification. The original alternatives remain unresolved.

# Complete bound source: continuation_016\mismatch_volume_sharpening\SOURCES_AND_SCOPE.md

# Sources, actual reads, and scope

## Primary spectral source

Michael Levitin, Dan Mangoubi and Iosif Polterovich,
*Topics in Spectral Geometry*, author-hosted version TSG230529.pdf:

[Author's complete PDF](https://www.michaellevitin.net/Book/TSG230529.pdf).

Actual retrieved bytes: 11,395,291.
SHA-256: b96684a73839c4a25f03f360213f64f88208ce95220cce243c51720e0993bf00.
PDF length: 348 pages. These facts describe the actual downloaded bytes,
not a claim to have read all pages.

The complete relevant passages actually read are printed pp.151–162,
PDF zero-based indices 158–169, including:

- Definition 5.1.1 and Theorem 5.1.2: exact volume normalization and
  Faber–Krahn for a bounded domain.
- Theorem 5.1.4, Remark 5.1.7, Definition 5.1.8 and Proposition 5.1.11:
  coarea, the critical-set qualification, rearrangement, and the complete
  stated Pólya–Szegő proof.
- The conclusion of the Faber–Krahn proof on pp.158–159, including why
  the rearrangement is an admissible Dirichlet test function.
- Remark 5.1.14: equality implies a ball up to a null set even without
  boundary regularity. The further capacity refinement is identified
  by the source but is not imported into the new argument.
- Theorem 5.1.20 and its complete proof, and Remark 5.1.21:
  Krahn–Szego permits disconnected domains; the source identifies the
  two-equal-ball optimizer and excludes connected-domain attainment.

The book's general W^{1,p} rearrangement statement in Remark 5.1.13
is read but is not silently used as a proved all-function lemma in this
package. The new non-strict argument instead gives an explicit extension
of smooth-domain Faber–Krahn to arbitrary bounded open sets using
H^1_0 density. Its equality step explicitly imports the standard
null-set equality implication described above.

The underlying Euclidean isoperimetric inequality and its rigidity,
Sobolev chain rule, compactness in a smooth containing ball, interior
elliptic regularity and unique continuation are standard foundations.
This package does not claim an independent reading of every reference
cited by the book, nor a derivation of those foundations from axioms.
The exact source proof interface and all new applications are explicit
in PROOF.md. The separate Krahn–Szego proof is a cross-check; the new
proof does not invoke Courant's nodal-domain theorem.

## Retrieval record

The built-in web fetch could not open this 11.4 MB PDF because of its
content-length limit. An initial Python urllib request returned HTTP 406
(tool e0045d, exit 1). The same public URL with a conventional browser
User-Agent and PDF Accept header succeeded; no environment was installed
or changed.

The existing bundled Python and pypdf read the remote PDF in memory.
No full third-party PDF or extracted page text was saved in the repository.
read_primary.py is the actual source-reading script. The
PRIMARY_READ_*.json receipts bind the complete downloaded byte hash and
the extracted-text hashes of the actual selected pages.

The first successful pagination probe (c12e9a, exit 0) inspected PDF
indices 150,153,163,173 to locate printed numbering. Its unrelated
pagination passages are not proof dependencies. The substantive read
(72e454, exit 0) extracted and displayed all of indices 158–169 with no
output truncation. Both successful downloads had the same complete PDF
SHA-256 stated above.

## Native input and independent coverage

INPUT_BINDING.json records the complete source-file bytes/SHA and exact
byte intervals copied as:

- NATIVE_LEMMAS_1_2.snapshot.md: complete definitions, foundations,
  Lemma 1 and Lemma 2, including their full proofs.
- ORIGINAL_CLASS.snapshot.md: the exact original-class target statement.

The actual native PROOF.md source hash is
2a3dfa59acae77dfe5010f34f7d81b85b7096c50b796380bbf2ec40e5ad110fb.
The source bytes belong to the explicitly recorded read version; this
does not freeze any later author edits.

The independent check reconstructs all of the following:

- constant-complex-phase exclusion using the prescribed coefficient-one
  plane wave at infinity and connected individual exterior;
- boundedness and openness of the filled mismatch, and its component
  boundary containment;
- zero values on those boundaries by equality on E;
- H^1_0 membership by compact-superlevel truncation, without a classical
  trace on an irregular mismatch;
- real linear independence, zero-mean selection, positive and negative
  energy identities, and sign-support H^1_0 membership;
- the exact ball eigenvalue and three-dimensional constants;
- equality exclusion for the actual connected physical Q, retaining the
  distinction between a ball and equality modulo a null set.

No material defect in the native Lemmas 1–2 was found in this check.
Their compressed zero-extension argument is expanded in the new proof.
The original nonsharp Proposition 3 is improved here, not declared false.
No later incoming-spectrum construction, numerical mode scan, or native
verification verdict is a premise of this result.

## Limits and novelty

The spectral estimate is classical Krahn–Szego in this dimension; the
new package supplies its precise application to the already constructed
physical filled-mismatch components and a direct two-sign derivation.
No priority claim is made. It does not estimate arbitrary symmetric
differences or establish a uniform excess over the threshold for the
physical class.

There was no numerical experiment, numerical certification, new native
request, helper model, network model API, Git operation or Lean run.
Only primary-source retrieval was performed. The new draft is a candidate
for fresh mathematical verification. Original problem UNRESOLVED;
effective backend identity UNVERIFIED.

# Complete bound source: .runtime\generation\results\relay001\continuation_016_all_mode\PROOF.md

# An all-degree linear solution at the degree-one double-sphere seed

RH_MODE=RETHLAS_ONLY. Allowed history: original task read and assessed before
the matching staged predecessor references; then this lane and public primary
references. Mathematical roles requested: gpt-6-astra / ultra; backend identity
not independently verified. This is an author proof with an exact computation,
prepared for the controller's separate verification. No verifier acceptance,
nonlinear obstacle pair, or resolution of either original alternative is claimed.

The computation below concerns a finite matrix, but the conclusion of the
linear theorem concerns every degree and the full smooth outgoing fields.
The infinite-tail estimate is part of the proof, not a numerical extrapolation.

# Definitions

Keep the prescribed k>0 and d. Choose an orthonormal frame (e1,e2,d), and put
r=k|x|, t=x·d/|x|, rho=sqrt(1-t^2), and q(theta,phi)=rho exp(i phi).
Let a,b be the first two positive zeros of j1, respectively in
(pi,3pi/2) and (2pi,5pi/2). Equivalently sin r-r cos r=0 there.
Write A_r=j1'(r). A dimensionless wall height H means physical height H/k.

We use the following explicit definitions, so no special-function oracle
or imported asymptotic theorem is a dependency:

    j_l(r)=r^l sum_{m>=0} (-r^2/2)^m/[m!(2l+2m+1)!!],
    y_0(r)=-cos(r)/r,   y_1(r)=-cos(r)/r^2-sin(r)/r,
    y_(l+1)(r)=(2l+1)y_l(r)/r-y_(l-1)(r),
    h_l(r)=j_l(r)+i y_l(r).

They solve the spherical radial Helmholtz equation, and

    h_l(r)=(-i)^(l+1) exp(ir)/r
       sum_{m=0}^l (l+m)!/[m!(l-m)!] (i/(2r))^m.           (H)

For completeness, substitution of the j series in the radial ODE gives
the adjacent-term recursion used in its definition. The finite formula (H)
has the same three-term recursion and l=0,1 values as j+i y; this verifies
the equality. The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows by the ODE and
the l=0 normalization, or the adjacent-degree recursion. Hence h_l(r) is
never zero for positive real r. Only h, and never conjugate(h), is outgoing.

P_l are the Legendre polynomials, normalized by P_l(1)=1. Associated order
two means P_l^2=(1-t^2)P_l'', not the square of P_l. The plane wave has
the smoothly convergent expansion

    exp(irt)=sum_{l>=0}(2l+1)i^l j_l(r)P_l(t).              (PW)

Indeed, Rodrigues' formula and l integrations by parts give its Legendre
integral 2 i^l j_l(r); orthogonality gives (PW). Uniform convergence with
all derivatives on bounded r intervals follows from the displayed j series.

The auxiliary seed is U0=j1(r)q. It is entire because
U0=-k^-1(partial_e1+i partial_e2)j0(k|x|). It vanishes on both spheres
r=a,b and has zero scattered field for that auxiliary incidence.
The two physical balls have smooth connected exteriors. At a root,
j1'=cos r is nonzero. These facts do not change its incident field to a plane
wave. For I_epsilon=(1-epsilon)U0+epsilon exp(ik x·d), only epsilon=1
is the original illumination.

# Lemma 1: exact linear boundary equations

## statement

For a differentiable equal-data deformation of the seed with real smooth
radial wall heights, a common outgoing first derivative s1 must make
W=exp(irt)-U0+s1 satisfy

    W(r,theta,phi)=-A_r q(theta,phi)H_r(theta,phi), r=a,b.  (T)

In the forced azimuthal modes 0 and 2, write

    W0(r,t)=exp(irt)+sum_{l>=0} c_l h_l(r)P_l(t),
    W2(r,t)=sum_{l>=2} e_l h_l(r)P_l^2(t).

The m=2 component of W is W2 exp(2i phi). The necessary relation is
W2=conjugate(W0) at a,b. It is equivalent, under the rapidity condition

    for every M>=0,
    sum_l (1+l)^M (|e_l h_l(a)|+|c_l h_l(a)|)<infinity,    (R)

to the following equations at both radii, for all j>=0, with e0=e1=0:

    -j(j-1)e_j h_j(r)
       +2(2j+1)sum_{l>=j+2, l-j even}e_l h_l(r)
     =(2j+1)(-i)^j j_j(r)+conjugate(c_j)conjugate(h_j(r)). (M)

## proof

Taylor differentiation of the zero wall trace gives (T). Equality of the
two scattered derivatives outside the outer base sphere follows by expansion
in outgoing spherical harmonics: zero far field makes each coefficient zero.
Continuation, or the same expansion on the base spherical exterior, gives
the common derivative. The reality of H pairs its m=-1 and m=1 components;
multiplication by q shifts them to m=0 and m=2, yielding W2=conjugate(W0).
The forcing -U0 lies in m=1 and vanishes on the base walls.

The polynomial identity

    P_l^2=-l(l-1)P_l+2 sum_{j<=l-2, l-j even}(2j+1)P_j     (L)

follows as follows. Telescoping P'_(s+1)-P'_(s-1)=(2s+1)P_s gives
tP_l'=lP_l+sum_{j<=l-2}(2j+1)P_j. Substitute this into the Legendre ODE
(1-t^2)P_l''=2tP_l'-l(l+1)P_l. Now insert (L) and (PW) into the boundary
relation. Condition (R), polynomial derivative bounds for P_l, and the
Hankel bounds below justify every sum and coefficient extraction.

Dividing (M) by 2j+1 and subtracting degree j+2 verifies the predecessor's
recurrence, including its phases:

    -j(j-1)/(2j+1) e_j h_j(r)
       +(j+3)(j+4)/(2j+5)e_(j+2)h_(j+2)(r)
     =(-i)^j(2j+3)j_(j+1)(r)/r
       +z_j conjugate(h_j(r))-z_(j+2)conjugate(h_(j+2)(r)),
    z_j=conjugate(c_j)/(2j+1).

Here j_j+j_(j+2)=(2j+3)j_(j+1)/r. No terminal cutoff has been imposed.

# Lemma 2: a positive exact formula and bounds at every large degree

## statement

For l>=1 and r>0, let D_l=(2l-1)!!. Then

    |h_l(r)|^2=r^-2 sum_{m=0}^l
        (l+m)!/(l-m)! * (2m)!/[m!^2 (2r)^(2m)],           (HP)
    D_l/r^(l+1) <= |h_l(r)|
        <= D_l/r^(l+1) exp(r^2/(l+1)),                   (HB)
    |j_l(r)| <= r^l/(2l+1)!! * exp(r^2/[2(2l+3)]).        (JB)

In particular for 0<r<=8 and l>=128,

    |j_l(r)|/|h_l(r)| <= E_l,
    E_l=2*8^(2l+1)/[(2l-1)!!(2l+1)!!],
    E_(l+1)/E_l=64/[(2l+1)(2l+3)]<1/1000.               (E)

## proof

Put z=r h_l and L=l(l+1). Then z''+(1-L/r^2)z=0.
For K=|z|^2, direct differentiation gives

    K'''+4(1-L/r^2)K'+4L K/r^3=0.

Formula (H) says K is a polynomial in r^-2 with constant term one: odd
powers vanish on taking the real modulus square. If K=sum A_m r^-2m,
the last ODE forces

    A_0=1,
    A_(m+1)=(2m+1)[L-m(m+1)]A_m/[2(m+1)].

This gives precisely (HP), all its coefficients are positive, and
A_l=D_l^2. The ratio of consecutive terms, descending from the top term,
is

    (A_(m-1)r^(-2m+2))/(A_m r^(-2m))
      =2m r^2/[(2m-1)(l+m)(l-m+1)]
      <=2r^2/[(l+1)(l-m+1)].

Thus the sum divided by its top term is at most exp(2r^2/(l+1)).
Taking square roots proves (HB). Taking absolute values in the j series
and bounding each new odd denominator below by 2l+3 proves (JB).
For the asserted range the exponential in (JB) is less than 2;
(HB) then gives (E). The ratio in (E) is exact and decreases with l.

# Lemma 3: the infinite tridiagonal reduction

## statement

Define, for j>=0,

    x_j=e_j h_j(a),  x0=x1=0,
    q_j=h_j(b)/h_j(a),  b_j=conjugate(q_j),
    delta_j=q_j-b_j,
    kappa_j=j(j-1)/[2(2j+1)],
    g_j=(-i)^j h_j(a)delta_j/4,
    d_j=b_(j+2)-b_j.

Whenever d_j is nonzero, put

    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    f_j=(g_j-g_(j+2))/d_j.

The rapidly decreasing solutions of (M) are in bijection with the rapidly
decreasing solutions of

    -p_(n-2)x_(n-2)+(1-t_(n-2)+p_n)x_n+t_n x_(n+2)
      =f_(n-2)-f_n,  n>=2.                              (A)

## proof

Subtract conjugate(q_j) times the inner equation (M) from the outer one,
and divide by 2(2j+1). Since j_j=(h_j+conjugate(h_j))/2, the result is

    sum_{l>=j+2, l-j even}(q_l-b_j)x_l
      =kappa_j delta_j x_j+g_j.                          (B)

Set S_j=sum_{l>=j, same parity}x_l and T_j=sum_{l>=j}q_l x_l.
Subtract (B) at j+2 from (B) at j. This gives exactly

    S_(j+2)=p_j x_j+t_j x_(j+2)+f_j.                     (S)

Subtracting (S) at j+2 from (S) at j gives (A).

The converse retains the infinity conditions. For a rapid solution of (A),
write Y_j=p_j x_j+t_j x_(j+2)+f_j. Bounds in the next lemma give Y_j→0.
Equation (A) says Y_j-Y_(j+2)=x_(j+2); summing to infinity proves (S).
The difference between the two sides of (B) is then constant along each
parity. Its limit is zero, so (B) holds including j=0,1. Finally set

    conjugate(c_j)=
     [-j(j-1)x_j+2(2j+1)S_(j+2)-(2j+1)(-i)^j j_j(a)]
       /conjugate(h_j(a)).                               (C)

This recovers (M) at a, and (B) recovers it at b. In particular no lost
low-mode compatibility or arbitrary integration constant survives.

# Lemma 4: analytic control of the infinite tail

## statement

For every j>=128, d_j is nonzero and

    |q_(j+2)/q_j|<3/4,   |d_j|>|q_j|/4,
    |p_j|<=4j E_j,   |t_j|<=4(j+6)E_(j+2).               (TAIL)

The sequence F_n=f_(n-2)-f_n is rapidly decreasing. On the complex
coefficient norm |Re z|+|Im z|, the part of the operator (A) outside its
finite principal block n=2,...,129 differs from the identity, including
both couplings across the block boundary, by an operator of norm at most

    10^5 E_128 < 10^-100.                                (SMALL)

## proof

The exact root certificate in Lemma 5 places 4<a<9/2 and 77/10<b<8;
in particular a/b<3/5. Applying (HB) to the four factors in the q ratio
gives

    |q_(j+2)/q_j|
      <=(a/b)^2 exp(b^2/(j+3)+a^2/(j+1))
      <(9/25)exp(2/3)<18/25<3/4.

The exponent estimate follows even with the larger rational bound
64/130+81/512<2/3. To verify exp(2/3)<2 directly, sum its terms through
degree three and bound the remaining geometric majorant by first omitted
term divided by 1-2/15. Thus |d_j|>=|q_j|-|q_(j+2)|>|q_j|/4.

Writing q explicitly as a quotient of j+i y gives

    |delta_j|/|q_j|
      <=2(|j_j(a)|/|h_j(a)|+|j_j(b)|/|h_j(b)|)<=4E_j.

Since kappa_j<=j/4, these inequalities give (TAIL); for t, use additionally
|q_(j+2)/q_j|<3/4, and weaken the resulting constant if necessary.

To check the forcing rather than assume it, note

    |g_j|/|q_j|
      <=[|j_j(a)|+|h_j(a)||j_j(b)|/|h_j(b)|]/2.

Equations (HB),(JB) bound the right side, for j>=128, by
C R^j/(2j+1)!! with fixed C and R=16, because b^2/a<16.
The same bound with shifted indices, and |d_j|>|q_j|/4, makes f_j and
F_j rapidly decreasing. A fixed finite set of degrees does not affect this.

For row n>=130, the sum of moduli of the coefficients of A-I is at most
32(n+6)E_(n-2). Passing from complex modulus to the coefficient l1 norm
costs at most a factor two. The sequence (n+6)E_(n-2) decreases here by
(E), so all these row sums are at most 64*136*E128. The last two head rows
have only the omitted upper entries t128,t129, and these obey the same
larger bound 10^5 E128. These observations prove the operator bound in
(SMALL), including the tail-to-head lower entries. Its numerical inequality
is an exact rational comparison in the certificate, with no sampled tail.

# Lemma 5: reproducible exact finite certificate

## statement

All d_j for 0<=j<=131 are nonzero. The finite principal matrix of (A) on
n=2,...,129 is invertible. In the norm sup_n(|Re x_n|+|Im x_n|), its inverse
has norm less than 10^6. These statements, the two root isolations, and
the rational comparison in (SMALL) are certified by `certify_linear.py`.

## computation and proof of the certificate's meaning

The complete source is an accompanying immutable proof artifact. The raw
executed output is `logs/relay001/continuation_016_all_mode/linear_certificate.json`;
an immutable byte copy accompanies this proof as `linear_certificate.json`.
The stdout and interpreter version are also preserved. No runtime or package
was installed. Every arithmetic endpoint in this certificate is an integer
divided by Q=10^110. Addition and negation are exact; multiplication rounds
the minimum endpoint product down by integer floor division and the maximum
up by integer ceiling division. Division does the same for all endpoint
quotients and rejects an interval containing zero. Consequently these are
enclosures of exact real operations, not Decimal error estimates.

Complex numbers are rectangles of two such real intervals. The reciprocal
formula conjugate(z)/(Re(z)^2+Im(z)^2) is used only if the computed lower
bound for its denominator is positive. Component-square overestimation is
allowed and cannot invalidate an enclosure.

The two root intervals have the respective left endpoints

    4.4934094579090641753078809272803220822155838722900408028958239619269503
    7.7252518369377071641950689330629866263781593046107911866493282167296450

and each right endpoint is the left endpoint plus 10^-70. Interval Taylor
evaluation certifies opposite strict signs of sin r-r cos r at the endpoints.
The intervals lie in the designated tangent branches, where tan r-r has
strictly positive derivative except at irrelevant integer multiples of pi;
thus they contain exactly the specified first and second positive roots.

Sine and cosine are evaluated through term index 180. For |r|<=8, all
unretained absolute Taylor-term ratios are less than 1/2. Twice the first
omitted absolute term is therefore a rigorous remainder bound. The j_l
series is treated in the same way; its omitted terms have an even smaller
ratio in this range. y_l uses the exact three-term recurrence. After root
isolation, setting j1(a)=j1(b)=0 uses an exact defining equality. All other
dependencies on the root intervals are retained by interval arithmetic.

The source computes q,d,p,t and checks all required complex divisions. The
finite matrix splits into two parity tridiagonal blocks. For each it computes
the interval LU pivots v_i and multipliers m_i by

    v_0=D_0,   m_i=L_i/v_(i-1),   v_i=D_i-m_i U_(i-1).

Every pivot is checked nonzero, proving nonsingularity of the exact matrix.
For a right side with sup coefficient l1 norm at most one, forward elimination
is bounded by Y_0=1 and Y_i=1+|m_i|_1 Y_(i-1). Back substitution is bounded by

    X_i=|1/v_i|_1 [Y_i+|U_i|_1 X_(i+1)],

with zero omitted final term. These are valid because the complex l1 norm
is submultiplicative. The stored bounds are all below 10^6; the largest
computed upper bound is less than 13. The deliberately weaker 10^6 bound
is sufficient for (SMALL). The final rational checks compute E128 from
integer double factorials and prove 10^5 E128<10^-100 exactly.

The assertions in the executable all passed. This is proof by explicit
integer computation of the finite inequalities stated here. It is not a
claim that an uninspected subprocess exit proves the rest of the argument;
the analytic reduction, all-tail bound, and reconstruction are separate lemmas.

# Theorem 6: an actual smooth solution of the full all-degree linear problem

## statement

At the exact degree-one seed and the prescribed plane-wave direction and
frequency, equations (M) have exactly one pair of coefficient sequences
(c_l,e_l), with e0=e1=0, satisfying (R). They define smooth outgoing fields
on r>=a and smooth real dimensionless wall heights H_a,H_b satisfying (T).
This is a solution of the full linearized two-wall problem in the forced
m=0,2 sector, not a finite-mode matching statement.

## proof

Let X be the Banach space of bounded sequences indexed by n>=2 with the
coefficient l1 sup norm. Let A denote (A), and let A0 be its finite principal
block on 2,...,129 direct summed with the identity on all higher indices.
Lemma 5 gives ||A0^-1||<10^6. Lemma 4 gives ||A-A0||<10^-100.
Set K=A0^-1(A-A0). Then ||K||<10^-94<1, so the series
sum_{m>=0}(-K)^m converges in operator norm. Multiplying its partial sums
by I+K leaves a remainder of norm at most ||K||^(m+1), which tends to zero.
Thus A^-1=(sum(-K)^m)A0^-1 exists and is bounded. This supplies the complete
Neumann-series argument here, without importing a result from a paper.

The right side F belongs to X by Lemma 4, so x=A^-1F exists uniquely as a
bounded sequence. Its own recurrence gives

    |x_n| <= |F_n|+||x||_infinity
       (|p_(n-2)|+|t_(n-2)|+|p_n|+|t_n|).

Both sequences on the right are rapidly decreasing. Therefore x is rapidly
decreasing: for each integer M, sum(1+n)^M|x_n| is finite. Lemma 3 now
recovers all of (M), including the equations at j=0,1 and both radii.
In formula (C), multiplication of |conjugate(c_j)| by |h_j(a)| cancels
the denominator's modulus. Polynomial factors times x, its parity tail S,
and the regular plane coefficient are all rapid. This proves (R).
Conversely (R) would give a bounded x solving (A), so uniqueness follows.

We also verify that the coefficient construction produces actual exterior
fields. Positivity of (HP) gives |h_l(r)|<=a|h_l(a)|/r for every r>=a.
Repeated radial differentiation, using the radial ODE or adjacent-degree
recursions and (HB), introduces at most polynomial factors in l on each
bounded radial interval. Angular derivatives of P_l and P_l^2 have polynomial
growth in l. Therefore (R) gives uniform convergence with every spatial
derivative down to r=a. The solutions satisfy Helmholtz termwise.
Their radiation condition is also genuine: for each fixed l it follows
from (H); dominated summation is valid because r|h_l(r)|<=a|h_l(a)| and
the corresponding derivative bound for r(h_l'-i h_l) is at most a polynomial
factor times |h_l(a)| on r>=a. For example use h_l'=l h_l/r-h_(l+1)
and apply the same positive-polynomial bound to each term. The fixed-l
Sommerfeld remainder tends to zero, so the summed remainder does too.
No incoming conjugate(h) term is present in the constructed scattered fields;
conjugate(h) appeared solely from conjugating the m=0 boundary equation.

At either sphere, W2=(1-t^2)psi_r(t) for a smooth function psi_r on [-1,1],
as follows directly from its P_l'' series. Equation (M) makes
W0=(1-t^2)conjugate(psi_r). Define

    h_r(t)=-W0(r,t)/(A_r rho),
    H_r=h_r exp(-i phi)+conjugate(h_r)exp(i phi).

Here h_r=-rho conjugate(psi_r)/A_r, so the apparent division at a pole
is removable in Cartesian angular coordinates: rho exp(±i phi) are smooth
coordinate functions on the sphere. H_r is smooth and real, and
-A_r q H_r=W0+W2 exp(2i phi). Taking W=W0+W2 exp(2i phi)-U0 gives (T).
In particular the polar degeneracy has not been ignored. Dimensionless
heights correspond to H_r/k in the original coordinates and fixed k,d.

## scope and first unsupported implication

This theorem supplies the previously missing all-degree linear arrow.
Its proof does not supply second or higher derivatives of real zero walls,
nor any nonzero-epsilon exact pair, nor continuation to epsilon=1.
The first nonlinear equations and their countertests are developed in the
companion `NONLINEAR.md`. The original alternatives remain unresolved.

# Reproducibility and source scope

From the current generation workspace run the permitted installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/certify_linear.py
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/normalized_diagnostics.py 32

The first script is the exact interval/rational certificate. The second
is an exploratory 480-digit Decimal comparison, reproducing the predecessor's
low coefficients by the new recurrence. Its N32 result has e2 approximately
0.4734368352062741446+0.1171464738477140559i. That decimal is not an enclosure
used in the theorem. The raw finite residual in this diagnostic is nonzero.

The matching staged PROOF.md supplied the seed, (M),(REC),(R); their needed
equations were derived again above. The staged source and results were read
and are treated as historical author material. The theorem retrieval service
returned unrelated inverse-scattering theorems and a generic Neumann-series
statement; none is used as an imported theorem. DLMF 10.19 was consulted for
large-order background, but (HP),(HB),(JB) and every bound used here are proved
from explicit formulas. There is thus no external paper theorem used as a
black box in Theorem 6. The elementary geometric-series inverse proof is
included. The controller retains responsibility for independent verification.

# Complete bound source: .runtime\generation\results\relay001\continuation_016_all_mode\NONLINEAR.md

# The first nonlinear compatibility problem and a scoped repair

This continues the exact all-degree first derivative in `PROOF.md`. It fixes
the forced first derivative constructed there, with other homogeneous sectors
initially zero. Statements here are author claims pending the controller's
separate verification. The original endpoint is not resolved.

# Proposition 7: exact second-order equations, including the poles

## statement and hypotheses

Keep the notation and solution of Theorem 6. Suppose a twice differentiable
real-wall equal-data family exists for the affine illumination
I_epsilon=(1-epsilon)U0+epsilon p, and expand

    U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2),
    r_epsilon=r+epsilon H_r+epsilon^2 K_r/2+o(epsilon^2).

The field Z must be outgoing. Set F=W+U0=p+s1, and L_r=K_r-2H_r.
At both r=a,b it must satisfy

    Z+2H_r partial_r F+H_r^2 j1''(r) q=-A_r q L_r,        (N)

where L_r is real and smooth. Write

    F=u+v exp(2i phi),  partial_r F=U+V exp(2i phi),
    H_r=h exp(-i phi)+conjugate(h)exp(i phi),
    h=-u/(A_r rho),  v=conjugate(u) at the wall.

It is sufficient to seek Z in azimuthal modes -1,1,3. Its necessary real-wall
conditions are

    z3-conjugate(z_minus1)=2 conjugate(h)(conjugate(U)-V),  (N13)
    Im z1=g_r(t),
    g_r=2 Im[partial_r(u v)]/(A_r rho).                   (N1)

Here u,v in partial_r(uv) are differentiated before restricting to the wall.
The boundary values of g_r are smooth m=1 scalar amplitudes: g_r=rho times
a smooth function of t. Every solution of (N1),(N13) with the indicated
smooth spherical mode behavior makes the quotient defining L_r in (N)
smooth at the poles as well as real.

## proof

Twice differentiating the zero wall trace gives
Z+2H_r partial_r W+H_r^2 j1''q=-A_r q K_r.
Since partial_r W=partial_r F-A_r q on the wall, this is (N).
The radial ODE at j1(r)=0 gives j1''=-2A_r/r, a real number.
The term H_r^2 j1''q divided by q is real and hence drops out of the
phase conditions. In the remaining terms, pairing modes -1 and 3 gives
(N13); taking the imaginary part of the m=1 coefficient gives

    Im z1=-2 Im[conjugate(h)U+hV]
          =2 Im[vU+uV]/(A_r rho),

which proves (N1). The factors u and v at either wall each contain rho^2,
so g_r/rho is smooth; the normal derivatives U and V are also smooth,
and V contains rho^2.

More explicitly, put B=Z+2H partial_r F+H^2j1''q. Its m=3 amplitude is
rho^3 times a smooth t function, as is required for a smooth m=3 field.
Equation (N13) makes B_minus1=conjugate(B3), so this coefficient has the
extra rho^3 factor, beyond the ordinary rho factor of an m=-1 field.
Thus B_minus1/q has the required rho^2 exp(-2i phi) smooth behavior.
The m=3 quotient similarly has rho^2 exp(2i phi). The m=1 quotient is a
smooth real axisymmetric function by (N1). These facts prove full pole
removability, rather than merely a phase identity away from the axis.

# Lemma 8: the scalar m=1 system separates an exact resonance from the tail

## statement

Let R_l(t)=rho P_l'(t), l>=1, with no Condon sign. Expand

    g_r(t)=sum_{l>=1}g_(r,l)R_l(t),   g_(r,l) real,
    z1(r,t)=sum_{l>=1}a_l h_l(r)R_l(t).

The degree-one solvability condition is

    b^2 A_b g_(b,1)=a^2 A_a g_(a,1).                     (COMP1)

It holds exactly for the first derivative of Theorem 6. For l>=2, define

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/D_l,
    s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/D_l.                (RS)

Then D_l is nonzero and the unique modewise outgoing coefficient is
a_l=r_l+i s_l. The sequence r_l h_l(a) is rapidly decreasing.
Consequently (N1) has a smooth outgoing solution if and only if

    for every M>=0,
    sum_{l>=2}(1+l)^M |h_l(a)|
       *|y_l(a)g_(b,l)-y_l(b)g_(a,l)|/|D_l|<infinity.    (QTAIL)

The free degree-one imaginary coefficient does not affect this criterion.

## proof

For real r, Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l.
The two wall equations are a real two-by-two system, whose solution is
(RS). At l=1 both j1 values vanish. The Wronskian at a root is
-A_r y1(r)=1/r^2, so consistency of the two remaining equations is
(COMP1); Re a1=-a^2 A_a g_(a,1), while Im a1 is free.

To show D_l is nonzero for l>=2, consider z(r)=r j1(r) on (a,b).
It has no interior zero and solves -z''+2z/r^2=z. For any compactly
supported smooth f, integration by parts gives

    integral_a^b (|f'|^2+(2/r^2-1)|f|^2)
      =integral_a^b z^2 |(f/z)'|^2>=0.

By density the inequality holds for H1_0(a,b). Replacing 2 by l(l+1)
strictly increases the quadratic form, by at least
[l(l+1)-2]b^-2 ||f||^2. Thus no nonzero l>=2 radial solution at energy
one has zero endpoint values. Such a solution would exist if D_l=0.

For completeness, (COMP1) is not an unexplained favorable residual.
On the shell, F and U0 solve Helmholtz and F=-A_r q H on the walls.
The scalar source has

    Im[conjugate(q)H partial_r F]
      =-Im[conjugate(F)partial_r F]/A_r.

Let sigma_b=1 and sigma_a=-1. Green's identity gives
sum_r sigma_r r^2 Im integral_(S2) conjugate(F)partial_r F=0,
since the shell integral of |gradient F|^2-|F|^2 is real. The azimuthal
average of Im[conjugate(q)H partial_r F] is -rho g_r/2.
Orthogonality of the R_l, in particular R1=rho, turns
this exact flux identity into (COMP1). All integrations are on the smooth
fixed shell, and all series converge with derivatives by Theorem 6.

It remains to separate a true tail issue from a spurious one. For large l,
(JB) and its first-term alternating-series lower bound give

    j_l(r) >= (1/2)r^l/(2l+1)!!, r=a,b,
    |j_l(a)/j_l(b)|<=4(a/b)^l.

Also (HB),(E) give |y_l(r)| comparable to |h_l(r)|. Hence
|y_l(b)j_l(a)/(y_l(a)j_l(b))| tends to zero geometrically, and for all
sufficiently large l

    |D_l| >= (1/2)|y_l(a)j_l(b)|
            >= (1/4)|h_l(a)j_l(b)|.

The formula for r_l now implies

    |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l |g_(b,l)|.

These are rapid sequences because the wall sources are smooth. The
finitely many remaining degrees do not matter. Finally
|a_l|=(r_l^2+s_l^2)^(1/2) for real r_l,s_l, so the full outgoing trace
is rapid exactly when the weighted s_l sequence is rapid. This is (QTAIL).

# Lemma 8a: an exact analytic-data counterexample to a sufficiency shortcut

## statement

There are real analytic auxiliary scalar wall data g_a,g_b satisfying
(COMP1) for which (N1) has no smooth outgoing solution, even though every
individual degree is solvable. These auxiliary data are not asserted to
equal the actual quadratic sources in (N1).

## proof

Fix s=1/2 and take

    g_a=0,
    g_b=rho[s(1-2st+s^2)^(-3/2)-s]
       =sum_{l>=2}s^l R_l(t).

The Legendre generating function follows by substituting its power series
into the Legendre recurrence; differentiation in t gives this identity.
The displayed functions times exp(i phi) are real analytic on the sphere,
and their degree-one coefficients vanish. Thus (COMP1) holds exactly.
Formula (RS) gives

    a_l h_l(a)=-s^l |h_l(a)|^2/D_l, l>=2.

The upper bounds (HB),(JB) show, for large l,
|D_l|<=C |h_l(a)| b^l/(2l+1)!! with fixed C. The lower bound (HB) then gives

    |a_l h_l(a)| >= C^-1 s^l
       (2l-1)!!(2l+1)!!/[a^(l+1)b^l].

Each double factorial dominates the corresponding ordinary factorial, so
this grows faster than every polynomial. It violates (QTAIL), indeed the
polynomial growth necessary for distributional angular traces. This proves
that even analytic forcing plus exact resonance compatibility is insufficient.
It does not decide (QTAIL) for the actual source from Theorem 6.

# Actual nonlinear countertest

`second_order_diagnostics.py` forms the actual quadratic sources from the
first derivative. It retains 480 Decimal digits, computes Legendre
polynomial products, and projects the source using exact polynomial
identities before the Decimal evaluation. Its source relation at each wall
uses the exact identity u=conjugate(v); finite mismatch is separately logged.
The runs at N=40,60,80 are retained in
`logs/relay001/continuation_016_all_mode/second_order_diagnostics_N40_60_80.json`;
the later N=100,120 runs are in `second_order_diagnostics.json` there.
These are rounded exploratory computations, not interval certificates.

For N=120 the necessary inner outgoing coefficient magnitudes are:

| l | Magnitude of a_l h_l(a), rounded |
|---|---:|
| 20 | 7.1502708185e14 |
| 40 | 2.5249724166e41 |
| 60 | 8.9992974297e70 |
| 80 | 3.6339874408e102 |
| 100 | 8.0110911370e135 |

N=100 and N=120 agree in the printed 30-digit degree-80 trace. At degree
100 their relative difference is about 1.8e-10. The N=120 degree-one
compatibility residual is about 1.66e-98; the finite outer-wall mismatch
is about 7.91e-100. The tiny resonance residual does not cancel the large
higher-degree trace. The r_l contribution is small; it is s_l h_l(a) that
dominates these values. For example at l=100 the computed s_l is about
9.2884685608e14, whereas r_l is about 1.1857675932e-183.

These data identify a concrete obstruction candidate, but they do not
prove failure of (QTAIL): any finite collection of large coefficients is
consistent with rapid eventual decay. There is no claimed infinite-growth
theorem, no claimed nonlinear no-go theorem, and no original counterpair.

# Proposition 9: the radial kernel does not alter this high-degree countertest

## statement

One unforced first-order kernel, at fixed auxiliary seed illumination, is

    F_rad=i tau h1(r)q,  H_rad,r=tau y1(r)/A_r, tau real.

Adding it to the constructed first derivative changes the scalar m=1
quadratic source only in degree one. It cannot cancel any l>=2 term in
(QTAIL). This statement does not classify other homogeneous sectors.

## proof

At either root, F_rad=-tau y1(r)q=-A_r q H_rad,r; it is outgoing.
Products of its m=1 field or m=0 height with the forced m=0,2 field or
m=±1 heights have azimuthal modes 0 or 2. They do not contribute to m=1.
The pure radial product contributes

    -2 Im[H_rad partial_r(i tau h1)]rho
       =-2 tau^2 y1(r)rho,

using j1'=A_r. This is solely R1=rho. The real radial Hessian term
divided by q remains real and cannot change the phase criterion.

# Proposition 10: an explicit entire-illumination repair of the scalar block

## statement and scope

For the particular first derivative of Theorem 6, all the quadratic source
coefficients g_(a,l),g_(b,l) obey a bound C K^l/l! after adjusting fixed C,K.
Define r_l,s_l by (RS), set s1=0, and use the compatible degree-one value
of r1. The regular field

    J(r,theta,phi)=i sum_{l>=2}s_l j_l(r)R_l(t)exp(i phi)  (J)

is an entire Helmholtz solution. The field

    Z1_repaired=J+sum_{l>=1}r_l h_l(r)R_l(t)exp(i phi)     (ZR)

has a smooth outgoing scattered part and satisfies the scalar condition
(N1) at both walls. This is an actual all-degree repair of that block if
the auxiliary illumination path is explicitly changed to

    I_tilde_epsilon=(1-epsilon)U0+epsilon p
                      +epsilon^2(1-epsilon)J/2.          (IP)

This path retains I_tilde_0=U0, I_tilde_0'=p-U0 and I_tilde_1=p, but has
I_tilde_0''=J. It changes the affine interpolation. It does not solve the
remaining second-order block, integrate zero walls, or construct an
epsilon=1 physical equal-data pair. No outgoing field is being substituted
for the incoming part of J.

## proof

The proof of Lemma 4 gives more than rapidity: its forcing is bounded by
an exponential in l divided by (2l-3)!!. The off-diagonal bounds are
superfactorial. The bounded solution's own recurrence therefore gives
|x_l|<=C K^l/l! after absorbing polynomial factors into K. Formula (C)
gives the same form for c_l h_l(a). Radial derivatives add only polynomial
factors. The corresponding estimates hold on the outer wall by (HB).

The elementary recurrence for P_l implies
|P_l(z)|<=[2(1+|z|)]^l; Cauchy's estimate on a circle of radius one
gives analogous bounds for each fixed derivative. Summing the factorial
coefficient bounds proves that u,v,U,V, and v/(1-t^2) on the walls
extend to entire functions of t with bounds C exp(T|t|), after enlarging
constants to absorb polynomial factors. Products preserve this property.
Complex conjugation of a real-axis analytic function here means conjugating
its Taylor coefficients, also an entire function with the same bound.
Thus g_r/rho is entire of finite exponential type, by the expression in (N1).

Here is a direct coefficient bound to avoid invoking a Paley-Wiener theorem.
Let B(t) be an entire antiderivative of g_r/rho. It has a bound
C exp(T|t|) with enlarged constants. Cauchy's derivative estimate on a
circle of radius l/max(T,1), and l!<=l^l, bounds |B^(l)(t)| on [-1,1]
by C K^l. Rodrigues' formula and integration by parts then bound the
Legendre coefficient b_l of B by C(2l+1)K^l/(2^l l!). Differentiation
shows g_(r,l)=b_l for l>=1, proving the stated factorial estimate.

The determinant bound in Lemma 8 and the lower j bound show

    |s_l|<=C [|g_(b,l)|+(a/b)^(l+1)|g_(a,l)|]/|j_l(b)|

for large l, with harmless fixed constants. Since
(2l+1)!!/l!<=(2l+1)2^l, the factorial estimate implies |s_l|<=C K1^l
after enlarging K1. The regular j series now proves uniform convergence
of (J), with all derivatives, on every bounded set. The origin is removable:
r^l R_l(t)exp(i phi) is a homogeneous harmonic polynomial, and j_l(r)/r^l
is an entire power series in r^2. Thus J is entire and solves Helmholtz.

Lemma 8 already proved that r_l h_l(a) is rapid, so the scattered part
in (ZR) is a genuine smooth outgoing field. Its imaginary wall coefficient
is r_l y_l+s_l j_l, exactly g_(r,l). The compatible l=1 component is
handled by r1 with s1=0. Finally twice differentiating the added term in
(IP) at zero gives J. It vanishes at epsilon=1. This proves precisely
the scoped repair claimed, with its incident-field change explicit.

# The remaining coupled block, written exactly

To retain the rest of the nonlinear problem, put T_l=rho^3 P_l''' for l>=3.
The exact identity

    T_l=-(l-1)(l-2)R_l
          +4 sum_{j<=l-2, l-j even}(2j+1)R_j              (L13)

follows by differentiating the telescoped Legendre identity and combining
it with the differentiated Legendre ODE. Write
z3=sum E_l h_l T_l, z_minus1=sum D_l^out h_l R_l, and expand the right
side of (N13) as sum S_(r,j)R_j. Then at both radii

    -(j-1)(j-2)E_j h_j(r)
       +4(2j+1)sum_{l>=j+2, l-j even}E_l h_l(r)
       -conjugate(D_j^out)conjugate(h_j(r))=S_(r,j), j>=1,
    E1=E2=0.                                            (M13)

This has the same tail-sum structure as (M), with shifted coefficient
kappa_j=(j-1)(j-2)/[4(2j+1)] and with a quadratic two-wall forcing.
Its smoothness, its low-mode conditions, and compatibility with full (N)
must be proved separately. The J repair changes only the scalar block,
so (M13) is unchanged by that repair at this order.

# First open arrow, limitations, and reproduction

For the selected original affine path and its constructed forced first
derivative, the one first open arrow is:

    The exact quadratic sources g_a,g_b satisfy (QTAIL).

The numerical countertest does not decide this arrow. The radial-kernel
repair does not change it. The explicit J repair changes the interpolation
and solves only its scalar second-order block. None of these statements
rules out other derivatives, other seeds, non-differentiable routes, or
arbitrary original equal-data pairs.

Reproduce the diagnostic with the permitted installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/second_order_diagnostics.py 100,120 100

Its default output is the current lane's changing diagnostic log. Preserve
an existing log before rerunning with different arguments. The retained
scripts and raw outputs specify all normalizations and phases. No external
paper theorem is used in these nonlinear reductions or the scalar repair.

# Complete bound source: continuation_016\second_order_shell_probe\PROOF.md

# Proof of the scoped second-order statements

Status: CANDIDATE awaiting a fresh verifier. The exact implications below do not rely on the numerical tables. They do not assert existence or nonexistence of the original equal-far-field pair.

## 1. Geometric expansion and outgoing normalization

All coordinates are dimensionless, k=1. Let alpha,beta be consecutive first and second positive j_1 zeros. On a sphere r=r_i, U_0=0 and partial_r U_0=q_i s exp(i phi). The radial l=1 equation is

    j_1''+2 j_1'/r+(1-2/r^2)j_1=0.

Consequently partial_r^2 U_0=-2q_i s exp(i phi)/r_i on that sphere. Expanding U_epsilon at r_i+epsilon H_i+epsilon^2 K_i gives, in orders epsilon and epsilon^2,

    W_i+H_i partial_r U_0=0,
    V_i+H_i partial_r W_i+K_i partial_r U_0
                         +(H_i^2/2)partial_r^2 U_0=0.

This proves the two Taylor equations and the displayed G_i. There is no hidden factorial: the coefficients in the chosen expansions multiply epsilon^2 directly. Since the incidence is affine in epsilon, its second coefficient is zero. Thus an actual family's second coefficient V has no incoming component. The asserted smooth parameter dependence is needed here; no existence of such a family is inferred from a formal solution.

For any quantity Z let Z_1(t)=(2pi)^(-1) integral_0^(2pi) Z(t,phi) exp(-i phi) dphi. Multiplying the second Taylor equation by exp(-i phi) shows that its imaginary part vanishes pointwise because q_i,s,K_i are real. Averaging gives Im V_1=-Im G_{i,1}. This is only one necessary part of the real-height equation. Noncentral azimuthal equations and smooth division at the poles still have to hold.

Fix h_l=j_l+i y_l, the outgoing spherical Hankel function, and P_l^1=-s P_l'. Separation of the outgoing Helmholtz field gives V_1(r,t)=sum_{l>=1} v_l h_l(r)P_l^1(t). For a smooth trace at r=alpha these coefficients have rapid angular decay, and the trace and projections can be taken termwise. Legendre orthogonality and its differential equation give

    integral (1-t^2)P_l'P_m' dt
      =l(l+1) integral P_l P_m dt
      =2l(l+1)/(2l+1) if l=m, and zero otherwise.

Write this positive diagonal norm as N_l. Projecting Im V_1=-Im G_{i,1} gives Im(v_l h_l(r_i))=b_{i,l}. Since j_l,y_l are real at real radii, Im(v_l h_l)=y_l Re v_l+j_l Im v_l. This is exactly the real matrix in STATEMENT.md.

## 2. Nonresonant degrees and the l=1 equation

The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows either from the radial ODE and the l=0 normalization or the explicit Hankel formula. It implies that j_l,y_l are independent and h_l has no positive real zero. At a j_1 zero,

    y_1(r_i)=-1/(r_i^2 q_i),   q_i!=0.

The l=1 matrix therefore has rank one; the compatibility b_alpha,1/y_1(alpha)=b_beta,1/y_1(beta) is precisely the oriented r_i^2 q_i b_i,1 identity in the statement. When it holds, Re v_1 is fixed and Im v_1 is free in this central equation. Dividing a tiny rounded numerical determinant at l=1 would be invalid; the code does not do so.

For completeness, D_l cannot vanish for l>=2. Put z=r j_1(r). It has no zero in (alpha,beta) and solves

    -z''+2z/r^2=z,  z(alpha)=z(beta)=0.

For a compactly supported test f, integration by parts gives

    integral [|f'|^2+(2/r^2-1)|f|^2] dr
        =integral z^2 |(f/z)'|^2 dr >=0.

By density the left side is nonnegative for every f in H_0^1(alpha,beta). For l>=2, increasing the potential adds

    [l(l+1)-2] integral |f|^2/r^2 dr
        >=[l(l+1)-2]/beta^2 integral |f|^2 dr.

Hence no nonzero l>=2 radial solution of eigenvalue 1 can have both zero endpoint values. If D_l vanished, independence of j_l,y_l would produce just such a solution r(A j_l+B y_l), a contradiction. This also explains why modal inversion at l>=2 is mathematically legitimate, although its numerical conditioning becomes severe.

## 3. The l=1 compatibility is automatic for an exact first derivative

This argument does not need the restricted m=0,1,2 ansatz or outgoing radiation. It holds for any smooth Helmholtz W on the closed shell that satisfies W_i=-q_i s exp(i phi)H_i with real H_i.

Because the Helmholtz equation has real coefficients,

    div Im(conjugate(W) grad W)=0.

The divergence theorem, with the minus radial normal on the shell's inner boundary, gives

    0=beta^2 integral_S2 Im(conjugate(W) W_r)(beta)
       -alpha^2 integral_S2 Im(conjugate(W) W_r)(alpha).

On each wall, substitute W=-q_i s exp(i phi)H_i. The term subtracted in G_i is a real multiple of exp(i phi), so

    Im(conjugate(W)W_r)=-q_i s Im(exp(-i phi)G_i).

Its spherical integral is -2pi q_i integral s Im G_{i,1} dt. By P_1^1=-s and N_1=4/3,

    b_{i,1}=(3/4) integral s Im G_{i,1} dt.

The two boundary fluxes are therefore -8pi q_i b_{i,1}/3. The oriented flux identity gives exactly beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1=0. Thus this resonant compatibility cannot be promoted into an independent obstruction against a genuine smooth first derivative.

## 4. Central forcing for the selected ansatz and its finite defect

Write W=W_0+W_1 exp(i phi)+W_2 exp(2i phi), with W_1=-j_1 s. Let E=sum e_l h_l P_l'', E_rad=sum e_l h_l'P_l'', W_2=s^2 E, and W_r2=s^2 E_rad. The first-order boundary matching W_0=conjugate(W_2)=s^2 conjugate(E) leads to

    H_-= -s conjugate(E)/q_i,
    H=H_- exp(-i phi)+conjugate(H_-) exp(i phi).

For finite E this is smooth at both poles: s exp(plus/minus i phi) is the smooth coordinate x plus/minus i y on the unit sphere, while E is a polynomial in t. For infinite series, the assertion requires the corresponding smooth coefficient convergence; it is not licensed merely by matching finitely many degrees.

The central coefficient of H W_r is

    H_- W_r2+conjugate(H_-)W_r0
       =-s/q_i [s^2 conjugate(E)E_rad+E W_r0].

The W_r1 term contributes only azimuthal modes 0 and 2 and hence does not enter this expression. The central coefficient of H^2 q_i s exp(i phi)/r_i is 2s^3 |E|^2/(q_i r_i), which is real. Taking -Im G_1/s proves the stated F formula. Since -Im G_1=s F and P_l^1=-s P_l', projection gives b_l=-N_l^(-1) integral s^2 F P_l' dt, including its minus sign.

For any finite approximation define delta=W_0-s^2 conjugate(E). The azimuthal average of the boundary current is

    C_i:=integral Im(conjugate(W_0)W_r0+conjugate(W_2)W_r2) dt
        =q_i integral s^2 F_i dt
           +integral Im(conjugate(delta_i)W_r0) dt
        =-(4/3)q_i b_{i,1}+D_i,

where D_i is the latter defect integral. W_1 contributes zero radial current, since its radial factor is real, so the full shell current identity still yields beta^2 C_beta-alpha^2 C_alpha=0. Rearrangement proves

    beta^2 q_beta b_beta,1-alpha^2 q_alpha b_alpha,1
        =(3/4)(beta^2 D_beta-alpha^2 D_alpha).

The finite approximation's resonant residual is therefore explained by its actual first-order boundary defect. Small resonant residual alone does not certify small boundary defect or a physical derivative.

## 5. Exact amplification formula and the missing tail bridge

For l>=2 abbreviate j_l(alpha),y_l(alpha),j_l(beta),y_l(beta) as j_a,y_a,j_b,y_b. Solving the real matrix gives

    Re v=(b_a j_b-b_b j_a)/D,
    Im v=(y_a b_b-y_b b_a)/D,
    D=y_a j_b-y_b j_a.

Therefore

    Re(v h_a)=j_a Re v-y_a Im v
      =[(j_a j_b+y_a y_b)b_a-(j_a^2+y_a^2)b_b]/D
      =-|h_a|^2 (b_b-R b_a)/D.

This proves the exact eta formula. Smoothness on the inner sphere makes the spherical harmonic coefficients rapidly decreasing. The squared norm of P_l^1 exp(i phi) is 2pi N_l, which grows only polynomially in l. Repeated integration by parts with the spherical Laplacian then implies that v_l h_l(alpha), and hence A_l eta_l in absolute value, decays faster than every inverse power. There is no assertion here that eta fails that requirement for the genuine unknown infinite solution.

For an approximation eta_N=b_b,N-R b_a,N, the triangle inequality gives

    |eta| >= (|eta_N|-epsilon_b-|R|epsilon_a)_+.

Multiplication by A proves the conditional trace lower bound. With ||F-F_N||_infinity<=e, weighted Cauchy-Schwarz gives

    |b_l-b_l,N|
       <=N_l^(-1) e integral (1-t^2)|P_l'| dt
       <=e sqrt[(integral (1-t^2)dt)/N_l]
       =e sqrt[2(2l+1)/(3l(l+1))].

Here is an explicit route from first-order tails to such an e. Suppose, on either fixed wall,

    ||E-E_N||_infinity<=a_E,
    ||E_rad-E_rad,N||_infinity<=a_R,
    ||W_r0-W_r0,N||_infinity<=a_0.

Let M_E=||E_N||_infinity, M_R=||E_rad,N||_infinity, M_0=||W_r0,N||_infinity. Subtract the two quadratic expressions for F and use 0<=1-t^2<=1. The product identity (E_N+delta_E)(R_N+delta_R)-E_N R_N, also with conjugation on the first factor, yields

    ||F-F_N||_infinity
       <= [a_E(M_R+M_0)+(M_E+a_E)(a_R+a_0)]/|q_i|.

This bound is valid for actual uniform errors in the exciting polynomial factors and normal derivatives. A small L2 Dirichlet mismatch cannot replace a_E,a_R,a_0, and no normal-derivative error has been inferred from a trace residual in this package. If these errors and the finite eta_N arithmetic were enclosed rigorously, the displayed lower bound would transfer one finite computation to the whole physical derivative. To refute smoothness, one would additionally need control for an unbounded sequence l, not only a large finite number of modes. Both requirements remain open.

## 6. Exact identities used for the finite projection

The code uses rational Legendre coefficients. The identity

    U_l(t):=(1-t^2)P_l'(t)=l(l+1)/(2l+1)[P_{l-1}(t)-P_{l+1}(t)]

is checked independently against exact polynomial differentiation in every required degree. Rodrigues' formula and integration by parts give

    integral t^m P_n(t) dt = 0, if m<n or m-n is odd;
    integral t^m P_n(t) dt = 2 m!/[(m-n)!!(m+n+1)!!], otherwise.

Thus the polynomial part of integral U_l F is projected with exact rational monomial moments before Decimal coefficients are inserted. For the plane part write

    W_r0=it exp(irt)+S_r(t),
    Q(t)=(1-t^2)conjugate(E)E_rad+E S_r.

The real polynomial contribution is Im integral U_l Q, and the plane contribution is Im[i integral U_l t E exp(irt)]. Exponential moments are computed by the absolutely convergent Taylor formula

    I_m(r)=integral t^m exp(irt)dt
          =sum_(n>=0,m+n even) (ir)^n/n! *2/(m+n+1).

Uniform absolute convergence on [-1,1] justifies integration termwise. An independently evaluated integration-by-parts recurrence,

    I_0=2 sin(r)/r,
    I_m=[exp(ir)-(-1)^m exp(-ir)]/(ir)-m I_(m-1)/(ir),

checks the result but is not used as the primary numerical method because it amplifies roundoff at high m. A second independent audit expands the polynomial U_l t E in ordinary Legendre polynomials by exact rational moments and then uses integral exp(irt)P_n=2 i^n j_n(r). It agrees numerically with the monomial-Taylor projection, with maximum discrepancy about 2.14e-603 in the selected 640-digit checks. These agreements check implementation; they are not interval error bounds.

The normal derivatives in the code use h_0'=-h_1 and h_l'=h_(l-1)-(l+1)h_l/r for l>=1. These follow directly from the normalized spherical Bessel recurrences. The original 480-digit free-tail source is not otherwise altered: its exposed copy adds two raw-array return values. Every e_l,c_l from each run is retained in the output, including the two free tail entries.

## 7. Scope of the actual numerical evidence

The runs at N=16,24,32,36 solve only the original finite first-order equations through degree N. Their real heights are constructed from E, so they are smooth finite polynomials, but the complete plane trace is not matched. The first-order normalized inner L2 mismatch decreases from about 4.49 at N16 to 8.62e-11 at N36. This is not an inverse estimate for the missing infinite system.

At fixed degrees 12,16,20,24, the inner second-order outgoing trace magnitudes at N36 are approximately 9.8994e4, 3.1483e9, 3.5751e14, 2.6742e19. Their relative changes from N32 are respectively 1.19e-9, 2.24e-8, 3.17e-7, 2.50e-7. Degree 32 gives about 5.4128e29 with relative change 1.21e-4. Degree 36 changes by about 5%, and degree 40 and higher are not stabilized by this comparison. All degrees are retained in the raw files, including those unstable values; the latter are not evidence of an infinite obstruction.

Repeating N36 at 640 digits yields agreement in all 79 degrees l=2..80 at the 45-decimal scientific output precision in rhs, v, both complex traces, both trace magnitudes, determinant and condition number. This makes an ordinary floating-point noise explanation of the finite computations implausible, but it does not remove the finite-cutoff modeling error or prove a whole-system lower bound. The stable large coefficients are substantive diagnostics for the candidate first-order sequence, not a proof of nonsmoothness. Other first-order choices or azimuthal components have not been excluded.

No mathematical source beyond the two explicitly bound local native files was consulted for this task. No all_mode files were read, no package was installed, and no solver/verifier session was launched. Fresh verification of these scoped exact implications is still required.


# Complete accompanying file: certify_linear.py

```python
"""Exact-integer interval certificate for the finite block in the all-mode proof.

Endpoints are integers divided by Q=10**110. Arithmetic uses integer floor/ceil;
there is no binary or Decimal floating-point arithmetic in this certificate.
The infinite tail is bounded by explicit rational inequalities also checked here.
"""
from pathlib import Path
from math import factorial
from fractions import Fraction
import json
import sys

Q=10**110
def ceildiv(a,b): return -((-a)//b)

class I:
    def __init__(self,a=0,b=None,raw=False):
        if isinstance(a,I): self.lo,self.hi=a.lo,a.hi; return
        if raw: self.lo,self.hi=int(a),int(b); return
        f=Fraction(a); self.lo=(f.numerator*Q)//f.denominator; self.hi=ceildiv(f.numerator*Q,f.denominator)
    def __add__(self,v):
        v=I(v); return I(self.lo+v.lo,self.hi+v.hi,True)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo,True)
    def __sub__(self,v): return self+-I(v)
    def __rsub__(self,v): return I(v)+-self
    def __mul__(self,v):
        v=I(v); t=[a*b for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        return I(min(t)//Q,ceildiv(max(t),Q),True)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=I(v)
        if v.lo<=0<=v.hi: raise ArithmeticError('Interval divisor contains zero')
        if v.hi<0: return (-self)/(-v)
        lows=[(a*Q)//b for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        highs=[ceildiv(a*Q,b) for a in (self.lo,self.hi) for b in (v.lo,v.hi)]
        return I(min(lows),max(highs),True)
    def __rtruediv__(self,v): return I(v)/self
    def __pow__(self,n):
        if n<0: return I(1)/(self**(-n))
        ans=I(1); b=self
        while n:
            if n&1: ans=ans*b
            b=b*b; n//=2
        return ans
    def mag(self): return I(max(abs(self.lo),abs(self.hi)),max(abs(self.lo),abs(self.hi)),True)
    def out(self): return [str(self.lo),str(self.hi)]

class Z:
    def __init__(self,r=0,i=0):
        if isinstance(r,Z): self.r,self.i=r.r,r.i
        else: self.r,self.i=I(r),I(i)
    def __add__(self,v):
        v=Z(v); return Z(self.r+v.r,self.i+v.i)
    __radd__=__add__
    def __neg__(self): return Z(-self.r,-self.i)
    def __sub__(self,v): return self+-Z(v)
    def __rsub__(self,v): return Z(v)+-self
    def __mul__(self,v):
        v=Z(v); return Z(self.r*v.r-self.i*v.i,self.r*v.i+self.i*v.r)
    __rmul__=__mul__
    def conj(self): return Z(self.r,-self.i)
    def __truediv__(self,v):
        v=Z(v); d=v.r*v.r+v.i*v.i
        # Component squaring by interval multiplication can overestimate at zero,
        # but this is a valid enclosure. Require strictly positive lower bound.
        if d.lo<=0: raise ArithmeticError('Complex denominator not certified nonzero')
        n=self*v.conj(); return Z(n.r/d,n.i/d)
    def norm1(self): return self.r.mag()+self.i.mag()
    def out(self): return [self.r.out(),self.i.out()]

def widen(x,bound):
    return x+I(-bound.hi,bound.hi,True)

def sincos(x):
    ss=st=x; cc=ct=I(1)
    for n in range(1,181):
        st=st*(-x*x)/I((2*n)*(2*n+1))
        ct=ct*(-x*x)/I((2*n-1)*(2*n))
        ss=ss+st; cc=cc+ct
    # For |x|<=8 the unretained absolute terms have ratio <1/2.
    assert x.mag().hi<=8*Q
    sr=I(2)*st.mag()*I(64)/I(362*363)
    cr=I(2)*ct.mag()*I(64)/I(361*362)
    return widen(ss,sr),widen(cc,cr)

def root_interval(prefix):
    lo=Fraction(prefix); step=Fraction(1,10**len(prefix.split('.')[1])); hi=lo+step
    fl=[]
    for x in (lo,hi):
        s,c=sincos(I(x)); fl.append(s-I(x)*c)
    assert fl[0].hi<0<fl[1].lo or fl[1].hi<0<fl[0].lo
    return I(I(lo).lo,I(hi).hi,True),[v.out() for v in fl]

def bessel(x,nmax):
    s,c=sincos(x)
    yy=[-c/x,-c/(x*x)-s/x]
    for l in range(1,nmax): yy.append(I(2*l+1)*yy[-1]/x-yy[-2])
    jj=[]; lead=I(1)
    for l in range(nmax+1):
        if l: lead=lead*x/I(2*l+1)
        term=total=lead
        for m in range(1,181):
            term=term*(-x*x)/I(2*m*(2*l+2*m+1)); total=total+term
        rem=I(2)*term.mag()*I(64)/I(362*(2*l+363))
        jj.append(widen(total,rem))
    jj[1]=I(0)  # Exactly the defining equation of each isolated root.
    return jj,yy,[Z(j,y) for j,y in zip(jj,yy)]

def doublefact(n):
    p=1
    for j in range(n,0,-2): p*=j
    return p

def main():
    a,sa=root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
    b,sb=root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
    assert a.lo>4*Q and a.hi<Fraction(9,2)*Q and b.lo>Fraction(77,10)*Q and b.hi<8*Q
    ja,ya,ha=bessel(a,133); jb,yb,hb=bessel(b,133)
    q=[hb[j]/ha[j] for j in range(134)]
    delta=[Z(0,I(2)*(yb[j]*ja[j]-jb[j]*ya[j])/(ja[j]*ja[j]+ya[j]*ya[j])) for j in range(134)]
    kap=[I(Fraction(j*(j-1),2*(2*j+1))) for j in range(134)]
    ds=[q[j+2].conj()-q[j].conj() for j in range(132)]
    p=[delta[j]*kap[j]/ds[j] for j in range(132)]
    t=[-delta[j+2]*(kap[j+2]+I(1))/ds[j] for j in range(132)]
    # Heads 2..129; two parity tridiagonal blocks. Verified interval LU.
    certificates=[]; inv_bound=I(0)
    for parity in (0,1):
        ns=list(range(2+parity,130,2)); piv=[]; mult=[]; upper=[]
        for i,n in enumerate(ns):
            diag=Z(1)-t[n-2]+p[n]
            u=t[n] if i+1<len(ns) else Z(0)
            m=(-p[n-2])/piv[-1] if i else Z(0)
            pv=diag-m*upper[-1] if i else diag
            # Actually execute reciprocal test for every pivot, including last.
            _=Z(1)/pv
            piv.append(pv);mult.append(m);upper.append(u)
        ybound=[]
        for i,m in enumerate(mult): ybound.append(I(1)+(m.norm1()*ybound[-1] if i else I(0)))
        xbound=[I(0) for _ in ns]
        for i in range(len(ns)-1,-1,-1):
            nxt=upper[i].norm1()*xbound[i+1] if i+1<len(ns) else I(0)
            xbound[i]=(Z(1)/piv[i]).norm1()*(ybound[i]+nxt)
        top=max(v.hi for v in xbound)
        inv_bound=I(max(inv_bound.hi,top),max(inv_bound.hi,top),True)
        certificates.append({'parity':parity,'degrees':ns,'pivots':[v.out() for v in piv],'multipliers':[v.out() for v in mult],'inverse_row_bound_numerators':[str(v.hi) for v in xbound]})
    assert inv_bound.hi<10**6*Q
    # Infinite-tail proof uses E_j, not numerically sampled degrees.
    E128=Fraction(2*8**257,doublefact(255)*doublefact(257))
    tail_bound=10**5*E128  # Includes conversion from complex modulus to l1 norm.
    assert tail_bound<Fraction(1,10**100)
    # |q_(j+2)/q_j| < 3/4 for all j>=128 via analytic proof.
    assert Fraction(64,130)+Fraction(81,512)<Fraction(2,3)
    assert Fraction(18,25)<Fraction(3,4)
    # E_(j+1)/E_j decreases and is <1/1000 starting at j=128.
    assert Fraction(64,257*259)<Fraction(1,1000)
    # The two finite-to-infinite couplings are also covered analytically.
    assert 4*134*E128<Fraction(1,10**100)
    report={'certificate_kind':'EXACT_INTEGER_INTERVAL_FINITE_BLOCK_PLUS_RATIONAL_TAIL',
            'arithmetic_scale':str(Q),'endpoint_interpretation':'each stored endpoint integer is divided by arithmetic_scale',
            'python':sys.version,'root_intervals':[a.out(),b.out()],'root_endpoint_function_intervals':[sa,sb],
            'all_d_0_through_131_certified_nonzero':True,'finite_head_degrees':[2,129],
            'finite_inverse_norm_bound':'1000000 (complex l1 coefficient norm)',
            'computed_inverse_bound_numerator':str(inv_bound.hi),
            'tail_operator_bound':'1e-100','neumann_product_bound':'1e-94',
            'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
            'blocks':certificates,
            'scope':'Certificate of numerical inequalities in the author all-degree linear proof. No nonlinear pair, no original alternative, no external verifier acceptance.'}
    dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_all_mode/linear_certificate.json'
    dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))

if __name__=='__main__': main()

```


# Complete accompanying file: linear_certificate.json

```text
{
  "certificate_kind": "EXACT_INTEGER_INTERVAL_FINITE_BLOCK_PLUS_RATIONAL_TAIL",
  "arithmetic_scale": "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
  "endpoint_interpretation": "each stored endpoint integer is divided by arithmetic_scale",
  "python": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
  "root_intervals": [
    [
      "449340945790906417530788092728032208221558387229004080289582396192695030000000000000000000000000000000000000000",
      "449340945790906417530788092728032208221558387229004080289582396192695040000000000000000000000000000000000000000"
    ],
    [
      "772525183693770716419506893306298662637815930461079118664932821672964500000000000000000000000000000000000000000",
      "772525183693770716419506893306298662637815930461079118664932821672964510000000000000000000000000000000000000000"
    ]
  ],
  "root_endpoint_function_intervals": [
    [
      [
        "6402443449220833959996122159981419537112",
        "6402443449220833959996122159981419538163"
      ],
      [
        "-37458608756183952991486904875424038251328",
        "-37458608756183952991486904875424038250298"
      ]
    ],
    [
      [
        "-1289163635082723307363767905641444430450",
        "-1289163635082723307363767905641444428045"
      ],
      [
        "75324148504585532144072906534568343844948",
        "75324148504585532144072906534568343847394"
      ]
    ]
  ],
  "all_d_0_through_131_certified_nonzero": true,
  "finite_head_degrees": [
    2,
    129
  ],
  "finite_inverse_norm_bound": "1000000 (complex l1 coefficient norm)",
  "computed_inverse_bound_numerator": "1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622",
  "tail_operator_bound": "1e-100",
  "neumann_product_bound": "1e-94",
  "tail_exact_rational": [
    "794889263257962974796277498092801308291525640763748664903194643469338087775424965801409745320266996710649718116931109481559848982586784968419475084821084743272680947722675151641735826243378403750534655587182832000457137589153821622272",
    "3514585452841575965578719126610068618549265292574966641316004750110362768790613952744233512424024411717780616544156370509443814653452620333154914294028579501772865073101919559631976574152351323891282805435585522750476786279280066769180463127102042557822810216394057312743326360623977853818927585731874666848771980514850198899030789292632074371876000672207271562226517797609586622870859236610405943871027280343853435663168945545887297108218525823709971724715127017364679762323476097662933170795440673828125"
  ],
  "blocks": [
    {
      "parity": 0,
      "degrees": [
        2,
        4,
        6,
        8,
        10,
        12,
        14,
        16,
        18,
        20,
        22,
        24,
        26,
        28,
        30,
        32,
        34,
        36,
        38,
        40,
        42,
        44,
        46,
        48,
        50,
        52,
        54,
        56,
        58,
        60,
        62,
        64,
        66,
        68,
        70,
        72,
        74,
        76,
        78,
        80,
        82,
        84,
        86,
        88,
        90,
        92,
        94,
        96,
        98,
        100,
        102,
        104,
        106,
        108,
        110,
        112,
        114,
        116,
        118,
        120,
        122,
        124,
        126,
        128
      ],
      "pivots": [
        [
          [
            "-57667185478986515966572213730224928506090996161186453379729207723785351485227214902980840512556573473539512239",
            "-57667185478986515966572213730224928506090996161186453379729207723036432223882503147964733423786635903713473603"
          ],
          [
            "44432570744766753350222207148059299907597920940676089573024033088128151396944119111238904428497024025733617372",
            "44432570744766753350222207148059299907597920940676089573024033088441412059627264893595578480742615939598081592"
          ]
        ],
        [
          [
            "-42780094363947218406514750838194306063916132758164679310426639761140349738311745966684242727948504470000949986",
            "-42780094363947218406514750838194306063916132758164679310426639758439899240536622370899270413064115476554959897"
          ],
          [
            "299587224391236763987691887360950728701198808503070053774821152614415063938898014769451113005272395151066013263",
            "299587224391236763987691887360950728701198808503070053774821152617444899544343049544711895311676372521354376169"
          ]
        ],
        [
          [
            "347996039099525087389856472078610647008130956498410118469297943770338071862597682851503521738623202711310752371",
            "347996039099525087389856472078610647008130956498410118469297943774186650055461230816304594428112152359435351010"
          ],
          [
            "78267435710873942692439164971029380988254419186345475094041931534294061115182337015103486470698852268720150448",
            "78267435710873942692439164971029380988254419186345475094041931539039668545565500064291835681255847060647927099"
          ]
        ],
        [
          [
            "151178095046626091836059816438856702785590578077308415654178226146578623102061280902997568087538863954062835521",
            "151178095046626091836059816438856702785590578077308415654178226148339697899067853126712696254972068007949869102"
          ],
          [
            "-95004866699208167170441284863409104228300468797246223045152881929192831691001249716975620992635529141078064590",
            "-95004866699208167170441284863409104228300468797246223045152881925809090539847979489047072920126035538588662068"
          ]
        ],
        [
          [
            "102019708499789383476352661887123173056010036560994856236953924936665319965194004042348439357274709963188369330",
            "102019708499789383476352661887123173056010036560994856236953924936874008905500741016312187322617757998374890878"
          ],
          [
            "-13047989932798844259429686924720520899469743227915842058272241885206898919649803331209618400229462668826818713",
            "-13047989932798844259429686924720520899469743227915842058272241884223865102903935943273025276626031220964146917"
          ]
        ],
        [
          [
            "100017205736078892940355689119139316280929689460653272513271725379552062027613578574188687792678986842723553445",
            "100017205736078892940355689119139316280929689460653272513271725379554032469278249008030683321896039653503679505"
          ],
          [
            "-481787242823740078917016228135775025669813912226950798142926791363483810366000361994798241369594199896173014",
            "-481787242823740078917016228135775025669813912226950798142926791314014389193615619891544792115328729968140747"
          ]
        ],
        [
          [
            "100000007089323387712778735610165594731465129472887068560954179024538259604282084844996637179766152094856780280",
            "100000007089323387712778735610165594731465129472887068560954179024538261054216976548644786852978887691417368674"
          ],
          [
            "-6062461323905372182829411140897559306582278366855913695488169340639063650505107364555761786206380978942488",
            "-6062461323905372182829411140897559306582278366855913695488169339692660634146596260171618458297519187803246"
          ]
        ],
        [
          [
            "100000000000522827584812798843043246510566330582569131565853141762041292865285548919660468447619749335576666416",
            "100000000000522827584812798843043246510566330582569131565853141762041292865448327898263978183437531010696003963"
          ],
          [
            "-36912509904919663956540481355832440219633737663194387339117524739121551286402342554615088791093399307678",
            "-36912509904919663956540481355832440219633737663194387339117524731246111907619778429563167583555505783869"
          ]
        ],
        [
          [
            "100000000000000010572253668962743782676525359460577581634817665497651484656028629621790472268273265240987253059",
            "100000000000000010572253668962743782676525359460577581634817665497651484656028634078407198366952828248777097886"
          ],
          [
            "-125316188171685617857837297917177750408617729352849284498648856177449907549597138306809912614899637619",
            "-125316188171685617857837297917177750408617729352849284498648856143564135332034221927557673093453695309"
          ]
        ],
        [
          [
            "100000000000000000000072773728108834266469974688541912930863804315839072044941293597621927947821378438574596878",
            "100000000000000000000072773728108834266469974688541912930863804315839072044941293597660581232344064940991705818"
          ],
          [
            "-258438869651400757313074681045900994345140652944673214822974963944327439831835722560194878352420158",
            "-258438869651400757313074681045900994345140652944673214822974963860137482072380338045303666737632741"
          ]
        ],
        [
          [
            "100000000000000000000000000197084648890296092783524718772030705033120853249777204884649912044863845279227088952",
            "100000000000000000000000000197084648890296092783524718772030705033120853249777204884649912170531668562255242727"
          ],
          [
            "-344164090461149721161652895611453767909400061281473372082372716846311133711982642377841768211552",
            "-344164090461149721161652895611453767909400061281473372082372716716001408681798433545720855108459"
          ]
        ],
        [
          [
            "100000000000000000000000000000000233684363723449027587775158072288973004688334603176907465007639239445772404995",
            "100000000000000000000000000000000233684363723449027587775158072288973004688334603176907465007639412905063850657"
          ],
          [
            "-310084290676882175268746808480708396454342907623613456095593714401204014819464442833982476056",
            "-310084290676882175268746808480708396454342907623613456095593714268298235977451350716167307679"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000131834344267551085949436228255452540867173526729553775431216041037502785",
            "100000000000000000000000000000000000000131834344267551085949436228255452540867173526729553775431221743527360223"
          ],
          [
            "-196150387716238827378166726056426360813246112423052302598892960525924493878318354244961459",
            "-196150387716238827378166726056426360813246112423052302598892960432635470929967945800637623"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000037839285058763339473894501174036125194470014038875373053122397778",
            "100000000000000000000000000000000000000000000037839285058763339473894501174036125194470014038875426177782980815"
          ],
          [
            "-89793526169650112790905998581656338618402131257851894238359019040933895399927680233975",
            "-89793526169650112790905998581656338618402131257851894238359018994275158203917876254404"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000005839827587001436101458399987807501183416515188576235488720",
            "100000000000000000000000000000000000000000000000000005839827587001436101458399987807501183416515678875015993302"
          ],
          [
            "-30509157218479772667139702529553591490963561912468602086835158250314118892183459660",
            "-30509157218479772667139702529553591490963561912468602086835158233204410764456567092"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000507726819247710914672714356756197206011632054287626",
            "100000000000000000000000000000000000000000000000000000000000507726819247710914672714356756197210503118844023110"
          ],
          [
            "-7860912673689372032288171442833133958280357851156475508170267824746808439936226",
            "-7860912673689372032288171442833133958280357851156475508170267812627824731564550"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000025878021322575745865164906058037206486235583",
            "100000000000000000000000000000000000000000000000000000000000000000025878021322575745865164906098935608733262089"
          ],
          [
            "-1564608895049464465316622671129268292335023589811264932887311804148233815860",
            "-1564608895049464465316622671129268292335023589811264932887270905084295048423"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000800353695849302383229702172827832067",
            "100000000000000000000000000000000000000000000000000000000000000000000000000800353695849302383600281049432005948"
          ],
          [
            "-244469654258603836998552813905919034663719810514573364091461688569435904",
            "-244469654258603836998552813905919034663719810514573363720882811856390611"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000015480758295186680984442435403",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000015480758298530761583109474922"
          ],
          [
            "-30414703472871552065982146393622505842525335972788469636587031267681",
            "-30414703472871552065982146393622505842525335972785125555988364213979"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000191369607615844622922",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000221442823445186145646"
          ],
          [
            "-3050974709241272035796807973122313618486871928614634454357152712",
            "-3050974709241272035796807973122313618486871898541418625015629986"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001493965818374",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000269660380918640334512"
          ],
          [
            "-249554163618182391512554568144320973583027681205760280896485",
            "-249554163618182391512554568144320973582758020826335606380346"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008220",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000002411968295617027755490"
          ],
          [
            "-16812988958969623905978608719004296455701392957318199186",
            "-16812988958969623905978608719004294043733097340290451916"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000021527444212908087958068"
          ],
          [
            "-941546207757155843867917457194912662767323879310250",
            "-941546207757155843867917457173385218554415791352180"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000191779726776020260704014"
          ],
          [
            "-44193270460292581996790713570990665734879578466",
            "-44193270460292581996790521791263889714618874451"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001705707043625828318634401"
          ],
          [
            "-1751765930312001783344510792656345198828213",
            "-1751765930312001781638803749030516880193811"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000015148978936494823372082926"
          ],
          [
            "-59049369342608690689909393630238961114",
            "-59049369342593541710972898806866878187"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000134372931207935029386893460"
          ],
          [
            "-1703518968379035979681843744970452",
            "-1703518834006104771746814358076990"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000001190559913611333285757785719"
          ],
          [
            "-43324503381028476193345284059",
            "-42133943467417142907587498337"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000010537908423331651306137225705"
          ],
          [
            "-10537908423331651306137225704",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000093189424771284753711636071055"
          ],
          [
            "-93189424771284753711636071055",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999260290441937304961464974710140",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000823430877086597752359288084220"
          ],
          [
            "-823430877086597752359288084220",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999992729401958312114361600115499571",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000007270598041687885638399884500429"
          ],
          [
            "-7270598041687885638399884500429",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999935845745714476460320301451545177",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000064154254285523539679698548454823"
          ],
          [
            "-64154254285523539679698548454823",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999434256781366983447132026337062042",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000565743218633016552867973662937958"
          ],
          [
            "-565743218633016552867973662937958",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999995013739628065949969379802261554420",
            "100000000000000000000000000000000000000000000000000000000000000000000000000004986260371934050030620197738445580"
          ],
          [
            "-4986260371934050030620197738445580",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999956074903495815402369222197109368983",
            "100000000000000000000000000000000000000000000000000000000000000000000000000043925096504184597630777802890631017"
          ],
          [
            "-43925096504184597630777802890631017",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999613231706970289383223974504363915310",
            "100000000000000000000000000000000000000000000000000000000000000000000000000386768293029710616776025495636084690"
          ],
          [
            "-386768293029710616776025495636084690",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999996595874293027617150995750649282362411",
            "100000000000000000000000000000000000000000000000000000000000000000000000003404125706972382849004249350717637589"
          ],
          [
            "-3404125706972382849004249350717637589",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999970050373790419027236985780144463368783",
            "100000000000000000000000000000000000000000000000000000000000000000000000029949626209580972763014219855536631217"
          ],
          [
            "-29949626209580972763014219855536631217",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999736596628907378341902217171641926836655",
            "100000000000000000000000000000000000000000000000000000000000000000000000263403371092621658097782828358073163345"
          ],
          [
            "-263403371092621658097782828358073163345",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999997684167924103224595988803399572604874951",
            "100000000000000000000000000000000000000000000000000000000000000000000002315832075896775404011196600427395125049"
          ],
          [
            "-2315832075896775404011196600427395125049",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999979645559076592891546876421238239403749306",
            "100000000000000000000000000000000000000000000000000000000000000000000020354440923407108453123578761760596250694"
          ],
          [
            "-20354440923407108453123578761760596250694",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999821150708760159552776173026893265430909823",
            "100000000000000000000000000000000000000000000000000000000000000000000178849291239840447223826973106734569090177"
          ],
          [
            "-178849291239840447223826973106734569090177",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999998428914337639181105488986679415055276580716",
            "100000000000000000000000000000000000000000000000000000000000000000001571085662360818894511013320584944723419284"
          ],
          [
            "-1571085662360818894511013320584944723419284",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999986202354616393321759888152660529155526902080",
            "100000000000000000000000000000000000000000000000000000000000000000013797645383606678240111847339470844473097920"
          ],
          [
            "-13797645383606678240111847339470844473097920",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999878853816211828129315277619208419659036702212",
            "100000000000000000000000000000000000000000000000000000000000000000121146183788171870684722380791580340963297788"
          ],
          [
            "-121146183788171870684722380791580340963297788",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999998936541144739585963346611063076600640964907237",
            "100000000000000000000000000000000000000000000000000000000000000001063458855260414036653388936923399359035092763"
          ],
          [
            "-1063458855260414036653388936923399359035092763",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999990666515053026004613629014459172210555200669592",
            "100000000000000000000000000000000000000000000000000000000000000009333484946973995386370985540827789444799330408"
          ],
          [
            "-9333484946973995386370985540827789444799330408",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999918099859380051135989317888233650951845885465823",
            "100000000000000000000000000000000000000000000000000000000000000081900140619948864010682111766349048154114534177"
          ],
          [
            "-81900140619948864010682111766349048154114534177",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999281464578665366578973851808603630936831664511667",
            "100000000000000000000000000000000000000000000000000000000000000718535421334633421026148191396369063168335488333"
          ],
          [
            "-718535421334633421026148191396369063168335488333",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999993697119486051303346347685641571032493787639673178",
            "100000000000000000000000000000000000000000000000000000000000006302880513948696653652314358428967506212360326822"
          ],
          [
            "-6302880513948696653652314358428967506212360326822",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999944720819349181830423845920038103070348953127528049",
            "100000000000000000000000000000000000000000000000000000000000055279180650818169576154079961896929651046872471951"
          ],
          [
            "-55279180650818169576154079961896929651046872471951",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999515247902609705921885709530476104069983830083830361",
            "100000000000000000000000000000000000000000000000000000000000484752097390294078114290469523895930016169916169639"
          ],
          [
            "-484752097390294078114290469523895930016169916169639",
            "484752097390294078114290469523895930016169916169639"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999995749725104933976025579684659182238149350349909829221",
            "100000000000000000000000000000000000000000000000000000000004250274895066023974420315340817761850649650090170779"
          ],
          [
            "-4250274895066023974420315340817761850649650090170779",
            "4250274895066023974420315340817761850649650090170779"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999962738790927564354471082038207294575032433090181128194",
            "100000000000000000000000000000000000000000000000000000000037261209072435645528917961792705424967566909818871806"
          ],
          [
            "-37261209072435645528917961792705424967566909818871806",
            "37261209072435645528917961792705424967566909818871806"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999673380133182593549196698812524094348582264978734967002",
            "100000000000000000000000000000000000000000000000000000000326619866817406450803301187475905651417735021265032998"
          ],
          [
            "-326619866817406450803301187475905651417735021265032998",
            "326619866817406450803301187475905651417735021265032998"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999997137293064827052318673389160291061961669023603454529895",
            "100000000000000000000000000000000000000000000000000000002862706935172947681326610839708938038330976396545470105"
          ],
          [
            "-2862706935172947681326610839708938038330976396545470105",
            "2862706935172947681326610839708938038330976396545470105"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999974912203148277500108207494469849294542506280575308906512",
            "100000000000000000000000000000000000000000000000000000025087796851722499891792505530150705457493719424691093488"
          ],
          [
            "-25087796851722499891792505530150705457493719424691093488",
            "25087796851722499891792505530150705457493719424691093488"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999780162378545222645772259035334312230983425182064542108011",
            "100000000000000000000000000000000000000000000000000000219837621454777354227740964665687769016574817935457891989"
          ],
          [
            "-219837621454777354227740964665687769016574817935457891989",
            "219837621454777354227740964665687769016574817935457891989"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999998073816259036090185445704672088721992946269869848486375063",
            "100000000000000000000000000000000000000000000000000001926183740963909814554295327911278007053730130151513624937"
          ],
          [
            "-1926183740963909814554295327911278007053730130151513624937",
            "1926183740963909814554295327911278007053730130151513624937"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999983124688349764401832539118302071729200266104897389525936401",
            "100000000000000000000000000000000000000000000000000016875311650235598167460881697928270799733895102610474063599"
          ],
          [
            "-16875311650235598167460881697928270799733895102610474063599",
            "16875311650235598167460881697928270799733895102610474063599"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999852168722272259771993458047603443598625539906481296169125440",
            "100000000000000000000000000000000000000000000000000147831277727740228006541952396556401374460093518703830874560"
          ],
          [
            "-147831277727740228006541952396556401374460093518703830874560",
            "147831277727740228006541952396556401374460093518703830874560"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999998705079184650217098765925168910151037015391896938172288678554",
            "100000000000000000000000000000000000000000000000001294920815349782901234074831089848962984608103061827711321446"
          ],
          [
            "-1294920815349782901234074831089848962984608103061827711321446",
            "1294920815349782901234074831089848962984608103061827711321446"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999988658141137561564630146724902538813917526380114050910450206702",
            "100000000000000000000000000000000000000000000000011341858862438435369853275097461186082473619885949089549793298"
          ],
          [
            "-11341858862438435369853275097461186082473619885949089549793298",
            "11341858862438435369853275097461186082473619885949089549793298"
          ]
        ]
      ],
      "multipliers": [
        [
          [
            "0",
            "0"
          ],
          [
            "0",
            "0"
          ]
        ],
        [
          [
            "-15305686611221181537310697730133036752151627512674637598111567311905177305023982360403240259840048882835443729",
            "-15305686611221181537310697730133036752151627512674637598111567311363603250197734347076053507960737945195315755"
          ],
          [
            "2618601693474603671987540840850263712356269897437987127275688624708257092272016296759827245541013729845930246",
            "2618601693474603671987540840850263712356269897437987127275688624982430106970386929475842209177170508826248901"
          ]
        ],
        [
          [
            "-32444541718998595233502341475281077986722962619252601387235357487689452492890462240734094519497294835992272619",
            "-32444541718998595233502341475281077986722962619252601387235357486350420940176612159770793196831865208627339884"
          ],
          [
            "20385067313607786783646329344101957126573081432769254036493437619804480999486994983004093431905528389448548499",
            "20385067313607786783646329344101957126573081432769254036493437620795045690672086557376840852992684246058582514"
          ]
        ],
        [
          [
            "-59226611591796575490537392588447478202016814032003817060380373979922547616801494782938187933483342386715546276",
            "-59226611591796575490537392588447478202016814032003817060380373977229022063660394044230208933222449467863913849"
          ],
          [
            "30925986316645301109013870440624028206541432073439058081861257044640163921351562860355167126579560185536731157",
            "30925986316645301109013870440624028206541432073439058081861257046724672935649422381046636105413218651713078806"
          ]
        ],
        [
          [
            "-46725370622036438322468863986070631121699938829720535938443404319696366828291561221871710560241188781898004452",
            "-46725370622036438322468863986070631121699938829720535938443404315789162426829372646486021470053767702139813996"
          ],
          [
            "37986880864460229444226165491861584303397066498931940479814091169967689455475202908178672091565340826896793518",
            "37986880864460229444226165491861584303397066498931940479814091173518310376650880718351003099349090744654043285"
          ]
        ],
        [
          [
            "-1771941968028837501943139414520320483777831092697151204934989618034124293836691231894279078881764732766343222",
            "-1771941968028837501943139414520320483777831092697151204934989617809891106741282580320856338317166584160343384"
          ],
          [
            "11366219980338350811650222863375516937960999165234826151166954392920870724310822973424045768818557156652263005",
            "11366219980338350811650222863375516937960999165234826151166954393720436933923667716705100150259017974908106753"
          ]
        ],
        [
          [
            "-2001540925517717249693256225253370692107354802080627605253156679908481609229577488496439763687553537607029",
            "-2001540925517717249693256225253370692107354802080627605253156679508772193483424382878111635402388611229004"
          ],
          [
            "363654333250625179547908343994046234016940160117189685536675159812265928214803339512357558571269557185057864",
            "363654333250625179547908343994046234016940160117189685536675159853916111672503651569454120335035402481761484"
          ]
        ],
        [
          [
            "-299787067480495013758208341881795478762193400425167002703827646130399649623407928427943488125241450149",
            "-299787067480495013758208341881795478762193400425167002703827646038843431411150446139047729374390851636"
          ],
          [
            "4429975318620891755175337079821536858081518368755846099474496554050053137676990843582342812295760446350177",
            "4429975318620891755175337079821536858081518368755846099474496554809460458171453511681479396412433649992369"
          ]
        ],
        [
          [
            "-10856877799760348563696992481772358846626282144092634020403246913304062095811535523214992861785468",
            "-10856877799760348563696992481772358846626282144092634020403246908782634492562293364549226607389657"
          ],
          [
            "26749519263794002403793265671167631136080424464684622243557269118374465015352577558466395409982815342309",
            "26749519263794002403793265671167631136080424464684622243557269124507126565880106224370549803363412637698"
          ]
        ],
        [
          [
            "-123454819536947618681658143193836606385581987893015131348481251246860408682038679922620519522",
            "-123454819536947618681658143193836606385581987893015131348481251181770916589156925791543319543"
          ],
          [
            "90599300983651079774356760460978058746736836415607378159253553785689983245768658728343224650717853193",
            "90599300983651079774356760460978058746736836415607378159253553811614779951841519258302495856514828905"
          ]
        ],
        [
          [
            "-520432426155768646262333915252586476122796274768521698404123435074619052618796503553744",
            "-520432426155768646262333915252586476122796274768521698404123434744149162806619512321628"
          ],
          [
            "186811403304222149246488190882773861400339039237709398790612970621722247865324471301500262200286339",
            "186811403304222149246488190882773861400339039237709398790612970685413184740571108129343219949240995"
          ]
        ],
        [
          [
            "-917204499568901444500780705160182195080872429815641006569594500588518681714609223",
            "-917204499568901444500780705160182195080872429815641006569594499911455523851225578"
          ],
          [
            "248964697796823031974974212644495286560458442831391082672538275968313105816477260782275750219487",
            "248964697796823031974974212644495286560458442831391082672538276066162429101190430770222109829538"
          ]
        ],
        [
          [
            "-741105233049197167927906036601124387212531663145626091918693716324832659957",
            "-741105233049197167927906036601124387212531663145626091918693715157817175701"
          ],
          [
            "224567191865780506052532579524926394986306171288578817351913986448065224598962547380846038995",
            "224567191865780506052532579524926394986306171288578817351913986547358006146659215295634370543"
          ]
        ],
        [
          [
            "-295491766302173085369698781175846008358009104234519904225685665702554",
            "-295491766302173085369698781175846008358009104234519904220530777614941"
          ],
          [
            "142236675528897129188535548905272878042816255763904046232999030244514221668238046784224314",
            "142236675528897129188535548905272878042816255763904046232999030313963739139572170042990516"
          ]
        ],
        [
          [
            "-61748144859804737257150572101283287701534602199541467881890198",
            "-61748144859804737257150572101283287701534602199493498109120528"
          ],
          [
            "65197942786806417063281785715472775531963452084724251554377634086559622369662344454879",
            "65197942786806417063281785715472775531963452084724251554377634121208551792020580835955"
          ]
        ],
        [
          [
            "-7112004372669797068714242280821395770134062222248459752",
            "-7112004372669797068714242280821395770133619893240724836"
          ],
          [
            "22180501627492357244223349686333073128124414038567806037809591212791074905109465584",
            "22180501627492357244223349686333073128124414038567806037809591225474347817188912973"
          ]
        ],
        [
          [
            "-471245422949798014019873095637443489863474467212",
            "-471245422949798014019873095637439440705692466640"
          ],
          [
            "5721905553233191762713212839849638881951486180933990516187289607156561962962563",
            "5721905553233191762713212839849638881951486180933990516187289617576707695278461"
          ]
        ],
        [
          [
            "-18638617553856710412900989618085803484193",
            "-18638617553856710412900952768841338458256"
          ],
          [
            "1140169872646662392249607998327504282498172840185333519450244970365269889558",
            "1140169872646662392249607998327504282498172840185333519450281820099198136110"
          ]
        ],
        [
          [
            "-454417910427055960563651432631931",
            "-454417910427055626834019293483984"
          ],
          [
            "178341755629898890220353906982594994500958882234318318673666884324438282",
            "178341755629898890220353906982594994500958882234318319007396516544069614"
          ]
        ],
        [
          [
            "-7025184735979013782962899",
            "-7025181725628047255071323"
          ],
          [
            "22209810092910633411857122239139894012913084940805797152927247352005",
            "22209810092910633411857122239139894012913084940808807503893775254061"
          ]
        ],
        [
          [
            "-27130901374794359081",
            "-68036511980727929"
          ],
          [
            "2229992656925284986807430200893284281146550780842402647871170510",
            "2229992656925284986807430200893284281146550807905267510684801664"
          ]
        ],
        [
          [
            "-242597514562316470970",
            "-455585980"
          ],
          [
            "182559960128959152298662407406800105533282411253145697164237",
            "182559960128959152298662407406800105533525008767707558049227"
          ]
        ],
        [
          [
            "-2169370781055166862285",
            "-1"
          ],
          [
            "12309372420969167721802470615883869947512445751612279610",
            "12309372420969167721802470615883872116883226806779141894"
          ]
        ],
        [
          [
            "-19358073431852921095789",
            "0"
          ],
          [
            "689857399859881126705651761533227114176058680251989",
            "689857399859881126705651761552585187607911601347781"
          ]
        ],
        [
          [
            "-172421653344167339608230",
            "0"
          ],
          [
            "32402530107515545727720872619534875569676125503",
            "32402530107515545727721045041188219737015733735"
          ]
        ],
        [
          [
            "-1533285390281660979026176",
            "0"
          ],
          [
            "1285239775335248520345391639459697752307747",
            "1285239775335248521878677029741358731333925"
          ]
        ],
        [
          [
            "-13615693546213162393056755",
            "0"
          ],
          [
            "43350142788103619756511086430203906737",
            "43350142788117235450057299592596963494"
          ]
        ],
        [
          [
            "-120757237661721866993836710",
            "0"
          ],
          [
            "1251332746672786425265194596864407",
            "1251332867430024086987061590701120"
          ]
        ],
        [
          [
            "-1069802675949611418763949014",
            "0"
          ],
          [
            "31024277602538731144154521297",
            "32094080278488342562918470314"
          ]
        ],
        [
          [
            "-9468105747382039887373276696",
            "2"
          ],
          [
            "-2",
            "9468105747382039887373276696"
          ]
        ],
        [
          [
            "-83721319023902713824262794363",
            "2"
          ],
          [
            "-2",
            "83721319023902713824262794363"
          ]
        ],
        [
          [
            "-739709558062695038535025289861",
            "739709558062695038535025289861"
          ],
          [
            "-2",
            "739709558062695038535025289861"
          ]
        ],
        [
          [
            "-6530888483625190599864859210572",
            "6530888483625190599864859210572"
          ],
          [
            "-2",
            "6530888483625190599864859210572"
          ]
        ],
        [
          [
            "-57623365801898349079833689244255",
            "57623365801898349079833689244255"
          ],
          [
            "-2",
            "57623365801898349079833689244255"
          ]
        ],
        [
          [
            "-508119852831118203788139973693707",
            "508119852831118203788139973693707"
          ],
          [
            "-2",
            "508119852831118203788139973693707"
          ]
        ],
        [
          [
            "-4478140519102931826832057764751877",
            "4478140519102931826832057764751877"
          ],
          [
            "-2",
            "4478140519102931826832057764751877"
          ]
        ],
        [
          [
            "-39446955985081665803945745125879144",
            "39446955985081665803945745125879144"
          ],
          [
            "-2",
            "39446955985081665803945745125879144"
          ]
        ],
        [
          [
            "-347321337044628950972079750510205550",
            "347321337044628950972079750510205550"
          ],
          [
            "-2",
            "347321337044628950972079750510205550"
          ]
        ],
        [
          [
            "-3056804369927753898032169600207432043",
            "3056804369927753898032169600207432043"
          ],
          [
            "-2",
            "3056804369927753898032169600207432043"
          ]
        ],
        [
          [
            "-26892821839653218864982050255329199178",
            "26892821839653218864982050255329199178"
          ],
          [
            "-2",
            "26892821839653218864982050255329199178"
          ]
        ],
        [
          [
            "-236510549252968439232800778102743964171",
            "236510549252968439232800778102743964171"
          ],
          [
            "-2",
            "236510549252968439232800778102743964171"
          ]
        ],
        [
          [
            "-2079321526643806964778395822324651160882",
            "2079321526643806964778395822324651160882"
          ],
          [
            "-2",
            "2079321526643806964778395822324651160882"
          ]
        ],
        [
          [
            "-18275119396763301488345182939435945089816",
            "18275119396763301488345182939435945089816"
          ],
          [
            "-2",
            "18275119396763301488345182939435945089816"
          ]
        ],
        [
          [
            "-160574171843077145735481790167298624000365",
            "160574171843077145735481790167298624000365"
          ],
          [
            "-2",
            "160574171843077145735481790167298624000365"
          ]
        ],
        [
          [
            "-1410511490517741748775531530417646099418923",
            "1410511490517741748775531530417646099418923"
          ],
          [
            "-2",
            "1410511490517741748775531530417646099418923"
          ]
        ],
        [
          [
            "-12387133893088936491336315809053198373679001",
            "12387133893088936491336315809053198373679001"
          ],
          [
            "-2",
            "12387133893088936491336315809053198373679001"
          ]
        ],
        [
          [
            "-108759049895082934193386064982527142589618791",
            "108759049895082934193386064982527142589618791"
          ],
          [
            "-2",
            "108759049895082934193386064982527142589618791"
          ]
        ],
        [
          [
            "-954699805365331102460002871940872216445473976",
            "954699805365331102460002871940872216445473976"
          ],
          [
            "-2",
            "954699805365331102460002871940872216445473976"
          ]
        ],
        [
          [
            "-8378785141608664283910982668886917228353856436",
            "8378785141608664283910982668886917228353856436"
          ],
          [
            "-2",
            "8378785141608664283910982668886917228353856436"
          ]
        ],
        [
          [
            "-73521355478340199726771129097462130925760677745",
            "73521355478340199726771129097462130925760677745"
          ],
          [
            "-2",
            "73521355478340199726771129097462130925760677745"
          ]
        ],
        [
          [
            "-645014065856293221299377062298906932242574810592",
            "645014065856293221299377062298906932242574810592"
          ],
          [
            "-2",
            "645014065856293221299377062298906932242574810592"
          ]
        ],
        [
          [
            "-5657866448092403432352937296130060573969785516234",
            "5657866448092403432352937296130060573969785516234"
          ],
          [
            "-2",
            "5657866448092403432352937296130060573969785516234"
          ]
        ],
        [
          [
            "-49621314202725766143801142665766869077077086955721",
            "49621314202725766143801142665766869077077086955721"
          ],
          [
            "-2",
            "49621314202725766143801142665766869077077086955721"
          ]
        ],
        [
          [
            "-435130783187568311970489326858129060939092829213922",
            "435130783187568311970489326858129060939092829213922"
          ],
          [
            "-435130783187568311970489326858129060939092829213922",
            "435130783187568311970489326858129060939092829213922"
          ]
        ],
        [
          [
            "-3815144111878455662449826013959632789710557260956861",
            "3815144111878455662449826013959632789710557260956861"
          ],
          [
            "-3815144111878455662449826013959632789710557260956861",
            "3815144111878455662449826013959632789710557260956861"
          ]
        ],
        [
          [
            "-33446064960557189866468135778745792177856352557914949",
            "33446064960557189866468135778745792177856352557914949"
          ],
          [
            "-33446064960557189866468135778745792177856352557914949",
            "33446064960557189866468135778745792177856352557914949"
          ]
        ],
        [
          [
            "-293173801856849260936833051697159859239878668707118053",
            "293173801856849260936833051697159859239878668707118053"
          ],
          [
            "-293173801856849260936833051697159859239878668707118053",
            "293173801856849260936833051697159859239878668707118053"
          ]
        ],
        [
          [
            "-2569533133316098420389777788011778179091097727838352056",
            "2569533133316098420389777788011778179091097727838352056"
          ],
          [
            "-2569533133316098420389777788011778179091097727838352056",
            "2569533133316098420389777788011778179091097727838352056"
          ]
        ],
        [
          [
            "-22518263718406401471402727742138927278402621696852741457",
            "22518263718406401471402727742138927278402621696852741457"
          ],
          [
            "-22518263718406401471402727742138927278402621696852741457",
            "22518263718406401471402727742138927278402621696852741457"
          ]
        ],
        [
          [
            "-197319357736370952756338236923548841738172196238605152280",
            "197319357736370952756338236923548841738172196238605152280"
          ],
          [
            "-197319357736370952756338236923548841738172196238605152280",
            "197319357736370952756338236923548841738172196238605152280"
          ]
        ],
        [
          [
            "-1728864383227538861797957090987729165315557933912908606820",
            "1728864383227538861797957090987729165315557933912908606820"
          ],
          [
            "-1728864383227538861797957090987729165315557933912908606820",
            "1728864383227538861797957090987729165315557933912908606820"
          ]
        ],
        [
          [
            "-15146447267008059305662924606940541634418337168697575754249",
            "15146447267008059305662924606940541634418337168697575754249"
          ],
          [
            "-15146447267008059305662924606940541634418337168697575754249",
            "15146447267008059305662924606940541634418337168697575754249"
          ]
        ],
        [
          [
            "-132684830460732168700879027789615859740041756350007045354779",
            "132684830460732168700879027789615859740041756350007045354779"
          ],
          [
            "-132684830460732168700879027789615859740041756350007045354779",
            "132684830460732168700879027789615859740041756350007045354779"
          ]
        ],
        [
          [
            "-1162235984889050732533195803300233103244566346711881298602872",
            "1162235984889050732533195803300233103244566346711881298602872"
          ],
          [
            "-1162235984889050732533195803300233103244566346711881298602872",
            "1162235984889050732533195803300233103244566346711881298602872"
          ]
        ]
      ],
      "inverse_row_bound_numerators": [
        "1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622",
        "126010808415969775376217978950173434205552286875083824740676750450800634004476422552833775477234810542967460547",
        "83268677635722340957702437951772721505241181091554068790027718105670950916814049403789107935683547888301235610",
        "200710183773271012183831502946211222031226237051499406795766075733521483128928458014095115537920027312416003296",
        "335943124487392455832948539960447550840057402141536832992114159092674600392238607758269272562463958033987249648",
        "141203431927313446881517358337548084931900900636229935574255804157937880321872235305958090857606042574613103078",
        "100520034054993726765914116980561477352413710388971477386073478410933253918627130350646967219784922112692778355",
        "100004489992296765808882929009449092003494118955225114297669888924419744817724734317331524499622229904620996174",
        "100000026876109127439772275119250455305204009625328530261510596363039661047628426512086757964728129051385543817",
        "100000000090857859412277196027289436261343792909788597507427481057193229280363134192951559345067948717587800622",
        "100000000000187155653081552858222655483860231355621843989744706572809929601125410064783495428535077489105795791",
        "100000000000000249274836001678113679904578677459575996838673960220555236091881313344612910914667006370161875016",
        "100000000000000000224763366849080687558050557832711738823308394079508051607068012157576410026815215206931086533",
        "100000000000000000000142326477383722370608454367424422384776980553378289520217812975573043470335105445412325959",
        "100000000000000000000000065228454083032017292221992141481186100666617474428608178218443082397331209631559855773",
        "100000000000000000000000000022188362964605069019057725393134579600813817503045954722328205618555534620213970511",
        "100000000000000000000000000000005723470228256139855883476241989293736972218586665631680110608132340517402064346",
        "100000000000000000000000000000000001140414350505814376047525205266499614099311622681718462240033124706703940772",
        "100000000000000000000000000000000000000178372171154353814088406938118366391269684169614387071373238394894805155",
        "100000000000000000000000000000000000000000022212861134614078173116158261005177064092056253209882937971127153617",
        "100000000000000000000000000000000000000000000002230242215592519707199398939637566705240559209070573042243407784",
        "100000000000000000000000000000000000000000000000000182576773369606929819843103177784805477132121915382739019240",
        "100000000000000000000000000000000000000000000000000000012310313978967665230423374802410778614236865944698235494",
        "100000000000000000000000000000000000000000000000000000000000689901593596867574264401814115549394740673469828574",
        "100000000000000000000000000000000000000000000000000000000000000032404281889145084283999256205920221776493828381",
        "100000000000000000000000000000000000000000000000000000000000000000001285298825156777261816336704819417868730234",
        "100000000000000000000000000000000000000000000000000000000000000000000000043351846318584783450992985125542534622",
        "100000000000000000000000000000000000000000000000000000000000000000000000000001251379642855908287741245215505637",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000073175911295865336368703424131",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000372757699085139014846544284232",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000004773142624471781086507202916608",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000043623588250127313830399307002582",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000384925525713141238078191290728946",
        "100000000000000000000000000000000000000000000000000000000000000000000000000003394459311798099317207841977627756",
        "100000000000000000000000000000000000000000000000000000000000000000000000000029917562231604300183721186430673488",
        "100000000000000000000000000000000000000000000000000000000000000000000000000263550579025107585784666817343786110",
        "100000000000000000000000000000000000000000000000000000000000000000000000002320609758178263700656152973816508148",
        "100000000000000000000000000000000000000000000000000000000000000000000000020424754241834297094025496104305825542",
        "100000000000000000000000000000000000000000000000000000000000000000000000179697757257485836578085319133219787310",
        "100000000000000000000000000000000000000000000000000000000000000000000001580420226555729948586696970148438980078",
        "100000000000000000000000000000000000000000000000000000000000000000000013894992455380652424067179602564370750302",
        "100000000000000000000000000000000000000000000000000000000000000000000122126645540442650718741472570563577504172",
        "100000000000000000000000000000000000000000000000000000000000000000001073095747439042683342961838640407414541070",
        "100000000000000000000000000000000000000000000000000000000000000000009426513974164913367066079923509668340515712",
        "100000000000000000000000000000000000000000000000000000000000000000082785872301640069440671084036825066838587528",
        "100000000000000000000000000000000000000000000000000000000000000000726877102729031224108334284749482045779786736",
        "100000000000000000000000000000000000000000000000000000000000000006380753131562484219920333621540396154210556586",
        "100000000000000000000000000000000000000000000000000000000000000056000909681843972318225913244966736668795982456",
        "100000000000000000000000000000000000000000000000000000000000000491400843719693184064092670598094288924687205070",
        "100000000000000000000000000000000000000000000000000000000000004311212528007800526156889148378214379010012930006",
        "100000000000000000000000000000000000000000000000000000000000037817283083692179921913886150573805037274161960940",
        "100000000000000000000000000000000000000000000000000000000000331675083904909017456924479771381577906281234831714",
        "100000000000000000000000000000000000000000000000000000000002908512584341764468685742817143375580097019497017842",
        "100000000000000000000000000000000000000000000000000000000025501649370396143846521892044906571103897900541024682",
        "100000000000000000000000000000000000000000000000000000000223567254434613873173507770756232549805401458913230844",
        "100000000000000000000000000000000000000000000000000000001959719200904438704819807124855433908506410127590197996",
        "100000000000000000000000000000000000000000000000000000017176241611037686087959665038253628229985858379272820645",
        "100000000000000000000000000000000000000000000000000000150526781110334999350755033180904232744962316548146561629",
        "100000000000000000000000000000000000000000000000000001319025728728664125366445787994126614099448907612747405305",
        "100000000000000000000000000000000000000000000000000011557102445783458887325771967467668042322380780909085846360",
        "100000000000000000000000000000000000000000000000000101251869901413589004765290187569624798403370615663158800518",
        "100000000000000000000000000000000000000000000000000886987666366441368039251714379338408246760561112247112182029",
        "100000000000000000000000000000000000000000000000007769524892098697407404448986539093777907648618372344089510409",
        "100000000000000000000000000000000000000000000000047691907419531842944479491996445210536383612237231472539139198"
      ]
    },
    {
      "parity": 1,
      "degrees": [
        3,
        5,
        7,
        9,
        11,
        13,
        15,
        17,
        19,
        21,
        23,
        25,
        27,
        29,
        31,
        33,
        35,
        37,
        39,
        41,
        43,
        45,
        47,
        49,
        51,
        53,
        55,
        57,
        59,
        61,
        63,
        65,
        67,
        69,
        71,
        73,
        75,
        77,
        79,
        81,
        83,
        85,
        87,
        89,
        91,
        93,
        95,
        97,
        99,
        101,
        103,
        105,
        107,
        109,
        111,
        113,
        115,
        117,
        119,
        121,
        123,
        125,
        127,
        129
      ],
      "pivots": [
        [
          [
            "-139868166500061591610994319190019641392683212854702683183576823689653710063761454817838469211817076256862956491",
            "-139868166500061591610994319190019641392683212854702683183576823689068850280916835728802810446865928419569399206"
          ],
          [
            "161213980353201982862437302401516931005641899431022145688454357997010317860827398120267999132500247885265549443",
            "161213980353201982862437302401516931005641899431022145688454357997504191011454088445739596334744937726377078639"
          ]
        ],
        [
          [
            "195272064259136792303699169742714913371236291913641733714680878258790528770321680726148577263047442067731227483",
            "195272064259136792303699169742714913371236291913641733714680878260357456823871952152250337890576230468198154697"
          ],
          [
            "312891903684791937460088738329077267973356648402394081294258546940869156735442609032575649321628247313276535187",
            "312891903684791937460088738329077267973356648402394081294258546943097700922377774862305651726154386115582812589"
          ]
        ],
        [
          [
            "261908327934890448179156876610901657124589280673815892837920393203684372507240388516893975865481235248574966328",
            "261908327934890448179156876610901657124589280673815892837920393206292653324442707997659833520507855001020142643"
          ],
          [
            "-96712357628002994870031377377466037492859618107749720175977368797221239454834117206094346201918526419659661146",
            "-96712357628002994870031377377466037492859618107749720175977368793841802147326164470863037797639974941773088973"
          ]
        ],
        [
          [
            "110504837765692944309348283031252607830418575649458474221561699233241013855149008687924698940386541754448460439",
            "110504837765692944309348283031252607830418575649458474221561699233942265358593680617654084198877243054117935030"
          ],
          [
            "-43173178401752587433782326944385935912510371164977509216694212191299809729195517636360283832305250899492797106",
            "-43173178401752587433782326944385935912510371164977509216694212189013734460319203634331506176006205973502451750"
          ]
        ],
        [
          [
            "100301388137438172496349321443532804222129324726095818946719912846502759259324603934760591875989816856579876616",
            "100301388137438172496349321443532804222129324726095818946719912846532913556160005597185170913776938251552053815"
          ],
          [
            "-2941314021450712580157619563927171449007412292539453016149703146962583849698932313602855141992248738966447085",
            "-2941314021450712580157619563927171449007412292539453016149703146708753082808929151004336389031423599411326427"
          ]
        ],
        [
          [
            "100000453699418182366722108666943837707905636945709396307952764289069696980325494732797621652771880332101059633",
            "100000453699418182366722108666943837707905636945709396307952764289069767191786263860465199077033123252014869561"
          ],
          [
            "-59989434492159387910564062878873024335570264348775133717473683063763349548643760144384881842143907764689712",
            "-59989434492159387910564062878873024335570264348775133717473683056070999365025329092240399253759421359586246"
          ]
        ],
        [
          [
            "100000000072890218224094976777779973745492917242087111402737025601596523197589187549891153480717979532248340810",
            "100000000072890218224094976777779973745492917242087111402737025601596523216336504727529292088435200730765937825"
          ],
          [
            "-512375563421244428085939480836090985303090653484405421867867347959613683974179942343556689917430898298700",
            "-512375563421244428085939480836090985303090653484405421867867347865014824575826021148276429865218652865213"
          ]
        ],
        [
          [
            "100000000000002720317487406789832276487108269048795157835740821178630624420400472829089999031616337710708799047",
            "100000000000002720317487406789832276487108269048795157835740821178630624420401469290842668859174463292559247475"
          ],
          [
            "-2299572990263357166285209139729049617887292856700726714502507039753536275198791333166442616837059977716",
            "-2299572990263357166285209139729049617887292856700726714502507039197004552533871132338758541436437621238"
          ]
        ],
        [
          [
            "100000000000000000031416071124283419654862398512933926119727975616499307210694015670215489846381631565767320465",
            "100000000000000000031416071124283419654862398512933926119727975616499307210694015685188494906441682387196026812"
          ],
          [
            "-6031176379285227869146987944699508088058175467752481617556061059024933055915061324380091567144375471",
            "-6031176379285227869146987944699508088058175467752481617556061057225489178538934377941616369062872604"
          ]
        ],
        [
          [
            "100000000000000000000000133585632319635899714201886572256878870880695852091328730865227885237879061371293718226",
            "100000000000000000000000133585632319635899714201886572256878870880695852091328730865227963370486817578408917595"
          ],
          [
            "-9929391174341661703869579632180121105303248546814356870196230087441156145742104114274171828533871",
            "-9929391174341661703869579632180121105303248546814356870196230083940659422732024174012993915922816"
          ]
        ],
        [
          [
            "100000000000000000000000000000236606500186225778917325638055180418758668165738581867829681339439469821710895730",
            "100000000000000000000000000000236606500186225778917325638055180418758668165738581867829681339602547126980864967"
          ],
          [
            "-10820530099626257106197193849474414322923306733148684802008406835085316628775380740340014017277",
            "-10820530099626257106197193849474414322923306733148684802008406830713919187165682378111838592326"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000191732464105489591235685721311520389149152850092680769160201794679934438139",
            "100000000000000000000000000000000000191732464105489591235685721311520389149152850092680769160201796691317495636"
          ],
          [
            "-8134949559542808383416540694880546621975430745280762390795712850373336103769675721029199657",
            "-8134949559542808383416540694880546621975430745280762390795712846692427094046664318022238646"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000076571687777574660983166472008173117280626432587901503000566803044757",
            "100000000000000000000000000000000000000000076571687777574660983166472008173117280626432587901503017994865999452"
          ],
          [
            "-4362580943727341850526099220562109748629514583867672588779079448702318228630324487130391",
            "-4362580943727341850526099220562109748629514583867672588779079446529859093498297039840168"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000016014444816416610170439287686607874181738248327560710780816237",
            "100000000000000000000000000000000000000000000000016014444816416610170439287686607874181738248327722269092579105"
          ],
          [
            "-1715554229066918989751508573570961573025225223712320801667781566782436243556791835349",
            "-1715554229066918989751508573570961573025225223712320801667781565855081526309449708168"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000001845129075512744900606121437737244329882798150074291832",
            "100000000000000000000000000000000000000000000000000000001845129075512744900606121437737244329884283356492556252"
          ],
          [
            "-506337885788499417810085475410934245059042903961550604552109173156033227628574442",
            "-506337885788499417810085475410934245059042903961550604552109172861089645261226248"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000122260762039941204294550708090647760929872772102",
            "100000000000000000000000000000000000000000000000000000000000000122260762039941204294550708090661323515022044037"
          ],
          [
            "-114417933480095883700577706787796059465177075760559581868005384573105092063822",
            "-114417933480095883700577706787796059465177075760559581868005370963479777235177"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000004834666437607139444175331673892150456187",
            "100000000000000000000000000000000000000000000000000000000000000000000004834666437607139444175454852810334936681"
          ],
          [
            "-20139661258521428676243065185838432076838312485607372548600633925850213793",
            "-20139661258521428676243065185838432076838312485607372548477454998918863343"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000117831396999002917845500564946231",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000117831396999004031579766715271769"
          ],
          [
            "-2803292637483367370855420684737225571881806076384110636123253915578427",
            "-2803292637483367370855420684737225571881806076384109522388987763974570"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001820862679544887121153939",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001820872711822790013593201"
          ],
          [
            "-312702882594041183379143686804488141326840774319883001075368951583",
            "-312702882594041183379143686804488141326840774309850723172476512172"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000017368782399417103",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000090100692688489701269"
          ],
          [
            "-28287579199039809521434069888788540405112971135033525819733223",
            "-28287579199039809521434069888788540405112881051709619729449056"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000116336813",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000806714195159674605439"
          ],
          [
            "-2097388427050111120194813879337309269269859789894674609068",
            "-2097388427050111120194813879337309268463145594735116340441"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000007207597141036892364888"
          ],
          [
            "-128690286408951163024962024597945033880364575701108599",
            "-128690286408951163024962024597937826283223538808743710"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000064267602436149556625495"
          ],
          [
            "-6591311570521452838269503655598571669926814210753",
            "-6591311570521452838269503591330969233777257585256"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000572053214215339842505362"
          ],
          [
            "-284050832346177412139939281922042049814179718",
            "-284050832346177412139367228707826709971674355"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000005084133607950631869793124"
          ],
          [
            "-10374439627040493615840167475301552511860",
            "-10374439627040488531706559524669682718735"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000045124490772290860771591405"
          ],
          [
            "-323271423562891916253592914421908534",
            "-323271423517767425481302053650317128"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000400026870390918635737533052"
          ],
          [
            "-8647238742996643843382047437631",
            "-8646838716126252924746309904577"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000003542455354315381223887439543"
          ],
          [
            "-3542455354315381223887439542",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000031340564237456557587026611485"
          ],
          [
            "-31340564237456557587026611485",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000277037530215917954415825646102"
          ],
          [
            "-277037530215917954415825646102",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999997801866401480375604689265710913",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000002447013547606723144567105070494"
          ],
          [
            "-2447013547606723144567105070494",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999978401079899405379650745295779989",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000021598920100594620349254704220011"
          ],
          [
            "-21598920100594620349254704220011",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999809474295941335563310297139042039",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000190525704058664436689702860957961"
          ],
          [
            "-190525704058664436689702860957961",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999998320323659019271332702095175070704",
            "100000000000000000000000000000000000000000000000000000000000000000000000000001679676340980728667297904824929296"
          ],
          [
            "-1679676340980728667297904824929296",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999985199721765142990282982788996919405",
            "100000000000000000000000000000000000000000000000000000000000000000000000000014800278234857009717017211003080595"
          ],
          [
            "-14800278234857009717017211003080595",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999869651603971474019852841177796430788",
            "100000000000000000000000000000000000000000000000000000000000000000000000000130348396028525980147158822203569212"
          ],
          [
            "-130348396028525980147158822203569212",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999998852506565759889301258424909606490968",
            "100000000000000000000000000000000000000000000000000000000000000000000000001147493434240110698741575090393509032"
          ],
          [
            "-1147493434240110698741575090393509032",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999989902385988958537476052290435010179047",
            "100000000000000000000000000000000000000000000000000000000000000000000000010097614011041462523947709564989820953"
          ],
          [
            "-10097614011041462523947709564989820953",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999911177070200770401381320042022368321268",
            "100000000000000000000000000000000000000000000000000000000000000000000000088822929799229598618679957977631678732"
          ],
          [
            "-88822929799229598618679957977631678732",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999218945147636416356250313970615674093558",
            "100000000000000000000000000000000000000000000000000000000000000000000000781054852363583643749686029384325906442"
          ],
          [
            "-781054852363583643749686029384325906442",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999993134072630027182744185585434803164467459",
            "100000000000000000000000000000000000000000000000000000000000000000000006865927369972817255814414565196835532541"
          ],
          [
            "-6865927369972817255814414565196835532541",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999939662383814645346451178194365624923219639",
            "100000000000000000000000000000000000000000000000000000000000000000000060337616185354653548821805634375076780361"
          ],
          [
            "-60337616185354653548821805634375076780361",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999469900419930218475226667018272250280165977",
            "100000000000000000000000000000000000000000000000000000000000000000000530099580069781524773332981727749719834023"
          ],
          [
            "-530099580069781524773332981727749719834023",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999995343973973908296502255603209660924153773281",
            "100000000000000000000000000000000000000000000000000000000000000000004656026026091703497744396790339075846226719"
          ],
          [
            "-4656026026091703497744396790339075846226719",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999959114484337064624451997949750749332647940419",
            "100000000000000000000000000000000000000000000000000000000000000000040885515662935375548002050249250667352059581"
          ],
          [
            "-40885515662935375548002050249250667352059581",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999641056119310286748269434077026438590592271599",
            "100000000000000000000000000000000000000000000000000000000000000000358943880689713251730565922973561409407728401"
          ],
          [
            "-358943880689713251730565922973561409407728401",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999996849402789336337537081494392589769544341218541",
            "100000000000000000000000000000000000000000000000000000000000000003150597210663662462918505607410230455658781459"
          ],
          [
            "-3150597210663662462918505607410230455658781459",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999972351332564898178207967395894308666822881801689",
            "100000000000000000000000000000000000000000000000000000000000000027648667435101821792032604105691333177118198311"
          ],
          [
            "-27648667435101821792032604105691333177118198311",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999757408390367335666473711285101846463269740910858",
            "100000000000000000000000000000000000000000000000000000000000000242591609632664333526288714898153536730259089142"
          ],
          [
            "-242591609632664333526288714898153536730259089142",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999997871849030284407800730098705347713070472090893227",
            "100000000000000000000000000000000000000000000000000000000000002128150969715592199269901294652286929527909106773"
          ],
          [
            "-2128150969715592199269901294652286929527909106773",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999981333683388788859573831860725484227643855742428171",
            "100000000000000000000000000000000000000000000000000000000000018666316611211140426168139274515772356144257571829"
          ],
          [
            "-18666316611211140426168139274515772356144257571829",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999836300080658230921510489865924087276567340156019319",
            "100000000000000000000000000000000000000000000000000000000000163699919341769078489510134075912723432659843980681"
          ],
          [
            "-163699919341769078489510134075912723432659843980681",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999998564590757441504196994744626417572566281375669142485",
            "100000000000000000000000000000000000000000000000000000000001435409242558495803005255373582427433718624330857515"
          ],
          [
            "-1435409242558495803005255373582427433718624330857515",
            "1435409242558495803005255373582427433718624330857515"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999987415268468848868949059741392213128334684676343850572",
            "100000000000000000000000000000000000000000000000000000000012584731531151131050940258607786871665315323656149428"
          ],
          [
            "-12584731531151131050940258607786871665315323656149428",
            "12584731531151131050940258607786871665315323656149428"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999889679463015142602032706849789302026135719526073167886",
            "100000000000000000000000000000000000000000000000000000000110320536984857397967293150210697973864280473926832114"
          ],
          [
            "-110320536984857397967293150210697973864280473926832114",
            "110320536984857397967293150210697973864280473926832114"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999033023342578087181043303399173774989643260649126106858",
            "100000000000000000000000000000000000000000000000000000000966976657421912818956696600826225010356739350873893142"
          ],
          [
            "-966976657421912818956696600826225010356739350873893142",
            "966976657421912818956696600826225010356739350873893142"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999991525274734907526897912729425764729189246001311894228191",
            "100000000000000000000000000000000000000000000000000000008474725265092473102087270574235270810753998688105771809"
          ],
          [
            "-8474725265092473102087270574235270810753998688105771809",
            "8474725265092473102087270574235270810753998688105771809"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999925734366890977277713631628372366227952778605066053586054",
            "100000000000000000000000000000000000000000000000000000074265633109022722286368371627633772047221394933946413946"
          ],
          [
            "-74265633109022722286368371627633772047221394933946413946",
            "74265633109022722286368371627633772047221394933946413946"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999349263452612471101892562646500070816128353565852162011286",
            "100000000000000000000000000000000000000000000000000000650736547387528898107437353499929183871646434147837988714"
          ],
          [
            "-650736547387528898107437353499929183871646434147837988714",
            "650736547387528898107437353499929183871646434147837988714"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999994298622111450512306482865435313247189446152458272208498710",
            "100000000000000000000000000000000000000000000000000005701377888549487693517134564686752810553847541727791501290"
          ],
          [
            "-5701377888549487693517134564686752810553847541727791501290",
            "5701377888549487693517134564686752810553847541727791501290"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999950052484670005614017413043255305050277042162862045271055158",
            "100000000000000000000000000000000000000000000000000049947515329994385982586956744694949722957837137954728944842"
          ],
          [
            "-49947515329994385982586956744694949722957837137954728944842",
            "49947515329994385982586956744694949722957837137954728944842"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999562468462705336855395318062334535544947996070988861829377897",
            "100000000000000000000000000000000000000000000000000437531537294663144604681937665464455052003929011138170622103"
          ],
          [
            "-437531537294663144604681937665464455052003929011138170622103",
            "437531537294663144604681937665464455052003929011138170622103"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999996167624106758580843755796602708085736312699536065611709911161",
            "100000000000000000000000000000000000000000000000003832375893241419156244203397291914263687300463934388290088839"
          ],
          [
            "-3832375893241419156244203397291914263687300463934388290088839",
            "3832375893241419156244203397291914263687300463934388290088839"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999966434599341208162494843391480452219668493344496222326623731784",
            "100000000000000000000000000000000000000000000000033565400658791837505156608519547780331506655503777673376268216"
          ],
          [
            "-33565400658791837505156608519547780331506655503777673376268216",
            "33565400658791837505156608519547780331506655503777673376268216"
          ]
        ]
      ],
      "multipliers": [
        [
          [
            "0",
            "0"
          ],
          [
            "0",
            "0"
          ]
        ],
        [
          [
            "-20062213000136049800741304245659620302850848517914638729486767425506094605714134085089905311153992280896857859",
            "-20062213000136049800741304245659620302850848517914638729486767425240504412356313197961197478060385778654191170"
          ],
          [
            "10618942633168866571118193296108244886058347694676492958868346415885452601490871847373383061009194994897653347",
            "10618942633168866571118193296108244886058347694676492958868346416087521964867646806805730645908060684669418240"
          ]
        ],
        [
          [
            "-45523311733083781004033424138520618593861470936458422407483321260679228531457133826151945169383186826409605189",
            "-45523311733083781004033424138520618593861470936458422407483321259500726348322765173249733928115708804678648258"
          ],
          [
            "29451416302505860463874556155536852316382394980451429855163929475035100862233949502029887057418283009324846786",
            "29451416302505860463874556155536852316382394980451429855163929476020767396896735098452150316956021111159422153"
          ]
        ],
        [
          [
            "-60620204031460610802024988982880972603406338160756948628369324585913907849246033086317663208676235662884688392",
            "-60620204031460610802024988982880972603406338160756948628369324582787163573077533370061130976587458508382969490"
          ],
          [
            "32295551035256352208148233447556530760377218248482814759551338593887700249498342735584830027058892267133325676",
            "32295551035256352208148233447556530760377218248482814759551338596443896634149481625979124767942619476644154664"
          ]
        ],
        [
          [
            "-16675064555129953441031032221449999720601102572575009396034273714700616980861159941834099374393653155714577702",
            "-16675064555129953441031032221449999720601102572575009396034273712973155427937150764480199667027333411545430570"
          ],
          [
            "31730135707147157895061753182171857772422035135176485838607199480069981595609051739001087231849506936931222188",
            "31730135707147157895061753182171857772422035135176485838607199482476196205106980845569420891844828725843162488"
          ]
        ],
        [
          [
            "-81216016212248901983580514239267895738629634438051036874146043168297230196898690470137384985676599822034733",
            "-81216016212248901983580514239267895738629634438051036874146043155498693710435135218197676880927677680840978"
          ],
          [
            "2368993693127385676252186960150888729348740847318048162691598129022225237482623050814675328667961717944591968",
            "2368993693127385676252186960150888729348740847318048162691598129231059342400533317137166928612540133410621166"
          ]
        ],
        [
          [
            "-29949795305882091452959457252806079630067441200621707209867643290779387543100346757129147042746242163889",
            "-29949795305882091452959457252806079630067441200621707209867643283258051068902710634239205444602047160472"
          ],
          [
            "44280118103081079147399143132070386049624142602292393025713956952061711888430678114443110933346543454470195",
            "44280118103081079147399143132070386049624142602292393025713956958380467376906437993691447052964154469293832"
          ]
        ],
        [
          [
            "-2112575664988986669312499285481509518843403404349953291586457113225912440450419047790118635109892290",
            "-2112575664988986669312499285481509518843403404349953291586457112463831711135906918926812040723915910"
          ],
          [
            "372401716005941756742101544963674490561638838473658261577857570732202751093926297475251255162170138594912",
            "372401716005941756742101544963674490561638838473658261577857570806818778211590242120013654507354839665038"
          ]
        ],
        [
          [
            "-41819550347153471269172920757368863888260564214065809103669597674896469097927330958210237142265",
            "-41819550347153471269172920757368863888260564214065809103669597655154106626321637675040536508091"
          ],
          [
            "1663791816160027631558036531273168729384676593918405749347608537188602317888390811779086801505456476481",
            "1663791816160027631558036531273168729384676593918405749347608537617712347916120915862861555346362787370"
          ]
        ],
        [
          [
            "-284573311425240488930648564890207989315093204136207099015293794621107248632130451118550936",
            "-284573311425240488930648564890207989315093204136207099015293794455596857214329326076153696"
          ],
          [
            "4359239821262521880246793933844683288867075870431742991807658568022496503779396991568646985964370510",
            "4359239821262521880246793933844683288867075870431742991807658569390654551877553813636490926640160508"
          ]
        ],
        [
          [
            "-765647895611576557444542724581788995403437787879644171551492148127667252114404041951",
            "-765647895611576557444542724581788995403437787879644171551492147601499427768825691010"
          ],
          [
            "7179601567354229385726371969125117194321663999457658460100364470308194873081981390285541501747933",
            "7179601567354229385726371969125117194321663999457658460100364472945557704085490376608300817559076"
          ]
        ],
        [
          [
            "-904389021227934845711138136399034161533906537030997038595397175558591519138969",
            "-904389021227934845711138136399034161533906537030997038595397174846021627250935"
          ],
          [
            "7831688403727253652045731390271006066174884087247697939867103014072821904576078775416198564889",
            "7831688403727253652045731390271006066174884087247697939867103017346195653305196586915667666215"
          ]
        ],
        [
          [
            "-509103593737998787660626022022687457123495294800816505224520733153533278",
            "-509103593737998787660626022022687457123495294800816505224519049947614296"
          ],
          [
            "5895161163738186058377411726760740235532331297321527164000982445229160331046526071968894563",
            "5895161163738186058377411726760740235532331297321527164000982447973850732876837979844929265"
          ]
        ],
        [
          [
            "-145949934163891063213692892010720260357895076864388796908467878347",
            "-145949934163891063213692892010720260357895076864388781163161483761"
          ],
          [
            "3165554406264203932940252615124345278552636625125051796553374526907698184600379253059298",
            "3165554406264203932940252615124345278552636625125051796553374528522810917025684607819266"
          ]
        ],
        [
          [
            "-22512150908851535676411935072957064095098485683104304478048",
            "-22512150908851535676411935072957064095098485537291299109620"
          ],
          [
            "1246442261547534211179882222908414447175060082645032990551690574668442251730398973977",
            "1246442261547534211179882222908414447175060082645032990551690575356438505808769516580"
          ]
        ],
        [
          [
            "-1956945063767523583290615591597918550655252165825515",
            "-1956945063767523583290615591597918549315858752929519"
          ],
          [
            "368339659766387190453681463285455837672016571405712761565093157713688535873352646",
            "368339659766387190453681463285455837672016571405712761565093157932266903416936348"
          ]
        ],
        [
          [
            "-99752884091679330686870424509404000172638325",
            "-99752884091679330686870424497180808436262383"
          ],
          [
            "83332380437015856102664598027508362936492376296737072830713586375642176939822",
            "83332380437015856102664598027508362936492376296737072830713598633644439340349"
          ]
        ],
        [
          [
            "-3086006129445800340392516249731882828",
            "-3086006129445800340281560523283778272"
          ],
          [
            "14684259258382857052088905105067914340468704292154514884362063090555597756",
            "14684259258382857052088905105067914340468704292154514884473018823471681250"
          ]
        ],
        [
          [
            "-59713944728330044683922123757",
            "-59713944727327266144219902771"
          ],
          [
            "2046053172799932226709525630985433337390842174744169668635054818972033",
            "2046053172799932226709525630985433337390842174744170671413594522137796"
          ]
        ],
        [
          [
            "-750499823750407328805",
            "-741470324387217110526"
          ],
          [
            "228453866613399617787120031025517533290012080365648181468711035504",
            "228453866613399617787120031025517533290012080374677680831901253894"
          ]
        ],
        [
          [
            "-81053830394136757955",
            "-5851236692064"
          ],
          [
            "20684826548409747924552910052940956728566690361460534872020913",
            "20684826548409747924552910052940956728566771415285077772086805"
          ]
        ],
        [
          [
            "-725660370616658234932",
            "-32193"
          ],
          [
            "1534962562394194011494137214200288637664800566176060143687",
            "1534962562394194011494137214200288638390460936792718346426"
          ]
        ],
        [
          [
            "-6481936770420234162154",
            "0"
          ],
          [
            "94254680269103157373805247658198187415272474050511546",
            "94254680269103157373805247658204669352042894284673702"
          ]
        ],
        [
          [
            "-57785665665729322463346",
            "0"
          ],
          [
            "4831084794983564338142416398452905472623091416347",
            "4831084794983564338142416456238571138352413879696"
          ]
        ],
        [
          [
            "-514267548549610520042021",
            "0"
          ],
          [
            "208335780102959027885534952395066794921803178",
            "208335780102959027886049219943616405441845201"
          ]
        ],
        [
          [
            "-4569866059401021349751108",
            "0"
          ],
          [
            "7613923138027604135645919809976255773427",
            "7613923138027608705511979210997605524537"
          ]
        ],
        [
          [
            "-40554624712889839421840302",
            "0"
          ],
          [
            "237394071117469294600407148347783210",
            "237394071158023919313296987769623514"
          ]
        ],
        [
          [
            "-359472245678028796315692755",
            "0"
          ],
          [
            "6353312470113480946083553684063",
            "6353671942359158974879869376821"
          ]
        ],
        [
          [
            "-3182983108637352427571746793",
            "2"
          ],
          [
            "-2",
            "3182983108637352427571746793"
          ]
        ],
        [
          [
            "-28157581128819205159454864696",
            "2"
          ],
          [
            "-2",
            "28157581128819205159454864696"
          ]
        ],
        [
          [
            "-248879949087098749256370781410",
            "2"
          ],
          [
            "-2",
            "248879949087098749256370781410"
          ]
        ],
        [
          [
            "-2198133598519624395310734289088",
            "2198133598519624395310734289088"
          ],
          [
            "-2",
            "2198133598519624395310734289088"
          ]
        ],
        [
          [
            "-19400786502074995953943969930927",
            "19400786502074995953943969930927"
          ],
          [
            "-2",
            "19400786502074995953943969930927"
          ]
        ],
        [
          [
            "-171124917556589440735758891027038",
            "171124917556589440735758891027038"
          ],
          [
            "-2",
            "171124917556589440735758891027038"
          ]
        ],
        [
          [
            "-1508551423424139226562145933902262",
            "1508551423424139226562145933902262"
          ],
          [
            "-2",
            "1508551423424139226562145933902262"
          ]
        ],
        [
          [
            "-13291726811432870490455065069178337",
            "13291726811432870490455065069178337"
          ],
          [
            "-2",
            "13291726811432870490455065069178337"
          ]
        ],
        [
          [
            "-117056669217093109656703757134390879",
            "117056669217093109656703757134390879"
          ],
          [
            "-2",
            "117056669217093109656703757134390879"
          ]
        ],
        [
          [
            "-1030436765023017589084871333259118157",
            "1030436765023017589084871333259118157"
          ],
          [
            "-2",
            "1030436765023017589084871333259118157"
          ]
        ],
        [
          [
            "-9067177246018444934862838231730702800",
            "9067177246018444934862838231730702800"
          ],
          [
            "-2",
            "9067177246018444934862838231730702800"
          ]
        ],
        [
          [
            "-79755752553211153683817119745900975936",
            "79755752553211153683817119745900975936"
          ],
          [
            "-2",
            "79755752553211153683817119745900975936"
          ]
        ],
        [
          [
            "-701299099810372490065868909638424930510",
            "701299099810372490065868909638424930510"
          ],
          [
            "-2",
            "701299099810372490065868909638424930510"
          ]
        ],
        [
          [
            "-6164628270162444765748545655558410602035",
            "6164628270162444765748545655558410602035"
          ],
          [
            "-2",
            "6164628270162444765748545655558410602035"
          ]
        ],
        [
          [
            "-54172987915192208783073259978816666178330",
            "54172987915192208783073259978816666178330"
          ],
          [
            "-2",
            "54172987915192208783073259978816666178330"
          ]
        ],
        [
          [
            "-475926592154589315990259721748933053655697",
            "475926592154589315990259721748933053655697"
          ],
          [
            "-2",
            "475926592154589315990259721748933053655697"
          ]
        ],
        [
          [
            "-4180099433937114181754137068590142792571026",
            "4180099433937114181754137068590142792571026"
          ],
          [
            "-2",
            "4180099433937114181754137068590142792571026"
          ]
        ],
        [
          [
            "-36705416228998261366247913180660524559488559",
            "36705416228998261366247913180660524559488559"
          ],
          [
            "-2",
            "36705416228998261366247913180660524559488559"
          ]
        ],
        [
          [
            "-322238464460714990364318009792900884848239846",
            "322238464460714990364318009792900884848239846"
          ],
          [
            "-2",
            "322238464460714990364318009792900884848239846"
          ]
        ],
        [
          [
            "-2828358746202947472554187597617329570810541617",
            "2828358746202947472554187597617329570810541617"
          ],
          [
            "-2",
            "2828358746202947472554187597617329570810541617"
          ]
        ],
        [
          [
            "-24820308688898874319478416508074003606307656698",
            "24820308688898874319478416508074003606307656698"
          ],
          [
            "-2",
            "24820308688898874319478416508074003606307656698"
          ]
        ],
        [
          [
            "-217771300943765459206810298390079533123951432448",
            "217771300943765459206810298390079533123951432448"
          ],
          [
            "-2",
            "217771300943765459206810298390079533123951432448"
          ]
        ],
        [
          [
            "-1910379668771826740063090996262207396403957674329",
            "1910379668771826740063090996262207396403957674329"
          ],
          [
            "-2",
            "1910379668771826740063090996262207396403957674329"
          ]
        ],
        [
          [
            "-16755936942439313686105048278253564959740299897504",
            "16755936942439313686105048278253564959740299897504"
          ],
          [
            "-2",
            "16755936942439313686105048278253564959740299897504"
          ]
        ],
        [
          [
            "-146943982399329764803405085797659158472919544083181",
            "146943982399329764803405085797659158472919544083181"
          ],
          [
            "-2",
            "146943982399329764803405085797659158472919544083181"
          ]
        ],
        [
          [
            "-1288465260159166038201850287784768275245704786774338",
            "1288465260159166038201850287784768275245704786774338"
          ],
          [
            "-1288465260159166038201850287784768275245704786774338",
            "1288465260159166038201850287784768275245704786774338"
          ]
        ],
        [
          [
            "-11296266270991965012738408320002103390069618869375094",
            "11296266270991965012738408320002103390069618869375094"
          ],
          [
            "-11296266270991965012738408320002103390069618869375094",
            "11296266270991965012738408320002103390069618869375094"
          ]
        ],
        [
          [
            "-99024270713865432954554741890695870474210855057457024",
            "99024270713865432954554741890695870474210855057457024"
          ],
          [
            "-99024270713865432954554741890695870474210855057457024",
            "99024270713865432954554741890695870474210855057457024"
          ]
        ],
        [
          [
            "-867952386708047386002141858935529139882528495816436122",
            "867952386708047386002141858935529139882528495816436122"
          ],
          [
            "-867952386708047386002141858935529139882528495816436122",
            "867952386708047386002141858935529139882528495816436122"
          ]
        ],
        [
          [
            "-7606772878384425716085128715299741670871470192289335692",
            "7606772878384425716085128715299741670871470192289335692"
          ],
          [
            "-7606772878384425716085128715299741670871470192289335692",
            "7606772878384425716085128715299741670871470192289335692"
          ]
        ],
        [
          [
            "-66658860230638296570283242912334030376349924741657078456",
            "66658860230638296570283242912334030376349924741657078456"
          ],
          [
            "-66658860230638296570283242912334030376349924741657078456",
            "66658860230638296570283242912334030376349924741657078456"
          ]
        ],
        [
          [
            "-584077687156890601537154110587595153495296509406180925572",
            "584077687156890601537154110587595153495296509406180925572"
          ],
          [
            "-584077687156890601537154110587595153495296509406180925572",
            "584077687156890601537154110587595153495296509406180925572"
          ]
        ],
        [
          [
            "-5117300201392597091979980454099157657058551032321611751126",
            "5117300201392597091979980454099157657058551032321611751126"
          ],
          [
            "-5117300201392597091979980454099157657058551032321611751126",
            "5117300201392597091979980454099157657058551032321611751126"
          ]
        ],
        [
          [
            "-44830215128601788890606976290595792065899286105633207403324",
            "44830215128601788890606976290595792065899286105633207403324"
          ],
          [
            "-44830215128601788890606976290595792065899286105633207403324",
            "44830215128601788890606976290595792065899286105633207403324"
          ]
        ],
        [
          [
            "-392701322166061355714074961374868662986104642905511885358659",
            "392701322166061355714074961374868662986104642905511885358659"
          ],
          [
            "-392701322166061355714074961374868662986104642905511885358659",
            "392701322166061355714074961374868662986104642905511885358659"
          ]
        ],
        [
          [
            "-3439674571075357800530128435917045600701195821029407478248410",
            "3439674571075357800530128435917045600701195821029407478248410"
          ],
          [
            "-3439674571075357800530128435917045600701195821029407478248410",
            "3439674571075357800530128435917045600701195821029407478248410"
          ]
        ]
      ],
      "inverse_row_bound_numerators": [
        "310145091689215738577933570546713216630542711956942928607205227683977498616774957384045181010588251037531896031",
        "101873713453208656831809866260996913487248570586923146220125756524769631202080852618919631938293538192352836992",
        "114363978992007158679962214319155764220700997361879076641330435377602500372280153325034713832846237752853032362",
        "312113826401897500854192628723547207710800679533029616188538922445224944465918271330256645048421641581092010664",
        "243484303216623563948972055823279777419925097701015447733919632097106235389943485698774082478833794359736221972",
        "105881070687598193922387411282498603044059302766010935928535400002829573375638224415665608335007709716022752588",
        "100047401190275213248794274746528374869237058550869739511474042470010389379189858752666231170915639933285938860",
        "100000374879692063154689422418961272257811934816736080937525255428768755899235868909483903672104391293423627047",
        "100000001669831983146808897924215294677651144515410255934545030826224674505123443713834313434514669360929452163",
        "100000000004369172274092378474253068506251473375618121617055177428461753568014703372518165091536248008970037232",
        "100000000000007190424337555993690204397563518775836824015710146777192425599929228204129170986559527037126364007",
        "100000000000000007839824550313897112424205454564763191461619683998762655843882380738593199425949463625020516896",
        "100000000000000000005899524213793881381812653652100101904313707825249713147902646278768199797510973291805314830",
        "100000000000000000000003167270098491496874228992002274113165726483734970179834094390183683080558563905342022541",
        "100000000000000000000000001246948630518875753677759385621480524540162266575100960087245671530089221600658048542",
        "100000000000000000000000000000368454083155269286475953669739502143989377768655710894881886641204651838783371899",
        "100000000000000000000000000000000083352520855513842214775985238896301091766613294701057639061286949052748431729",
        "100000000000000000000000000000000000014687062635269356400101326117776319584840283550612344088239298131630501375",
        "100000000000000000000000000000000000000002046365883285278918522966371553397661680260163043974692089413412762380",
        "100000000000000000000000000000000000000000000228482154755024522252558573796082986967442499434482014531490095377",
        "100000000000000000000000000000000000000000000000020686923971272404175521110517977070977578019279048110585937524",
        "100000000000000000000000000000000000000000000000000001535091254440829738195050676351973797199536115016922052406",
        "100000000000000000000000000000000000000000000000000000000094261271656388731069861901415878865107010764584469974",
        "100000000000000000000000000000000000000000000000000000000000004831368848576427004567442449955109875385860057472",
        "100000000000000000000000000000000000000000000000000000000000000000208346154628463420794701324267288897386228340",
        "100000000000000000000000000000000000000000000000000000000000000000000007614246411744828647047262254135748676702",
        "100000000000000000000000000000000000000000000000000000000000000000000000000237402719556292902417006437607820010",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000006367482291530742470979103442249",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000125362256949826230348106445952",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000001108150120863671817663302584420",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000014184321387466141368889888860158",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000129593520603567722095528225320074",
        "100000000000000000000000000000000000000000000000000000000000000000000000000001143154224351986620138217165747774",
        "100000000000000000000000000000000000000000000000000000000000000000000000000010078058045884372003787428949575784",
        "100000000000000000000000000000000000000000000000000000000000000000000000000088801669409142058302103266018483578",
        "100000000000000000000000000000000000000000000000000000000000000000000000000782090376171155880882952933221415280",
        "100000000000000000000000000000000000000000000000000000000000000000000000006884960605440664192449450542361054200",
        "100000000000000000000000000000000000000000000000000000000000000000000000060585684066248775143686257389938925726",
        "100000000000000000000000000000000000000000000000000000000000000000000000532937578795377591712079747865790072400",
        "100000000000000000000000000000000000000000000000000000000000000000000004686329114181501862498116176305955438660",
        "100000000000000000000000000000000000000000000000000000000000000000000041195564219836903534886487391181013195254",
        "100000000000000000000000000000000000000000000000000000000000000000000362025697112127921292930833806250460682174",
        "100000000000000000000000000000000000000000000000000000000000000000003180597480418689148639997890366498319004146",
        "100000000000000000000000000000000000000000000000000000000000000000027936156156550220986466380742034455077360322",
        "100000000000000000000000000000000000000000000000000000000000000000245313093977612253288012301495504004112357494",
        "100000000000000000000000000000000000000000000000000000000000000002153663284138279510383395537841368456446370414",
        "100000000000000000000000000000000000000000000000000000000000000018903583263981974777511033644461382733952688762",
        "100000000000000000000000000000000000000000000000000000000000000165892004610610930752195624634147999062709189874",
        "100000000000000000000000000000000000000000000000000000000000001455549657795986001157732289388921220381554534860",
        "100000000000000000000000000000000000000000000000000000000000012768905818293553195619407767913721577167454640646",
        "100000000000000000000000000000000000000000000000000000000000111997899667266842557008835647094634136865545430982",
        "100000000000000000000000000000000000000000000000000000000000982199516050614470937060804455476340595959063884094",
        "100000000000000000000000000000000000000000000000000000000008612455455350974818031532241494564602311745985145098",
        "100000000000000000000000000000000000000000000000000000000075508389186906786305641551646721229991891941936896576",
        "100000000000000000000000000000000000000000000000000000000661923221909144387803758901264187843185682843560992692",
        "100000000000000000000000000000000000000000000000000000005801859944531476913740179604957350062140436105243358860",
        "100000000000000000000000000000000000000000000000000000050848351590554838612523623445411624864523992128634630939",
        "100000000000000000000000000000000000000000000000000000445593798654136333718210229765802632283328369603678489772",
        "100000000000000000000000000000000000000000000000000003904419284325173388644624120999575103229878604887028399887",
        "100000000000000000000000000000000000000000000000000034208267331296926161102807388120516863323085250366784898546",
        "100000000000000000000000000000000000000000000000000299685091979966315895521740468169698337747022827731127991836",
        "100000000000000000000000000000000000000000000000002625189223767978867628091625992786730312023574067040358556730",
        "100000000000000000000000000000000000000000000000022994255359448514937465220383751485582123802783618397537345595",
        "100000000000000000000000000000000000000000000000141140951777318065621686690950025212527429013657268929706279701"
      ]
    }
  ],
  "scope": "Certificate of numerical inequalities in the author all-degree linear proof. No nonlinear pair, no original alternative, no external verifier acceptance."
}

```


# Fresh complete verification boundary

Freshly audit EVERY complete scoped statement and proof supplied, not just a headline, and reproduce the exact all-mode integer certificate in a new verifier-owned directory with the existing installed interpreter only. The supplied certificate has a path-relative output: preserve author frozen output by recreating its results/relay001/continuation_016_all_mode and logs/relay001/continuation_016_all_mode structure under your own directory, then run the unchanged script. Compare all exact fields with author certificate, allowing interpreter-version metadata only if needed. Audit fixed-point interval arithmetic, Taylor tails/root uniqueness, finite complex LU inverse bound, the ENTIRE infinite tridiagonal operator/tail, couplings, equivalence to original equations including degree0/1, rapidity, actual smooth outgoing fields and pole division. No finite-mode residual may replace an all-degree estimate. Independently audit the first author's complete physical filled-mismatch derivation on arbitrary bounded open components, H01 membership, real independence, Fourier volume, auxiliary radial no-bifurcation and factorial obstruction, concentric balls, degree-one seed and formal equations. Audit the stronger FK volume proof, strictness using actual connected filled mismatch, arbitrary open-domain FK extension and equality source with primary text; do not conflate abstract sharpness with physical optimality. Verify complete nonlinear equations and factorial source bounds, QTAIL equivalence, exact auxiliary analytic-data example, radial-kernel scope, and entire-illumination scalar repair which explicitly changes ONLY the auxiliary path while preserving endpoints. The two second-order sources use different epsilon^2/2 and epsilon^2 conventions plus associated-Legendre sign: check consistency, do not mistake the factor two for contradiction. Audit the independent conditional error bridge and flux-defect identity. All large finite Decimal coefficients remain DIAGNOSTIC_ONLY; no infinite nonsmoothness/no-go or nonlinear family is asserted. Need actual rigorous complete proof or checkable certificate for accepted scoped claims. Do not silently weaken claims to obtain PASS; return exact errors/gaps if any. No source whole book/PDF needs public copying; retain source metadata and relevant proof checks. Configured fresh math roles gpt-6-astra/ultra, effective identity UNVERIFIED, no new Lean claim. Original coefficient-one fixed k,d C-infinity connected-exterior full class remains OPEN.


Use AGENTS.md to verify the above proof for the statement.