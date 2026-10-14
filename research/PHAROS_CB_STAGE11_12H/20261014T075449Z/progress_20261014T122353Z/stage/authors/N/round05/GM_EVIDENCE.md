# N05 whole author proof attempt — AUTHOR_UNVERIFIED

No fact_submit was authorized or made. The following are the complete current version-02 statement, proof, and source comparison, in that order. No result is promoted to a fact by this publication.

# Actual half-vorticity, complete source pairing, and its resolvent obstruction

Stage 20261014T075449Z, author N, controlled round05.
Execution backend PHAROS. Version 02. **AUTHOR_UNVERIFIED.**
Zero fact_submit calls are authorized or made. Every new assertion below
is part of one proof attempt; none is an accepted predecessor.

## Fixed objects and domains

Fix k>0 and d in S² before the original strictly nested CB pair
closure(D_-) compactly contained in D_+. Materials, complete smooth
embedded one-sided boundaries Gamma_±, and own exteriors G_± are
connected. The actual sound-soft fields U_±=p+s_±, with
p(x)=exp(ik d.x) of coefficient one, have equal complete complex FF4
far fields: s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Put Omega=D_+ minus closure(D_-), L=Delta+k², U=U_- on G_-,
q=partial_nu- U, r=partial_nu+ U, where the normals point out of
their respective materials. U is smooth on the closed shell and is
zero on both walls. No PDE is extended through material.

In the shell put rho=|U|, S=rho², J=Im(bar U grad U),
a=|J|²/rho³ off {U=0}, a=0 there, mu=rho a, and
vartheta=U/rho off {U=0}. Values of vartheta on that zero set do not
affect a dx integrals. The amplitude identity of a47c11bc04d476f2 is
L rho_tilde=a dx+sigma>=0, where rho_tilde is the zero extension and
sigma contains both physical walls and all its stated regular sheets.
It is used for a weighted trace estimate, never as a vorticity
classification.

Let E={z in H_0^1(Omega;C):Lz=0} be the ENTIRE shell eigenspace.
In H_a=L²(Omega,a dx;C), with inner product (g,h)_a=int a g bar h
linear first, let T_a be the closed subspace of functions of vartheta.
Let Q_a be the orthogonal projection onto (T_a+E)^perp. Define

    psi_a=Q_a p, f_a=a psi_a, delta_a=||psi_a||_a,
    w=R_-^out f_a, t_a=Tr_+ w.

Here R_-^out f is the unique outgoing solution of Lw=-f in the
complete G_- with zero complete inner trace. R_-^in has the incoming
radiation condition. Compact sources are zero extended from Omega.
PROOF §1 reconstructs this particular canonical source, its bounded
psi_a, and the all-H¹ entrance needed below internally; N04 is not
cited as an accepted fact. In particular delta_a>0,
(psi_a,T_a+E)_a=0, and int f_a bar p=delta_a².

Set N=(-Delta)^(-1), convolution with 1/(4pi|x|). For epsilon>0 set

    beta_e=1_Omega J/(S+epsilon²), omega_e=curl beta_e,
    C=w grad bar U-bar U grad w, C0=1_Omega C,
    A_w=N curl C0,
    V_w=N(t_a bar r delta_Gamma+)-N(1_Omega f_a bar U).

The vector and distribution pairings below are complex bilinear.
Surface distributions use Euclidean area. A_w has a continuous
representative; V_w is continuous. All finite-epsilon pairings are
ordinary integrals or the equivalent weak pairings specified in the proof.

## Proposed result

### 1. Complete finite-regulator source and its evaluated limit

On R³, without nodal excision,

    omega_e=1_Omega 2epsilon² grad(Re U) cross grad(Im U)/(S+epsilon²)²,
    div C0=1_Omega f_a bar U-t_a bar r delta_Gamma+,
    curl C0=2 1_Omega grad w cross grad bar U,
    C0=curl A_w+grad V_w.                                      (1)

There is no wall delta in either curl at positive epsilon. The
complete scalar identity is

    int C0.beta_e=int A_w.omega_e-int V_w div beta_e.             (2)

Define the actual scalar load, zero extended from Omega,

    h_e=2 grad bar U.beta_e+bar U div beta_e.

For every fixed z in H¹(Omega), with no equation imposed on z,

    int z h_e -> -2i int a z bar vartheta.                       (3)

These are continuous all-H¹ functionals uniformly in epsilon.
The proof controls the whole regulator remainder using the accepted
positive amplitude regularization; no vorticity remainder is deleted.
Consequently the exact complete canonical-source evaluation is

    lim_e [int A_w.omega_e-int V_w div beta_e]
        =-2i M_a,
    M_a=(w,vartheta)_a=(psi_a,Q_a z_phi)_a,
    z_phi=R_-^in(a vartheta)|Omega.                             (4)

The finite-epsilon source version is

    int C0.beta_e=int w h_e
        =int f_a R_-^out h_e
        =(psi_a,Q_a conjugate(R_-^out h_e))_a.                 (5)

More explicitly set P_T beta=curl N curl beta and
P_L beta=-grad N div beta. The two individual finite-epsilon loads are

    h_e^T=2 grad bar U.P_T beta_e,
    h_e^L=2 grad bar U.P_L beta_e+bar U div beta_e.

Then int A_w.omega_e=int f_a R_-^out h_e^T and
-int V_w div beta_e=int f_a R_-^out h_e^L, while
h_e^T+h_e^L=h_e. This factorizes BOTH full terms through the same
canonical source, including the outer surface source in V_w.

The trace relation int_Gamma+ t_a conjugate(r_z)=0 holds for every
z in E, including U and bar U. It is not t_a=0. Formula (4) states
the limit of the COMPLETE difference. No global separate limit for
its two terms, and no global vorticity measure classification, is asserted.

For comparison, if A_J=curl N J0 with J0=1_Omega J, then

    int A_J.omega_e=int |J|²/(S+epsilon²) -> int mu>0.            (6)

The positive original-current identity (6) has not been transferred
to the different, generally complex, canonical C0 in (4).

### 2. Actual simple outer divisor: full local measure limit

