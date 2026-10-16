# Actual shell binding and the full signed overlap formula

AUTHOR_RESEARCH. Activation C144_20261016T111533Z. RH_MODE=RETHLAS_ONLY; full-history author. This is a derivation checkpoint, not a review submission or T_QN proof.

## 1. Statement and hypotheses

Retain exactly the T_QN hypotheses and suppose the two full complex far fields agree. Put A=K\closure(D), u=u_D, p_+=exp(i kappa delta.y). The single actual shell field is e=u|A. Let u_-(y)=overline(u(overline(y))) be the FULL initial sharp germ and p_-=exp(-i kappa delta.y), defined before taking any curve restriction. On real A put e_+=e and e_-=overline(e). Define q_E^+=partial_(nu_E)u and q_E^-=overline(q_E^+) for E=D,K, with both normals pointing from the corresponding material into its fluid. On K the trace is taken from the common actual analytic field on both sides of Gamma_K. No q_D/q_K is independently loaded.

Rellich gives u_D=u_K on G_K, because strict containment makes G_K a connected subset of G_D. Interior regularity gives a genuine real collar across Gamma_K. Thus e has zero trace on BOTH complete walls and solves (Delta+kappa^2)e=0 on A. A is connected: excursions of a G_D path outside K can be replaced in a D-free collar of the connected convex Gamma_K. The field is nonzero, since a zero open shell germ would force u_D=0 on G_D, incompatible with coefficient-one p plus an outgoing scattered wave. Hence kappa^2 is a shell Dirichlet eigenvalue, with its whole eigenspace retained.

For physical coordinates, y=O^T(x-c)/a, kappa=ka, delta=O^T d and u(y)=exp(-ik d.c)U(c+aOy). The incident coefficient is exactly one.

## 2. Both Green terms and the initial relative identity

Write Omega=dv1 wedge dv2 wedge dv3. For a Helmholtz source germ f and a chosen kernel root r^2=(y-v).(y-v), define

    alpha_sigma^r[f]=iota_(f grad_v Phi_sigma^r-Phi_sigma^r grad_v f) Omega,
    Phi_sigma^r=exp(sigma i kappa r)/(4 pi r), sigma in {+1,-1}.

All source derivatives are ambient derivatives. In particular a moved trace is not replaced by its original Dirichlet value.

Let f_sigma=e_sigma-p_sigma on A. On each original wall,

    f_sigma=-p_sigma,
    partial_nu f_sigma=q_E^sigma-partial_nu p_sigma.

Consequently, on a physical exterior target germ,

    B_E,sigma[f_sigma]
      := integral_GammaE alpha_sigma[f_sigma]
       = -D_E,sigma p_sigma-S_E,sigma q_E^sigma
                             +S_E,sigma(partial_nu p_sigma).       (S1)

The complete plane form B_E,sigma[p_sigma]=D p_sigma-S partial_nu p_sigma is zero outside E and -p_sigma inside E. Only after retaining this identity does (S1) reduce on the exterior germ to

    u_sigma=p_sigma-S_E,sigma q_E^sigma.                         (S2)

The oriented shell boundary is Gamma_K-Gamma_D. For real y outside closure(K), Stokes gives

    B_K,sigma[f_sigma]-B_D,sigma[f_sigma]=0,
    B_K,sigma[e_sigma]-B_D,sigma[e_sigma]=0,
    S_K,sigma q_K^sigma=S_D,sigma q_D^sigma.                     (S3)

Here e_sigma in the boundary expressions denotes the same actual u_sigma trace; no extension through D is used. For a real y in A, excising a small ball around y instead gives

    B_K,sigma[e_sigma]-B_D,sigma[e_sigma]=-e_sigma(y),
    B_K,sigma[f_sigma]-B_D,sigma[f_sigma]=-f_sigma(y),
    B_K,sigma[p_sigma]-B_D,sigma[p_sigma]=-p_sigma(y).            (S4)

Equivalently S_K,sigma q_K^sigma-S_D,sigma q_D^sigma=e_sigma(y) for those real interior evaluations. Formula (S4) is NOT assigned to the analytic continuation of the exterior zero germ in (S3). The branches are different; this is exactly where an unlabelled symbol could manufacture a false cancellation.

For J=Phi_+-Phi_- and C=Phi_++Phi_-, the same fixed source e (or f) yields

    integral_(GammaK-GammaD) alpha_J[e]=0 for every complex y,
    integral_(GammaK-GammaD) alpha_C[e]=-2e(y) for real y in A,
    integral_(GammaK-GammaD) alpha_C[e]=0 for real y outside K. (S5)

The J assertion is a direct entire-kernel Stokes identity on the real shell. It does not say that all continued differences have J type. In (S5) one holds the source germ fixed; this is distinct from comparing e_+ with e_-.

## 3. Binding to the paid first exit

Use the same signed-permutation escape curve from packet002. Strict containment pays its visible start. Packet002 gives a finite first original-Gamma_D incidence z_*. Packet005, in its exact local scope, supplies full germs U_+,U_- on a three-complex-variable ball B_* about Y_*=QY(z_*). They agree on full incoming neighborhoods with the germs of u_+,u_- from (S1), and vanish on the full local two-complex-variable quartic wall. Their field/derivative bounds come from packet005 Parts V–X, not an assumed future norm. Put F_sigma=U_sigma-p_sigma on B_*.

The identities (S3), as identities of exterior potential germs, have compatible scalar analytic continuations through B_* by p_sigma-U_sigma. This observation does NOT produce source-chain representations of either potential after the contact. Packet005 does not identify U_sigma with pointwise principal-root original-wall integrals there. In particular its finite initial-patch deformation and its mixed-problem output must not be conflated.

