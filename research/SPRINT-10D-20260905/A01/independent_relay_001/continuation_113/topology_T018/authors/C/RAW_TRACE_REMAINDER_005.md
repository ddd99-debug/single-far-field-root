# Actual raw-trace remainder: an exact split and the paid-input majorant

This completes the requested bounded follow-through on the joint
FROZEN PHYSICAL ROW iteration, on the same U002. It is an author
derivation, not an instantiated iteration or independent acceptance.
The earlier mixed-cost file remains correct at its stated diagnostic
gauge scope. Here the raw phase-normalized trace avoids an unnecessarily
weak pure-u remainder estimate and gives a more precise conditional
e^2/t bound. No off-section C111 geometry t-factor is assumed.

## 1. Source structure in the exact map actually being corrected

Fix original t in [t0/2,t1]. Set m=q_m^0, h=q_b^0, r_j=Q_j^0,
zeta=u+iv and work uncentered. The actual phase-normalized incident is

    J(u,chi,c)=(1-t)(m+zeta h)+t exp(-i chi)p
                                            +zeta sum c_j r_j.

The raw nonlinear trace is F(G,u,chi,c)=M_G J, with M_G the WHOLE
actual inner-soft response evaluated on the entire current B. The
diagnostic phase changes neither the physical incidence nor the
allowed real parameters. The full outer DtN is still imposed on
the outgoing scattered remainder.

Let G1=G0+DeltaG be the literal conformal/modulus update, with its
actual nonlinear wall embeddings, and let lambda1=lambda0+Delta
lambda. The joint lower row imposes Delta c=-c0, so c1=0 exactly.
Write J0=J(lambda0,c0), J1=J(lambda1,0), M_i=M_Gi. The exact source
difference and its first differential are

    DeltaJ=(1-t)Delta u h
       +t exp(-i chi0)(exp(-i Delta chi)-1)p
       -zeta0 sum c0,j r_j,
    DJ0=(1-t)Delta u h-it exp(-i chi0)Delta chi p
       +Delta u sum c0,j r_j-zeta0 sum c0,j r_j.

Hence, with NO formal asymptotic omission,

    Rsrc=DeltaJ-DJ0
       =t exp(-i chi0)(exp(-i Delta chi)-1+i Delta chi)p
                                           -Delta u sum c0,j r_j. (R1)

There is no pure-u, u-chi or auxiliary-phase term in R1. They
cancel because this map uses the actual diagnostic exp(-i chi)
and the source is affine in u. This cancellation is specific to
this declared map; physical source/field changes need not be small.
For real Delta chi, |exp(-i Delta chi)-1+i Delta chi|<=|Delta chi|^2/2.

## 2. Exact full remainder, including the change of actual fields

Define the geometry-only Taylor remainder at fixed source J0 by

    Rgeo=(M1-M0-D_G M0[DeltaG])J0.

Linearity in the ENTIRE source gives the exact algebraic identity

    F1-F0-D_G F0[DeltaG]-D_lambda,c F0[Delta lambda,Delta c]
              =Rgeo+(M1-M0)DeltaJ+M0 Rsrc.             (R2)

This does not replace either M_i by a finite field or assume a
two-source residual class. It includes every high mode of the
actual moving response in each of the three terms.

The frozen physical solve uses the normal velocities. The conformal
realization also has its true outer tangential transport. If the
normal/source solve leaves zeta0 c_* after all high/low rows and
R-recovery, then

    F1=zeta0 c_*+R2_total,
    R2_total=T_B.grad_B F0+Rgeo+(M1-M0)DeltaJ+M0 Rsrc.  (R3)

The inner tangential trace is zero by the exact inner wall. The
change of source phase has already been differentiated in DJ0,
which is exactly J1 of the lead after its -i Delta chi F term.
No differentiation of the frozen row operation is necessary.

## 3. Explicit hypotheses needed for an analytic majorant