Only in this part impose exactly the local hypotheses in accepted
e1a550f65eb9c368. In inward Fermi coordinates
X(s,t,n)=x(s,t)-n nu_+(x(s,t)), n>=0, the ACTUAL field has

    U=n b(s,t,n)(t-zeta(s,n)), b nowhere zero,
    x_c=Re zeta=mu_c(s)n²+O(n³),
    eta=-Im zeta=gamma(s)n²+O(n³), |gamma|>=gamma_*>0.

The original wall derivative is partial_n U=e(s,t)t r_0(s,t),
b(s,t,0)=b_0=e r_0, with e real nonzero and r_0 complex nonzero;
gamma=-(1/3)(grad_Gamma arg r_0.grad_Gamma t) at t=0.
All remainders have the derivative bounds of that accepted fact.
No such hypothesis is imposed elsewhere in Omega.

Let Z_c={X(s,0,0)} on a fixed compact subpatch. Extend t by its Fermi
coordinate, let n be inward distance, and orient its unit tangent by

    tau_c=(grad t cross grad n)/|grad t cross grad n| on Z_c.

The regularized vorticities have uniformly bounded total variation
on every compact subpatch and converge there as vector measures to

    (-nu_+ cross grad_Gamma arg b_0) dS|Gamma+
        +pi sign(gamma) tau_c dH¹|Z_c.                         (7)

The first term extends smoothly across t=0; off the divisor it is
exactly -nu_+ cross grad_Gamma arg r. The second coefficient is pi,
not 2pi. It has no amplitude factor, reciprocal metric factor, or
additional real-root-shift term. All those factors are retained in
the proof before the invariant limit is taken.

For a real smooth compact cutoff chi in this patch, define

    W_chi(A_w)=int_Gamma+ chi A_w.(-nu_+ cross grad_Gamma arg b_0)dS
          +pi int_Zc chi sign(gamma) A_w.tau_c dH¹.

This is the actual limit of int chi A_w.omega_e, even though w
need not be C¹. On the interior of the patch put

    alpha=grad arg b+(T grad eta-eta grad T)/(T²+eta²),
    T=t-x_c.

alpha is in L¹ up to the wall and beta_e -> alpha there in L¹.
The COMPLETE local longitudinal scalar has the limit

    lim int chi V_w div beta_e
       =W_chi(A_w)+int A_w.(grad chi cross alpha)
          -int V_w grad chi.alpha-I_chi,
    I_chi=int w bar vartheta (J/rho).grad chi
                        -2i int chi a w bar vartheta.          (8)

All volume integrals in (8) are on Omega. This is an evaluated
compensation identity, including the half-line, regular wall, and
cutoff terms. It supplies no additional annihilation of the half-line.

For completeness, on noncritical inner-wall patches the limit is
nu_- cross grad_Gamma arg q; on noncritical outer patches it is
-nu_+ cross grad_Gamma arg r. Regular interior zero sheets have zero
signed sheet term, and transverse interior zero curves have 2pi times
their tangent oriented by grad Re U cross grad Im U. All other strata
remain in (1)--(5); no estimate removes them.

### 3. Original-source comparison of the line and the full phase moment

For a real smooth density lambda compactly supported on Z_c, set

    m_lambda=lambda tau_c dH¹|Z_c,
    B_lambda=curl N m_lambda,
    h_lambda=2 grad bar U.B_lambda in Omega,
    z_lambda=R_-^out h_lambda.

Then h_lambda is bounded, despite the line kernel, because grad U
vanishes on the actual wall-critical curve. With the complete source,

    int_Zc lambda A_w.tau_c dH¹
        =int_Omega w h_lambda
        =(psi_a,Q_a conjugate(z_lambda))_a,
    |int_Zc lambda A_w.tau_c|
        <=delta_a ||Q_a conjugate(z_lambda)||_a
        <=C delta_a ||lambda||_infinity.                       (9)

Putting lambda=pi sign(gamma) chi|Z_c gives exactly the line term
of (7)--(8). No arbitrary response replaces w in (9).

There is a strict structural conclusion for the full phase moment:

    kappa_phi:=||Q_a z_phi||_a>0,
    M_a=(Q_a p,Q_a z_phi)_a,
    |M_a|<=delta_a kappa_phi.                                  (10)

Its proof uses the nonconstant phase of the ORIGINAL q on an inner
wall patch: the incoming response to the actual smooth local load
a vartheta cannot belong to T_a+E. Thus source orthogonality does
not annihilate the dual response by subspace membership. Equation
(10) does NOT imply M_a!=0 for this particular p. Neither the sign
nor vanishing of that actual cross correlation is proved.

## Consumer and exact limitation

Equations (1)--(5) identify the entire MAIN19 source row as a forced
Green identity with the same canonical source. Equations (7)--(9)
compute its actual half-vorticity coefficient and retain its compensating
longitudinal load. The further comparison (10) rules out eliminating
the moment by phase-plus-resonance membership, at this same original field;
it is not a physical counterpair construction.

No nonradiation of w, opposite inner-plane return, or exclusion of an
original nested pair follows. No new phase-period or fixed-loop result
is claimed. General N, X, CB, and SC remain independently OPEN.


---

# Proof attempt: actual half-vorticity and complete canonical-source comparison

Stage 20261014T075449Z, N round05, version 02. AUTHOR_UNVERIFIED.
This is one complete argument with internal lemmas, not a chain of
unverified facts. No verifier call is authorized. The definitions and
precise local restrictions are in STATEMENT.md.

## 0. Accepted inputs and what is reconstructed

The accepted inputs used here are a47c11bc04d476f2 (its full amplitude
measure and regularization, assertion 5, proof §§9.1--9.3),
ccec61f8b1a236b2 (the original common field, complete outgoing inverse,
Green symmetry, weak traces, and nonconstant conormal phase),
2abf707933a28273 (analytic addendum A--B for the stated trace and
exterior continuity), and e1a550f65eb9c368 (only its EXACT local
simple-divisor factorization, root displacement and derivative bounds).
Their original nested-pair hypotheses match those in the statement.
The e1 factorization is used only in §§5--7.

N04 remains unaccepted in this author round. Its source entrance is
reconstructed in §1, including the necessary estimates. MAIN19 is an
exposed proposed calculation, not a correctness premise. Every formula
from it that is used is derived below. No new external theorem is imported.

## 1. The actual canonical source and all-H¹ response

