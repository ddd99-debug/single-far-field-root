started_at_utc: 2026-10-14T15:00:00.701434+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a13aed-791c-7a50-9fba-310211068e7b
--------
user
Run_id: 20261014T150000Z_8c7349940780. Statement: # Actual canonical vortex asymptotics and the complete spatial source consumer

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
. Proof:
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



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json.
codex
I’ll use the sequential-verification, reference-checking, and report-synthesis skills to check the proof and its cited inputs, then write the verdict to the requested JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat AGENTS.md ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.
# CURRENT independent ten-hour activation20261014T075449Z

Explicit human authorization supersedes only old timing/activation. Unique T0=2026-10-14T07:54:49.309805UTC, ALLSTOP17:54:49.309805UTC; same main/currentGoal, no reset. Old20261013T170103Z sealed. LIVE_STAGE and stages/20261014T075449Z/control/MAIN_INSTRUCTIONS.md plus complete fixed TASK/MATH_TARGETS govern.37 accepted unchanged. Current complete route/coverage record is this new stage delivery; three new authors stage11r2a/b/n only. Six actual actors INCLUDINGrootops, checker OR verifier sixth, one submit. GeneralN/X/CB/SCOPEN. No paid fallback, model/account switch, outer automation or nextstage. New stage conservative5% quota reserve applies. N seat first6h;30min controls and2h comparisons adjust methods, not early-stop gates.

---
Older dated entries below are historical.

# CURRENT Stage11 sole twelve-hour authorization —2026-10-13

LIVE_STAGE.json and stages/20261013T170103Z/control/STAGE11_MAIN_INSTRUCTIONS.md plus sole TASK/MATH_TARGETS commitbbbeeaa447a7e291404a203bec96ceb1c7b72dd1 govern. T0=2026-10-13T17:01:03.796838Z; ALLSTOP=2026-10-14T05:01:03.796838Z, all preparation/review counts. Same real current Goal/thread/counters; do not create/reset/complete/block it. Six actual actors INCLUDINGreservedrootops1; main+three native authors normally5, sixthcheckerORverifier, one submission. No built-in helpers, account/model/API/credits/reset changes, old queue or outer automation.

Continuously pursue GENERALCB via A full surviving-origin coupling, B actual uncovered X geometry, N original whole two-wall source. N keeps a seat first6h. Local theorem/no bridge/natural author finish is not whole-stage stop. Thirty-minute controls and two-hour formula comparisons adjust methods; they are not early-freeze gates. Native accepted facts retain exact scopes, C044 is historical until properly gated if used, and main personally derives. Ops owns publication/watchdog. Full current route decisions and source limits: stages/20261013T170103Z/delivery/ROUTES.md. All older CURRENT/deadline/quota-only/stop labels below are historical only.

---
Preserved dated expert guidance follows.

# CURRENT Stage08 override and control — 2026-10-13 05:09UTC

The human canceled the30-minute cutoff: “取消30分钟截止，持续到当前订阅额度耗尽”. Same Stage08T0; NO wallclock/replacement deadline. Stop at current desktop subscription exhaustion/nativehardlimit/userstop only; no paidcredit/API/reset/accountswitch/automatic nextstage. Target16 useful Pharos actors independent of transientops, up to24 INCLUDING verifier/waitingauthors, one fact_submit. Current native helpers ONLY pharos sub, main owns meaningful refill after real terminal/math checks at most5min apart. Outer automation PAUSED; ops owns publication and nonmodel quota watch. Old clocks/caps/early-freeze rules below are historical.

30 actual accepted facts; latest2c98210dc59fde04 fully main-bound. Max2/35 terminal released, max37 andmax2/36 whole distinct preparation ZERO calls. N/X/CB/SC OPEN. Current native Goal UUID differs due documented ops incident; same objective/thread/T0, but counters reset, never counted as whole-stage usage. Current full checkpoint2610130507 and ROUTES govern mathematical position. No new project/main/Goal.

---
Dated guidance history follows.

# CURRENT Stage08 direct human quota continuation

# HUMAN OVERRIDE: original30minute deadline CANCELLED
At2026-10-13T03:24 UTC human explicitly answered: 取消30分钟截止，持续到当前订阅额度耗尽.
This applies to the SAME Stage08 activation20261013T030350Z. OriginalT0 unchanged; NO newstage/main/Goal. The former03:33:50 hardstop,03:33:10reserve and27min no-newlong rule ARE CANCELLED. Continue substantive research untilcurrentaccountsubscriptionexhausted ornativehardlimit/userstop. No inventedreplacementdeadline. Preserve24actorcap inclrootops/allbackground and1fact_submitslot.
No15percentreservation. No credits/API paidfallback orusage-resetconsumption. User will manuallyswitchaccountlater; currentstage stopatcurrentaccountquotaexhaustion, captureactualstate. Keep checkpoints and incrementalGitHub. Original12/22minute coordination remainsuseful, but not stopgates. No maturetheoremnotstopcriterion. Main continues original generalN/X/fullsource attack and coordinates existingroles; no duplicateassignments.
Quota monitor remainsnonmodel and willnativepauseGoal/stopownedmodelsuponexhaustion. Everyrunningrole should readthisoverride and updateitsown STATUS then continue its concreteproof. OldTASKtimingis superseded ONLY by this direct latesthuman instruction; allmath/physical/protection/roles/acceptance rules unchanged.


---
Historical guidance below; old deadlines are not live.

Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.


Stage07 current20:46UTC (supersedes only older live status):26 accepted facts; cebbd3205314890e complete conditional resonant/conormal transfer independently bound and full finalS/P read. Whole B33 actualcall20:44:26 pending, soleturn; A33 global geometric/current continuation zero calls. MAIN17 full radial weightedsource finitepartReF(d) AUTHOR/UNVERIFIED. Mature control and official checkpoint2610122046 saved. Original21:33 no-newlong/21:45reserve/21:48ALLSTOP; no nextstage.

Stage07 current21:03UTC: B33 accepted4cd51a75ed22d09d,27facts, full main/native/source/log bindingPASS; natural205247 read, sole call released. A33 complete global geometric source body/source ledger read, still unverified and finishing natural report. MAIN18 cylindrical stream-function comparison unverified, finite source cost not A2. Original clocks unchanged.

Stage07 actual21:18 control complete:27facts unchanged; A33 natural210459 final body frozen. Existing max34 sole targeted whole nonauthor/native check (call only if complete by21:20); no helper/automatic max2 round34. Main18--20a fixed-interaction comparison keeps exact finite source cost and full relative-source cancellation. General N/X/CB/SC OPEN. Final macro/checkpoint before21:45; immutable ALLSTOP21:48:25.925401; no nextstage.

Stage07 final mathematical state 2026-10-12T21:28:15.968578+00:00:28 accepted, new whole geometric-source f8b1ea68664329c2 fully main-bound;27prior bytes unchanged. B34 terminal slot released, no further call/round. Main18--20a fixed-interaction source cancellation UNVERIFIED. General N/X/CB/SC OPEN. Final whole checkpoint and original21:45reserve/21:48ALLSTOP, no nextstage.

Stage08 AUTHORIZED 2026-10-13T03:12:20.440789+00:00: sole2864f821 TASK in stages/20261013T030350Z/materials/task_packet replaces oldstage timing/caps. OriginalGoal active; T0 03:03:50.871359UTC, ALLSTOP03:33:50.871359, no reset/nextstage. Main deployed12native A--F distinctauthorhelpers+2targetedcheckers03:11:15, plusmain/rootops=16target,cap24. No helper submits/children. Main mathematical synthesis;12minconcentrate,22review,27checkpoint.28acceptedbaseline unchanged, generalN/X/CB/SC OPEN.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "rg -n '"'^#|''^##|''^###|''^---|''^statement|''^proof|''^verdict|''^status|[Aa]ssume|[Ss]uppose|reduc|narrow'"' ../fact_graph/facts/ddd197d425ff2446.md ../fact_graph/facts/a47c11bc04d476f2.md ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../fact_graph/facts/a47c11bc04d476f2.md:1:---
../fact_graph/facts/a47c11bc04d476f2.md:8:---
../fact_graph/facts/a47c11bc04d476f2.md:10:## statement
../fact_graph/facts/a47c11bc04d476f2.md:11:# Full-shell positive-part and amplitude measures with the actual source remainder
../fact_graph/facts/a47c11bc04d476f2.md:20:Suppose their full complex far fields agree, in the convention
../fact_graph/facts/a47c11bc04d476f2.md:263:## proof
../fact_graph/facts/a47c11bc04d476f2.md:264:# Proof and dependency packet
../fact_graph/facts/a47c11bc04d476f2.md:274:## 0. Established premises and standard analytic inputs
../fact_graph/facts/a47c11bc04d476f2.md:276:### 0.1 Exactly the accepted premises used
../fact_graph/facts/a47c11bc04d476f2.md:283:Its extra local divisor hypotheses are not assumed.
../fact_graph/facts/a47c11bc04d476f2.md:299:### 0.2 Positive distributions and continuous-test limits
../fact_graph/facts/a47c11bc04d476f2.md:309:proofs returned by the index. No arXiv identifier is attributed to these notes.
../fact_graph/facts/a47c11bc04d476f2.md:311:Here is the precise application, avoiding any assumed subsequential
../fact_graph/facts/a47c11bc04d476f2.md:326:### 0.3 Variational inverse and complete eigenbasis: exact hypotheses
../fact_graph/facts/a47c11bc04d476f2.md:358:proof is as follows. For ell!=0 minimize the norm on the closed affine
../fact_graph/facts/a47c11bc04d476f2.md:377:### 0.4 The local Green correction is constructed, not assumed
../fact_graph/facts/a47c11bc04d476f2.md:414:function is assumed. The kernel is needed only between two disjoint
../fact_graph/facts/a47c11bc04d476f2.md:423:### 0.5 Literature boundary and reading limits
../fact_graph/facts/a47c11bc04d476f2.md:426:arXiv:1505.05433v3, Lemma 8.5, printed pages 35–36, assumes that the
../fact_graph/facts/a47c11bc04d476f2.md:443:--- BEGIN COMPLETE N23 SOURCE BODY ---
../fact_graph/facts/a47c11bc04d476f2.md:446:# The whole-shell positive part and its actual-source remainder
../fact_graph/facts/a47c11bc04d476f2.md:453:## 1. Original pair, notation, and the precise scope
../fact_graph/facts/a47c11bc04d476f2.md:460:Let U_±=p+s_± be the outgoing sound-soft total fields and suppose their
../fact_graph/facts/a47c11bc04d476f2.md:514:## 2. A global positive measure, with every wall and critical stratum
../fact_graph/facts/a47c11bc04d476f2.md:654:## 3. The compact Helmholtz source and characteristic factorization
../fact_graph/facts/a47c11bc04d476f2.md:688:At theta=d it reduces to (2.3). The first unweighted moments and the
../fact_graph/facts/a47c11bc04d476f2.md:741:## 4. Complete original-q kernels and a positive Green test
../fact_graph/facts/a47c11bc04d476f2.md:834:## 5. Direct estimate through the positive Dirichlet Laplace inverse
../fact_graph/facts/a47c11bc04d476f2.md:953:## 6. Full outgoing kernel decomposition and its cross-radiation term
../fact_graph/facts/a47c11bc04d476f2.md:1047:## 7. Why spatial positivity does not yet give angular conditional positivity
../fact_graph/facts/a47c11bc04d476f2.md:1120:## 8. Scope, direct-attempt outcome, and the first unpaid condition
../fact_graph/facts/a47c11bc04d476f2.md:1171:--- END COMPLETE N23 SOURCE BODY ---
../fact_graph/facts/a47c11bc04d476f2.md:1173:## 9. Checked full amplitude consumer and its phase-average realization
../fact_graph/facts/a47c11bc04d476f2.md:1180:### 9.1 Direct positive regularization on the complete closed shell
../fact_graph/facts/a47c11bc04d476f2.md:1224:### 9.2 Exceptional interior sets and all regular interior sheets
../fact_graph/facts/a47c11bc04d476f2.md:1267:### 9.3 Both physical walls and a direct proof at wall-critical points
../fact_graph/facts/a47c11bc04d476f2.md:1308:### 9.4 Phase projections use the fixed physical field only
../fact_graph/facts/a47c11bc04d476f2.md:1348:### 9.5 The phase-average measure, with its singular part identified
../fact_graph/facts/a47c11bc04d476f2.md:1395:### 9.6 Full balance, period-induced strictness, and source scope
../fact_graph/facts/a47c11bc04d476f2.md:1434:## intuition
../fact_graph/facts/ddd197d425ff2446.md:1:---
../fact_graph/facts/ddd197d425ff2446.md:8:---
../fact_graph/facts/ddd197d425ff2446.md:10:## statement
../fact_graph/facts/ddd197d425ff2446.md:11:# Original-source regularity and the exact full-resonance trace cost
../fact_graph/facts/ddd197d425ff2446.md:18:## Fixed physical setting and definitions
../fact_graph/facts/ddd197d425ff2446.md:25:\(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\). Assume
../fact_graph/facts/ddd197d425ff2446.md:139:## Theorem
../fact_graph/facts/ddd197d425ff2446.md:216:\lim_{\varepsilon\downarrow0}\int|w|^2dm_\varepsilon
../fact_graph/facts/ddd197d425ff2446.md:217:=\lim_{\varepsilon\downarrow0}\varepsilon\mathscr P_\varepsilon(w)
../fact_graph/facts/ddd197d425ff2446.md:218:=\lim_{\varepsilon\downarrow0}\varepsilon\mathscr E_\varepsilon(w)
../fact_graph/facts/ddd197d425ff2446.md:235:at a unique \(z_\varepsilon(w)\). As \(\varepsilon\downarrow0\),
../fact_graph/facts/ddd197d425ff2446.md:244:\lim_{\varepsilon\downarrow0}\varepsilon
../fact_graph/facts/ddd197d425ff2446.md:262:No \(O(1)\) bound on its minimizing coefficients is assumed or asserted;
../fact_graph/facts/ddd197d425ff2446.md:289:is assumed. Empty-space notation, if used, gives the same formulas.
../fact_graph/facts/ddd197d425ff2446.md:349:## proof
../fact_graph/facts/ddd197d425ff2446.md:350:# Proof of the original-source and full-resonance trace-cost theorem
../fact_graph/facts/ddd197d425ff2446.md:356:## 0. Exact accepted entrance
../fact_graph/facts/ddd197d425ff2446.md:422:## 1. The unique original weighted residual and its positive gap
../fact_graph/facts/ddd197d425ff2446.md:454:Suppose a smooth shell field \(g\) equals a measurable function of
../fact_graph/facts/ddd197d425ff2446.md:546:## 2. Full positive-measure traces and the literal source
../fact_graph/facts/ddd197d425ff2446.md:612:radius \(\eta>0\) and then letting \(\eta\downarrow0\), gives
../fact_graph/facts/ddd197d425ff2446.md:622:## 3. The actual outgoing response and its complete-wall modulus
../fact_graph/facts/ddd197d425ff2446.md:711:## 4. Full Green law, resonant compatibility, and signed complement
../fact_graph/facts/ddd197d425ff2446.md:739:a47c11bc04d476f2, and put \(f_j=F_a(e_j)\). The reduced solution is
../fact_graph/facts/ddd197d425ff2446.md:755:\(\mathcal E\) by (4.1). Let \(R_D\) be the full reduced inverse
../fact_graph/facts/ddd197d425ff2446.md:778:## 5. The scalar primitive fixes the complete regulator measure
../fact_graph/facts/ddd197d425ff2446.md:877:## 6. Uniform form control, every fixed \(H^1\) trace, and both boundary terms
../fact_graph/facts/ddd197d425ff2446.md:919:Pass first \(\varepsilon\downarrow0\) and then \(j\to\infty\)
../fact_graph/facts/ddd197d425ff2446.md:972:## 7. The entire eigenspace is uniformly controlled at positive regulator
../fact_graph/facts/ddd197d425ff2446.md:1045:## 8. Invisible resonances, finite-patch control, and the genuine minimum limit
../fact_graph/facts/ddd197d425ff2446.md:1122:Take any sequence \(\varepsilon_j\downarrow0\) realizing a desired
../fact_graph/facts/ddd197d425ff2446.md:1158:\liminf_{\varepsilon\downarrow0}
../fact_graph/facts/ddd197d425ff2446.md:1174:\limsup_{\varepsilon\downarrow0}
../fact_graph/facts/ddd197d425ff2446.md:1176: \le\lim_{\varepsilon\downarrow0}
../fact_graph/facts/ddd197d425ff2446.md:1194:## 9. The entire Gram pseudoinverse and all degeneracies
../fact_graph/facts/ddd197d425ff2446.md:1229:## 10. The exact same-source small-o criterion and logarithmic controls
../fact_graph/facts/ddd197d425ff2446.md:1233:\lim_{\varepsilon\downarrow0}
../fact_graph/facts/ddd197d425ff2446.md:1344:## 11. The original positive inner-plane return and the unpaid consumer
../fact_graph/facts/ddd197d425ff2446.md:1400:## intuition
../fact_graph/facts/ccec61f8b1a236b2.md:1:---
../fact_graph/facts/ccec61f8b1a236b2.md:8:---
../fact_graph/facts/ccec61f8b1a236b2.md:10:## statement
../fact_graph/facts/ccec61f8b1a236b2.md:11:# Real boundary controls at an original nested matching pair
../fact_graph/facts/ccec61f8b1a236b2.md:20:its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
../fact_graph/facts/ccec61f8b1a236b2.md:23:Gamma_±, with s_± outgoing. Suppose their complete complex far fields
../fact_graph/facts/ccec61f8b1a236b2.md:52:## Proposition
../fact_graph/facts/ccec61f8b1a236b2.md:124:   transversality of the actual r is assumed in the general assertion.
../fact_graph/facts/ccec61f8b1a236b2.md:262:   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
../fact_graph/facts/ccec61f8b1a236b2.md:281:   No such global division by q is assumed in (2) or (11).
../fact_graph/facts/ccec61f8b1a236b2.md:283:## Exact scope and the next question
../fact_graph/facts/ccec61f8b1a236b2.md:303:## proof
../fact_graph/facts/ccec61f8b1a236b2.md:304:# Proof of the real boundary-control proposition
../fact_graph/facts/ccec61f8b1a236b2.md:315:## 0. Analytic inputs, sources, and limited proofs
../fact_graph/facts/ccec61f8b1a236b2.md:332:### 0.1 Trace, lifting, weak Green formula, and compactness
../fact_graph/facts/ccec61f8b1a236b2.md:411:### 0.2 Boundary regularity and distributional continuation
../fact_graph/facts/ccec61f8b1a236b2.md:479:### 0.3 Hilbert inversion and range closure: proofs of the limited inputs
../fact_graph/facts/ccec61f8b1a236b2.md:520:### 0.4 Smooth range closure: the precise separation argument
../fact_graph/facts/ccec61f8b1a236b2.md:558:### 0.5 Outgoing foundation and the exact shape-derivative convention
../fact_graph/facts/ccec61f8b1a236b2.md:635:## 1. Outgoing foundation and the limited shape derivative
../fact_graph/facts/ccec61f8b1a236b2.md:698:connected exterior. Interior analyticity can be reduced to that of
../fact_graph/facts/ccec61f8b1a236b2.md:751:does not assume or construct a same-data deformation.
../fact_graph/facts/ccec61f8b1a236b2.md:761:## 2. Green representation and the two adjoints
../fact_graph/facts/ccec61f8b1a236b2.md:834:This is not a reduction of the general B* kernel by local division:
../fact_graph/facts/ccec61f8b1a236b2.md:843:## 3. Critical zeros and exact smooth matching
../fact_graph/facts/ccec61f8b1a236b2.md:898:## 4. Complete-wall Green identities and common translations
../fact_graph/facts/ccec61f8b1a236b2.md:971:## 5. Boundary rank from the actual unit-plane source
../fact_graph/facts/ccec61f8b1a236b2.md:1042:## 6. Radiation, unweighted cancellations, and the full shell sector
../fact_graph/facts/ccec61f8b1a236b2.md:1085:Now suppose f is in K_0. Zero far field and outgoing uniqueness give
../fact_graph/facts/ccec61f8b1a236b2.md:1123:This classification has not assumed that every annihilator radiates
../fact_graph/facts/ccec61f8b1a236b2.md:1134:Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
../fact_graph/facts/ccec61f8b1a236b2.md:1155:restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
../fact_graph/facts/ccec61f8b1a236b2.md:1197:## 7. Collar reconstruction and its complete-wall limit
../fact_graph/facts/ccec61f8b1a236b2.md:1270:## 8. What transfers and what is still missing
../fact_graph/facts/ccec61f8b1a236b2.md:1305:## intuition

