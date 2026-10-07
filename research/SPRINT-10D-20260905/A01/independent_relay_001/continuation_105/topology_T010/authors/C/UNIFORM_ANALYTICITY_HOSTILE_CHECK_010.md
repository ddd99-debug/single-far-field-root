# AUTHOR C: reconstruction of the uniform complex inverse and analytic section

AUTHOR_RESEARCH, 2026-10-03. This is an additive hostile check of A's complete `UNIFORM_COMPLEX_INVERSE_AND_ANALYTICITY_003.md`, read in full. C's earlier conditional reports 002, 003, 006, 007 and 009 remain unchanged. This document reconstructs the new argument as mathematics; another author's label or agreement is not a premise. It is not a fresh nonauthor audit or a service acceptance.

## Statement and precise dependency boundary

Under the exact C095 seed, full infinite inverse/certificate and corrected physical analytic foundations, the SAME selected augmented section is real analytic in finite parameters (t,u,chi) near the old compact seed cylinder, into a fixed positive-width geometry space and fixed smaller physical recovery norms. Its actual unscaled controls satisfy c_sec(0,u,chi)=0, and d=c_sec/t has a removable analytic extension. The proof below identifies the newly supplied uniform complex-state estimate and common external parameter domain. It neither assumes a simple seed root nor asserts original-plane continuation.

The carrying old source is `analytic_foundations.tex`, including an:variational, an:rotation, an:gauge, an:propagation, corrected an:leibniz at r=0,4, an:normal-bounds, an:real-inverse, an:conformal-correction and an:complex-Q; the precise seed inverse/denominators and certificate retain the hypotheses of `infinite_inverse.tex`, `certificate.tex` and `ERRATUM_1364.md`. The true sources and normalized seed come from `central.tex`. The supplement `editorial_scope.tex` is staged and read. No broader derivative signature or old differentiability conclusion is imported.

## 1. What the former conditional argument did not supply

A locally bounded raw operator on a c delta ball gives a Cauchy variation of order radius/delta. Its inverse is then controlled only in a shrinking state ball. That proves finite-step derivative bounds when combined with the actual real-center inverse, but supplies no uniform complex nonlinear iteration on one external parameter disk. C002/C006 did not establish the missing estimate by renaming those balls.

The new assertion is instead a direct coefficient estimate

    ||Ltilde_(Phi,Q,q,u,chi)-Ltilde_seed(u)|| <= C epsilon,       (C1)

uniform in the current widths H and sigma=H-log(1/|Q|). Here epsilon is the twelve-derivative geometry perturbation, |Q-Qbar|, and both reflected source perturbations. No delta occurs in (C1). The operator is the complete augmented h/control map, not a spherical transfer or denominator alone.

## 2. Complexification and exact fixed-space transport

Complexify REAL coordinates of Phi,Q,c,t,u,chi. Continue the fixed coefficients of the conjugate input, replacing zeta=u+iv by zeta-=u-iv, exp(i chi) by exp(-i chi), and H+=j+i y by H-=j-i y. Both systems use the SAME moving complex Phi and Q, and the SAME complex controls c. The formal minus system is incoming; it is not a second independent physical field. Conjugating a moving Q would destroy holomorphy and the argument.

On the two field slots put

    R(f+,f-)=(zeta+ f- - zeta- f+)/(2iv),
    S(f+,f-)=(f+-f-)/(2iv),
    bR=Rb, bS=Sb, m=bS/bR,
    J_b f=[(1+m zeta-)f+-(1+m zeta+)f-]/(2iv).

At the seed bR=alpha, bS=beta P3 as complex-u algebraic identities. The inverse used is bR^-1; neither individual possibly vanishing complex normal is divided out.

Let N have eigenvalue l on degree l and T_Q=Q^N. For H=sigma+log(1/|Q|), the coefficient norm gives

    ||T_Q h||_(H,p)^2
        =sum_l exp(2Hl)(l+1)^(2p)|Q|^(2l)|h_l|^2
        =||h||_(sigma,p)^2.

Thus T_Q is an ONTO isometry A_sigma^p -> A_H^p; its complex phases cause no loss. For any bounded operator B on A_H^p, in particular the entire infinite multiplication matrix,

    ||T_Q^-1 B T_Q||_(A_sigma^p)=||B||_(A_H^p).              (C2)

This is a transport identity for the written operator norms. It does not say that a pointwise coefficient sup equals its multiplier norm.

The complete transfer factorization is

    Q^-N Mout E+- Min
      =(Q^-N Mout M1^-1/2 Q^N) K+- Q^1/2 MQ^1/2 Min.       (C3)

The factors cannot be commuted. The rightmost multiplier contains the actual inner normal, and Mout contains the actual m in J_b. The output multiplier remainder, small at width H, remains small on the ONE input space by (C2), for arbitrary Banach vectors. Only the spherical seed polynomial has finite bandwidth. Comparing that polynomial at Q and Qbar uses bounded powers Q^(j-l), |j-l|<=3; it gives no license to truncate a deformed multiplier.

