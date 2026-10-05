# Scheme qualification and final conditional nonlinear implication

This append-only qualification leaves RAW_TRACE_REMAINDER_005.md
UNCHANGED, SHA256 d32076cd1e8d4bd13c88063dd1975b14f722cc9627b7dc6dd0b27922f237dd1c.
The final carrying scheme is A007's FULL conformal derivative (62)-(66),
with actual frozen physical rows and original c/t. It is not the
normal/source-only linear solve used explicitly in 005(R3).

## 1. Two schemes and the exact term counted in each

Write F=M_G J in current common-meridian coordinates. A007 gives

    D_full F = -E(a H_A)+b H_B+L
                  -F_mu(D_B H_B-D_A H_A).

Let T F=-F_mu(D_B H_B-D_A H_A). This is the actual linear tangential
transport. The normal/source operator D_ns omits this term, so
D_full F=D_ns F+T F. Both are well-defined declared operators; their
correction equations are different off zero.

For either proposed increment, exact Taylor algebra gives

    F1 = F0+D_full F0[Delta]+R_full,
    R_full=Rgeo+(M1-M0)DeltaJ+M0 Rsrc,                 (S1)

where Rgeo uses D_G M INCLUDING the full conformal derivative. All
symbols Rgeo, DeltaJ and Rsrc are precisely 005(R1)-(R2).

If the NORMAL/SOURCE-only solve gives
F0+D_ns F0[Delta]=zeta0*gamma, then

    F1=zeta0*gamma+T F0+R_full.                       (S2)

This is exactly the scope of 005(R3), with T F0=T_B.grad_B F0.
If the FULL conformal solve gives
F0+D_full F0[Delta]=zeta0*gamma, then instead

    F1=zeta0*gamma+R_full.                            (S3)

There is NO extra linear T_B.grad F in S3. Calling it an exact term
again would double count it. A positive bound for it may be appended
to an inequality conservatively, but is unnecessary and is not part
of the exact final-scheme identity. This distinction supersedes any
reading of the earlier summary files that treats R3 as scheme-free.

## 2. Full solve hypothesis, with the actual transport feedback

The final conditional implication assumes the COMPLETE A007 solve:
the normal H_B is recovered by (63), w by the operator O in (64), and
the projected equation is (66), including its changed principal (70)
when that principal representation is used. The sufficient test

    kappa_tr=||D_B M_(R F_mu/bR)||<1                  (S4)

must be paid, or O must be inverted by a different actual argument.
The order-zero transport and the source/normal factors cannot be
discarded because they vanish on an old exact state. Both Laurent
means, inner Q^n propagation, both physical low rows, all four finite
coordinates and the full high-to-low returns remain in this solve.

For old-anchor comparison use A006's output identification
R_t=diag(I_upper,(t/t0) I_2) on BOTH sides. At each fixed positive t
it is bounded and invertible and adds no derivative in G,u,chi,c.
The original nonlinear object remains (F,c/t); the lower correction
is dc=-c. Parameter costs e/t still refer to original t. A future
t differentiation would have to differentiate R_t too. This repair
does not prove any upper-block or joint bound.

## 3. Final conditional implication and full proof

Statement. Fix a positive original t in the shared interval and a
U002 state. Suppose the full A007 correction exists and satisfies

    B_G <= K_G delta^-15 e,
    |Delta lambda| <= K_lambda e/t,
    |c0| <= t e,  dc=-c0,
    F0+D_full F0[Delta]=zeta0*gamma,  gamma real,

where e=max(||F0||_(H,1/4),|c0|/t). Suppose also that the full complex
geometry-path bound R5, the FOUR input-specific critical difference
bounds R6 for h,p,r1,r2, and the actual updated flux reserve
|beta_test|>=beta_min>0 all hold on their explicitly specified domains.
All geometry derivatives in these assumptions include conformal
transport. Assume the literal update and the once-only center map
remain in their paid real/complex charts and positive geometry margins.
Then at H-8delta the corrected residual satisfies

    e_new <= C_full delta^-40 e^2/t,                 (S5)

where, writing the R5/R6 constants exactly as in 005,

    C_raw,full = 2 M_G K_G^2/r_G^2
          +K_G K_lambda(L_h+L_p)+Z K_G L_r
          +K_p K_lambda^2/2+K_lambda K_r,
    C_full = [1+Z sqrt(4pi) B_flux
                    Cemb(H-4delta)/beta_min] C_raw,full. (S6)