The shell is connected: a path in the connected G_- from any shell
point to infinity first reaches the connected inward collar of the
complete Gamma_+ before leaving D_+. Strict nesting makes that entire
collar disjoint from D_-. Thus all shell points join this same collar.
The actual U is not zero on an open fluid set, by analytic continuation
in G_- and the coefficient-one plane at infinity.

The measure nu=L rho_tilde=a dx+sigma is positive, finite, and compactly
supported, and rho_tilde is Lipschitz. For a smooth compact ambient h,

    int |h|² dnu
      =-2 Re int bar h grad rho_tilde.grad h+k² int rho_tilde |h|²
      <=C ||h||_H¹(R³)².                                  (1.1)

The same bound holds for the positive submeasure a dx. Completion
from smooth h defines a weighted L² trace, which is the Lebesgue
representative because a dx is absolutely continuous. A bounded
compact H¹ extension from the smooth shell is obtained by reflection
in finitely many charts and a partition of unity. Its a dx trace is
independent of the extension since that measure is supported in Omega.
Consequently

    ||h||_a<=C||h||_H¹(Omega).                            (1.2)

Testing nu against a cutoff equal to one on B_s(x), supported in
B_2s(x), and with gradient O(1/s), gives

    nu(B_s(x))<=C s², 0<s<=1, at every center x.           (1.3)

The estimates use the bounded gradient of rho_tilde and no
classification of vorticity at a critical point.

The subspace T_a is closed: pullback from L²(vartheta_*(a dx)) is an
isometry onto it. Its projection P_a commutes with conjugation and
contracts L-infinity. For a real bounded input, testing the projection
equation on the phase set where P_a h exceeds ||h||_infinity proves
the upper bound, and testing below the negative bound proves the
lower one. Apply this real argument to Re(exp(-i alpha)h) for a dense
countable set of alpha to prove the complex modulus bound.

Accepted ccec supplies a noncritical inner-wall patch on which a
smooth local theta=arg q has a nonzero tangential derivative at a
point. Otherwise theta would be constant on a connected smaller
patch, contrary to its conormal-phase conclusion. Write in an inward
shell collar U=n Q(y,n), Q nonzero and smooth. The argument of Q,
also denoted theta, gives smooth coordinates (theta,y_2,n) on a
smaller product box I times J times [0,n_0). Here

    a=rho |grad theta|²>0 for n>0.                       (1.4)

If a smooth function g on this box equals a measurable phase function
in H_a, average g over a fixed compact subrectangle of (y_2,n), with
n>0, using a smooth unit-mass weight. Fubini identifies that phase
function almost everywhere on I with a smooth function of theta.
Continuity then identifies it everywhere in the interior and up to
the wall. Applied to g in E intersect T_a, its zero wall value makes
the phase function zero on I. Analytic continuation makes g=0 on the
connected shell. Hence E intersect T_a={0}.

E is the finite-dimensional full eigenspace with smooth members, as
in the accepted amplitude proof's spectral entrance. The injective
map (I-P_a)|E has closed finite-dimensional image. Projecting
(I-P_a)p onto that image produces the unique e_a minimizing
||(I-P_a)(p-e)||_a. Set phi_a=P_a(p-e_a). Then

    psi_a=p-e_a-phi_a=Q_a p,
    psi_a bounded, (psi_a,T_a+E)_a=0,
    (psi_a,p)_a=||psi_a||_a².                            (1.5)

This also proves that T_a+E is closed. It is invariant under
conjugation, hence Q_a commutes with conjugation.

For completeness, the gap is strict. If psi_a=0, the same phase-box
argument applied to g=p-e_a gives g=H(theta) smoothly and |H|=1 on
I from its wall trace p. Thus |g|=1 on an open box and, by real
analytic continuation, throughout the shell. Locally write g=exp(i eta).
Lg=0 gives Delta eta=0 and |grad eta|²=k². Differentiating the latter
and using harmonicity gives 0=Delta|grad eta|²=2|Hess eta|². Thus
g=c exp(i xi.x) locally, with xi real, |xi|=k and |c|=1; analyticity
extends this fixed plane throughout the connected shell. Its complete
outer trace equals p. If xi-kd were nonzero, connectedness of Gamma_+
would make (xi-kd).x constant there, since its exponential is constant.
The complete compact embedded surface would then lie in one affine
plane. Local surface charts would make its image open in that plane,
while compactness makes it closed, which is impossible. Therefore
xi=kd, c=1 and e_a=0.

It would follow that p is a phase function of U on the box.
Differentiation forces grad theta parallel to d, since grad p=ikpd
never vanishes. The analytic vector J cross d is zero on the box,
hence on G_-. Far outside the obstacle U/p is within 1/2 of 1.
On each transverse plane x=td+y, y perpendicular to d, the principal
argument of U/p has zero y derivative where |y| is large. The exterior
of a disk in this two-dimensional plane is connected, and the
argument tends to zero as |y| tends to infinity. Thus U/p is real on
an open exterior region, and its imaginary part is zero throughout
G_- by analyticity. The real function H=U/p satisfies
Delta H+2ik d.grad H=0, so Delta H=0 and d.grad H=0. Along forward
rays from a sufficiently high half-space it is constant and tends
to one. Continuation gives H=1 on G_-, contradicting U=0 on Gamma_-.
This proves delta_a>0 without using the N04 candidate as a fact.

For any g in H_a the density ag is in L¹ and is a literal continuous
functional on all H¹(Omega), since

    |int ag bar h|<=||g||_a||h||_a<=C||g||_a||h||_H¹.    (1.6)

Its zero extension is compactly supported H^-1(R³). The local Newton
or Helmholtz potential is H¹: cut off Phi_k at a radius containing all
relevant differences. The resulting integrable compact kernel K
satisfies LK=-delta+g_0 with g_0 smooth away from zero. Its Fourier
transform is bounded at finite frequency and O(|xi|^-2) at high
frequency, from (k²-|xi|²)Khat=-1+g_0hat. This maps H^-1 to H¹.
Subtract the accepted outgoing exterior Dirichlet solution with its
complete inner trace. This constructs R_-^out, bounded from H_a loads
ag to local H¹, with zero inner trace; uniqueness is the accepted
own-exterior uniqueness. Conjugation constructs the incoming version.
No real-frequency interior eigenvalue is removed.

