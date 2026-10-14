# The canonical source: complete amplitude-weighted energy and its signed return

Stage11 N06, 2026-10-14. Execution backend: PHAROS.
AUTHOR_UNVERIFIED. No fact_submit, helper, review, or mathematical computation.
This is a bounded continuation of N05, not a new accepted predecessor.
All of N05, including its interrupted version, is preserved unchanged.
General N, X, CB and SC remain OPEN.

The calculation below uses the SAME canonical source throughout. Its new
content is the complete rho-weighted identity, the explicit two-sided
nodal limit, the treatment of the canonical angular BV derivative, and
the precise correlation left when this identity is applied to the actual
nonradiating forced response. It does not repeat the Poisson-kernel test.

## 1. Original objects and exact accepted scopes

Fix k>0 and d in S^2 and p(x)=exp(ik d.x), with coefficient one. Let
closure(D_-) be compactly contained in D_+, with both original obstacles
in the fixed CB class, and suppose their complete complex FF4 far fields
agree. Put Omega=D_+ minus closure(D_-), L=Delta+k^2, U=U_-|Omega,
q=partial_nu- U, r=partial_nu+ U. The normals nu_-,nu_+ point out of
their respective materials. The shell-outward normals are -nu_- and
nu_+. No wall or component is replaced. Fact ccec61f8b1a236b2 supplies
the smooth actual field on the closed shell, LU=0, and its zero value
on both complete walls. Its source identity is

    U=p-S_-^+q,
    S_-^+q(x)=int_Gamma- exp(ik|x-y|)q(y)/(4pi|x-y|) dS_y.       (1.1)

Write Phi_k(x)=exp(ik|x|)/(4pi|x|), so L Phi_k=-delta_0, and write
F_far for the common scattered far field normalized by
s(R omega)=exp(ikR)F_far(omega)/(4pi R)+O(R^-2).

This identity and the boundary-source scopes also occur in accepted
a47c11bc04d476f2. In particular the actual outer derivative is

    r=ik(d.nu_+)p-partial_nu+ S_-^+q.                           (1.2)

Set rho=|U|, Z={U=0}, and, off Z, theta=arg U as a circle-valued map,
beta=Im(dU/U), a=rho|beta|^2. Periodic functions of theta require no
global real argument. At zero-weight points a is assigned zero. Let
R be the regular interior nodal-sheet locus. On each oriented local
sheet put a_R=partial_nR U and theta_R=arg a_R. Both theta_R and
theta_R+pi will always occur, so the orientation is immaterial.

The exact amplitude conclusion of fact a47c11bc04d476f2, statement 5, is

    L rho_tilde = a dx + mu_0,
    mu_0=2|a_R| H^2|R + |q|dS_Gamma- + |r|dS_Gamma+,
    int a + mu_0(R^3)=k^2 int_Omega rho.                       (1.3)

The zero extension rho_tilde is compactly supported and Lipschitz.
The exceptional interior zeros are locally H^2-null, and mu_0 assigns
zero mass to them and to both physical conormal-critical sets. These
are the exact accepted scopes used; no assertion about beta extending
across those sets is imported. The independent component-period clause
of fact e1a550f65eb9c368 implies int rho^2|beta|^2>0. Its additional
local divisor hypotheses are not used.

Let E be the ENTIRE complex Dirichlet eigenspace

    E={v in H^1_0(Omega): Lv=0}.

The full spectral setup in a47 and zero-Dirichlet regularity in the
analytic addendum B of fact 2abf707933a28273 give finite dimensionality
and smoothness of its elements up to both walls. No mode or multiplicity
is removed. All pairings below are linear first, and

    Q(v,z)=int_Omega (grad v.grad bar z-k^2 v bar z).

Only these accepted inputs are used as facts. The angular construction,
projection, and response split recalled from N05/MAIN20/MAIN21 are
reconstructed inside this manuscript. Those exposed manuscripts are
advice and author work, not fact-graph predecessors.

## 2. Complete phase compositions and the canonical coefficient

