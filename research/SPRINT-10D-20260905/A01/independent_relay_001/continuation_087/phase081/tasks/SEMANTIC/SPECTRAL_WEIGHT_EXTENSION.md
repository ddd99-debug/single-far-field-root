# C087 SEMANTIC additive extension: exact spectral cost of the correction

Terminal verdict: **CHECKPOINT**. Original problem **UNRESOLVED**. **AUTHOR_RESEARCH; NOT_FORMALIZED**. This additive packet does not replace or modify RESULT.md. No verifier or descendants were launched.

## Scope and frozen hypotheses

This is a carrying conditional lemma. Let X=L2(S2,ds), with inner product linear in its first argument, and let d in S2. Let C:X->X be a compact self-adjoint operator with a smooth kernel. Let Y be a complex Hilbert space and let T:X->Y have a smooth Y-valued angular kernel t(omega):

Tg=integral t(omega)g(omega) ds(omega).

Thus Tdelta_d=t(d), and smooth probability caps g_e at d satisfy Tg_e->t(d) strongly in Y. This smooth-kernel assumption is sufficient; it may be weakened to that cap convergence plus smoothness of M below.

Assume Cdelta_d=0 and put M=C-T*T. Assume M has finitely many strictly negative eigenvalues, counted with multiplicity. Write them as -beta_1,...,-beta_m, beta_j>0, with orthonormal eigenfunctions v_j. Since M is smooth-kernel, every v_j is smooth: v_j=-beta_j^(-1)Mv_j.

Define V_-=span(v_j), B=sum_j beta_j(v_j tensor v_j), h_-=P_(V_-)delta_d=sum_j conjugate(v_j(d))v_j, and tau=||Tdelta_d||_Y. Here (v tensor v)f=<f,v>v. The case tau=0 gives no forced nonzero correction and must be retained separately.

No actual arbitrary-pair physical C,T is inferred from these assumptions. A candidate supplied by D2 is discussed only conditionally at the end.

## Lemma A: finite spectral accounting without an infinite pointwise series

### Statement

The finite negative spectral weight obeys

sum_(j=1)^m beta_j |v_j(d)|^2 >= tau^2.

More precisely, if R=M+B, then

sum_j beta_j |v_j(d)|^2 = tau^2 + R(d,d),

where R(d,d) denotes its smooth kernel diagonal and R(d,d)>=0.

### Complete proof

By the compact self-adjoint spectral theorem, subtracting the entire finite negative part leaves R>=0 as an operator on X. This use of the spectral theorem is solely an operator statement on L2; it does not evaluate any infinite eigenfunction expansion at d. The kernel of R is smooth because it is the kernel of M plus a finite sum of smooth rank-one kernels.

For a nonnegative smooth probability cap g_e at d,

0 <= <Rg_e,g_e>
   = <Cg_e,g_e> - ||Tg_e||_Y^2
     + sum_j beta_j |<g_e,v_j>|^2.

The continuous-kernel integral defining the first term tends to C(d,d)=0 because Cdelta_d=0. Strong convergence Tg_e->Tdelta_d gives the limit of the second term. Each of the finitely many coefficients <g_e,v_j> tends to conjugate(v_j(d)). Hence

0 <= lim_e <Rg_e,g_e>
   = -tau^2+sum_j beta_j|v_j(d)|^2.

Independently, direct smooth-kernel integration identifies this limit with R(d,d). This proves both statements. No L2 norm of delta_d, infinite spectral series, Mercer expansion, or convergence of eigenfunctions at d was used. QED.

### Equality case

If the finite sum equals tau^2, then R(d,d)=0 and Rdelta_d=0. Indeed positivity of R tested on linear combinations of two disjoint probability caps shows that every two-point kernel matrix is positive semidefinite. Thus |R(x,d)|^2<=R(x,x)R(d,d)=0. The exact equality case therefore says that the positive remainder contributes no column at d; it does not say the negative projection h_- vanishes.

## Corollary B: explicit lower bounds on the angular correction

If tau>0, then m>=1. Let beta_max=max_j beta_j. Orthogonality and Lemma A give