For our bounded psi_a, (1.3) gives |f_a|(B_s)<=C_a s². Layer integration
gives int_|x-y|<s |f_a(y)|/|x-y| dy<=2C_a s. Splitting a potential
difference into balls of radius O(h), dyadic annuli between h and 1,
and the far part proves its modulus C h(1+|log h|). Indeed the near
part is O(h), and each inverse-square annulus in the derivative
estimate contributes O(h). The homogeneous Dirichlet correction is
smooth on every compact subset of G_-. Thus w is continuous and has
this modulus near the entire Gamma_+, including r=0.

The all-H¹ source functional makes the weak conormals unambiguous:
the difference between the Helmholtz form and int f_a bar h descends
to the complete two-wall trace space. Testing it against each z in E
and using (1.5) yields

    int_Gamma+ t_a conjugate(r_z)=0 for every z in E.     (1.7)

The inner trace of w is zero, and both signs use material normals.
This retains every resonance. It neither gives t_a=0 nor deletes a
component of w. Only these entrance properties are used below.

## 2. Compact currents, signs, weak domains, and full-space potentials

Write U=u+iv. The homogeneous real-coefficient PDE gives div J=0.
In either inward wall collar U=nQ, so J=n² Im(bar Q grad Q).
The current and its first derivatives vanish at the wall; its zero
extension J0 is compact C¹ and divergence free. For fixed epsilon,
beta_e has the same property. Direct vector algebra gives

    curl J=2 grad u cross grad v,
    grad S cross J=2S grad u cross grad v,
    curl beta_e=2epsilon² grad u cross grad v/(S+epsilon²)². (2.1)

Its zero extension has no wall distribution at positive epsilon.
Similarly div beta_e=-J.grad S/(S+epsilon²)².

Since w is H¹ and U smooth, C is L². Its interior divergence is
w Delta bar U-bar U Delta w=f_a bar U. At the outer wall its normal
component is t_a bar r; at the inner wall it is zero. Its tangential
component is zero on both walls because U=0 and grad U is normal.
To verify without assigning a strong derivative to w, approximate w
in H¹ by smooth functions with zero inner trace. For their currents,
the tangential trace calculation gives no curl interface term; their
currents and interior curls converge in L². For divergence, test
the weak equation against U times a smooth ambient test and use
the ordinary trace of w. This proves distributionally

    div C0=f_a bar U 1_Omega-t_a bar r delta_Gamma+,
    curl C0=2 1_Omega grad w cross grad bar U.             (2.2)

The minus sign at the outer surface comes from zero extension,
div(1_Omega C)=1_Omega div C-(C.n_Omega)delta_boundary.
There is no inner surface term because w's inner trace is zero.
Equation (1.7) for z=U and (1.5) give zero total mass for each term
in (2.2)'s divergence. They do not give a zero distribution.

For a compact L² vector field, the full-space projections are the
Fourier multipliers I-xi tensor xi/|xi|² and xi tensor xi/|xi|².
They are bounded on L², including at frequency zero up to a null set.
With the Newton normalization -Delta N=Id they give

    C0=curl N curl C0-grad N div C0=curl A_w+grad V_w.    (2.3)

This also follows by applying -Delta and using
curl curl=grad div-Delta, with the Newton decay removing an extra
harmonic field. Thus the asserted V_w sign is fixed by (2.2).

The density curl C0 is compact L². Its Newton potential is bounded
and locally 1/2-Hölder: for a difference of two kernels at separation h,
their L² norm on balls of radius O(h) is O(sqrt h); on the complement
the derivative estimate gives the same O(sqrt h) bound. Cauchy--Schwarz
with the L² density proves the claim. In particular A_w has genuine
values on a curve. Also f_a bar U=mu psi_a bar vartheta is bounded,
since mu<=|grad U|², and t_a bar r is bounded on the complete smooth
outer wall. Its surface measure has O(s²) ball mass. The same potential
difference argument as in §1 makes V_w continuous, with a local
logarithmic Lipschitz bound. The distribution gradient of V_w is L²
by (2.3). No C¹ regularity of w or V_w is assumed.

Integrating (2.3) against the compact C¹ beta_e proves

    int C0.beta_e=int A_w.omega_e-int V_w div beta_e.     (2.4)

All products are integrable for fixed epsilon. One may first mollify
the compact current in (2.3) and pass by local H¹/L² convergence.
There is no far-boundary term and no implicit Hermitian conjugation.

For J0, A_J=curl N J0 satisfies curl A_J=J0 because div J0=0.
The same integration by parts gives (6). Its limit follows by monotone
convergence and |J|²/S<=|grad U|². If int mu were zero, J would vanish
on each nonzero patch. One patch would have constant phase, and that
fixed real projection of U would vanish in all G_- by continuation.
Its sine values along large points in direction d contradict the
coefficient-one plane. This proves strict positivity in (6), without
using a phase-period result as a new source constraint.

## 3. Evaluate the ENTIRE source row through every zero

Put D=S+epsilon². For any H¹ function z, integration by parts, using
bar U=0 on both walls, gives

    int (z grad bar U-bar U grad z).beta_e=int z h_e,
    h_e=2 grad bar U.beta_e+bar U div beta_e.             (3.1)

On U!=0 use U grad bar U=(grad S)/2-iJ to obtain exactly

    h_e=epsilon² J.grad S/(U D²)
                       -2i a bar vartheta S/D.          (3.2)

These expressions hold almost everywhere. The left side (3.1) is
nonsingular at fixed epsilon; no value of 1/U is assigned on a
positive-volume set. The accepted amplitude input gives zero volume
for the interior zero set.

Let E_e(z) be the integral of z times the first term in (3.2).
Since |J|=rho^(3/2)sqrt(a) and |grad S|=2rho|grad rho|,

    |E_e(z)|
      <=2 (int a|z|²)^(1/2)
          (int epsilon^4 rho³ |grad rho|²/(rho²+epsilon²)^4)^(1/2).
                                                               (3.3)

The second integral has a uniform bound. In fact

    epsilon^4 rho³ |grad rho|²/D^4
       <=C epsilon³ |grad rho|²/D²
       <=C lambda_e,
    lambda_e=(|J|²+epsilon²|grad U|²)/D^(3/2).             (3.4)

