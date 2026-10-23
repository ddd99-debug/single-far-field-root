# closureadjoint R7 — complete frozen tau-zero optical projection packet

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Same old ac6 first output. Explicit geometric q lower bound and exact charged
projection; useful comparison to the old tolerance remains open.
One bounded whole object. No native gate or automatic successor.


<!-- BEGIN S.md -->

# Tau-zero optical projection at the frozen first-H output

execution_backend: PHAROS. Worker closureadjoint, assignment R7.
AUTHOR_UNVERIFIED. This is one complete author proposition and diagnosis.
No fact_submit is authorized or performed. Useful optical affordability at
the old state remains unproved; the explicit comparisons below are tests.

## Fixed objects and conventions

Fix the original k>0, d in S² and coefficient-one plane p(x)=exp(ik d·x).
A legal CB material is a nonempty bounded path-connected open set with
compact connected embedded one-sided C-infinity complete boundary and
connected own exterior. For a material E, write G_E=R³\closure(E),
U_E=p+s_E and q_E=partial_nu_E U_E, with the normal pointing into G_E.
The full sound-soft problem holds on G_E and every part of its wall.
For outgoing w, FF4 means

  w(r omega)=exp(ikr)F_w(omega)/(4pi r)+O(r^-2),
  gamma=k/(16pi²).

Use precisely fact_id ac6edaca56e3ddfa's finite positive-h seed D=D*
and executed first outer path B_u=Psi_(u f)(B0), 0<=u<=a. B0 is the
torus with major radius Rtor=32/k and minor radius ator=8/k, axis d.
The original gap delta, finite even n, s=2pi/n, positive h, real rows,
routes, six roots, real symmetric target A_n, and odd trigonometric f
are frozen. The current pair is (D,B), B=B_a, Sigma=boundary B.

The observers remain

  X=H²({50/k<|x|<52/k}) direct-sum H²(S²),
  Yplus=H²({46/k<|x|<54/k}) direct-sum H²(S²).

The angular component is the complete complex FF4; the volume norm
counts each Cartesian multiindex through order two once. The sphere
norm uses value, covariant gradient and Hessian with ordinary area.
Complex inner products are conjugate-linear in the first entry.
The underlying real pairing is their real part.

Write mathcalR_u=U_Bu-U_D, R_u=Obs mathcalR_u, r_u=F_Bu-F_D,
e_u=||R_u||X, and R=R_a, r=r_a, e=e_a>0. The actual path velocities are

  v_u(Psi_(u f)y)=f(y) nu0(y)·nu_u(Psi_(u f)y),
  V_u=Obs E_Bu^+(q_Bu v_u),
  R_u=R_0-integral_0^u V_t dt,
  a=t0 Re<V_0,R_0>_X/v0², v0=||V_0||X, t0=1/4.          (1)

E_E^+ denotes the entire outgoing Dirichlet solver. The physical area
is dS_u=det(DPsi_(u f))|DPsi_(u f)^(-T)nu0|dS0. All complete inverse,
hidden-fluid, channel, normal and area information in ac6 is retained.

## 1. Actual pullback and an independently paid lower bound

Let T_B g=F_(E_B^+g), and let T_B* be its complex L² adjoint for physical
wall area and ordinary sphere area. The actual boundary datum is
z=-U_D|Sigma=mathcalR|Sigma. Thus mathcalR=E_B^+z on all G_B.
Define the real optical functional on X by

  ell_D(W)=Im F_W(d)-2gamma Re<F_D,F_W>_L2(S²).

For smooth g its exact physical-wall pullback and raw defect are

  ell_D(Obs E_B^+g)=Re integral_Sigma g conjugate(lambda_D)dS,
  lambda_D=i q_B+2gamma T_B* r,
  Pi=ell_D(R)=gamma||r||L2²>0.                            (2)

Let P_B,y be the COMPLETE physical-area Poisson column. Introduce the
following forward kernel majorants, all on the actual current B:

  C_X²=integral_Sigma ||Obs_X P_B,y||X² dS,
  C_Y²=integral_Sigma ||Obs_Yplus P_B,y||Yplus² dS,
  C_T²=integral_Sigma ||F_(P_B,y)||L2² dS.                 (3)

These finite quantities bound the respective L² wall-to-observer maps;
C_T<=C_X<=C_Y. They are determined by the full outer inverse and kernel,
not by an inverse control problem. No complete inner inverse enters (3).

The actual outgoing boundary single layer

  (V_B g)(x)=integral_Sigma exp(ik|x-y|)g(y)/(4pi|x-y|) dS_y

satisfies V_B q_B=p|Sigma. Define

  C_V=sup_(x in Sigma) integral_Sigma [4pi|x-y|]^-1 dS_y,
  A_Sigma=area(Sigma), Q=||q_B||L2(Sigma).

Then

  Q>=sqrt(A_Sigma)/C_V>=q_geo,
  q_geo=72sqrt(2)/(125pi)>0.                              (4)

The final constant is derived from the original torus and the already
paid 3/4-to-5/4 global bi-Lipschitz bound of Psi_(a f); it is independent
of n,h and k. It is not an extra positive hypothesis. The proof uses
the layer identity without inverting V_B or excluding its kernel.

Also Q>=||V_a||X/(C_X||v_a||C0). Set

  q_lo=max{sqrt(A_Sigma)/C_V,
           ||V_a||X/(C_X||v_a||C0)},
  sigma_D=||lambda_D||L2, zeta=||r||L2/e, 0<zeta<=1.

The actual known profile v_a is nonzero. One may replace q_lo by the
fully elementary q_geo when desired. The lower bounds are

  sigma_D>=q_lo-2gamma C_T e zeta,
  sigma_D>=Pi/||z||L2>0.                                 (5)

The second bound proves nonvanishing even when the first right side
is nonpositive. A nonpositive first lower bound is inconclusive.
No nonvanishing of b=Re(q_B conjugate(lambda_D)) is required.

## 2. Exact projection and its charged cost

Put

  psi=lambda_D/sigma_D², Psi=Obs E_B^+psi,
  Popt W=W-ell_D(W)Psi.                                  (6)

Then ell_D(Psi)=1 and ell_D(Popt W)=0. This is a real rank-one
projection onto the optical hyperplane. It is not asserted orthogonal
in X. Its removed field is an approximation debit, not a real wall
motion. Its exact norm costs use

  J_X=||Obs_X E_B^+lambda_D||X/sigma_D²,
  J_Y=||Obs_Yplus E_B^+lambda_D||Yplus/sigma_D²,
  J_X<=C_X/sigma_D, J_Y<=C_Y/sigma_D.                    (7)

For the raw normalized target R/e the exact charged X debit is

  D_raw=(Pi/e)J_X=gamma e zeta² J_X.                     (8)

For any fixed controller regularization lambda>0, retain the literal
remaining target

  m_lambda=Re(z conjugate(q_B))/(|q_B|²+lambda²),
  G_lambda=[R-Obs E_B^+(q_B m_lambda)]/e.

Its exact scalar and tau=0 projection debit are

  kappa_lambda=ell_D(G_lambda)
     =[gamma||r||L2²-2gamma Re<T_B(q_B m_lambda),r>_L2]/e,
  W_lambda=Popt G_lambda,
  D_lambda=|kappa_lambda|J_X.                             (9)

