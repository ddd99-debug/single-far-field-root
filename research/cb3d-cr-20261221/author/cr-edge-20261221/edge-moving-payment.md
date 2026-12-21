# Successive enlargement of the paid grades

## HV1. Choosing the constants and the actual sequence

This finishes the proof of HD. Enforce a fixed sufficiently large $L_*$ in HI4 so the sums of physical changes, translated energies and analytic changes obey the smallness requirements in HD2 with room, for example taking the latter rate $c_1=1$ in the first bounds of HD2. Fixed losses in that exponent in subsequent estimates are harmless. Use the resulting constants $C_*'$ of (HI.4) and $c_4$ at the end of HI4.

On a member satisfying HD2 the actual pressure readings obey
$$
     h^n\|d_n\|_{L^2}
                   + h^{n+4}\|e_n\|_{L^2}\le M^C C_5^n
                          \qquad(2\le n\le M)
                                                               \tag{HV.1}
$$
where absent tests are always omitted. This estimate applies also beyond the active upper index $N$. Indeed the regular-field part of the proof of (HD.6) uses just $i\le 2M+6$ and $h\sqrt M\le1$ together with the uniform jets and analytic bounds. No prior equality of regular readings is used. Convert the pressure derivative into the physical ray variable by the scaled analytic multiplication and substitution as in HD4. A fixed dimensional factor and extra fixed powers of $h^{-1}$ are polynomial in $M$, and extraction of an ordinary or first log coefficient is bounded in the polynomial norm. This gives (HV.1).

Choose a large positive integer $A$ so that $\lambda_0=2^{-A}/c_4$ is below all the permitted upper bounds on $\lambda$ above, and also so small that
$$
                C_5\lambda_0\le e^{-4(C_*'+1)} .
                                                               \tag{HV.2}
$$
There is no dependence of $C_*',c_4,C_5$ on a lower bound for $\lambda_0$, since the current member is estimated on its larger $h$ disk and the active small disk in HI4 is taken in units of $d$. Now choose a fixed $\beta\in((1+\sigma)/2,1)$ with $A(1-\beta)<\epsilon_0/2$.

For $J$ as in HD1 and all large $M$ put
$$
 \begin{split}
    L&=\lceil\log_2(M/(2J))\rceil,\qquad
                  N_i=\min(2^{i+1}J,M),\\
    d_i&=\delta\,2^{A(L-i)},\qquad
                  h_i=c_4\,2^A d_i,\qquad 0\le i\le L .
 \end{split}                                                     \tag{HV.3}
$$
Thus $N_0=2J$, $N_L=M$, $N_i\le 2N_{i-1}$ and $d_L=\delta$. The number of actual enlargements grows since $\beta<1$. In (HV.3), $2^L\le M/J$, so (HD.3)–(HD.4) hold, taking $M$ sufficiently large after all the fixed choices. The initial signed member satisfies the priors at $h_0$, since this radius tends to zero.

At step $i$ request zero increment on the already attained readings and the negatives of the current true readings on the added ones. At $i=0$ take all grades from $J$ through $2J$ as new. In every case the new indices satisfy $n\ge N_i/2$. Therefore by (HV.1) and $d_i/h_i=\lambda_0$ the Euclidean norm of these data, normalized by $d_i^{n-1}/n$ at the current step, is at most
$$
                 M^{C}(C_5\lambda_0)^{N_i/2}
                                  \le e^{-C_*'N_i}.
$$
The angular entries are the actual $K+1$ real cosine modes on each component. The possible additional $h_i^{-4}$ in the exterior log rows and the factor $d_i^{-1}$ cost only a fixed polynomial in $M$. The zero entries on earlier attained grades are exact by induction, including after all spectral adjustments.

Apply (HI.4) to obtain the new true simultaneous zero readings throughout $J\le n\le N_i$. The chamber remains the full retuned doublet with the same interior moments. The original incident plane is used on the moved exterior at every step.
 The movement has the real and analytic costs of HI4. In particular before step $i+1$ the new signed disk suffices for $h_{i+1}=c_4 d_i$. The original jet through order $J+6$ is unchanged since each movement has vanishing order above $N_i+6$. The remaining assumptions of HD2 follow from the choice of $L_*$ and the uniform bounds at the end of HI4. Indeed the sum of the costs at every partial stage is at most $C e^{-2L_* J}$, since all the $N_i$ are distinct integers at least $2J$. This also controls the sums in fixed real orders by inserting the constants $C_a$. The open positive face, signed graph, separation off a collar and near the transverse crossing, and all of the material and spectral conditions are controlled as in HE8 on the **same** member throughout this finite succession. In particular passing to a different seed between two enlargements is unnecessary.

## HV2. Movement of the earlier readings

After the last step use $h_f=c_4\delta$ in the regular-field estimates, which still satisfy the upper bounds of (HD.5) and $h_f^{-1}\le M$ for large $M$. The lower bound $h\ge\delta$ of HD2 was only used there to absorb fixed powers of $h^{-1}$ in polynomial costs. Subtract the expansions from the initial ones on that same scale. As in HD3 for regular differences, the analytic chart difference on the working disk and the energy difference on the translated collar give the additional factor $e^{-c_6 J}$ in (HV.1) for these differences, with some $c_6>0$. More explicitly for $2\le n<J$ the finite pressure and coordinate multipliers are unchanged because the physical wall jets through $J+6$ coincide. The differentiated field coefficients at the needed orders have the difference estimate of HD3, and the same substitution used in (HV.1) gives
$$
       h_f^n\|\Delta d_n\|_2+h_f^{n+4}\|\Delta e_n\|_2
                                      \le M^C C_7^n e^{-c_6 J}.
$$
 Choose $R=c_0\delta$ with $c_0$ sufficiently small for all the stated signed-disk bounds and $C_7 R/h_f\le1/2$. This proves (HD.2). Finally $MR^2=c_0^2 M^{1-2\sigma}\to0$, $K R\sim c_0\log M\to\infty$ and $K=o(J)$. Thus (HT.3) with $S=K$ tolerates the movement in (HD.2) with room. This finishes HD.

## HV3. The remaining prefix

The small earlier discrepancy in (HD.2) is a **change** of readings. If the fixed initial exterior has a nonzero entry $e_n$ at a fixed low index, then that entry still fails for these final members for large $M$, since $R^{-n-4}e^{-cJ}\to0$ at every fixed index. Extending to the whole prefix would require more than iterating (HV.3) without a cost check. The first radius is bounded below by a constant multiple of
$$
                     M^{-\sigma}(M/J)^A ,
$$
so taking $J$ fixed in this sequence eventually violates even the available physical collar. Also, obtaining some analytic solution of the finite equations below a large $J$ by SN and using it as a new initial member requires a lower estimate on its analytic radius and control of the other constants **as functions of $J$**. Neither follows from the individual finite-grade existence assertion. The remaining gap is precisely a simultaneous family paying that initial range at the scale of (HT.3) and retaining the needed uniform priors, or a different mechanism to avoid this requirement. The nonlinear enlargement alone does not give a vanishing Robin error.