The first inequality follows from
epsilon rho³/(rho²+epsilon²)²<=sup_t t³/(1+t²)²; the second uses
epsilon/sqrt D<=1. Accepted a47 proof §9.1, or direct integration of
Delta(sqrt(S+epsilon²)-epsilon), gives

    int lambda_e=k² int S/sqrt(S+epsilon²)<=k² int rho.  (3.5)

Both walls are present: that regularized function and its first
derivatives vanish there, so its zero extension has no finite-epsilon
wall source in this computation.

To prove convergence to zero, first restrict (3.3) to rho<eta. Its
bound is C(int_{rho<eta}a|z|²)^(1/2), uniformly in epsilon. This tends
to zero as eta tends to zero for each fixed z, by (1.2), since a=0 on
{rho=0}. On rho>=eta the second integrand tends uniformly to zero
up to a fixed bounded |grad rho|² factor. Thus E_e(z)->0. The same
proof, with absolute values before integration, controls the absolute
regulator remainder for each fixed z. The second term of (3.2)
converges by domination in the finite measure a dx. This proves (3)
and uniform all-H¹ boundedness, without any vortex classification.

Taking z=w proves the first equality in (4). It also proves, for
any real smooth chi on the closed shell, the more useful localized
identity

    lim int chi C.beta_e
      =int w bar vartheta (J/rho).grad chi
                         -2i int chi a w bar vartheta.   (3.6)

For clarity, the exact pre-limit algebra is

    C.beta_e=-J.grad(w bar U/D)
           +epsilon²(w/U)J.grad S/D²-2i(w/U)|J|²/D.

The first term integrates against chi to int(w bar U/D)J.grad chi,
because div J=0 and J=0 on both walls. That term converges in L¹:
J/rho is L², w is L², and S/D<=1. The other two terms are exactly
those just estimated. This proves (3.6) even when grad w has no
pointwise values near the critical curve.

## 4. Same original source, adjoint response, and normalization

Two outgoing compactly forced zero-inner-trace solutions satisfy
the complex-bilinear reciprocity

    int (R_-^out f) h=int f (R_-^out h).                 (4.1)

For smooth compact fluid sources this is Green's identity on a large
truncated G_-: the complete inner term is zero and the leading
outgoing/outgoing Wronskian at infinity cancels, leaving a term
tending to zero. The FF4 factor is the same on both leading fields;
there is no extra 4pi or k in (4.1). Cutoffs followed by mollification
approximate the present sources in H^-1 with bounded solution maps.
For ag sources the cutoff error is bounded by the L²(a dx) norm of
the removed g, using (1.6). This extends (4.1) to all the pairings
here. In particular it proves (5).

Define the bounded operators K_out g=R_-^out(ag)|Omega and
K_in g=R_-^in(ag)|Omega on H_a. Applying (4.1) to ag and a bar h
gives

    (K_out g,h)_a=(g,K_in h)_a.                          (4.2)

Thus K_out^*=K_in, with the specified linear-first inner product.
Equivalently use the conjugate of an incoming field, which is outgoing,
in the same Green identity. This argument does not assume a bounded
Green kernel on a diagonal touching the inner wall.

The canonical w is K_out psi_a, so with h=vartheta,

    M_a=(K_out psi_a,vartheta)_a
       =(psi_a,K_in vartheta)_a
       =(psi_a,Q_a z_phi)_a.                            (4.3)

This proves the rest of (4). The entire original source is retained:
U=p-S_-q on G_-, and r is the complete outer derivative of that same U.
Consequently a, vartheta, Q_a, f_a and the inner-exterior Green
operator in (4.3) all belong to this one original pair. Nothing is
chosen from a free density or an additional incident observation.

One can calculate the two finite-epsilon source terms separately,
without assigning a limit to either. Let P_T and P_L be the full-space
projections of §2. Their symmetric Fourier multipliers, or Newton
symmetry and integration by parts, give

    int A_w.omega_e=int C0.P_T beta_e,
    -int V_w div beta_e=int C0.P_L beta_e.               (4.4)

For any H¹ vector field b near the closed shell,
int C.b=int w(2grad bar U.b+bar U div b), first for smooth b,w
and then by H¹ approximation, since bar U=0 on both walls. For
fixed epsilon the compact C¹, piecewise smooth beta_e is in H²;
its weak second derivatives have no interface delta. The projections
preserve H² by their bounded Fourier multipliers, and in particular
the projected fields are H¹ and bounded. Their divergences satisfy
div P_T beta_e=0, div P_L beta_e=div beta_e.
Consequently (4.4) equals respectively

    int f_a R_-^out h_e^T,  int f_a R_-^out h_e^L,
    h_e^T=2grad bar U.P_T beta_e,
    h_e^L=2grad bar U.P_L beta_e+bar U div beta_e.        (4.5)

Here sources h_e^T,h_e^L mean their zero extensions from Omega.
They are bounded at each fixed epsilon; no uniform bound for them
separately is claimed. Their sum is exactly h_e of (3.2), whose
uniform estimate and limit were proved. Formula (4.5) contains the
entire outer-wall source of V_w through (2.2)--(2.3); omitting that
source would destroy (4.4), rather than produce a new estimate.

This is the first exact dependence result: (2.4), including every
unclassified critical contribution, evaluates to the single mixed
resolvent moment (4.3). It is not an extra equation setting that
moment to zero, and (6)'s positivity has no sign-preserving transfer
to this complex-bilinear expression.

## 5. Actual critical wall factor, real displacement, and local L¹ phase

Use only the actual simple-divisor patch of e1a550f65eb9c368. Its
accepted construction gives U=n b(T+i eta), T=t-x_c(s,n), with
x_c=mu_c n²+O(n³), eta=gamma n²+O(n³),
x_c,n and eta_n=O(n), x_c,s and eta_s=O(n²), and b nonzero.
The exact b_n(s,t,0)=-(H_geom/2)b_0 ensures that no imaginary normal
unit derivative was silently prescribed. All coefficients and their
needed derivatives are uniformly bounded on a fixed smaller patch.

In (s,T,n) coordinates write B=|b(s,T+x_c,n)|², bounded above and
below, and theta_b=arg b on this contractible patch. For n>0 the exact
phase one-form is

    alpha_flat=d theta_b+alpha_z,
    alpha_z=(T d eta-eta dT)/(T²+eta²).                  (5.1)