## 3. Why the complex estimates are directly small without delta

Use s(x)=(1-x)log Q, r(x)=Q^(1-x), w(x)=sigma+x log(1/|Q|). Then the two meridian arguments have moduli bounded below by exp(-H) and above by exp(H). Their pole centers +/-r(x) have uniformly positive distance from the annulus boundary when sigma>=sigma_min>0. Fixed pole disks control the removed divided differences and potential; away from them denominators are separated. This verifies the domain of the original finite-map-derivative proof for complex Q.

For outer conormal coefficients, A_X=det(DPsi)DPsi^-1DPsi^-T and mass det(DPsi) are holomorphic. The reference outgoing or incoming spherical inverse is bounded. A small complex coefficient perturbation is inverted by a norm Neumann series; real coercivity at the perturbed coefficients is unnecessary. The resolvent identity and finite differentiation show that every difference from the sphere, including its first four rotation derivatives, contains an O(epsilon) factor. This is a direct finite-expression estimate, not parameter Cauchy differentiation on a shrinking angular margin.

The corrected full Leibniz rule keeps derivatives of the datum. Together with the exact rotation moments it yields only the required signatures

    Lambda_X-Lambda_b : A_H^(r+1/4) -> A_H^(r-3/4),
    operator norm <= C_r epsilon, r=0,4.                    (C4)

The original proof's passage from smaller widths to H uses uniform finite derivative constants and Fatou. It does not require a spare uniform geometry width. Complexification changes the coefficients of that proof but not its Hermitian norm estimates or finite derivative count. No unrestricted-r or undifferentiated-input estimate has been inserted.

The gauge potential vanishes at Phi=bw. Its same-order multiplier norm is O(epsilon) by the finite coefficient expressions and (C4). For each sign, use the old spherical Green kernels along the complex s-segment. All low Hankel denominators stay nonzero on one fixed Q disk. All high denominators and derivatives are controlled by the uniform complex radial series. On conjugating by Q^(-xN), the ordered forward exponent cancels; the reverse exponent has modulus at most one, as does the additional reflected Green product after the corresponding estimate. Arc length is bounded by |log Q|. The full Green perturbation is consequently O(epsilon) on C([0,1],A_sigma^p), p=1/4 and p+4. Its inverse gives

    ||K+- - K_sph+-(Q)|| <= C epsilon.                      (C5)

This comparison uses the sphere at the SAME complex Q. It retains the true outer conormal condition, so gluing is the continuation of the actual full solver, not an unrelated shell Green problem.

Analytic source compositions on the fixed larger central compact have bounded p+4 norms and O(epsilon) differences. One radial kernel derivative costs one polynomial order. The exact normal factors (Q sqrt J_Q)^-1 and J1^-1/2 then give p+3 bounds for both actual normals. Comparison of the round Q sphere with the Qbar seed is finite degree (0,3) and directly O(|Q-Qbar|). Thus

    ||a+- - gamma(1+zeta+- P3)||_(sigma,p+3)
       +||b+- -(alpha+beta zeta+- P3)||_(H,p+3) <= C epsilon.

The multiplier/reciprocal estimates give bR^-1 bounded and m-(beta/alpha)P3=O(epsilon) in the width-H multiplier algebra. Source derivatives and both true control columns are covered by the same composition and forward operator bounds. In particular G_j=c0 J_b M(Q_j) equals P_j at the exact seed, but satisfies G_j-P_j=O(epsilon) as a FULL width-H function away from it. Its high tail is not deleted.

## 4. Full inverse, head/tail denominators and arbitrary directions

Write d_n(u)=D_n(u)/Qbar^(n+1). The actual high normalization is exactly

    [N_(Q,u)f]_n=Q^2 d_n(u)^-1 (Q^-N f)_(n+3).              (C6)

The finite head denominators are the fixed nonzero prescribed certificate quantities. The high tail denominators are the old explicit affine-in-u quantities; their relative coefficient bound keeps them away from zero on one fixed complex u strip. These facts establish bounded normalizers, NOT an inverse of the whole matrix.

Independently, the complete seed inverse is supplied by the full certificate and Hilbert completion. Its finite bandwidth and uniform tail estimates give an operator-norm u-derivative bound. A fixed small complex-u strip therefore retains that complete inverse by Neumann perturbation. The high-only inverse, when used for C's physical response interface, has its separate full seed/infinite-tail proof; it is not inferred by deleting the augmented low rows.

Insert (C5), the full multiplier differences and the spherical normalized diagonal into (C3). For the latter,

    partial_Q log[Q^-l H_l+-(b)/H_l+-(bQ)]=1/Q+O(1/l),

uniformly over the high tail; the finite head is holomorphic with nonzero denominators. Telescoping the ordered products, then applying (C6) and retaining low rows 1,2, proves (C1). The same estimates apply to the complete G_1,G_2 columns and to both slots of the forcing. Hence a sufficiently small epsilon gives a uniform inverse bound 2M for the entire complex augmented operator. This argument acts on arbitrary vectors of A_sigma^p x C^2 and on arbitrary small complexified geometry/source directions, not just finite modes or chosen tangents.

