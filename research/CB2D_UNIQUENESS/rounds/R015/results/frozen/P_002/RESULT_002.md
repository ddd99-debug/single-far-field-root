# P_002 result

Terminal verdict: **CHECKPOINT**. RH_MODE=RETHLAS_ONLY. Author mathematics;
no independent terminal rebuild or whole verifier. P_001 is preserved.
This stage does not end R015 or reset its 2026-10-21T01:14:23Z hard end.

The two actual real phases give the exact incoming sum rule

    lim_N [Gamma_N-diag(e_N,o_N)/4]
      = (1/16)[-Im F(-d), Re F(-d); Re F(-d), Im F(-d)].

Its eigenvalues are +/-|F(-d)|/16. Thus the attempted positivity argument
fails after the original outgoing correction is included. The derivation
keeps the anti-linear relation, the divergent plane-wave atoms, every
cross term, and the finite-cutoff optical remainder. No atomic l2
assumption or inferred frequency derivative is used.

The different source attack yields an explicit full-source defect. Let
K be the complete real shell kernel in strict nesting; in the nonnested
case it is the direct sum of ALL kernels on the complete Q_1,Q_2 cells.
Hidden fluid remains in both copies, with independent fields. Assemble
the hull normal T from the other field on each exposed original-wall
arc, and put h_j=S_Sigma(T psi_j) on a protected core disk B_rho. Then

    G_ij=integral_B conj(h_i)h_j,   b_i=integral_B conj(h_i)p,
    delta=pi rho^2-b^*G^(-1)b >= 0,
    delta=0  <=>  the two ORIGINAL far fields agree.

G is positive definite even on modes invisible to exterior radiation.
All complete walls and normal matching are checked by weak gluing before
identifying any representation density as actual. The criterion covers
every hypothetical original distinct pair through the fully read R001
geometry chain, without a convex, analytic, low-spectrum, or finite-source
restriction. It is an endpoint criterion, not a general exclusion.

The defect has explicit full Bessel rows

    C_nj=(i/4)integral_Sigma H_|n|^(1)(k|y-o|)
                         exp(-in arg(y-o))(T psi_j)(y)ds_y,
    c_n=exp(ikd.o)i^|n|exp(-in arg d),
    gamma_n=2pi integral_0^rho J_|n|(kr)^2 r dr.

Using every kernel column, the finite-row least-square defect delta_N is
a rigorous lower bound for delta, and delta_N increases to delta. Its
normal-equation residual r_N produces the explicit dual certificate

    v_N(y)=integral_B conj(Phi(x,y))r_N(x)dx,
    integral_Sigma (T psi_j)v_N=0 for ALL j,
    integral_Sigma conj(q_*)v_N=delta_N,
    (Delta+k^2)v_N=-1_B r_N.

The last line is the retained body forcing. Hence delta_N>0 is a complete
source exclusion for that geometry. The full tail is paid in the same
interior norm; smallness there is not promoted to far-field convergence.
No candidate-specific positive delta_N has been certified here.

The R_001 Schur complement connects directly to these rows. Its full
source condition becomes

    M(V)a=0,
    integral_Sigma Phi(x,Theta(y)) nu.A_V grad w_a(y)ds_y=p(x).

The surface Jacobian cancels against the physical normal conversion;
the volume coefficients and entire complementary inverse remain. This
eliminates the unknown actual outer q from the source right-hand side.
Standard finite-dimensional reduction is not claimed as a new exclusion.

**First gap:** positive definiteness of G does not imply delta>0. A full
general uniqueness proof must rule out zero defect for every distinct
legal pair; no such estimate is proved. Conversely no zero defect or
original-plane counterpair has been found.

**Next executable attack:** build the complete-kernel rows and their
finite dual test above, constraining coefficients by the exact Schur
equation when using R's chart. A useful exclusion must prove a strictly
positive prescribed-plane pairing while preserving its whole-kernel
annihilation and the displayed body forcing. The equations now specify
the test, normalization, all modes, and a tail budget; they do not supply
the missing universal sign.

| Target | Status |
|---|---|
| U | Not proved |
| B | No exact original-plane counterpair |
| N | No certified continuable non-diagonal near-root |
| P / complete general branch | None completed |
| General N2 | Open; arbitrary strict nesting has the source criterion |
| General X2 | Open; full-cell criterion retains hidden fluid |
| X0 | No new general exclusion; prior conditional scope unchanged |
| M | No new general exclusion; prior conditional scope unchanged |
| D | New author sum rule, full-source defect, dual certificate and tail bound |

The exact integer-polynomial replay passed 24 algebra predicates. This
is algebra checking, not a PDE verification or a terminal certificate.
The full proofs, failures, and source scopes are in
[PERSONAL_DERIVATION_002.md](PERSONAL_DERIVATION_002.md). No current C
construction was supplied, and P was not reassigned to seed review.