In the original (s,t,n) coordinates its singular coefficients are
-eta/(T²+eta²) in dt,
(T eta_n+eta x_c,n)/(T²+eta²) in dn, and
(T eta_s+eta x_c,s)/(T²+eta²) in ds.
Their absolute t integrals on a fixed rectangle are bounded,
O(n log(2/n)+n), and O(n² log(2/n)+n²), respectively.
The first bound uses int_R |eta|/(T²+eta²)dT=pi; the other bounds
use int_|T|<c |T|/(T²+eta²)dT<=C log(2/n) and |eta| comparable to n².
The smooth metric is bounded with bounded inverse. Thus the physical
alpha is L¹ up to n=0. With

    F_e=S/(S+epsilon²)=B n²(T²+eta²)/(B n²(T²+eta²)+epsilon²),

beta_e=F_e alpha and |F_e|<=1. Dominated convergence proves local
L¹ convergence of beta_e to alpha, with zero extension to n<0.

This argument already identifies the limiting curl distribution.
The tangential trace of alpha_z at n approaching zero is
-pi sign(gamma)delta(t)dt; its s coefficient has L¹ norm O(n² log(2/n)+n²).
Thus distributionally d(alpha_flat 1_{n>0}) has the wall two-form

    delta(n)dn wedge d_Gamma theta_b
        +pi sign(gamma)delta(n)delta(t)dt wedge dn.       (5.2)

We next prove uniform total variation directly, so (5.2) may be
paired with the continuous A_w rather than only smooth tests.

## 6. Uniform variation and the invariant half-line coefficient

The coordinate change t=T+x_c(s,n) is smooth and invertible with
unit transverse derivative. On a small fixed patch all its metric
norms are equivalent to the coordinate norms. Since d alpha_flat=0
for n>0,

    d beta_e=dF_e wedge d theta_b+dF_e wedge alpha_z.     (6.1)

First, dF_e has uniformly bounded variation. At fixed (s,T),
partial_n[B n²(T²+eta²)] is positive for a sufficiently small fixed
n_0: its main terms are 2nB T²+6B gamma² n^5, and the terms from
B_n and the eta remainder are smaller by O(n). Therefore
int_0^n0 |partial_n F_e|dn<=1. For the T derivative the numerator
is bounded by C epsilon² n²(|T|+T²+eta²). The |T| term has a
uniformly bounded integral over T, since

    int_R epsilon² n² |T|/[epsilon²+c n²T²+c n^6]² dT<=C.

The remaining terms are bounded by C F_e(1-F_e)<=C. The s derivative
has the same latter bound because B_s is bounded and |eta_s/eta|<=C.
This proves the asserted variation bound. Since F_e ->1_{n>0} in
L¹ locally, dF_e converges as measures to delta(n)dn. Multiplication
by the smooth d theta_b gives exactly the first term of (5.2).

For the other term put D=epsilon²+B n²(T²+eta²). Direct wedge algebra
gives the COMPLETE expression

    dF_e wedge alpha_z
      =epsilon²/D² [
          2nB(T dn wedge d eta-eta dn wedge dT)
          +n²(T dB wedge d eta-eta dB wedge dT)
          +2n²B dT wedge d eta ].                       (6.2)

There are no divisions by the real center shift or by a metric
coefficient. Let B_0(s)=B(s,0,0). The leading coefficient in (6.2) is

    K_e(s,T,n)dT wedge dn,
    K_e=6 gamma B_0 epsilon² n³/
             [epsilon²+B_0 n²T²+B_0 gamma² n^6]².       (6.3)

Every remaining coefficient is bounded in absolute value by
C(n+|T|) times

    M_e=epsilon² n³/[epsilon²+c n²T²+c n^6]²            (6.4)

for a fixed c>0. To check this explicitly, the ds pieces from d eta
have eta_s=O(n²), hence numerators O(n^4+n³|T|); the dB pieces have
the same bounds using eta_n=O(n) and eta=O(n²). The main dT wedge dn
coefficient is 2B epsilon²(n eta+n² eta_n), which is
6 gamma B_0 epsilon² n³+O(epsilon² n³(n+|T|)). Finally
B-B_0=O(n+|T|) and eta²-gamma²n^4=O(n^5), so replacing the exact
denominator by (6.3)'s changes it by the same relative bound.
These estimates retain b, x_c and all their derivatives before any
limit is taken.

Integrating T first and then setting n=epsilon^(1/3)v gives

    int M_e dTdn<=C,
    int n M_e dTdn<=C epsilon^(1/3),
    int |T| M_e dTdn<=C epsilon^(2/3),                  (6.5)

where these integrals may be taken over R times [0,infinity).
For example int_R (A+c n²T²)^(-2)dT=C/[n A^(3/2)],
and int_R |T|(A+c n²T²)^(-2)dT=C/[n²A], with
A=epsilon²+c n^6. Substitution proves all three bounds; their
remaining integrals converge at zero and infinity. Thus every error
in (6.2) has total variation tending to zero, and its mass concentrates
at n=T=0.

The exact signed leading mass is computed without dropping B_0:

    int_R K_e dT
      =3pi gamma sqrt(B_0)epsilon² n²/
                     [epsilon²+B_0 gamma² n^6]^(3/2).

With x=sqrt(B_0)|gamma|n³/epsilon, its n integral is

    pi sign(gamma) int_0^infinity (1+x²)^(-3/2)dx
       =pi sign(gamma).                                (6.6)

The final integral is [x/sqrt(1+x²)]_0^infinity=1.
The moment bounds in (6.5) make omitted tails outside any fixed
smaller patch vanish. They also permit every continuous test and
every fixed smooth cutoff, uniformly on the compact s interval.

In Euclidean vector notation the two-form delta(n)delta(t)dt wedge dn
corresponds to delta(n)delta(t)(grad t cross grad n)dx. The two-level
change of variables converts this to tau_c dH¹; its Jacobian is
exactly |grad t cross grad n|. Hence there is no additional metric
factor. At the curve dT=dt because x_c,s=x_c,n=0 there. The other
term converts to (grad n cross grad_Gamma theta_b)dS, with
grad n=-nu_+. This proves (7), including its orientation, unit factor,
real shift, cutoffs, and locally uniform total variation.

