# Proof, complete source tests and the exact missing phase estimate

execution_backend: PHAROS. New deductions are AUTHOR_UNVERIFIED.
The native inputs used as facts are ac6edaca56e3ddfa,
affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f,
edce6d1507222d53 and a29d2dae13ff679c, at the scopes recorded below.
AUTHOR05ec09b6977e8553 and the geometric debit advice are not
predecessors. The analytic interface (Gev) is explicitly supplied;
its real-source consumer is reproved here. The geometric deduction
and every new source/phase deduction are proved inside this object.

## P1. Exact original source, with no change of finite design

All quantities in S(4)-(5) are the literal finite source of the accepted
ac6 seed. Native affc §2 gives the raw shifted grid, deletion, real row
perturbations and complex feedback. Its §6 and native be009 §8 give
the normalized complete physical lifts, actual root system, background
and aperture mass/spread bounds. No limiting value of h is used below.

Let gamma_n=sum_p a_p delta_y_p. Multiplying the real rows by c0 gives
H_n c0=E_C[sum_surv w_p g_p delta_y_p+eps_n]. Since c_n=rho c0,

  g dS_Gamma-gamma_n =g theta_n-rho eps_n.                 (P1)

The exact coefficient equations at this root are
(A_n-ik G_n)c_n=b_n and (A_n-ik Ghat)c_h=bhat. Subtracting them
gives S(5)'s delta c. Thus all cross-Gram entries, original-plane
load changes, and all three entries of c_h are present. On the whole
exterior of C, the complete Poisson representation gives

  U_D-U_n=E_C eta_h,
  eta_h=nu_bg+sum_j c_h,j mu_h,j-sum_j c_n,j mu_n,j.        (P2)

This is an equality of finite complex measures, not just an estimate.
Because W0=U_C+E_C g and W0=U_B0 in the original exterior,

  R0=K_C(g theta_n)-rho K_C eps_n-K_C eta_h.              (P3)

No total field is incorrectly treated as outgoing: every difference
in (P2)-(P3) is outgoing and the two unit incident planes cancel.

By the definition Hgap=g Obs P_C+delta k0, the first term of (P3)
equals K0 nu0+integral Hgap dtheta_n. The actual derivative of the
outer path is R'_u=-V_u, supplied by native ac6 and the full-domain
shape mechanism of native9c. Hence

  R=K0 nu0+D_gap+D_row+D_phys-integral_0^a V_u du.

Insert nu0=mu0+nu_grid, add and subtract Ka mu0, Ka nu_grid and aV_a.
Since Ka nu=Kplus(Psi_a)#nu, this proves S(7) with its signs.
In particular the three geometric terms have not been merged under
one unjustified quadratic error: D_gridtr is separate from D_geom.

Here is an additional exact expansion that locates every real grid term.
Let E_grid=sum_all_raw w_p delta_y_p-dS_Gamma. Then

 theta_n=(1-rho)dS_Gamma+rho w_del delta_y_del-rho E_grid,
 nu_grid=delta(rho-1)(pi0)#dS_Gamma
       -rho delta s²J_delta(u_del)delta_Y0(u_del)
       +rho delta(pi0)#E_grid
       +s²delta J_delta(u_bar)delta_Y0(u_bar)
       +s²delta r_delta dS0.                             (P4)

All coefficients in (P4) are real. The atomic middle pair splits into
nu_sh of S(8) plus (1-rho)delta s²J_delta(u_bar)delta_Y0(u_bar).
The continuous terms include the actual housing-to-old-wall area change;
(pi0)#dS_Gamma has density J_delta/J0 on Sigma0, not density one.
The full raw quadrature term, real passive drift and these area terms
therefore belong to the real-measure source class on the CURRENT wall
after the displayed pushforward. The finite row perturbations and
feedback are still in eps_n. They have not been relabeled real just
because each original three-vector row was real.

The leading comparison mu0 only uses ac6's fixed L_delta. No Taylor
expansion of rho, no replacement of the deleted node, and no changed
area measure is needed for (P4). In particular rho-1 is retained
exactly, even though the native expansion has leading -s²r_delta.
The raw-grid TV can be much larger than its observed quadrature error;
the upper certificate in S(3) is not asserted affordable from its mass.

