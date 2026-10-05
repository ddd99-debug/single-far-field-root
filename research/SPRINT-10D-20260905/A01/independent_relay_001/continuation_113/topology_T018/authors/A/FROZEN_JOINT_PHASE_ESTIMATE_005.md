# A complete frozen-row joint variation bound on an actual U002 slice

AUTHOR_RESEARCH. This follows the lead's LEAD_JOINT_FROZEN_ROW_TEST_002
read in full. It tests the lawful physical frozen-row route, not the
moving-projection derivative. It is an actual source-specific FULL
joint coefficient bound, with all high, low, control and parameter
columns retained. It is not new full-U protection, a new exact state,
or a completed nonlinear step.

## 1. The actual nonzero-residual slice and full joint operator

Inside the SAME U002 take geometry (Phi*,Q*), t=t0, u=u*, c=0, and
chi=chi*+theta with |theta|<rho_chi. The geometry/source center is
unchanged. Set w=exp(-i theta)-1 and s=t0|w|. Denote complete
anchor plane responses by

    f_p*=exp(-i chi*)M_*p,
    a_p*=exp(-i chi*)partial_nA U_A*[p],
    b_p*=exp(-i chi*)partial_nB U_A*[p].

These are all-mode actual functions in A*'s fluid. The field is
recomputed exactly by linearity, not by a finite jet:

    U_theta=exp(i theta)U*+t0(1-exp(i theta))U_A*[p],
    F_theta=t0 w f_p*,
    a_theta=a*+t0 w a_p*, b_theta=b*+t0 w b_p*.     (39)

The two phase-normalized control columns F_j=exp(-i chi)M Q_j
are INDEPENDENT of theta. The exact normalized source derivative
in the u direction is also independent of theta at this c=0 slice:

    L_u=exp(-i chi)(1-t0)M q0,u=(1-t0)M q_b^0.

The chi derivative of the diagnostic residual is

    L_chi,theta=-i t0 exp(-i theta) f_p*.            (40)

Equation (40) includes the essential -iF term. Replacing it by the
physical incidence derivative alone would give the wrong bound.
For the complete derivative at other c, c_j DQ_j must be restored;
their value is zero here because THIS actual slice has c=0.

Use the original high normalizer and unchanged physical rows1,2,
as the bounded map calN:P_ge1 A_H^p -> H0 x R2, H=Hc,
sigma=H-D(Q*), p=1/4. Define the frozen physical joint correction
operator in the sign convention of the old projected solve by

 L_theta(h,dc,du,dchi)=
   (calN c0 J_theta[E_*(a_theta h)-sum F_j dc_j
                              -L_u du-L_chi,theta dchi], dc/t0). (41)

Domain is the real normalized inner coefficient space plus ALL FOUR
finite coordinates (dc1,dc2,du,dchi); range is high coefficients,
the two physical low rows, and the two zero-control rows. Thus its
finite principal completion has dimension FOUR, not the old two.
Outer speed is recovered from the full R equation. The constant is
restored only through the actual nonlinear flux/beta after re-solving.
The conformal transport is treated by the actual finite update and
its paid remainder, not asserted to vanish off zero.

At theta=0 this is the old complete joint correction; its inverse
is lawfully obtained from the full augmented inverse and C111's
actual parameter inverse as in (33). Denote a valid bound in THESE
coefficient/finite norms by M_*. That inverse is inherited evidence,
not a new lower bound.

## 2. Define the actual coefficient budgets, without an unknown derivative