## 5. Width compatibility and holomorphy of the actual finite steps

Norm estimates at current sigma use Re log Q only as a choice of norm. Around a given complex state choose a c delta neighborhood and FIXED input and smaller output spaces. All finite harmonic matrix elements of the kernels, multipliers, normals and true controls are holomorphic there. Their uniform boundedness gives operator-norm Cauchy estimates and remainder estimates by density. The inverse is holomorphic because it exists throughout by the uniform estimate, followed locally by the resolvent identity.

Restricting a correction obtained at larger width solves precisely the same coefficient equations at smaller width: the normalizer entries, actual controls, unchanged low rows and Laurent gauge are identical. Uniqueness of the COMPLETE inverse at that smaller width identifies the corrections. The gauges fix the same Laurent mean and modulus. This verifies equality of finite steps across widths and equality on the real slice with the old selected section.

The original Laurent reconstruction uses 1-Q^(2n), nonzero on the fixed |Q|<1 disk, and the identity

    |Q|^n exp[-(sigma-delta)n]=exp[-(H-delta)n].

It gives ||Xi||_(12,H-3delta)<=C delta^-15 e and |dQ|+|dc|<=Ce. Formal normal/tangential components are the symmetric/antisymmetric expressions f(w),f(1/w); they do not conjugate the complex state. The tangential residual is retained and quadratic. No derivative of an inverse is omitted from these actual finite-step maps.

## 6. Bilinear flux, nonlinear remainder and one common external domain

For the actual update let B=||Xi||+|dQ|+|dc|<=C delta^-15 e. The residual in each slot is bounded holomorphic on |eta|<c delta/B, in one fixed smaller angular space. For e<=c' delta^16 this disk contains radius two. Cauchy's remainder bound gives C delta^-32 e^2; retaining the tangential term and using the safe power 40 yields

    Fnew+-=zeta+- c_*+R+-, ||R+||+||R-||<=C delta^-40 e^2.   (C7)

There is ONE c_*, because the full paired algebra gives RV=0 and all nonconstant coefficients of SV=0. Both total fields solve the same continued symmetric pulled-back Helmholtz equation. Bilinear Green, with both inner traces exactly zero, gives

    c_* int_B (zeta- bnew+ - zeta+ bnew-) dS
        =-int_B (R- bnew+ - R+ bnew-) dS.                    (C8)

The actual normal factors and actual analytic area occur together. At the seed the coefficient is -8 pi i b^2 v alpha, not zero. Their direct uniform smallness keeps its modulus positive on the complex state neighborhood. Thus ||Fnew+||+||Fnew-||<=C delta^-40 e^2. This checks the sign and controls the constant mode without a real-imaginary-part inequality at complex states.

Fix one small complex-u strip, phase strip and |t|<tau. The exact paired seed fields vanish on both spheres for EVERY complex u,chi, so e0<=C tau uniformly. With delta_n=delta0*2^(-n-1), the elementary quadratic induction gives

    e_n<=A^-1 2^(-40n) eta^(2^n), eta<1/2,
    ||Delta Phi_n||_(12,H_(n+1))<=C delta_n^-15 e_n,
    |Delta Q_n|+|Delta c_n|<=C e_n.

Choose tau once so the sum of corrections and source perturbations stays inside half the fixed small state neighborhood, so every sigma_n stays above sigma_min, and so all step thresholds hold. Those sums converge uniformly on the SAME external domain. Shrinking local state Cauchy neighborhoods do not shrink this external domain: operator existence and the induction were proved at every one of its points.

The finite iterates are holomorphic into the final fixed smaller spaces by the local constructions and uniqueness on overlaps. Their uniform limit is holomorphic by passing Banach Cauchy integrals through the absolutely convergent series. The real slice is the same old iteration. Actual radial conversion, exterior inverse, conormal, area and true barycenter maps are analytic on fixed smaller domains with nonvanishing geometric Jacobians. This supplies the physical regularity premise of C007.

## Scope, hostile outcome and reproducibility

No unsupported operator implication remains identified in this reconstruction under the stated complete original dependencies. The stronger analytic premise is now supplied by the displayed derivation, unlike the earlier conditional reports. This conclusion is AUTHOR_RESEARCH and still requires the lead's fresh independent review of the exact assembled object. No numerical work, new certificate, install, test, reviewer/service or lifecycle call occurred.

The next mathematical assembly is the actual finite-parameter zero arc and its complete physical budget; it is given separately in C011 using the primary rectilinearization theorem after reading its statement, definitions and full proof. No claim about G2 or t=1 follows from this analytic-section theorem. Reproduction is exact coefficient transport, the corrected finite derivative/resolvent estimates, the complete matrix perturbation, paired Green identity and the scalar majorant induction. Earlier files are preserved to show precisely which premise had previously been missing.
