# Source-specific estimate on the ACTUAL selected local zero set

AUTHOR_RESEARCH; derivation below is an explicit corollary of the complete C095 local chain. It is NOT a new continuation interval, off-chart state, or terminal CB/SC result. No numerical value of the old small-input radius is asserted.

## Statement and exact state origin

Fix the C095 widths, modulus interval I, local-input space X_L and corrected twelve-derivative neighborhood, including all finite certificate and full-tail hypotheses. Choose fixed sigma>0 and eta>0 such that sigma+eta+max_{Q in I}log(1/Q)<H_infinity, with strict margin. The angular input space is A_sigma^(1/4), i.e. the unnormalized Legendre coefficients h_n have squared norm, up to fixed equivalence constants, sum exp(2 sigma n)(n+1)^(-1/2)|h_n|^2. Use the SAME construction at sigma+eta.

For each sufficiently small t>0 let lambda be ANY zero of the C095 selected coefficient map c_sec(t,lambda) for the input (1-t)q0(lambda)+tp. Such zeros exist by an:loop-proof with its own full premises. Take precisely that selected pair and its actual field, not an arbitrary nearby solution. Recenter by its inner barycenter z, translating both materials by -z e3 and the field by e^{-iz}U(y+ze3). Its source is exactly (1-t)q_z+tp and c1=c2=0 in the task's family. Write this SET of centered states as Z_t^sel. No differentiable selection lambda(t) is required or claimed.

On Z_t^sel there are uniform constants C and t0>0, inherited from the old neighborhoods, such that:

1. The correctly normalized, entire shape high-row operator B_s (physical rows l>=3) is invertible on both fixed weighted input spaces. The true two-row compatibility of f_t=p-q_z, AFTER solving all shape high rows, is O(t), although the full normalized source forcing and wall velocities can be O(1).
2. The two task control columns have compatibility matrix -epsilon I+O(epsilon t), epsilon=1-t. The true source-center column has zero two-row compatibility EXACTLY. The u and chi columns are O(t); no lower-rank bound follows.
3. For a sufficiently late tail, the complete linear tail solution satisfies the source-specific estimate (L6) below. Its deformed-source remainder is exponentially weighted O(t), not the old seed factorial tail with unchanged constants.
4. There is a full real tangent at each such state with t_dot=1, u_dot=chi_dot=0, centered wall velocities bounded uniformly, source-center speed bounded uniformly, and c_dot_j=O(t). This is an augmented tangent, not a tangent constrained by c_dot=0 and not an integrated source-free continuation.

## Proof: the only state perturbation estimate used

The C095 selected iteration starts at the round seed with e0<=C t. Its complete sums obey sum delta_n^(-15)e_n<=C t, sum e_n<=C t. Hence its meridian-map distance in the retained twelve-derivative norm, its modulus change and the outgoing-field change are O(t), uniformly in lambda. Its positive geometric margins give |z|<=C t. The actual recentering subtracts the constant z from the common meridian map; the transformed q0 and Q_j differ from their originals by O(t) on every fixed controlled complex ball. They are entire translated fields, not finite angular truncations.

Let A_s and e_s(f) be the scalar physical operators in FLUX_AND_CENTER_RECONSTRUCTION.md. Normalize row n+3 by

    D_n(Q)=(Q/Qbar)^(n+1) D_n(u).                         (L1)

The two rows 1,2 are unchanged. D_n(u) is exactly the C095 seed denominator, with its prescribed n<32/n>=32 definitions. This identifies output width sigma+log(1/Q) with input width sigma; using the seed Qbar denominator at changed Q without this normalization is invalid.

The old same-width transfer, corrected normal-multiplier estimates, and real-inverse proof imply, after shrinking t0,

    ||B_s-B_lambda||_{sigma->sigma} <= C t,
    ||B_s-B_lambda||_{sigma+eta->sigma+eta} <= C t.       (L2)