exec
/bin/bash -lc "sed -n '1,348p' ../fact_graph/facts/ddd197d425ff2446.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ddd197d425ff2446
problem_id: cb-uniqueness-20261010t153933z
author: stage11r2n
predecessors: [a47c11bc04d476f2, ccec61f8b1a236b2, 2abf707933a28273]
glossary_introduces: {}
external_refs: []
---

## statement
# Original-source regularity and the exact full-resonance trace cost

Stage 20261014T075449Z; worker stage11r2n; controlled round04.
Execution backend: PHAROS. **AUTHOR_UNVERIFIED — one complete candidate.**
No fact_submit is authorized or made in this preparation. The proof is
PROOF.md; no main note, helper opinion, or earlier author draft is a premise.

## Fixed physical setting and definitions

Fix \(k>0\) and \(d\in S^2\) before choosing the obstacles, and retain
\(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. Let \(D_-,D_+\)
be nonempty bounded open subsets of \(\mathbb R^3\), with path-connected
materials, connected complete compact embedded one-sided \(C^\infty\)
boundaries \(\Gamma_-,\Gamma_+\), and connected own exteriors
\(G_\pm=\mathbb R^3\setminus\overline{D_\pm}\). Assume
\(\overline{D_-}\Subset D_+\). Let the actual fields \(U_\pm=p+s_\pm\)
solve \((\Delta+k^2)U_\pm=0\) in their complete own exteriors, vanish on
their complete walls, and have outgoing scattered fields with equal
complete complex far fields in the normalization
\[
s_\pm(R\omega)=\frac{e^{ikR}}{4\pi R}F_{\rm far}(\omega)+O(R^{-2}).
\]
Set \(\Omega=D_+\setminus\overline{D_-}\), \(L=\Delta+k^2\), and
\(U=U_-\). The actual matching field is smooth on \(\overline\Omega\),
vanishes on both walls, and equals \(U_+\) in \(G_+\). Put
\[
q=\partial_{\nu_-}U,\qquad r=\partial_{\nu_+}U,
\]
where \(\nu_\pm\) point out of the respective materials. The shell normal
is \(-\nu_-\) at the inner wall and \(\nu_+\) at the outer wall.

Let \(Z=\{x\in\Omega:U(x)=0\}\), \(\rho=|U|\) on \(\Omega\), and let
\(\widetilde\rho\) denote its zero extension to \(\mathbb R^3\). Define
\[
J=\operatorname{Im}(\overline U\nabla U),\qquad
a=|J|^2/\rho^3\ \hbox{on }\Omega\setminus Z,\quad a=0\ \hbox{on }Z,
\qquad \mu=\rho a.
\]
Here \(\mu\) is a function, not the positive-part measure used in other
project statements. Let \(\mathcal R\) be the set of interior zero
points near which \(Z\) is an embedded real analytic hypersurface and
\(\nabla U\ne0\). For either orientation put
\(a_{\mathcal R}=\partial_{n_{\mathcal R}}U\), and define
\[
\begin{split}
\sigma_{\mathcal R}&=2|a_{\mathcal R}|\mathcal H^2|_{\mathcal R},\\
\sigma&=\sigma_{\mathcal R}+|q|\,dS|_{\Gamma_-}
                           +|r|\,dS|_{\Gamma_+},\\
\nu&=a\,1_\Omega dx+\sigma.
\end{split}
\]
The accepted amplitude input is
\(L\widetilde\rho=\nu\ge0\), with \(\widetilde\rho\) compactly supported
and Lipschitz, \(a\in L^1(\Omega)\), and no additional measure on
\(Z\setminus\mathcal R\) or either wall-critical set.
The locus \(\mathcal R\) is allowed to be empty.

Let
\[
\mathcal E=\{z\in H^1_0(\Omega;\mathbb C):Lz=0\}
\]
be the entire complex Dirichlet eigenspace, retaining every multiplicity.
For \(z\in\mathcal E\), set
\(q_z=\partial_{\nu_-}z|_{\Gamma_-}\) and
\(r_z=\partial_{\nu_+}z|_{\Gamma_+}\), using the same material normals.
Write \(\operatorname{Tr}_\pm\) for the two wall traces.
Write \(\vartheta=U/|U|\in S^1\) off \(Z\), with an arbitrary value on
the zero \(a\,dx\)-measure set \(Z\). In
\(H_a=L^2(\Omega,a\,dx;\mathbb C)\), let \(T_a\) be the closed subspace
of functions of \(\vartheta\), and let \(P_a\) be its orthogonal
conditional expectation. All Hermitian pairings are linear first.
Consider the minimization over the entire \(\mathcal E\)
\[
\min_{e\in\mathcal E}\|(I-P_a)(p-e)\|_{H_a}^2.
\]
The unique minimizer asserted below is denoted \(e_a\). Set
\[
\phi_a=P_a(p-e_a),\quad
\psi_a=p-e_a-\phi_a,\quad f_a=a\psi_a,\quad
\delta_a^2=\|\psi_a\|_{H_a}^2,\quad
F_a(w)=\int_\Omega a\psi_a\overline w\,dx.
\]
The function \(\phi_a\) here means its pullback to \(\Omega\); a circle
representative is only determined almost everywhere for
\(\vartheta_*(a\,dx)\).

Let \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\), so \(L\Phi_k=-\delta_0\), and
let \(K_-\) be the complete outgoing Dirichlet solution operator in
\(G_-\). Let \(\mathcal G_-(x,y)\) be its outgoing Dirichlet Green
kernel, normalized by \(L_x\mathcal G_-(x,y)=-\delta_y\).
With \(f_a\) extended by zero, define
\[
W=\Phi_k*f_a,\qquad v_a=W-K_-(\operatorname{Tr}_-W).
\]
Let \(t_a=\operatorname{Tr}_+v_a\), let \(\mathcal A_a\) be the FF4 far
field of this outgoing response, and let \(\Lambda_+^{\rm out}\) be the
material-normal outgoing exterior Dirichlet-to-Neumann map at \(\Gamma_+\).
Weak conormals \(q_{v_a},r_{v_a}\) use the full functional \(F_a\)
specified above, not an arbitrary extension of an \(H^{-1}(\Omega)\)
functional.

For \(\varepsilon>0\), put on the closed shell
\[
\begin{split}
\rho_\varepsilon&=(\rho^2+\varepsilon^2)^{1/2},\\
V_\varepsilon&=(\Delta\rho_\varepsilon+k^2\rho_\varepsilon)/
                    \rho_\varepsilon\\
&=\frac{\mu}{\rho^2+\varepsilon^2}
 +\frac{\varepsilon^2|\nabla\rho|^2}{(\rho^2+\varepsilon^2)^2}
 +\frac{k^2\varepsilon^2}{\rho^2+\varepsilon^2},\\
\mathscr E_\varepsilon(w)&=\int_\Omega
       \rho_\varepsilon^2|\nabla(w/\rho_\varepsilon)|^2\,dx,\\
\mathscr P_\varepsilon(w)&=\int_\Omega V_\varepsilon|w|^2\,dx,\\
Q(w,z)&=\int_\Omega(\nabla w\cdot\nabla\overline z-k^2w\overline z)\,dx,
\qquad Q(w)=Q(w,w),\\
dm_\varepsilon&=1_\Omega
  \frac{\varepsilon^3|\nabla\rho|^2}
       {(\rho^2+\varepsilon^2)^2}\,dx.
\end{split}
\]
The displayed expression for \(V_\varepsilon\) is an almost-everywhere
identity; its left side is smooth and bounded for each fixed positive
\(\varepsilon\). **The regulator \(\rho_\varepsilon\) is not zero
extended.** If an ambient extension is wanted it is
\((\widetilde\rho^2+\varepsilon^2)^{1/2}\), equal to \(\varepsilon\)
outside the shell. It equals \(\varepsilon\) and has zero normal
derivative on both physical walls.

## Theorem