## P2. Conditional fixed-source power and its genuinely shifted part

This section is the complete implication from the explicitly supplied
interface (Gev). It is not a proof that an arbitrary smooth later wall
has such an interface. The public phaseR5 P2-P4 were read to identify
its proposed all-order input: actual analytic B+, complete exterior
inverse, nonzero local entrance norm, physical area, and every indexed
Green/FF4 load. That analytic PDE input is not silently promoted here.

Write sigma=1/gamma. Let K(u)=q_B(Y_a(u)) Obs P_B,Y_a(u). Suppose the
declared (Gev) bound is ||partial^alpha K||Yplus<=C_K0 B_K^m(m!)^gamma
for m=|alpha|. For a real finite measure mu on Sigma, push it to mu_bar
on T² and set m=||mu||TV. Define

 R_N(u)=(2pi)^-2 sum_|ell|infinity<=N muhat(ell) exp(i ell·u),
 muhat(ell)=integral exp(-i ell·u)dmu_bar(u),
 f_N(Y_a(u))=R_N(u)/J_a(u).                              (P5)

Reality gives muhat(-ell)=conjugate(muhat(ell)), so f_N is real.
Physical area gives exactly E_B(q_B f_N)=integral K(u)R_N(u)du.
No q division occurs. One integration-by-parts optimization gives

 ||Khat(ell)||Yplus<=2C_K0 exp(-c_s |ell|infinity^sigma),
 c_s=log(2)/[2(2B_K)^sigma].                            (P6)

Indeed use j=floor((|ell|infinity/(2B_K))^sigma) in the maximizing
coordinate. For this quantity at least two, j is at least half the
quantity and (B_K/|ell|)^j(j!)^gamma<=2^-j; enlarge the amplitude
for the remaining finite range. There are 8r frequencies with maximum
norm r. The Fourier series converges absolutely in Yplus, so termwise
integration against mu is valid. Thus the truncation error is
<=C_s m exp(-a_s N^sigma) for a_s=c_s/2, where C_s is the finite
sum/integral obtained from sum_(r>N) r exp(-c_s r^sigma).

Choose the fixed collar F(u,r)=Y_a(u)+r nu_B(u), a fixed real
Gevrey-gamma bump rho_col(r) equal to one near zero, and the fixed
geometric chart partition specified by (Gev). Extend

 F_N(F(u,r))=rho_col(r)R_N(u)nu_B(u)/J_a(u),

by zero. If dx=J_a(u)W(u,r)du dr and J_a>=j_*>0, then

 ||F_N||L²<=C_F m N,
 C_F=3/(2pi) sqrt(sup W/j_*) ||rho_col||L².              (P7)

This follows from Parseval and |muhat|<=m; no point measure is assigned
an L² boundary norm. In finite ambient charts write
F_N=(2pi)^-2 sum_ell muhat(ell) sum_j b_j(x)exp(i ell·u_j(x)).
The amplitudes b_j, local inverse coordinates and their bounds are
the fixed (Gev) inputs. Choose kappa>=2sqrt(2)max||D_xu_j|| and kappa>=1.
For |xi|>=kappa N, the phase
phi=x·xi/|xi|-(ell/|xi|)·u_j(x) has |grad phi|>=1/2.
Products and reciprocal differentiation give a fixed Gevrey bound
for V=grad phi/|grad phi|². If D_ibp is enlarged to dominate the
finite product constants for div(V·), induction on j gives

 ||[div(V·)]^j b_l||infinity<=C_l D_ibp^j(j!)^gamma.

To see that this induction is uniform, differentiate the product,
sum binomial coefficients, and divide by (j!)^gamma. The factorial
ratio binom(j,r)(r!)^gamma((j-r)!)^gamma/(j!)^gamma is at most one.
Choose the derivative growth constant at least twice that of V and
the amplitudes; the resulting geometric series is then bounded.
The finite chart/support constants and their volumes are retained.
Repeated integration by parts has no boundary term since b_l is
compactly supported inside its chart. The same integer optimization
as (P6) yields

 |Fhat_N(xi)|<=C_T m N² exp(-c_e |xi|^sigma), |xi|>=kappa N.

