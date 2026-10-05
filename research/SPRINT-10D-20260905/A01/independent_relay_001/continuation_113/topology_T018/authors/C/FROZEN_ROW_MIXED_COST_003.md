# Frozen physical row operation: definite mixed bound and full cost test

AUTHOR research on U002; no new state/range or acceptance. Read in full:
the lead's JOINT_FROZEN_ROW_TEST_002 and C095 an:real-inverse,
an:projected-correction, an:conformal-correction, an:complex-Q. The
moving-coordinate term in the early test does NOT refute the old
quasi-Newton row operation. This file actually tests that operation.

## 1. The row operation is legitimate, including off-zero states

At fixed original t, use the complete physical trace
F=e^-i chi Tr_B U_A[I], the actual a,b and two control responses.
For current real normal velocities H_A,H_B, the exact derivative is

    DF=-E(a H_A)+b H_B+e^-i chi M f_lambda
                         +sum dc_j F_j-i dchi F,
    f_lambda=(1-t)(q0,u du+i q0 dchi)+sum c_j D_lambda Q_j dlambda.

Conformal realization adds its actual tangential T_B.grad_B F.
The inner tangent trace vanishes because the INNER wall is exactly
zero. The lower joint equation is dc=-c from c/t, with original t.

Applying current R,S,J_b to F+DF, without differentiating them,
is an exact row operation. The omitted D(J_b)F term belongs to
the derivative of a different nonlinear coordinate map. It cannot
be used to reject this frozen-row solve. Source, high/low and full
feedback bounds for THIS solve remain necessary. No complex
forward inverse alone proves its real invertibility.

## 2. One definite actual mixed bound: no response constant left unknown

Use the real forward constants from FORWARD_FLUX_BOUND_001 sections
1-3, at the CURRENT actual U002 geometry. In particular all constants
depend only on the directly measured m_A,R_A,A_A,g and exact frozen
source coefficients. Put

    C_g=A_A C_A[(1+dG_A)G1+dF_A G0],
    L_geo(H)=C_g ||H_A||_C0
                    +C_b(||H_B||_C0+||T_B||_C0).       (M1)

For a fixed entire input f with |f|,|grad f|<=S_f, the full actual
shape derivative is

    D_geom(M f)[H]=-E(a_f H_A)+b_f H_B+T_B.grad_B(M f).

F4's point evaluation bound and F2's inner conormal bound give

    ||D_geom(M f)[H]||_C0(B) <= S_f L_geo(H).          (M2)

The tangent term obeys the same directional derivative estimate as
the current normal term; the real unit direction may vary pointwise.
No derivative of a putative correction velocity is assumed bounded.
All A-scattered responses are complete. This calculation supplies
the following definite source-specific inequality on the actual U:

    ||D_geom partial_u Fbar[H]||_C0
      <= [(1-t)M0+t] |zeta|^-2 L_geo(H),
    ||D_geom partial_chi Fbar[H]||_C0
      <= t |zeta|^-1 L_geo(H),                         (M3)

where Fbar=F/zeta, m=q_m^0, M0=|H0(a_seed)|. The first line has
NO automatic t. It is an upper estimate for the actual monopole
response, not a seed surrogate or lower obstruction. Both walls
and the complete exterior Poisson response occur in its proof.
For controls, ||D_geom partial_cj Fbar||<=K_j L_geo(H).

There is also an exact FINITE mixed remainder, avoiding a formal
Hessian estimate. Let G_s be a prescribed actual geometry path and
let the geometry outputs be pulled into its fixed meridian label.
Set L_path=int_0^1 L_geo(H(s)) ds, with uniform direct geometric
bounds used if convenient. Let DeltaM=M_G1-M_G0, and keep t fixed.
For parameters lambda0,lambda1 and controls c0,c1 the rectangular
mixed difference equals

    (1-t) Delta(1/zeta) DeltaM m
       +t Delta(exp(-i chi)/zeta) DeltaM p
       +sum Delta c_j DeltaM r_j.                       (M4)

Here all four full fields in the rectangular difference are actually
recomputed at their own A, on their own B. The geometry-only h=q_b^0
term cancels; no response is frozen at the wrong wall. Thus

    ||mixed||_C0 <= L_path {
       [(1-t)M0+t] |Delta u|/(|zeta0||zeta1|)
       +t min(2,|Delta chi|)/|zeta1|
       +sum K_j |Delta c_j| }.                          (M5)

This is a finite bound involving real source/geometric increments
only. Validity requires the chosen actual path's positive gap and
radial support. F12-F14 provide direct finite costs for a lawful
meridian interpolation. No two-Gamma representation is used.

