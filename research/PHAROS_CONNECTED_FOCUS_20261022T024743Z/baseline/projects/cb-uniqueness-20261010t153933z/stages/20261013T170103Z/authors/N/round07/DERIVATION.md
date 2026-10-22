# The two mixed Wronskians: complete radial and angular dependence

Stage11 N07, 2026-10-14. Execution backend: PHAROS.
AUTHOR_UNVERIFIED. This is one whole author proof, not an accepted fact.
No fact_submit, helper, review, mathematical computation, or external
theorem search is used. Earlier author files are preserved unchanged.
General N/X/CB/SC remain OPEN.

The question is whether the two conserved complex currents formed from
the actual field U and the SAME canonical g=p-e_* give independent
control of the derivative correlation left by N06. The answer proved
inside this draft is an exact dependence identity for their complete
phase and amplitude-superlevel projections. The radial terms are kept
before taking any limit. The result does not assert that the full spatial
currents, or another use of them, cannot advance uniqueness.

## 1. Fixed actual pair and the accepted inputs

Fix k>0 and d in S^2 before the obstacles, and p(x)=exp(ik d.x), with
coefficient one. Let closure(D_-) be compactly contained in D_+. Both
original obstacles are nonempty bounded open subsets of R^3, with smooth
complete one-sided embedded boundaries Gamma_-,Gamma_+; their materials,
complete boundaries, and own exteriors are connected. Suppose their full
complex far fields agree in FF4, s(R omega)=exp(ikR)F_far(omega)/(4pi R)
+O(R^-2). Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and U=U_-|Omega.
The material-outward normals are nu_-,nu_+; the shell-outward normals are
-nu_-,nu_+. Define q=partial_nu- U and r=partial_nu+ U.

Fact ccec61f8b1a236b2 supplies the actual smooth Helmholtz field on the
closed shell, its zero values on BOTH complete walls, and the original
unit-plane continuation that excludes constant conormal phase on a
nonzero open wall patch. Fact a47c11bc04d476f2 supplies

    U=p-S_-q,  S_-q(x)=int_Gamma- Phi_k(x-y)q(y)dS_y,
    Phi_k(z)=exp(ik|z|)/(4pi|z|),  L Phi_k=-delta_0.       (1.1)

Set rho=|U|, Z={U=0}, theta=arg U as a circle-valued map off Z,
beta=Im(dU/U), and a=rho|beta|^2 off Z, with zero value on Z. Let R
be the complete regular interior nodal-sheet locus. On an oriented
local sheet set a_R=partial_nR U and theta_R=arg a_R. We always keep
both theta_R and theta_R+pi, so the choice of orientation has no effect.
The exact amplitude conclusion of fact a47c11bc04d476f2 is

    L rho_tilde=a dx+mu_0,
    mu_0=2|a_R|H^2|R+|q|dS_Gamma-+|r|dS_Gamma+,
    int a+mu_0(R^3)=k^2 int_Omega rho,   int a>0.          (1.2)

Here rho_tilde is its compact Lipschitz zero extension. There is no
additional measure on exceptional interior zeros or either physical
conormal-critical set. Its complete Dirichlet spectral setup is also
used. Fact 2abf707933a28273, including analytic addendum B, supplies
the full exterior outgoing Dirichlet solution maps, trace/lifting
framework, and smoothness of homogeneous zero-Dirichlet eigenfunctions.
Only these scopes of these three accepted facts are predecessors.

All circle distribution pairings in Sections 2--7 are BILINEAR. For
the source consumer we separately use linear-first sesquilinear pairings

    Q(v,z)=int_Omega(grad v.grad bar z-k^2 v bar z).

No claim from N05, N06, or MAIN21 is imported as an accepted fact. The
parts needed below are reconstructed inside this manuscript.

## 2. Complete phase measures and the canonical source

For smooth periodic h, V_h=rho h(theta), extended by zero, is Lipschitz
and belongs to H^1_0(Omega): the target map z -> |z|h(arg z) is Lipschitz,
and off Z its weak gradient is h grad rho+rho h' beta. Direct calculation
uses Lrho=a and div(rho^2 beta)=0 and gives LV_h=(h+h'')a off Z.
On a regular sheet U=s A(y,s), A(y,0)=a_R, so the two normal limits
give the following COMPLETE distributional equation:

 L V_h_tilde=(h+h'')(theta)a dx
   +|a_R|[h(theta_R)+h(theta_R+pi)]H^2|R
   +|q|h(alpha_-)dS_Gamma-+|r|h(alpha_+)dS_Gamma+,          (2.1)
    alpha_-=arg q,   alpha_+=arg(-r).

