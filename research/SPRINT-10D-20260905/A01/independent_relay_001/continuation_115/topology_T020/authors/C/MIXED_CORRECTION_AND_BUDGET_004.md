# Actual mixed correction, paid-domain test and finite-step boundary

This continues files001-003 after reading the complete root steering001 and
lead/001_FINITE_THREE_RESPONSE_RETURN.md. It tests the SAME affine predictor;
the unscaled phase obstruction is only a discarded algorithmic shortcut.
The main calculation below uses the correctly scaled physical inputs and the
complete raw residual. No new inverse, protected tube or exact state is assumed.

## 1. Exact finite source/geometry remainder of a real correction

Fix a lawful predictor value X=(xi,u,chi), t=t0+s with 0<t<1. Write

 H(xi)=M_xi h/zeta_star, f(xi)=exp(-i chi)M_xi p/zeta_star,
 R_geo(eta)=R(xi+eta,u,chi,t),
 E_geo(eta)=R_geo(eta)-R_geo(0)-D_xi R(xi,u,chi,t)eta,
 Delta H=H(xi+eta)-H(xi), Delta f=f(xi+eta)-f(xi).

Here the chi in f is the BASE phase; every M is re-solved on its own actual
inner exterior and evaluated at its current complete outer wall. Take a real
joint correction (eta,du,theta), keeping c=0. Exact incident linearity gives

 R(xi+eta,u+du,chi+theta,t)
  =R(X,t)+D_X R(X,t)(eta,du,theta)+N,

 N=E_geo(eta)+(1-t)du Delta H
       +t(exp(-i theta)-1)Delta f
       +t(exp(-i theta)-1+i theta)f(xi).             (M1)

This is a FINITE identity. In this fixed-denominator raw frame, R_uu=R_u,chi=0
at fixed geometry, so no artificial diagnostic du*theta term is needed. This
does not erase the physical incidence mixed term: it is present in S1/S2 of
file003 and cancels here against the differentiated exp(-i chi) frame exactly.
The physical input and full field budgets must still pay it.

Temporary real controls require the additional exact contribution
(zeta+du)sum dc_j M_(xi+eta)r_j/zeta_star. Its old linear part is
zeta sum dc_j M_xi r_j/zeta_star; the difference contains BOTH the source du*dc
and changing-geometry response. The joint lower equations dc/t=0 force dc=0
for a zero-control correction at fixed t. M1 selects that lawful constraint,
without claiming that its complete linear solve has been paid.

If eta=eta_lin+r_chart from normal reconstruction, M1 with actual eta is still
exact, but subtracting only the linear SOLVER input leaves the additional
D_xi R r_chart. This is precisely the C114 packet002 PROOF(9) repair.

For REAL theta, |exp(-i theta)-1|<=min(|theta|,2) and
|exp(-i theta)-1+i theta|<=theta^2/2, by integrating the first/second
derivative of exp(-i theta) on the real segment. Therefore on any supplied
common strong trace width,

 ||N|| <= ||E_geo||+(1-t)|du| ||Delta H||
       +t min(|theta|,2)||Delta f||+(t theta^2/2)||f||. (M2)

This is a full-trace bound, including its constant and every harmonic. It
uses no L2-to-analytic conversion. Its geometric quantities are ACTUAL
unbounded obligations until the required width/complex-domain estimates below
are instantiated.

## 2. Signed finite remainder after the lawful old-input restoration

Use the fixed old K,G of packet002, and the input-only restoration from file002.
Set W=G^-1 K f, V=G^-1 K(i f) at this current predictor. For the last term of
M1, the restored old-anchor source extraction is EXACTLY

  [ t/(beta t0){(cos theta-1)W_u+(theta-sin theta)V_u},
                   (cos theta-1)W_chi+(theta-sin theta)V_chi ]. (M3)

The geometry/source contribution is Lt applied to the WHOLE signed sum

    E_geo+(1-t)du Delta H+t(exp(-i theta)-1)Delta f,     (M4)

and D_xi R r_chart when applicable. These terms cannot be independently
dropped. At the anchor W=t0(1-t0)lambda', V=e_chi; the artificial direct
phase 1/t0 cost cancels, while the actual finite mixed return on a moved
geometry remains. For real theta,
|theta-sin theta|<=|theta|^3/6 and |cos theta-1|<=theta^2/2,
so M3 can be bounded with exactly these powers once W,V are bounded.