||h_-||_X^2=sum_j |v_j(d)|^2 >= tau^2/beta_max.

Since beta_max<=||M||, the weaker bound ||h_-||>=tau/sqrt(||M||) also holds. The denominators are positive when tau>0, since Lemma A excludes M>=0 in that case.

There is also a bound for every smooth finite-dimensional exceptional space V, not just the canonical negative space. Suppose

<Cq,q> >= ||Tq||_Y^2 for every q in V-perp,

and set h=P_Vdelta_d. Projected caps converge to delta_d-h. Their inequality and Cdelta_d=0 yield

<Ch,h> >= ||Tdelta_d-Th||_Y^2.

Consequently

tau <= ||Tdelta_d-Th||+||Th||
     <= sqrt(<Ch,h>)+||T|| ||h||
     <= (sqrt(||C||)+||T||)||h||,

so

||h||_X >= tau/(sqrt(||C||)+||T||).

The denominator cannot vanish when tau>0. This lower bound is independent of how the finite-dimensional exceptional space was chosen, but it still depends on the actual operators. It does not claim uniform bounds over all obstacle geometries.

## Lemma C: lower bounds for the physical Herglotz correction on a fixed region

Let Hh(x)=integral exp(ikx·omega)h(omega) ds(omega), with the original fixed k>0. Let K be a fixed compact subset of R3 containing a nonempty open set; use Lebesgue measure for L2(K). For a fixed finite-dimensional smooth V define

sigma_(K,V)=min_{v in V, ||v||_X=1} ||Hv||_(L2(K)).

Then sigma_(K,V)>0. In particular, for h=P_Vdelta_d and an admissible V from Corollary B,

||Hh||_(L2(K)) >= sigma_(K,V) tau/(sqrt(||C||)+||T||).

For the canonical V_- one has the sharper estimate

||Hh_-||_(L2(K)) >= sigma_(K,V_-) tau/sqrt(beta_max).

### Proof of strict positivity

If Hv vanishes in L2(K), its continuity makes it vanish on the nonempty open subset of K. The Herglotz field is real analytic, hence it vanishes everywhere. Differentiation at the origin kills every polynomial moment of v ds, and polynomial density on S2 implies v=0. Thus H is injective on V for this observation norm. The unit sphere of finite-dimensional V is compact and the norm is continuous, so its strictly positive minimum exists. The bounds now follow by multiplying the angular bounds. QED.

### Exact finite Gram formulation

For an orthonormal basis of V_-, let G_(K,ij)=integral_K conjugate(Hv_i(x))Hv_j(x) dx, and D=diag(beta_j). Then G_K is positive definite. Define

eta_(K,V_-,B)=lambda_min(D^(-1/2) G_K D^(-1/2))>0.

Equivalently eta is the minimum of ||Hv||_(L2(K))^2/<Bv,v> on nonzero v in V_-. Lemma A gives the fully weighted bound

||Hh_-||_(L2(K))^2 >= eta_(K,V_-,B) tau^2.

All matrices here are finite; this formula introduces no infinite eigenfunction evaluation. Computing a certified numerical eta would require a particular physical V and validated matrix integrals. No such numerical certificate is asserted in this packet.

### Observation-set limitation

Nonempty interior is a sufficient hypothesis, not decorative wording. For K equal only to the sphere |x|=pi/k and V equal to the constants, H(1/(4pi))=sin(k|x|)/(k|x|) vanishes on K. Thus neither the supremum norm on that sphere nor its surface L2 norm is injective on V. A claimed physical lower bound on a wall alone requires its own nonresonance or observation argument. A compact collar with nonempty interior avoids this exact obstruction.

## Exact nonuniformity test for the conditional hypotheses

This is an auxiliary angular model. It is not an obstacle pair and does not refute a geometry-specific physical estimate.

Fix k, d and a bounded compact K inside |x|<=R. For each sufficiently large integer l choose a real normalized spherical harmonic v_l of degree l such that v_l(d)=1. Such a choice can be made explicitly. The normalized zonal harmonic

z_l(omega)=sqrt((2l+1)/(4pi)) P_l(omega·d)

