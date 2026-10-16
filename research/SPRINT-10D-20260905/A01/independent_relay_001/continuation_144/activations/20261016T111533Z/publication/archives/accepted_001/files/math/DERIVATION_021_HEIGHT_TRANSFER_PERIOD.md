# The exact period met when the off-height cycle is moved toward the original Q germ

AUTHOR_RESEARCH. This tests the actual source chain in020, with all its source germs paid by019. It is not a classification of arbitrary chains. The calculation locates a nonzero compensating term and the precise source-domain inequality for retargeting the new cycle. No frozen review bytes are changed.

## 1. Fixed actual cycle and a target connector wholly inside B_*

Use020's fixed off-Q apex Y_j=(R_*,a_j+i b_j), its source plane v3=a_j+iT0, and tau=b_j-T0>0. Choose j with a_j nonzero; the regular heights in019 can avoid the single value0. Choose T0<min(b_j,b_*), where Y_*=(R_*,i b_*). Keep the ACTUAL bottom-source germ f=U_sigma,p_sigma or s_sigma and its full derivative. Freeze the geometric doubled disk and annulus of020 at Y_j, with annular parameter z=r^2 and |z|=epsilon^2. On that annulus

    V=R_*+sqrt(tau^2+z)e(theta), v3=a_j+iT0.

Move the TARGET, without moving any source yet, to

    y(c,beta)=(R_*,a_j+c+i(b_j+beta)).

The complete kernel square on the annulus is exactly

    q_y(v)=z+d(c,beta),
    d(c,beta)=c^2-2tau beta-beta^2+2ic(tau+beta).       (H1)

The straight connector from Y_j to Y_* has

    c(s)=-s a_j, beta(s)=s(b_*-b_j), 0<=s<=1.          (H2)

It lies in the ORIGINAL convex ball B_* once j was chosen as in019. Both actual target germs are therefore already paid all along it. This calculation concerns whether the NEW fixed source cycle represents those germs along the connector, not whether the functions themselves exist there.

At s=1,

    d_*=a_j^2-2tau(b_*-b_j)-(b_*-b_j)^2
                                      -2i a_j(b_*-T0),          (H3)

which is nonzero. For s>0 the imaginary part of d(s) is nonzero, so the two REAL projected disks do not meet q=0. But the annulus meets q=0 exactly when

    |d(s)|=epsilon^2.                               (H4)

If epsilon^2<|d_*|, continuity gives such a crossing within the entirely paid target connector. Thus moving off the original real source height does NOT allow the frozen lifted Cauchy cycle to bypass its own rim divisor.

For the simpler purely real-height move beta=0, the positive crossing displacement is explicit:

    c_epsilon^2=-2tau^2+sqrt(4tau^4+epsilon^4),
    c_epsilon=epsilon^2/(2tau)+O(epsilon^6).           (H5)

This is a kernel/chain calculation using actual supplied sources. It does not assert a singularity of U, which is holomorphic on B_* throughout.

## 2. The sheet change and the complete nonzero period

When |d|<epsilon^2, the annular q loop z+d winds once about0. Its lifted square root changes sign between the annulus ends; those ends match the opposite-root disks of020. This is the original closed cycle, and its integral is the actual f(y) on its matched target domain.

When |d|>epsilon^2, that loop has winding0. A continuous root on the annulus returns to the SAME value, so the closed lift now obtained by using equal disk roots is a different cycle. Call it V_coll. Its two disk integrals cancel pointwise. Its annular integral is also zero: for each theta, both the source germ and sqrt(z+d) are holomorphic on |z|<=epsilon^2, while sqrt(tau^2+z) is its supplied branch. The annular integrand is therefore a holomorphic one-form in z integrated around a closed circle. Hence, for the COMPLETE form and the SAME source f,

    I_(V_coll)[f]=0.                                (H6)

This does not identify V_coll with the continuation of the old lifted cycle. Precisely at(H4) that would cross a kernel divisor. A correct transported representation must retain the difference period.

Locally through that crossing the source values are paid on the annular collar. One may enlarge/retarget the annular contour while it remains in that collar. Alternatively the already paid target germ supplies a small filled cap Q_y inside B_*, with I_(boundary Q_y)[f]=-f(y). Thus the difference needed to continue the actual Cauchy representation is the explicit period P_y=-boundary Q_y, with

    I_(P_y)[U_sigma]=U_sigma(y),
    I_(P_y)[p_sigma]=p_sigma(y),
    I_(P_y)[s_sigma]=U_sigma(y)-p_sigma(y).            (H7)