In particular the source COLUMN tests of file002 P10 remain

 E_u=-(1-t0)/t0 G^-1 K(H_s-H_0),
 E_chi=G^-1 K(i f_s)-e_chi.                           (M5)

They test the complete scaled old-anchor scheme and are not an assertion of
whole-U002 uniform invertibility. A candidate small-defect old-anchor solve on
a chosen correction tube needs at least bounds on M5 there, as well as the
other real geometry/core/tail/gauge columns. Physical u clearance also needs
the signed P6 test, not the discarded unscaled phase estimate.

## 3. What the actual C095 source/rotation proof supplies

The source proof an:source in the byte-bound C095 analytic_foundations is read
with an:cfie, an:variational and an:rotation. Its premises are NOT just real
forward uniqueness: the radial graph must be holomorphic on a larger ellipse;
ALL its complex rotations up to the chosen width must stay uniformly C2-close
to the sphere within the old combined-field inverse neighborhood. Its proof
uses the physical covariance of the actual solution, a complex holomorphic
inverse and the exact weight P_l(cosh(2eta)). Both poles are included by the
regular solid-harmonic representation. Its source bound is

 |c_l|<=C M(l+1)^4(A exp(-eta))^l/(2l+1)!!,
 M=sup_(|z|<=2 A exp(eta)) |q(z)|, 0<eta<L, A>a.       (M6)

This bounds the ACTUAL source response, not arbitrary independent Cauchy data.
It yields continuation outside A exp(-eta) with all compact derivatives after
paying separation. Evaluation on a complex moving outer wall requires its
image to lie in that controlled complex continuation domain; a real radius
inequality alone does not verify it. The stronger analytic derivative bounds
also need the larger rotated embedding neighborhoods of an:rotation and the
correct r=0,4 input/output orders of an:leibniz. The source lemma does not by
itself prove the full real two-wall inverse or its lower/core response.

For a concrete proposed tube set

 U(s_new,r_xi,r_u,r_chi)=
 {xi=xi_star+z v_xi+eta, u=u_star+z u'+a,
   chi=chi_star+z chi'+b, t=t0+z :
   dist(z,[0,s_new])<r_z, ||eta||_(12,Hg)<r_xi,
   |a|<r_u, |b|<r_chi},                              (M7)

with its real slice and the SAME fixed meridian gauge. All complex parameters
are analytic continuations, not complex physical controls. The actual radial
reparametrization rho_i must be constructed on this tube. For each wall require

 C_CFIE,i ||T_sphere,i^-1||
   sup_(U, |Im alpha|<=eta_rot)
    ||rho_i((R_alpha .)_3)-r_i||_C2 < q_CFIE<1,
                    r_A=a, r_B=b.                   (M8)

The C_CFIE constants are the kernel-difference bounds in an:cfie, with their
fixed square-root/pole branches; these are finite OLD-neighborhood constants,
not evaluated favorable values on M7. Alternatively one may compare to an
actual paid anchor inverse, but must bound its full perturbation on M7.
The source compact in M6, complex evaluation separation, Q logarithm branch,
M/J nonzeros and pole disks have to be protected simultaneously. The explicit
embeddings X_Q/X_1, including the moving Q evaluation, define rho_i; taking
xi affine does not make those embeddings affine or their accelerations zero.

C105 U1-U18 can be reused only when its complete eps<eps0, current-Q normalized
operator, paired complex-source compact and width premises hold. Its bound
is for the augmented high/low solve with controls at fixed u/chi; it is not an
automatic zero-control joint inverse for M5. The factor t0 inverse in extracting
lambda cannot be erased by that citation. No blanket L2-to-analytic argument
is made: M6/M8 describe the additional actual angular input that was tested.

## 4. Finite width, flux and real geometry conditions

Let Hstart be the genuinely retained width at the anchor, after any initial
loss needed for the current response estimates. Put Dmax=sup_U Re log(1/Q).
A step sequence with original costs 8 delta_n must satisfy

    Hstart-8 sum_n delta_n-Dmax >= sigma_min>0.        (M9)

Both means remain in reconstruction:
dQ=Q(A0-B0), f0=B0,
f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)). No mean becomes a source control.
The original twelve-derivative meridian cost is delta^-15. The old
delta^-40 physical residual bound and e<=c delta^16 apply at their proven
scope, with actual tangential reconstruction and constant recovery. A joint
u/chi solve needs the extra source/mixed terms M1-M4 included before borrowing
those exponents or constants. Same-Banach ordinary Newton is not justified.