## 3. What the definite estimate does NOT pay

M2-M5 are physical real C0 estimates. The correction uses
A_sigma^(1/4) at A and A_H^(1/4) at B, with H-sigma=log(1/Q),
including division by all current D_n(Q,u) and the two low rows.
They cannot be inferred from C0 by multiplying by a norm constant.
The FIRST unpaid forward estimate for importing M3 into that
critical solve is an actual quantitative bound on U002 for

    ||E M_(a_m)||_(A_sigma^p -> A_H^p)
                         and ||M_(b_m)||_(A_H^p -> A_H^p), (M6)

plus the analogous plane/control multipliers and the paid
transport derivative. Here a_m,b_m are the FULL actual response
normals of U_A[q_m^0], not seed gamma,alpha. Equivalently one can
prove the corresponding complete critical forward/normal theorem
with explicit U-wide coefficients. F4 supplies a separated real
estimate, not M6. A narrow complex collar obtained by direct
kernel separation likewise does not automatically reach H>log(1/Q).

At the old point the inherited old forward estimates remain legal.
They can be used for calibration. They do not make M6 uniformly
controlled throughout an unspecified larger U, nor establish the
full joint inverse. This is missing evidence, not a false theorem
or a general nonexistence result.

## 4. Exact source-only and mixed costs at original t

For fixed geometry the source gauge is

    Fbar=(1-t)M h+[(1-t)M m+t exp(-i chi)M p]/zeta+sum c_j M r_j.

Its parameter Hessian is exactly the lead's J3. If, in the ACTUAL
paid critical trace norm, ||M m||<=t K_m and ||M p||<=K_p, then
its quadratic lambda cost is at most

    t {[(1-t)K_m+K_p]|Delta u|^2/v^3
        +K_p |Delta u Delta chi|/v^2
        +K_p |Delta chi|^2/(2v)}                       (M7)

for an integral Taylor bound using uniform constants along the
parameter segment. No uniform K_m is claimed here from a real
source bound. The actual eta_A/t,eta_B/t estimate of lead001 S2-S4
must first be transferred to these norms using paid spare widths
and the full E in M6. On U002 it includes rho/t0 contributions;
the old eta=t W factorization is not copied to off-section points.

If a useful FULL joint solve supplied H=O(e) and
Delta lambda=O(e/t), then M7 costs O(e^2/t). The mixed term M3/M5
also costs O(e^2/t) once it is bounded at critical width. It is not
uniform O(e^2). If only ||M m||=O(1) is available there, the pure
u cost can instead be O(e^2/t^2); the better exponent cannot be
asserted on the strength of phase covariance alone.

The exact c lower equation makes c_new=0 after a step with dc=-c.
This does not make the wall residual zero and does not remove
(1-t)q0. In the Fbar gauge, lambda-control Hessians vanish exactly,
but geometry-control terms M2 persist. In the physical source or
field itself, parameter derivatives are generally unsuppressed;
only this trace diagnostic has the stated cancellation.

## 5. Complete shape, center, and frozen-direction flux remainder

For fixed-base normal graph velocities H_i, accelerations j_i, and
actual physical source rates f1=I',f2=I'', write

    W=U_A[f1]+P_A[-a H_A].

The full second physical trace is

    Fwall''=M f2-E(a j_A)+b j_B
       +E[Hcurv_A a H_A^2-2H_A partial_nA W]
       +2H_B partial_nB W-Hcurv_B b H_B^2
       -H_B^2(Delta_B+1)Fwall.                         (M8)

General parametrizations additionally retain tangential transport
and the Hessian cross terms from C112 C002, not just M8. For the
source I, f2 includes every c_j Q_j'', 2c_j' Q_j', t/lambda mixed
derivative and, after centering, z'D I, z''D I, (z')^2 D^2 I
and all cross derivatives, D=partial3-i. No center is added to
precentered f1,f2. Recover z only after the actual update.

On the current centered inner wall

    z'=Vol(A)^-1 integral x3 H_A dS;

on its uncentered normal graph the exact second formula is

    z''=V^-1 integral[(y3-z)j_A+(nu3+Hcurv_A(y3-z))H_A^2]dS
                                                     -2(V'/V)z'.

The centered graph acceleration further gains
2z' T.grad H_A-(z')^2 II(T,T)-z''nu3, and the actual translated
parametrization gains tangential -z'T. These are the single-center
repair, not extra independent controls. Finite center motion obeys
|Delta z|<=sup(A_A sup|y3-z|/V_A) V_A^motion; the latter superscript
means integrated normal motion, not material volume.

