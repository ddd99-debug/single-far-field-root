---
fact_id: 84ae5203b092dee7
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2n
predecessors: [ddd197d425ff2446, a47c11bc04d476f2, ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: [{"key": "G2015", "authors": ["Janko Gravner"], "title": "Notes on inverse functions", "arxiv": null, "year": 2015, "cited_for": "Direct inverse-coordinate theorem in proof §2; exact statement and checked hypotheses in Source appendix. Theorem 3 formula (6) is unused.", "pages": "1–4", "role": "direct_standard_input", "theorem_id": "Theorem 1", "url": "https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf"}, {"key": "HPDE2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "arxiv": null, "year": 2014, "cited_for": "Direct local calculus, finite-Lp mollification, cutoffs, change of variables, weak-derivative approximation and divergence theorem; full used forms and applications in Source appendix.", "pages": "10–12, 17–18, 55", "role": "direct_standard_input; other elliptic/spectral interfaces inherited through the declared facts", "theorem_id": "1.27, 1.28, 1.29, 1.31, 1.44, 1.46, 3.19", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "revision 2014-06-18"}, {"key": "HMT2011", "authors": ["John K. Hunter"], "title": "Notes on Measure Theory", "arxiv": null, "year": 2011, "cited_for": "Direct dominated convergence, absolute Fubini, density of finite measures, Hölder, Lp density and completeness; explicit majorants and hypotheses in Source appendix.", "pages": "49–50, 61–62, 75, 80–82", "role": "direct_standard_input", "theorem_id": "4.24; §4.6; 5.18, 5.21, 6.27, 7.7, 7.8, 7.10", "url": "https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf"}, {"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "arxiv": null, "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Trace/lift, complete exterior/layer/Green and FF4 interfaces inherited via ccec61f8b1a236b2 and ddd197d425ff2446; exact locations and limits in Source appendix.", "journal": "Acta Numerica", "pages": "89–305", "role": "inherited_infrastructure_provenance; no additional predecessor or new theorem import", "theorem_id": "Appendix A.2,A.4; Theorems 2.10,2.15,2.19–2.21,2.27,2.31; Corollary 2.28; Lemmas 2.5–2.8", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf", "volume": 21}]
---

## statement
# Actual canonical vortex asymptotics and the complete spatial source consumer

Stage 20261014T075449Z, worker stage11r2n, round08. PHAROS.
**AUTHOR_UNVERIFIED — one whole author object, no fact submission.**
Accepted inputs: ddd197d425ff2446, a47c11bc04d476f2,
ccec61f8b1a236b2 at the interfaces audited in SOURCE_READINGS.md.
MAIN22, its scope clarification, MAIN23, and N07 are exposed advice,
not predecessors. Their used calculations are reconstructed in PROOF.md.

## 1. Fixed original setting

Fix k>0 and d in S² and p(x)=exp(ik d·x), with coefficient exactly one.
Let D_-,D_+ be nonempty bounded open subsets of R³, with path-connected
materials, connected complete compact embedded one-sided smooth walls
Gamma_-,Gamma_+, and connected own exteriors G_-,G_+. Assume
closure(D_-) is compactly contained in D_+. Their actual sound-soft
fields U_±=p+s_± solve L U_±=0 in their respective complete own exteriors,
where L=Delta+k², vanish on their whole walls, and have outgoing scattered
fields with equal complete complex FF4 far fields. Thus
s_±(R omega)=exp(ikR)F_far(omega)/(4pi R)+O(R^-2).

Put Omega=D_+ minus closure(D_-), U=U_- on G_-, rho=|U| on Omega,
and Z={U=0} in Omega. The accepted inputs identify U=U_+ on G_+ and
make U smooth on the closed shell, zero on both complete walls. Let
q=partial_nu- U and r=partial_nu+ U, with material-to-own-fluid normals
nu_±. The shell normal at Gamma_- is -nu_-. Define, off Z,

    J=Im(conjugate(U) grad U), a=|J|²/rho³, mu=rho a,
    vartheta=U/rho, theta=arg U modulo 2pi.

Set a=mu=0 on Z. In this object mu is the bounded function rho a, not
the positive-part measure appearing elsewhere. Let E be the ENTIRE
complex space {z in H_0¹(Omega):Lz=0}. Its elements are smooth up to
both walls. Put H_a=L²(Omega,a dx), with inner product linear first,
and let P_a be conditional expectation onto the closed subspace T_a
of functions of vartheta. The accepted unique minimizer is

    e_a=argmin_(e in E) ||(I-P_a)(p-e)||_a²,
    g=p-e_a, phi_a=P_a g, psi_a=g-phi_a,
    f_a=a psi_a, delta_a²=||psi_a||_a²>0.

Circle representatives of phi_a are bounded. All source pairings below
are F_a(w)=integral a psi_a conjugate(w), also for w in H_a by the
literal L²(a dx) pairing. The accepted normal equations
are F_a(E)=0 and P_a psi_a=0. Write Q_a for the orthogonal projection
of H_a onto (T_a+E)^perp; the sum is closed and psi_a=Q_a p.

Let Phi_k(x)=exp(ik|x|)/(4pi|x|), with L Phi_k=-delta_0, and let
G_-(x,y) be the complete outgoing inner-obstacle Dirichlet Green kernel.
The ORIGINAL response is

    v_a(x)=integral_Omega G_-(x,y) f_a(y)dy,
    Lv_a=-f_a, Tr_-v_a=0, v_a outgoing.

It is locally H¹ on bounded fluid truncations and continuous on G_-;
its compact-set modulus is O(h(1+|log h|)). Let t_a=Tr_+v_a,
A_a its FF4 far field, q_va its full source-defined inner conormal,
and r_va=Lambda_+^out t_a its outer conormal. These global objects are
retained throughout. A shell addition from E is only a variational
comparison and does not replace this outgoing response.

## 2. Actual regular arc and the author proposition

Suppose there is an ACTUAL compact regular interior zero arc, contained
in a slightly larger embedded tubular chart disjoint from both walls,
on which rank d(Re U,Im U)=2. Let gamma(s), s in an open interval I,
be its arclength parametrization, with smooth orthonormal normal frame
N_1,N_2 and tube X(s,y)=gamma(s)+y_1 N_1(s)+y_2 N_2(s). All assertions
are uniform on a fixed compact subinterval I_0 compactly contained in I.
Shrink the tube so its only zeros are y=0. Define

    D(s)=d_y(Re U,Im U)(s,0), G(s)=D(s)^T D(s)>0,
    v(alpha)=(cos alpha,sin alpha)^T, u(theta)=(cos theta,sin theta)^T,
    b_phi=integral_0^(2pi) phi_a(theta)u(theta)dtheta in C²,
    c(s)=|det D(s)| D(s)^(-1)b_phi/(2pi).

The dot product of c with a real normal vector is bilinear, without
complex conjugation. The following is one conditional local-source
and complete-consumer proposition, not a pair exclusion.

**A. Full actual response, at bounded phase regularity.** Put

    F_s(alpha)=det G(s)/|D(s)v(alpha)|³
       [g(gamma(s))-phi_a(arg(D(s)v(alpha)))].             (A1)

For each finite 1<=p_0<infinity,

    sup_(s in I_0) ||R f_a(X(s,Rv(.)))-F_s||_L^p_0(S¹) ->0,
    integral_0^(2pi) R f_a(X(s,Rv(alpha)))v(alpha)dalpha
                   =-|det D(s)|D(s)^(-1)b_phi+O(R).      (A2)

These statements are insensitive to null-set representative choices.
They do not assert a pointwise O(1) remainder for the source in (A1).
The ACTUAL curve trace v_C(s)=v_a(gamma(s)) is C-infinity in I, and

    v_a(X(s,y))-v_C(s)=(c(s)·y)log|y|+O(|y|)             (A3)

uniformly for s in I_0 and all normal directions. This proves a stronger
form of MAIN23's proposed little-o coefficient using only bounded phi_a.
It is not an all-H¹ curve trace theorem and does not assert that v_a
is C¹ across the arc. In fact v_a is C¹ on the PUNCTURED tube and

    grad v_a(X(s,y))=N(s)c(s)log|y|+O(1),               (A4)

uniformly, where N(s)c=c_1N_1+c_2N_2. Consequently the gradient is
locally bounded across this regular arc iff b_phi=0; in that case
v_a belongs locally to W^(1,infinity). No C¹ conclusion across the
arc follows even in that case. For every fixed z in the entire E, the same
coefficient c occurs for v_a+z. It also persists uniformly for families
bounded in E. The same b_phi is used on every actual regular arc.

**B. Evaluate the coefficient on the original canonical data.** Set
kappa=(2pi)^(-1) integral_Omega mu>0. The complete phase pushforwards
and their densities satisfy

    vartheta_*(mu dx)=kappa dtheta,
    vartheta_*(a dx)=lambda(theta)dtheta,
    lambda>=kappa/||rho||_infinity almost everywhere.     (B1)

On all regular phase charts, summed over EVERY fiber component,

    lambda(theta)=integral_(Sigma_theta) rho |grad theta| dH²,
    m_g(theta)=integral_(Sigma_theta) rho |grad theta| g dH²,
    n_g(theta)=integral_(Sigma_theta) rho²|grad theta| g dH².

Here Sigma_theta denotes this chartwise complete phase fiber; the
critical remainder has zero a and mu weight. With phi_a=m_g/lambda,
the actual covariance C_g=n_g-kappa phi_a has both first moments zero:
integral C_g exp(i theta)=integral C_g exp(-i theta)=0. Consequently

    b_phi=integral (m_g/lambda)u dtheta
         =kappa^(-1) integral_Omega mu(p-e_a)u(theta)dx. (B2)

For any real basis e_1,...,e_m spanning all of E over C, put
h_j=(I-P_a)e_j, C_ij=(h_j,h_i)_a and beta_i=(p,h_i)_a. Then C is
positive definite and e_a=sum_j(C^(-1)beta)_j e_j. This specifies
every resonance coefficient in (B2); none is set to zero.

For l=1,2 define the auxiliary free potential

    B_l(x)=integral_Omega Phi_k(x-y)mu(y)u_l(theta(y))dy.

The SAME original q/r identities U=p-S_-q in G_- and S_+r=p in all
of D_+, with S_± their free single layers, give the full comparison

    kappa b_phi,l
      =integral_Gamma+ r B_l - integral_Omega mu e_a u_l
      =integral_Gamma- q B_l + integral_Omega mu(U-e_a)u_l. (B3)

All layer pairings here are bilinear. Their difference is exactly the
shell identity for U; it is not a second restriction forcing b_phi.

**C. Whole local energy minimum, including invisible modes.** Choose
smooth eta>=0 supported in I_0, positive on a nonempty interval, and a
nonnegative smooth radial cutoff zeta equal to one near zero. Put
chi(X(s,y))=eta(s)zeta(|y|), extended by zero, with 0<=chi<=1, and

    gamma_C(s)=pi tr G(s)/sqrt(det G(s)),
    dnu_C=eta(s)gamma_C(s)ds,
    rho_epsilon=sqrt(rho²+epsilon²),
    V_epsilon=mu/(rho²+epsilon²)
       +epsilon²|grad rho|²/(rho²+epsilon²)²
       +k²epsilon²/(rho²+epsilon²),
    E_epsilon^chi(w)=integral chi rho_epsilon²|grad(w/rho_epsilon)|²,
    P_epsilon^chi(w)=integral chi V_epsilon|w|²,
    H_C={z|_C:z in E} subset L²(nu_C),
    d_C²=dist²(v_C,H_C)_L²(nu_C).

The cutoff is contained entirely in the original shell. For every
fixed z in E, both local forms on v_a+z equal
log(1/epsilon)||v_C+z|_C||²_L²(nu_C)+O(1). For each epsilon>0 the
minimum over the ENTIRE E is attained at a unique z_epsilon^loc, and

    ||z_epsilon^loc||_E=O(1),
    min_(z in E) E_epsilon^chi(v_a+z)
                     =log(1/epsilon)d_C²+O(1).          (C1)

The kernel K_C={z in E:z|_C=0 in L²(nu_C)} is retained. Its limiting
matrix is the positive definite form
integral chi rho²|grad(z/rho)|². Its positive block, not a discarded
zero block, controls all trace-invisible minimizing coefficients.

The local minimum is bounded iff d_C=0, equivalently some FIXED z in
E makes integral chi rho²|grad((v_a+z)/rho)|² finite. A nonzero c(s)
does not violate this implication: after matching the curve value,
v_a+z=O(|y|(1+|log|y||)), and its quotient contribution is integrable.
More precisely, if this fixed adjustment cancels the curve value,
its weighted quotient energy in the active tube |y|<delta is at most
C delta²(1+|log delta|²). This remains valid when b_phi is nonzero.
The whole-shell energy dominates (C1) for every epsilon-dependent E
vector. Bounded local minimizing coefficients do not bound the global
minimizers of ddd197, and its 1/epsilon asymptotic does not determine
this logarithmic coefficient.

**D. The complete original-source value of the curve obstruction.**
For h in L²(nu_C) define

    k_h(y)=integral_C conjugate(G_-(gamma(s),y))h(s)dnu_C(s),
    zeta_h=Q_a k_h,
    Y_h^in(x)=integral_Omega Phi_k(x-y)a(y)conjugate(zeta_h(y))dy.

Then k_h belongs to H_a with ||k_h||_a<=C||h||_L²(nu_C), and the
last potential has its compact-source H^-1-to-local-H¹ meaning. One
does not project the point-pole G_-(gamma(s),.) in H_a: that point
kernel need not belong to H_a. The averaged comparison is

    B_a(h):=(v_C,h)_L²(nu_C)
      =F_a(k_h)=(p,zeta_h)_a
      =integral_Gamma- q Y_h^in
      =integral_Gamma+ r Y_h^in.                        (D1)

Let h_*=v_C-Pi_(H_C)v_C. It is smooth on the active interval, lies in
H_C^perp, and

    d_C²=B_a(h_*)=(p,Q_a k_(h_*))_a
       =integral_Gamma- q Y_(h_*)^in
       =integral_Gamma+ r Y_(h_*)^in,
    0<=d_C²<=C delta_a².                               (D2)

This is the evaluated actual obstruction, not a free projected test.
It includes the case h_*=0. Nonzero Q_a k_h alone does not make its
correlation with the unchanged p nonzero.

For smooth h, also retain the outgoing and incoming LINE responses

    Z_h^out(x)=integral_C G_-(x,gamma(s))h(s)dnu_C(s),
    Z_h^in(x)=integral_C conjugate(G_-(x,gamma(s)))h(s)dnu_C(s)=k_h(x).

They are auxiliary mathematical responses, not additional measurements.
They have logarithmic line singularities; no H¹ membership across C
is asserted. Nevertheless they lie in H_a. Let t_h, q_h, and A_h be
the complete outer trace, inner conormal, and FF4 far field of Z_h^out;
its outer conormal is r_h=Lambda_+^out t_h.
Put kappa_ff=k/(16pi²), and
Y_h^out=Phi_k*(a conjugate(Q_a Z_h^out)). The full comparison is

    F_a(Z_h^out)-B_a(h)
       =-2i kappa_ff integral_S² A_a conjugate(A_h)
       =integral_Gamma- q(Y_h^out-Y_h^in)
       =integral_Gamma+ r(Y_h^out-Y_h^in),               (D3)
    integral_Gamma+ t_h conjugate(r_z)
                          =integral_C h conjugate(z|_C)dnu_C (z in E),
    <q_h,p|_Gamma->=integral_C h conjugate(p|_C)dnu_C-A_h(d).

For h=h_*, (D3) reads F_a(Z_(h_*)^out)=d_C² minus the displayed
radiation correlation. The original response still satisfies

    integral_Gamma+ t_a conjugate(r_z)=0 (all z in E),
    r_va=Lambda_+^out t_a,
    <q_va,p|_Gamma->=delta_a²-A_a(d).                   (D4)

The full signed shell reconstruction, its complete E component, both
wall returns, and every radiation term are given in PROOF §9.

## 3. Exact reach of the conclusion

(A3) resolves the analytic rough-phase obligation for this actual regular
arc. (B2)--(B3) evaluate its coefficient using the original canonical
data. (C1)--(D4) compute its local energy and whole physical consumer.
They do not supply a forced zero or nonzero value of b_phi or d_C for
an actual matching pair. In particular the positive canonical gap
does not make (D2) strictly positive, and (A3) does not prevent finite
local quotient energy when d_C=0. The normal-equation logical tests in
FAILED_TESTS.md are not physical scattering examples.

The first unpaid physical step is a new estimate or identity determining
the ORIGINAL correlation in (D2), or the outer response in (D4), from
the same pair. Even proving outer nonradiation would leave the separate
opposite-inner-return issue in ddd197. No such estimate is claimed.
If no regular interior rank-two arc exists, this conditional proposition
has no such arc to test. Other interior zero strata, regular nodal
sheets, both wall-critical configurations, general N, X, CB and SC
remain explicitly OPEN.

## proof
# Proof of the actual canonical vortex and complete-consumer proposition

N08, stage20261014T075449Z. AUTHOR_UNVERIFIED; one whole argument.
All symbols and physical hypotheses are in STATEMENT.md. No intermediate
claim in this file is represented as a verified fact.

## 1. Accepted entrance and the precise phase measure

Fact ddd197d425ff2446, A and proof §§1--4, supplies the unique canonical
minimizer, bounded phi_a and psi_a, the literal all-H¹ source functional,
the source ball estimate, the outgoing H¹ response, its continuous
representative, and its full Green formula. Its proof §1 gives E cap
T_a={0}. Therefore T_a+E=T_a orthogonal-sum (I-P_a)E is closed, and
the residual of p after projection onto this sum is exactly psi_a.
This proves the Q_a interpretation and the full real-basis Gram formula
in the statement. It does not change e_a or the source.

The amplitude identity from a47c11bc04d476f2, assertion 5, is used in
its full scope:

    L rho_tilde=a 1_Omega dx+sigma,
    sigma=2|a_R| H²|_R+|q|dS|_Gamma-+|r|dS|_Gamma+.

There is no other nodal or wall-critical measure. Here rho_tilde is the
zero extension, R denotes the regular interior zero hypersurfaces, and
a_R=partial_nR U for either local orientation of each such sheet.
The present rank-two arc has codimension two, so is not one of those
sheet measures. Away from zeros, direct complex algebra gives

    |grad U|²=|grad rho|²+mu,  0<=mu<=|grad U|²,
    div J=0,  J·grad theta=mu.                           (1.1)

We now prove, rather than import from N07, the current phase measure.
For smooth periodic H, test div J=0 with chi_epsilon(rho)H(theta),
where chi_epsilon vanishes for rho<=epsilon and is one for
rho>=2epsilon. This is a smooth compactly supported test in the shell,
away from its zero set and both zero walls. Thus

    0=integral chi_epsilon(rho)H'(theta)mu
       +integral chi_epsilon'(rho)H(theta)J·grad rho.

The second integrand is bounded in absolute value by C_H|grad U|²
on 0<rho<2epsilon, since |J|<=rho|grad U|. Its integral tends to zero
by dominated convergence. The first term converges by (1.1). Hence
the finite positive measure vartheta_*(mu dx) annihilates every
derivative of a smooth periodic function. Its nonconstant Fourier
coefficients vanish. Uniform approximation of continuous periodic
functions by trigonometric polynomials identifies the measure as
kappa dtheta, with 2pi kappa=integral mu. Rank two on the present arc
implies mu>0 on a punctured open tube, so kappa>0. Alternatively the
actual nonconstant conormal phase in ccec61f8b1a236b2 gives positivity.

If a phase set has zero mu-pushforward mass, its preimage has mu=0
almost everywhere. Since rho>0 wherever a contributes, its a mass
is also zero. Thus the a pushforward is absolutely continuous with
respect to kappa dtheta. Conversely mu<=||rho||_infinity a gives
lambda>=kappa/||rho||_infinity. The two circle measure classes agree.
Bounded representatives of phi_a are therefore bounded Lebesgue
representatives, and modifying a circle-null set does not alter the
original source or any displayed formula.

To obtain the fiber densities, cover {rho>0,|grad theta|>0} by countably
many phase submersion charts with a nonnegative partition. In each
chart use theta as one coordinate; its volume Jacobian relative to
fiber area is 1/|grad theta|. Ordinary change of variables gives
lambda, m_g, n_g in the statement, with weights respectively
rho|grad theta|, rho|grad theta|g, rho²|grad theta|g. Sum the charts
using absolute integrability. The omitted regular critical points
have a=mu=0, and Z has no volume source. No global argument or regular
fiber bundle is required. Conditional expectation against bounded
phase tests gives phi_a=m_g/lambda almost everywhere.

## 2. Exact phase coordinates pay the rough composition

Write u_1=Re U and u_2=Im U. The map

    (s,Y) -> (s,u_1(X(s,Y)),u_2(X(s,Y)))

has nonsingular differential on y=0. On a uniformly small tube its
inverse defines a smooth map Xi(s,z), z in R², satisfying

    (u_1,u_2)(Xi(s,z))=z, Xi(s,0)=gamma(s),
    partial_z Xi(s,0)=N(s)D(s)^(-1),
    partial_s Xi(s,0)=T(s),                            (2.1)

where N(s)y=y_1N_1(s)+y_2N_2(s) and T=gamma'. Compactness of I_0
gives common radii and bounds for all fixed finite derivatives. Only
interior inverse-function and Taylor formulas are used here.

Fix s_0 in I_0, abbreviate D_0=D(s_0), and identify the ambient space
with its orthonormal frame T(s_0),N_1(s_0),N_2(s_0). Define

    Psi_(s_0)(t,y)=Xi(s_0+t,D_0 y), u=(t,y).

After translation by gamma(s_0), its first derivative is the identity:

    Psi_(s_0)(u)=u+O(|u|²),
    j_(s_0)(u)=|det dPsi_(s_0)(u)|=1+O(|u|),
    U(Psi_(s_0)(t,y))=D_0 y EXACTLY.                    (2.2)

The last equality identifies a complex number with its two real
coordinates. In particular the phase function in the ACTUAL source
is exactly phi_a(arg(D_0 y)); no derivative of phi_a is taken.

Since J=u_1 grad u_2-u_2 grad u_1, its leading normal expression is
det(D_0) times a ninety-degree rotation of y. Indeed, for the real
rotation matrix R_90, D_0^T R_90 D_0=(det D_0)R_90. Consequently

    |J(Psi_(s_0)(u))|²=det(G_0)|y|²+O(|u||y|²).

All gradients in this formula are the true Cartesian gradients. Thus
curvature, variation along the arc, and the normal-frame derivatives
are already included in its remainder. Since |D_0 y| is comparable
to |y|, g(Psi_(s_0)(u))=g(gamma(s_0))+O(|u|), and phi_a is bounded,
the pushed source measure has the pointwise almost-everywhere formula

    f_a(Psi_(s_0)(u))j_(s_0)(u)
       =F_(s_0)(arg y)/|y|+E_(s_0)(u),
    |E_(s_0)(u)|<=C |u|/|y|.                           (2.3)

This is an exact-coordinate expansion of the original a source. It is
not a bounded-mu source substitution. Both p and the full e_a remain
in F_s. The constants are uniform in s_0.

For completeness, the source statements in the ORIGINAL normal
coordinates follow as well. For y=R v(alpha), the maps

    theta_R(s,alpha)=arg(U(X(s,Rv(alpha)))/R)

are circle diffeomorphisms for small R, of degree sign(det D), with
uniformly bounded inverse Jacobians. They converge in every fixed
smooth norm to theta_0=arg(D(s)v(alpha)); this follows by Taylor
expansion of U/R, which stays uniformly separated from zero. Also
R a(X(s,Rv))=det G/|Dv|³+O(R).

For any finite p_0, approximate the bounded phi_a in L^p_0(S¹) by a
smooth circle function. Pullback by theta_R and theta_0 has uniformly
bounded L^p_0 norm. For the smooth approximant the two compositions
differ by O(R), uniformly in s. First choose the approximant and
then let R decrease to zero. This proves the L^p_0 limit in (A2).
It supplies no pointwise source remainder for an arbitrary bounded
phi_a.

There is a better bound for the first MOMENT. Change variables from
alpha to theta_R in its phi_a term. The inverse diffeomorphism and
all the other factors are smooth in R; their weights differ from
their R=0 values by O(R) in sup norm. The bounded phase factor then
gives an O(R) integral error. The g term has the same bound by smooth
Taylor expansion. At R=0 put u(theta)=D v/|Dv|. With the absolute
Jacobian, valid for either determinant sign,

    |dalpha|=|Dv|²/|det D| dtheta,
    [det G/|Dv|³]v |dalpha|=|det D|D^(-1)u(theta)dtheta.

The g(gamma(s)) contribution vanishes because integral u=0. Hence

    M(s):=integral_0^(2pi)F_s(alpha)v(alpha)dalpha
                         =-|det D|D^(-1)b_phi.         (2.4)

The same calculation with a fixed smooth angular weight gives a
uniform O(R) weak angular error. It does not require a modulus of
continuity of phi_a.

## 3. Full potential increments, with all geometric errors estimated

We prove (A3) directly from the actual outgoing potential. The
Dirichlet correction to Phi_k*f_a is homogeneous and smooth on a
neighborhood of the compact arc, by ddd197 proof §3 and the accepted
interior regularity. It contributes O(|y|) to the increment. The
kernel Phi_k-N_0, where N_0(x)=1/(4pi|x|), has bounded first
derivatives on any fixed punctured ball and their absolute bounds
extend to its center. It too contributes O(|y|), since f_a is L¹.

Fix a uniform small delta>0 and use the chart (2.2) on |u|<delta.
The portion of the source outside its image is a fixed positive
distance from gamma(s_0) for small target increments, uniformly in
s_0; its potential increment is O(|y|). A sharp cutoff at |u|=delta
causes no difficulty: only its integral, not its derivatives, is used.

Here is the required near-field estimate. The measure
|y|^(-1)dt dy in R times R² satisfies, for every center and radius b,

    integral_(B_b) |y|^(-1)dt dy<=C b².                (3.1)

Indeed the t interval has length at most 2b. A transverse disk whose
center is at distance at most 2b from zero is contained in the disk
of radius 3b, with integral of 1/|y| at most 6pi b. If its center is
farther away, 1/|y|<=1/b and its area is pi b². These bounds prove
(3.1). A uniformly bilipschitz change of variables preserves such a
bound. Layer integration then gives

    integral_(|x-z|<b) |x-z|^(-1)d|f|(z)<=C b          (3.2)

for either the model measure or the actual local source bounded by it.

Let h=N(s_0)y be the target increment and b=|h|. On |u|<=A b, for
one fixed sufficiently large A, both potential increments (actual and
model) have absolute value O(b), by (3.2), enlarging the target balls
by fixed factors. This includes the region close to the displaced
target. No derivative of the potential is used there.

On A b<|u|<delta, the whole target segment and both points u,Psi(u)
stay at distances comparable to |u|. Taylor's formula for the Newton
kernel, (2.2), and (2.3) give respectively

    |[N_0(h-Psi(u))-N_0(-Psi(u))]
          -[N_0(h-u)-N_0(-u)]|<=C b/|u|,
    |N_0(h-Psi(u))-N_0(-Psi(u))|<=C b/|u|²,
    |N_0(h-u)-N_0(-u)-h·u/(4pi|u|³)|<=C b²/|u|³.

The first bound follows by integrating the gradient-kernel difference
along the target segment: its bound is
C|Psi(u)-u|/|u|³<=C/|u|. Multiplying the first bound by C/|y|, or
the second by the error C|u|/|y| from (2.3), gives an integrable
O(b) contribution, because

    integral_(A b<|u|<delta) du/(|u||y|)<=C delta.

The third error against C/|y| is bounded by
C b² integral_(A b)^delta R^(-2)dR=O(b). Thus the ONLY logarithmic
term is

    h·integral_(A b<|u|<delta)
                u F_(s_0)(arg y)/(4pi|u|³|y|)du.       (3.3)

Write u=R(cos beta T+sin beta v(alpha)), 0<beta<pi. The t component
in (3.3) has angular factor integral_0^pi cos beta dbeta=0. The
normal component has factor integral_0^pi sin beta dbeta=2. Therefore
the integral's normal component is

    [M(s_0)/(2pi)] log(delta/(A b)).                    (3.4)

Substitute (2.4), and absorb the fixed log(delta/A) times h into O(b).
Equations (3.3)--(3.4) give

    v_a(X(s_0,y))-v_a(gamma(s_0))
          =[|det D_0|D_0^(-1)b_phi·y/(2pi)]log|y|+O(|y|).

Every estimate is uniform for s_0 in I_0 and for all normal directions.
This includes all curved and longitudinal terms and the actual smooth
outgoing correction. It proves (A3) without asserting a pointwise
gradient estimate for v_a or differentiating phi_a.

The same local comparison proves the sharper GRADIENT statement,
without assuming C¹ regularity at the curve. At a point off C the
source is locally bounded, because a<=C/dist(.,C) and psi_a is bounded.
The absolute gradient kernel is locally integrable against a bounded
density. Splitting its integral into a small ball and its complement
shows that its convolution is continuous there: the small-ball bound
is C times its radius, and the separated part converges by domination.
The distributional first derivative is this continuous integral, so
the potential, and hence v_a, is C¹ on the punctured tube.

At x=X(s_0,y), b=|y|, the contribution to the gradient from the
coordinate region |u|<A b is uniformly O(1). Distance from x to the
curve is comparable to b in the fixed embedded tube. Choose a fixed
small c_0>0 accordingly. Inside |x-z|<c_0 b, the source is bounded
by C/b, since the distance of z to the curve stays bounded below by
a fixed positive multiple of b. Its inverse-square kernel integral
is O(1). In the remaining part, |x-z|>=c_0 b and
the source mass is O(b²) by (3.1), again giving O(1). The model
source obeys the same two bounds, with distance to its straight axis.

On A b<|u|<delta the gradient-kernel change under Psi is at most
C/|u|, while the source error in (2.3) is integrated against
C/|u|². Both give the finite bound
C integral du/(|u||y|). Replacing the remaining model gradient
by u/(4pi|u|³) costs
C b integral_(A b)^delta R^(-2)dR=O(1).
Its leading integral is exactly the vector in (3.4), with zero
tangential component. Restoring the ambient normal frame yields

    grad v_a(X(s,y))=N(s)c(s)log|y|+O(1).               (3.5)

The smooth outgoing correction and the difference Phi_k-N_0 have
bounded gradients and are included in O(1). All bounds are uniform.
If b_phi=0, the weak H¹ gradient is bounded almost everywhere near
the arc, so v_a is locally W^(1,infinity). If b_phi!=0, uniform
invertibility of D on the compact arc makes |c(s)| bounded below
by a positive multiple of |b_phi|; (3.5) then precludes an essentially
bounded gradient on any neighborhood of an active subarc. This is
the asserted exact bounded-gradient criterion, not a C¹ assertion
through the curve.

Adding a fixed smooth E function changes the increment by O(|y|).
Finite-dimensional smooth norm equivalence makes this uniform for
bounded E families. This proves the assertion about all fixed and
bounded resonance comparisons. It does not treat an unbounded global
minimizing family as bounded.

## 4. Smoothness along the actual curve, without a general curve trace

Use the exact coordinates Xi(s,z) from (2.1), keeping z itself fixed
instead of rotating its phase as s varies. In these coordinates the
source density times volume Jacobian is a bounded angular function
phi_a(arg z) multiplied by smooth coefficients with size O(1/|z|),
plus the smooth g term with the same bound. Every derivative in s
has that same bound; this is because J is linear in z times smooth
gradients, and no s derivative hits phi_a(arg z).

Choose a smooth cutoff chi_0(t,z) supported in a small coordinate box,
equal to one near zero. The local potential restricted to the curve
is the integral over fixed (t,z) of

    chi_0(t,z) Phi_k(gamma(s)-Xi(s+t,z))
      f_a(Xi(s+t,z)) |det dXi(s+t,z)|.                 (4.1)

Let R_0=(t²+|z|²)^(1/2). The kernel distance is comparable to R_0.
For every integer j>=1,

    partial_s^j[gamma(s)-Xi(s+t,z)]=O(R_0),

because this expression vanishes at (t,z)=(0,0). Repeated chain
rules therefore bound every s derivative of the kernel in (4.1) by
C_j/R_0: an order-l kernel derivative is O(R_0^(-1-l)), and its l
argument derivatives each supply O(R_0). The differentiated integrand
is bounded by C_j/(R_0|z|). This is integrable in dt dz; in polar
normal coordinates the potentially singular integral is bounded by
C integral_0^delta integral_(-delta)^delta
(t²+r_0²)^(-1/2)dt dr_0<infinity.

Dominated differentiation at every finite order proves smoothness of
(4.1). The complementary cutoff depends smoothly on s and vanishes
on a common neighborhood of the target; all its differentiated kernels
are separated from their poles and integrate against the fixed L¹
source. Its contribution is smooth. The complete outgoing correction
is already smooth there. Hence v_C is C-infinity locally on I.

This special-source conclusion is stronger than the accepted continuous
curve value. It has not been obtained by restricting an arbitrary H¹
function to a codimension-two set.

## 5. The coefficient's actual coarea and both-wall source evaluation

Let C_g=n_g-kappa phi_a. The coarea calculation in §1 gives

    C_g(theta)dtheta=vartheta_*(mu psi_a dx).

Both U and conjugate(U) belong to the FULL E. The two normal equations
are therefore

    0=F_a(U)=integral C_g(theta)exp(-i theta)dtheta,
    0=F_a(conjugate U)=integral C_g(theta)exp(i theta)dtheta.

Their sum and difference give integral C_g u=0. Since kappa>0,

    b_phi=kappa^(-1)integral n_g(theta)u(theta)dtheta
          =kappa^(-1)integral mu(p-e_a)u(theta).         (5.1)

This does not replace the a-conditional expectation by the mu one:
their full difference is exactly C_g, whose first moments alone vanish
by these two equations. All the other E normal equations remain in
the Gram formula for e_a. In particular (5.1) does not discard the
term integral mu e_a u or claim it is orthogonal under a different
weight.

The density mu u_l is bounded, supported in the closed shell. Thus
B_l=Phi_k*(mu u_l) is an absolutely convergent free potential, with
the usual smooth behavior on separated sets. Use the ACCEPTED
identities from a47c11bc04d476f2, assertion 1:

    p=S_+r throughout D_+,
    p=U+S_-q throughout G_-.

Substitute them, separately, in (5.1). Fubini is justified by
integrability of 1/|x-y| on each complete smooth wall and boundedness
of mu u_l. This proves precisely (B3). The difference of its two
right sides is

    integral_Omega mu u_l(S_+r-S_-q-U)=0.              (5.2)

Equation (5.2) is identically the original shell Green relation. There
is no remaining signed term whose vanishing would force b_phi.
The entire p-e_a in (5.1) and the two complete wall densities are
essential to this comparison.

## 6. Reconstruct the complete local logarithmic energy, at actual regularity

We prove the local comparison internally, with the explicit continuity
hypothesis in MAIN22_SCOPE_CLARIFICATION. More generally in this section
w is bounded and continuous near the compact arc, is H¹ on the tube,
and obeys |w(X(s,y))-w_C(s)|<=C |y|(1+|log|y||). The actual v_a
and every fixed smooth E addition satisfy these assumptions.

For y=R v(alpha), put g_0(s,alpha)=v^T G(s)v. Taylor expansion in the
TRUE tubular metric and Jacobian gives uniformly

    rho²=R²g_0+O(R³),
    |grad rho|²=(v^T G²v)/g_0+O(R),
    mu=det G/g_0+O(R), dV=(1+O(R))ds R dR dalpha.       (6.1)

Tangential derivatives of U vanish on the curve and are O(R); metric
and frame corrections contribute O(R) to the scalar quantities shown.
The third identity follows from |grad U|²=tr G+O(R), (1.1), and
(tr G)G-G²=(det G)Id. Uniform ellipticity makes rho²+epsilon²
comparable to R²+epsilon².

In V_epsilon, the core term with numerator epsilon²|grad rho|² has
bounded transverse integral, since
integral_0^R0 epsilon² R/(R²+epsilon²)² dR<=1/2.
The k² term is also uniformly integrable. Errors in (6.1), the volume
Jacobian, and the denominator in the first term have radial majorants
bounded by constants times R²/(R²+epsilon²) and
R^4/(R²+epsilon²)². They have uniformly bounded integrals on a fixed
radius interval. Replacing |w(s,y)|² by |w_C(s)|² costs a uniformly
bounded integral with majorant
C R²(1+|log R|)/(R²+epsilon²). The radial cutoff away from zero
is uniformly regular. No C¹ bound on w is used.

The remaining leading radial integral is

    integral_0^R0 [det G/g_0] R/(R²g_0+epsilon²)dR
              =det G/g_0² log(1/epsilon)+O(1).          (6.2)

For positive eigenvalues lambda_1,lambda_2 of G, direct angular
integration gives

    integral_0^(2pi) det G/(v^T Gv)² dalpha
                     =pi(lambda_1+lambda_2)/sqrt(lambda_1 lambda_2).

For example split into quadrants, set t=tan alpha and then
t=sqrt(lambda_1/lambda_2)u; the required integrals of
(1+u²)^(-2) and u²(1+u²)^(-2) over [0,infinity) both equal pi/4.
This proves the stated P_epsilon^chi expansion, including the entire
filled core. This fixed-vector coefficient is the known MAIN07/N02
coefficient; its repetition is only a carrying calculation.

For each fixed epsilon, weak integration by parts yields

    E_epsilon^chi(w)-P_epsilon^chi(w)
      =integral chi(|grad w|²-k²|w|²)
          +integral |w|² grad chi·grad log rho_epsilon. (6.3)

It follows first for smooth w by expanding the square and then for
H¹ w by approximation; rho_epsilon is smooth and positive. There
are no wall or tube-boundary terms, since chi is compactly supported.
On the radial transition annulus all coefficients are regular. Where
the radial cutoff is one, grad chi is the lifted derivative of eta.
The tubular metric gives grad s·grad rho=O(R). Hence its product
with rho/(rho²+epsilon²) is bounded by C R²/(R²+epsilon²).
Thus the second integral in (6.3) is uniformly bounded. The first
is finite by H¹. This proves the E_epsilon^chi expansion as well.

Polarization gives the corresponding expansion for the full energy
matrix and its column against w in ANY fixed basis of the entire E.
The O(1) statements concern the full form (6.3), not just its most
singular potential term.

## 7. Invisible block, actual epsilon-dependent minimizers, and finite energy

Let K_C be the kernel of the curve trace on E and choose any fixed
Hilbert complement H. For z in K_C, continuity of its trace gives
z(s,0)=0 wherever eta(s)>0. Taylor's formula and finite-dimensional
smooth estimates imply |z(s,y)|<=C||z||_E R there. Elsewhere the
integrals carry zero eta. Since |grad log rho_epsilon|<=C/R, both
grad z and z grad log rho_epsilon are uniformly bounded on the
active tube, for bounded z in K_C. Dominated convergence gives

    E_epsilon^chi|_(K_C) -> B_0,
    B_0(z,z)=integral chi rho²|grad(z/rho)|².            (7.1)

The convergence is as matrices in a fixed basis. B_0 is positive
definite. If it vanished on z, z/rho would be constant on a connected
punctured open subtube where chi>0. On that tube mu>0 by (6.1),
so Lrho=a>0, while Lz=0. The constant must be zero. Thus z vanishes
on an open set and then on the connected shell by the accepted
interior continuation. Shell connectedness follows also from the
path-to-the-connected-outer-collar argument in ddd197 proof §0.
This proves positive definiteness without a sign assumption on the
shell Helmholtz form.

For every epsilon>0 the entire E energy matrix is positive definite:
zero energy would imply z=c rho_epsilon on such an open subtube,
and Lrho_epsilon=rho_epsilon V_epsilon>0 because k>0 and epsilon>0.
Again c=0 and continuation gives z=0. Thus its minimizer exists and
is unique for each epsilon.

Let ell=log(1/epsilon). In the decomposition E=H direct-sum K_C,
the complete matrix, column and scalar term have the form

    M_epsilon=[[ell G_H+O(1), O(1)], [O(1), B_epsilon]],
    b_epsilon=[ell b_H+O(1), O(1)]^T,
    c_epsilon=ell||w_C||²+O(1),
    B_epsilon ->B_0>0,  G_H>0.                         (7.2)

Here G_H is the entire trace Gram on H. All off-diagonal blocks and
the invisible column are retained, and bounded by §6. Eliminate the
K_C block using its uniformly bounded inverse. The Schur matrix is
ell G_H+O(1), with inverse ell^(-1)G_H^(-1)+O(ell^(-2)). The visible
minimizing coefficients tend to -G_H^(-1)b_H and are bounded. Their
equation in the K_C block then bounds every invisible coefficient.
Substitution gives

    min_E E_epsilon^chi(w+z)
      =ell[||w_C||²-b_H^*G_H^(-1)b_H]+O(1).            (7.3)

The bracket is precisely dist²(w_C,H_C). Empty H or empty K_C is
handled by deleting only the corresponding empty matrix, not by
an invertibility assumption on the full trace Gram. In a full real
basis of E this bracket is equivalently c-b^*G_C^dagger b, with
G_C the positive semidefinite full curve Gram and its pseudoinverse
zero on its kernel. This proves (C1) for the ACTUAL epsilon-dependent
minimizers, not by exchanging a fixed-vector limit and a minimum.

If the distance is zero, some fixed z in E cancels the curve value.
Then w+z=O(R(1+|log R|)), grad(w+z) is L², and
(w+z)grad log rho=O(1+|log R|), which is square-integrable in the
normal disk. The unregularized quotient energy is finite and its
regularized counterparts are uniformly bounded. Conversely if a
fixed w+z has nonzero curve trace on a set of positive nu_C measure,
its continuity gives a smaller active interval with nonzero trace.
There |grad log rho|>=c/R and |w+z| is bounded below for small R.
Thus (w+z)grad log rho is not L²; since grad(w+z) is L², their
difference cannot be L². The quotient energy is infinite. These
arguments prove the claimed equivalences.

In particular the term (c·y)log|y| in (A3) is compatible with finite
quotient energy AFTER the value is canceled. The argument uses the
accepted H¹ gradient, not a differentiated O(|y|) remainder. The
positive coefficient in (7.3) is the curve VALUE distance, not |c|².

There is also a quantitative small-tube version for the ACTUAL source.
When a fixed z cancels the value, (A3) and (3.5) give
|v_a+z|<=C R(1+|log R|), |grad(v_a+z)|<=C(1+|log R|).
With |grad log rho|<=C/R, the integrand of its weighted quotient
energy is bounded by C(1+|log R|²). Integrating R dR over [0,delta]
proves the bound C delta²(1+|log delta|²) in the statement. Thus
even the actual nonzero logarithmic derivative contributes a finite
amount tending to zero on shrinking tubes once the value is matched.

Finally E_epsilon(w)>=E_epsilon^chi(w) for every w because 0<=chi<=1.
Taking infima retains this inequality for all global epsilon-dependent
E families. This transfers the local lower cost but supplies no
global upper bound and no boundedness of the global minimizing
coefficients. The accepted global 1/epsilon cost contains both walls
and all regular sheets, and is unchanged by this logarithmic analysis.

## 8. The actual averaged curve Green functional and its q/r value

First separate the actual local singularity from the global value
WITHOUT replacing the source. Choose an arc cutoff equal to one on
I_0 and a transverse cutoff equal to one for R<delta and zero for
R>2delta. Denote their product by chi_delta. The exact linear split is

    v_a=v_delta^near+v_delta^far,
    v_delta^near=R_out(chi_delta f_a),
    v_delta^far=R_out((1-chi_delta)f_a).                (8.0)

Both terms retain the full outgoing zero-inner-wall correction, and
they are added back exactly. They are auxiliary portions of the same
source, not a new canonical residual or physical incident field.
For every fixed delta the far term is homogeneous and smooth near
the active arc. The near term carries the ENTIRE coefficient c in
(A3) and (3.5), since its source agrees with f_a in a neighborhood
of that arc. Its mass is O(delta), and its curve value obeys

    sup_(s in I_0)|v_delta^near(gamma(s))|
                       <=C delta(1+|log delta|).      (8.0a)

Indeed the local free-potential bound is
C integral_0^(2delta) integral_(-L)^L
(t²+R²)^(-1/2)dt dR, with the factor R in volume canceled by a<=C/R.
This is the stated bound. Its complete inner-wall data and all their
fixed derivatives are O(delta) by separation; the accepted outgoing
correction is therefore O(delta) on the compact curve. This proves
(8.0a) with the correction included.

Thus the actual trace is the limit of these smooth far contributions,
while the full logarithmic derivative remains in a near contribution
whose curve value tends to zero. This is a quantified analytic
separation of the two quantities for the SAME actual source. It does
not choose or prescribe the actual trace, nor assert physical
independence by constructing different matching pairs.

An individual point-pole cannot be projected in H_a without checking
its domain. At a point on this regular arc its singular square behaves
like |x-y|^(-2), while a is comparable to the inverse distance to the
curve. Spherical integration gives a logarithmic divergence of its
H_a norm. We therefore use the FULL curve average k_h, not a formal
point evaluation in H_a.

The kernel decomposition in ddd197 proof §3 gives, uniformly for the
target on the compact curve and the source in the closed shell,

    |G_-(gamma(s),y)|<=C(1+|gamma(s)-y|^(-1)).           (8.1)

The smooth correction is bounded because the target curve is separated
from the inner wall. On a slightly larger regular tube, a(y)<=C/R,
where R is normal distance to its curve. Choose a positive function
w_0(y) equal to 1+|log R| on a sufficiently small tube and bounded
away from it. Elementary one-dimensional integration along the curve
and the smooth bounded density of nu_C give

    integral_C |G_-(gamma(s),y)|dnu_C(s)<=C w_0(y),
    sup_s integral_Omega a(y)|G_-(gamma(s),y)|w_0(y)dy<=C. (8.2)

For the second bound, the only singular part is bounded in coordinates
by a constant times

    integral_0^delta (1+|log R|)
       integral_(-delta)^delta [(t²+R²)^(-1/2)+1]dt dR,

which is finite because its inner integral is O(1+|log R|).
The remaining source is separated from the pole and a is L¹.
All bounds are uniform up to the ends of the weighted support, which
lies strictly inside the larger chart.

Weighted Cauchy--Schwarz followed by (8.2) proves

    |k_h(y)|²<=C w_0(y)
                     integral_C |G_-(gamma(s),y)||h(s)|²dnu_C(s),
    ||k_h||_a<=C||h||_L²(nu_C).                        (8.3)

The same positive-kernel bound with |h| proves absolute integrability
of the double integral against a|psi_a|. Thus Fubini in the LITERAL
accepted formula for v_a gives

    (v_C,h)=integral a psi_a conjugate(k_h)=F_a(k_h).

Since Q_a is self-adjoint and psi_a=Q_a p, this equals
(p,Q_a k_h)_a. Put zeta_h=Q_a k_h. It is orthogonal to every phase
function and every element of the complete E. In particular
(U,zeta_h)_a=0. The original identities therefore give

    (p,zeta_h)_a=(p-U,zeta_h)_a
      =(S_-q,zeta_h)_a=(S_+r,zeta_h)_a.                 (8.4)

The source a conjugate(zeta_h), zero extended, is in compactly
supported H^-1: for any H¹ test, weighted Cauchy--Schwarz and ddd197's
H¹-to-H_a trace bound give its dual norm. The free potential Y_h^in
has the local-H¹ meaning proved by that fact's truncated Fourier
kernel construction. Its trace pairings in (8.4) also equal the
absolutely convergent iterated free-kernel integrals. Indeed a smooth
compact wall has uniformly bounded integral of 1/|x-y| over its
surface, including for y on that surface, and
integral a|zeta_h|<=||1||_a||zeta_h||_a. Integrating the wall variable
first proves absolute integrability. Approximation of zeta_h by bounded
H_a functions gives both the literal iterated integral and the H¹
trace pairing, with the same limit. This proves (D1) at full scope.

The two original-wall expressions in (D1) have exact difference

    integral a(S_+r-S_-q)conjugate(zeta_h)
                         =(U,zeta_h)_a=0.             (8.5)

Thus comparing the WHOLE two sources does not create a new independent
vanishing condition. Neither wall density has been prescribed freely.
There is no missing material PDE continuation in (8.4): S_+r=p is
the accepted layer-potential identity throughout D_+.

Now choose the actual h_*=v_C-Pi_(H_C)v_C. By §4 and smoothness of E,
it is smooth on the curve interval. Orthogonal projection gives

    (v_C,h_*)=||h_*||²=d_C².

Inserting this ACTUAL h in (8.4) proves the full source value (D2).
For any h, (8.3) gives |(v_C,h)|<=C delta_a||h||. Taking the
supremum over unit h gives ||v_C||<=C delta_a and hence
0<=d_C²<=C delta_a². This is an upper estimate in the direction
already supplied by source continuity, not an implication that d_C
is positive or zero. A nonzero projected representer has only a
nonzero norm; its particular correlation with Q_a p remains (D1).

## 9. Complete line-response, radiation, original returns, and all resonances

For smooth h put sigma_h(s)=eta(s)gamma_C(s)h(s), a smooth compactly
supported line density. The incoming/outgoing Green integrals in (D3)
are ordinary integrals off C. Their singularity is bounded by
C(1+|log R|) near the curve. By a<=C/R and dV comparable to R dR ds
dalpha, they belong to H_a. They are not asserted to be H¹ across
the curve. Green symmetry identifies Z_h^in with k_h exactly.

Here is a direct regularization justifying every comparison with these
line fields. In the original tube choose a smooth unit-integral
nonnegative normal bump m supported in the unit disk, and define the
smooth compact volume source

    f_(h,epsilon)(X(s,y))
       =sigma_h(s)epsilon^(-2)m(y/epsilon)/j_X(s,y),

where j_X is the true tubular volume Jacobian. The density is extended
by zero and epsilon is sufficiently small. It converges to h nu_C as
a distribution and on every continuous test near the compact arc.
Let Z_(h,epsilon)^out and Z_(h,epsilon)^in be its complete outgoing
and incoming zero-inner-wall responses.

Off C these potentials converge pointwise and smoothly on separated
compact sets. They converge also in H_a. To check the latter, integrate
the absolute Newton kernel first along s. The resulting normal kernel
is bounded by C(1+log_+(1/|y-y'|)). Averaging it over |y'|<=epsilon
with the normalized bump is bounded by
C(1+log_+(1/(R+epsilon))), up to a fixed constant. For R>=2epsilon
this follows by separation. For R<2epsilon it follows by scaling the
normal logarithmic integral, whose remainder is uniformly bounded.
In either case it is bounded by C(1+|log R|). The outgoing correction
is uniformly bounded on the tube, since its inner-wall data are
separated from the line and converge smoothly there. Thus the square
majorant is integrable against a dx. Dominated convergence proves
H_a convergence. Boundary traces and conormals on both physical walls
converge smoothly by separation, the complete exterior solution map,
and accepted boundary regularity. The FF4 far fields converge as well,
for example by first taking smooth convergence on a separated sphere
and then its bounded far-field map.

For each positive epsilon both volume responses are H¹, so the full
Green law with v_a is legitimate. Incoming reciprocity, or direct
Fubini using Green symmetry, says

    F_a(Z_(h,epsilon)^in)
           =integral v_a conjugate(f_(h,epsilon)).

The right side converges to B_a(h) by continuity of v_a. Green's
second identity on the complete fluid truncated at a distant sphere,
with zero inner values, gives

    -F_a(Z_(h,epsilon)^out)
         +integral v_a conjugate(f_(h,epsilon))
       =2i kappa_ff integral_S² A_a conjugate(A_(h,epsilon)).

The sign follows from the boundary integrand
partial_R v_a conjugate(Z)-v_a partial_R conjugate(Z). For outgoing
FF4 fields its limit is 2ik/(16pi²) times their far-field pairing.
Pass to the limit using the H_a convergence and the convergence just
proved. This gives EXACTLY the first equality in (D3):

    F_a(Z_h^out)=B_a(h)-2i kappa_ff(A_a,A_h)_L²(S²).     (9.1)

No H¹ test against a logarithmic line field and no undefined line
energy was used. The physical outgoing correction is part of each
field in (9.1). Replacing Z_h^in by Z_h^out in (8.4) proves the two
complete q/r versions of F_a(Z_h^out). Their difference from (D1)
is exactly the retained radiation correlation in (D3).

Apply the usual full shell Green law to the same smooth approximants
and a fixed z in the ENTIRE E. Passage to the limit yields

    integral_Gamma+ t_h conjugate(r_z)
                      =integral_C h conjugate(z|_C)dnu_C. (9.2)

For general h the right side is not zero. For h=h_* it is zero for
ALL z by the defined curve projection, not by removing those modes.
The original plane return follows by zero extension into D_- for the
smooth approximants, with its material-normal source sign, and passage
to the limit:

    L Z_h^0=-h nu_C+q_h delta_Gamma-,
    Z_h^0=Phi_k*(h nu_C)-S_-q_h,
    <q_h,p|_Gamma->=integral_C h conjugate(p|_C)dnu_C-A_h(d). (9.3)

The same accepted calculation for the original v_a is

    <q_va,p|_Gamma->=delta_a²-A_a(d),
    integral_Gamma+ t_a conjugate(r_z)=0 (every z in E),
    r_va=Lambda_+^out t_a.                              (9.4)

These are the full original-plane returns, not only local moments.
In particular the inner conormal is not zero just because the inner
value is zero.

For clarity also retain the complete shell reconstruction from ddd197
proof §4. Let (e_n,lambda_n) be the complete real orthonormal Dirichlet
Laplace eigenbasis, with every multiplicity and with I_E={n:lambda_n=k²}.
Put f_n=F_a(e_n). Then f_n=0 on I_E, while

    w_D=sum_(n notin I_E) f_n e_n/(lambda_n-k²) in H_0¹(Omega),
    v_a=w_D+h_(t_a)+e_v, e_v in the ENTIRE E.            (9.5)

The series convergence is the dual energy estimate
sum |f_n|²/lambda_n<infinity, and
lambda_n²/(lambda_n-k²)² is bounded off I_E. In particular every
negative denominator lambda_n-k² below resonance is retained. The
homogeneous field h_(t_a) is orthogonal to E and has traces (0,t_a).
Explicitly choose a bounded H¹ lift ell of those traces, put
H_ell(w)=Q(ell,w) on H_0¹, and write

    h_(t_a)=ell-R_D H_ell-Pi_E ell,

where R_D is that complete reduced inverse. Compatibility follows
from all the outer conditions in (9.4). The actual outgoing coupling
retains the conormals

    q_va=q_(w_D)+q_(h_(t_a))+q_(e_v),
    r_(w_D)+r_(h_(t_a))+r_(e_v)=Lambda_+^out t_a.       (9.6)

Neither e_v nor t_a is chosen freely or set to zero. Interior
regularity makes h_(t_a) smooth on the tube; w_D has a continuous
curve value through the IDENTITY w_D=v_a-h_(t_a)-e_v. We do NOT
restrict the H¹ series in (9.5) term by term to the curve. That would
require an unavailable general curve trace theorem.

Thus for every smooth h the reverse line work explicitly retains

    B_a(h)=(w_D|_C,h)+(h_(t_a)|_C,h)
                     +sum_(n in I_E)(v_a,e_n)_L² (e_n|_C,h). (9.7)

For h_* the final sum vanishes by its actual trace orthogonality.
For arbitrary h it remains. The full resonance projection is also
retained inside Q_a Z_h^in and Q_a Z_h^out. This is the exact finite
sector, not a two-mode approximation.

Finally a variational shell shift by z in E has zero-extension source
q_z delta_Gamma- minus r_z delta_Gamma+. It is not the original
outgoing response to f_a. Thus the minimization in §7 cannot be used
to discard any of (9.1)--(9.6). The globally accepted regulator
identity retains the regular-sheet trace distance and the complete
outer term integral_Gamma+ |r||t_a|² at scale 1/epsilon. The local
curve cost at scale log(1/epsilon) neither changes nor bounds those
terms from above.

## 10. Whole consumer and first unpaid physical step

The new analytic conclusion is the ACTUAL coefficient (A3), together
with smoothness of the special-source trace along a regular arc. Its
canonical value is (5.1), and the two original sources give (B3)
with the exact cancellation (5.2). Those computations leave the
value of b_phi unresolved; they do not permit setting e_a to zero.

The independent local energy variable is d_C, the value-distance,
whose complete ORIGINAL-source evaluation is (D2). Choosing the
actual h_* rather than an arbitrary test, the outgoing comparison
has been fully reduced to

    F_a(Z_(h_*)^out)
       =d_C²-2i kappa_ff integral_S² A_a conjugate(A_(h_*)). (10.1)

Both complete wall expressions give this same quantity. Neither an
upper sign for its real part nor a zero radiation correlation follows
from the established normal equations. The positive upper estimate
d_C²<=C delta_a² also cannot supply a strict lower estimate or a
vanishing result. The explicit algebraic tests in FAILED_TESTS.md
separate these inferences from the unproved physical statements.

If d_C=0 then §7 constructs a fixed E adjustment with finite LOCAL
quotient energy, even in the presence of a nonzero r log r term.
If d_C>0 then every E adjustment has the stated logarithmic cost,
which is still compatible with the accepted global 1/epsilon law.
Neither case presently conflicts with the original outgoing problem.

The first unpaid physical implication is control of the actual
correlation (p,Q_a k_(h_*))_a in (D2), or of the full original outer
trace t_a in (9.4), by a new consequence of this same q/r pair. A
nonzero projected representer, the local coefficient, or current
conservation alone does not supply it. Even outer nonradiation would
leave the positive inner return delta_a² requiring a separate opposite
source estimate. No forced existence of a regular vortex arc or
coverage of other nodal/wall strata is proved. General N/X/CB/SC
remain independently OPEN.
## Source appendix for the whole N09 submission

This appendix supplies precise standard-source statements and applicability
checks for the unchanged N08 argument in §§1–10. It changes none of the
statement's hypotheses or conclusions. Historical AUTHOR_UNVERIFIED and
no-submission prose describes preparation; only the native terminal receipt
and graph determine acceptance. MAIN22–28, N07, and review opinions are not
mathematical premises. References in the preserved body to author comparison
files identify provenance or failed-inference discussions, not omitted
proof obligations.

### Accepted interfaces and direct edges

The direct predecessors are exactly ddd197d425ff2446,
a47c11bc04d476f2, and ccec61f8b1a236b2.

- ddd197d425ff2446, assertion A and proof §§0–4, gives the canonical
  residual, E intersection T_a={0}, bounded phase representative, literal
  all-H¹ source and weighted embedding, compact H^-1 potential, the
  symmetric outgoing Green integral, special continuous representative,
  source-defined conormals, and the complete signed reduced inverse.
  Its assertions B–D and proof §11 supply the global cost and original
  inner-plane return. No new global-minimizer bound is inferred.
- a47c11bc04d476f2, assertions 1 and 5 and proof §§0.3,9.1–9.3, supplies
  both original layer identities, the complete amplitude/nodal/two-wall
  distribution, and energy completeness of the entire real Dirichlet
  basis. The function mu=rho a here is not its positive-part measure.
- ccec61f8b1a236b2, proof §§0.1–0.2,0.5 and the Green-symmetry argument
  in §2, supplies trace/lift, own-fluid interior and boundary regularity,
  continuation, the complete outgoing exterior map, Green symmetry,
  far-field mapping, and the FF4 convention. Its shape-variation results
  are not used.

In proof §9, explicitly,
Q(v,w)=integral_Omega(grad v dot grad conjugate(w)-k²v conjugate(w)).
Pi_E is the L²(Omega) orthogonal projection onto the entire E.
R_D is the compatible reduced inverse with all coefficients
F(e_n)/(lambda_n-k²), n notin I_E, as in (9.5). Any norm on the
finite-dimensional E can serve as ||.||_E.

### Direct standard input G2015: inverse coordinates

Janko Gravner, *Notes on inverse functions*, Math 125B, Winter 2015,
Theorem 1 and proof on pp.1–4:
https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf .

For an open A subset R^n, a C^r map F:A->R^n (r>=1), and
det DF(x_0)!=0, there are open neighborhoods on which F is bijective
with C^r inverse; D(F^-1)(F(x))=(DF(x))^-1.

Here F(s,y)=(s,Re U(X(s,y)),Im U(X(s,y))) is smooth on an open
fluid chart, and its derivative on the arc has determinant det D(s).
Compactness and the positive minimum singular value of D give uniform
smaller chart sizes and bounds. Applying the finite-r statement for
each r gives the smooth Xi used in (2.1). Its inverse identities are
differentiated directly. The printed implicit-derivative formula (6)
in Theorem 3 is unused; the missing minus sign recorded in the source
audit is not imported.

### Direct standard input HPDE2014: local calculus and approximation

John K. Hunter, *Notes on Partial Differential Equations*, revision
18 June 2014:
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf .

The used statements, with their original locations, are:

- Theorem 1.27, pp.10–11: a C^m function on a ball equals its Taylor
  polynomial of degree m-1 plus a remainder bounded by
  C|h|^m sup_{|alpha|=m}|partial^alpha f| on the segment.
- Theorem 1.28, pp.11–12: standard mollification is smooth and converges
  in L^p_loc for 1<=p<infinity.
- Theorems 1.29 and 1.31, p.12: a compactly contained open set admits
  a smooth compact cutoff; a finite open cover of a compact set admits
  a subordinate smooth partition.
- Theorem 1.44, p.17: for a C¹ diffeomorphism F,
  integral_{F(O)} h=integral_O h(F(x))|det DF(x)| for nonnegative
  measurable or integrable h.
- Theorem 3.19, p.55: mollification commutes with existing weak
  derivatives. Together with 1.28 this approximates H¹ locally.
- Theorem 1.46, pp.17–18: for a bounded C¹ domain and C¹ field X,
  integral div X=integral_boundary X dot n.

Application checks: all Taylor operations in §§2–4 and 6 act on the
smooth U, g, coordinate maps, or separated kernels, never on phi_a.
Circle mollification uses periodic charts and only finite p.
Smooth cutoffs and compact exhaustions cover the phase submersion
set; at each exhaustion the finite partitions suffice, and monotone
exhaustion retains all components. Absolute determinants are used for
both orientations. In (6.3), compact support of chi permits local H¹
approximation of w; at fixed epsilon every multiplier is smooth.
The current test in §1 is supported away from zeros and both walls,
where all vector fields are smooth. No material continuation is made.

### Direct standard input HMT2011: integration and Hilbert completion

John K. Hunter, *Notes on Measure Theory* (2011):
https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf .

The precise used forms are:

- Theorem 4.24, p.49, with §4.6, p.50: measurable f_j->f a.e. and
  |f_j|<=g in L¹ imply convergence of integrals; complex functions
  are treated by real and imaginary parts.
- Theorems 5.18 and 5.21, pp.61–62: on sigma-finite product measure
  spaces (also completed Euclidean Lebesgue spaces), an integrable
  complex function has equal iterated integrals; finiteness of an
  iterated absolute integral is sufficient.
- Theorem 6.27, p.75: for finite positive measures nu<<mu there exists
  a unique nonnegative density f in L¹(mu) with nu(A)=integral_A f dmu.
- Theorem 7.7, p.80: conjugate exponents 1<=p,p'<=infinity give
  ||fg||_1<=||f||_p||g||_{p'}.
- Theorems 7.8 and 7.10, pp.81–82: simple functions are dense in L^p,
  and L^p is complete, for 1<=p<=infinity.

Application checks: a dx, mu dx, the circle phase measures, nu_C,
and complete-wall area are finite. Euclidean chart measures are
sigma-finite. The absolute integrability and domination required in
each new use are proved in §§1–9: |grad U|² on shrinking sets in §1;
C/(|z|sqrt(t²+|z|²)) for moving curve derivatives in §4; the bounded
local matrix majorants in §§6–7; both positive kernel estimates (8.2);
the bounded integrated absolute wall kernel in (8.4); and the square
majorant C(1+|log R|)² against a dx in §9. The new weighted operators
are therefore not justified by unspecified principal values.

Differentiation under the integral in §4 follows directly from the
first item applied to difference quotients: their absolute values
are bounded by the supremum of the first s derivative on a compact
parameter interval. Iterate using the stated higher-derivative
majorants. No derivative falls on the bounded angular phase.

For completeness the elementary closed-subspace projection used in
§1 follows from the parallelogram identity: a distance-minimizing
sequence in a closed subspace is Cauchy, completeness gives its limit,
and variations along the subspace give orthogonality and uniqueness.
A finite-dimensional image is closed, giving the required T_a+E
decomposition. No disintegration theorem is required.

The circle-measure identification in §1 also has a direct test proof.
Every smooth periodic zero-mean function h is H' for a smooth periodic
H, so its integral against the pushforward is zero. A continuous
periodic test is uniformly approximated by periodic unit-mass
mollifiers: uniform continuity bounds the convolution error by its
modulus of continuity at the mollifier radius. Thus the same identity
holds on continuous tests and identifies the finite measure as kappa
dtheta. This verifies the Fourier-density step without importing an
additional approximation theorem.

### Exterior and spectral provenance inherited through the facts

S. N. Chandler-Wilde, I. G. Graham, S. Langdon and E. A. Spence,
*Numerical-asymptotic boundary integral methods in high-frequency
acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037, original repository PDF:
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf .

The source locations of the ccec61f8b1a236b2 interfaces are Appendix
A.2, pp.273–274; A.4, pp.279–281, (A.24),(A.27)–(A.29);
Theorem 2.10, p.106; Theorem 2.15 at s=0, pp.110–111;
Theorems 2.19–2.21, pp.116–117; Theorem 2.27 and Corollary 2.28,
pp.126–127; Theorem 2.31, p.129; and Lemmas 2.5–2.8, pp.105–106.
These are inherited source provenance, not extra unchecked premises.

In their used specialization, a compact smooth wall with connected
exterior has a unique outgoing solution for k>0 and H^{1/2} Dirichlet
data, with local H¹ and H^{-1/2} normal bounds; complete single and
double layers have the stated Sobolev mappings. Trace has a bounded
lift. Smooth outgoing fields have far fields and Rellich uniqueness.
The normal is material-to-fluid. Our FF4 field equals 4pi times the
paper's far field, yielding the mixed flux 2ik/(16pi²) in §9.

The actual two complete walls and connected own exteriors satisfy
these hypotheses. The line fields are only inserted after smooth
volume regularization. The rough source-defined shell normal uses
ddd197's all-H¹ functional, not a theorem assuming an L² Laplacian.
The original single-layer operator is never inverted at real frequency.

The inherited Hunter PDE locations are Theorem 2.10 and Corollary
2.11, pp.24–25 (analyticity/continuation); Theorem 3.49(1), pp.75–76
(compactness); Theorem 4.11, p.99 (Poisson energy-dual inverse);
Theorem 4.25, pp.108–109 (complete Dirichlet spectrum);
Theorems 4.30–4.31, pp.115–116 (smooth-wall regularity);
and Theorem 5.71 and Definition 5.74, pp.171–173 (Fourier/Sobolev
framework). Their exact needed statements and hypothesis checks
already occur in the three cited fact proofs. The new argument uses
those accepted interfaces, retaining the signed Helmholtz denominators.
No general H¹ curve trace, analytic physical wall, source-free shell
inverse at resonance, or real-frequency Fourier division is imported.

## intuition
The actual bounded canonical phase is frozen in exact (s,Re U,Im U) coordinates. Full three-dimensional kernel estimates separately control value and gradient, and the special smooth curve trace feeds the complete local resonant minimization and both-wall spatial/radiation consumer. The proposition is conditional on an actual rank-two interior zero arc and supplies no general uniqueness or new source-sign assertion.