Phases at q=0 or r=0 are not assigned; their displayed measures are
zero there. To exclude an exceptional residual, use
|grad V_h|<=C_h|grad U|. On a compact exceptional interior set, the
H^2-null conclusion included in (1.2) gives ball covers with arbitrarily
small sum of squared radii. The integral of the gradient of the
associated cutoff is bounded by that sum; the volume tends to zero.
The distributional residual therefore vanishes. At a compact wall-
critical set, |grad U|<=epsilon in a neighborhood; a finite smooth wall
atlas gives cutoffs with bounded gradient integral and vanishing volume.
The residual is O(epsilon). Exhaustion and epsilon ->0 prove (2.1)
without assuming that a physical critical set has zero surface area.

Write A=theta_*(a dx), M=theta_*(rho dx). Define the positive circle
measure W by the sheet and wall terms of (2.1). Define W_g similarly
with the multiplier g on both sheet sides and p on both walls, whenever
Lg=0 and g=p there. Testing (2.1) against one and against a compact C^2
extension of g gives

    A''+A=k^2 M-W,
    N_g''+N_g=-W_g,  N_g=theta_*(g a dx).                 (2.2)

The extensions can be built in wall coordinates from the value and first
two inward normal jets, followed by a finite partition of unity and an
ambient cutoff. They do not require an analytic boundary. Explicitly,

 W_g(h)=int_R |a_R|g[h(theta_R)+h(theta_R+pi)]dH^2
        +int_Gamma- |q|p h(alpha_-)dS
        +int_Gamma+ |r|p h(alpha_+)dS.                    (2.3)

Fourier coefficients of A and N_g at |m|>=2 are O((m^2-1)^-1), since
the right sides of (2.2) are finite measures. Their Fourier series are
absolutely uniformly convergent. Thus A=a_T dt and N_g=n_g dt, with
continuous densities. Their distributional second derivatives are
finite measures; integrating such a measure once shows that their first
derivatives have BV representatives. Hence a_T,n_g are Lipschitz and
a_T',n_g' are BV. Both modes m=+1,-1 remain compatibility conditions;
neither has been divided.

Testing div(rho^2 beta)=0 by a cutoff times h(theta) gives

    theta_*(rho a dx)=kappa dt,
    kappa=(1/(2pi))int rho a>0,
    a_T>=kappa/||rho||_infinity.                          (2.4)

For justification one may use the logarithmic cutoff proved in Section
3. Its error is bounded by a constant times
(int rho|grad chi|^2)^(1/2)(int rho^3|beta|^2)^(1/2), and tends to zero.
The strictness follows from int a>0 in (1.2) and rho>0 a.e. on {a>0}.
The two measures a_T dt and kappa dt have different definitions.

Let E be the ENTIRE complex eigenspace {e in H^1_0(Omega):Le=0}.
It is finite dimensional and smooth up to both walls by the accepted
spectral and boundary-regularity inputs. Let P_T be conditional averaging
in L^2(a dx) on the complete phase fibers. Specifically, for a.e. t,

    Sigma_t={theta=t, rho>0, |beta|>0},
    dmu_t=rho|beta|dH^2,
    a_T(t)=int_Sigma_t dmu_t,
    P_T v(t)=a_T(t)^-1 int_Sigma_t v dmu_t.               (2.5)

These formulas follow in local phase-submersion coordinates with
Jacobian 1/|beta|, followed by exhaustion; zero-beta sets carry no a dx.
In particular P_T is an L-infinity contraction on bounded inputs.

Choose e_* in E minimizing ||(I-P_T)(p-e)||_(L^2(a dx)), and set

    g=p-e_*, phi=P_T g, psi=g-phi(theta),
    delta2=int a|psi|^2, F(v)=int a psi bar v.             (2.6)

The minimum exists because (I-P_T)E is finite dimensional and closed.
No eigenfunction is removed or chosen independently of this minimization.
The normal equations give

    F(E)=0, theta_*(a psi dx)=0, F(p)=F(g)=delta2.         (2.7)