The following are REQUIRED quantitative inputs, not assumptions
silently inherited throughout U002. Let p=1/4, current H<=H_c,
sigma=H-log(1/Q)>sigma_*, and 0<delta<=min(1,eta/4) leave all
stated margins. Put Y=A_(H-4delta)^p and

    B_G=||DeltaPhi||_(12,H-3delta)+|DeltaQ|.

(i) The COMPLETE JOINT real frozen-row solve and current multipliers,
normal recovery and Laurent map give

    B_G<=K_G delta^-15 e,
    |Delta lambda|_2<=K_lambda e/t,
    |c0|_2<=t e,
    ||T_B.grad_B F0||_Y<=C_T delta^-10 e^2,           (R4)

where e=max(||F0||_(H,p),|c0|_2/t). All real coordinates, current
D_n(Q,u), low rows, finite feedback and kernel/cokernel data remain.
R4 is not established here for the proposed full U002.

(ii) At FIXED actual J0 the full geometry path has a bounded
holomorphic continuation

    ||M_(G0+s DeltaG) J0||_Y<=M_G
                   for |s|<r_G delta/B_G,

with a domain radius at least 2. It must pay the actual complex
modulus, poles, multiplier branches, forward solvers and source
compact, on the stated annuli. Cauchy's coefficient formula gives

    ||Rgeo||_Y<=2M_G B_G^2/(r_G^2 delta^2).            (R5)

The B_G=0 case has zero remainder. This is the same analytic loss
mechanism as the complete old C095 update; it has not been proved
on the entire new candidate tube merely by defining M_G.

(iii) For the FOUR fixed entire inputs h,p,r1,r2, the actual real
geometry segment, INCLUDING tangential transport, has critical
norm difference bounds

    ||(M1-M0)w||_Y<=L_w B_G,
    K_p>=||M0 p||_Y, K_rj>=||M0 r_j||_Y,
    L_r=sqrt(L_r1^2+L_r2^2), K_r=sqrt(K_r1^2+K_r2^2). (R6)

These are exact input-specific forward quantities, not full real
inverse constants. In real C0 a corresponding difference bound
has already been derived with explicit geometry/source constants
in M2-M5/F4. Critical analytic R6 needs the paid all-mode theorem
identified as M6 (with h as well as m). No C0-to-Y upgrade is used.

## 4. Derived nonlinear bound, not an assumed Hessian estimate

Substitute R1 and DeltaJ into R3, then use R4-R6. Before replacing
any variable by a scale bound, the justified inequality is

    ||R2_total||_Y <= C_T delta^-10 e^2
       +2M_G B_G^2/(r_G^2 delta^2)
       +(1-t)|Delta u| L_h B_G
       +t min(2,|Delta chi|) L_p B_G
       +|zeta0| |c0|_2 L_r B_G
       +(t/2)K_p |Delta chi|^2
       +|Delta u| |c0|_2 K_r.                         (R7)

Every term is the norm of an explicit whole-field/source term in
the identity R3. In particular the actual mixed geometry-u term
has coefficient (1-t)L_h with no t gain. The control difference
in DeltaJ is -zeta0 c0, so it does not acquire an artificial
additional Delta u factor. The source-only u-control remainder
in R1 is retained separately. With 0<t<1 and delta<=1, R4 gives

    ||R2_total||_Y<=C_raw delta^-40 e^2/t,
    C_raw=C_T+2M_G K_G^2/r_G^2
          +K_G K_lambda(L_h+L_p)+Z K_G L_r
          +K_p K_lambda^2/2+K_lambda K_r.             (R8)

The conservative power 40 contains 32 from R5, 15 from the mixed
meridian cost, and 10 from transport. It does not erase those
losses. No same-Banach IFT has been used. Because R1 was computed
in the actual raw trace, this conditional e^2/t remainder does
NOT require a separate Mm=O(t) premise for a pure-u Hessian.
Such a premise may still be essential to prove useful joint
SOLVE bounds R4; it has not thereby been supplied or bypassed.
The Fbar-gauge source Hessian and its mixed M3 remain valid, but
using a crude Fbar bound to claim a necessary e^2/t^2 COST for the
raw trace would miss the exact affine-u cancellation R1.