Here B_flux may be bounded by the explicit real F1-F2 expression
A_B1*C_b1*S_I1. No C_T term is needed for this final scheme.

Proof. Source subtraction at dc=-c gives exactly 005(R1):

    Rsrc=t exp(-i chi0)(exp(-i dchi)-1+i dchi)p
                                          -du sum c0,j r_j.

In particular no pure-u curvature is inserted. Linearity in the whole
incident source proves S1. Apply the full linear equation to obtain
S3. R5, R6 and |exp(-i dchi)-1+i dchi|<=|dchi|^2/2 give

    ||R_full||_Y <= 2M_G B_G^2/(r_G^2 delta^2)
       +(1-t)|du| L_h B_G+t min(2,|dchi|) L_p B_G
       +|zeta0| |c0| L_r B_G
       +(t/2)K_p |dchi|^2+|du| |c0| K_r.             (S7)

Substitute the three correction bounds. Since delta<=1 and 0<t<1,
each term is bounded by its corresponding S6 coefficient times
delta^-40 e^2/t. This retains the geometry loss 32 from R5, 15 from
the mixed term, and original e/t parameter cost. It does not assume
a C111 graph t-factor at an off-section state.

For the actual updated normal field b1 and old zeta0, the shell Green
identity and S3 give

    |gamma| <= B_flux ||R_full||_C0/|beta_test|,
    beta_test=integral_B1 Im(conjugate(zeta0)b1)dS.

The analytic embedding constant Cemb and the norm sqrt(4pi) of the
constant function yield S5-S6. The lower residual c1/t is zero. The
single-center phase must transport both the field and the diagnostic
constant direction; it does not create a second center velocity or
another T F term. This proves the stated CONDITIONAL implication.

Its unpaid hypotheses are explicitly part of the statement; this is
not a theorem that the full candidate admits such corrections.

## 4. Finite costs, flux and physical geometry are still required

With E=e/t, fixed t and the uniform C_full above, the exact recurrence
and summed costs in 003(M10)-(M11) apply. For delta_n=Delta/2^(n+1),
a sufficient initial condition is

    e0 <= t*theta*Delta^40/(2^80 C_full),  0<theta<1.

The geometry sum is bounded by
K_G*t*(Delta/2)^25*theta/[2^40 C_full(1-2^-25)], and the parameter sum
by K_lambda*(Delta/2)^40*theta/[2^40 C_full(1-2^-40)]. Subtract EVERY
8delta_n from the inherited H_c, leaving Hinf-4eta-8Delta. These
sums must fit the actual gap, reach, volume, chart, Q,u,chi and radial
source reserves. A bound on H-3delta does not establish fixed H_g
membership. No same-space IFT follows from the coefficient inverse.

The direct source-relative slice D_i<=k_i*t0 can pay BOTH eta_A/t and
eta_B/t. When its critical response bounds and full scaled solve are
paid, O(e) geometry remains possible. The mixed e^2/t cost is compatible
with that possibility; it is neither an exclusion nor a summability
failure. Actual source variation may still cost e/t.

F10 is only a prescribed finite-path beta test. The explicit test in
004 shows its absolute-source bound cannot pass the half-beta reserve
on the WHOLE prescribed t interval. This does not prove beta vanishes.
A signed actual response estimate or a paid narrower path could do
better; neither is instantiated here. The two actual wall responses,
curvature and area terms, and single-center quotient costs remain those
derived in 001-003. The endpoint auxiliary source is still present.

## 5. Current researched boundary

Lead004/004a now pay the symbolic outer conormal-difference expression
using legitimate OLD rotated anchor data, conditional on their actual
pullback and explicit radius tests. They do not pay the complete Q,
source, residual-multiplier or joint-defect estimate on full U002.
The first open arrow is the actual five-response critical control on
full U002, including Q resampling, to a favorable transport-inclusive
joint certificate. In particular the uniform multiplier R F_mu/bR
in S4 and the full A007(67) defect have not been instantiated there.
This is a specific missing estimate, not a false claim of physical
nonexistence. A006's lawful normalization and the old inverse remain
available; no new discovery variant or additional role is requested.

Reproduction: read full A006/A007, 005, lead004/004a, and this addendum;
substitute the literal source in S1 and then apply the explicitly
listed inequalities. Source versions and read scopes are recorded.
No service, computation, independent verification or new state claim.