Here and below phi is its Lipschitz representative: n_g=a_T phi by
(2.5), so (2.2),(2.4) prove phi in W^(1,infinity), phi' in BV, and

    (a_T^2 phi')'=-a_T[W_g-phi W+k^2 phi M].              (2.8)

All products of a continuous function and a measure use its continuous
representative. The derivative assertion follows by the quotient rule:
a_T,n_g are Lipschitz, their first derivatives BV, and a_T is bounded
below; the first derivative of their quotient is BV by the product rule.

For clarity, delta2>0 is not added as a convenience hypothesis. If
p=e+f(theta) a.e. in L^2(a dx), use a nonconstant-phase open wall chart
supplied by ccec61f8b1a236b2. At some point the tangential phase gradient
is nonzero, so (theta,y_2,n) are smooth coordinates in a smaller inward
box and a>0 there. Averaging the smooth field p-e over a fixed (y_2,n)
rectangle gives a smooth representative of f; Fubini and continuity
give the equality throughout the box and on its wall. The wall values
have modulus one, so |p-e|=1 on the box. Real analyticity extends this
identity throughout the connected shell. The shell is connected because
each point can be joined in G_- to infinity until its first exit from
D_+, thus to the connected outer collar.

For a local phase eta of p-e, the Helmholtz equation implies
Delta eta=0 and |grad eta|^2=k^2. Differentiating gives
Delta|grad eta|^2=2|Hess eta|^2, whence p-e=c exp(i xi.x), xi real,
|xi|=k, |c|=1, with the same constants on the connected shell. Its trace
equals p on the entire connected compact outer wall. If xi!=kd that
wall lies in one affine plane, since a continuous integer-valued phase
difference is constant there. A compact embedded boundary surface
cannot lie in a plane: its local charts would make it an open and closed
nonempty subset of that plane. Thus xi=kd, c=1, e=0.

The remaining p=f(theta) makes beta cross d=0 on the box. The real
analytic current J=Im(bar U grad U) then satisfies J cross d=0 in the
connected original exterior. On x=td+y, y perpendicular to d, |y| large,
U/p is uniformly within 1/2 of one for every t. Its principal phase has
zero transverse derivative, hence is constant on the connected exterior
of the transverse disk; its limit as |y| tends to infinity is zero.
Thus U/p is real on this region and, by real analyticity, throughout
G_-. Its gauged equation implies Delta(U/p)=0 and partial_d(U/p)=0.
In a high half-space, forward rays and the outgoing decay give U/p=1.
Analytic continuation contradicts the nonempty zero wall. This excludes
p in E+T and proves delta2>0. The same wall-chart argument with e in
E intersect T gives a zero representative on a phase interval, hence
e=0; thus e_* is unique, although uniqueness is not needed below.

The full source functional F is continuous on H^1(Omega). Indeed the
positive compact measure nu=L rho_tilde in (1.2) belongs to ambient
H^-1. Testing with smooth approximations of |v| gives
int|v|dnu<=C||v||_H1. A bounded shell extension and bounded psi then
bound the literal volume functional F. This is its fixed extension;
it is not replaced by an arbitrarily chosen boundary functional.

## 3. The paid radial cutoff and all limiting sheet/wall phases

At a regular value lambda>0 of rho, Omega_lambda={rho>lambda} is
compactly contained in Omega and has smooth boundary. Put
n_rho=grad rho/|grad rho| on that boundary; its shell-superlevel outward
normal is -n_rho. Divergence of grad rho gives

    H_0(lambda):=int_(rho=lambda)|grad rho|dS
       =int_(rho>lambda)(k^2 rho-a)dx,
    0<=H_0(lambda)<=k^2 int rho.                         (3.1)

Almost every positive value is regular. One elementary form of the
regular-value argument is as follows. In dimension n, the image of
points where derivatives of orders 1 through n vanish is null: cubes
of side ell meeting them number O(ell^-n), and Taylor's formula bounds
their oscillations by O(ell^(n+1)). The remaining critical points are
covered by hypersurfaces on which some derivative of the first nonzero
higher order has nonzero gradient. Restrict the original function to
each such hypersurface and apply induction in dimension. Exhaust the
smooth open set {rho>0} by compact coordinate boxes. This argument also
applies to the phase-submersion coarea uses after local phase choices.

Let chi_epsilon(rho) be zero below epsilon^2, one above epsilon, and
log(rho/epsilon^2)/log(1/epsilon) between, with 0<epsilon<1. Coarea gives

    int rho|grad chi_epsilon|^2
       <=k^2 int rho/log(1/epsilon) ->0.                 (3.2)

Piecewise smooth cutoffs may be smoothed with the same estimates. They
are compactly supported away from all zeros and both physical walls.

The measures |grad rho|dS on {rho=lambda} converge weakly to mu_0 in
(1.2). For a smooth ambient b the exact formula is

 int_(rho=lambda)b|grad rho|dS
   =-int_(rho>lambda)[b(a-k^2 rho)+grad b.grad rho]dx.     (3.3)

The volume terms converge, and the masses are bounded by (3.1).
Continuous tests follow by uniform approximation. Lift these positive
measures to position times the phase circle. Every limit projects to
mu_0. On U=s A near a regular sheet, the two level sheets have limiting
phases theta_R and theta_R+pi, each with density |a_R|. At noncritical
physical walls the phases are alpha_- and alpha_+, with densities |q|
and |r|. Positivity, compact exhaustion of these regular pieces, and
the zero exceptional/critical mass in (1.2) determine the entire lift.
Thus the full regular-level limit, without selecting a subsequence, is

 int_(rho=lambda) g h(theta)|grad rho|dS -> W_g(h).         (3.4)

It holds as well with g replaced on the lift by g-phi(theta), since g
and phi are continuous on the compact position-times-phase space.
No phase at a critical zero is chosen. In particular the nodal term
in W_g is two-sided and its two phase values need not agree.

## 4. Both conserved Wronskians at every finite regular level

Use sigma in {+1,-1}, and set U_+=U, U_-=bar U (these subscripts
label currents in this section, not the two obstacles). Put

    W_sigma[g]=U_sigma grad g-g grad U_sigma.

Because BOTH g and U_sigma solve Helmholtz, div W_sigma[g]=0. Off Z,

 W_sigma[g]=exp(sigma i theta)
       [rho grad g-g grad rho-sigma i rho g beta].        (4.1)

Retain the radial-gradient term -g grad rho. It cannot be discarded
when pushing the vector field onto phase space.

For a regular lambda>0 define circle distributions (volume ones are
integrable densities) by pushforward from the actual Omega_lambda:

 n_lambda=theta_*(1_(rho>lambda) a g dx),
 H_lambda=theta_*(1_(rho>lambda) rho beta.grad g dx),
 J_lambda=theta_*(1_(rho>lambda) g grad rho.beta dx).       (4.2)

The three COMPLETE radial boundary measures, with normal n_rho, are

 P_lambda(h)=lambda int_(rho=lambda) h(theta)partial_nrho g dS,
 M_lambda(h)=int_(rho=lambda) h(theta)g|grad rho|dS,
 T_lambda(h)=lambda int_(rho=lambda) h(theta)g beta.n_rho dS. (4.3)

In particular P_lambda is the radial derivative flux of g, and
T_lambda is the mixed radial/phase flux. They are not set to zero at
finite lambda. Some of these circle measures may have atoms; all
derivatives and equations below are circle distribution equations.

Define the phase flux K_sigma,lambda and outward-increasing-rho flux
R_sigma,lambda by

 K_sigma,lambda=exp(sigma i t)
                    [H_lambda-J_lambda-sigma i n_lambda],
 R_sigma,lambda=exp(sigma i t)
                    [P_lambda-M_lambda-sigma i T_lambda]. (4.4)

For every smooth periodic h, ordinary divergence on Omega_lambda is

    int h' K_sigma,lambda=-R_sigma,lambda(h),
    K_sigma,lambda'=R_sigma,lambda.                     (4.5)

The minus sign in the first equation is the normal -n_rho of the
superlevel set. Formula (4.5) is the exact amplitude-level pushforward
of each conservation law, including all three radial boundary terms.
Equivalently, for any smooth chi compactly supported in (0,infinity),

 0=int_Omega chi(rho)h'(theta)exp(sigma i theta)
         [rho beta.grad g-g grad rho.beta-sigma i a g]dx
   +int_Omega chi'(rho)h(theta)exp(sigma i theta)
         [rho grad rho.grad g-g|grad rho|^2
                                  -sigma i rho g beta.grad rho]dx. (4.6)

The second line is the full radial flux for arbitrary radial tests;
it is not a boundary condition imposed on an artificial radius.

There is an additional identity that uses only the phase current of U,
and is already available independently of the Helmholtz equation for g:

    div(rho beta)=-grad rho.beta.

Integrating div[rho beta g h(theta)] on Omega_lambda gives

 -T_lambda(h)=-J_lambda(h)+H_lambda(h)+int n_lambda h',
    J_lambda=H_lambda-n_lambda'+T_lambda.                (4.7)

This is where the apparent extra unknown H_lambda is paid. Substitute
(4.7), without suppressing T_lambda, into (4.4). Then

 K_sigma,lambda=exp(sigma i t)
                       [n_lambda'-T_lambda-sigma i n_lambda],
 exp(-sigma i t)[K_sigma,lambda'-R_sigma,lambda]
     =n_lambda''+n_lambda+M_lambda-P_lambda-T_lambda'.    (4.8)

THE RIGHT SIDE IS IDENTICAL FOR BOTH SIGNS. Thus the complete two
first-order projected conservation equations are, after the independent
current transport identity (4.7), exactly the single second-order row

    n_lambda''+n_lambda+M_lambda=P_lambda+T_lambda'.       (4.9)

This is an identity at every regular positive level, before any limit
or removal of a nodal set. It exhibits the dependence explicitly; it
does not infer a method failure merely because an unnamed term remains.
H_lambda is absent from (4.9), but both radial derivative terms remain.
The currents are not claimed equal or conjugate: g is generally complex.

One can check the dependence without using either Wronskian. Apply the
scalar Green identity to g and rho h(theta) on Omega_lambda. The volume
term is int n_lambda(h+h''), while the COMPLETE boundary term is
P_lambda(h)-M_lambda(h)-T_lambda(h'). This is exactly (4.9), with all
three radial measures and their signs. Thus the projected first-order
pair reproduces the finite-level scalar identity itself, not merely
its global zero-level consequence.

## 5. Full zero-level limit and the radial source that survives

Let n=n_g=a_T phi. Coarea and conditional Cauchy--Schwarz give

 H_g(t)=int_Sigma_t rho(beta/|beta|).grad g dH^2,
 int |H_g|^2/a_T dt<=int rho|grad g|^2<infinity.           (5.1)

Moreover H_lambda ->H_g in this weighted L^2 norm, by the same estimate
on {rho<=lambda}, and n_lambda ->n in L^1. Define the radial-gradient
pushforward J_g initially by its logarithmic-cutoff finite part.
For any smooth periodic h, the cutoff version of (4.7) is

 int chi_epsilon g h grad rho.beta
   =int chi_epsilon rho h beta.grad g
      +int chi_epsilon a g h'
      +int rho g h beta.grad chi_epsilon.                (5.2)

The last term tends to zero by (3.2), bounded g,h and int a<infinity.
The first two terms converge absolutely. Consequently the full-limit
distribution exists and has the explicit L^2 density

    J_g=H_g-n'.                                         (5.3)

No absolute integrability of uncut g grad rho.beta is assumed. This
definition also works for a W^(1,infinity) circle test, by (5.2).

The radial line of (4.6), now with chi=chi_epsilon, has a nonzero limit.
Its first term tends to zero by weighted Cauchy--Schwarz and (3.2).
Its last term does too by bounded g and int a<infinity. The middle
term is

 -int chi_epsilon'(rho)g h(theta)exp(sigma i theta)|grad rho|^2dx
 =-int_(epsilon^2)^epsilon chi_epsilon'(lambda)
                  M_lambda(exp(sigma i t)h)d lambda.

The positive averaging weights integrate to one. By (3.4) this tends
to -W_g(exp(sigma i t)h). Hence the complete limiting first-order laws are

 K_sigma=exp(sigma i t)[H_g-J_g-sigma i n]
        =exp(sigma i t)[n'-sigma i n],
    K_sigma'=-exp(sigma i t)W_g.                         (5.4)

The surviving radial source is precisely W_g, not zero. Combining
(5.3)--(5.4) gives the exact dependence identity

 exp(-sigma i t)[K_sigma'+exp(sigma i t)W_g]
                     =n''+n+W_g,    sigma=+1,-1.        (5.5)

Thus either limiting first-order law, together with (5.3), is equivalent
to the existing second-order angular equation (2.2). Taking the second
sign does not produce another equation for H_g.

To check the radial-level limit independently of the logarithmic
averaging, put

 B(lambda)=int_(rho=lambda)(|grad g|^2+|beta|^2)/|grad rho|dS.

Coarea bounds int_0^lambda0 lambda B(lambda)d lambda by the finite
volume integral int rho(|grad g|^2+|beta|^2). Contributions from critical
points can only reduce this coarea integral. There is a sequence of
regular lambda_j ->0 with lambda_j^2 B(lambda_j)->0; otherwise a positive
multiple of int d lambda/lambda would be finite. Surface Cauchy--Schwarz
and (3.1) imply

 ||P_lambda_j||_TV+||T_lambda_j||_TV
       <=C[lambda_j^2 B(lambda_j)H_0(lambda_j)]^(1/2) ->0. (5.6)

The fixed constant includes ||g||_infinity for T. Meanwhile M_lambda
has the FULL limit W_g by (3.4). Thus (4.9) tends to (2.2), including
its radial derivative and mixed-flux terms. No claim that (5.6) holds
along every regular level is needed or made. The logarithmic finite
part (5.3) has a full epsilon limit.

Here are the actual complex wall and sheet sources in (5.4), without
modulus notation hiding a phase. Write q_+=q,q_-=bar q and r_+=r,r_-=bar r.
Then

 W_g(exp(sigma i t)h)
 =int_R |a_R|g exp(sigma i theta_R)
                         [h(theta_R)-h(theta_R+pi)]dH^2
   +int_Gamma- p q_sigma h(alpha_-)dS
   -int_Gamma+ p r_sigma h(alpha_+)dS.                  (5.7)

For h=1 the two regular-sheet terms cancel, leaving the complete
bilinear Green identity int p q_sigma=int p r_sigma. For general h the
sheet term remains. There is no new incident-direction derivative,
extra observation, zero boundary value for g, or freely prescribed q/r.
In particular g=p on both walls because e_* belongs to the full E.

## 6. The canonical transverse Wronskian is invisible to this projection

For a bounded v defined off Z with finite rho-weighted gradient energy,
write the algebraic current W_sigma[v]=U_sigma grad v-v grad U_sigma.
For v=phi(theta) and v=psi this is defined off Z; it is not asserted
to be a globally smooth conserved current. Both have finite weighted
energy because phi' is bounded and int a<infinity.

The cutoff transport calculation with g=1 gives J_1=-a_T'. For the
Lipschitz circle multiplier phi h, (5.2) gives more precisely

    J_(phi(theta))=-phi a_T',
    H_(phi(theta))=a_T phi',
    n_(phi(theta))=a_T phi=n.                            (6.1)

This is justified directly with (phi h)' in the bounded circle
derivative term, or by smooth mollification; it is not an arbitrary
product of a distribution by a nonsmooth function. Subtracting from
(5.3) yields

    n_psi=0,
    H_psi=H_g-a_T phi',
    J_psi=H_g-n'+phi a_T'=H_g-a_T phi'=H_psi.             (6.2)

Therefore BOTH complete logarithmic-cutoff phase fluxes of the
canonical transverse current vanish identically:

    K_sigma[psi]=exp(sigma i t)[H_psi-J_psi-sigma i n_psi]=0. (6.3)

This is a cancellation of two specified source-derived fluxes. It
does not say H_psi=0. In particular the old canonical correlation is

    C_psi=int H_psi(t) overline(phi'(t))dt,
    H_psi=H_g-a_T phi',                                 (6.4)

and (6.3) has eliminated the quantity whose sign was sought. In the
original source variables its value is exactly

 C_psi=int_Omega overline(phi'(theta))rho beta.
                  [ik d p-grad e_*-phi'(theta)beta]dx,
    rho beta=Im(bar U grad U)/rho, U=p-S_-q.             (6.5)

The full canonical e_* is present. Neither conserved current sets it
to zero or replaces it by one convenient eigenmode.

The transverse radial source has not disappeared. Define the signed
circle measure

    W_psi=W_g-phi W.                                    (6.6)

Its values are the regular-sheet weights |a_R|(g-phi(theta_R)) and
|a_R|(g-phi(theta_R+pi)), and the wall weights |q|(p-phi(alpha_-)) and
|r|(p-phi(alpha_+)). These are all retained. Repeating the cutoff
radial calculation for psi, using its boundedness and finite weighted
gradient energy, gives radial limit -W_psi(exp(sigma i t)h).

The corresponding volume divergence is not zero: psi is not Helmholtz.
Let phi_j be smooth periodic mollifications, psi_j=g-phi_j(theta).
For each j, on {rho>0},

    Lpsi_j=-phi_j''|beta|^2
            +2phi_j' grad rho.beta/rho-k^2 phi_j.

First send epsilon ->0 with j fixed in the weak divergence of
W_sigma[psi_j], and then j ->infinity. Formula (5.2) evaluates the
middle term. Uniform convergence of phi_j, L^1 convergence of phi_j',
and bounded total variation of phi_j'' justify all circle limits.
The resulting EXACT measure identity is

    W_psi=-a_T phi''-2a_T'phi' dt-k^2 phi M.              (6.7)

Here phi'' is the finite derivative measure of phi'; a_T is continuous,
and a_T'phi' is the a.e. product of bounded functions. Equivalently,

 lim_j lim_epsilon int chi_epsilon h(theta)U_sigma Lpsi_j dx
                            =W_psi(exp(sigma i t)h).     (6.8)

Indeed the angular current of psi_j has density/distribution
exp(sigma i t)[(a_T(phi-phi_j))'-sigma i a_T(phi-phi_j)],
which tends to zero distributionally, whereas its radial limit tends
to -W_psi. The weak divergence has the opposite sign of their sum.
Expanding Lpsi_j gives (6.7) with no unclassified nodal residue.

Multiplying (6.7) by a_T reproduces (2.8) exactly. Thus even after
retaining the full transverse radial source and the canonical BV
second derivative, these Wronskians yield the same angular equation.
This is the promised explicit dependence, stronger than merely
observing that C_psi has not yet been estimated.

## 7. Comparison with the actual forced response and BOTH conormals

Define the actual outgoing response to the same literal volume source:

    W_F=Phi_k*F_tilde,
    v_F=W_F-K_-(trace_- W_F) on G_-,                     (7.1)

where K_- is the full outgoing Dirichlet solution operator of the
original inner obstacle. Thus Lv_F=-F in G_-, v_F=0 on Gamma_-.
No source is prescribed independently of (2.6). Local H^1 regularity
of W_F follows by cutting off Phi_k on a fixed difference ball: its
Helmholtz derivative is -delta plus a smooth compact function, so its
Fourier multiplier is bounded by C(1+|xi|^2)^-1 outside a fixed ball,
and is bounded on that ball. It maps compact H^-1 sources locally to
H^1. The outgoing correction and its traces use the accepted fact
2abf707933a28273. Write A_F for the FF4 far field of v_F.

In the actual NONRADIATING branch A_F=0, outgoing uniqueness makes
v_F identically zero outside D_+. Consequently w=v_F|Omega has zero
trace on both original walls and outer conormal r_w=0. This is the
particular solution selected by the complete outer Cauchy condition.
An arbitrary zero-wall solution of Lw=-F may differ by an element of E
and need not have zero outer conormal. Neither source compatibility
F(E)=0 nor the Wronskians proves A_F=0.

For this w define complete weak conormals using the SAME functional F:

 <r_w,trace_+ z>-<q_w,trace_- z>=Q(w,z)-F(z), z in H^1.   (7.2)

The expression vanishes on zero-trace z and hence is independent of
the lift; the trace/lifting bounds make it a bounded complete boundary
functional. Since Lg=0 and w has zero trace, Q(w,g)=0. With g=p on
BOTH walls, (2.7) gives the exact physical-source work

    <q_w,p>_- - <r_w,p>_+=F(g)=delta2,
    <q_w,p>_-=delta2>0  in the nonradiating branch.        (7.3)

This use of Green's formula is the mixed current bar g grad w-w grad
bar g: its divergence is -a psi bar g. The conjugate on g is essential
for the positive quantity in (7.3); the currents in Sections 4--6 were
bilinear and are not silently substituted for this sesquilinear pairing.

To compare precisely with the phase-response split, define

    c(t)=int_Sigma_t rho psi dmu_t,
    chat_m=(1/(2pi))int c(t)exp(-imt)dt.

By (2.4), |c|<=kappa||psi||_infinity. Its modes +1,-1 vanish because
F(U)=F(bar U)=0. Let c_H be its half-turn-antisymmetric part with those
two modes removed, and set

 eta(t)=sum_(m odd, |m|>=3) chat_m exp(imt)/[kappa(m^2-1)],
    w_H=rho eta(theta), w_T=w-w_H,
    F_H(z)=kappa^-1 int a c_H(theta)bar z.                (7.4)

The term half-turn-antisymmetric means h(t+pi)=-h(t), not reflection
oddness. The Fourier equation shows eta in W^(2,infinity); no resonant
denominator is inverted. For smooth half-turn-antisymmetric h,j,
the nodal terms of (2.1) cancel, and testing gives

    Q(V_h,V_j)=kappa int(h' bar j'-h bar j)dt.            (7.5)

The map h->V_h extends from this H^1 circle sector to H^1_0(Omega):
use the one-dimensional H^1 bound on ||h||_infinity for h grad rho,
and int rho^2|beta|^2|h'|^2=kappa int|h'|^2 for the other term.
Thus (7.5) holds by density. Smooth mollification of eta in C^1 and
H^2, the uniform bound on eta_j'', and dominated convergence in a dx
extend (2.1) and its conormals to eta. In particular

 Lw_H=-F_H, Lw_T=-(F-F_H),
 Q(w_T,V_h)=0 for every half-turn-antisymmetric h in H^1(S^1),
 q_H=|q|eta(alpha_-), r_H=-|r|eta(alpha_+).                (7.6)

The source F_H is continuous on full H^1 by the positive-measure bound
at the end of Section 2. Distributional convergence of the composition
identity therefore proves the stated complete weak conormals, including
critical wall sets. The actual outer condition is

    r_T=|r|eta(alpha_+),                                 (7.7)

not r_T=0. This density may or may not vanish identically; no strict
nonvanishing is inferred. Adding e in E to a zero-wall solution adds e
to w_T and leaves w_H fixed. In particular the full resonant freedom
is retained, but P_E^(L2)w_T=P_E^(L2)w-P_E^(L2)w_H; individual L^2
resonant coefficients have not been asserted unchanged.

Define the two phase-column wall works and full source work

 R_H^-=int_Gamma- |q|eta(alpha_-)bar p dS,
 R_H^+=int_Gamma+ |r|eta(alpha_+)bar p dS,
 Z_H=F_H(p)=kappa^-1 int a_T c_H bar phi dt.              (7.8)

To justify the last equality, F_H(E)=0 follows from Lw_H=-F_H and
Q(w_H,e)=0 for every e in E. Then use p=g+e_* and conditional averaging
of g. Apply (7.2) separately with F_H and F-F_H, retaining both walls:

    Z_H=R_H^-+R_H^+,
    <q_T,p>_- - <r_T,p>_+=delta2-Z_H,
    <r_T,p>_+=R_H^+,
    <q_w,p>_-=<q_T,p>_-+R_H^-=delta2.                    (7.9)

Thus the transverse response has its full source psi-c_H/kappa and
its full outer return. Formula (6.3) concerns the angular projection
of W_sigma[psi], whereas (7.6) is form orthogonality for w_T; these are
different statements about different fields. The mean-zero identity
theta_*(a psi dx)=0 does not set c=theta_*(rho a psi dx) to zero.
Consequently it supplies no vanishing conormal for w_T.

The exact positive inner return in (7.3) survives (7.9). Inserting
(5.5) or (6.7) contributes only (2.2) or (2.8); there is no resulting
inequality with the opposite sign. Critical q/r zeros are not removed
from (7.2),(7.9): q_H,r_H vanish there, but that does not imply vanishing
of the actual q_w or q_T there.

## 8. The precise conclusion and remaining source question

For the original canonical g=p-e_*, the two conserved complex
Wronskians have the finite-level residual factorization (4.8). It
includes radial derivative P_lambda, mixed radial flux T_lambda, and
the complete level source M_lambda. After paid zero-level limits their
two residuals are exactly exp(plus/minus it) times n_g''+n_g+W_g.
The complete finite-part radial-gradient pushforward is H_g-n_g'.
The canonical transverse currents have zero angular pushforward
because their TWO fluxes both equal H_g-a_T phi', not because that
flux or its pairing C_psi vanishes. Their retained radial/source law
is exactly the canonical covariance equation (2.8).

This is a source-sensitive dependence identity for the specified
projections, not a general impossibility theorem. It settles the
assigned alternative at author-draft level: taking both conserved
Wronskians in this way adds no independent row controlling H_g. It
does not settle whether a different use of their full spatial or
joint radial information could constrain the same actual source.

The actual zero-outer-Cauchy response is compared in (7.1)--(7.9).
Its transverse part keeps r_T=|r|eta(alpha_+) and all E freedom, and
its exact original-plane return remains delta2>0. The missing step is
an independent relation tying the complete quantity (6.5) or the full
transverse source response to a contrary inner-work bound, with the
same actual q,r,e_*, and without adding measurements or assumptions.

Route assessment: NO for obtaining that missing independent row merely
by adding these two phase/level Wronskian equations; UNCERTAIN for an
additional estimate involving the same complete response or information
outside this exact projected system. No physical pair, counterexample,
new geometry, source prescription, kernel deletion, or general uniqueness
claim is made. Main retains publication and review; this body is not a
new fact-graph predecessor.