has z_l(d)=sqrt((2l+1)/(4pi))>1. Choose a real normalized harmonic w_l of the same degree, orthogonal to z_l and vanishing at d (a first azimuthal harmonic suffices). With a_l=1/z_l(d), set

v_l=a_l z_l+sqrt(1-a_l^2)w_l.

Then ||v_l||=1 and v_l(d)=1. The elementary normalization follows from P_l(1)=1 and integral_(-1)^1 P_l(t)^2 dt=2/(2l+1); these follow from the Rodrigues formula and integration by parts. Harmonics of degree l are orthogonal to polynomial restrictions of degree below l.

Set Y=complex numbers, C_l=0, T_lg=<g,v_l>, and M_l=-T_l*T_l=-(v_l tensor v_l). These have smooth kernels, C_ldelta_d=0, exactly one negative eigenvalue -1, tau=1, ||T_l||=||M_l||=1, and h_l=P_(span v_l)delta_d=v_l. Thus all these scalar parameters and the exceptional-space dimension remain fixed.

Nevertheless polynomial orthogonality and the exponential Taylor remainder give

sup_(|x|<=R)|Hv_l(x)|
<= sqrt(4pi) exp(kR) (kR)^l/l! -> 0.

Indeed subtract the first l Taylor terms of exp(ikx·omega) before pairing with v_l, and use ||v_l||_L1<=sqrt(4pi). Hence ||Hh_l||_(L2(K))->0 although tau=beta_max=||h_l||=1.

Therefore no positive local-field lower bound depending only on k,K,tau,beta_max,operator norms and the dimension follows from the conditional spectral hypotheses. The finite-dimensional constants sigma or eta must carry additional subspace/geometric information. This exact test uses no finite truncation of a physical scattering solution.

## A stronger bound if the actual maps factor through a physical observation norm

Suppose a chosen physical norm N(Hg) satisfies the independently proved estimates

|<Cg,g>| <= A N(Hg)^2,  ||Tg||_Y <= B N(Hg)

for all relevant angular densities, with finite A,B. For any smooth finite exceptional V and h=P_Vdelta_d, the same triangle argument gives

tau <= sqrt(<Ch,h>)+||Th|| <= (sqrt(A)+B)N(Hh),

and hence

N(Hh) >= tau/(sqrt(A)+B).

This estimate is independent of the exceptional space. It is still geometry-dependent through A,B. Existence of these constants is additional physical information; it does not follow from the abstract angular spectral assumptions alone, as the preceding exact test shows.

## Actual adjusted far-field form: an explicit fixed-geometry estimate

This subsection proves the C estimate for the actual physical comparison; it does not manufacture T or its monotonicity inequality.

For fixed admissible smooth obstacles D_1,D_2, let F_j have the normalization of RESULT.md, let c=k/(8pi^2), let A_F=F_2-F_1, and let C be either sign of Re(S_1*A_F). Define e=Hg. Let Lambda_j be the outgoing exterior Dirichlet-to-Neumann map, with normal pointing out of D_j, and let G_j be the outgoing Dirichlet-data-to-far-field map in that normalization. Set L_j=||Lambda_j||_(H^(1/2)->H^(-1/2)) and gamma_j=||G_j||_(H^(1/2)->L2(S2)). These finite constants are fixed by the actual direct scattering problems.

Use the full-wall incident Cauchy norm

Z(g)=sum_(j=1)^2 [||e||_(H^(1/2)(partial D_j))+||partial_n e||_(H^(-1/2)(partial D_j))].

All these traces concern the entire incident e, which is defined on all R3. The actual scattered field w_j is used only in its own exterior and on its own wall.

The boundary data of w_j are -e and -Lambda_j e. Green's representation, paired with g, gives the estimate

|<F_jg,g>| <= ||e||_(H^(1/2)) ||partial_n e||_(H^(-1/2))
              +||Lambda_j e||_(H^(-1/2)) ||e||_(H^(1/2))
           <= (1+L_j)Z(g)^2.

Also ||F_jg||<=gamma_j Z(g). Since

<S_1*A_Fg,g>=<A_Fg,S_1g>
             =<A_Fg,g>-i c<A_Fg,F_1g>,

