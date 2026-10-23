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