Fix one of the anchor's paid short-collar domains with positive
angular spare epsilon_ang<=eta/4 and delta<=eta/4. Use an algebra
norm # for outer scalar coefficients equal to the maximum of their
sup norm on a fixed spare ellipse and their multiplier norms on
A_H^p and A_H^(p+1). It is submultiplicative; use the corresponding
inner norms at sigma. Reflection is isometric. All following norms
are actual anchor quantities, on these specified complete domains:

    r=1+|u*|/v, J0=v^-1+r ||m*||_#,
    B0=||(bR*)^-1||_#, Bp=||b_p*||_#,
    A0=||a*||_#, Ap=||a_p*||_#,
    E0=||E_*||_(A_sigma^p->A_H^p), N0=||calN||,
    Fc=(||F_1||_(H,p)^2+||F_2||_(H,p)^2)^(1/2),
    Lu=||L_u||_(H,p), Pp=||f_p*||_(H,p).            (42)

The actual source p is entire; its whole X_L norm is <=exp(L),
as derived in the lead's source test. The old full forward proof
on the larger paid widths and spare-ellipse coefficient bounds
therefore make Ap,Bp,Pp finite. They are not seed normals or finite
plane responses. B0 and m* are the ACTUAL reciprocal chart. No
U-wide constant or derivative of a moving inverse is hidden in (42).
There is no new numerical enclosure of these anchor quantities in
this author file; that practical limitation remains explicit.

## 3. Exact reciprocal variation and the full joint inequality

With R,S fixed because u=u*, the quotient identity is EXACT:

    m_theta-m* = J_*[t0 w b_p*] /
                              [bR*+R(t0 w b_p*)].    (43)

Suppose B0 r s Bp<=1/2. The Banach-algebra geometric reciprocal
series then proves, on the WHOLE stated ellipse and multiplier
spaces,

    ||(bR_theta)^-1||_#<=2B0,
    dm:=||m_theta-m*||_#<=2B0 J0 s Bp,
    ||J_theta||<=J0+r dm<=2J0.                     (44)

This is a derived actual coefficient estimate. The complex scalar
w is kept INSIDE the real R,J operations; only its modulus enters
the upper bounds. No complex linearity of a real inverse is used.

For the complete h block, telescope its exact ordered product:

    ||calN c0[J_theta E_* M_(a_theta)-J_* E_* M_(a*)]||
       <=N0 |c0| E0[r dm A0+(J0+r dm)s Ap].        (45)

For the controls the combined column difference is at most
N0|c0| r dm Fc. The u-column difference is at most
N0|c0| r dm Lu. Equation (40) bounds the chi-column difference by
N0|c0| t0[|w|J0+r dm]Pp. The bottom dc/t0 block is EXACTLY
unchanged. Adding these block bounds gives the full inequality

    ||L_theta-L_*|| <= s C_joint,                  (46)
    C_joint=N0 |c0| J0 {
      E0[2r B0 Bp A0+2Ap]
       +2r B0 Bp(Fc+Lu)
       +(1+2r B0 Bp t0)Pp }.

Every low/high feedback is bounded in (46), not just a high symbol
or a two-by-two core. The inequality is proved by full operator
products, not sampling, truncation or an undefined Lipschitz constant.
It directly implies the lawful anchor test

    ||L_*^-1(L_theta-L_*)||<=M_* t0|theta| C_joint. (47)

Consequently, whenever also M_* t0|theta|C_joint<=1/2,
the COMPLETE frozen joint operator is invertible with norm <=2M_*.
This is a concrete source-specific upper bound on an ACTUAL off-zero
phase slice, including its parameter columns and original-t lower
block. It does not certify all of U002: geometry, u, c and t are
not varying in this test. The full t interval of U is NOT relabeled
as small near t0. Nor is (47) a nonlinear correction theorem.

## 4. Corresponding ordered principal and right-normalized tail

Geometry, modulus, radial row normalizer, transfer K^+- and its
short-collar remainder are constant on this slice. The only changes
in (26)--(28) are the exact normals (39) and quotient (43). Under
(44), the C112 complete Jacobi/Toeplitz/Green proof applies on the
fixed spare widths, with bounded scalar factors from (44). It
therefore gives

    L_theta=P_theta+K_theta,
    P_theta=diag(T_(Lambda_theta), I_R4),
    ||K_theta||_(H0 x R4 -> H1 x R4)<=C_aug,phase,
    ||Q_N K_theta||<=C_aug,phase/(N+1).             (48)