On a noncritical wall write U=nQ with Q nonzero. The same F_e
calculation with a smooth phase gives only grad n cross grad arg Q;
grad n is nu_- on the inner wall and -nu_+ on the outer wall.
For a regular interior sheet the signed n takes both signs and F_e
tends to one on both sides; its two wall layers cancel. At a
transverse interior zero use (u,v,s) as coordinates. The two-form is
2epsilon²/(u²+v²+epsilon²)² du wedge dv, whose normal-plane integral
is 2pi. Scaling (u,v)=epsilon(x,y) gives bounded variation and
concentration, with tangent oriented by grad u cross grad v.
These are scoped calculations. They do not classify the remainder
of the full zero set.

## 7. Insert the actual potentials and compute longitudinal compensation

A_w is continuous by §2, so the uniform variation and convergence in
§6 imply int chi A_w.omega_e ->W_chi(A_w). For a smooth real cutoff
chi compactly supported in this collar, the exact finite-epsilon
product rule applied to (2.3) reads

    int chi C.beta_e
      =int chi A_w.omega_e+int A_w.(grad chi cross beta_e)
          -int chi V_w div beta_e-int V_w grad chi.beta_e. (7.1)

The two cutoff integrals converge by the local L¹ convergence of
beta_e and continuity/boundedness of A_w,V_w. Equation (3.6) computes
the left side independently through the original canonical source.
Solving (7.1) for the longitudinal scalar proves exactly (8).
In particular its limit exists here without presuming that V_w has
a classical derivative on the curve, or that div beta_e converges
as a measure. Its half-line and ordinary wall terms are the same
W_chi(A_w), with the sign displayed in (8).

Thus the newly computed half-vortex cannot be isolated from the
longitudinal source. The latter's exact limit contains it with the
coefficient that cancels it in the complete Hodge difference, leaving
(3.6) and its cutoff terms. No uncontrolled-stratum estimate was used
to assert cancellation; (7.1) is the full finite-regulator identity.

## 8. A further original-source calculation: the line functional

Let m_lambda, B_lambda and h_lambda be as in the statement. The
Newton kernel derivative estimate on a smooth compact curve gives

    |B_lambda(y)|<=C||lambda||_infinity/dist(y,supp m_lambda)

near its support, and a bounded smooth field away from it. This
follows by integrating C/(r²+s²) in a local arclength coordinate,
with r the transverse distance, and bounding the rest of the curve
separately. The compact smooth density prevents endpoint issues.
At every point of this ACTUAL critical wall curve U=0 and grad U=0.
Smoothness of U therefore gives |grad U(y)|<=C dist(y,Z_c) locally.
On the support neighborhood these estimates prove h_lambda bounded;
elsewhere it is bounded by separation and compactness. The bound is
C||lambda||_infinity.

Newton symmetry and the self-adjointness of curl in bilinear
integration give

    int_Zc lambda A_w.tau_c=int_Omega C.B_lambda.        (8.1)

Here is a justification at the actual H¹ scope. Initially take w
smooth, approximate the line measure by smooth compact densities,
and integrate by parts. Then let their support radii tend to zero.
The original formula A_w=N(2grad w cross grad bar U) is continuous
and its line values converge. On the volume side
|grad U| |B_lambda| is bounded near the curve, and
|U| |B_lambda| is bounded (indeed U vanishes to at least second order
there). These estimates make the two terms of C.B_lambda continuous
in the H¹ norm. Approximation of w in H¹ proves (8.1).

Since div B_lambda=0, integration by parts gives

    int C.B_lambda=2 int w grad bar U.B_lambda=int w h_lambda.
                                                               (8.2)

There is no boundary term: bar U=0 on BOTH original walls. One may
remove a tube of radius eta about the curve first; U=O(eta²),
B_lambda=O(eta^-1), and its lateral area is O(eta), so the smooth-w
tube flux is O(eta²) and tends to zero. The H¹-continuity just proved
then supplies the general w assertion. This also handles the fact
that the curve lies on the outer boundary.

Apply outgoing reciprocity (4.1) to f_a and h_lambda. Since the latter
is bounded, its outgoing response is H¹ with the accepted full inner
boundary condition. Thus

    int_Zc lambda A_w.tau_c
       =int f_a z_lambda=(psi_a,Q_a conjugate(z_lambda))_a. (8.3)

Cauchy--Schwarz, (1.2), and the bounded response map for L² loads
give (9). This is an actual source calculation of the half-line's
coefficient in (7), not merely a name for its missing value. It
retains the original q in U=p-S_-q and the original r in the
factorization of that same field. It proves neither zero nor a sign
for this canonical correlation.

## 9. Directly test the remaining orthogonality claim at the SAME field

The dual field z_phi=R_-^in(a vartheta) has zero inner trace. On the
noncritical inner phase box from §1 its load is exactly

    a vartheta=n Q |grad theta|²,                       (9.1)

which is smooth up to the wall and nonzero for n>0. Inhomogeneous
local Dirichlet regularity, with this smooth right side and zero
inner boundary value, makes z_phi smooth there. This regularity is
the same smooth-domain local estimate supplied by the accepted
analytic addendum; no continuation into material is used.

Suppose Q_a z_phi=0. Since T_a+E is closed, there would be an e in E
and a measurable phase function H such that z_phi=e+H(vartheta) in
H_a. Apply the averaging argument of §1 to the smooth difference
z_phi-e on this same product box, where a>0. It supplies a smooth
representative H(theta) on the interval I and equality up to n=0.
Both z_phi and e have zero inner trace. Therefore H(theta)=0 for
EVERY theta in I, and z_phi=e on the entire interior box. Applying
L there gives Lz_phi=0. But its actual equation is

    Lz_phi=-a vartheta!=0                               (9.2)

there by (1.4) and (9.1). This is a contradiction. Hence
Q_a z_phi!=0 and kappa_phi>0.

Combining this direct nonmembership proof with (4.3) proves (10).
The attempted use of canonical source orthogonality to discard the
full vorticity moment would require discarding the nonzero projected
dual response Q_a z_phi. That subspace-preservation inference is
incorrect on this same original hypothetical pair. The actual
cross correlation with Q_a p may nevertheless vanish; a nonzero
representer does not determine its value on a prescribed vector.