Radial integration and absorption of N² by a smaller exponential give
||1_|D|<=kappa N F_N-F_N||infinity<=C_e m exp(-a_e N^sigma).
For example take c_e=log(2)/[2(2D_ibp)^sigma] and
a_e=c_e kappa^sigma/4; finite radial Gamma integrals specify C_e.
No width is changed with N or t.

Put V_N=1_|D|<=kappa N F_N and
u_N=(0,-exp(tau_B<D>^sigma)V_N). Bandlimiting makes this an actual
real L² input. Since chi_B=1 on Sigma, its image under A is the
ordinary real response to V_N·nu_B, with the correct outer minus sign.
The separated complete observation kernel pays the uniform trace
error. We obtain

 ||Kplus mu-Au_N||Yplus<=C_app m exp(-a_app N^sigma),
 ||u_N||H<=C_pre m N exp(b_pre N^sigma),                 (P8)

with a_app=min(a_s,a_e), b_pre=tau_B kappa^sigma,
C_pre=exp(tau_B)C_F and C_app=C_s+area(Sigma)C_K0 C_e.
Every constant belongs to the fixed (Gev) interface or an explicitly
displayed finite operation on it. Ambient bandlimiting and
Cauchy-Schwarz give ||chi_B V_N||C^j<=C_j m N^(j+5/2), retaining all
fixed cutoff derivatives. This proves the claimed actual tangent costs.

The full spectral calculus for (2) gives
||P_t A||H->X<=M sqrt(t). Applying it to (P8) proves S(3).
For L=log(1/t), choose N=ceil(x^gamma),
x=[L/2-gamma log L]/(a_app+b_pre), for sufficiently large L.
Then x<=N^sigma<=x+1. Both errors in (P8) are bounded by a fixed
multiple of t^alpha L^p with alpha,p in S. The rest of (0,1] is
covered by increasing the fixed constant. At t=0 let N tend to infinity.

For the shifted term set F(u)=J_delta(u)K(u). Because each K(u) is the
response to a real unit point measure, ||P_tF||infinity<=Jmax Omega(t).
The fixed second derivative bound B2src is finite from the complete
kernel and current geometry; it does not require the all-order input.
For 0<r<=1, the Banach-valued Taylor formula along the coordinate
direction (1,1) gives

 ||D_e P_tF(u)||X <=2Jmax Omega(t)/r+B2src r/2.           (P9)

Periodic coordinates allow the segment at every u. The exact endpoint
difference F(u_bar)-F(u_del) is
(s/2)integral_0^1 D_eF(u_bar-ts(1,1)/2)dt. Multiply by rho delta s²
to prove S(9). Taking r proportional to sqrt(Omega(t)) proves the
stated half-power bound. All of the shifted complex Hgap contribution
remains in D_gap; the calculation has not claimed that g P_C itself
is a current real q_B column.

## P3. Original passivity, the positive atomic phase and weak cancellation

For any outgoing V=E_C xi, native edce's complete Green identity and
be009's bilinear original-plane reciprocity give, in FF4,

 integral xi conjugate(q_C)
      =F_V(d)-2i gamma0 <F_C,F_V>,
 F_V(-d)=integral xi q_C.                               (P10)

For measures these identities are obtained by mollifying each trace
with respect to physical area and passing through the smooth separated
far-field kernels. Products of singular wall traces are never formed.
F_C denotes the FF4 of U_C-p. The first identity has the material
normal sign: fluid inner normal is -nu_C. The plane part of the large
sphere flux is -F_V(d), and the outgoing/incoming part is
2i gamma0<F_C,F_V>. This also verifies all constants in (P10).

Take V0n=H_n c0 and V=rho V0n. Because each mu_n,j is REAL,
the second identity yields integral conjugate(gamma_0n)q_C=c0* b_n,
where gamma_0n=sum_j c0,j mu_n,j. Consequently

 Im integral gamma_n conjugate(q_C)=-rho Im(c0* b_n)
            =k rho²||H_n^infinity c0||L²²
            =gamma0 ||F_V||L²².                        (P11)

