# B001: independent all-root correlation calculation

AUTHOR_RESEARCH, RH_MODE=RETHLAS_ONLY. Requested model gpt-6-astra, effort ultra, fork_context=false; backend and Fast UNKNOWN. No descendants. Frozen family SHA256 `500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009`, verified locally. This is not a final review or a Pi2 verdict.

## Exact whole-root enclosure

Use real input l1 and output norm |u|+|v| on C2 viewed as R4. Set R(z)=G(z)-G(0)-Jz. The old complete physical estimate, on Z=|z|1<=4/a, gives |R(z)|<=M/a^2, M=16C2+448R3+1792R4+1024000C_star. For EVERY z in Z1, J(z-zN)=-R(z), so |z-zN|1<=8M/a^2. This uses the exact real inverse bound, with no unnoticed conversion to componentwise real l1. It says nothing about uniqueness or number of components.

## Actual source and exact linear combination

Let t_j=1/scriptH_j(a), lambda=j(j+1)/(2a), epsilon_j=(-1)^(j+1), and E_(l,j)t=sum_s C_(jl)^s t_s, with the complete physical Gaunt coefficients. Write K=H2+5H1+10H0. The exact signed physical column is

    DK(0)[epsilon_j P_j]=5[t2 E_(2,j)t-3t1 E_(1,j)t+2t_j].

This follows from DA_l[epsilon_j P_j]=(2l+1)(-1)^l t_l E_(l,j)t. It keeps the actual sphere source, all its modes, and the signs of all three rows. On Z1, K=H2 exactly.

For c=l(l+1)/2, l=0,1,2, the signed neighbor moment expansion is

    t_l E_(l,j)t = exp(-i lambda)[1-(A(lambda)+c(2i+lambda))/a+O(a^-2)],
    A(lambda)=lambda/2+i lambda^2/6.

Hence both order-one and a^-1 terms cancel in K: c takes values 3,1,0 with weights 1,-3,2. The anchor also cancels to one extra order:

    K(0)=H2(0)+5H1(0)=60i*pi/a^3+O(a^-4).

The formal second-order correlated coefficient is

    DK(0)[epsilon_j P_j]
      = exp(-i lambda)[-60+60i lambda+(15/2)lambda^2]/a^2 + lower order.

At the actual source center leading vector azN=(1,0,1,0), this yields

    K(0)+DK(0)zN = -(15/2)pi^2/a^3 + lower order.

The imaginary 60i*pi/a^3 anchor cancels the signed linear contribution. This is a candidate separating REAL coefficient, not yet a finite-a estimate. Full derivation and the needed uniform errors follow in a separate note.

## First unpaid implication

The formal negative real coefficient is not a separation theorem: the old full physical fourth-order comparison has unscaled outgoing error O(C_star/a^3) on Z<=4/a, exactly the candidate signal order. Its large constant cannot be shrunk by a new radius. The quadratic S_a term and cubic/fourth terms in K also need correlated estimates; separate low-row absolute bounds do not pay them. A complete estimate at the FROZEN a must precede any declaration Z2 empty.

## Reproducibility and read status

Read FULL current T038 statement, USER_TASK, INPUT_BINDING, USER_MANIFEST; old ROOT_RESULT, ROOT_COLD_REVIEW_SYNTHESIS, complete review_packet001 STATEMENT/PROOF/P2/P3/P4/DEPENDENCIES/SOURCE_BINDING/CHECKSUMS/CLAIM_DIFFERENCE; PULLBACK_MASS_001 and A008; current OLD_THRESHOLD_BINDING_PROOF and FAMILY_FREEZE. Initial aggregate output was truncated; all mandatory files were subsequently read in smaller complete calls. Initial directory listing found authors/B absent; directory created within the assigned output. No mathematical rejection or service request occurred.