For a smooth periodic h, V_h=rho h(theta), set to zero at Z and outside
Omega, is Lipschitz: the map z -> |z|h(arg z) has Lipschitz constant at
most C(||h||_infinity+||h'||_infinity). Its weak gradient off Z is
h(theta)grad rho+rho h'(theta)beta. The chain rule follows by smoothing
this Lipschitz map in its two real target coordinates. In particular
V_h belongs to H^1_0(Omega).

The equations off Z are

    Lrho=a,   div(rho^2 beta)=0,
    rho div beta=-2 grad rho.beta.

They give LV_h=(h+h'')(theta)a away from Z. On a regular sheet write
U=s A(y,s) with A(y,0)=a_R!=0. The two normal limits give the jump
|a_R|[h(theta_R)+h(theta_R+pi)]. At the physical walls the inward
conormals are q and -r, respectively. Thus the complete formula is

 L V_h_tilde=(h+h'')(theta)a dx
   +|a_R|[h(theta_R)+h(theta_R+pi)]H^2|R
   +|q|h(arg q)dS_Gamma-+|r|h(arg(-r))dS_Gamma+.                 (2.1)

There is no extra exceptional distribution. Indeed grad V_h is bounded
by C_h|grad U|. Interior exceptional sets have cutoffs with arbitrarily
small sum of squared radii, hence arbitrarily small integral of their
gradient; testing the residual distribution with these cutoffs kills
it. Near a compact critical part of a physical wall, |grad U| is at
most epsilon. A fixed finite wall atlas supplies cutoffs with bounded
integral of the gradient and vanishing volume; their contribution is
O(epsilon). The candidate measures have zero mass on these sets by
(1.3). Interior exhaustion and epsilon ->0 complete the argument.

Define the circle measures A=theta_*(a dx), M=theta_*(rho dx), and W
by the sheet and wall terms of (2.1). Testing (2.1) by one gives

    (1+partial_t^2)A=k^2 M-W.                              (2.2)

The coefficients of A at |m|>=2 are O((m^2-1)^-1), because M and W
are finite measures. Hence A has a continuous density a_T(t), obtained
by its absolutely uniformly convergent Fourier series. Modes +1,-1
are retained as compatibility conditions. The distributional second
derivative a_T''=k^2 M-W-a_T dt is a finite measure. A BV primitive
of this measure differs from a_T' by a constant, so a_T is Lipschitz
and a_T' is BV.

Testing div(rho^2 beta)=0 by chi(rho^2/epsilon^2)h(theta), with chi
zero near zero and one away from it, gives a cutoff error bounded by
C_h int_{epsilon<=rho<=2epsilon}|grad U|^2 ->0. Fourier tests therefore
give

    theta_*(rho a dx)=kappa dt,
    kappa=(1/(2pi))int rho^2|beta|^2>0,
    a_T(t)>=kappa/||rho||_infinity>0.                       (2.3)

These two phase measures, a_T dt and kappa dt, are different.

Let P_T denote orthogonal projection in L^2(a dx) onto the closed
space of phase pullbacks. It is conditional averaging on the COMPLETE
fibers. Explicitly, for almost every t, with

    Sigma_t={U!=0, theta=t, |beta|>0},
    dmu_t=rho|beta|dH^2 on Sigma_t,

coarea in local phase-submersion charts gives

    a_T(t)=int_Sigma_t dmu_t,
    P_T v(t)=a_T(t)^-1 int_Sigma_t v dmu_t.                  (2.4)

The formula follows by the local coordinate Jacobian 1/|beta| and
exhaustion; no global fibration is assumed. This also proves the
L-infinity contraction of P_T.

Choose e_* in E to minimize ||(I-P_T)(p-e_*)||_(L^2(a dx)) and put

    g=p-e_*,  phi=P_T g,  psi=g-phi(theta),
    delta2=int a|psi|^2,  F(v)=int a psi bar v.              (2.5)

For completeness this choice is nondegenerate in the present physical
setting. The conormal phase on a nonzero open wall patch cannot be
constant: the Cauchy continuation of Im(exp(-it_0)U) would contradict
sin(kd.x-t_0)+O(1/|x|) in the actual connected exterior (fact ccec,
proof Section 5). There is therefore a smaller wall chart on which
(theta,y_2,n) are smooth coordinates and a>0 for n>0. If a smooth
Helmholtz field equals a measurable phase pullback there, averaging
over a fixed (y_2,n) rectangle supplies its smooth phase representative;
Fubini and continuity give equality in the box and at the wall. For
an element of E this representative is zero on a phase interval, so
analytic continuation makes the element zero. Thus E intersect T={0},
and E+T is closed because (I-P_T)E is finite dimensional.

If p=e_0+f(theta), e_0 in E, the same chart makes |p-e_0|=1 in an
open box. Analyticity implies this throughout the connected shell.
For a local phase eta of p-e_0, its Helmholtz equation gives
Delta eta=0 and |grad eta|^2=k^2. Differentiation yields
Delta|grad eta|^2=2|Hess eta|^2, so p-e_0=c exp(i xi.x), xi real,
|xi|=k, |c|=1. Its trace equals p on the entire connected compact
outer wall. Unless xi=kd and c=1 that wall lies in one affine plane,
which is impossible for a compact embedded boundary surface. Hence
e_0=0. Finally p=f(theta) would give J_U cross d=0 on a box and then
in the connected actual exterior. For x=td+y with y perpendicular to d
and |y| large, U/p is within 1/2 of one uniformly in t. Its principal
phase has zero transverse derivative and tends to zero as |y| grows,
so U/p is real there and then everywhere by analyticity. Its gauged
equation gives Delta(U/p)=0 and partial_d(U/p)=0. Forward rays in a
high half-space force U/p=1, contradicting the nonempty zero wall.
The shell is connected: every point joins its connected outer collar
by following a path in G_- until its first exit from D_+.

Consequently delta2>0, psi is bounded, and the normal equations give

    F(E)=0,   int_Sigma_t psi dmu_t=0 a.e. t,
    F(p)=F(g)=delta2.                                      (2.6)

The source belongs to the dual of the FULL H^1(Omega), not only its
zero-trace subspace. To see this, the positive compact measure
nu=Lrho_tilde in (1.3) is H^-1. Applying it to smooth approximations
of |v| gives int|v|dnu<=C||v||_H1. A bounded shell extension then gives
int a|v|<=C||v||_H1(Omega). Multiplication by bounded psi proves the
claim and fixes F as the literal volume functional in (2.5).

Since Lg=0 and g=p on BOTH walls, pairing (2.1) with a compact C^2
extension of g gives, in BILINEAR measure notation,

    N_g=theta_*(g a dx),   (1+partial_t^2)N_g=-W_g,            (2.7)

where

 int h dW_g=int_R |a_R|g[h(theta_R)+h(theta_R+pi)]dH^2
       +int_Gamma- |q|p h(arg q)dS
       +int_Gamma+ |r|p h(arg(-r))dS.                        (2.8)

Again Fourier decay gives a continuous density n_g, and
n_g''=-n_g dt-W_g is a finite measure. Thus n_g is Lipschitz with
BV derivative. From (2.4), n_g=a_T phi. Positivity of a_T proves

    phi in W^(1,infinity), phi' in BV,
    (a_T^2 phi')'=-a_T[W_g-phi W+k^2 phi M].                 (2.9)

Products with measures use continuous representatives. Equation (2.9)
is obtained by subtracting phi times (2.2) from (2.7); it includes both
physical-wall differences p-phi(arg q), p-phi(arg(-r)), and BOTH sheet
differences. It does not assume phi(theta) is globally spatial H^1.

## 3. Audit and reconstruction of MAIN21

To avoid confusing the two angular coefficients, write eta for the
phase-response coefficient called phi in MAIN21. The canonical
regression coefficient remains phi from (2.5). The word odd means
HALF-TURN ANTISYMMETRY h(t+pi)=-h(t), not reflection oddness h(-t)=-h(t).

For such smooth h,j, the nodal term in (2.1) cancels. Equations (2.1)
and (2.3) give

    Q(V_h,V_j)=kappa int(h' bar j'-h bar j)dt.               (3.1)

The map h -> V_h extends from half-turn-odd H^1(S^1) to H^1_0(Omega).
The term h grad rho is controlled by the circle H^1 bound on h;
the other squared gradient has integral kappa int|h'|^2. Thus the
extension and the form identity are on the claimed complete domains.

Let w be ANY zero-wall solution Lw=-F, with all its E freedom intact.
Such solutions exist: in the complete Dirichlet basis, divide only
the nonresonant coefficients by lambda_j-k^2; the resonant right sides
are zero by (2.6). The weighted energy estimate at large lambda_j
ensures H^1 convergence. No real-frequency inverse on arbitrary loads
has been introduced. Define

    c(t)=int_Sigma_t rho psi dmu_t,
    chat_m=(1/(2pi))int c(t)exp(-imt)dt.

In fact |c(t)|<=kappa||psi||_infinity by (2.3). The coefficients at
m=+1,-1 vanish because V_exp(±it)=U,bar U belong to E. Let c_H retain
only odd |m|>=3, and set

    eta(t)=sum_(m odd, |m|>=3) chat_m exp(imt)/[kappa(m^2-1)],
    w_H=V_eta,  w_T=w-w_H.                                (3.2)

Since c_H is bounded (half-turn antisymmetrization minus two smooth
modes), eta is H^2 and even W^(2,infinity). No resonant denominator
is inverted. Direct use of (3.1), first on finite sums then by density,
gives the correct normalization and full identities

    Q(w_T,V_h)=0 for all half-turn-odd h in H^1(S^1),
    Q(w,w)=(2pi/kappa)sum_(m odd, |m|>=3)
                        |chat_m|^2/(m^2-1)+Q(w_T,w_T),
    Lw_H=-F_H,   F_H(v)=kappa^-1 int a c_H(theta)bar v,
    Lw_T=-(F-F_H).                                        (3.3)

The conditional density of F-F_H relative to a dx is -c_H/kappa;
its phase pushforward is -a_T c_H dt/kappa. These must not be confused.

The complete conormals have the signs

    q_H=|q|eta(arg q),
    r_H=-|r|eta(arg(-r)).                                  (3.4)

Their values at q=0 or r=0 are zero. To justify the nonsmooth extension,
mollify eta periodically. It converges in C^1 and in H^2. The V_eta
compositions converge in H^1, and their displayed wall measures
converge uniformly. Formula (2.1) then proves convergence of the full
forcing in the ambient H^-1 norm. Its distributional limit is the
literal bounded-density functional F_H by circle mollification,
the density a_T, and dominated convergence. Thus this step does not
assume that arbitrary L^2 angular coefficients automatically multiply
every H^1 spatial test continuously.

Two corrections to the prose of MAIN21 are necessary.

First, form orthogonality does not assert P_E^(L2)w_H=0. Hence

    P_E^(L2)w_T=P_E^(L2)w-P_E^(L2)V_eta.                    (3.5)

All resonant FREEDOM is retained: replacing w by w+e_0, e_0 in E,
replaces w_T by w_T+e_0 while w_H is fixed. But the individual L^2
resonant coefficients need not literally be unchanged. There is no
claim of L^2 projection in (3.3).

Second, in the actual nonradiating branch r_w=0, the exact outer
condition is

    r_T=|r|eta(arg(-r)),                                   (3.6)

which must be retained. It is potentially nonzero; strict nonvanishing
does not follow from the printed hypotheses (for instance c_H has not
been proved nonzero). No proof step below sets it to zero or relies
on its being strictly nonzero. Otherwise MAIN21's signs and its factor
2pi/kappa in the energy are correct.

## 4. Nodal cutoffs and the full two-sided limiting boundary measure

The weak spatial gradient of psi is used only OFF Z:

    grad psi=grad g-phi'(theta)beta.

It has finite rho-weighted energy since g is smooth and

    int rho|phi'(theta)beta|^2=int a_T|phi'|^2<infinity.      (4.1)

A hard cutoff at rho=epsilon need not have vanishing weighted gradient
cost. Here is a cutoff that does, on the complete original shell.
For almost every positive t the set Omega_t={rho>t} has smooth compact
boundary inside Omega. Its outward normal is -grad rho/|grad rho|.
Since Lrho=a there, divergence gives

    H(t):=int_{rho=t}|grad rho|dS
         =int_{rho>t}(k^2 rho-a)dx,
    0<=H(t)<=k^2 int rho.                                 (4.2)

Take 0<epsilon<1 and let chi_epsilon(rho) be zero for rho<=epsilon^2,
one for rho>=epsilon, and log(rho/epsilon^2)/log(1/epsilon) between.
This Lipschitz cutoff can be smoothed without changing the estimates.
Coarea and (4.2) give

    int rho|grad chi_epsilon|^2
       <=k^2 int rho / log(1/epsilon) ->0.                  (4.3)

Every chi_epsilon psi is H^1_0: its support stays a positive distance
from all zeros and both walls. Bounded psi, (4.1), (4.3), and dominated
convergence show convergence to psi in weighted L^2 and convergence
of its gradients in L^2(rho dx). This is a WEIGHTED completion; it
asserts neither global unweighted H^1 regularity nor an ordinary
zero trace for psi. Its nonzero physical wall values are retained below.

There is also a complete boundary-measure limit, not merely an energy
estimate. Put mu_t=|grad rho|dS on {rho=t}. For a smooth ambient test b,
divergence gives

    int b dmu_t=-int_{rho>t}[b(a-k^2 rho)+grad b.grad rho].   (4.4)

By integrability and (1.3), this converges to int b dmu_0. The masses
are bounded by (4.2); hence convergence holds against every continuous
test on the compact closed shell. Lift mu_t to the product of that
shell with the phase circle by x -> (x,theta(x)). Every subsequential
limit is a finite positive measure whose spatial projection is mu_0.
On each regular sheet U=s A, the two level surfaces have phases tending
to theta_R and theta_R+pi, and each has limiting density |a_R|. On a
noncritical physical wall the limiting phase is arg q or arg(-r),
with density |q| or |r|. These determine the entire lifted limit:
its projection has no mass on any remaining exceptional or critical
set by (1.3). Compact exhaustion of the regular pieces and positivity
exclude any leftover there. Uniqueness of this limit removes the
subsequence. In particular, every continuous circle h obeys

 lim_(t->0, regular) int_{rho=t}|grad rho| |g-h(theta)|^2 dS
   = int_R |a_R|[|g-h(theta_R)|^2+|g-h(theta_R+pi)|^2]dH^2
     +int_Gamma- |q||p-h(arg q)|^2dS
     +int_Gamma+ |r||p-h(arg(-r))|^2dS.                    (4.5)

Thus BOTH sheet sides and BOTH original unit-plane wall values are
present. No arbitrary phase has been assigned at a critical zero,
and no area-nullity of a physical critical set is needed.

Here is an elementary justification of the regular-value input used
in this section. For a C-infinity scalar f on a compact coordinate
box in R^n, put C_j={all derivatives of orders 1 through j vanish}.
The image of C_n has measure zero: cubes of side ell meeting C_n
number O(ell^-n), while Taylor expansion at such a point bounds the
oscillation on each cube by O(ell^(n+1)). Each C_j minus C_(j+1),
1<=j<n, is covered by countably many patches on which one derivative
of order j has nonzero gradient. Its zero set is a smooth hypersurface
containing C_j in that patch. The restriction of f to the hypersurface
has zero differential at those points. Induction in dimension makes
their images null. For n=1 the Taylor-cube argument already treats
the whole critical set C_1. This proves nullity of critical values;
exhaustion applies to the smooth rho on {rho>0}. The coarea identities
used above are obtained in the noncritical coordinate charts by the
Jacobian 1/|grad rho|; their remaining integrands contain |grad rho|^2
and vanish at critical points.

## 5. The BV angular term: its precise meaning and its zero limit

Write the following finite quantities:

    E_g=int rho|grad g|^2,       M_g=int rho|g|^2,
    T_phi=int a_T|phi'|^2,      A_phi=int a_T|phi|^2,
    M_phi=int rho|phi(theta)|^2,
    E_psi=int rho|grad psi|^2.

Let

    B_g=2 int_R |a_R||g|^2dH^2
                         +int_Gamma- |q|dS+int_Gamma+ |r|dS, (5.1)
    B_psi=int_R |a_R|[|g-phi(theta_R)|^2
                           +|g-phi(theta_R+pi)|^2]dH^2
       +int_Gamma- |q||p-phi(arg q)|^2dS
       +int_Gamma+ |r||p-phi(arg(-r))|^2dS.                 (5.2)

The last two terms of B_g are EXACTLY as printed because |g|=|p|=1
on both original walls. They are not zero Dirichlet data for g.
The terms of B_psi are nonnegative and include each sided phase;
one must not replace its sheet part by 2|a_R| times one phase value.

Take periodic smooth mollifications phi_j of phi. They converge
uniformly, their first derivatives converge in every finite L^p and
are uniformly bounded, and ||phi_j''||_L1<=TV(phi'). Put psi_j=g-phi_j.
The apparently singular angular second-derivative pairing has the
well-defined, explicit approximation

    R_j=int a psi_j overline(phi_j''(theta))dx
       =int a_T(t)[phi(t)-phi_j(t)]overline(phi_j''(t))dt,
    |R_j|<=||a_T||_infinity ||phi-phi_j||_infinity TV(phi')
          ->0.                                           (5.3)

The equality uses the ACTUAL conditional mean in (2.4). It does not
multiply a distribution phi'' by an unproved trace on a phase fiber.
This proves that the canonical BV angular term contributes ZERO in
this specified limit, including its singular part. Merely writing
int a psi phi''(theta)=0 without (5.3) would leave a gap.

For a smooth circle function h, put psi_h=g-h(theta), with delta_h,
A_h,T_h,M_h and B_h defined by the same integrals. The complete measure
equations (2.2),(2.7) give

    B_h=B_g-2 Re int bar h dW_g+int|h|^2dW
       =B_g+k^2 M_h+int a|g|^2-delta_h-2T_h
                         +2 Re int a_T(phi-h)bar h''dt.    (5.4)

Here delta_h denotes int a|psi_h|^2 (not its square root). To check
the second line, use W_g=-(n_g+n_g'') and W=k^2M-a_Tdt-a_T'', then
expand (|h|^2)''=2|h'|^2+2Re(bar h h''). This is integration on the
circle only. No invalid spatial second derivative is inserted.

Apply (5.4) to phi_j. Uniform convergence gives every sheet and wall
limit, (5.3) removes exactly the BV term, and circle L^2 convergence
of the derivatives gives T_phi. Since int a|g|^2=delta2+A_phi, the
result is

    2T_phi=B_g-B_psi+A_phi+k^2 M_phi.                      (5.5)

Equation (5.5) is the full real angular energy consequence of (2.9)
together with the amplitude equation. It is not a new independent
source restriction in addition to them.

For comparison with a direct spatial differentiation, define

    C_psi=int rho grad psi . overline(phi'(theta)) beta dx. (5.6)

This is absolutely integrable by weighted Cauchy--Schwarz:
|C_psi|<=sqrt(E_psi T_phi). For smooth h and the logarithmic cutoff,
integration of div(rho beta)=-grad rho.beta on its nonzero support
gives the exact identity

 int chi_epsilon psi_h bar h' grad rho.beta
   =int chi_epsilon rho grad psi_h.bar h' beta
      +int chi_epsilon a psi_h bar h''
      +int rho psi_h bar h' beta.grad chi_epsilon.          (5.7)

The last term tends to zero by bounded psi_h,h', Cauchy--Schwarz and
(4.3); int rho|beta|^2=int a is finite. The first term converges
absolutely; the second does also for this fixed smooth h. Taking first
epsilon ->0 and then h=phi_j, j->infinity, gives

 lim_j lim_epsilon int chi_epsilon psi_j bar phi_j'
                                      grad rho.beta=C_psi. (5.8)

This supplies the exact finite-part interpretation of the amplitude-
phase cross derivative if its uncut absolute integrability is unknown.
No assertion of that stronger integrability is needed. The entire
cutoff residual and the entire BV residual have now been evaluated,
not silently suppressed. Strong weighted convergence of grad psi_j
follows from int a_T|phi_j'-phi'|^2 ->0.

## 6. Complete rho-weighted Dirichlet identity

The smooth Helmholtz field g satisfies

    L|g|^2=2|grad g|^2-k^2|g|^2.

Pairing with the compact rho_tilde and using (1.3), with a compact
C^2 extension of |g|^2 from the closed shell, gives

    2E_g=k^2 M_g+int a|g|^2+B_g.                          (6.1)

This is a full-space distributional calculation and includes both
unit-wall terms of (5.1). It does not presume a zero trace for g.

Subtract (5.5) from (6.1), and use the ordinary off-Z gradient expansion

    E_g-T_phi=E_psi+2 Re C_psi.

All three energies and C_psi are finite by Sections 4--5. The complete
answer is

  2E_psi+4 Re C_psi
       =delta2+B_psi+k^2(M_g-M_phi).                       (6.2)

Equivalently, writing M_psi=int rho|psi|^2 and
G_psi_phi=int rho psi overline(phi(theta)),

 int rho[|grad psi|^2-(k^2/2)|psi|^2]
       =(delta2+B_psi)/2-2 Re C_psi+k^2 Re G_psi_phi.        (6.3)

No phase mismatch at a regular sheet or physical wall is omitted.
For a smooth approximation phi_j the right side of (6.2) has the
additional term -2 Re R_j before rearrangement; (5.3) proves its
limit is zero. Equivalently, direct use of

 Lpsi_j=-phi_j''|beta|^2
             +2 phi_j' grad rho.beta/rho-k^2 phi_j

on Omega_t gives the following FULL finite-level identity. Write
E_j(t)=int_Omega_t rho|grad psi_j|^2,
R_j(t)=int_Omega_t a psi_j bar phi_j'', and
J_j(t)=int_Omega_t psi_j bar phi_j' grad rho.beta. Then

 2E_j(t)=k^2 int_Omega_t rho(|g|^2-|phi_j|^2)
       +int_Omega_t a|psi_j|^2
       +int_{rho=t}|grad rho||psi_j|^2dS
       +t int_{rho=t}partial_n |psi_j|^2dS
       +2 Re R_j(t)-4 Re J_j(t).                           (6.3a)

Here n=-grad rho/|grad rho|. The fourth term has not been omitted.
For this fixed j let

 A_j(t)=int_{rho=t} (|grad psi_j|^2+|beta|^2)/|grad rho| dS.

Coarea gives int_0^t0 t A_j(t)dt<infinity. There is a sequence of
regular t_l ->0 with t_l^2 A_j(t_l)->0; otherwise integration of
a positive multiple of 1/t would diverge. By (4.2) and surface
Cauchy--Schwarz, both the fourth term in (6.3a) and
t int_{rho=t}psi_j bar phi_j' beta.n dS tend to zero along this
sequence. The divergence calculation giving (5.7), now on Omega_t,
states exactly

 J_j(t)=int_Omega_t rho grad psi_j.bar phi_j' beta+R_j(t)
                  -t int_{rho=t}psi_j bar phi_j' beta.n dS.

Thus J_j(t_l) tends to C_(psi_j)+R_j. Formula (4.5) identifies the
third term in (6.3a) for the full regular-level limit. All remaining
volume terms converge by integrability. Taking this limit and then
j ->infinity gives precisely (6.2), with (5.3) accounting for the
entire angular BV correction. This is a second derivation with every
finite-level term displayed; no derivative boundary residue remains.
It also verifies agreement with the logarithmic-cutoff limit (5.8).

The C^2 extensions used here and in (2.7) require only finite jets:
in each smooth inward wall coordinate extend the value and first two
normal jets to negative distance by their quadratic polynomial, and
combine with an interior cutoff and a finite partition of unity.
The resulting extension is C^2 and compact after an ambient cutoff,
which suffices for all displayed measure pairings.

There is an especially explicit form of the coefficient that remains.
Define the integrable phase flux, on the COMPLETE fibers,

    H_g(t)=int_Sigma_t rho (beta/|beta|).grad g dH^2.

Coarea and fiber Cauchy--Schwarz give

    int |H_g|^2/a_T dt<=int_{|beta|>0}rho|grad g|^2<=E_g,
    C_psi=int [H_g(t)-a_T(t)phi'(t)]overline(phi'(t))dt.     (6.4)

In particular H_g is L^2. In original coefficients the same pairing is

 C_psi=int_Omega overline(phi'(theta)) rho beta.
                     [ik d p-grad e_*-phi'(theta)beta]dx.  (6.5)

Here rho beta=Im(bar U grad U)/|U| off Z and U=p-S_-^+q
is EXACTLY (1.1). Thus (6.5) is a specified pairing of the canonical
coefficient with the derivative of the original plane minus the full
canonical eigenfunction, through the actual original q-source. It
is not an unnamed remainder, a new density, or a measured phase datum.
Equation (2.9) controls n_g=a_T phi and T_phi through the complete
measures; it does not evaluate H_g. MAIN21 instead contains the
different, explicitly retained coefficient

    c(t)=int_Sigma_t rho[g-phi(t)]dmu_t,

and its transverse response. Neither coefficient has been identified
with the other by any supplied identity.

## 7. The same actual forced response and its original-wall cancellation

For clarity about which w is physical to the mathematical source F,
extend F by its fixed volume functional to R^3, set W_F=Phi_k*F_tilde,
and let K map a complete inner-wall Dirichlet trace to its unique
outgoing solution in G_-. Define

    v_F=W_F-K(trace_- W_F) on G_-.

It has Lv_F=-F, zero trace on the entire inner wall, and the actual
outgoing far field A_F. Its complete inner material-normal conormal
is denoted t_F, defined by weak Green with this same full functional.
Local H^1 boundedness of W_F follows by cutting
off Phi_k on a fixed source-target difference ball: its Fourier
multiplier is bounded by C(1+|xi|^2)^-1, since its Helmholtz derivative
is -delta plus a smooth compact function. The outgoing correction and
trace estimates are precisely those of accepted 2abf, Section 1 and
analytic addendum B. This construction does not invert a real interior
Dirichlet operator.

In the NONRADIATING branch, outgoing uniqueness gives v_F=0 outside
D_+, so w=v_F|Omega has both zero traces and complete outer conormal
r_w=0. This particular solution retains whatever E coefficients that
Cauchy condition demands. An arbitrary zero-wall solution may differ
by any element of E and need not have r_w=0.

Define the full conormals, with the SAME volume functional F, by

    <r_w,trace_+ z>-<q_w,trace_- z>=Q(w,z)-F(z), z in H^1.

The right side is independent of the lift and hence defines the weak
conormal on the complete walls. Use Lg=0, zero trace of w and g=p on
both walls. This gives

    <q_w,p>_- - <r_w,p>_+=F(g).                            (7.1)

Combining the NEW weighted identity with this full original-source
pairing, the complete real inner return in the actual nonradiating
branch is therefore

 Re<q_w,p>_-
   =2E_psi+4 Re int[H_g-a_T phi']bar phi' dt
                    -k^2(M_g-M_phi)-B_psi.                (7.2)

The desired nonpositive return bound would require the independent
inequality

  2E_psi+4 Re int[H_g-a_T phi']bar phi' dt
                   <=k^2(M_g-M_phi)+B_psi.                 (7.3)

The identities established here give the strict POSITIVE difference
delta2 between the left and right sides. This is an explicit signed
compensation, not an opposing bound. Positivity of E_psi and B_psi
does not order (7.2): B_psi is subtracted, the Helmholtz mass difference
has no supplied sign, and the concrete derivative pairing (6.5) remains.
Weighted Cauchy--Schwarz supplies only |C_psi|<=sqrt(E_psi T_phi),
which does not imply (7.3).

To compare with MAIN21 without deleting its transverse wall response,
write eta,w_H,w_T as in Section 3 and put

    R_H^- =int_Gamma- |q|eta(arg q)bar p dS,
    R_H^+ =int_Gamma+ |r|eta(arg(-r))bar p dS,
    Z_H=F_H(p)=kappa^-1 int a_T c_H bar phi dt.              (7.4)

The last equality uses F_H(E)=0, which follows from
Q(w_H,e_0)=0 for every e_0 in E, and the canonical conditional mean.
The complete composition equation paired with g, or directly Green,
gives

    Z_H=R_H^-+R_H^+,
    <q_T,p>_- - <r_T,p>_+=delta2-Z_H,
    <r_T,p>_+=R_H^+,
    <q_w,p>_-=<q_T,p>_-+R_H^-.                             (7.5)

These formulas retain the full forcing psi-c_H(theta)/kappa in w_T
and its entire outer condition (3.6). In particular its inner work is
delta2-Z_H+R_H^+, not the work of a zero-outer-conormal transverse state.
The high-phase work and its outer return exactly compensate as printed.
Substituting (6.2) for delta2 in (7.5) leaves exactly (7.2), with
the coefficient (6.5) still present. The positive term in Q(w_H,w_H)
does not turn this affine, original-plane pairing into a norm.

Critical original wall sets are retained in these statements. The
densities q_H,r_H vanish at the corresponding physical conormal zeros;
this does not assert vanishing of q_T or q_w there. Their weak pairings
in (7.1),(7.5) are over the COMPLETE wall, without restriction or
division by q,r. The weighted boundary measure assigning zero mass
to a critical set supplies no rule deleting another conormal there.

If A_F is not zero, v_F need not have zero outer trace and must not be
identified with the zero-wall w in Section 3. The direct outgoing Green
identities, with alpha_k=k/(8pi^2), instead retain

    F(p)=<t_F,p>_-+A_F(d),
    F(U)=A_F(d)-i alpha_k(A_F,F_far)=0,
    F(p)=<t_F,p>_-+i alpha_k(A_F,F_far).                    (7.6)

The outgoing-outgoing Wronskian is i alpha_k times the FF4 angular
pairing; the plane Wronskian yields A_F(d). Thus neither the radiation
cross term nor the actual nonzero outer trace is discarded in that
branch. The nonradiating comparison above is exactly its specialization
with the full outer Cauchy data zero.

## 8. Outcome of this bounded test

The calculation succeeds as a full AUTHOR_UNVERIFIED source identity.
It pays the logarithmic nodal cutoff, the two-sided limiting phase
measure, and the BV angular second derivative of the SAME canonical
coefficient. It retains the unit plane on both original walls, the
entire eigenspace, the full transverse source, and its exact outer
return. There is no residual hidden behind an assumed global H^1 psi.

It does not close uniqueness. The precise remaining original pairing
is (6.4)--(6.5), together with the mass difference and full mismatch
measure in (7.2). The source-specific independent target is (7.3),
or an additional relation tying that full expression to the complete
transverse response (7.5). The angular equation by itself supplies
(5.5); substituting it back reduces the weighted calculation to the
exact Helmholtz multiplier (6.1), with B_g INCLUDING the positive
original wall input. Removing that input would change the problem.

Route assessment: no for an automatic opposite sign from these energy
and angular identities alone; uncertain for an additional independent
estimate coupling the explicit H_g coefficient to the SAME outer
response and all its resonant freedom. No universal impossibility,
physical matching pair, new source prescription, new geometry, or
general N/X/CB/SC result is claimed. Zero native submissions were made.