**A. Complete original-source entrance.**
The minimizer \(e_a\) exists and is unique,
\(\psi_a\in L^\infty(a\,dx)\), and
\[
\delta_a^2>0,\qquad F_a(\mathcal E)=0,\qquad
P_a\psi_a=0,\qquad F_a(p)=\delta_a^2.
\]
The source is precisely \(f_a\in L^1(\Omega)\); its zero extension is a
compactly supported member of \(H^{-1}(\mathbb R^3)\).
Its literal integral \(F_a(w)\) is absolutely convergent and continuous
on **all** \(H^1(\Omega)\). In fact there are continuous trace maps for
\(\nu,a\,dx,\sigma\), independent of the chosen bounded \(H^1\) shell
extension, satisfying
\[
\|\operatorname{Tr}_\nu w\|_{L^2(\nu)}^2\le C\|w\|_{H^1(\Omega)}^2.
\]
The \(a\,dx\) trace is the Lebesgue representative; the surface traces
are the ordinary traces on the complete walls and on every regular
interior sheet. For all centers \(x\) and \(0<s\le1\),
\[
\nu(B_s(x))\le Cs^2,\qquad
\int_{\Omega\cap B_s(x)}|f_a|\le C_as^2,\qquad
\int_{|x-y|<s}\frac{|f_a(y)|}{|x-y|}\,dy\le2C_as.
\]
The field \(v_a\) is the unique outgoing response in \(G_-\) belonging
to \(H^1\) on every bounded fluid truncation, including the inner-wall
collar, with \(Lv_a=-f_a\) and zero complete inner trace. Global
\(H^1(G_-)\) membership is not asserted. For every compact
\(K\Subset G_-\), for sufficiently small
\(h=|x-x'|>0\) and \(x,x'\in K\),
\[
|v_a(x)-v_a(x')|\le C_Kh(1+|\log h|).
\]
It has a continuous representative throughout \(G_-\). This includes
a neighborhood of the **entire** \(\Gamma_+\), including \(r=0\), and
every compact interior nodal set. The actual outgoing Green integral
\[
v_a(x)=\int_\Omega \mathcal G_-(x,y)f_a(y)\,dy
\]
is absolutely convergent there and has this literal meaning.
No global \(C^1\) assertion is made.

With the duality linear in its conormal slot, the full weak Green law is
\[
Q(v_a,w)-F_a(w)
 =\langle r_{v_a},\operatorname{Tr}_+w\rangle
   -\langle q_{v_a},\operatorname{Tr}_-w\rangle,\qquad
r_{v_a}=\Lambda_+^{\rm out}t_a.                         \tag{A}
\]
In particular
\[
\int_{\Gamma_+}t_a\overline{r_z}\,dS=0\quad(z\in\mathcal E),\qquad
Q(v_a)=\operatorname{Re}F_a(v_a)+
 \operatorname{Re}\langle\Lambda_+^{\rm out}t_a,t_a\rangle.
\]
All shell eigenvalues below, at, and above \(k^2\) remain in the
spectral reconstruction in the proof.

**B. Closed-shell regulator measures and every fixed \(H^1\) function.**
As measures on \(\mathbb R^3\) supported on \(\overline\Omega\),
\[
m_\varepsilon\rightharpoonup\frac\pi4\sigma,\qquad
\varepsilon V_\varepsilon1_\Omega dx
                  \rightharpoonup\frac\pi4\sigma.       \tag{B1}
\]
For \(0<\varepsilon\le1\), uniformly in \(\varepsilon\),
\[
\int_\Omega|w|^2\,dm_\varepsilon+
 \varepsilon\mathscr P_\varepsilon(w)
 \le C\|w\|_{H^1(\Omega)}^2,\qquad w\in H^1(\Omega).
\]
For **every fixed** \(w\in H^1(\Omega;\mathbb C)\),
\[
\begin{split}
\mathscr E_\varepsilon(w)-\mathscr P_\varepsilon(w)&=Q(w),\\
\lim_{\varepsilon\downarrow0}\int|w|^2dm_\varepsilon
=\lim_{\varepsilon\downarrow0}\varepsilon\mathscr P_\varepsilon(w)
=\lim_{\varepsilon\downarrow0}\varepsilon\mathscr E_\varepsilon(w)
&=\frac\pi4\|\operatorname{Tr}_\sigma w\|_{L^2(\sigma)}^2. \tag{B2}
\end{split}
\]
These also have polarized versions for two fixed \(H^1\) functions.
The right side includes
\(\frac\pi4\int_{\Gamma_-}|q||\operatorname{Tr}_-w|^2\),
\(\frac\pi4\int_{\Gamma_+}|r||\operatorname{Tr}_+w|^2\), and
\(\frac\pi2\int_{\mathcal R}|a_{\mathcal R}|
|\operatorname{Tr}_{\mathcal R}w|^2\). The limiting measure is tested
on the closed shell and is never restricted to the open shell after
taking the limit.

**C. Sharp minimum over the whole resonance space.**
For every fixed \(w\in H^1(\Omega;\mathbb C)\) and every
\(\varepsilon>0\), the minimum of
\(\mathscr E_\varepsilon(w+z)\) over \(z\in\mathcal E\) is attained
at a unique \(z_\varepsilon(w)\). As \(\varepsilon\downarrow0\),
\[
\|z_\varepsilon(w)\|_{H^1}=O(\varepsilon^{-1/2}),\qquad
\varepsilon Q(w+z_\varepsilon(w))=O(\sqrt\varepsilon),
\]
and
\[
\boxed{
\begin{split}
\lim_{\varepsilon\downarrow0}\varepsilon
       \min_{z\in\mathcal E}\mathscr E_\varepsilon(w+z)
=\frac\pi4\bigg[&
 \int_{\Gamma_-}|q||\operatorname{Tr}_-w|^2\,dS+
 \int_{\Gamma_+}|r||\operatorname{Tr}_+w|^2\,dS\\
 &+\min_{z\in\mathcal E}
   \int_{\mathcal R}2|a_{\mathcal R}|
       |\operatorname{Tr}_{\mathcal R}(w+z)|^2\,d\mathcal H^2
\bigg].
\end{split}}                                                   \tag{C}
\]
There is no equation or source-orthogonality hypothesis on \(w\).
The space
\[
\mathcal K=\ker(\operatorname{Tr}_{\mathcal R}:\mathcal E
                                      \longrightarrow L^2(\sigma_{\mathcal R}))
\]
is retained in full, including when \(\mathcal K=\mathcal E\).
No \(O(1)\) bound on its minimizing coefficients is assumed or asserted;
the proof permits unbounded growth within the stated
\(O(\varepsilon^{-1/2})\) bound. No physical example with divergent
coefficients is claimed.
For any fixed Hilbert complement \(\mathcal H\) of \(\mathcal K\) in
\(\mathcal E\), the \(\mathcal H\)-components of \(z_\varepsilon(w)\)
are bounded. Every cluster point is a minimizer of the limiting nodal
trace distance.

For a real-valued basis \(e_1,\ldots,e_m\) whose complex span is all of
\(\mathcal E\), define the **full** nodal Gram matrix and column
\[
G_{ij}=\int_{\mathcal R} e_i e_j\,d\sigma_{\mathcal R},\qquad
b_i(w)=\int_{\mathcal R}(\operatorname{Tr}_{\mathcal R}w)e_i\,
             d\sigma_{\mathcal R},\qquad
c_{\mathcal R}(w)=\int_{\mathcal R}
             |\operatorname{Tr}_{\mathcal R}w|^2\,d\sigma_{\mathcal R}.
\]
Then \(b(w)\in\operatorname{Ran}G\) and the nodal minimum in (C) is
\[
D_{\mathcal R}(w)=c_{\mathcal R}(w)-b(w)^*G^\dagger b(w)\ge0,
\]
where \(G^\dagger\) inverts \(G\) on its range and is zero on its kernel.
All limiting trace minimizers have coefficient vector
\(-G^\dagger b(w)+\ker G\). If \(\sigma_{\mathcal R}=0\), then
\(G=b=c_{\mathcal R}=D_{\mathcal R}=0\) and
\(\mathcal K=\mathcal E\). No invertibility of this nodal Gram matrix
is assumed. Empty-space notation, if used, gives the same formulas.

**D. Same-source consumer and its precise limit.**
Put
\[
B_a=\int_{\Gamma_+}|r||t_a|^2\,dS,\qquad
D_a=D_{\mathcal R}(v_a).
\]
For the unique original response,
\[
\min_{z\in\mathcal E}\mathscr E_\varepsilon(v_a+z)
       =o(\varepsilon^{-1})
\quad\Longleftrightarrow\quad
t_a=0\text{ on the entire }\Gamma_+
\ \text{and}\ 
\operatorname{Tr}_{\mathcal R}v_a
       \in\operatorname{Tr}_{\mathcal R}\mathcal E.       \tag{D1}
\]
The outer condition alone is equivalent to \(B_a=0\), to \(v_a=0\)
in \(G_+\), and to \(\mathcal A_a\equiv0\).
It is also equivalent to the following exact source-dependent
weighted-control continuity property. For all real
\(H\in C^\infty(\overline\Omega)\) vanishing near \(\Gamma_-\), set
\[
\begin{split}
N_\rho(H)^2&=\int_\Omega a|H|^2+\int_\Omega\rho|\nabla H|^2,\\
\mathcal J_a&=v_a\nabla\overline U-\overline U\nabla v_a,\\
\mathcal L_a(H)&=\int_\Omega Hf_a\overline U
                    +\int_\Omega\nabla H\cdot\mathcal J_a .
\end{split}
\]
Then
\[
\mathcal L_a(H)=\int_{\Gamma_+}(\operatorname{Tr}_+H)\overline r\,t_a\,dS,
\qquad
|\mathcal L_a(H)|\le C_aN_\rho(H)\ \hbox{for all such }H
\quad\Longleftrightarrow\quad t_a=0.                    \tag{D2}
\]
Thus (D2) pays only the outer condition in (D1); the nodal image
condition remains explicit. If \(\mathcal R\) is empty it is automatic.

Finally the original plane has the exact complete inner return
\[
\langle q_{v_a},p|_{\Gamma_-}\rangle
                         =\delta_a^2-\mathcal A_a(d).   \tag{D3}
\]
In the nonradiating case this equals the strictly positive real number
\(\delta_a^2\). No opposite real-return estimate is proved, and no
condition in (D1) or (D2) is asserted to hold for the canonical response.
A shell shift by \(z\in\mathcal E\) is only a variational comparison:
its zero extension adds \(q_z\delta_{\Gamma_-}-r_z\delta_{\Gamma_+}\)
as a global source and is not substituted for \(v_a\).

All constants refer to this fixed original field, geometry, and \(k\).
There is no uniformity over all CB pairs, analytic-wall assumption,
simple-divisor assumption, global argument of \(U\), or omission of
critical strata. This is a source/domain/resonance theorem candidate,
not an exclusion of a matching pair. General N, X, CB, and SC remain
independently OPEN.


exec
/bin/bash -lc "sed -n '1,262p' ../fact_graph/facts/a47c11bc04d476f2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: a47c11bc04d476f2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2, e1a550f65eb9c368, 184062570f94c998, 4438cebb4584682f, 2abf707933a28273]
glossary_introduces: {}
external_refs: [{"key": "HunterPDE2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Revision 18 June 2014; Corollary 4.10 and Theorem 4.11, p.99 (gradient Hilbert norm and variational inverse); Theorem 4.23, p.106, and Theorem 4.25, pp.108–109 (complete Dirichlet Laplace eigenbasis). Precise specialization and hypotheses in proof Section 0.3. Original browser text read with proofs; local PDF download failed. Related native arXiv search 0801.4893 Theorem 3.1 is not used.", "url": "https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf"}, {"key": "TaoRiesz2009", "authors": ["Terence Tao"], "title": "245B, Notes 12: Continuous functions on locally compact Hausdorff spaces", "year": 2009, "cited_for": "Theorem 24, compact specialization, Definition 8 and full Section 2 proof: a positive linear functional on continuous functions on a compact metric space is a unique finite positive Radon measure. Applied with the explicit uniform-mass and smooth-to-continuous extension check in proof Section 0.2. Native arXiv theorem search performed; returned model-theoretic proofs not imported.", "url": "https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/"}, {"key": "CPQ1505Comparison", "authors": ["Luis A. Caffarelli", "Stefania Patrizi", "Veronica Quitalo"], "title": "On a long range segregation model", "arxiv": "1505.05433v3", "year": 2017, "cited_for": "Lemma 8.5, printed pp.35–36, COMPARED BUT NOT APPLIED: its finite-perimeter hypothesis for the positivity set is not established here. Exact statement, surrounding definitions and complete proof reread; the present positive-part classification is proved directly.", "role": "consulted_not_applied"}]
---

## statement
# Full-shell positive-part and amplitude measures with the actual source remainder

Fix k>0 and d in the unit sphere S^2 before choosing two nonempty bounded
open subsets D_-,D_+ of R^3 with closure(D_-) compactly contained in D_+.
Each complete boundary Gamma_± is smooth, embedded and one-sided; each
material is path connected, and each complete boundary and own exterior
G_±=R^3 minus closure(D_±) is connected. Use the single incident field
p(x)=exp(ik d.x) with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on Gamma_±, and have outgoing s_±.
Suppose their full complex far fields agree, in the convention
s_±(R theta)=exp(ikR)F_far(theta)/(4pi R)+O(R^-2).

Set Omega=D_+ minus closure(D_-), U=U_-, and
q=partial_nu- U, r=partial_nu+ U on the respective complete walls.
The normals nu_± point out of their materials; the shell-outward normal
is n=-nu_- at Gamma_- and n=nu_+ at Gamma_+. Fact ccec61f8b1a236b2
supplies the actual common smooth field on closure(Omega), with U=0
on both walls. Set Phi_k(z)=exp(ik|z|)/(4pi|z|) and
L_-(x)=integral_Gamma- Phi_k(x-y)q(y)dS_y,
L_+(x)=integral_Gamma+ Phi_k(x-y)r(y)dS_y.
All surface integrals use Euclidean area. No source is freely prescribed.
Put
  W=U/p, Psi=L_-/p=a+i b, f=a-1=-Re W, b=-Im W,
  D=d.grad, E={x in Omega:f(x)>0}, T=f_+ on Omega and zero elsewhere,
  h=1_E Db,
where t_+=max(t,0), and h here is a scalar load, not a shape control.
Distributions and measures below are on R^3 unless explicitly restricted.

For each real phi define tests of this same field,
  f_phi=-Re(exp(-i phi)W), b_phi=-Im(exp(-i phi)W),
  E_phi={f_phi>0} in Omega, T_phi=(f_phi)_+ extended by zero.
Let H be any smooth nondecreasing function on R, zero on (-infinity,0],
one on [1,infinity), and beta_epsilon(t)=integral_0^t H(s/epsilon)ds
for epsilon>0. Define the positive volume measures
  mu_(epsilon,phi)=1_Omega epsilon^-1 H'(f_phi/epsilon)
                                      |grad f_phi|^2 dx.
The notation H^2 denotes two-dimensional Hausdorff measure; a bar on
a scalar or function denotes complex conjugation.

The following is one necessary-condition and source-audit theorem.

1. Full positive-part measures. U=p-L_- in G_- and L_+=p in D_+.
One has Delta f_phi=2k Db_phi and Delta b_phi=-2k Df_phi.
The measures mu_(epsilon,phi) converge, for the full epsilon limit,
weakly against every continuous compactly supported test, to a finite
positive measure mu_phi. With
Z_(phi,reg)={x in Omega:f_phi(x)=0, grad f_phi(x)!=0}, its COMPLETE formula is
  mu_phi=|grad f_phi| H^2 restricted to Z_(phi,reg)
       +(-Re(exp(-i phi)q/p))_+ dS restricted to Gamma_-
       +( Re(exp(-i phi)r/p))_+ dS restricted to Gamma_+.
It has no mass at any critical point of the zero level, including
critical points on either physical wall. No finite-perimeter assumption
on E_phi is made. Globally,
  Delta T_phi=2k 1_Ephi Db_phi dx+mu_phi,
  mu_phi(R^3)=-2k integral_Ephi Db_phi.
The independent period conclusion of fact e1a550f65eb9c368 implies
T_phi!=0 for every phi. This alone is not asserted to imply
mu_phi(R^3)>0. Write mu=mu_0. The distinct, strict energy identity is
  integral_E T Db=-(1/(2k)) integral_Omega |grad T|^2<0.

2. Complete distributional source, current and Fourier kernel.
  (Delta+k^2)(pT)=p[mu+2k h dx+2ik DT dx],
  div[1_E(grad f-2k b d)]=mu-2k b D1_E.
The last term is a distribution, defined by
  <b D1_E,v>=-integral_E(v Db+b Dv)
for a smooth compactly supported test v. No degenerate-level remainder
of this signed distribution is deleted or asserted to be a finite measure.
For real v its exact source pairing is
  <b D1_E,v>=-Im integral_Gamma- q(y) integral_E p(x)^-1
       [v(x)(D_x Phi_k(x-y)-ik Phi_k(x-y))+Dv(x)Phi_k(x-y)]dx dS_y.
DT=1_E Df is the bounded weak derivative of the zero extension.

Use hat v(eta)=integral exp(-i eta.x)v(x)dx, extended to compact
measures and distributions. For eta=xi-kd and every real xi,
  hat mu(eta)+2k hat h(eta)=-|eta|^2 hat T(eta),
  hat mu(eta)+2k hat h(eta)-2k(d.eta)hat T(eta)
                  =(k^2-|xi|^2)hat T(eta).
The same identity holds for complex xi with bilinear squares. On the
characteristic sphere xi=k theta it is an exact factorization, retaining
the load. In particular
  integral x_i dmu+2k integral_E x_i Db=0,
  integral x_i x_j dmu+2k integral_E x_i x_j Db
                                =2 delta_ij integral T
for 1<=i,j<=3.

For a smooth real weight v near closure(Omega), define
  K_(E,v)(y)=integral_E v(x)p(x)^-1
                          [D_x Phi_k(x-y)-ik Phi_k(x-y)]dx.
Then
  integral v dmu=integral T Delta v
                         -2k Im integral_Gamma- q K_(E,v).
For real eta let K_eta be the same kernel with v(x)=exp(-i eta.x)
and Z_eta=integral_Gamma- q K_eta. The correct complex-weight formulas are
  hat h(eta)=[Z_eta-conjugate(Z_-eta)]/(2i),
  i(d.eta)hat T(eta)=[Z_eta+conjugate(Z_-eta)]/2,
  hat mu(k(theta-d))+2ik conjugate(Z_-k(theta-d))=0.
Thus the conjugate-q contribution is retained.

Let Q1=integral_Gamma- |q| and
ell_0=max{|x-y|:x in closure(Omega),y in Gamma_-}.
For Z_q=D Psi the complete absolute bounds include
  integral_Omega |Z_q|<=Q1(k ell_0^2+ell_0),
  0<=mu(R^3)<=2k Q1(k ell_0^2+ell_0).
They follow from the locally volume-integrable kernel bound
|D_x Phi_k-ik Phi_k|<=(2k/|x-y|+|x-y|^-2)/(4pi).
The full positive Newtonian kernel Gamma_0(z)=1/(4pi|z|) gives, at EVERY x,
  T(x)=-(Gamma_0*mu)(x)-2k integral_E Gamma_0(x-z)Db(z)dz.
These potentials are finite and continuous. Hence the same actual-q
weighted load equals
  integral_E Gamma_0(x-z)Db(z)dz
                  =-[T(x)+(Gamma_0*mu)(x)]/(2k),
and is strictly negative wherever T(x)>0. No independent opposite
physical bound is claimed.

3. Complete positive Dirichlet inverse and its mixed source pairing.
Let A=-Delta with zero Dirichlet conditions on the full Omega and
G_D=A^-1:H^-1(Omega;R)->H_0^1(Omega;R) be its variational inverse:
integral grad(G_D ell).grad v=<ell,v>. Here H_0^1 is the Sobolev
closure of real smooth compactly supported functions, and H^-1 its dual.
For v in real L^2(Omega), define Dv by <Dv,chi>=-integral v Dchi,
and Bv=-D G_D Dv. With the real L^2 pairing <.,.>,
  <Bv,w>=integral grad(G_D Dv).grad(G_D Dw),
  0<=B<=I, B1=0,
  b=2k G_D Df, Af=4k^2 Bf, h=-2k 1_E Bf,
  mu(R^3)=4k^2<Bf,1_E>,
  ||grad T||_2^2=4k^2<Bf,T>.
If S=(-f)_+, then <Bf,T>=<BT,T>-<BS,T>.
For every real constant c,
  0<=mu(R^3)<=4k^2 |E|^(1/2)||f-c||_2,
  ||grad T||_2^2<=4k^2||f-c||_2||T||_2,
  ||grad f||_2^2=4k^2<Bf,f><=4k^2||f||_2^2.
The existing nonzero U implies the first Dirichlet eigenvalue lambda_1<=k^2;
a condition lambda_1>4k^2 cannot apply to such a pair.

For a COMPLETE real L^2 orthonormal Dirichlet Laplace eigenbasis e_j
with eigenvalues lambda_j>0, all multiplicities retained,
  <Bf,1_E>=sum_j lambda_j^-1
                     (integral_Omega f D e_j)(integral_E D e_j),
  integral f D e_j=Re integral_Gamma- q(y)
                 integral_Omega p(x)^-1 Phi_k(x-y)D e_j(x)dx dS_y.
The series converges by the energy Cauchy--Schwarz inequality. Equivalently,
  mu(R^3)=4k^2 Re integral_Gamma- q(y)J_E^src(y)dS_y,
  J_E^src(y)=integral_Omega (B1_E)(x)p(x)^-1 Phi_k(x-y)dx.
No mode with lambda_j=k^2 is removed.

B is not positivity preserving. Moreover, in any fixed interior ball
of this same shell, its off-diagonal kernel is
  D_xD_y G_D(x,y)
   =[|x-y|^2-3(d.(x-y))^2]/[4pi|x-y|^5]-D_xD_y H_D(x,y),
where H_D is smooth on a smaller ball times itself. Nonnegative smooth
test bumps in disjoint sufficiently small balls give cross pairings
of either strict sign. This tests only an operator inference in the
original shell; these bumps are not asserted to be physical f or q.

4. The full outgoing residual and the angular-method boundary.
Set
  Q(theta)=integral_Gamma- exp(-ik theta.y)q(y)dS_y=-F_far(theta),
  A_E(theta)=-ik(1+d.theta) integral_E exp(-ik(theta+d).x)dx,
  C_k(z)=cos(k|z|)/(4pi|z|), H_k(z)=sin(k|z|)/(4pi|z|),
  K_E^C(y)=integral_E p(x)^-1[D_x C_k(x-y)-ik C_k(x-y)]dx,
  K_E^H(y)=integral_E p(x)^-1[D_x H_k(x-y)-ik H_k(x-y)]dx.
K_(E,1)=K_E^C+i K_E^H has the mathematical compact distributional
source -p^-1 D1_E and outgoing far field A_E. One has A_E(-d)=0
but A_E is not identically zero and ||A_E||_2<=4k sqrt(pi/3)|E|.
The exact actual-source residual is
  integral_E Db=Im integral_Gamma- q K_E^C
        +k/(16pi^2) Re integral_S2 Q(theta)A_E(-theta)dS_theta,
  mu(R^3)=-2k integral_E Db.
The radiation term is bounded in absolute value by
k||Q||_2||A_E||_2/(16pi^2); it is a bilinear cross pairing, not a norm.
Both original wall fluxes obey
  integral_Gamma- partial_nu- b
   =integral_Gamma+ partial_nu+ b
   =k||Q||_2^2/(16pi^2),
while integral_Omega Db=0. No wall is discarded.

For every finite superposition v(x)=sum_l c_l exp(ik theta_l.x),
theta_l in S^2 and c_l complex, regarded only as a mathematical test,
  integral |v|^2 dmu
   =2 integral T(|grad v|^2-k^2|v|^2)
                      -2k Im integral_Gamma- q K_(E,|v|^2).
Spatial positivity of mu does not supply the separate hypothesis of
fact 4438cebb4584682f: a complex-linear Hermitian functional L on
sphere polynomials with L(1)=0 and L(conjugate(P)P)>=0 when P(d)=0.
That fact is used only for this hypothesis comparison and its permitted
bounded example L(P)=integral[P(theta)-P(d)]d sigma(theta), where
sigma is a finite positive angular measure; the signed representative
sigma-sigma(S^2)delta_d need not vanish. Fact 2abf707933a28273 retains
its actual-source projection limitation: strict coercivity removes
the prescribed plane, whereas its nonnegative angular projection
retains a nonzero null source. Neither fact is used as a source
realization theorem. In particular the nonzero test pT is NOT a
homogeneous Helmholtz field in Omega; its real envelope would otherwise
be harmonic with zero trace, forcing T=0.

5. Direct full amplitude measure, phase average, and strict necessity.
Put rho=|U|, J=Im(conjugate(U)grad U), Z={U=0} in Omega.
Let R be the set of points of Z near which Z is an embedded real
analytic hypersurface and grad U!=0. On an oriented local sheet let
a_R=partial_nR U, with nR either unit normal. R can be EMPTY.
Use only the INTERIOR geometry conclusion of fact184062570f94c998:
Z minus R is locally H^2-null, and Z has locally finite H^2 measure.
No source-ball estimate at a wall is imported from it.

Extend rho and rho_epsilon=sqrt(|U|^2+epsilon^2)-epsilon by zero.
The positive volume measures
  lambda_epsilon
   =1_Omega [|J|^2+epsilon^2|grad U|^2]
                          /( |U|^2+epsilon^2 )^(3/2) dx
converge for the full limit to the finite positive measure
  nu=Delta rho+k^2 rho dx.
Its COMPLETE classification and mass are
  nu=1_(Omega minus Z) |J|^2/rho^3 dx
       +2|a_R| H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+,
  nu(R^3)=k^2 integral_Omega rho.
There is no additional measure on Z minus R or either wall-critical
set. In particular the interior-sheet coefficient is TWO. No global
argument of U, parameter differentiation or rough-component extension
is asserted.

The original full far fields give
  integral_Gamma- q/p=integral_Gamma+ r/p.
Thus for every phi,
  mu_phi(Gamma_- union Gamma_+)
   =( ||Re(exp(-i phi)q/p)||_1
                         +||Re(exp(-i phi)r/p)||_1 )/2.
The finite measure average bar_mu=(2pi)^-1 integral_0^(2pi)mu_phi dphi
is well defined by continuous test pairings. With
j_0=Im(conjugate(W)grad W), and quotients assigned zero on Z,
  Delta rho=2k 1_Omega Im(conjugate(W)DW)/rho dx+pi bar_mu,
  pi bar_mu=1_(Omega minus Z) |j_0|^2/rho^3 dx
       +2|a_R|H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+.
All displayed nonnegative integrals are finite. In local arguments
theta=arg U, the complete balance is
  k^2 integral_Omega |U|
   =integral_(Omega minus Z) |U||grad theta|^2
       +2 integral_R |partial_nR U|dH^2
       +||q||_L1(Gamma-)+||r||_L1(Gamma+).
The nonzero phase-period clause of fact e1a550f65eb9c368 makes its first
integral strictly positive. Hence the SAME actual pair necessarily obeys
  ||q||_1+||r||_1+2 integral_R |partial_nR U|dH^2
                                      < k^2 integral_Omega |U|.

This is a full-source necessary-condition and method-limit theorem.
It supplies no outgoing reverse inequality, original-pair contradiction,
equal-data deformation, general CB or SC uniqueness, or novelty claim.
All formulas retain the fixed unit plane, both original walls, every
resonant mode, and every nodal contribution. A hypothetical general pair
has not been constructed or excluded.


exec
/bin/bash -lc "sed -n '1,302p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.


exec
/bin/bash -lc "rg -n -i -A 12 -B 3 'do not cite|must not cite|banned|prohibit|禁止引用' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
codex
The three cited facts are present and use the same nested-obstacle setting. I’m checking the rough phase composition and potential estimates next, then the energy minimum and radiation identities.

exec
/bin/bash -lc "sed -n '350,777p' ../fact_graph/facts/ddd197d425ff2446.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof of the original-source and full-resonance trace-cost theorem

Stage 20261014T075449Z; N round04. **AUTHOR_UNVERIFIED.**
This is one proof with internal steps. None of those steps is cited as
a separately accepted fact. The complete definitions are in STATEMENT.md.

## 0. Exact accepted entrance

The mathematical predecessors used are the following, at these scopes.

* **a47c11bc04d476f2**, assertion 5 and proof §§9.1–9.3: the actual
  smooth matching field has compactly supported Lipschitz
  \(\widetilde\rho\), with
  \[
  L\widetilde\rho=a\,dx+\sigma,\quad
  \sigma=2|a_{\mathcal R}|\mathcal H^2|_{\mathcal R}
          +|q|dS|_{\Gamma_-}+|r|dS|_{\Gamma_+}\ge0.       \tag{0.1}
  \]
  The volume density is integrable, the entire measure is finite, and
  its stated singular pieces are complete. In particular the remaining
  interior zero set has zero volume and carries no extra singular
  measure, and neither wall-critical set carries an extra measure.
  Its proof §0.3 supplies the complete real Dirichlet eigenbasis and
  its energy-norm completeness; no eigenvalue is removed.
* **ccec61f8b1a236b2**, statement and proof §§0.1–0.2, 0.5, 1, 2, 3,
  and 5 at the interfaces used here: the matching field is smooth on
  the closed shell, is the original \(U_-\) throughout \(G_-\), and
  equals \(U_+\) throughout \(G_+\). The complete own-fluid outgoing
  Dirichlet problem is uniquely solvable at every fixed real \(k>0\),
  with bounded \(H^{1/2}\)-to-local-\(H^1\) solution map and weak normal
  map. Its outgoing Green function is symmetric in its two variables.
  Homogeneous solutions are real analytic in open fluid, and smooth
  zero-wall eigenfunctions are smooth up to each complete wall. Zero
  Cauchy data on an open smooth wall patch allow zero extension and
  continuation. The actual \(q\) and \(r\) have no constant complex
  phase on any nonempty open patch where nonzero; their nonzero sets
  are dense on their walls. These conclusions require no analytic wall.
* **2abf707933a28273**, analytic addendum A–B, supplies the same
  exterior continuity, trace/lift, and local regularity framework at
  the explicit smooth-domain hypotheses above. Its operator named
  \(\Lambda\) in the main statement is a single-layer operator and is
  not the \(\Lambda_+^{\rm out}\) used here. Its finite-codimension
  inequalities are not used in this proof.

The full hypotheses of these inputs match the original nested pair in
STATEMENT.md. The proof does not import a regular-divisor hypothesis
from e1a550f65eb9c368, a source-variation estimate, or an analytic-wall
hypothesis from another fact. Standard analytic source locations and
their precise specializations are recorded in DEPENDENCIES.md and
SOURCE_READINGS.md. No new external theorem is used as an unverified
black box.

The shell is connected. For \(x\in\Omega\), choose a path in the connected
open \(G_-\) from \(x\) to a point outside \(\overline{D_+}\). Before
its first exit from \(D_+\) it lies in \(\Omega\). Near that exit it
meets the inward collar of \(\Gamma_+\). A sufficiently small entire
inward collar avoids \(D_-\) by strict nesting and is connected because
\(\Gamma_+\) is connected. Thus every shell point is connected to this
one collar. The field \(U\) is not identically zero on any open fluid
set: analyticity and the connected own exterior would otherwise give
\(U=0\) at infinity, whereas \(U=p+O(|x|^{-1})\).

The elementary identity
\[
|\nabla U|^2=|\nabla\rho|^2+\rho a
             =|\nabla\rho|^2+\mu                         \tag{0.2}
\]
holds off \(Z\), hence almost everywhere. It follows by applying
\(|U|^2|z|^2=|\operatorname{Re}(\overline Uz)|^2+
|\operatorname{Im}(\overline Uz)|^2\) to each derivative.
In particular \(\mu\) is a bounded nonnegative function.

## 1. The unique original weighted residual and its positive gap

Let \(m_a=\vartheta_*(a\,dx)\), a finite measure on the circle. Pullback
\(\varphi\mapsto\varphi\circ\vartheta\) is an isometry from \(L^2(m_a)\)
onto \(T_a\), so \(T_a\) is closed. Its orthogonal projection \(P_a\)
exists by the Hilbert projection argument. The projection commutes with
conjugation. It is also an \(L^\infty\) contraction. For a real bounded
\(g\), orthogonality against the indicator of a measurable phase set
shows \(P_ag\le\|g\|_\infty\): otherwise testing on the set where that
inequality fails contradicts the equality of the integrals of \(g\)
and \(P_ag\) on that set. The lower bound is identical. Applying this
to \(\operatorname{Re}(e^{-i\alpha}g)\) for a countable dense set of
angles \(\alpha\) gives \(|P_ag|\le\|g\|_\infty\) for complex \(g\).
Representatives can be chosen bounded also on exceptional phase sets.

We need a local consequence of the actual conormal phase. There is
a nonzero inner-wall patch on which a real local argument of \(q\)
has a nonzero tangential derivative at some point. Indeed a nonzero
patch exists by dense nonvanishing; if every derivative of its local
argument were zero on a connected smaller patch, that argument would
be constant there, contrary to ccec61f8b1a236b2.

In inward shell normal coordinates \((y_1,y_2,n)\) at such a point,
\[
U(y,n)=nA(y,n),\qquad
A(y,n)=\int_0^1\partial_nU(y,sn)\,ds,\qquad A(y,0)=q(y).
\]
After shrinking, \(A\ne0\), and its argument \(\theta\) is smooth up to
\(n=0\). The nonzero tangential derivative allows the coordinates
\((\theta,y_2,n)\) on a product box \(I\times J\times[0,n_0)\).
Here \(a=\rho|\nabla\theta|^2>0\) when \(n>0\).

Suppose a smooth shell field \(g\) equals a measurable function of
\(\vartheta\) in \(H_a\). On this box the equality holds Lebesgue
almost everywhere. Choose a smooth unit-integral averaging weight
on a smaller rectangle in \((y_2,n)\), with \(n\) bounded away from
zero. Fubini identifies the phase function for almost every
\(\theta\in I\) with the average of the smooth function
\(g(\theta,y_2,n)\). This supplies a smooth representative on \(I\).
The equality with \(g\) then holds everywhere in the interior box by
continuity, and up to \(n=0\) by its smooth extension.

Apply this to \(g=e\in\mathcal E\cap T_a\). Its zero wall trace makes
that smooth phase representative zero throughout \(I\), hence \(e=0\)
on an open interior box. Analytic continuation in the connected shell
gives \(e=0\) everywhere. Thus
\[
\mathcal E\cap T_a=\{0\}.                               \tag{1.1}
\]
The map \((I-P_a)|_{\mathcal E}\) is injective and has finite-dimensional,
closed image. Projection of \((I-P_a)p\) onto that image gives an
existing and unique \(e_a\). Since \(p-e_a\) is bounded on the closed
shell, the contraction just proved gives bounded \(\phi_a,\psi_a\).
The normal equations, first against \(T_a\) and then against
\((I-P_a)\mathcal E\), give
\[
F_a(e)=0\quad(e\in\mathcal E),\qquad
P_a\psi_a=0,\qquad F_a(p)=F_a(p-e_a-\phi_a)=\delta_a^2.   \tag{1.2}
\]
If \(e_j\) is a real-valued basis of the real eigenspace, its complex
span is the whole \(\mathcal E\). Put \(u_j=(I-P_a)e_j\). The matrix
\(C_{ij}=\int a u_i u_j\) is positive definite by (1.1), and
\[
e_a=\sum_j(C^{-1}\beta)_j e_j,\qquad
\beta_i=\int a[(I-P_a)p]u_i.                            \tag{1.3}
\]
This fixes every original minimizing coefficient. This matrix \(C\)
is distinct from the possibly singular nodal Gram matrix later.

We next prove the strict gap, using the original plane. If
\(\delta_a=0\), then \(g=p-e_a\) is a phase function in \(H_a\). The
same box argument gives \(g=h(\theta)\) smoothly there. Its wall
trace is \(p\), so \(|h(\theta)|=1\) throughout \(I\), hence
\(|g|=1\) on an open interior box. The real analytic function
\(|g|^2-1\) vanishes throughout the connected shell. On a small ball
choose a real argument \(\eta\) of \(g\). From
\(L(e^{i\eta})=0\) we obtain
\[
\Delta\eta=0,\qquad |\nabla\eta|^2=k^2,\qquad
0=\Delta|\nabla\eta|^2=2|\operatorname{Hess}\eta|^2.
\]
Therefore on that ball \(g=c e^{i\xi\cdot x}\), with real \(\xi\),
\(|\xi|=k\), and \(|c|=1\). Analytic continuation extends this fixed
plane to the shell. Its complete outer trace equals \(p\).
If \(\xi-kd\ne0\), the continuous function
\((\xi-kd)\cdot x\) on the connected wall would lie in one discrete
coset of \(2\pi\mathbb Z\), hence be constant. The entire wall would
lie in an affine plane. A compact embedded surface without boundary
cannot do that: its local surface charts would be open subsets of
that plane, so its nonempty compact image would be both open and
closed in the plane. Thus \(\xi=kd\), \(c=1\), and \(e_a=0\).

We would consequently have \(p=h(\theta)\) on the phase box.
Differentiating \(p\) shows \(\nabla\theta\) is parallel to \(d\)
there: \(h'(\theta)\ne0\), since \(\nabla p=ikpd\ne0\).
The analytic vector \(J\times d\) is zero on that box and therefore
throughout \(G_-\).

Choose \(R\) so large that the whole obstacle lies in \(B_R\) and
\(|U/p-1|<1/2\) whenever \(|x|>R\). For each real \(t\), the points
\(x=td+y\), \(y\perp d,\ |y|>R\), lie in the open fluid. The principal
argument of \(U/p\) is well defined there. Its transverse derivatives
are zero because \(J\times d=0\). The exterior of a disk in the
two-dimensional plane \(d^\perp\) is connected; its argument is
constant in \(y\), and tends to zero as \(|y|\to\infty\).
Thus \(U/p\) is real on this open region. Its imaginary part is real
analytic, so \(H=U/p\) is real throughout the connected \(G_-\).
The demodulated equation
\[
\Delta H+2ik\,d\cdot\nabla H=0
\]
then gives \(\Delta H=0\) and \(d\cdot\nabla H=0\).
From every point in a sufficiently high forward half-space, the
forward ray stays in fluid. On that ray \(H\) is constant and tends
to one by the outgoing asymptotic. Hence \(H=1\) on that half-space
and, by continuation, throughout \(G_-\). This contradicts the zero
trace of \(U\) on the nonempty inner wall, since \(p\) never vanishes.
We have proved
\[
\delta_a^2>0.                                          \tag{1.4}
\]
No phase function was differentiated before the local averaging
argument made it smooth, and no global argument of \(U\) was chosen.

## 2. Full positive-measure traces and the literal source

Write \(M_0=\|\widetilde\rho\|_\infty\) and
\(M_1=\|\nabla\widetilde\rho\|_\infty\). For
\(h\in C_c^\infty(\mathbb R^3;\mathbb C)\), (0.1) gives
\[
\begin{split}
\int |h|^2d\nu
&=-2\operatorname{Re}\int\overline h\,
                 \nabla\widetilde\rho\cdot\nabla h
                   +k^2\int\widetilde\rho|h|^2\\
&\le2M_1\|h\|_2\|\nabla h\|_2+k^2M_0\|h\|_2^2
 \le C\|h\|_{H^1(\mathbb R^3)}^2.                       \tag{2.1}
\end{split}
\]
Positivity gives the same bound for both submeasures \(a\,dx\) and
\(\sigma\). Completion from smooth functions defines their continuous
\(H^1\) traces into the corresponding weighted \(L^2\) spaces.
The \(a\,dx\) trace is the ordinary Lebesgue representative: from
smooth approximants choose an almost-everywhere Lebesgue-convergent
subsequence and a weighted-\(L^2\) almost-everywhere-convergent
subsequence. Absolute continuity of \(a\,dx\) identifies the limits.
On every compact regular sheet patch, and on each smooth physical
wall, the ordinary local surface trace estimate gives the same
limit. Weights are bounded on each such compact patch; the accepted
classification leaves no additional singular piece to interpret.

A bounded \(H^1\) extension from the smooth shell is obtained by
reflection in finitely many wall charts, a partition of unity, and a
compact cutoff. It is only a Sobolev extension, with no PDE assertion
in material. The resulting measure traces are extension independent.
Indeed if \(h=0\) almost everywhere in \(\Omega\), then
\(\nabla h=0\) there almost everywhere. Identity (2.1), including its
equality, extends by density to \(H^1\), and its right side is zero
because \(\widetilde\rho,\nabla\widetilde\rho\) are supported in the
closed shell and the integrals are volume integrals. Thus
\(\operatorname{Tr}_\nu h=0\). Apply this to the difference of two
extensions. This proves the full shell bound and trace independence
claimed in A.

Since \(\psi_a\) is bounded and \(a\in L^1\), \(f_a=a\psi_a\in L^1\).
For all \(w\in H^1(\Omega)\),
\[
\int_\Omega |a\psi_a\overline w|
 \le\|\psi_a\|_{L^2(a\,dx)}\|w\|_{L^2(a\,dx)}
 \le C\delta_a\|w\|_{H^1(\Omega)}.                      \tag{2.2}
\]
The same ambient inequality on compactly supported tests proves that
the zero-extended density is in \(H^{-1}(\mathbb R^3)\), with compact
support in \(\overline\Omega\). This is one literal functional on
all \(H^1\), not just an unspecified extension from \(H^1_0\), and it
has no surface delta.

For completeness recover the full ball bound, also present in the
accepted amplitude proof. Choose a smooth \(0\le\chi\le1\), equal to
one on \(B_1\) and supported in \(B_2\). Testing (0.1) with
\(\chi((\,\cdot-x)/s)\), using positivity and then the absolute
gradient bound, gives uniformly in \(x\) and \(0<s\le1\),
\[
\nu(B_s(x))\le
 M_1s^2\|\nabla\chi\|_{L^1}
   +k^2M_0s^3\|\chi\|_{L^1}\le C_0s^2.                 \tag{2.3}
\]
Thus \(|f_a|\,dx\le\|\psi_a\|_\infty\nu\) yields the same
\(C_as^2\) estimate for the variation of the actual source.
It has no atoms. Layer integration, first excluding a ball of
radius \(\eta>0\) and then letting \(\eta\downarrow0\), gives
\[
\int_{|x-y|<s}\frac{|f_a(y)|}{|x-y|}\,dy
 \le \frac{|f_a|(B_s(x))}{s}
       +\int_0^s\frac{|f_a|(B_u(x))}{u^2}\,du
 \le2C_as.                                             \tag{2.4}
\]
This bound holds at all centers, including every critical point on
either wall. It does not assert that \(a\) or \(f_a\) is bounded.

## 3. The actual outgoing response and its complete-wall modulus

First construct \(W=\Phi_k*f_a\) in local \(H^1\). On any fixed bounded
target region cut off \(\Phi_k\) by a smooth compact function equal to
one on a ball containing all differences between that region and
\(\operatorname{supp}f_a\). The truncated kernel \(K\) is integrable,
and \(LK=-\delta_0+g\), where \(g\) is smooth, compactly supported and
away from the origin. Its Fourier transform is bounded at finite
frequency since \(K\in L^1\). At large frequency
\[
(k^2-|\xi|^2)\widehat K=-1+\widehat g
\]
gives \(|\widehat K|\le C(1+|\xi|^2)^{-1}\).
Hence multiplication by \(\widehat K\) maps \(H^{-1}\) to \(H^1\),
by the defining weighted Fourier norms. This proves the local
\(H^1\) assertion without dividing by the real-frequency denominator
near \(|\xi|=k\). The compact \(L^1\) source also gives the outgoing
asymptotic directly from the kernel.

The trace of \(W\) on the complete inner wall belongs to \(H^{1/2}\).
The accepted outgoing solution operator therefore constructs
\[
v_a=W-K_-(\operatorname{Tr}_-W),\quad Lv_a=-f_a,\quad
\operatorname{Tr}_-v_a=0.                              \tag{3.1}
\]
The difference of two such responses would be an outgoing homogeneous
zero-Dirichlet field in connected \(G_-\), hence zero. This proves
existence and uniqueness with the actual outgoing boundary condition.

The integral defining \(W(x)\) is absolutely finite at every point,
and uniformly bounded, by (2.4) for its near part and finite total
source mass for its far part. Let \(h=|x-x'|\le1/8\). On the union
of the \(3h\)-balls about \(x,x'\), both singular integrals are \(O(h)\)
by (2.4), enlarging the relevant radius to \(4h\) when necessary.
On the complement, the segment joining \(x,x'\) stays at a distance
comparable to \(|x-y|\) from \(y\), and the mean-value estimate gives
\[
|\Phi_k(x-y)-\Phi_k(x'-y)|
 \le C h\big(|x-y|^{-2}+k|x-y|^{-1}\big).               \tag{3.2}
\]
For \(3h\le|x-y|\le1\), each dyadic annulus contributes \(O(h)\)
to the inverse-square part by (2.3); there are
\(O(1+|\log h|)\) annuli. The inverse-distance part contributes
\(O(h)\) after summing its geometric series. For distances at least
one, the derivative of the kernel is bounded and the finite source
mass contributes \(O(h)\). Thus
\[
|W(x)-W(x')|\le C h(1+|\log h|).                       \tag{3.3}
\]
The constants can be fixed for the source. This is a potential
difference estimate, not an estimate of its gradient.

The correction \(K_-(\operatorname{Tr}_-W)\) is a homogeneous
\(H^1_{\rm loc}\) Helmholtz field throughout the open \(G_-\).
Accepted interior regularity makes it smooth on every slightly
enlarged compact subset of \(G_-\). Its local Lipschitz bound combines
with (3.3) to give the asserted modulus for \(v_a\).
Strict nesting puts the compact complete \(\Gamma_+\), with a full
neighborhood on both sides, inside \(G_-\). Hence the estimate includes
the entire outer wall. It gives no regularity through the inner
material, and no global \(C^1\) estimate at nodes.

Here is a literal Green representation with the entire source retained.
Write \(\mathcal G_-(x,y)=\Phi_k(x-y)-H_-(x,y)\). For \(x\) in a compact
\(K\Subset G_-\), symmetry gives \(H_-(x,y)=H_-(y,x)\).
As a function of \(y\), the latter is the homogeneous outgoing
solution with the smooth inner-wall data \(\Phi_k(y-x)\).
Because \(x\) stays a positive distance from \(\Gamma_-\), accepted
boundary and interior estimates bound \(H_-(x,y)\) and the needed
\(x\)-derivatives uniformly for \(y\in\overline\Omega\).
In particular \(\int H_-(x,y)f_a(y)\,dy\) is absolutely convergent.

To identify it with the correction in (3.1), first cut \(f_a\) off
within distance \(1/j\) of \(\Gamma_-\). Denote the resulting density
by \(f_j=a\psi_a\eta_j\), with \(0\le\eta_j\le1\) and
\(\eta_j\to1\) in \(\Omega\). Then \(f_j\to f_a\) in \(L^1\)
and in ambient \(H^{-1}\): inequality (2.2) applied to
\(\psi_a(1-\eta_j)\) bounds the latter norm by its \(L^2(a\,dx)\)
norm, which tends to zero. For \(f_j\), separation from the wall
justifies exchanging its integral with the bounded outgoing
Dirichlet operator, so its correction equals \(\int H_-f_j\).
These integrals converge uniformly on \(K\) by the preceding kernel
bound and \(L^1\) convergence. The operator construction converges
in local \(H^1\) by the \(H^{-1}\)-to-\(H^1\) estimate and the accepted
exterior map. The limits agree. Together with (2.4) this proves the
literal absolutely convergent formula \(\int \mathcal G_-f_a\).
It is not an \(H^{-1}\) pairing against a pole kernel presumed to be
in \(H^1\).

## 4. Full Green law, resonant compatibility, and signed complement

For zero-trace \(w\), the weak equation is \(Q(v_a,w)=F_a(w)\).
Because \(F_a\) is defined on all \(H^1(\Omega)\), the continuous
functional \(Q(v_a,w)-F_a(w)\) descends to the complete two-wall
trace space. A bounded lift defines \(q_{v_a},r_{v_a}\in H^{-1/2}\)
and gives exactly (A), with the inner minus sign from
\(n_\Omega=-\nu_-\). This also proves independence of the lift.
The global source in \(G_-\) is only the volume density \(f_a\);
there is no delta on \(\Gamma_+\). Testing across that wall shows
that the shell conormal equals the exterior conormal. Therefore
\(r_{v_a}=\Lambda_+^{\rm out}t_a\).

For \(z\in\mathcal E\), (1.2) gives \(Q(v_a,z)=F_a(z)=0\).
Alternatively integrate by parts on the smooth \(z\), using \(Lz=0\):
\[
Q(v_a,z)=\int_{\Gamma_+}t_a\overline{r_z}\,dS
          -\int_{\Gamma_-}\operatorname{Tr}_-v_a\,
                                      \overline{q_z}\,dS
        =\int_{\Gamma_+}t_a\overline{r_z}\,dS.           \tag{4.1}
\]
Thus all the conormal compatibility conditions are retained. Testing
(A) with \(v_a\) and taking real parts gives the complete energy
identity in A. In particular its outer Hermitian work has not been
set to zero.

For an explicit full spectral description, choose the complete real
\(L^2\) orthonormal Dirichlet basis \((e_j,\lambda_j)\) from
a47c11bc04d476f2, and put \(f_j=F_a(e_j)\). The reduced solution is
\[
w_0=\sum_{\lambda_j\ne k^2}
             \frac{f_j}{\lambda_j-k^2}e_j\in H^1_0(\Omega).
                                                               \tag{4.2}
\]
Its convergence follows from
\(\sum_j|f_j|^2/\lambda_j<\infty\), which is the dual energy expansion.
The ratios \(\lambda_j^2/(\lambda_j-k^2)^2\) are bounded off the
finite eigenspace at \(k^2\). There is no positive-sign assertion for
the denominators: **every eigenvalue below \(k^2\) remains**.
The omitted resonant coefficients in this particular inverse are
retained separately below; their source coefficients vanish by (1.2).

For an arbitrary bounded \(H^1\) lift \(\ell\) of \((0,t_a)\), the
functional \(H_\ell(w)=Q(\ell,w)\) on \(H^1_0\) annihilates
\(\mathcal E\) by (4.1). Let \(R_D\) be the full reduced inverse
defined by (4.2) for any such compatible functional, and let
\(\Pi_{\mathcal E}\) be the \(L^2\) projection onto the whole
\(\mathcal E\). Then
\[
h_{t_a}=\ell-R_DH_\ell-\Pi_{\mathcal E}\ell
\]
is homogeneous, has traces \((0,t_a)\), and is \(L^2\)-orthogonal to
\(\mathcal E\). The definition is independent of the lift: for a
zero-trace difference \(\eta\),
\(R_D[Q(\eta,\cdot)]=\eta-\Pi_{\mathcal E}\eta\), by the complete
spectral expansion. Consequently
\[
v_a|_\Omega=w_0+h_{t_a}+e_v,\quad e_v\in\mathcal E,\qquad
r_{w_0}+r_{h_{t_a}}+r_{e_v}=\Lambda_+^{\rm out}t_a,
\quad q_{v_a}=q_{w_0}+q_{h_{t_a}}+q_{e_v}.              \tag{4.3}
\]
The source functional used for \(w_0\)'s conormals is the same \(F_a\).
The outgoing response determines \(t_a\) and \(e_v\) through the full
coupling, rather than selecting a zero resonant representative.
This is only bookkeeping for the already unique response, and is
not an inversion of a resonant real-frequency shell problem.


exec
/bin/bash -lc "sed -n '10,262p' ../fact_graph/facts/a47c11bc04d476f2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Full-shell positive-part and amplitude measures with the actual source remainder

Fix k>0 and d in the unit sphere S^2 before choosing two nonempty bounded
open subsets D_-,D_+ of R^3 with closure(D_-) compactly contained in D_+.
Each complete boundary Gamma_± is smooth, embedded and one-sided; each
material is path connected, and each complete boundary and own exterior
G_±=R^3 minus closure(D_±) is connected. Use the single incident field
p(x)=exp(ik d.x) with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on Gamma_±, and have outgoing s_±.
Suppose their full complex far fields agree, in the convention
s_±(R theta)=exp(ikR)F_far(theta)/(4pi R)+O(R^-2).

Set Omega=D_+ minus closure(D_-), U=U_-, and
q=partial_nu- U, r=partial_nu+ U on the respective complete walls.
The normals nu_± point out of their materials; the shell-outward normal
is n=-nu_- at Gamma_- and n=nu_+ at Gamma_+. Fact ccec61f8b1a236b2
supplies the actual common smooth field on closure(Omega), with U=0
on both walls. Set Phi_k(z)=exp(ik|z|)/(4pi|z|) and
L_-(x)=integral_Gamma- Phi_k(x-y)q(y)dS_y,
L_+(x)=integral_Gamma+ Phi_k(x-y)r(y)dS_y.
All surface integrals use Euclidean area. No source is freely prescribed.
Put
  W=U/p, Psi=L_-/p=a+i b, f=a-1=-Re W, b=-Im W,
  D=d.grad, E={x in Omega:f(x)>0}, T=f_+ on Omega and zero elsewhere,
  h=1_E Db,
where t_+=max(t,0), and h here is a scalar load, not a shape control.
Distributions and measures below are on R^3 unless explicitly restricted.

For each real phi define tests of this same field,
  f_phi=-Re(exp(-i phi)W), b_phi=-Im(exp(-i phi)W),
  E_phi={f_phi>0} in Omega, T_phi=(f_phi)_+ extended by zero.
Let H be any smooth nondecreasing function on R, zero on (-infinity,0],
one on [1,infinity), and beta_epsilon(t)=integral_0^t H(s/epsilon)ds
for epsilon>0. Define the positive volume measures
  mu_(epsilon,phi)=1_Omega epsilon^-1 H'(f_phi/epsilon)
                                      |grad f_phi|^2 dx.
The notation H^2 denotes two-dimensional Hausdorff measure; a bar on
a scalar or function denotes complex conjugation.

The following is one necessary-condition and source-audit theorem.

1. Full positive-part measures. U=p-L_- in G_- and L_+=p in D_+.
One has Delta f_phi=2k Db_phi and Delta b_phi=-2k Df_phi.
The measures mu_(epsilon,phi) converge, for the full epsilon limit,
weakly against every continuous compactly supported test, to a finite
positive measure mu_phi. With
Z_(phi,reg)={x in Omega:f_phi(x)=0, grad f_phi(x)!=0}, its COMPLETE formula is
  mu_phi=|grad f_phi| H^2 restricted to Z_(phi,reg)
       +(-Re(exp(-i phi)q/p))_+ dS restricted to Gamma_-
       +( Re(exp(-i phi)r/p))_+ dS restricted to Gamma_+.
It has no mass at any critical point of the zero level, including
critical points on either physical wall. No finite-perimeter assumption
on E_phi is made. Globally,
  Delta T_phi=2k 1_Ephi Db_phi dx+mu_phi,
  mu_phi(R^3)=-2k integral_Ephi Db_phi.
The independent period conclusion of fact e1a550f65eb9c368 implies
T_phi!=0 for every phi. This alone is not asserted to imply
mu_phi(R^3)>0. Write mu=mu_0. The distinct, strict energy identity is
  integral_E T Db=-(1/(2k)) integral_Omega |grad T|^2<0.

2. Complete distributional source, current and Fourier kernel.
  (Delta+k^2)(pT)=p[mu+2k h dx+2ik DT dx],
  div[1_E(grad f-2k b d)]=mu-2k b D1_E.
The last term is a distribution, defined by
  <b D1_E,v>=-integral_E(v Db+b Dv)
for a smooth compactly supported test v. No degenerate-level remainder
of this signed distribution is deleted or asserted to be a finite measure.
For real v its exact source pairing is
  <b D1_E,v>=-Im integral_Gamma- q(y) integral_E p(x)^-1
       [v(x)(D_x Phi_k(x-y)-ik Phi_k(x-y))+Dv(x)Phi_k(x-y)]dx dS_y.
DT=1_E Df is the bounded weak derivative of the zero extension.

Use hat v(eta)=integral exp(-i eta.x)v(x)dx, extended to compact
measures and distributions. For eta=xi-kd and every real xi,
  hat mu(eta)+2k hat h(eta)=-|eta|^2 hat T(eta),
  hat mu(eta)+2k hat h(eta)-2k(d.eta)hat T(eta)
                  =(k^2-|xi|^2)hat T(eta).
The same identity holds for complex xi with bilinear squares. On the
characteristic sphere xi=k theta it is an exact factorization, retaining
the load. In particular
  integral x_i dmu+2k integral_E x_i Db=0,
  integral x_i x_j dmu+2k integral_E x_i x_j Db
                                =2 delta_ij integral T
for 1<=i,j<=3.

For a smooth real weight v near closure(Omega), define
  K_(E,v)(y)=integral_E v(x)p(x)^-1
                          [D_x Phi_k(x-y)-ik Phi_k(x-y)]dx.
Then
  integral v dmu=integral T Delta v
                         -2k Im integral_Gamma- q K_(E,v).
For real eta let K_eta be the same kernel with v(x)=exp(-i eta.x)
and Z_eta=integral_Gamma- q K_eta. The correct complex-weight formulas are
  hat h(eta)=[Z_eta-conjugate(Z_-eta)]/(2i),
  i(d.eta)hat T(eta)=[Z_eta+conjugate(Z_-eta)]/2,
  hat mu(k(theta-d))+2ik conjugate(Z_-k(theta-d))=0.
Thus the conjugate-q contribution is retained.

Let Q1=integral_Gamma- |q| and
ell_0=max{|x-y|:x in closure(Omega),y in Gamma_-}.
For Z_q=D Psi the complete absolute bounds include
  integral_Omega |Z_q|<=Q1(k ell_0^2+ell_0),
  0<=mu(R^3)<=2k Q1(k ell_0^2+ell_0).
They follow from the locally volume-integrable kernel bound
|D_x Phi_k-ik Phi_k|<=(2k/|x-y|+|x-y|^-2)/(4pi).
The full positive Newtonian kernel Gamma_0(z)=1/(4pi|z|) gives, at EVERY x,
  T(x)=-(Gamma_0*mu)(x)-2k integral_E Gamma_0(x-z)Db(z)dz.
These potentials are finite and continuous. Hence the same actual-q
weighted load equals
  integral_E Gamma_0(x-z)Db(z)dz
                  =-[T(x)+(Gamma_0*mu)(x)]/(2k),
and is strictly negative wherever T(x)>0. No independent opposite
physical bound is claimed.

3. Complete positive Dirichlet inverse and its mixed source pairing.
Let A=-Delta with zero Dirichlet conditions on the full Omega and
G_D=A^-1:H^-1(Omega;R)->H_0^1(Omega;R) be its variational inverse:
integral grad(G_D ell).grad v=<ell,v>. Here H_0^1 is the Sobolev
closure of real smooth compactly supported functions, and H^-1 its dual.
For v in real L^2(Omega), define Dv by <Dv,chi>=-integral v Dchi,
and Bv=-D G_D Dv. With the real L^2 pairing <.,.>,
  <Bv,w>=integral grad(G_D Dv).grad(G_D Dw),
  0<=B<=I, B1=0,
  b=2k G_D Df, Af=4k^2 Bf, h=-2k 1_E Bf,
  mu(R^3)=4k^2<Bf,1_E>,
  ||grad T||_2^2=4k^2<Bf,T>.
If S=(-f)_+, then <Bf,T>=<BT,T>-<BS,T>.
For every real constant c,
  0<=mu(R^3)<=4k^2 |E|^(1/2)||f-c||_2,
  ||grad T||_2^2<=4k^2||f-c||_2||T||_2,
  ||grad f||_2^2=4k^2<Bf,f><=4k^2||f||_2^2.
The existing nonzero U implies the first Dirichlet eigenvalue lambda_1<=k^2;
a condition lambda_1>4k^2 cannot apply to such a pair.

For a COMPLETE real L^2 orthonormal Dirichlet Laplace eigenbasis e_j
with eigenvalues lambda_j>0, all multiplicities retained,
  <Bf,1_E>=sum_j lambda_j^-1
                     (integral_Omega f D e_j)(integral_E D e_j),
  integral f D e_j=Re integral_Gamma- q(y)
                 integral_Omega p(x)^-1 Phi_k(x-y)D e_j(x)dx dS_y.
The series converges by the energy Cauchy--Schwarz inequality. Equivalently,
  mu(R^3)=4k^2 Re integral_Gamma- q(y)J_E^src(y)dS_y,
  J_E^src(y)=integral_Omega (B1_E)(x)p(x)^-1 Phi_k(x-y)dx.
No mode with lambda_j=k^2 is removed.

B is not positivity preserving. Moreover, in any fixed interior ball
of this same shell, its off-diagonal kernel is
  D_xD_y G_D(x,y)
   =[|x-y|^2-3(d.(x-y))^2]/[4pi|x-y|^5]-D_xD_y H_D(x,y),
where H_D is smooth on a smaller ball times itself. Nonnegative smooth
test bumps in disjoint sufficiently small balls give cross pairings
of either strict sign. This tests only an operator inference in the
original shell; these bumps are not asserted to be physical f or q.

4. The full outgoing residual and the angular-method boundary.
Set
  Q(theta)=integral_Gamma- exp(-ik theta.y)q(y)dS_y=-F_far(theta),
  A_E(theta)=-ik(1+d.theta) integral_E exp(-ik(theta+d).x)dx,
  C_k(z)=cos(k|z|)/(4pi|z|), H_k(z)=sin(k|z|)/(4pi|z|),
  K_E^C(y)=integral_E p(x)^-1[D_x C_k(x-y)-ik C_k(x-y)]dx,
  K_E^H(y)=integral_E p(x)^-1[D_x H_k(x-y)-ik H_k(x-y)]dx.
K_(E,1)=K_E^C+i K_E^H has the mathematical compact distributional
source -p^-1 D1_E and outgoing far field A_E. One has A_E(-d)=0
but A_E is not identically zero and ||A_E||_2<=4k sqrt(pi/3)|E|.
The exact actual-source residual is
  integral_E Db=Im integral_Gamma- q K_E^C
        +k/(16pi^2) Re integral_S2 Q(theta)A_E(-theta)dS_theta,
  mu(R^3)=-2k integral_E Db.
The radiation term is bounded in absolute value by
k||Q||_2||A_E||_2/(16pi^2); it is a bilinear cross pairing, not a norm.
Both original wall fluxes obey
  integral_Gamma- partial_nu- b
   =integral_Gamma+ partial_nu+ b
   =k||Q||_2^2/(16pi^2),
while integral_Omega Db=0. No wall is discarded.

For every finite superposition v(x)=sum_l c_l exp(ik theta_l.x),
theta_l in S^2 and c_l complex, regarded only as a mathematical test,
  integral |v|^2 dmu
   =2 integral T(|grad v|^2-k^2|v|^2)
                      -2k Im integral_Gamma- q K_(E,|v|^2).
Spatial positivity of mu does not supply the separate hypothesis of
fact 4438cebb4584682f: a complex-linear Hermitian functional L on
sphere polynomials with L(1)=0 and L(conjugate(P)P)>=0 when P(d)=0.
That fact is used only for this hypothesis comparison and its permitted
bounded example L(P)=integral[P(theta)-P(d)]d sigma(theta), where
sigma is a finite positive angular measure; the signed representative
sigma-sigma(S^2)delta_d need not vanish. Fact 2abf707933a28273 retains
its actual-source projection limitation: strict coercivity removes
the prescribed plane, whereas its nonnegative angular projection
retains a nonzero null source. Neither fact is used as a source
realization theorem. In particular the nonzero test pT is NOT a
homogeneous Helmholtz field in Omega; its real envelope would otherwise
be harmonic with zero trace, forcing T=0.

5. Direct full amplitude measure, phase average, and strict necessity.
Put rho=|U|, J=Im(conjugate(U)grad U), Z={U=0} in Omega.
Let R be the set of points of Z near which Z is an embedded real
analytic hypersurface and grad U!=0. On an oriented local sheet let
a_R=partial_nR U, with nR either unit normal. R can be EMPTY.
Use only the INTERIOR geometry conclusion of fact184062570f94c998:
Z minus R is locally H^2-null, and Z has locally finite H^2 measure.
No source-ball estimate at a wall is imported from it.

Extend rho and rho_epsilon=sqrt(|U|^2+epsilon^2)-epsilon by zero.
The positive volume measures
  lambda_epsilon
   =1_Omega [|J|^2+epsilon^2|grad U|^2]
                          /( |U|^2+epsilon^2 )^(3/2) dx
converge for the full limit to the finite positive measure
  nu=Delta rho+k^2 rho dx.
Its COMPLETE classification and mass are
  nu=1_(Omega minus Z) |J|^2/rho^3 dx
       +2|a_R| H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+,
  nu(R^3)=k^2 integral_Omega rho.
There is no additional measure on Z minus R or either wall-critical
set. In particular the interior-sheet coefficient is TWO. No global
argument of U, parameter differentiation or rough-component extension
is asserted.

The original full far fields give
  integral_Gamma- q/p=integral_Gamma+ r/p.
Thus for every phi,
  mu_phi(Gamma_- union Gamma_+)
   =( ||Re(exp(-i phi)q/p)||_1
                         +||Re(exp(-i phi)r/p)||_1 )/2.
The finite measure average bar_mu=(2pi)^-1 integral_0^(2pi)mu_phi dphi
is well defined by continuous test pairings. With
j_0=Im(conjugate(W)grad W), and quotients assigned zero on Z,
  Delta rho=2k 1_Omega Im(conjugate(W)DW)/rho dx+pi bar_mu,
  pi bar_mu=1_(Omega minus Z) |j_0|^2/rho^3 dx
       +2|a_R|H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+.
All displayed nonnegative integrals are finite. In local arguments
theta=arg U, the complete balance is
  k^2 integral_Omega |U|
   =integral_(Omega minus Z) |U||grad theta|^2
       +2 integral_R |partial_nR U|dH^2
       +||q||_L1(Gamma-)+||r||_L1(Gamma+).
The nonzero phase-period clause of fact e1a550f65eb9c368 makes its first
integral strictly positive. Hence the SAME actual pair necessarily obeys
  ||q||_1+||r||_1+2 integral_R |partial_nR U|dH^2
                                      < k^2 integral_Omega |U|.

This is a full-source necessary-condition and method-limit theorem.
It supplies no outgoing reverse inequality, original-pair contradiction,
equal-data deformation, general CB or SC uniqueness, or novelty claim.
All formulas retain the fixed unit plane, both original walls, every
resonant mode, and every nodal contribution. A hypothetical general pair
has not been constructed or excluded.


exec
/bin/bash -lc "rg -n '\"(N|X|CB|SC|r_z|Q|FF4|E|C)\"|Do not|do not' ../fact_graph/glossary.json ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: No such file or directory (os error 2)
../expert_guidance/GUIDANCE.md:10:LIVE_STAGE.json and stages/20261013T170103Z/control/STAGE11_MAIN_INSTRUCTIONS.md plus sole TASK/MATH_TARGETS commitbbbeeaa447a7e291404a203bec96ceb1c7b72dd1 govern. T0=2026-10-13T17:01:03.796838Z; ALLSTOP=2026-10-14T05:01:03.796838Z, all preparation/review counts. Same real current Goal/thread/counters; do not create/reset/complete/block it. Six actual actors INCLUDINGreservedrootops1; main+three native authors normally5, sixthcheckerORverifier, one submission. No built-in helpers, account/model/API/credits/reset changes, old queue or outer automation.
../expert_guidance/GUIDANCE.md:54:A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.
../expert_guidance/GUIDANCE.md:169:Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.
../expert_guidance/GUIDANCE.md:171:General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.
../expert_guidance/GUIDANCE.md:192:C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.
../expert_guidance/GUIDANCE.md:207:Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Gravner "Notes on inverse functions" "C" "inverse" ...
web search: 
web search: 'Theorem 1.27'
codex
The potential estimates support both the logarithmic coefficient and the bounded-gradient criterion without differentiating the bounded phase function. I’m now checking that the energy minimization controls every resonance mode and that the source comparisons have the stated signs and conjugations.

exec
/bin/bash -lc "sed -n '315,478p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.


exec
/bin/bash -lc "sed -n '558,710p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate

exec
/bin/bash -lc "sed -n '326,376p' ../fact_graph/facts/a47c11bc04d476f2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
### 0.3 Variational inverse and complete eigenbasis: exact hypotheses

The external spectral statement used is the following specialization:
on a bounded smooth open subset of R^3 the Dirichlet Laplacian has positive
eigenvalues tending to infinity, repeated with multiplicity, and a complete
real L^2 orthonormal eigenbasis in H_0^1. Source: John K. Hunter, *Notes on
Partial Differential Equations*, revision 18 June 2014, Section 4.10,
Theorem 4.25, printed pages 108–109, and its proof; the compactness and
self-adjointness argument is Theorem 4.23 on printed page 106.
The same source's Theorem 4.11 and Corollary 4.10, printed page 99, state
existence and uniqueness for -Delta u=ell in H_0^1 for ell in H^-1 on an
open set bounded in one direction, with the gradient Hilbert norm.
Original source: https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf .
The full surrounding statements and proofs just identified were inspected
in the browser. Direct PDF download failed with TLS SSL_ERROR_SYSCALL;
a local full-PDF archive is not claimed. Native arXiv search returned a
related theorem in 0801.4893; it is not imported or cited as the proof read.

Here Omega is bounded with smooth complete boundary (two separated compact
walls), the coefficients are the identity matrix, and the zeroth-order
coefficient is zero. Thus symmetry, real coefficients and uniform ellipticity
hold. No spectral parameter k^2 is inverted, and no connectedness assumption
for simplicity of the first eigenvalue is needed. Positivity follows from
the zero Dirichlet energy; no first-eigenvalue simplicity is used.

For further precision the variational step can be checked directly.
Embed Omega in a slab of width L. Extend a compactly supported smooth u by
zero and integrate its derivative along the slab coordinate. Cauchy--Schwarz
and then Fubini give ||u||_2<=L||grad u||_2. Passing to the H_0^1 completion
proves norm equivalence and completeness of the gradient inner product.
The Hilbert representation principle says that every continuous real
functional ell has a unique vector z with (z,v)=ell(v). Its elementary
proof is as follows. For ell!=0 minimize the norm on the closed affine
set ell(v)=1. A minimizing sequence is Cauchy by the parallelogram identity;
its limit z_0 minimizes the norm. Differentiation of ||z_0+t w||^2 for
w in ker ell gives z_0 perpendicular to ker ell. Decomposing any v as
ell(v)z_0 plus a kernel vector gives z=z_0/||z_0||^2. The zero functional
has z=0. This proves both existence and uniqueness of G_D as used below,
and the same testing argument gives its boundedness.

The imported L^2 eigenbasis is also complete for the energy norm after
normalization e_j/sqrt(lambda_j): if u is energy-orthogonal to all e_j,
the weak eigen-equation gives lambda_j integral u e_j=0 for every j,
so L^2 completeness gives u=0. Thus this normalized family is an
orthonormal basis in H_0^1. The energy expansion of G_D Dv has coefficient
- integral v D e_j/sqrt(lambda_j). This proves exactly the full series
(5.6), its convergence and the retention of all eigenspaces.
The bottom Rayleigh inequality used in (5.5) follows from this same
basis: integral|grad u|^2>=lambda_1 integral|u|^2. Apply it separately
to Re U and Im U and use their Helmholtz energy equalities.


exec
/bin/bash -lc "sed -n '1173,1307p' ../fact_graph/facts/a47c11bc04d476f2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 9. Checked full amplitude consumer and its phase-average realization

This section rederives the exposed operator1921 and MAIN13 advice.
Those notes are not premises. The result concerns the fixed smooth U
and physical q,r only. It contains no variation in a shape, source or
field parameter.

### 9.1 Direct positive regularization on the complete closed shell

Write S_U=|U|^2, rho=|U|, J=Im(conjugate(U)grad U).
For epsilon>0 put rho_epsilon=sqrt(S_U+epsilon^2)-epsilon on Omega
and zero elsewhere. Both its value and its first derivatives are zero
on each wall: U=0 there and grad S_U=2Re(conjugate(U)grad U)=0.
The smooth interior formula therefore extends distributionally without
a wall delta at positive epsilon.

Since Delta S_U=2|grad U|^2-2k^2 S_U, differentiation gives
  Delta rho_epsilon
   =1_Omega (|grad U|^2/sqrt(S_U+epsilon^2)
       -|Re(conjugate(U)grad U)|^2/(S_U+epsilon^2)^(3/2)
       -k^2 S_U/sqrt(S_U+epsilon^2)).
For each coordinate derivative z of U, the identity
|U|^2|z|^2-|Re(conjugate(U)z)|^2=|Im(conjugate(U)z)|^2
holds by multiplying the two complex numbers in real coordinates.
Summing coordinates gives
  Delta rho_epsilon=lambda_epsilon
                         -k^2 1_Omega S_U/sqrt(S_U+epsilon^2) dx,
  lambda_epsilon=1_Omega
    (|J|^2+epsilon^2|grad U|^2)/(S_U+epsilon^2)^(3/2) dx>=0. (9.1)
A smooth compact test equal to one near closure(Omega) yields
  lambda_epsilon(R^3)
       =k^2 integral_Omega S_U/sqrt(S_U+epsilon^2)
       <=k^2 integral_Omega rho.                           (9.2)

The zero extension rho is Lipschitz. In each smooth physical-wall
chart, |U| is bounded by a constant times the inward distance, and its
weak gradient in the shell is bounded by |grad U|; the zero trace
causes no first-derivative surface distribution. A finite chart cover,
together with interior smoothness, proves the assertion globally.
Also |rho_epsilon-rho|<=epsilon in the shell. Its gradient is
Re(conjugate(U)grad U)/sqrt(S_U+epsilon^2), bounded by |grad U|.
Off Z it tends to the gradient of rho. The accepted INTERIOR geometry
in fact184062570f94c998 gives zero volume of Z. Dominated convergence
therefore proves convergence of the zero extensions in H^1 and uniformly.
The negative term in (9.1) converges in L^1 to -k^2 rho.
Section 0.2 now applies, using (9.2), and proves the FULL-limit measure
  nu=Delta rho+k^2 rho dx>=0,
  nu(R^3)=k^2 integral_Omega rho.                          (9.3)
Boundary mass may appear in this limit although none occurred at
positive epsilon. The argument never cuts away a wall.

### 9.2 Exceptional interior sets and all regular interior sheets

On Omega minus Z, differentiation of rho gives
  Delta rho+k^2 rho=|J|^2/rho^3.                           (9.4)
This density is nonnegative and integrable on the entire open nonzero
set, since it is the restriction of the finite measure nu. Local
arguments theta of U give |J|^2/rho^3=rho|grad theta|^2.
No choice of theta on an entire component is required.

To control the leftover sets choose a nonnegative smooth cutoff eta_r
equal to one on B_r(x), supported in B_(2r)(x), with
|grad eta_r|<=C/r. The distribution formula (9.3) and positivity give
  nu(B_r(x))
    <=C ||grad rho||_(L-infinity(B_2r(x))) r^2
          +C k^2 ||rho||_(L-infinity(B_2r(x))) r^3.         (9.5)
The derivatives here belong to the zero extension. A uniform bound
C_0 r^2 holds for 0<r<=1. If a set has H^2 measure zero, covers by balls
with arbitrarily small sum of squared radii show that nu gives it zero
mass, by countable subadditivity and (9.5).

Set Z_bad=Z minus R. Fact184062570f94c998 gives H^2(Z_bad)=0 on every
compact interior exhaustion. Thus nu(Z_bad)=0. This is the only geometric
input imported from that fact. In particular its compact source-ball
bounds are not passed to the walls.

On an oriented sufficiently small R patch use smooth signed normal
distance t and surface coordinates s. U(s,0)=0 and
a_R(s)=partial_t U(s,0)!=0. The integral identity
  U(s,t)=t A(s,t), A(s,t)=integral_0^1 partial_t U(s,u t)du
gives a smooth nonvanishing A after shrinking the patch. Hence
rho=|t||A(s,t)|. Its derivatives on the two sides have normal limits
+|a_R| and -|a_R|. In a test integration by parts on t>delta and
t<-delta, the function-value terms cancel in the limit because rho=0
at t=0, and the normal-derivative terms add to 2|a_R| times the surface
test integral. The smooth collar Jacobian tends to the surface
Jacobian at t=0; no additional delta comes from its derivatives.
The remaining volume terms are exactly (9.4). This proves
  nu restricted to R=2|a_R| H^2 restricted to R.          (9.6)
The sign of the chosen normal changes a_R to -a_R and not its modulus.
A countable patch cover makes (9.6) global. Its weighted total area
is finite by (9.3). No bound on total unweighted area near a wall is
used, and R is allowed to be empty.

### 9.3 Both physical walls and a direct proof at wall-critical points

On a physical-wall patch with nonzero conormal, take inward shell
distance t>=0. The same integral identity gives U=t A(s,t) with
A(s,0) the inward derivative. Now rho=t|A| for t>=0 and zero for t<0.
The normal derivative has a ONE-sided jump |A(s,0)|. Integration
by parts as in 9.2 gives density |q| on Gamma_- and |r| on Gamma_+.
This uses absolute values, so the opposite shell normal at Gamma_-
has been respected rather than dropped.

It remains to exclude measure on the wall-critical set
  K_crit={x in Gamma_- union Gamma_+:grad U(x)=0}.
The tangential derivatives vanish on either wall, so this is precisely
the zero-conormal part of the two walls. K_crit is compact. Fix delta>0.
Uniform continuity of grad U on closure(Omega) gives a neighborhood
of K_crit in the closed shell with |grad U|<=delta. In sufficiently
small balls meeting K_crit the zero extension of rho consequently has
weak gradient bounded by delta. Such a ball is convex, and the
Lipschitz representative obeys rho(x)<=delta|x-x_0| if x_0 is a
critical wall point in the ball and the ball is slightly enlarged
within that neighborhood.

The two compact smooth walls have finitely many Lipschitz graph charts.
Partition their bounded coordinate regions into squares of side h;
there are at most C h^-2 squares. Keep only squares that meet K_crit
and center a ball of radius C_1 h at a critical point in each retained
square. These balls cover K_crit; their twice-enlarged balls remain in
the preceding small-gradient neighborhood when h is small enough.
For each ball, (9.5) and rho(x_0)=0 give
  nu(B_(C_1 h)(x_0))<=C_2 delta h^2+C_3 k^2 delta h^4.
Summing at most C h^-2 terms gives nu(K_crit)<=C_4 delta.
The constants depend only on the fixed wall charts, not delta.
Let delta tend to zero. This proves nu(K_crit)=0 directly.

There is no source-response parameter in this proof and no appeal to
a physical-wall exhaustion of fact1840. Together with 9.2 and the zero
measure outside closure(Omega), it yields the complete decomposition
  nu=1_(Omega minus Z)|J|^2/rho^3 dx
       +2|a_R|H^2 restricted to R
       +|q|dS restricted to Gamma_-+|r|dS restricted to Gamma_+. (9.7)


exec
/bin/bash -lc "sed -n '1344,1399p' ../fact_graph/facts/ddd197d425ff2446.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 11. The original positive inner-plane return and the unpaid consumer

Extend \(v_a\) by zero into \(D_-\). Its zero inner trace makes this
a locally \(H^1\) function on \(\mathbb R^3\). The weak Green law
with the material normal gives the complete distributional source
\[
L\widetilde v_a=-f_a+q_{v_a}\delta_{\Gamma_-}.           \tag{11.1}
\]
Since \(L\Phi_k=-\delta_0\), the outgoing representation is
\[
\widetilde v_a=\Phi_k*f_a-\mathcal S_-q_{v_a},
\]
where the layer uses its complete weak conormal. Both terms have
the indicated source and outgoing asymptotic. Their difference from
\(\widetilde v_a\) is an entire distributional homogeneous outgoing
solution, hence smooth and zero by the accepted outgoing
zero-flux/continuation argument. At the original observation direction
\(d\), the FF4 expansion of the two kernels yields
\[
\mathcal A_a(d)
 =\int_\Omega f_a e^{-ikd\cdot x}\,dx
       -\langle q_{v_a},p|_{\Gamma_-}\rangle
 =\delta_a^2-\langle q_{v_a},p|_{\Gamma_-}\rangle.        \tag{11.2}
\]
The conormal pairing is sesquilinear, so the plane is conjugated
inside its integral. No factor \(4\pi\) remains in FF4.
This proves (D3). If nonradiation were established, the full return
would be the positive real number \(\delta_a^2\); an opposite real
bound would still need a separate source argument.

Finally, for \(z\in\mathcal E\) its zero shell extension satisfies
\[
L(1_\Omega z)=q_z\delta_{\Gamma_-}-r_z\delta_{\Gamma_+}.
                                                               \tag{11.3}
\]
Both signs follow from minus the shell-outward derivative.
Thus the variational shifts in (C) cannot be silently substituted
for the unique global response to \(f_a\).
For that actual response \(Q(v_a+z)=Q(v_a)\), but its exact
finite value still contains
\(\operatorname{Re}F_a(v_a)+
 \operatorname{Re}\langle\Lambda_+^{\rm out}t_a,t_a\rangle\).
The two positive regulated forms have the same leading trace cost.
Their cancellation in (6.7) gives no independent upper bound or
opposite sign.

The proof establishes the source, complete measure/domain limit,
and full-\(\mathcal E\) optimization interface as one candidate.
It asserts neither that the optimized cost vanishes nor that it
is positive for this source. A zero leading cost also does not
assert bounded unregularized quotient energy; slower divergences
are outside this leading-order conclusion. No source was replaced
by \(f_\mu\), no lower spectral mode or invisible resonance was
deleted, and no PDE was continued through material. General
N/X/CB/SC remain independently OPEN.


2026-10-14T15:04:39.053944Z ERROR codex_models_manager::manager: failed to refresh available models: timeout waiting for child process to exit
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
web search: 
web search: "Numerical-asymptotic boundary integral methods" "Theorem 2.10" ...
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: https://people.bath.ac.uk/eas25/acta_numerica_final.pdf
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: 'Theorem 2.10.'
web search: 
web search: 'Theorem 2.10'
codex
The energy argument retains the modes whose curve trace vanishes and gives a positive limiting form on that subspace. The line-source regularization also preserves the radiation term. I’m finishing the source audit and checking for any unsupported premises before writing the report.

web search: 
web search: 
exec
/bin/bash -lc "sed -n '761,799p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness

web search: 
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The sequential check and source audit are complete. I found no errors or gaps in the stated conditional proposition. I’m writing the verification JSON now, including its explicit limitation that it does not establish an exclusion of matching pairs.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..33f885ec36d7ef860324b915dd257442e095fb3e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly limits these conclusions: neither strict positivity nor vanishing of b_phi or d_C, nor exclusion of a matching pair, is proved or claimed.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..33f885ec36d7ef860324b915dd257442e095fb3e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly limits these conclusions: neither strict positivity nor vanishing of b_phi or d_C, nor exclusion of a matching pair, is proved or claimed.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly limits these conclusions: neither strict positivity nor vanishing of b_phi or d_C, nor exclusion of a matching pair, is proved or claimed.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..33f885ec36d7ef860324b915dd257442e095fb3e
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly limits these conclusions: neither strict positivity nor vanishing of b_phi or d_C, nor exclusion of a matching pair, is proved or claimed.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..561d461e8f01e3793335693860ac4d43b1c6bc52
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly leaves the vanishing or nonvanishing of b_phi and d_C unresolved and does not claim exclusion of a matching pair.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly leaves the vanishing or nonvanishing of b_phi and d_C unresolved and does not claim exclusion of a matching pair.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..561d461e8f01e3793335693860ac4d43b1c6bc52
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly leaves the vanishing or nonvanishing of b_phi and d_C unresolved and does not claim exclusion of a matching pair.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly leaves the vanishing or nonvanishing of b_phi and d_C unresolved and does not claim exclusion of a matching pair.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..561d461e8f01e3793335693860ac4d43b1c6bc52
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261014T150000Z_8c7349940780/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly leaves the vanishing or nonvanishing of b_phi and d_C unresolved and does not claim exclusion of a matching pair.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
198,759
{
  "verification_report": {
    "summary": "The proof passes sequential verification in its stated conditional scope. The statements and used proof interfaces of ddd197d425ff2446, a47c11bc04d476f2, and ccec61f8b1a236b2 match the physical hypotheses; their statements contain no unproven residual-narrowing premise. No hard-prohibition violation was found.\n\nSection 1 correctly establishes the uniform mu phase pushforward, the equivalent a phase measure, and the complete chartwise fiber densities. Sections 2–4 justify the source limits, first-moment coefficient, response and gradient asymptotics, and smooth curve value using exact phase coordinates and integrable kernel bounds, without differentiating the bounded phase representative. Section 5 derives both covariance moments and the original two-wall coefficient identities with the full canonical minimizer retained.\n\nSections 6–7 obtain the stated logarithmic energy coefficient and control the minimum over the entire eigenspace: the trace-invisible block has a positive definite limiting form, the minimizing coefficients remain bounded, and the fixed-adjustment finite-energy equivalence follows. Sections 8–9 establish the bounded averaged Green representer, legitimate H_a projections and source pairings, the actual obstruction formula, and the line-response limit. The radiation sign and FF4 constant, both wall returns, and the complete signed spectral reconstruction are consistent. Section 10 correctly leaves the vanishing or nonvanishing of b_phi and d_C unresolved and does not claim exclusion of a matching pair.\n\nExternal-reference checking used arXiv theorem search first and then the cited original sources. The used statements and hypotheses agree with [Gravner, Theorem 1](https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf), [Hunter's PDE notes, revision 18 June 2014](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), [Hunter's measure-theory notes](https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf), and the cited exterior, trace, layer, and radiation results in [Chandler-Wilde et al. (2012)](https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf). Verification used text-only mathematical reasoning; no numerical or symbolic computation was performed.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