The positive native Gram and rho>0 make the last number strictly
positive. This proves S(11). It uses the complete finite source, not
an arbitrary assigned complex coefficient, and all load/Gram entries
remain the native ones.

At fixed positive h the native aperture traces have finite L¹ densities
on Gamma. The background has an L¹ density as well. From (P2), the
singular atomic part of eta_h is therefore exactly

                 -sum_p a_p delta_y_p.                 (P12)

Let lambda be any real finite measure and zeta_ac any absolutely
continuous complex finite measure. At each distinct source point the
atom of eta_h-q_C lambda-zeta_ac is -a_p-q_C(y_p)lambda({y_p}).
Its imaginary product with conjugate(q_C(y_p)) is
-Im(a_p conjugate(q_C(y_p))), since lambda({y_p}) is real.
The total variation dominates the sum of the atom magnitudes. Thus

 Q_C ||eta_h-q_C lambda-zeta_ac||TV
 >=sum_p |Im(a_p conjugate(q_C(y_p)))|
 >=|sum_p Im(a_p conjugate(q_C(y_p)))|
 =gamma0||F_V||L²²>0.                                  (P13)

There is no division by q_C at its zeros. Q_C>0 follows already from
(P11). This proves S(12), including all optical subtractions whose
housing trace is integrable. E_D(iq_D) is smooth up to its actual
boundary at this fixed h and on the exterior portion of Gamma, so its
housing trace is such a density. This is an analytic subtraction
device, not a physical complex normal displacement.

The apparent tension with the native small physical error is resolved
by the actual spreads. Write on aperture p
mu_h,j=m_pj delta_y_p+sigma_pj, sigma_pj(Gamma)=0.
Then sigma_pj has atom -m_pj delta_y_p. In the full expression (P2),
the coefficient of delta_y_p obtained from mass differences and these
spreads is

 (sum_j c_h,j m_pj-a_p)-sum_j c_h,j m_pj=-a_p.

Deleting the spreads would change the exact source and destroy this
calculation. Conversely a smooth separated kernel tests the mass plus
spread jointly; the atoms are canceled to first order by the nearby
aperture density. This is why (P13) is not an observed lower bound.

Here is the full weak price, useful for every spectral dual. For a
smooth complex function L on Gamma define
L_n,j=sum_p r_pj L(y_p), delta L_j=integral L d(mu_h,j-mu_n,j),
L_bg=integral L dnu_bg. Equation (P2) gives exactly

 I(L)=L_bg+delta L^T c_n+(L_n+delta L)^T delta c.          (P14)

The transposes here are bilinear, not Hermitian. In the fixed physical
source charts put a0(L)=sup|L|, a1(L)=sup|D_source L|. For the native
positive-h constants e_mass,d_ap,M_TV,C_bg,C_c,e_c, set

 eps(L)=sqrt(3)[a0(L)e_mass+a1(L)d_ap M_TV],
 E(L)=C_bg a0(L)h³+eps(L)C_c+(|L_n|2+eps(L))e_c.         (P15)

C_c>=|c_n|, and e_c=2[Delta_b+k Delta_G C_c]/(k g_K), where
G_n>=g_K I, Delta_G>=||Ghat-G_n||, Delta_G<=g_K/2 and
Delta_b>=|bhat-b_n|. All constants concern the same complete source.
Subtract L(y_p) inside each aperture, use its physical distance
d_ap and native TV bound, then sum the mass errors. This proves
|delta L|2<=eps(L); the background term is bounded by its displayed
h³ term. Cauchy-Schwarz in (P14) proves |I(L)|<=E(L).
No extra beneficial factor t_h is present after normalized Schur inversion.

The actual C field has Im F_C(d)=gamma0||F_C||². Taking imaginary
parts in (P10) and using (P11), the finite comparison field
F_n=F_C+F_V obeys EXACTLY

                Im F_n(d)=gamma0||F_n||².               (P16)