Every source on that cap and its full gradient belongs to the actual B_* germ. The expression(H7) is a local comparison, not an assertion that an arbitrary future period is a target cap. If desired, retain P_y as the difference of the correctly continued Cauchy cycle and V_coll; its complete integral is the same by analytic identity. No period has been declared zero merely from local primitives.

For this specified comparison the source labels agree, while the roots change. Thus the overlap formula from001 has its full C term alpha_C[U_sigma-p_sigma], with the -(1-epsilon_root)p_sigma compensation retained. The J difference for an unchanged source label is zero. This is a computation of this actual period only, not a classification of other moving chains.

## 3. All compensating pieces and the strict budget test

The physical outer sphere S_L remains inside its original target regime throughout(H2); its exact contributions are still

    I_(S_L)[U_sigma]=-p_sigma,
    I_(S_L)[p_sigma]=-p_sigma,
    I_(S_L)[s_sigma]=0.

After the specified collapse, the complete representation is therefore

    I_(GammaD)[U_sigma]
        =I_(S_L)[U_sigma]+I_(V_coll)[U_sigma]+I_(P_y)[U_sigma]
        =-p_sigma+0+U_sigma,                         (H8)

and identically for the original scattered representation. The plane terms are -p_sigma+0+p_sigma=0, preserving the old exterior charge. The original Gamma_D pieces and their actual q_D have not been replaced by a new loading; (H8) is continuation of their previously matched full formula.

On the original quartic inside B_*, U_sigma=0, so the ACTUAL remaining scattered period is

    I_(P_y)[s_sigma]=-p_sigma,
    |I_(P_y)[s_+]| |I_(P_y)[s_-]|=1.                 (H9)

The other two scattered contributions in(H8) vanish on this local target region. Thus the absolute two-phase budget of this particular collapsed-cycle-plus-cap representation is exactly1; it supplies no strict inequality. Dropping P_y after noticing its total-field value is0 on Q would incorrectly drop its nonzero plane/scattered contribution. This is the exact nonzero term in this proposed transfer, not a claim that every possible source chain has the same budget.

## 4. What a genuine retargeted bottom cycle requires

One can keep the noncollapsed Cauchy representation by retargeting the rim in the original source plane. Its radius becomes

    tau_c=tau+beta-ic,
    V_rim=R_*+tau_c e(theta).                         (H10)

The real and imaginary source displacement from the old rim has magnitude sqrt(beta^2+c^2). Therefore a sufficient paid-domain condition is that this entire displacement, its disk filling and its small rim annulus fit in the actual bottom-source collar. With collar width d_src, a safe quantitative condition is

    sqrt(beta^2+c^2)+C epsilon_new^2/tau < d_src,      (H11)

after fixing tau away from0. Its source values and gradients are then genuinely supplied and the complete two-term Cauchy construction applies. This condition is separate from target membership in B_*.

At the original Y_* it requires a bound comparing sqrt(a_j^2+(b_*-b_j)^2) with d_src,j. The construction019 proves the former tends to0 and each latter is positive, but proves NO inequality between their rates. Compactness or a regular-value sequence cannot fill(H11). Taking T0 so close to the apex that the entire construction is already inside B_* pays this comparison locally, but is then merely another representation of that already supplied region; it is not a new source enlargement or a far core.

## First continuing arrow

The complete connector has now been calculated: either retain the explicit nonzero period(H7)-(H9), or pay the actual source-domain displacement(H10)-(H11) and its full disk/rim data. The next source-chain calculation must control the common period by a genuine source-domain transport or merge it with the outer compensation through paid actual data. It cannot simply use a nonincident original-height tail after changing the lifted cycle.

No result here is submitted as T_QN or as a new reviewed theorem. The native review currently in progress concerns only the frozen scoped packet and its specified inputs;019-021 remain separate AUTHOR_RESEARCH. Reproduce(H1) by expanding the exact target-source square, (H4)-(H6) by the explicit annular winding and holomorphic radial integral, and (H8)-(H9) using the already paid two full source traces and original unit plane.