Here tau=0 means no scalar-cancelling real outer profile has been
inserted. The ordinary m_lambda term remains in G_lambda as specified.

There is a useful improvement over a lambda^-2 optical majorant:

  |q_B m_lambda|<=|z| pointwise,
  a_lambda=||q_B m_lambda||L2/e<=Z:=||z||L2/e,
  |kappa_lambda|<=gamma e[zeta²+2zeta C_T a_lambda]
                   <=gamma e[zeta²+2zeta C_T Z].        (10)

Thus the optical debit has a regularization-independent upper bound;
higher physical derivatives of m_lambda retain their own costs.

Whenever q_lo>2gamma C_T e zeta, (5)-(10) give

  D_raw<=gamma e C_X zeta²/(q_lo-2gamma C_T e zeta),
  D_lambda<=gamma e C_X[zeta²+2zeta C_T Z]
                         /(q_lo-2gamma C_T e zeta).     (11)

The analogous Yplus debits replace C_X by C_Y. In unnormalized target
units these are O(e²) bounds at fixed outer/source constants. After
division by e they are O(e), with the full constants displayed.

## 3. The full frozen source and a usable trace bound

The following definitions describe the SAME ac6 source. C=C_delta is
the original torus of minor radius 8/k-delta; Gamma_C is its wall,
W0 is the paid OLD continuation of U_B0 on G_C, and g=W0|Gamma_C.
Use all three physical lifts w_h,j and the full complementary field
v_h^bg at their actual six roots. With infinity denoting ORDINARY
far field FF4/(4pi), set

  t_h=h³exp(-mu_ch/h), F_h=(w_h,1^infinity,...,w_h,3^infinity),
  G_h=F_h*F_h, b_h=4pi F_h(-d),
  Re Z_h=t_h² A_n, Z_h=Re Z_h-ikG_h,
  c_h=t_h Z_h^-1 b_h=(A_n-ik Ghat_h)^-1 bhat_h,
  Ghat_h=t_h^-2 G_h, bhat_h=t_h^-1 b_h,
  mu_h,j=t_h^-1 Tr_GammaC(w_h,j)dS,
  nu_bg=Tr_GammaC(v_h^bg-U_C)dS,
  Xi_h=g dS-nu_bg-sum_(j=1)^3 c_h,j mu_h,j.              (12)

All measures have their actual complex masses and spreads. Exactly,

  U_D=W0-E_C^+Xi_h,
  z=-W0|Sigma+(E_C^+Xi_h)|Sigma.                         (13)

Only the old W0 is continued. The new U_B is used on its own exterior.