The first genuinely additional task is to represent F_sigma on an exit neighborhood beyond this paid target chart by a transported relative source system with actual source-germ continuation and complete boundary matching. This task is not solved by the existence of B_*.

## 4. Exact two-label overlap identity

Suppose two actual source continuation charts project to a common source/target product. Label their source germs f_a,f_b independently of their kernel roots. Choose the first root r on the common product, and write the second root as epsilon r, epsilon in {+1,-1}, on each connected overlap. Then the exact identity, in ALL three source and target variables, is

    alpha_sigma^r[f_a]-alpha_sigma^(epsilon r)[f_b]
      = (1/2) alpha_C^r[f_a-epsilon f_b]
                         +(sigma/2) alpha_J[f_a-f_b].           (O1)

Proof: Phi_sigma^r=(C^r+sigma J)/2, C^(-r)=-C^r, J^(-r)=J. The same identities hold after every ambient source derivative; alpha is linear in the kernel and in its full source Cauchy pair. Substitution proves (O1), including both layers.

For the actual scattered source germs f_a=U_a-p_sigma, f_b=U_b-p_sigma this reads

    jump alpha_sigma
      = (1/2) alpha_C^r[U_a-epsilon U_b-(1-epsilon)p_sigma]
                         +(sigma/2) alpha_J[U_a-U_b].           (O2)

Thus a root flip with an unchanged ACTUAL U produces alpha_C[U-p_sigma]; it does not produce only J and it retains the full plane compensation. A change of the source germ is a separate term. An algebraic deck flip does not assert that either source chart can be reached, nor that the source continuation acts by an involution.

## 5. Relative-chain Stokes identity with side and tube terms

This paragraph is CONDITIONAL on the supplied chain and its source germs; it does not assert their existence after005. Let W be a full target neighborhood. On the lifted source-germ domain over W take a compact oriented real three-chain T_epsilon from a relative source two-chain Z_0 to Z_1, with all kernel-divisor tubes excised. Fix the orientation convention

    boundary T_epsilon=Z_1-Z_0+L-Tube_epsilon.                   (R1)

L includes ALL lateral boundaries and every unmatched lifted seam. Tube_epsilon is oriented as the boundary of the removed tube. A seam can be cancelled only when its source germ, root and multiplicity agree in the lifted space. If they do not, both faces remain in L, and (O1) gives their full difference.

Since d_v alpha_sigma[f]=0 on every paid source sheet away from q=0,

    I_sigma(Z_1)-I_sigma(Z_0)
       =-I_sigma(L)+I_sigma(Tube_epsilon).                     (R2)

This is an exact identity before any epsilon limit. No limit, boundedness or removability of the tube term is asserted. Every I retains both value and derivative, the pushforward orientation and signed multiplicity. It holds as a full target identity on W when the chain family and its gaps are supplied there. The identical statements hold separately for F_+ and F_-.

If the tube is partitioned into faces Q_a carrying packet003 primitives beta_a, with d_v beta_a=alpha_a on PAID products, then

    I(Tube_epsilon)=sum_a integral_(boundary Q_a) beta_a.       (R3)

For matched face edges, this is the signed sum of overlap differences beta_a-beta_b; unmatched boundary edges remain. On a matched same-germ same-root overlap, d(beta_a-beta_b)=0. This closed one-form need not have a globally single-valued scalar primitive. If a local scalar primitive h_ab is supplied, its endpoint differences and the closed-edge periods must both be retained; on triple overlaps h_ab+h_bc+h_ca may be a nonzero locally constant cocycle. If labels differ, d(beta_a-beta_b) is (O1), not zero. Therefore neither a finite cover nor the existence of each local primitive makes (R3) vanish.

## 6. Scope, stress checks and first unproved arrow

Equations (S1)–(S5) use the actual two-wall field. Equations (O1)–(R3) identify exactly what has to be checked when a next source transition is constructed; they are not that construction. They are retained as working algebra, not a primary mathematical increment or a symbolic review request.

The packet006 exit-glancing point at z=3/2 has partial_z q>0 and P_M((1-h)Y+h a)>(5/2)h^2; no use of packet005's first-contact sign occurs here. Journal034's actual local-sphere calculation has J-period zero and C-period -2U, consistent with (O1) and (S5); its author-only status is unchanged. No bounded-core claim follows from a sphere centered near a target.

First unproved arrow: the paid U_+,U_- after005 -> an ACTUALLY CONSTRUCTED successor relative chain/source-germ system beyond the existing product charts, with its side/overlap/tube contributions computed or independently bounded. No finite endpoint budget has yet been reached.

## 7. Dependencies and reproducibility

Carrying predecessors actually read: C143 packet002 complete proof and dependency packet; packet005 complete proof and dependency packet; packet003 complete proof and dependency packet for its explicitly conditional primitive use; C048 Appendix F lines 1–46. Their exact fixed refs/paths/hashes are in SOURCE_IDENTITY_AUDIT_001.json (all 92 supplied source hashes match). Exact statements and actual responses were read separately; verdicts are not proof substitutes. Packet006 Part A is a retained hostile check and was read in full. No external-paper theorem is used.

To reproduce: apply bounded/exterior Green with L Phi=-delta and shell orientation Gamma_K-Gamma_D; differentiate the displayed kernel decomposition including its denominator sign; apply Stokes to (R1); subdivide the tube and retain all oriented edges. These are symbolic identities, with no scattering computation or parameter search.