If such estimates WERE established uniformly on M7 with constants C_X,C_Q,
and delta_n=delta_init 2^-n, their quantitative test would be
A=C_Q delta_init^-40 2^40, A e0<=1/2,
e0<=c_step delta_init^16. It gives
e_n<=A^-1 2^-40n(Ae0)^(2^n) and cumulative meridian/source input
<=C_X delta_init^-15 e0/(1-2^-25). Width cost is 16 delta_init.
This follows by setting y_n=A2^(40n)e_n and checking y_(n+1)<=y_n^2.
It is bookkeeping of the stated hypothetical estimates, not a new iteration.

On the real tube let d_A,d_B bound ALL predictor and correction displacements
relative to the anchor; let e_A,e_B bound their C2 displacement in actual
ambient charts. Sufficient separate geometric tests are

 d_A+d_B < gap_star/2;
 e_i < the fixed normal-tube embedding/reach reserve_i/2;
 0<Q_min<=Q<=Q_max<1;
 input_compact_displacement < m_input/2.             (M10)

One can verify topology by extending each wall motion to an ambient map
Id+V_i with ||DV_i||_infinity<1, supported in disjoint collars and preserving
the initial nesting gap. A SUP gap estimate alone does not give the C2/reach
test. Regular poles, material-outward foliation and the positive M,J branch
are separate retained premises; unsigned metric positivity is insufficient.

In the uncentered chart the generating-region clearance loses the actual
inner wall displacement. If measured against a fixed centered reference, use
d_A+|Delta z|<g_source/2; do not charge a common translation twice. The exact
center is z=Vol(Ahat)^-1 integral_Ahat y3, and it is applied to both walls,
source and field once. The quotient and tangential second-order formulas of
C110 repair007 are retained in any differentiated centered formulation.

For the correct physical constant set Omega(X)=int_B Im(conj(zeta)btilde)dS,
where btilde=exp(-i chi)partial_nuB U_A[I]. Every actual inner-solved residual
Fphys=exp(-i chi)Tr_B U_A[I] obeys int_B Im(conj(Fphys)btilde)dS=0.
For a projected residual Fphys=zeta k+E, real k,

 |k|<=||btilde||_L1 ||E||_C0/|Omega|.                 (M11)

For the raw frame multiply back by the fixed zeta_star before using M11;
the omitted raw real line is zeta/zeta_star, not automatically ordinary real
constants. At an actual changing geometry the C112 exact rate is

 Omega'=int_B Im{exp(-i chi)[conj(zeta)(partial_n W-h_B Rphys)
                             +(u'-i chi'conj(zeta))b]}dS. (M12)

Here Rphys=Tr_B U, W is the actual Eulerian field derivative and b=partial_n U.
Curvature/area/tangential terms cancel in this INTEGRATED identity only after
their full differentiation. A sufficient lower reserve is
int_path |Omega'| < |Omega_star|/2. No fixed seed coefficient replaces it.
All enclosing-sphere conditions remain (partial_r-Lambda_out)U=
(partial_r-Lambda_out)I with the entire spherical DtN.

## 5. First useful unpaid inequality for this actual attack

The candidate tube is M7 with a forward endpoint s_new>3t0, so that it truly
exceeds the entire frozen old [0,tau_old]. No value of tau_old has been altered.
The phase source stress and the complete finite correction identify the same
unpaid response: the changed-geometry whole plane/h-source return. A concrete
necessary small-defect source-column test for the SCALED old-anchor scheme is

 sup_(real correction tube at s_new)
 || [ -(1-t0)/t0 G^-1 K(H_current-H_0),
                         G^-1 K(i f_current)-e_chi ] ||_2 < 1. (OPEN)

The phase and u column scalings in OPEN are exact. The full solver would need
a stricter common q<1 INCLUDING its other columns, with M1/M4, M9-M12 and the
physical input test S4 paid. Thus OPEN is necessary for this proposed Neumann
route, not sufficient for an actual step and not necessary for all methods.

I attempted to obtain OPEN from C095 M6/M8 and C105 U1. Those supply OLD finite
norm/perturbation estimates once the rotated tube and source-smallness are
proved, but no favorable bound for these complete K-return columns on M7 with
s_new>3t0 is in the read exact sources. The supremum in OPEN is not paid by
graph C1/C2, the two Gamma columns, real uniqueness or a discarded pure-phase
factor. This is missing evidence, not a false physical bound or impossibility.
No useful alternative new-region inverse was instantiated in this author role.