The finite completion I_R4 is only a reference automorphism; EVERY
physical low row, both control rows and all actual finite source
columns remain in K_theta. Their H1 bounds use the extra ellipse
and the explicit weight sup (n+1)exp(-epsilon_ang n), precisely as
in C112 A004. The additional chi/u columns use f_p*,L_u, not seed
P1/P2. Thus (48) extends the one-sided output mechanism to this
entire off-zero slice WITHOUT differentiating a moving projection.

For clarity C_aug,phase means the explicit C112 A002 expressions
(2.5),(2.8),(2.12)--(2.15), plus all FOUR actual finite-column H1
norms and ALL FOUR finite-row norms, with the fixed geometry data
and bounds (44) substituted. Those are convergent all-degree sums
and contour suprema, not measured numerical values. Equation (48)
alone does not establish a finite head inverse or a useful cutoff.

The actual principal variation is also directly bounded. Put

    V0=||M_Q*^(1/2)||_(sup inner ellipse),
    U0=||M_1*^(-1/2)||_(sup outer ellipse),
    C_sym=|c0| Q*^3 exp(-3sigma)U0 V0/|d_inf|
                      *[2J0 Ap+2B0 J0 Bp r A0].

Then direct subtraction in (28) gives

    sup_(|z|=1)|Lambda_theta-Lambda_*|<=s C_sym.    (49)

If the actual old principal inverse norm is P_* and
P_* s C_sym<1, then its Toeplitz block is invertible with norm
<=P_* /(1-P_* s C_sym). A separate bound
s C_sym<min_circle|Lambda_*| also visibly preserves its zero-free
symbol and winding; both anchor quantities are lawful OLD inputs.
No individual complex normal is divided out.

Once P_theta is paid, RIGHT normalization E_theta=K_theta P_theta^-1
gives ||Q_N E_theta||<=C_aug,phase||P_theta^-1||/(N+1). The finite
criterion remains exactly (34)--(35), with Pi_N E_theta Q_N retained.
The full inverse inequality (47) could legitimately supply inherited
head bounds on this slice, but that is a comparison/calibration,
not a new independent finite-head certificate for U002. No N or
finite test matrix has been fabricated or selected.

## 5. Actual mathematical progress and first unpaid arrow

The definite actual term bound is (43)--(46): full source-specific
phase variation, reflected real projection, both control columns,+u/chi columns and all infinite propagation are explicitly paid by
anchor quantities. In contrast to an unspecified continuity claim,
the t0|theta| factor and each amplification are derived from the
actual source and diagnostic derivative. This positively tests the
physical frozen-row joint route; the moving-coordinate obstruction
does not survive this operation.

No new exact state or protected t interval is produced. The tested
phase slice is frozen geometry with generally nonzero physical
residual, and small instances are within the old complete correction
coverage. No larger old domain is claimed, and no small generic
inverse theorem is submitted as M3. Auxiliary illumination persists.

First unpaid arrow for extending this bound to the FULL shared U002:
an independently bounded critical-width difference of the ACTUAL
forward/normal coefficients under independent Phi,Q changes, with
the same finite-source columns and both eta_i/t terms. In exact
operator terms this includes the normalized K^+-(Phi,Q) difference
and the bR reciprocal on the whole complex ellipse. An ordinary
real L2 CFIE bound is insufficient; file004 (37)--(38) locates the
failure of its naive fixed-real-contour complex-kernel majorant.
After that arrow, all finite-head and nonlinear/mixed e^2/t costs
still have to be paid. UNKNOWN is not nonexistence.

Reproduction uses exact actual-source linearity (39), quotient
(43), telescoping whole operator products, and the complete C112
tail proof with its center/collar/source qualifications. No service,
numerical continuation, external search or acceptance is used.