Let H_n,j=sum_p r_pj P_C,y_p be every frozen model column, including
deleted-row, feedback and real-row perturbations. Put
G_n=(H_n^infinity)*H_n^infinity, b_n=4pi H_n^infinity(-d),
c_n=(A_n-ikG_n)^-1 b_n. The complete coefficient error is

  c_h-c_n=(A_n-ikGhat_h)^-1
             [(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].           (14)

Let g_K,C_c,Delta_b,Delta_G,e_mass,d_ap,M_TV,K0plus,K1plus,H_K,
C_bg be the already paid ac6 P8.2 constants: full Gram margin,
model coefficient bound, load and Gram errors, mass error, physical
aperture diameter, total variation, full Yplus kernel/Lipschitz bounds,
model-column norm, and background bound. Define

  e_c=2(Delta_b+k Delta_G C_c)/(k g_K),
  e_Hplus=sqrt(3)(K0plus e_mass+K1plus d_ap M_TV),
  Eplus=C_bg K0plus h³+e_Hplus C_c+(H_K+e_Hplus)e_c.      (15)

Choose a fixed compact K in G_C containing the whole executed outer
path, with positive distance from Gamma_C. This choice is an observer
for the old source, not a new physical state. Let K0K,K1K bound the
complete Poisson kernel and source Lipschitz differences into C0(K),
and H_Kwall bound the three model columns there. Put

  L_K=max{1,K0K/K0plus,K1K/K1plus,H_Kwall/H_K},
  N_K=||E_Cg-H_n c_n||C0(K),
  W_K=sup_(0<=u<=a)||f nu0·grad W0 composed Psi_(u f)||C0(Sigma0).

The native constants in denominators are taken with their already
positive majorants. If an original majorant were zero, use the direct
sum (P13) instead of a ratio. These formulas do not enlarge e_*.
Let L=Obs L_delta be the complete leading source of ac6 S2,
ell=||L||X, eta=Re<V0,L>_X/(v0 ell),
c_plus=1+eta/16 and c_minus=(47/64)(1-eta/16). Then

  Z<=Z_bar:=sqrt(A_Sigma)/(c_minus s²ell)
                   [N_K+L_K Eplus+a W_K].              (16)

Every term is an actual finite source or forward-kernel quantity.
The direct finite-sum norm N_K does not require a new derivative
transfer or new small-h threshold. P also gives its optional O(s²)
enclosure using the original periodic quadrature and passive quotient.

The current larger-observer ratio is paid by the full executed path:

  ||R||Yplus/e<=L_R,
  L_R=[||L||Yplus/ell+eta/16
       +t0 c_plus ||V0||Yplus/v0
       +M t0² c_plus² s²ell/v0²]/c_minus.              (17)

In particular ||W_lambda||X<=1+C_X Z_bar+D_lambda and
||W_lambda||Yplus<=L_R+C_Y Z_bar+|kappa_lambda|J_Y.
These are target norms; no inverse-profile or nonlinear budget is claimed.

## 4. The exact old-reserve comparison and outcome

Keep the OLD definitions without enlarging or reselecting anything:

  K_B=2kappa0, U_*=K_B||load_p||,
  B1=c_A1 F_1, B2=c_A2 F_1²,
  H_*= (2K_B³B1²+K_B²B2)||load_p||,
  H=C_obs H_*, M=max(1,H/2), Lresp=max(1,H),
  C_*=max(1,M,Lresp)=max(1,H), v_-=v0/2,
  e_*=min{1,v_-²/(64t0 C_*),
             rB v_-/(64F_6^+),delta v_-/(64F_0^+)}.     (18)

Here F_j=||f||Cj, F_j^+=max(1,F_j), and the coefficient, load and
sphere-observation constants are precisely those of ac6 P5.2-P5.3.
They precede the frozen n,h. The full pair inverse still contains K_D*;
its perturbation was zero on the already executed outer path.

At this state the already paid upper cap is

  e<=E_H:=c_plus s²ell<=c_plus e_*/8<=17e_*/128,          (19)

and the original source selection further gives, with C_R^+=max(1,C_R),

  E_H<=c_plus min{e_*/8,ell,
               ell³eta²/[1024(C_R^+)²],
               ell³/[4096(C_R^+)²]}.                   (20)

Declare the optical allowance epsilon_opt=1/32, matching the budgetR3
split (another 1/32 for approximation would total 1/16<1/8).
Using the source bound Z_bar, a single sufficient frozen inequality is

  gamma E_H [32 C_X(1+2 C_T Z_bar)+2 C_T] <= q_lo.       (21)

For the raw target its counterpart is

  gamma E_H (32 C_X+2 C_T) <= q_lo.                     (22)

Either inequality pays the positive denominator AND the indicated
1/32 optical debit. Replacing E_H,Z_bar,1 by the actual e,Z,zeta in
(11) gives the sharper test. For a raw e/4 allowance, replace 32 by 4
in (22). No one of these tests has been certified on the frozen pair.

For example, using only the response part of e_*, (21) would follow
from the additional comparison of EXISTING constants

  [c_plus gamma v_-²/(512t0 C_*)]
           [32 C_X(1+2 C_T Z_bar)+2 C_T] <= q_lo.       (23)

The geometric and full-source versions substitute the other respective
upper caps from (18)-(20). The native construction does not state a
bound comparing its old C_*,v_-,rB,delta,F_j with the complete outer
kernel factor in (21), or with Z_bar. The proof examines the actual
definition (18); it does not identify C_X with C_obs or claim that
finiteness or the number 64 pays this missing comparison.

Result: the outer pullback, independently paid q lower bound, exact
tau=0 projection, improved scalar bound, and precise frozen tolerance
tests are supplied in one author object. The useful raw and G_lambda
debits remain unresolved. Certificate-level counterpressure in P8
rules out an inference from the displayed scalar reserve inequalities
alone; it is explicitly not a physical CB counterexample or a proof
that the actual projection is too expensive. No b-divisor claim,
nonlinear profile-budget intersection, new physical H, renewal or
exact CB endpoint is asserted.

<!-- END S.md -->

<!-- BEGIN P.md -->

# Proof and fixed-reserve audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
All new steps below are internal to this one object. Carrying native
facts are ac6edaca56e3ddfa, affc6ad13adab66d, 9c6765dbbdd8695f and
edce6d1507222d53. The source background L¹ bound and full normalized
measure formula were checked directly in affc P6.4-P6.7.
The budgetR3 author packet supplied a lead, not a premise.

## P1. Rebuild the pullback from the complete Green identity

Native edce6d1507222d53 part 1, applied to the actual B and an outgoing
field E_B^+g, states with its complete FF4 and physical area

  integral_Sigma g conjugate(q_B)
     =T_Bg(d)-2i gamma integral_S2 T_Bg conjugate(F_B).   (P1)

Taking imaginary parts gives ell_B(Obs E_B^+g). Since F_B-F_D=r,

  ell_D(Obs E_B^+g)
     =Im integral g conjugate(q_B)
                  +2gamma Re<T_B* r,g>_L2(Sigma)
     =Re integral g conjugate(iq_B+2gamma T_B* r).       (P2)

This proves (2), including its conjugation and sign, without identifying
an elliptic DtN with an L²-bounded map. Equivalently the accepted skew
Green formula gives (Lambda_B^+-Lambda_B^-)/(2i)=gamma T_B*T_B,
where the individual DtN operators have their Sobolev domains and the
difference is smoothing. This last identity is only a consistency check.

Both actual unit-plane responses obey Im F_E(d)=gamma||F_E||L2²
by native edce part 2. Subtracting and expanding the square gives

  ell_D(R)=gamma||F_B-F_D||L2²=Pi.                      (P3)

Native ac6 gives e>0. If r vanished, the complete outgoing sphere
expansion would have all coefficients zero; uniqueness in the connected
G_B would imply R=0. Thus Pi>0. The full-X norm contains H²(S²),
so evaluation at d and the L² pairing define a continuous real functional.
No radiation mode is removed.

The entire Dirichlet Poisson and FF4 kernels are supplied by native9c
Part I §§0-2, with the full outgoing weak inverse. They are smooth on
the separated observation sets and the compact whole wall. For any
L² datum, the Bochner integral and Cauchy-Schwarz give the three bounds
in (3). This constructs the observation maps for L² data; it does not
assert H¹ wall regularity for arbitrary L² data. Our actual data are
smooth. The current kernels include every geometric pullback and area.

## P2. Pay the q lower bound without a real-frequency inverse

The same native edce source identity says that the outgoing single layer
of q_B equals p inside B, and equals -s_B in G_B. Its trace is continuous
across a smooth wall. In this setting that can also be checked directly:
split the surface into a small graph disk and its complement. The kernel
is bounded by a constant times 1/|x-y|; its surface integral over the
small disk is O(radius), uniformly as x approaches the wall. The
complementary integral is continuous. Since q_B is smooth, the split
proves equality of the one-sided limits. Consequently

  V_B q_B=p|Sigma.                                      (P4)

The modulus of the kernel is at most [4pi|x-y|]^-1. Its row integral
is C_V; by symmetry its column bound is the same. To show the L² norm
bound directly, write Kabs for this nonnegative kernel. For any g,

  |V_Bg(x)|² <= [integral Kabs(x,y)dS_y]
                         [integral Kabs(x,y)|g(y)|²dS_y].

Integrate in x, use the row and column bounds, and obtain
||V_Bg||L2<=C_V||g||L2. Since |p|=1 pointwise, (P4) proves
Q>=sqrt(A_Sigma)/C_V. This works in the presence of any layer kernel.

Here is a complete geometric upper bound for C_V. Parameterize the
original torus by

  Y0(theta,phi)=((Rtor+ator cos theta)cos phi,
                (Rtor+ator cos theta)sin phi,ator sin theta).

For principal angle differences u,v in [-pi,pi], let
rho=Rtor+ator cos theta and rho'=Rtor+ator cos theta'. Then

  |Y0(theta,phi)-Y0(theta',phi')|²
    =4ator²sin²(u/2)+4rho rho' sin²(v/2)
    >=(4ator²/pi²)(u²+v²),                             (P5)

because rho,rho'>=Rtor-ator=3ator and
|sin(t/2)|>=|t|/pi for |t|<=pi. The area density is at most
ator(Rtor+ator). The square [-pi,pi]² lies in the disk of radius
sqrt(2)pi; integrating 1/sqrt(u²+v²) there gives 2sqrt(2)pi².
Therefore the original row bound satisfies

  C_V0<=(Rtor+ator)sqrt(2)pi²/4
        =10sqrt(2)pi²/k.                               (P6)

Native ac6 P5.1 has ||DPsi-I||<1/4 globally for every old chart member.
The mean-value estimate for Psi-I gives chord lower bound 3/4 and
upper bound 5/4. The area singular values are bounded between (3/4)²
and (5/4)². Pulling the integral back to the original torus gives

  C_V<=(25/12)C_V0,
  sqrt(A_Sigma)>=(3/4)sqrt(4pi²Rtor ator)=24pi/k.

Combining with (P6) gives q_geo=72sqrt(2)/(125pi), proving (4).
Every factor is from the old paid geometry. In particular this is
an independent global L² bound despite possible pointwise q_B zeros.

The other lower bound for Q follows from
||V_a||X<=C_X||q_B v_a||L2<=C_X Q||v_a||C0. The native profile
and dot-product transport show ||v_a||C0>0. The adjoint norm satisfies
||T_B*r||L2<=C_T||r||L2, proving the first bound in (5).
Using (P2) with g=z and (P3) gives
Pi<=sigma_D||z||L2. Here z cannot vanish because its outgoing solution
is the nonzero R. This proves the unconditional second bound in (5).

## P3. Projection, regularization contraction and exact debits

The boundary integral of psi against lambda_D is one and real, giving
ell_D(Psi)=1. Hence Popt²=Popt and its range is ker ell_D. The exact
X and Yplus norms of Psi are J_X,J_Y. Applying (3) to lambda_D
gives (7). This projection minimizes the L² boundary norm among traces
with specified optical value; that observation does not make its image
the least-X-norm correction. No such minimization claim is needed.

For real m, the i q_B part contributes zero to ell_D(E_B(q_Bm)), so

  ell_D(Obs E_B(q_Bm))=2gamma Re<T_B(q_Bm),r>_L2.         (P7)

Subtracting this scalar from Pi and dividing by e proves (9).
At each point where q_B may or may not vanish,

  |q_B m_lambda|
    <=|z| |q_B|²/(|q_B|²+lambda²)<=|z|.                 (P8)

There is no division by q_B. Integrating proves the bound on a_lambda.
Cauchy-Schwarz in (P7), followed by the complete T_B bound, proves
(10). This is stronger for the optical estimate than bounding
||m_lambda||C0 by a multiple of lambda^-2. It leaves all derivative
and physical-profile questions to their own calculation.

The removed terms in (8)-(9) are scalar multiples of the same Psi.
Their norms therefore equal the displayed exact debits. Combining
with the positive lower bound in (5) proves (11). If the lower bound
does not certify positivity, keep the exact sigma_D,J_X,J_Y; replacing
the denominator by a new assumed constant would not be valid.

## P4. Full positive-h source and the present boundary datum

On the old exterior G_C, every physical lift w_h,j/t_h is homogeneous
and outgoing, with normalized aperture trace mu_h,j. The complete
background difference v_h^bg-U_C is homogeneous there with trace nu_bg.
Native ac6 P8.2 and affc6ad13adab66d P6.4-P6.7 retain their source
cancellation, the L¹ bound ||nu_bg||TV<=C_bg h³, and the whole Schur
system; the complete Poisson representation gives

  w_h,j/t_h=E_C mu_h,j,
  v_h^bg-U_C=E_C nu_bg,
  W0-U_C=E_C g.                                        (P9)

Subtracting their full sum proves (12)-(13). For every actual aperture
A_p,h with frozen endpoint y_p, its contribution at x in K is exactly

  integral_Ap,h P_C,y(x)dmu_h,j(y)
   =mu_h,j(A_p,h)P_C,y_p(x)
       +integral_Ap,h [P_C,y(x)-P_C,y_p(x)]dmu_h,j(y).   (P10)

The complex mass and the full zero-mass spread are both kept. There
are three columns, including the generally nonzero finite-h third
coefficient, and the entire signed complementary trace in (13).

Subtract the model and actual matrix equations to obtain (14).
Since the actual full Gram is at least g_K I/2, for complex c

  |c*(A_n-ikGhat_h)c|>=k(g_K/2)|c|².

Thus the inverse norm is at most 2/(k g_K), which proves the e_c bound.
This retains all Gram cross terms and the load tied to the same original
plane. No individual lift or source derivative is manufactured from a
C0 approximation.

Let N_h,j=E_C mu_h,j and B_h=E_C nu_bg. The EXACT source discrepancy is

  E_C Xi_h-(E_Cg-H_n c_n)
    =-B_h-(N_h-H_n)c_n-N_h(c_h-c_n).                    (P11)

Equation (P10), the native mass/diameter/variation bounds, and the full
background give, on K,

  e_HK=sqrt(3)(K0K e_mass+K1K d_ap M_TV),
  E_K=C_bg K0K h³+e_HK C_c+(H_Kwall+e_HK)e_c,
  ||E_C Xi_h-(E_Cg-H_n c_n)||C0(K)<=E_K<=L_K Eplus.      (P12)

If a ratio in the definition of L_K is unavailable, the explicit E_K
in (P12) is the correct replacement. The native positive majorants
used in the saved source formula make L_K finite here. This is a
termwise source estimate, not an inference of near-wall norm control
from arbitrary small X data.

The complete first path obeys a||f||C0<delta/256 by ac6 P7.2.
Consequently its surfaces have positive clearance from the original
Gamma_C; a compact K as in S exists. On the path, W0|Sigma0=0 and

  |W0(Psi_(u f)y)|<=u W_K.

Apply (13), (P12), and sqrt(A_Sigma) times the C0 bound. The native
e>=c_minus s²ell gives exactly (16). This proof does not require an
additional estimate on n or h. N_K is the norm of one explicitly known
finite combination of complete Poisson columns, rather than the norm
of an unknown inverse controller.

## P5. Optional order-sharp model enclosure and full outer transport

For an entirely source-majorized version of N_K, write
H0=E_C(Re g,Im g,cos phi), c0=(1,i,0)^t and H0c0=E_Cg.
The complete native model satisfies c_n=rho_n c0, 3/4<rho_n<5/4.
The real passive quotient is

  rho(H)=-Im[c0* b(H)]/[k||H^infinity c0||L2²],
  b(H)=4pi H^infinity(-d), rho(H0)=1.                  (P13)

Its exact derivative along a three-column variation Kcol is

  D rho(H)[Kcol]
   =-Im[c0*b(Kcol)]/(k E(H))
      +Im[c0*b(H)] 2Re<H^infinity c0,Kcol^infinity c0>
                                      /(k E(H)²),     (P14)

where E(H)=||H^infinity c0||L2². The original model neighborhood has
E(H)>=E(H0)/2>0. Taking the finite supremum of (P14) gives C_rho in
any source norm that controls the full angular L² columns and their
evaluation at -d. Both entries of the derivative, including full
radiation feedback, remain in this constant.

The periodic Banach-valued integrand J_delta P_C,Ydelta f_delta^t
has four parameter derivatives into C0(K) and into that source norm.
Applying (1-partial_theta²-partial_phi²)² to its Fourier coefficients
bounds them by a constant times (1+|l|²)^-2. Only l=nq survive the
shifted n-by-n quadrature; summing |q|^-4 over q!=0 proves an O(s⁴)
error. The deleted original row has size at most a specified C_del s²;
the native real-row perturbation and feedback totals are O(s⁸).
For the frozen source these give explicit finite D_K,D_src with

  ||H_n-H0||C0(K)<=D_K s²,
  ||H_n-H0||source<=D_src s².                           (P15)

Constants are the just-described derivative sum, deleted-row kernel
norm and original feedback/perturbation bounds. They involve no new
choice of rows. By the mean-value formula in (P14),

  N_K<=A_K s²,
  A_K=C_rho D_src ||E_Cg||C0(K)+(5sqrt(2)/4)D_K.         (P16)

This optional enclosure can replace the exact N_K in (16), yielding

  Z_bar<=sqrt(A_Sigma)/c_minus
        [A_K/ell+L_K eta/32+t0 c_plus W_K/v0].          (P17)

Here we used Eplus<=s²ell eta/32 and a<=t0 c_plus s²ell/v0.
It pays an explicit finite coefficient of e; it does not make that
coefficient small. The main test may use the sharper exact N_K.

For the outer observer, ac6 supplies

  R=R0-a V0+N_a, ||N_a||Yplus<=M a²,
  R0=s² L+epsilon, ||epsilon||Yplus<=s²ell eta/16.

Divide by e>=c_minus s²ell and use the same bound on a to obtain
(17). The entire outer path is present. Its current q, normal and area
enter through the true shape derivative (1); the inner source and all
six roots have zero drift only because D stayed fixed. No parity or
signed Gamma_delta estimate enters this projection argument.

## P6. Compare the cost with the OLD forward constants

For any desired optical tolerance epsilon>0, (11) is at most epsilon
under the single sufficient inequality

  gamma e {C_X[zeta²+2zeta C_T Z]
                         +2epsilon C_T zeta}<=epsilon q_lo. (P18)

Its positive C_X term certifies q_lo-2gamma C_T e zeta>0. Replacing
e by E_H, zeta by 1 and Z by Z_bar gives (21) for epsilon=1/32.
The raw calculation sets the term containing Z_bar to zero, giving
(22); the e/4 version sets epsilon=1/4. These are sufficient tests
for this particular projection. The necessary and sufficient tests for
its ACTUAL cost remain (8)<=epsilon and (9)<=epsilon.

Native ac6 P5.2 fixes the complete weak inverse on the original outer
reference domain with all sphere modes and original load. Its actual
second derivative bound is H_* from (18); C_obs then maps a weak-field
trace at the fixed sphere into Yplus. It follows exactly that
C_*=max(1,H), with no hidden enlargement for the present projection.
The full pair inverse is max(K_D*,K_B); K_D* does not occur in H because
the perturbation of that block was zero. Formula (18) is copied here
to expose these dependencies, not to assume a smaller inverse.

The old statement gives e<=E_H<=c_plus e_*/8. Substituting the response
part of e_* proves that (23) is sufficient. Substitution of the other
parts gives respectively

  c_plus gamma rB v_- [32C_X(1+2C_T Z_bar)+2C_T]
                         /(512 F_6^+)<=q_lo,
  c_plus gamma delta v_- [32C_X(1+2C_T Z_bar)+2C_T]
                         /(512 F_0^+)<=q_lo.           (P19)

The source versions use the last two caps in (20). The smallest
available cap is useful, but each is an existing scalar comparison
to prove. The native Eplus threshold controls the three source-error
terms; it does not bound C_X or the trace-amplification L_K and N_K/ell.

In particular, C_X is not C_obs. C_obs takes full outgoing data at S45
to observations farther out. C_X first takes arbitrary L² data on the
actual material wall to that sphere. The latter operation requires
the whole Poisson/conormal kernel estimates of native9c, with their
wall-to-sphere factors. A finite complete inverse supplies these
constants, but there is no printed numerical comparison making their
product in (21) bounded by (18). Also v0 measures the one chosen real
profile f; it is not a lower bound for an arbitrary complex wall response.

Even the bound on the chosen first derivative only gives

  v0<=C_obs K_B² B1||load_p||,
  v0²/C_*<=C_obs K_B||load_p||/2,                       (P20)

using H>=2C_obs K_B³B1²||load_p|| and v0>0. This leaves the factors
C_X,C_T,q_lo and Z_bar in (23). Substituting (P20) therefore fails
to pay the desired threshold. It is not a forward-to-control norm
identification.

## P7. What the source helps, and what it does not settle

Two direct attempts have now been carried through. The geometric-layer
attempt genuinely pays the global q bound (4); the old response/source
attempt pays E_H,Z_bar,L_R and gives (21)-(23). The remaining inequality
is a comparison of specified quantities on the unchanged pair.

The source formulas improve the situation beyond mere O(e) notation:
the same old errors give the trace bound (16), and (P8) removes lambda
from this scalar price. The exact signed cross term in (9) can also be
smaller than its upper bound. Neither improvement supplies a numerical
bound on (21) from the already declared entrance conditions.

The q lower bound alone is not the price. Normalizing lambda_D requires
its residual correction; then its complete outgoing image must be paid.
The exact image cost J_X can be much smaller than C_X/sigma_D, so a
failure to certify (21) does not show that (8) or (9) exceeds 1/32.
Likewise a passed optical test would only pay one approximation debit,
not a physical nonlinear profile or cumulative geometry allowance.

## P8. Honest counterpressure on the automatic-reserve inference

Here is a deliberately limited scalar test. Fix any positive numbers
K_B,C_obs,B1,B2,||load_p||,v0,rB,delta,F_j,ell,eta,C_R^+ that satisfy
the displayed native definitions and have v0>0,0<eta<=1. Define H,
C_*,e_* by (18), and choose one finite even n satisfying the original
source restrictions. Fix positive E_H=c_plus s²ell and a positive
q_lo (one may take q_geo). Hold every one of these quantities fixed.

The printed scalar reserve predicates do not impose an upper bound on
the additional wall-to-observer kernel majorants. At the level of those
predicates only, set C_T=C_X=L and take L arbitrarily large. All old
predicates and (18)-(20) are unchanged, while even the raw sufficient
left side gamma E_H(32C_X+2C_T)=34gamma E_H L eventually exceeds q_lo.
Keeping C_T fixed and increasing C_X also fails the comparison. A
positive source Z_bar only increases the target majorant.

This proves precisely that no implication follows by algebra from the
displayed reserve formulas plus finiteness of the new kernel constants.
It does NOT construct a torus or a physical CB state with freely
assignable constants. It does not satisfy an unstated exact relation
between all physical operators, and it does not refute a future proof
of such a relation. Indeed even inflating a valid upper majorant would
pass this stress test without changing the actual projection at all.
That is why the conclusion is an unpaid sufficient certificate rather
than an all-control obstruction or an assertion that the actual cost
is large. A real failure claim would need a lower bound for the actual
J_X and scalar in (8)-(9), which this packet does not have.

There is a second specific issue with using the larger-domain source
estimate as a payment: Eplus is controlled in its declared Yplus
kernels. The fixed source-to-wall ratios L_K and N_K/(s²ell) can be
finite without being bounded by 1, C_* or v_-. Replacing either by
one would discard its positive source-distance and chart factors.
The complete finite source is retained in (12)-(17) precisely to make
this missing factor visible. We have not proved that those factors are
large on the actual frozen source.

The physical counterexample search is therefore inconclusive. The two
concrete successful deductions are the independent geometric q lower
bound and the lambda-free optical majorant. The final old-reserve
comparison remains open. A new initial qualification could explicitly
include (21), but doing so now would change the task's fixed n,h,f,
delta or amplitude, and is not done here. Main may use this exact
diagnosis when choosing further work; no successor is started.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# Result: the q lower bound is paid; the old projection reserve is not

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No native gate.
Assignment R7 outcome: precise unpaid frozen-constant comparison.
Route worth continuing: **uncertain**.

The literal ac6 first output admits the exact inner-reference optical
pullback

  lambda_D=i q_B+2gamma T_B*F_R.

This round rebuilds the tau=0 projection from the complete native Green
identity, keeping its actual outgoing image as a charged error. It does
not require the real scalar divisor b to be nonzero.

The boundary single-layer identity V_Bq_B=p genuinely pays a new useful
ingredient. A Schur estimate and the old 3/4-to-5/4 torus deformation
bounds give

  ||q_B||L2>=sqrt(area Sigma)/C_V
              >=72sqrt(2)/(125pi).

This constant is explicit and derived from the existing geometry. No
real-frequency layer inverse, kernel removal or extra q hypothesis is
used. The actual pullback consequently obeys

  ||lambda_D||L2>=q_lo-2gamma C_T||F_R||L2,

with q_lo defined in S5. Independently, Pi/||z||L2 is a strictly positive
lower bound, where z=-U_D|Sigma and Pi=gamma||F_R||L2². The latter
nonvanishing bound is not automatically a useful projection price.

For Psi=Obs E_B(lambda_D/||lambda_D||L2²), the exact normalized raw
debit is (Pi/e)||Psi||X. For the literal remaining G_lambda the exact
debit is |ell_D(G_lambda)| ||Psi||X. Both the full X and Yplus costs
are retained. Psi is an analytical correction, not a physical shape.

There is a genuine simplification of the remaining-target estimate:

  |q_B m_lambda|<=|z|,
  |ell_D(G_lambda)|<=gamma e(1+2C_T||z/e||L2).

Thus this scalar upper bound does not grow as lambda tends to zero.
This conclusion concerns the optical debit; higher derivatives of the
real ordinary profile still require their own payment.

The complete source gives the explicit trace coefficient Z_bar in S16:
all complex aperture masses and spreads, all three coefficients, the
original-plane load, full Gram, six roots, background and executed
outer path remain. The old source and path inequalities give

  e<=E_H=(1+eta/16)s²ell<=17e_*/128.

For the declared 1/32 allowance the sufficient existing-constant tests are

  raw: gamma E_H(32C_X+2C_T)<=q_lo;
  G_lambda: gamma E_H[32C_X(1+2C_T Z_bar)+2C_T]<=q_lo.

The actual exact costs could pass even if these upper tests fail. At
present neither the sharp costs nor these sufficient inequalities have
been certified below the allowance on the frozen instance.

The old definitions were inspected, not treated as unspecified large
constants. In particular C_*=max(1,C_obs H_*), where H_* is the full
weak-field second derivative along the old f. C_X additionally contains
the complete material-wall-to-observer Poisson map. Equating it to
C_obs, or invoking the old factor 64 without a comparison, leaves out
that map and the source-to-current-wall trace factors. S23/P19 display
the exact extra comparison for every old reserve component.

The counterpressure is carefully scoped: the printed scalar reserve
formulas plus finiteness allow unbounded additional kernel majorants,
and hence do not algebraically imply the new test. This is not a physical
CB construction, an actual lower bound on projection cost, or evidence
against all permitted controls. A universal relation between these
specific physical operators could still improve the estimate.

The next useful work on THIS route is an actual bound for J_X and the
scalar in S8/S9, or a justified comparison between the outer complete
kernel/source constants and one of the old reserves in S18-S20. Requiring
a smaller new n,h,delta,profile or amplitude would be a new initial
qualification and does not settle the frozen comparison. Sub70's new
initial qualification and budgetR4's full constrained inverse remain
distinct tasks.

No signed Gamma_delta calculation, FF self-positivity shortcut, physical
update, retuning, new H, nonlinear joint-budget claim, renewal, exact CB
pair, fact_submit, new actor, Goal call or automatic successor occurred.
The bounded assignment is returned as one complete author object.

<!-- END RESULT.md -->

<!-- BEGIN COST_LEDGER.md -->

# Source, forward cost and remaining constant comparison

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

| Quantity | Actual definition / input | Status |
|---|---|---|
| k,d,p | Preassigned experiment, coefficient one | Unchanged |
| D*,B_a,n,h,delta,f,rows,routes,six roots | Literal ac6 first output | Frozen; no reselection |
| X,Yplus | Complete annulus H² plus full complex FF4 H² | Unchanged |
| K_B,load_p,C_obs,c_A1,c_A2 | Full weak inverse, original load, coefficient derivatives and sphere observer in ac6 P5 | Existing forward constants |
| H_*,M,Lresp,C_*,v_-,e_* | Exactly S18 | Neither enlarged nor retrospectively tightened |
| C_X,C_Y,C_T | Complete current Poisson-column square integrals, S3 | Finite forward kernel prices; comparison with old reserve unpaid |
| C_V | Actual absolute single-layer row integral | Geometry only; bounded explicitly in P2 |
| q_geo | 72sqrt(2)/(125pi) | Proved from old torus, physical area and bi-Lipschitz constants |
| q_lo | Max of the layer and known-profile lower bounds | Lower bound for actual global L² q; permits all q zeros |
| sigma_D | ||i q_B+2gamma T_B*r||L2 | Actual; bounds in S5, without b!=0 |
| J_X,J_Y | Exact complete outgoing image of lambda_D divided by sigma_D² | These are the actual projection prices |
| C_X/sigma_D,C_Y/sigma_D | Upper bounds on J_X,J_Y | Sufficient prices; may be loose |
| Pi | gamma||r||L2² | Exact positive raw optical defect |
| kappa_lambda | [Pi-2gamma Re<T_B(q_Bm_lambda),r>]/e | Complete signed cross term retained |
| a_lambda | ||q_Bm_lambda||L2/e<=||z/e||L2 | No lambda^-2 optical loss |
| nu_bg | Full complementary original-plane trace | TV<=C_bg h³, checked in native affc P6 |
| mu_h,j | Full complex normalized actual aperture traces, all j=1,2,3 | Every mass and zero-mass spread retained |
| Ghat_h,bhat_h,c_h | Full Gram, linked original load and same-root coefficient | Complete error identity S14 |
| Eplus | All three nonnegative terms in S15 | Same old h; no fresh threshold |
| N_K | ||E_Cg-H_n c_n||C0(K) | Explicit complete finite-source norm |
| L_K | Source-to-current-wall kernel and model-column ratios | Positive source clearance and all chart factors kept |
| Z_bar | S16, optionally refined by P17 | Paid finite relative trace bound; not assumed small |
| L_R | S17 from complete first path | Larger-domain residual bound on actual endpoint |
| E_H | (1+eta/16)s²ell | Paid old residual cap; stronger versions S19-S20 |
| epsilon_opt | 1/32 | Declared optical allowance, compatible with R3's split |
| Tests S21-S23/P19 | All use the same fixed body and constants | Useful pass/fail not established |

The projection adds no physical displacement. Its error is counted in X
and Yplus. A later approximation of the compatible target has to include
this error and the target norms displayed after S17. This ledger does
not price a new ordinary/phase profile, carrier, compensator, regraph,
mixed Hessian term or renewed complete inverse. Those obligations belong
to the separate full nonlinear budget task and remain open here.

The prior full inner inverse K_D*, all hidden walls and channels, and
all full sphere modes remain part of the physical problem. Its absence
from the outer projection constants results from using E_B only; it
does not remove K_D* from any future physical inner motion.

The actual prefix a and its complete already paid cost are unchanged.
Neither source mass nor an error upper bound is used as a positive
contribution. The source identity is written before its norm enclosure.

<!-- END COST_LEDGER.md -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Exact reading and native-input scope

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Retrieval, reading, internal proof and native acceptance are distinct.

TASK.md was read first. PROBLEM.md, the complete current
PARALLEL24_COMMON.md and 44-line INTERFACE.md were read. The first100
lines of current GUIDANCE.md and first65 lines of OPERATOR.md were read.
The pinned PHAROS_LONG_TERM_TASK.md was read in overlapping spans;
SOURCE_INDEX.md's relevant first65 lines and the entire READING_LEDGER
were read. No new reading of all historical guidance is claimed.

The assignment's no-fact_submit, no-Goal, no-actors, no-private-memory
and no-automatic-successor rules govern this bounded return. They
supersede the generic worker suggestion to submit or start free work.
No worker-private local_memory file was accessed, including this worker's.
Reasoning for this round is preserved in the public S/P object.

The COMPLETE previous natural report
worker_report/closureadjoint/20261023T132334Z.md was read, as were own
R6 S, complete P, RESULT, source/cost/parameter ledgers. Its signed-source
route remains unresolved; this packet does not repeat that calculation.
Previous payloads are preserved. Their checksums are checked separately.

GM search preceded the proof, including verification-kind recall.
The search returned no accepted evaluated optical reserve for this
frozen pair. Fact searches also preceded the new claim; their returned
nearby accepted objects did not settle the required comparison.
Unrelated verification hits are not verdicts on this packet.

## Native facts

Fresh complete statements/proofs were retrieved through fact_get and
saved under native/. Historical AUTHOR framing inside a fact's source
is preserved; fact-graph membership supplies its accepted identity.

| fact_id | Personally read carrying scope this round | Use |
|---|---|---|
| ac6edaca56e3ddfa | Complete statement; proof P5.1-P5.4, P6.1, P7 and P8.1-P8.2 | Literal frozen first output; complete outer constants/path; original source, all six roots and finite positive-h choice order |
| 9c6765dbbdd8695f | Complete statement recalled from fresh native retrieval; rank proof §§0-2, full inverse and physical-area kernel formulas | Complete outgoing solver and separated smooth Poisson/FF4 maps; actual shape derivative. Generic transversality conclusion is not invoked |
| edce6d1507222d53 | Statement parts1-2, source/Green/optical formulas | Exact unit-plane single layer, full FF4 Green pairing and optical law |
| affc6ad13adab66d | Fresh full statement/proof retrieved; P2 quotient neighborhood and feedback passages, P6.3-P6.7 and P7.1-P7.2 | Complete normalized aperture measures, complementary L¹ bound, full linked load/Gram and passive model coefficient |

The background L¹ mechanism was additionally cross-checked in our
previously saved be009 proof §5. Its native affc carrying formula is
the direct predecessor used here. No fresh full reading of be009 is
claimed. All new Schur-kernel, geometric, projection, contraction and
comparison arguments are inside this one author proof.

## Author leads and nontransfer

AUTHOR504320fe8fcbfb0e (closurebudget R3) was retrieved by gm_get;
its complete evidence was saved exactly in leads/budgetR3_whole.md.
Personally read: whole statement and P1/P2 opening scopes; complete P6
optical argument and P7 actual source argument; result/ledger passages
identifying the frozen unpaid tests. Its lengthy quantitative Runge and
nonlinear-price proofs are not claimed freshly read in full and are not
used as premises. The needed optical/source reasoning is rebuilt here
from the four native facts. The lambda-free product bound and explicit
geometric q lower bound are new internal steps of this packet.

Own R4 remains an author strong-range/profile-price lead. No strong
range theorem, new outer continuation, scalar b nonvanishing, or
nonlinear budget result is imported. Sub70's distinct new initial
qualification and budgetR4's constrained inverse are not replaced.

## Norm, source and radiation safeguards

Every outer Poisson integral uses actual physical area. Its L² adjoint
is taken with ordinary sphere area. FF4 and gamma=k/(16pi²) are used
in all optical formulas. The Schur load/Gram still use ORDINARY far
fields with their 4pi conversion explicitly in S12.

All three positive-h coefficients, every Gram entry, the same original
load, six root equations, complete complementary field and aperture
spreads are retained. Only fixed-source spatial kernel differences are
estimated; no C0 source transfer is differentiated in a shape parameter.
The new outer total field is never continued through its material.

No new external mathematical result is invoked. Consequently there are
no new external_refs or literature-search dependencies. The layer norm
bound, torus chord estimate, projection identities and regularization
contraction are proved in full. Mathematical computation was unnecessary;
file hashing/readback are documentary integrity checks.

Skills used: query-memory, obtain-immediate-conclusions, direct-proving,
construct-counterexamples, read at their declared SKILL.md paths. Their
new inferences stay inside this whole proof_attempt. The specific
no-submit assignment controls the default verification workflow.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Author audit, not independent verification

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

- Physical state: exactly old ac6 first output. No parameter, source,
  incident coefficient, norm, field or geometry was replaced.
- Pullback: P1 derives the sign from the complete native source pairing;
  lambda_D=iq_B+2gamma T_B*r uses the actual outer q_B.
- Lower bound: V_Bq_B=p is a trace identity. No layer inverse appears.
  The absolute kernel is integrable on the two-dimensional wall; P2
  proves the L² estimate and every factor in q_geo explicitly.
- Nonvanishing: Pi>0 proves sigma_D>0 even if its useful lower bound
  fails. Nonvanishing is not mistaken for a paid positive reserve.
- Projection: lambda_D/sigma_D² normalizes the real optical functional.
  It is not a physical velocity or an X-orthogonal projection.
- Exact costs: J_X/J_Y are retained before kernel upper bounds. A
  failed sufficient inequality is not a lower bound on actual cost.
- Remaining target: kappa_lambda includes the full signed ordinary
  cross term. The pointwise contraction bounds q_Bm_lambda, not all
  derivatives of m_lambda; zeros of q_B create no division.
- Source: P4 retains complete complex masses/spreads, Gram/load, all
  three coefficients and background. Its complementary TV bound was
  checked in native affc. Optional quadrature bounds do not change n.
- Path: R0-aV0+N_a and the actual q/normal/area transport are retained.
  No old parity or signed Gamma estimate is reused at the new wall.
- Constants: the old C_* and e_* definitions are reproduced exactly.
  C_X is not identified with the sphere-observation C_obs. The printed
  inequality S21 is not asserted a consequence of mere finiteness.
- Counterpressure: the scalar assignment only diagnoses missing
  algebraic control of a majorant. It is not a physical counterexample,
  optimal cost bound or obstruction to the whole control class.
- Scope: no Runge-price theorem or nonlinear profile-budget intersection
  is claimed. No renewal, exact pair or new H follows from this packet.
- Operations: no native gate, Goal operation, new actor, external
  message/publication, mathematical computation or private-memory read.
  The required complete natural report and exact GM readback are supplied
  before this bounded return; previous packets stay unchanged.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureadjoint",
  "assignment": "R7",
  "status": "AUTHOR_UNVERIFIED",
  "outcome": "explicit q lower bound and tau-zero projection; useful frozen debit not certified",
  "frozen_fact": "ac6edaca56e3ddfa",
  "frozen": {
    "physical_data": "preassigned k,d; coefficient-one exp(ikd.x)",
    "pair": "D*, actual B_a after the first native H path",
    "source": "same delta, finite even n, positive h, all rows/routes/strengths, A_n and six roots",
    "profile": "same f and all fixed Cj norms",
    "executed_parameter": "a=(1/4) Re<V0,R0>_X/v0^2",
    "new_physical_parameter_choices": false
  },
  "observer": {
    "X": "full H2 annulus 50/k<|x|<52/k plus full complex FF4 H2(S2)",
    "Yplus": "full H2 annulus 46/k<|x|<54/k plus the same full FF4 term",
    "wall_measure": "actual induced area",
    "inner_product": "conjugate-linear in first entry"
  },
  "dependency_order": [
    "Read old frozen native state and source/path definitions",
    "Form actual outer complete Poisson maps and lambda_D from complete Green identity",
    "Prove V_B q_B=p and geometric q_geo from existing torus distortion",
    "Define one analytical optical projection and exact image norms J_X,J_Y",
    "Retain exact kappa_lambda; use |q_Bm_lambda|<=|z|",
    "Rebuild full source trace bound Z_bar and path bound L_R",
    "Compare exact or majorized debit to 1/32 with the unchanged e_* and source caps"
  ],
  "constants": {
    "q_geo": "72 sqrt(2)/(125 pi)",
    "q_lo": "max(sqrt(area)/C_V, ||V_a||X/(C_X||v_a||C0))",
    "sigma_lower": "max(q_lo-2gamma C_T e zeta, Pi/||z||L2)",
    "C_X_C_Y_C_T": "square integrals of complete actual physical-area Poisson columns; S3",
    "J_X": "||Obs_X E_B(lambda_D)||X/||lambda_D||L2^2, exact",
    "C_star": "max(1,C_obs (2K_B^3B1^2+K_B^2B2)||load_p||), OLD",
    "E_H": "(1+eta/16)s^2 ell <=17e_*/128",
    "Z_bar": "full source S16; optional order-sharp P17",
    "L_R": "actual first-path S17"
  },
  "tolerance": {
    "optical": "1/32",
    "raw_exact": "(Pi/e)J_X",
    "remaining_exact": "|kappa_lambda|J_X",
    "raw_sufficient": "gamma E_H(32C_X+2C_T)<=q_lo",
    "remaining_sufficient": "gamma E_H[32C_X(1+2C_T Z_bar)+2C_T]<=q_lo",
    "certified_on_actual_state": false
  },
  "source": {
    "all_coefficients": 3,
    "Gram": "full Ghat_h; every cross term retained",
    "load": "linked original-plane bhat_h",
    "roots": "same complete six equations",
    "background": "entire trace nu_bg with native L1 bound",
    "apertures": "actual complex masses and entire zero-mass spreads",
    "source_derivative_transfer": "none; only fixed-surface spatial kernels"
  },
  "unresolved": [
    "useful raw or G_lambda projection debit at the literal frozen state",
    "physical profile prices and full nonlinear/cumulative intersection",
    "actual invariant renewal and exact original CB endpoint"
  ],
  "fact_submit_calls": 0,
  "mathematical_computations": 0,
  "new_actors": 0,
  "goal_calls": 0,
  "private_memory_access": false,
  "physical_update": false,
  "automatic_successor": false,
  "external_refs": []
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED",
  "mathematical_state_changed": false,
  "physical_state_changed": false,
  "new_facts": [],
  "new_author_progress": [
    "Explicit global q_B lower bound from the actual boundary single layer and old torus geometry",
    "Complete current lambda_D lower bounds and exact tau-zero projection image cost",
    "Regularization-independent optical majorant for the remaining target",
    "Complete old-source/path trace factor and precise unchanged-reserve comparison"
  ],
  "first_unproved_arrow": "actual useful optical cost <=1/32 at the frozen ac6 first output",
  "route_worth_continuing": "uncertain",
  "scope": "bounded author result only; no automatic successor"
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  AC["FACT ac6: old state, path, forward constants"] --> GEO
  AC --> SRC
  AF["FACT affc: full source and background"] --> SRC
  NI["FACT 9c: complete solver and kernels"] --> PULL
  ED["FACT edce: source, Green and optical identities"] --> PULL
  ED --> GEO
  GEO["AUTHOR P2: explicit geometric q lower bound"] --> PRICE
  PULL["AUTHOR P1/P3: lambda_D and exact projection"] --> PRICE
  SRC["AUTHOR P4/P5: full source Z_bar and actual path"] --> PRICE
  PRICE["AUTHOR exact debit and lambda-free upper bound"] --> TEST
  AC --> TEST
  TEST["OPEN S21-S23: old frozen numerical comparison"] --> OPEN
  OPEN["No nonlinear joint budget, renewal or exact CB conclusion"]

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN NATIVE_BINDINGS.json -->

{
  "execution_backend": "PHAROS",
  "status": "RETRIEVAL_BINDING_NOT_NEW_VERIFICATION",
  "facts": [
    "ac6edaca56e3ddfa",
    "affc6ad13adab66d",
    "9c6765dbbdd8695f",
    "edce6d1507222d53"
  ],
  "retrieval": "Fresh fact_get(with_proof=true), exact statement/proof text with one terminal LF",
  "previous_snapshots": "All six ac6/9c/edce statement/proof snapshots match R6 byte-for-byte by cmp",
  "author_lead": "gm_get 504320fe8fcbfb0e, exact evidence saved with terminal-LF normalization",
  "files": [
    {
      "path": "optical_projection_round7/native/9c6765dbbdd8695f.proof.md",
      "sha256": "10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07"
    },
    {
      "path": "optical_projection_round7/native/9c6765dbbdd8695f.statement.md",
      "sha256": "43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b"
    },
    {
      "path": "optical_projection_round7/native/ac6edaca56e3ddfa.proof.md",
      "sha256": "f4d203cfc60e6cce8a2c637875392faa07657be2713b01872aa4b5f0a6990661"
    },
    {
      "path": "optical_projection_round7/native/ac6edaca56e3ddfa.statement.md",
      "sha256": "438f95713f5aef3b506224ec2aadbefb3c0f2f68fc07de19680e878868c66576"
    },
    {
      "path": "optical_projection_round7/native/affc6ad13adab66d.proof.md",
      "sha256": "5cfbe9d4f87c64858e016b09c99b540006d3c8953419b2c55b4f63e7f4390787"
    },
    {
      "path": "optical_projection_round7/native/affc6ad13adab66d.statement.md",
      "sha256": "72ade9f5a102004c020783abd9b8339eb3dc6f8ea66f00271022fa1389a09305"
    },
    {
      "path": "optical_projection_round7/native/edce6d1507222d53.proof.md",
      "sha256": "83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387"
    },
    {
      "path": "optical_projection_round7/native/edce6d1507222d53.statement.md",
      "sha256": "5cd392a9313ab6815e2f6c2d8082c87d92a1161dd86f15cd148797ab2009618b"
    },
    {
      "path": "optical_projection_round7/leads/budgetR3_whole.md",
      "sha256": "9494b4d019e4cc89a6b4613de1fb9e24a85fb4be7f321fe7d9f4657397977ce1"
    }
  ]
}

<!-- END NATIVE_BINDINGS.json -->