There is a further joint-parameter subtlety absent from the old
fixed-lambda step. The frozen row operation leaves a linear defect
zeta_old c_*. After the FULL re-solve in the updated diagnostic
phase the identity is

    F_new=zeta_old c_*+R2.

Actual shell flux therefore recovers this constant using

    beta_test=Im[conjugate(zeta_old)integral_Bnew b_new dS],
    |c_*|<=||b_new||_L1 ||R2||_C0/|beta_test|.           (M9)

It must not silently replace beta_test by the scalar using zeta_new.
Their difference is bounded by |Delta u| ||b_new||_L1. F2 pays this
L1 factor explicitly; F10 protects the CORRECT frozen-direction
beta along a paid real path. The same normal/area and full source
terms enter. If working with Fbar instead, undo its known scalar
to apply the actual physical flux, rather than treating arbitrary
scaled trial forcing as a physical residual.

## 6. Conditional analytic iteration with the original losses retained

This is a cost test, not an instantiated new iteration. Suppose the
SAME actual path/scales supply (i) a complete real JOINT correction,
(ii) M6 and all normal/source/reflected multiplier reserves,
(iii) the full complex modulus/Taylor domains, and (iv) a positive
beta_test with actual geometry margins. If the resulting constants
give

    ||DeltaPhi||_(12,H-3delta)<=K_G delta^-15 e,
    |DeltaQ|<=K_Q e, |Delta lambda|<=K_lambda e/t,
    e_new<=C delta^-40 e^2/t,                          (M10)

then a fixed-t iteration is possible only with the corresponding
t-dependent smallness. To see the exact accumulation, set
delta_n=Delta 2^(-n-1), E_n=e_n/t,

    b_n=2^40 C delta_n^-40 E_n.

M10 gives b_(n+1)<=b_n^2. Thus b_0<=theta<1 implies

    E_n<=delta_n^40 theta^(2^n)/(2^40 C),
    sum ||DeltaPhi_n||
       <=K_G t (Delta/2)^25 theta/[2^40 C(1-2^-25)],
    sum |Delta lambda_n|
       <=K_lambda (Delta/2)^40 theta/[2^40 C(1-2^-40)]. (M11)

In particular the initial condition is
e_0<=t theta Delta^40/(2^80 C), as well as the separate complex-path,
parameter, reciprocal, geometry and source-domain constraints. If
only the weaker e^2/t^2 estimate is proved, this normalization must
change accordingly; M11 cannot then be used unchanged.

Widths start with the actually retained H_infinity. U002 has already
paid eta to H_g and 4eta to H_c. Subsequent analytic steps debit

    H_remaining=H_c-8 sum delta_n=H_infinity-4eta-8Delta,
    sigma_remaining>=H_remaining-Dmax>sigma_*.

No reset to H0 occurs. The full delta^-15 reconstruction and
delta^-40 nonlinear losses are retained despite any coefficient
inverse. A fixed H_g candidate norm also cannot be reused after
corrections proved only on H_c-3delta: membership in that stronger
fixed tube has NOT been proved. One needs an explicitly controlled
scale of inherited state bounds or larger available input widths,
not an illicit same-space IFT. No such scale extension is claimed.

Physical costs remain separate: subtract BOTH wall sup motions
from gap; retain C2 tube/injectivity/reach margins and both poles;
retain both Laurent means and modulus; recover the true volume
and source center; keep the singular outgoing comparison center
strictly inside A; and bound physical source/field changes, which
can cost e/t. Whole outer-sphere forcing remains
(partial_r-Lambda_out)U=(partial_r-Lambda_out)I.

## 7. Endpoint and precise outcome

At c=0, physical D_lambda I=(1-t)D_lambda q0. It vanishes at t=1.
The exact parameter degeneracy of the bordered representation there
cannot exclude a physical endpoint; its redundant coordinates must
be treated. Conversely this U002 ends at t1<1, so even a successful
step would leave auxiliary illumination. Neither control removal
nor a finite inverse establishes the original unit-plane result.

The actual new estimate here is M2-M5 on real candidate walls,
with all response constants given explicitly by F1-F6. This is
useful for finite flux/cost bookkeeping but does not close either
the full finite-feedback route or the old-anchor perturbation route.
The first unpaid forward/critical implication for THIS mixed term
is M6 on the same proposed region. No numerical certificate or
general physical impossibility is claimed. New state increment=0;
confirmed old-coverage expansion=0; auxiliary source remains.