Here B_lambda is the complete seed shifted operator. To obtain the rate rather than mere continuity, use the bounded holomorphic physical transfer/resolvent on a fixed neighborhood and the spare geometry margin; Cauchy's estimate gives bounded first derivatives. The normals use precisely r=0,4 from the corrected rotated estimate, and composition/source derivatives use X_L on its larger fixed complex compact. Real projection uses the uniformly bounded reciprocal b_R, and changing Q uses (L1). These are the EXISTING C095 an:propagation, an:leibniz, an:normal-bounds, an:real-inverse and an:complex-Q arguments. No large-geometry estimate is inserted. The same argument gives O(t) perturbations of rows1,2, of all true finite source columns, and of e_s(f_t) from the seed plane forcing in the stronger sigma+eta normalized space.

The seed B_lambda is uniformly invertible by an:hilbert-inverse. Its Neumann perturbation yields B_s^{-1} bounded on the two declared spaces. In particular this is a shape-only high-row inverse, not an assertion that the shape-only full map is onto; the remaining two rows are still to be solved.

## Proof: actual low compatibility, not seed winding on new geometry

Let b_s(f) be the full normalized high-row source. Define

    h_s(f)=B_s^{-1} b_s(f),
    C_s(f)=(A_s h_s(f)-e_s(f))_{1,2}.                    (L3)

This is a real-linear functional of the ACTUAL entire source variation; its dependence on the current geometry, normals and projection is retained. It contains all high-mode feedback. The matrix entries are not the frozen C095 entries except at the seed.

At the matching seed lambda, C_lambda(p-q0)=C(u)(cos chi,sin chi)^T. The old selected coefficient expansion at a zero gives

    0=c_sec(t,lambda)=t C(u)(cos chi,sin chi)^T+O(t^2).

Thus the seed expression at THIS lambda is O(t). The full resolvent identity B_s^{-1}-B_lambda^{-1}=-B_s^{-1}(B_s-B_lambda)B_lambda^{-1}, (L2), and the actual source/low-row differences give

    C_s(p-q_z)=C_lambda(p-q0)+O(t)=O(t).               (L4)

This conclusion uses no zero derivative, no simple root and no winding transported to changed geometry. It is a uniform estimate over the already known selected zero set only.

At the seed C_lambda(Q_j)=-e_j by the exact entire controls. The same operator estimate gives C_s(Q_j,z)=-e_j+O(t). Since f_{c_j}=epsilon Q_j,z, their current matrix is -epsilon I+O(epsilon t). At the seed the entire u and chi derivatives of q0 have zero actual mismatch; the same perturbation gives C_s(epsilon partial_u q_z)=O(t) and C_s(epsilon i q_z)=O(t). Finally C_s(epsilon partial_z q_z)=0 EXACTLY by the actual translation identity, whose high-row solution is -tau_A. This is the full source-center cancellation, including its tail.

Therefore choose the real vector

    c_dot= -[epsilon C_s(Q_1,z),epsilon C_s(Q_2,z)]^{-1} C_s(f_t).

It is O(t) for t<t0<1/2. Put f=f_t+epsilon sum c_dot_j Q_j,z and solve all high rows for h_s(f). The low rows vanish by construction; row0 vanishes by (F1)-(F2) with actual J_B b_R. Recover the entire real outer speed. All these velocities have bounded analytic norms because the old inverse is uniform and f_t has bounded source norm. Center the velocities via (C4): h ->h-tau_A ell(h), k ->k-tau_B ell(h), z_dot=ell(h). The center speed and wall norms are bounded; c_dot remains O(t). This proves claims1,2,4. It does NOT solve the zero-control tangent problem, which would prohibit the c_dot just used.

## Proof: full solved linear tail with source-specific forcing

Let N be large enough for the old weighted tail estimate simultaneously at widths sigma and sigma+eta, uniformly over lambda. Split input n<N/n>=N and output l<=N+2/l>=N+3, retaining rows1,2. On the seed tail the weighted norm ||I-T_lambda||<1/2 by an:hilbert-inverse. From (L2), for Ct<1/4 the ACTUAL tail T_s=A_TT satisfies ||I-T_s||<3/4. Thus, on its entire infinite weighted space,

    T_s^{-1} r = sum_{j=0}^infinity (I-T_s)^j r,
    ||T_s^{-1}|| <=4.                                  (L5)

