# A001 — two actual-source transfer, before any positivity claim

AUTHOR_RESEARCH. Scope J033-N only. Author A, not a nonauthor reviewer.
The original coefficient-one plane, both physical sources and all modes are retained.

## Hypotheses and notation

Closure(A) lies strictly in B, with positive gap and connected shell. Each
material, entire smooth boundary and whole own exterior is connected. Normals
point from material to fluid. Set c=k/(16 pi^2), F=F_A-F_B and
H_F(x)=integral bar(F(theta)) exp(-ik theta.x) dtheta.
Let V_j be the sound-soft response to this auxiliary mathematical incident,
a_j=partial_nu V_j; q_j remains the response to the original p.
H_F is not an adjustable physical incidence. Write Q=Q_AB as in B005.

## First concrete calculation

The full Green representation used for p also applies to the SAME entire H_F:

    S_B a_B=H_F in B,
    P_A(H_F|Gamma_A)=S_A a_A in G_A,
    R_A^B a_B=S_B a_B-S_A a_A,
    Q a_B=a_A.                                             (A1)

These are mathematical layers. No physical V_B is evaluated inside B.
The B jump of R_A^B is retained. (A1) is valid before stationarity.

Together with the independently reconstructed B005 identity, the complete
system is

    Q q_B=q_A,
    Q a_B=a_A,
    Q bar(q_B)=bar(q_A)+2ic a_A.                            (A2)

At a genuinely stationary pair, only on nonzero-normal patches one may
write a_j=i beta_j bar(q_j), beta_j real. If these multipliers have a
legitimate global extension, (A2) gives

    Q[beta_B bar(q_B)]=beta_A bar(q_A),
    Q[(1+2c beta_B)bar(q_B)]=bar(q_A),
    (Q M_betaB-M_betaA Q)bar(q_B)
          =2c beta_A^2 bar(q_A).                           (A3)

Without such an extension use (A2), and Re(q_j a_j)=0, everywhere. There is
no division at a normal zero. In particular, stationarity alone does not
imply a_j=0 where q_j=0.

## First failed substitution

Although the right side of the last equation has a squared real multiplier,
its pairing with q_A is not automatically the sign of the left side. Q is
complex and cross-boundary; no positive kernel or commutator sign has been
established. The equality is an extra joint-source compatibility condition,
not a contradiction and not a claimed improvement of the old phase polar.

For F=0, H_F=a_A=a_B=0 and (A2) reduces to automatic actual-source
conjugation. No nonzero-residual stationarity assumption is imposed on a
hypothetical equal-data pair.

## Next materially different calculation

Use the complete angular normal-source map

    N_j g = partial_nu(response at j to integral exp(-ik theta.x)g(theta)dtheta).

The same representation gives Q N_B=N_A for every g. The radiation identity
and mixed reciprocity suggest the full positive covariance

    K_j=Im Lambda_j=c N_j N_j*,
    Q K_B Q*=K_A.                                         (A4)

This is a Hermitian congruence, not pointwise positivity. The next check is
the precise range/domain of K_j^(-1/2), including the plane-source boundary
of that domain. A formal application of a radiation norm to q_j is NOT
licensed merely because q_j is smooth on its actual wall.

## Dependencies and reproduction

FULL reads: T032 M010, B005, M006, B002, B003 and candidate002 statement/proof.
Their verdicts are not premises; only the displayed representation,
radiation and reciprocity equations are used and their signs are checked.
Reproduce (A1) by replacing p by the entire H_F in the exact mathematical
layer argument; substitute the B005 conjugation completion to obtain (A2),
and then perform the displayed multiplication to obtain (A3).

No numerical calculation, descendants, service call or global-state edit.
First open arrow: obtain a sign or quantitative restriction on the actual
variable phase lock from a correctly defined full-source quadratic form.

Terminal verdict for this local checkpoint: CHECKPOINT.