## 5. Correct physical flux amplification and its current status

The scalar in R3 is along zeta0, the parameter BEFORE the step.
On the actual updated wall with actual phase chi1 define

    beta_test=integral_B1 Im(conjugate(zeta0)b1)dS,
    B_flux=||b1||_L1(B1).

The full shell Green identity, inner zero and R3 give

    |c_*|<=B_flux ||R2_total||_C0/|beta_test|.          (R9)

The real bounds F1-F2 pay B_flux<=A_B1 C_b1 S_I1 explicitly.
For normalized zonal harmonics an exact usable embedding constant
at width h>0 is

    Cemb(h)=[sum_(l>=0)(2l+1)exp(-2hl)/(4pi(l+1)^(2p))]^1/2.

All terms remain; the sum converges. The constant function has
analytic norm sqrt(4pi). Therefore a paid |beta_test|>=beta_min>0
and R8 imply at H-8delta

    e_new<= [1+Z sqrt(4pi) B_flux Cemb(H-4delta)/beta_min]
                                           C_raw delta^-40 e^2/t, (R10)

and the lower residual c1/t is exactly zero. This derives the
coefficient in the conditional M10, rather than merely naming it.

F10 in FORWARD_FLUX_BOUND_001 is a real FINITE PATH TEST for
beta_min. It is not an instantiated beta reserve on U002. More
strongly, FULL_INTERVAL_FLUX_MAJORANT_TEST_004 proves that this
particular absolute-source-variation majorant cannot pass its
half-beta test on the full prescribed t interval, even with the
actual fixed walls and parameters. A sharper signed response or
a genuinely restricted paid path may pass; none is asserted.

The correct single-center finite map is applied after each actual
step. Physical flux is phase invariant when field and normal are
transformed together; the constant-direction diagnostic must also
be transported, as in FIXED_PROJECTION_EQUIVALENCE_002. Otherwise
an additional known center phase enters the beta comparison. All
moment quotient, area and tangential terms remain as in M8-M9.

## 6. Cumulative cost and exact first failure

With all R4-R6 and R9 inputs paid uniformly on appropriate analytic
scales, the recurrence, summed costs and positive-margin tests are
exactly M10-M11 of FROZEN_ROW_MIXED_COST_003, with C equal to the
explicit bracketed factor in R10 times C_raw. H starts at the
retained H_c, not old H0; every 8delta is subtracted. Fixed H_g
membership of a corrected geometry is not established by a
construction only controlled on H-3delta. A scale-preserving
domain argument is still required.

This lane has actually proved the real versions of forward/mixed
bounds and the exact raw split R1-R3. It has NOT paid R4-R6 or a
uniform beta_min over full U002. The first carrying gap for the
new REAL bound is its upgrade to the actual complete critical
forward/multiplier difference R6/M6 on the proposed path. The
full joint lower bound R4 remains a separate required input.
The pure source algebra does not close either feedback or old-
anchor route. No source disappearance, new state or enlargement
of the frozen old sufficient domain has been demonstrated.

## Appended positive implication after lead003

Lead SOURCE_RELATIVE_FOLLOWTHROUGH_003 and author A's complete
SOURCE_RADIAL_AND_ROW_BOUNDS_002 have been read. On the DIRECT
geometry slice D_i<=k_i t0, their exact radius identity pays both
eta_A/t and eta_B/t. WHEN the stated critical E/multiplier bounds
are independently paid, it gives ||Mm/t||<=K_m and actual gauge
source columns O(t). This is consistent with normal geometry
corrections O(e) and parameter changes O(e/t) if the full scaled
joint solve exists. The mixed e^2/t cost neither rules out that
geometry gain nor proves nonsummability. R10 and M11 explicitly
show how it can fit a fixed-t iteration with paid smallness.

The cumulative real/complex radial change must also fit within the
remaining D_i<=k_i t0 margin. No off-section geometry t-factor is
assumed in reaching this conditional positive conclusion.