This is an exact linear solved tail at existing states, not a Galerkin solve. The number4 is obtained from this specified local perturbation choice; no computable global geometry radius is implied.

For the seed affine forcing, an:complete-tail gives |e_lambda,n|<=2 G_n with G_n=20000*70^n/(2n-1)!!. Set

    W_N(sigma)=[sum_{n>=N} exp(2 sigma n)(n+1)^(-1/2)G_n^2]^(1/2),
    rho_N=16*7^(2N+1)/[(2N+1)!!(2N-1)!!].

Every term is retained. For N sufficiently large, the weighted G-term successive ratio is bounded by theta<1, since it equals [70 exp(sigma)/(2n+1)] [(n+2)/(n+1)]^(-1/4). Hence W_N<=exp(sigma N)(N+1)^(-1/4)G_N/sqrt(1-theta^2). This is only the seed contribution.

The stronger-width O(t) bound gives ||e_s,T-e_lambda,T||_sigma<=C t exp(-eta N). At the seed, tail-to-head backward columns in a tail row are only n-3,n-1 and their absolute sum is <=20 rho_n. Thus the weighted head-to-tail operator has row bound <=20 exp(3 sigma)rho_N and column bound <=60 exp(3 sigma)rho_N for N>=35, so its Hilbert norm is <=20 sqrt(3)exp(3 sigma)rho_N. The ACTUAL head-to-tail block has in addition the O(t) operator perturbation from (L2). For the true affine source at the given state the exact solved tail therefore obeys

    ||h_T||_sigma <=4 {2 W_N(sigma)+C t exp(-eta N)
             +[20 sqrt(3)exp(3 sigma)rho_N+C t] ||h_H||_sigma}.   (L6)

This includes the complete backward coupling. No assertion that the deformed tail remains factorially small is made: its admitted new contribution is only bounded in the declared stronger analytic space. Additional source parameters add their entire solved columns, not their head projections alone. The current core right-hand side is still e_H-A_HT T_s^{-1}e_T, and its norm differs from e_H by at most ||A_HT|| times the full inverse-source-tail bound. Omitting that term is not licensed even when the bound is small.

## Where the attempted new bridge fails

Every constant C in (L2),(L4),(L6) is uniform only in the preselected OLD twelve-derivative and positive-width neighborhood, with the old physical projection/flux lower bounds. The computation of a new such bound on an attained larger state tube has not been done. The actual c_dot=O(t) correction does not preserve c=0. On the zero-control path one must instead solve the true two-row equation with u,chi and its state-dependent feedback. Both their columns and the source residual are O(t); upper bounds of that order give no lower bound, rank, continuous choice or integrable parameter cost. Old determinant signs prove zeros for each small t, not invertibility of this deformed two-row derivative. No generic IFT or simple-root claim repairs that missing step.

There is also no independently proved nonlinear full tail map Psi outside the local section. A linear inverse on one analytic space does not remove the C095 losses delta^(-15),delta^(-40) and the cumulative 8 delta width budget. Replacing its analytic-scale iteration by a fixed-space tail contraction would require new remainder/zero-set estimates. No t=1 state or larger covering interval follows from (L6).

First unproved arrow: obtain a source-specific FULL tail/core estimate on an actually attained state set beyond the C095 section, with the legal source parameters, surviving finite rows and a positive cumulative analytic/geometry budget.

## Reproducibility and evidence

Reconstruct from the hash-bound complete C095 central, infinite_inverse, analytic_foundations and corrected erratum sources in READ_LOG.jsonl, and the explicit original interval source/payload already read. This calculation uses no new floating solve or numerical certificate and does not replay the old certificate. It is algebra and norm perturbation under the stated old premises; all source coefficients, inner/outer normals and rows are specified above. No external paper theorem is used.