The mixed term 2gamma0 Re<F_C,F_V> cancels by (P10), not by being
discarded. The actual D satisfies the same full lossless optical
identity. Since F_D=F_n+F_r with r=K_C eta_h, subtraction gives

 Im F_r(d)-2gamma0 Re<F_n,F_r>=gamma0||F_r||².

This is S(13), with its exact l_n and sign. For every L and REAL alpha,

 Re I(L)=Re I(L-alpha l_n)+alpha gamma0||F_r||²,
 |Re I(L)|<=E(L-alpha l_n)+|alpha|gamma0||F_r||².          (P17)

The native Yplus bound on r may be used only on the last quadratic
term. The remaining source seminorm E(L-alpha l_n) stays linear in
the complete physical errors and is not replaced by zero.

For a directly reviewable full-source spectral test, let v=P_t v,
||v||X=1, L_v(y)=<v,Obs P_C,y> and h_v(y)=<v,Hgap(y)>.
Define the signed scalar

 D_v=Re integral h_v dtheta_n-rho Re integral L_v deps_n
                                    +(v,D_gridtr+D_geom)_R.

Then S(7) and (P17) give the EXACT identity

 (v,Delta)_R=(v,Kplus(Psi_a)#nu_grid)_R+D_v
                -Re I(L_v-alpha l_n)-alpha gamma0||F_r||². (P18)

Under (Gev) it follows, for example, that

 ||P_t Delta||X<=||nu_grid||TV Omega(t)
   +sup_(v=P_tv,||v||=1) inf_(alpha real)
       [|D_v-alpha gamma0||F_r||²|+E(L_v-alpha l_n)].     (P19)

If the spectral range is zero the whole left side is zero, and the
empty supremum is zero. P19 is an explicit actual-source test with the
original load, all mass/spread, background, coefficient and geometry
terms. Its right side has not been proved to vanish. A large value of
this sufficient upper certificate is not a physical lower obstruction.
Equations (18)-(19) in S give a second, more structural version that
isolates the missing balanced phase rather than discarding these terms.

## P4. Real source mass and complete executed-path geometry

Let e0=||R0||X and theta0=(R0,V0)_R/(e0 v0). Native ac6 gives
R0=s² Obs L_delta+epsilon0 with
||epsilon0||Yplus<=s²ell eta_angle/16. Therefore

 e0>=(1-eta_angle/16)s²ell,
 m0:=||mu0||TV=s²delta[J_delta(u_bar)+|r_delta|area(Sigma0)]
                      <=M0 e0.                         (P20)

This uses the actual observed leading lower bound, not an inverse
inequality from source mass. The actual amplitude is
a=t0 theta0 e0/v0<=t0 e0/v0. Native first-path Taylor bounds imply
e_u>=e0-u v0-M_native u²>=kappa0 e0 for 0<=u<=a, with
kappa0=47/64. This value is the conservative bound derived from
the native reserve in ac6 §7; in particular it holds at u=a.

Put F_u=DPsi_u, j_u=det F_u and alpha_u=|F_u^-T nu0|. Because the
fixed collar cutoff is constant near the wall, F_u nu0=nu0. Exact
normal and area transport are

 nu_u(Psi_u y)=F_u^-T nu0/alpha_u,
 Psi_u*dS_u=j_u alpha_u dS0,
 v_u(Psi_u y)=f(y)/alpha_u,
 V_u=integral_Sigma0 k_u(y) f(y)j_u(y)dS0.               (P21)

Thus integral|v_u|dS_u<=A_f and pushforward preserves TV. Equations
(P20)-(P21) prove the mass bound S(10). All constants are frozen
forward quantities; no unknown residual divided into a constant.

For completeness the needed C_K is reconstructed from the native
complete weak inverse, rather than asserted from qualitative smoothness.
Pull the exterior back to B_(45/k) minus B0. Its form has coefficient
matrix j_u F_u^-1F_u^-T, mass j_u, and the unchanged full sphere DtN.
Let K_B bound the complete inverse on the native path and B1 bound its
first derivative, from the fixed C¹ extension of f. For a fixed load l,

 U_u^l=A_u^-1 l,
 dot U_u^l=-A_u^-1 dot A_u U_u^l,
 ||U_u^l||H1<=K_B||l||, ||dot U_u^l||H1<=K_B²B1||l||. (P22)

Native9c's nested zero-wall collar estimates, with their coefficient
norms through the required orders, give
H0=E0 K_B and H1=E1(K_B²B1+D4 H0) as H4 bounds per unit load,
where D4 is the finite Leibniz bound for
||dot L_u w||H²<=D4||w||H4. It includes the differentiated matrix
W^(3,infinity) norms, mass W^(2,infinity) norms and k². Native ac6's
fixed C6 envelope pays these constants. The strong derivative/remainder
statement in native9c justifies differentiating the actual solution.

Let T4 bound its scalar first normal trace in C0. Let
A0n=sup alpha_u and A1n=sup|dot alpha_u|, computed from F_u^-1 and
DH_f. Define T0=T4 A0n H0 and T1=T4(A1n H0+A0n H1).
For the original plane load L_p=||ell_p|| and all fixed observer
Green and plane-test loads put

 L_obs²=sum_|beta|<=2 integral_Aplus||partial_x^beta ell_x||²
                 +sum_j=0..2 integral_S²||nabla_omega^j ell_omega||².

The loads are the complete native Green/FF4 loads on the sphere45/k;
the observer gap is positive. The native Poisson formula gives bounds
Q0=T0L_p, Q1=T1L_p for q and its material derivative, and
P0=T0L_obs, P1=T1L_obs for the whole observed column and derivative.
Thus the product rule supplies

        C_K=Q1P0+Q0P1=2T0T1L_p L_obs.                  (P23)

This includes the actual q, physical normal, all source/observer
derivatives required by X/Yplus, full inverse and complete FF4. A
Dirac source is paired with the smooth observed column, never fed to
an H1 inverse. Formula (P21) also checks the physical area in V'_u.
The native full response constant gives ||V'_u||Yplus<=L_resp.

Finally integration by parts yields exactly

 D_geom=integral_0^a[-k'_u mu0+u V'_u]du,
 ||D_geom||Yplus<=C_K a m0+L_resp a²/2<=C_geom e².       (P24)

This proves S(10) at the stated first-path scope. The additional
D_gridtr remains signed and can be bounded by a C_K||nu_grid||TV
if desired; that upper bound is not asserted O(e²) with the displayed
macroscopic C_geom. A useful comparison C_geom e<epsilon is a new
test on the old instance, not a consequence of finiteness. No physical
parameter is selected again to make it true.

## P5. Exact optical debit of the ACTUAL discrepancy

Accepted a29d2dae13ff679c supplies, on this exact frozen pair and full X,
ell_D(R)=Pi and ell_D(E_D(iq_D))=m_D. Its complete Green/DtN identity
also gives ell_D(Kplus(f dS))=integral b f dS for real smooth f.
Mollification in physical area and smoothness of the full column extend
this to every real finite measure mu. Thus

 ell_D(Delta)=ell_D(R-Kplus mu)=Pi-integral b dmu=sigma_D. (P25)

This retains the cross term between the real source and the rest of R.
In particular Pi is gamma0 times the square of the SUM of every
source/path far field, not a sum of separate positive diagonal terms.
The definition of b contains that same complete F_R. Replacing it by
the leading deleted atom or a zero-gap column is not used.

Since ||F_R||L²<=e and
||T_B*F_R||infinity<=C_T||F_R||L², (P20)-(P21) give

 |sigma_D|<=gamma0 e²+2gamma0 Q_B C_T e||mu||TV
                                             <=C_sig e².

The bound ||R||Yplus<=L_*e is accepted a29 S11-S12. One explicit
expression retains all ac6 constants:

 L_*=[||Obs L_delta||Yplus/ell+eta_angle/16
    +t0(1+eta_angle/16)C_Vplus/v0]/
                         [kappa0(1-eta_angle/16)],       (P26)

where C_Vplus bounds ||V_u||Yplus on the native outer chart.
The complete finite-h source error, shifted s³ grid term and all
three coefficients are included by that native result. Also
||Kplus mu||Yplus<=K_*||mu||TV. Subtracting sigma_D W_D/m_D proves
S(15) and ell_D(Z)=0. W_D is outgoing on G_D and its analytical
observation has all the stated finite norms. No complex physical
actuator is introduced and its projected error in S(19) stays charged.

## P6. The fixed ordinary projector versus the balanced phase slot

We use the ACCEPTED all-dual assertion of a29 on its precise H4 space:
for every real continuous functional lambda on X and every outgoing
target Z homogeneous outside46/k with ell_D(Z)=0,

 |lambda(Z)|<=C_Q||Z||Yplus ||lambda||^(1-beta)
                                    ||K_aug*lambda||V*^beta. (P27)

All hypotheses apply to the Z just constructed: R, Kplus mu and W_D
are homogeneous and outgoing outside44/k, hence outside46/k, and
the entire larger observation norm is finite by (15). No continuation
of U_B into a housing or cavity is required. This is not an invocation
of the older weak range theorem.

To compare the ordinary part of this independently normed profile
space with the FIXED smoothing A, choose a physical collar of partial D
inside the existing chi_D=1 neighborhood. Extend each real f supported
in Q1 by

 F_f(y+r nu_D(y))=rho_D(r)f(y)nu_D(y),

with one fixed smooth cutoff, and use a finite chart partition. The
physical H4 norms and change-of-coordinate product rules yield a
bounded real linear extension
||F_f||H4(R³)<=C_ext||f||H4(partial D). C_ext contains the complete
fixed collar, inverse chart, physical area, normal and cutoff derivatives
through the required finite orders. It is independent of f and t.
This is a finite Sobolev construction; it asserts no Gevrey regularity
of the inner wall or of f.

For a real L>=1 put V_L=1_|D|<=L F_f. Fourier weighting gives
||V_L-F_f||H1<=L^-3 C_ext||f||H4. Let C_trace be the fixed physical
H1-to-L² wall trace constant and C_obs,2 the complete separated map
g->Obs E_D(q_Dg) from real L²(partial D) to Yplus. Its finite bound
comes from the full Yplus-valued Poisson kernel, including every
Cartesian and angular derivative. Put C_err=C_obs,2 C_trace C_ext.
Then

 ||O_D f-A(exp(tau_D<D>^(1/gamma))V_L,0)||Yplus
                                      <=C_err L^-3||f||H4,
 ||exp(tau_D<D>^(1/gamma))V_L||L²
                         <=C_ext exp(tau_D<L>^(1/gamma))||f||H4. (P28)

The inverse multiplier is applied only to a bandlimited function.
The input is real, and chi_D=1 on the complete wall, so (P28) is an
approximation by the original A, with its original M. This does not
invert a freely selected source density through a different actuator.

For v=P_t v of unit norm, (P28) and ||A*P_t||<=M sqrt(t) give
||O_D*v||V_f*<=omega_ord(t). The second part of the adjoint is exactly
J_D*v. With w_v=<v,Obs P_D,y>, conjugate-linearity in the first slot
gives

 (v,J_D r)_R=Re[(i/4)integral w_v r/conjugate(q_D)dS]
              =-(1/4)integral Im(w_v/conjugate(q_D)) r dS. (P29)

This proves S(18), including its sign and mean-zero domain. Ordinary
tests give integral Re(q_D w_v)f dS instead. Smallness of those real
tests contains no algebraic bound on the nonconstant imaginary
quantity in (P29). Native a29 uses the independent balanced phase
tests precisely at this point.

Because V=V_f plus V_r has its square-sum H4 norm,

 ||K_aug*v||V* <=[omega_ord(t)²+theta_ph(t)²]^(1/2).     (P30)

Apply (P27) to the Riesz functional defined by v and then take the
supremum over the unit sphere of Ran P_t. Its value on Z is
||P_tZ||X. This proves both lines of S(19), with the optical term
kept exactly. No use of ||P_tDelta||<=||Delta|| is substituted for
this argument.

For the logarithmic rate, choose
L=[log(1/t)/(4tau_D)]^gamma once this is at least one. Since
<L>^(1/gamma)<=1+L^(1/gamma), the second term in (17) is at most
M C_ext exp(tau_D)t^(1/4), while the first is a fixed multiple of
log(1/t)^(-3gamma). This proves its asserted rate without changing
any smoothing parameter or physical wall.

The phase map J_D has a continuous X-valued kernel on its compact
supported annulus, since q_D is bounded away from zero there. The
map from L² on that annulus to X is therefore Hilbert-Schmidt and
compact (approximate its kernel in L² by finite-rank simple functions).
Its restriction to H4 is compact as well. Spectral calculus gives
P_t->P0 strongly as t decreases to zero, with operator norms at most
one. Strong convergence is uniform on a compact image: cover it by
finitely many small balls and use the uniform operator bound on the
remainders. Hence

          theta_ph(t)->||P0 J_D||V_r->X.                (P31)

This is an exact identification of the missing limit, not a proof
that it is positive or zero. In particular positivity of the source-TV
bound (P13) does not imply positivity in (P31).

Native a29 S8-S9 now applies directly to Z with the upper norm M_Z.
Its target construction may use an enlarged norm upper bound, so the
same formulas with M_Z produce S(20), exact area balance and all
fixed-order costs for one smooth pair of profiles. This is an
independent H4 price and has not been converted into an actual finite
N37 amplitude. The source total-variation obstruction is consistent
with this augmented approximation in the much weaker observation norm.

If Bdiv>0, the real outer measure mu_b has
ell_D(Kplus mu_b)=sigma_D by (P25). Apply (P27)-(P30) to Z_b and
(3) to Kplus mu_b to prove S(21). The divisor is the actual complete
b, not its leading asymptotic. Neither nonvanishing of b nor an
affordable bound for ||b||L1/Bdiv is established here.

## P7. Direct attempts, stress tests and exact conclusion

The first direct attempt was to extend the real-measure certificate
by classifying the native finite source itself. P1-P2 succeeds on
the complete REAL quadrature/passive/area measure, including the
shifted s³ term. It stops at the complex Hgap, row, finite-aperture,
coefficient and background source, and the transported kernel terms.
The source-realification shortcut is refuted concretely by (P11)-(P13)
on the SAME native source. It cannot be rescued by a smooth optical
subtraction. This is not an arbitrary matrix or a different illumination.

The second direct attempt was to remove optical incompatibility and
consume the accepted strong all-dual price. P5-P6 succeeds in paying
the exact scalar defect of Delta at O(e²), deriving an H4 augmented
price and comparing its ordinary part with the SAME fixed A and P_t.
It stops at the actual imaginary adjoint expression (P29). A larger
Gevrey radius for the real kernel, finiteness of the complete inverse,
and the single identity (P17) do not bound that expression. None of
the existing native source inequalities has been used as if it did.

The decisive countertest was deliberately source-level. Atoms persist
under subtraction of any absolutely continuous measure, and the exact
linked passivity scalar forces their nonreal q_C moment. But transfer
from Gamma to Sigma is a smoothing map and can cancel their field.
Thus the countertest does not exclude an actual full two-wall ordinary
approximation. No actual witness for nonzero P0Delta, no lower bound
for theta_ph(0), and no failed frozen divisor test is claimed.

The geometric audit distinguishes the already executed first path,
whose leading-source debit is quadratic, from D_gridtr. Both stay in
the exact signed formula (P18). Their optical and phase cross terms
are retained in Pi, b and the actual test kernels. None is discarded
for being formally higher order. All sources use the original load,
complete far field and the same finite positive h.

The one whole result is therefore a partial actual-source spectral
reduction with a concrete failed representation, not a vanishing raw
tail theorem. To finish the requested ordinary tail, one needs a
source-specific bound on the spectral phase contribution (P18)/(P29),
together with its exact optical scalar treatment, or an actual full-map
physical witness. A uniform theta_ph bound is sufficient but might be
stronger than this one target needs. The accepted augmented profile
price remains available without assuming that stronger condition.
No source packet is changed, no physical step is executed, and no
future regularity, invariant update or exact pair is inferred.