one obtains

|<Cg,g>| <= A_C Z(g)^2,

A_C=2+L_1+L_2+c gamma_1(gamma_1+gamma_2).

The sign convention of the boundary representation does not affect this absolute-value estimate. This derivation retains the complete walls of both obstacles and never extends one scattered field through the other's solid.

If a compact K contains neighborhoods of both complete walls, fixed trace estimates give Z(g)<=L_K||Hg||_(C1(K)). Thus the actual adjusted C has A=A_C L_K^2 in the preceding observation-norm lemma. This is not a uniform statement over obstacle geometries; exterior maps can vary with the geometry and the choice of trace norms.

## Conditional specialization to D2's current nested-pair candidate

D2 communicated an author-level candidate with closure(D_1) contained in D_2, Omega=D_2 minus closure(D_1), C=-Re(S_1*(F_2-F_1)), and

T=sqrt(alpha) A_vol,  A_vol g=U_(1,g)|Omega,  alpha=1/2,

where X_vol consists of H1(Omega) functions vanishing on the full inner wall, equipped with a coercive imaginary-frequency boundary form. The claimed factorization of -Re(S_1*(F_2-F_1)) through an identity-plus-compact self-adjoint volume form is D2's author work and has not been independently checked in this extension.

If that factorization is correct, M=C-T*T has a finite negative part and the lemmas above apply with

tau^2=alpha ||U_(1,d)||_(X_vol)^2.

For an actual same-data nested pair Cdelta_d=0 by the unitary calculation in RESULT.md. The field U_(1,d) on Omega is an actual physical total field, not evaluated through D_1. It cannot vanish identically on the open shell: unique continuation in the connected exterior would then give U_(1,d)=0 everywhere, making its outgoing scattered part equal -p_d, which violates radiation. Thus tau>0 if X_vol is a genuine norm and Omega is nonempty.

For fixed nested geometry, a compact K containing the shell and neighborhoods of the complete walls gives a finite B_K with

||Tg||_(X_vol)<=B_K||Hg||_(C1(K)).

Indeed the incident term is controlled directly in H1(Omega); the scattered term is controlled there by the bounded exterior Dirichlet solution map applied to e on partial D_1; the stated X_vol norm is bounded above by the H1(Omega) norm using its fixed boundary trace map. These are fixed-geometry forward estimates, with no uniform quantitative value claimed.

Conditional on D2's exact factorization, every admissible exceptional correction therefore obeys

||Hh||_(C1(K)) >= sqrt(alpha)||U_(1,d)||_(X_vol)
                  /(L_K sqrt(A_C)+B_K) >0.

This shows what the spectral correction must cost in that fixed geometry. It does not remove the correction or contradict a resonant shell mode. Nesting is an extra hypothesis absent from the original target, and no claim for arbitrary intersecting/non-nested original pairs is inferred.

## Dependencies, first open arrow, and reproducibility

Dependencies used in the complete abstract proofs: compact self-adjoint spectral theorem on L2; smooth-kernel cap convergence; finite-dimensional compactness; Herglotz analyticity and polynomial density. No paper theorem from the search returns is used. Native targeted searches were executed; the saved second raw response is EXTENSION_SEARCH_RAW.json. The first returned Hilbert-space trace/diagonal identities, which do not justify pointwise Dirac evaluation and were explicitly not imported.

The physical-form estimate uses only each obstacle's bounded direct exterior Dirichlet maps and complete-wall Green representation. The nested specialization is conditional on the precise current D2 factorization, with its own independent audit still required. No numerical values for Gram constants or geometry map norms were fabricated or computed.

Exactly one first open original arrow remains: **instantiate and prove the necessary physical comparison and correction control for arbitrary actual distinct original same-data pairs, without adding nesting or another unavailable geometric hypothesis.**

Reproduce the spectral proof by inserting probability caps into the positive smooth-kernel remainder; every spectral sum used at a point is finite. Reproduce the nonuniformity test from the displayed rank-one construction and the elementary Taylor bound. This extension contains no new executable numerical claim and makes no original terminal promotion.