This is the requested further original-source comparison after the
dependence calculation. It uses the actual q phase and the original
incoming/outgoing inverse, not an auxiliary geometry or a freely
chosen replacement for the canonical w. It leaves a precise
unproved source correlation rather than attributing a sign to it.

## 10. Scope and conclusion of the proof attempt

The complete finite-regulator row is evaluated in (4.3); its local
half-vorticity is evaluated with all errors in (6.2)--(6.6); its
longitudinal compensation is evaluated in (7.1); and its actual
line-source functional and strict phase-resolvent nonmembership are
proved in (8.3) and (9.2). These are internal parts of one unverified
candidate. No component-period theorem, fixed-loop variation, or
dependent two-Wronskian projection is republished as new progress.

The half-vorticity formula requires the accepted simple divisor AND
|gamma|>0 on its expressly stated patch. No assertion about a global
vector measure at all critical strata is made. The global scalar
limit is proved independently and includes their full contribution.
All resonances, both walls, the complete canonical source, the
coefficient-one plane, and the actual own-fluid domains stay present.

Nothing here proves canonical nonradiation, a contrary real inner
return, or general N/X/CB/SC uniqueness. This closes the requested
calculation and locates the exact limitation of this vorticity test.


---

# N05 exact original-source comparison

Version 02, AUTHOR_UNVERIFIED. Full proofs: PROOF §§2--9.
No source below replaces the canonical w=R_-^out(a Q_a p).

## The whole row, with both potentials computed from the same source

Let N=(-Delta)^(-1), P_T=curl N curl and P_L=-grad N div.
For the actual complete current C0,

    A_w=N curl C0,
    V_w=N(t_a bar r delta_Gamma+)-N(f_a bar U 1_Omega).

The outer delta is essential, even though its integral and the
integral of the volume term are each zero by full resonance
orthogonality. Zero total mass is not a zero distribution.

At every positive epsilon the two exact source loads are

    h_e^T=2grad bar U.P_T beta_e,
    h_e^L=2grad bar U.P_L beta_e+bar U div beta_e.

The full pairings, including the original outer trace in V_w, are

    int A_w.omega_e=int f_a R_-^out h_e^T,
    -int V_w div beta_e=int f_a R_-^out h_e^L.

Their sum is evaluated pointwise:

    h_e^T+h_e^L
      =epsilon² J.grad S/[U(S+epsilon²)²]
          -2i a bar vartheta S/(S+epsilon²).

The first term tends to zero when tested against EACH fixed H¹
function. Its absolute pairing is controlled by

    2 (int a|z|²)^(1/2)
      (int epsilon^4 rho³|grad rho|²/(rho²+epsilon²)^4)^(1/2),

and the second factor is bounded by the total accepted amplitude
regularization mass. Splitting rho<eta and rho>=eta proves convergence
without assuming an unproved global vector-vorticity measure.

Therefore the entire row is

    lim [int A_w.omega_e-int V_w div beta_e]
      =-2i (Q_a p,Q_a R_-^in(a vartheta))_a.             (S1)

This identifies the dependent row: the Hodge equality is the same
forced Green pairing after exact full-space projection. There is no
additional equation setting its value to zero. In particular the
positive original-current work int mu is a different pairing.

## The actual critical line enters both sides of the local comparison

On the precise simple-divisor, |gamma|>0 patch, the vorticity limit is

    (-nu_+ cross grad_Gamma arg b_0)dS
       +pi sign(gamma) tau_c dH¹|Z_c.

For a cutoff chi, let W_chi denote its full pairing with A_w. The
ENTIRE longitudinal limit is

    lim int chi V_w div beta_e
      =W_chi+int A_w.(grad chi cross alpha)
           -int V_w grad chi.alpha
           -int w bar vartheta (J/rho).grad chi
           +2i int chi a w bar vartheta.               (S2)

Thus deleting the line or deleting V_w would change the actual
source identity. S2 includes the smooth regular-wall term as well
as the half-line coefficient. Smooth cutoffs remain inside the
formula; no shrinking-cutoff estimate is presumed.

The line itself is not an unspecified trace. With
lambda=pi sign(gamma)chi|Z_c, put

    B_lambda=curl N(lambda tau_c dH¹),
    h_lambda=2grad bar U.B_lambda,
    z_lambda=R_-^out h_lambda.

The original grad U vanishes along Z_c, so h_lambda is bounded even
though B_lambda has a 1/distance singularity. Exact source reciprocity gives

    line contribution=(Q_a p,Q_a conjugate(z_lambda))_a,
    |line contribution|<=C delta_a ||lambda||_infinity. (S3)

This is a full-source quantitative estimate on that fixed original
patch. It has no sign and does not set the line contribution to zero.

## Concrete remaining comparison actually executed

After S1--S3, the next specific attempted elimination was the
subspace claim R_-^in(a vartheta) in T_a+E. It is false under the
hypothetical original-pair assumptions, by a direct own-fluid proof.

The original q has nonconstant phase on every noncritical open patch.
Choose a smaller inner collar with phase coordinates (theta,y_2,n),
U=nQ, a>0, and a vartheta=nQ|grad theta|² nonzero. The incoming
response z_phi has zero inner trace and is smooth on this collar.
If it were e+H(vartheta), local averaging makes H smooth on the
phase interval. Its wall trace is zero, so H=0 on the whole interval.
Then z_phi=e on an open collar and Lz_phi=0 there, contradicting
Lz_phi=-a vartheta!=0. Consequently

    ||Q_a R_-^in(a vartheta)||_a>0.                    (S4)

This is a source-specific nonpreservation result, not a new physical
counterpair. It proves that the dual response in S1 cannot be dropped
by the canonical orthogonality to T_a+E. It does not prove that its
cross correlation with the particular vector Q_a p is nonzero.

## Exact first remaining arrow

An independent estimate would have to control the actual correlation

    (Q_a p,Q_a R_-^in(a vartheta))_a

and, if one isolates a critical line, its separate correlation in S3,
with all regular-wall, cutoff, longitudinal, and other critical terms
retained. No forced sign, vanishing, reverse trace bound, canonical
nonradiation, or opposite inner-plane return has been established.
General N/X/CB/SC remain OPEN.
